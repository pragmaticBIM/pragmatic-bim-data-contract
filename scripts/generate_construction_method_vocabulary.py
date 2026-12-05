#!/usr/bin/env python3
"""Validate construction method YAML from the pragmaticBIM Reference and generate SKOS.

Reads (from the Reference checkout, see PBS_REFERENCE_PATH):
  construction-methods/*.yaml          # Elementplan ConstructionMethod records
  construction-methods/_site-gates.yaml

Also reads from this contract repo:
  classification/abstract-trade-classification/trades.skos.ttl
  classification/abstract-tolerance-classification/tolerances.skos.ttl
  product vocabularies registered in classification/catalog.yaml

Writes:
  classification/abstract-construction-method-classification/construction-methods.skos.ttl
  classification/mapping/construction-methods-to-products.mapping.ttl
  classification/mapping/construction-methods-to-elements.mapping.ttl

Usage:
  python scripts/generate_construction_method_vocabulary.py
  python scripts/generate_construction_method_vocabulary.py --check   # validate, fail if stale
"""

from __future__ import annotations

import argparse
import os
import re
import sys
from dataclasses import dataclass
from pathlib import Path
from typing import Any

import yaml
from rdflib import Graph, Literal
from rdflib.namespace import DCTERMS, OWL, RDF, SKOS

REPO_ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(REPO_ROOT / "scripts"))

from product_schemes import SCHEME_IRI_PREFIXES  # noqa: E402

CLASSIFICATION = REPO_ROOT / "classification"
METHOD_DIR = CLASSIFICATION / "abstract-construction-method-classification"
TRADES = CLASSIFICATION / "abstract-trade-classification/trades.skos.ttl"
TOLERANCES = CLASSIFICATION / "abstract-tolerance-classification/tolerances.skos.ttl"
CATALOG = CLASSIFICATION / "catalog.yaml"

SKOS_OUT = METHOD_DIR / "construction-methods.skos.ttl"
PRODUCT_MAP_OUT = CLASSIFICATION / "mapping/construction-methods-to-products.mapping.ttl"
ELEMENT_MAP_OUT = CLASSIFICATION / "mapping/construction-methods-to-elements.mapping.ttl"

CM_NS = "https://pragmaticbim.ch/c/construction-method/"
ELEMENT_NS = "https://pragmaticbim.ch/id/element/"
PBS_NS = "https://schema.pragmaticbim.ch/"
MAP_NS = "https://pragmaticbim.ch/m/"
ISSUED = "2026-12-05"
LICENSE = "https://creativecommons.org/licenses/by/4.0/"
SOURCE = "https://github.com/pragmaticBIM/pragmatic-bim-data-contract"

REFERENCE_ENV = "PBS_REFERENCE_PATH"
REFERENCE_DEFAULT = REPO_ROOT.parent / "elementplan" / "pragmaticBIM-reference"

KEBAB = r"[a-z0-9]+(?:-[a-z0-9]+)*"
METHOD_ID_RE = re.compile(rf"^method/({KEBAB})$")
ELEMENT_RE = re.compile(rf"^element/({KEBAB})$")
PRODUCT_RE = re.compile(rf"^product/({KEBAB})$")
REQUIREMENT_RE = re.compile(rf"^requirement/{KEBAB}$")
TOKEN_RE = re.compile(rf"^{KEBAB}$")
PBIM_METHOD_RE = re.compile(rf"^pragmaticbim:method/({KEBAB})$")
PBIM_PRODUCT_RE = re.compile(rf"^pragmaticbim:product/({KEBAB})$")
PBIM_ELEMENT_RE = re.compile(rf"^pragmaticbim:element/({KEBAB})$")
PBIM_REQUIREMENT_RE = re.compile(rf"^pragmaticbim:requirement/({KEBAB})$")

METHOD_KEYS = {"id", "label", "definition", "product", "trade", "result", "steps"}
STEP_KEYS = {
    "id", "label", "requires", "produces", "adds", "trades",
    "checklist", "tolerances", "hold_point", "meets",
}
LANGS = ("en", "de", "fr", "it")
STEP_SEQUENCE_PREFIX = {
    "en": "Steps",
    "de": "Schritte",
    "fr": "Étapes",
    "it": "Fasi",
}


@dataclass(frozen=True)
class ProductConcept:
    notation: str
    iri: str
    prefix: str
    deprecated: bool


@dataclass
class Method:
    slug: str
    data: dict[str, Any]
    source: str
    single_file: bool

    @property
    def notation(self) -> str:
        return f"METHOD-{self.slug.upper()}"

    @property
    def results(self) -> list[str]:
        result = self.data["result"]
        return [result] if isinstance(result, str) else list(result)

    @property
    def steps(self) -> list[dict[str, Any]]:
        return self.data["steps"]


def ttl_escape(value: str) -> str:
    return value.replace("\\", "\\\\").replace('"', '\\"')


def scheme_prefix(notation_prefix: str) -> str:
    return notation_prefix.rstrip("-").lower()


def reference_root() -> Path:
    return Path(os.environ[REFERENCE_ENV]) if os.environ.get(REFERENCE_ENV) else REFERENCE_DEFAULT


def reference_methods_dir() -> Path | None:
    path = reference_root() / "construction-methods"
    return path if path.is_dir() else None


def reference_elements_dir() -> Path | None:
    elements = reference_root() / "elements"
    return elements if elements.is_dir() else None


def reference_gates_path() -> Path | None:
    methods = reference_methods_dir()
    if methods is None:
        return None
    path = methods / "_site-gates.yaml"
    return path if path.is_file() else None


def load_identifiers(path: Path) -> set[str]:
    graph = Graph()
    graph.parse(path, format="turtle")
    return {
        str(identifier)
        for concept in graph.subjects(RDF.type, SKOS.Concept)
        for identifier in graph.objects(concept, DCTERMS.identifier)
    }


def load_products() -> dict[str, ProductConcept]:
    catalog = yaml.safe_load(CATALOG.read_text(encoding="utf-8")) or {}
    products: dict[str, ProductConcept] = {}
    for entry in catalog.get("vocabularies") or []:
        if not str(entry.get("slug", "")).endswith("-product"):
            continue
        graph = Graph()
        graph.parse(CLASSIFICATION / entry["path"], format="turtle")
        for concept in graph.subjects(RDF.type, SKOS.Concept):
            notation = next(graph.objects(concept, SKOS.notation), None)
            if notation is None:
                continue
            notation = str(notation)
            prefix = next((p for p in SCHEME_IRI_PREFIXES if notation.startswith(p)), None)
            if prefix is None:
                continue
            products[notation.lower()] = ProductConcept(
                notation=notation,
                iri=str(concept),
                prefix=prefix,
                deprecated=(concept, OWL.deprecated, Literal(True)) in graph,
            )
    return products


def strip_pbim(curie: str, kind: str) -> str:
    """pragmaticbim:element/foo → element/foo."""
    prefix = f"pragmaticbim:{kind}/"
    if curie.startswith(prefix):
        return f"{kind}/{curie[len(prefix):]}"
    if curie.startswith(f"{kind}/"):
        return curie
    raise ValueError(f"expected {prefix}…, got {curie!r}")


def from_elementplan(record: dict[str, Any]) -> dict[str, Any]:
    """Map an Elementplan ConstructionMethod record to the generator's internal shape."""
    match = PBIM_METHOD_RE.match(str(record.get("id", "")))
    if not match:
        raise ValueError(f"id must look like pragmaticbim:method/{{kebab}}, got {record.get('id')!r}")
    slug = match.group(1)
    steps = []
    for step in record.get("steps") or []:
        internal_step: dict[str, Any] = {
            "id": step["key"],
            "label": step["name"],
            "requires": list(step.get("requires") or []),
            "produces": list(step.get("produces") or []),
        }
        adds = []
        for curie in step.get("adds_elements") or []:
            adds.append(strip_pbim(curie, "element"))
        for curie in step.get("adds_products") or []:
            adds.append(strip_pbim(curie, "product"))
        if adds:
            internal_step["adds"] = adds
        if step.get("trades"):
            internal_step["trades"] = list(step["trades"])
        if step.get("checklist"):
            internal_step["checklist"] = list(step["checklist"])
        if step.get("tolerances"):
            internal_step["tolerances"] = [t["kind"] if isinstance(t, dict) else t for t in step["tolerances"]]
        if step.get("inspection"):
            internal_step["hold_point"] = step["inspection"]["description"]
        if step.get("meets"):
            internal_step["meets"] = [strip_pbim(m, "requirement") for m in step["meets"]]
        steps.append(internal_step)

    result = [strip_pbim(r, "element") for r in (record.get("result") or [])]
    return {
        "id": f"method/{slug}",
        "label": record["name"],
        "definition": record["description"],
        "product": strip_pbim(record["product"], "product"),
        "trade": record["trade"],
        "result": result,
        "steps": steps,
    }


def load_methods() -> tuple[list[Method], list[str]]:
    """Load Elementplan ConstructionMethod YAML from the Reference."""
    methods: list[Method] = []
    errors: list[str] = []
    methods_dir = reference_methods_dir()
    if methods_dir is None:
        return [], [f"reference construction-methods/ not found (set {REFERENCE_ENV})"]
    for path in sorted(methods_dir.glob("*.yaml")):
        if path.name.startswith("_"):
            continue
        source = f"construction-methods/{path.name}"
        try:
            record = yaml.safe_load(path.read_text(encoding="utf-8")) or {}
            data = from_elementplan(record)
        except Exception as exc:  # noqa: BLE001 — surface any conversion error per file
            errors.append(f"{source}: {exc}")
            continue
        match = METHOD_ID_RE.match(data["id"])
        assert match
        if match.group(1) != path.stem:
            errors.append(f"{source}: id {data['id']!r} must match file stem {path.stem!r}")
        methods.append(Method(slug=match.group(1), data=data, source=source, single_file=True))
    methods.sort(key=lambda m: m.slug)
    return methods, errors


class Validator:
    def __init__(self) -> None:
        self.errors: list[str] = []
        gates_path = reference_gates_path()
        if gates_path is None:
            self.gates: set[str] = set()
            self.errors.append(f"construction-methods/_site-gates.yaml not found (set {REFERENCE_ENV})")
        else:
            self.gates = {
                gate["id"]
                for gate in (yaml.safe_load(gates_path.read_text(encoding="utf-8")) or {}).get("gates", [])
            }
        self.trades = load_identifiers(TRADES)
        self.tolerances = load_identifiers(TOLERANCES)
        self.products = load_products()
        self.elements_dir = reference_elements_dir()

    def error(self, where: str, message: str) -> None:
        self.errors.append(f"{where}: {message}")

    def check_localized(self, where: str, value: Any, field: str) -> None:
        if not isinstance(value, dict) or any(not value.get(lang) for lang in LANGS):
            self.error(where, f"{field} needs non-empty {'/'.join(LANGS)} text")

    def check_list(self, where: str, step: dict[str, Any], field: str) -> list[Any]:
        value = step.get(field, [])
        if not isinstance(value, list):
            self.error(where, f"{field} must be a list")
            return []
        return value

    def check_product(self, where: str, curie: Any) -> ProductConcept | None:
        match = PRODUCT_RE.match(str(curie))
        if not match:
            self.error(where, f"product {curie!r} must look like product/{{notation in lower case}}")
            return None
        concept = self.products.get(match.group(1))
        if concept is None:
            self.error(where, f"product {curie!r} is not a concept in any product vocabulary")
            return None
        if concept.deprecated:
            self.error(where, f"product {curie!r} is deprecated; use its replacement")
        return concept

    def check_element(self, where: str, curie: Any) -> None:
        match = ELEMENT_RE.match(str(curie))
        if not match:
            self.error(where, f"element {curie!r} must look like element/{{kebab-id}}")
            return
        if self.elements_dir and not (self.elements_dir / f"{match.group(1)}.yaml").is_file():
            self.error(where, f"element {curie!r} not found in {self.elements_dir}")

    def check_method(self, method: Method, seen_ids: set[str]) -> None:
        data = method.data
        where = method.source

        for key in sorted(set(data) - METHOD_KEYS):
            self.error(where, f"unknown field {key!r}")
        missing = sorted(METHOD_KEYS - set(data))
        for key in missing:
            self.error(where, f"missing field {key!r}")
        if missing:
            return

        match = METHOD_ID_RE.match(str(data["id"]))
        if not match or match.group(1) != method.slug:
            self.error(where, f"id {data['id']!r} must be method/{method.slug}")
        if data["id"] in seen_ids:
            self.error(where, f"duplicate method id {data['id']!r}")
        seen_ids.add(data["id"])

        self.check_localized(where, data["label"], "label")
        self.check_localized(where, data["definition"], "definition")
        self.check_product(where, data["product"])
        if data["trade"] not in self.trades:
            self.error(where, f"trade {data['trade']!r} is not in the trade vocabulary")
        if not isinstance(data["result"], (str, list)):
            self.error(where, "result must be an element CURIE or a list (empty when the reference has no element yet)")
            return
        for curie in method.results:
            self.check_element(where, curie)

        steps = data["steps"]
        if not isinstance(steps, list) or not steps:
            self.error(where, "steps must be a non-empty list")
            return

        available = set(self.gates)
        step_ids: set[str] = set()
        produced: set[str] = set()
        added: set[str] = set()
        for index, step in enumerate(steps, start=1):
            step_where = f"{where} step {step.get('id', index)!r}"
            for key in sorted(set(step) - STEP_KEYS):
                self.error(step_where, f"unknown field {key!r}")
            step_id = step.get("id")
            if not step_id or not TOKEN_RE.match(str(step_id)):
                self.error(step_where, "id must be kebab-case")
            elif step_id in step_ids:
                self.error(step_where, "duplicate step id")
            step_ids.add(step_id)
            self.check_localized(step_where, step.get("label"), "label")

            if "requires" not in step or "produces" not in step:
                self.error(step_where, "requires and produces are required")
            for state in self.check_list(step_where, step, "requires"):
                if state not in available:
                    self.error(
                        step_where,
                        f"requires {state!r}, which no earlier step produces and is not a site gate",
                    )
            produces = self.check_list(step_where, step, "produces")
            if not produces:
                self.error(step_where, "produces needs at least one state")
            for state in produces:
                if not TOKEN_RE.match(str(state)):
                    self.error(step_where, f"state {state!r} must be kebab-case")
                if state in produced or state in self.gates:
                    self.error(step_where, f"state {state!r} is produced more than once")
                produced.add(state)
            available.update(produces)

            for curie in self.check_list(step_where, step, "adds"):
                added.add(curie)
                if str(curie).startswith("product/"):
                    self.check_product(step_where, curie)
                else:
                    self.check_element(step_where, curie)
            for trade in self.check_list(step_where, step, "trades"):
                if trade not in self.trades:
                    self.error(step_where, f"trade {trade!r} is not in the trade vocabulary")
            for tolerance in self.check_list(step_where, step, "tolerances"):
                if tolerance not in self.tolerances:
                    self.error(step_where, f"tolerance {tolerance!r} is not in the tolerance vocabulary")
            for item in self.check_list(step_where, step, "checklist"):
                self.check_localized(step_where, item, "checklist item")
            if "hold_point" in step:
                self.check_localized(step_where, step["hold_point"], "hold_point")
            for requirement in self.check_list(step_where, step, "meets"):
                if not REQUIREMENT_RE.match(str(requirement)):
                    self.error(step_where, f"meets {requirement!r} must look like requirement/{{kebab-id}}")

        if data["product"] not in added:
            self.error(where, f"primary product {data['product']!r} is never added by a step")


def step_sequence(method: Method, lang: str) -> str:
    labels = [f"{i}. {step['label'][lang]}" for i, step in enumerate(method.steps, start=1)]
    return f"{STEP_SEQUENCE_PREFIX[lang]}: " + "; ".join(labels) + "."


def render_skos(methods: list[Method]) -> str:
    lines = [
        f"@prefix : <{CM_NS}> .",
        f"@prefix map: <{MAP_NS}> .",
        "@prefix skos: <http://www.w3.org/2004/02/skos/core#> .",
        "@prefix dcterms: <http://purl.org/dc/terms/> .",
        "",
        "# Generated by scripts/generate_construction_method_vocabulary.py from",
        "# pragmaticBIM-reference/construction-methods/*.yaml. Do not edit.",
        "",
        ":scheme a skos:ConceptScheme ;",
        '  skos:prefLabel "Abstract construction methods"@en ;',
        '  skos:prefLabel "Abstrakte Bauverfahren"@de ;',
        '  skos:prefLabel "Procédés de construction abstraits"@fr ;',
        '  skos:prefLabel "Metodi di costruzione astratti"@it ;',
        '  dcterms:title "Abstract construction methods"@en ;',
        '  dcterms:identifier "AbstractConstructionMethod" ;',
        '  dcterms:creator "abstract" ;',
        f'  dcterms:issued "{ISSUED}" ;',
        f"  dcterms:license <{LICENSE}> ;",
        f"  dcterms:source <{SOURCE}> ;",
        "  dcterms:references map:construction-methods-to-products, map:construction-methods-to-elements ;",
        '  skos:definition "How a product class is built on site: an ordered sequence of steps from site '
        "preconditions to a finished element. Each method names its primary product and the element it "
        'produces; step detail (states, checklists, tolerances, hold points, requirements) lives in the '
        'pragmaticBIM Reference method YAML."@en ;',
        '  skos:definition "Wie eine Produktklasse vor Ort erstellt wird: eine geordnete Abfolge von '
        "Schritten von den Baustellenvoraussetzungen bis zum fertigen Bauteil. Jedes Verfahren nennt sein "
        "Hauptprodukt und das Bauteil, das es erzeugt; Schrittdetails (Zustände, Checklisten, Toleranzen, "
        'Haltepunkte, Anforderungen) stehen im Verfahrens-YAML der pragmaticBIM Reference."@de ;',
        '  skos:definition "Comment une classe de produit est réalisée sur chantier : une séquence ordonnée '
        "d'étapes des préconditions de chantier jusqu'à l'élément fini. Chaque procédé nomme son produit "
        "principal et l'élément qu'il produit ; le détail des étapes (états, listes de contrôle, tolérances, "
        "points d'arrêt, exigences) figure dans le YAML du procédé de la Référence pragmaticBIM.\"@fr ;",
        '  skos:definition "Come una classe di prodotto viene realizzata in cantiere: una sequenza ordinata '
        "di fasi dalle precondizioni di cantiere fino all'elemento finito. Ogni metodo indica il prodotto "
        "principale e l'elemento che produce; i dettagli delle fasi (stati, checklist, tolleranze, punti di "
        'fermo, requisiti) sono nel YAML del metodo della pragmaticBIM Reference."@it ;',
        '  skos:scopeNote "Methods exist only for active top-level product classes. Fallback (*-OTH), '
        'deprecated, and LCA layer concepts have no method."@en ;',
        '  skos:scopeNote "Verfahren gibt es nur für aktive Produktklassen der obersten Ebene. Sammel- '
        '(*-OTH), veraltete und Ökobilanz-Schichtkonzepte haben kein Verfahren."@de ;',
        '  skos:scopeNote "Les procédés n\'existent que pour les classes de produit actives de premier niveau. '
        "Les concepts fourre-tout (*-OTH), obsolètes et de couches ACV n'ont pas de procédé.\"@fr ;",
        '  skos:scopeNote "I metodi esistono solo per classi di prodotto attive di primo livello. Concetti '
        'catchall (*-OTH), deprecati e di strati LCA non hanno metodo."@it ;',
        "  skos:hasTopConcept",
    ]
    lines.append(",\n".join(f"    :{m.notation}" for m in methods) + " .")
    for method in methods:
        data = method.data
        lines += [
            "",
            f":{method.notation} a skos:Concept ;",
            "  skos:inScheme :scheme ;",
            "  skos:topConceptOf :scheme ;",
            f'  skos:notation "{method.notation}" ;',
        ]
        for lang in LANGS:
            lines.append(f'  skos:prefLabel "{ttl_escape(data["label"][lang])}"@{lang} ;')
        for lang in LANGS:
            lines.append(f'  skos:definition "{ttl_escape(data["definition"][lang])}"@{lang} ;')
        for lang in LANGS:
            lines.append(f'  skos:scopeNote "{ttl_escape(step_sequence(method, lang))}"@{lang} ;')
        lines.append(f'  dcterms:identifier "{method.slug}" .')
    return "\n".join(lines) + "\n"


def dataset_header(
    name: str, title_en: str, title_de: str, references: list[str], desc_en: str, desc_de: str
) -> list[str]:
    return [
        f"map:{name} a dcterms:Dataset ;",
        f'  dcterms:title "{title_en}"@en ;',
        f'  dcterms:title "{title_de}"@de ;',
        f"  dcterms:references {', '.join(references)} ;",
        f'  dcterms:issued "{ISSUED}" ;',
        f'  dcterms:description "{desc_en}"@en ;',
        f'  dcterms:description "{desc_de}"@de .',
    ]


def render_product_mapping(methods: list[Method], products: dict[str, ProductConcept]) -> str:
    rows: list[str] = []
    used: set[str] = set()
    for method in methods:
        primary = products[PRODUCT_RE.match(method.data["product"]).group(1)]
        secondary = sorted(
            {
                products[PRODUCT_RE.match(curie).group(1)]
                for step in method.steps
                for curie in step.get("adds", [])
                if curie.startswith("product/") and curie != method.data["product"]
            },
            key=lambda c: c.notation,
        )
        used.update(c.prefix for c in (primary, *secondary))
        row = f"cm:{method.notation} skos:closeMatch {scheme_prefix(primary.prefix)}:{primary.notation}"
        if secondary:
            targets = ", ".join(f"{scheme_prefix(c.prefix)}:{c.notation}" for c in secondary)
            row += f" ;\n  skos:relatedMatch {targets}"
        rows.append(row + " .")

    prefixes = [f"@prefix cm: <{CM_NS}> ."]
    prefixes += [f"@prefix {scheme_prefix(p)}: <{SCHEME_IRI_PREFIXES[p]}> ." for p in sorted(used)]
    prefixes += [
        f"@prefix map: <{MAP_NS}> .",
        "@prefix skos: <http://www.w3.org/2004/02/skos/core#> .",
        "@prefix dcterms: <http://purl.org/dc/terms/> .",
    ]
    header = dataset_header(
        "construction-methods-to-products",
        "Construction methods to products mapping",
        "Mapping Bauverfahren zu Produkten",
        ["cm:scheme"] + [f"{scheme_prefix(p)}:scheme" for p in sorted(used)],
        "Links each construction method to the product class it builds (skos:closeMatch). "
        "skos:relatedMatch lists further products a step adds. A product can have several method "
        "variants. Source: pragmaticBIM Reference construction-methods/. Generated by "
        "scripts/generate_construction_method_vocabulary.py.",
        "Verknüpft jedes Bauverfahren mit der Produktklasse, die es erstellt (skos:closeMatch). "
        "skos:relatedMatch nennt weitere Produkte, die ein Schritt einbringt. Ein Produkt kann mehrere "
        "Verfahrensvarianten haben. Quelle: pragmaticBIM Reference construction-methods/. Erzeugt durch "
        "scripts/generate_construction_method_vocabulary.py.",
    )
    return "\n".join(prefixes + [""] + header + [""] + rows) + "\n"


def render_element_mapping(methods: list[Method]) -> str:
    rows: list[str] = []
    for method in methods:
        results = [ELEMENT_RE.match(c).group(1) for c in method.results]
        adds = sorted(
            {
                ELEMENT_RE.match(curie).group(1)
                for step in method.steps
                for curie in step.get("adds", [])
                if curie.startswith("element/")
            }
        )
        predicates = []
        if results:
            predicates.append("pbs:resultElement " + ", ".join(f"element:{r}" for r in results))
        if adds:
            predicates.append("pbs:addsElement " + ", ".join(f"element:{a}" for a in adds))
        if predicates:
            rows.append(f"cm:{method.notation} " + " ;\n  ".join(predicates) + " .")

    prefixes = [
        f"@prefix cm: <{CM_NS}> .",
        f"@prefix element: <{ELEMENT_NS}> .",
        f"@prefix pbs: <{PBS_NS}> .",
        f"@prefix map: <{MAP_NS}> .",
        "@prefix dcterms: <http://purl.org/dc/terms/> .",
    ]
    header = dataset_header(
        "construction-methods-to-elements",
        "Construction methods to elements mapping",
        "Mapping Bauverfahren zu Bauteilen",
        ["cm:scheme"],
        "Links each construction method to the pragmaticBIM reference elements it produces "
        "(pbs:resultElement) and to the further elements its steps add, such as drywall reinforcement "
        "or firestop seals (pbs:addsElement). Element IRIs resolve against the pragmaticBIM Reference. "
        "Source: pragmaticBIM Reference construction-methods/. Generated by "
        "scripts/generate_construction_method_vocabulary.py.",
        "Verknüpft jedes Bauverfahren mit den pragmaticBIM-Referenzbauteilen, die es erzeugt "
        "(pbs:resultElement), und mit weiteren Bauteilen, die seine Schritte einbringen, etwa "
        "Trockenbauverstärkungen oder Brandschutzabschottungen (pbs:addsElement). Bauteil-IRIs werden "
        "gegen die pragmaticBIM Reference aufgelöst. Quelle: pragmaticBIM Reference construction-methods/. "
        "Erzeugt durch scripts/generate_construction_method_vocabulary.py.",
    )
    return "\n".join(prefixes + [""] + header + [""] + rows) + "\n"


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--check", action="store_true", help="validate and fail if outputs are stale")
    args = parser.parse_args()

    validator = Validator()
    methods, load_errors = load_methods()
    validator.errors.extend(load_errors)
    if not methods and not validator.errors:
        print(f"No method YAML found in reference construction-methods/ (set {REFERENCE_ENV})", file=sys.stderr)
        return 1
    seen: set[str] = set()
    for method in methods:
        validator.check_method(method, seen)
    if validator.errors:
        print("Construction method validation failed:", file=sys.stderr)
        for message in validator.errors:
            print(f"  {message}", file=sys.stderr)
        return 1
    if validator.elements_dir is None:
        print(f"note: reference elements not found (set {REFERENCE_ENV}); element ids checked by pattern only")

    outputs = {
        SKOS_OUT: render_skos(methods),
        PRODUCT_MAP_OUT: render_product_mapping(methods, validator.products),
        ELEMENT_MAP_OUT: render_element_mapping(methods),
    }

    if args.check:
        stale = [
            path for path, text in outputs.items()
            if not path.is_file() or path.read_text(encoding="utf-8") != text
        ]
        if stale:
            print("Stale construction method outputs (run the generator):", file=sys.stderr)
            for path in stale:
                print(f"  {path.relative_to(REPO_ROOT)}", file=sys.stderr)
            return 1
        print(f"OK: {len(methods)} construction methods valid and outputs up to date")
        return 0

    for path, text in outputs.items():
        path.write_text(text, encoding="utf-8")
        print(f"wrote {path.relative_to(REPO_ROOT)}")
    print(f"{len(methods)} construction methods")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
