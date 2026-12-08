#!/usr/bin/env python3
"""Validate interface_data.py and generate the element interface vocabularies.

Writes:
  classification/abstract-interface-classification/element-interfaces.skos.ttl
  classification/abstract-interface-classification/interface-functions.skos.ttl
  classification/abstract-interface-classification/README.md
  classification/mapping/element-interfaces-to-elementplan-elements.mapping.ttl

Use --check to compare the committed files with a fresh build.
"""

from __future__ import annotations

import argparse
import sys
from collections import Counter
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(REPO_ROOT / "scripts"))

from element_data import CREATOR, EL_NS, ELEMENTS, LICENSE, SOURCE, ttl_escape  # noqa: E402
from interface_data import (  # noqa: E402
    ELEMENT_BY_CODE, ELEMENT_ORDER, EXCLUDED_ELEMENTS, FN_NS, FUNCTIONS, GEOMETRIES,
    IF_NS, INTERFACES, ISSUED, Interface,
)

OUT_DIR = REPO_ROOT / "classification/abstract-interface-classification"
MAPPING_OUT = REPO_ROOT / "classification/mapping/element-interfaces-to-elementplan-elements.mapping.ttl"
MAP_ID = "element-interfaces-to-elementplan-elements"

PREFIXES = """@prefix pbs: <https://schema.pragmaticbim.ch/> .
@prefix map: <https://pragmaticbim.ch/m/> .
@prefix skos: <http://www.w3.org/2004/02/skos/core#> .
@prefix dcterms: <http://purl.org/dc/terms/> .
@prefix xsd: <http://www.w3.org/2001/XMLSchema#> .
"""

SCHEME_DEF_EN = (
    "Interfaces between building elements and the detail types needed at them. An interface (IF-*) is a pair of "
    "Elementplan elements that meet. A detail type (DT-*) is one position or condition at that interface."
)
SCHEME_DEF_DE = (
    "Schnittstellen zwischen Bauteilen und die dort nötigen Detailtypen. Eine Schnittstelle (IF-*) ist ein Paar von "
    "Elementplan-Bauteilen, die aufeinandertreffen. Ein Detailtyp (DT-*) ist eine Lage oder Bedingung an dieser Schnittstelle."
)
SCHEME_NOTE_EN = (
    "The pair is unordered; its code lists the elements in Elementplan order. Products are not part of the code: a "
    "project detail combines a detail type with the product classes of the elements. Where the host elements meet, "
    "the detail belongs to the host pair and coverings are involved elements."
)
SCHEME_NOTE_DE = (
    "Das Paar ist ungerichtet; der Code nennt die Bauteile in der Reihenfolge des Elementplans. Produkte sind nicht Teil "
    "des Codes: Ein Projektdetail kombiniert einen Detailtyp mit den Produktklassen der Bauteile. Wo die tragenden "
    "oder trennenden Bauteile aufeinandertreffen, gehört das Detail zu deren Paar; Bekleidungen sind beteiligte Bauteile."
)


def validate() -> list[str]:
    errors: list[str] = []
    codes: Counter[str] = Counter()
    labels_en: Counter[str] = Counter()
    labels_de: Counter[str] = Counter()
    for itf in INTERFACES:
        codes[itf.notation] += 1
        unknown = [c for c in (itf.a, itf.b) if c not in ELEMENT_BY_CODE]
        if unknown:
            errors.append(f"{itf.notation}: unknown element {unknown}")
            continue
        if ELEMENT_ORDER[itf.a] > ELEMENT_ORDER[itf.b]:
            errors.append(f"{itf.notation}: elements are not in Elementplan order")
        if not itf.details:
            errors.append(f"{itf.notation}: no detail type")
        for d in itf.details:
            code = itf.detail_notation(d)
            codes[code] += 1
            labels_en[d.label_en.lower()] += 1
            labels_de[d.label_de.lower()] += 1
            if d.geometry not in GEOMETRIES:
                errors.append(f"{code}: invalid geometry {d.geometry}")
            if not d.functions or set(d.functions) - set(FUNCTIONS) or len(set(d.functions)) != len(d.functions):
                errors.append(f"{code}: invalid functions {d.functions}")
            for inv in d.involved:
                if inv not in ELEMENT_BY_CODE or inv in (itf.a, itf.b):
                    errors.append(f"{code}: invalid involved element {inv}")
    for counter in (codes, labels_en, labels_de):
        errors += [f"duplicate: {key}" for key, n in counter.items() if n > 1]
    used = {c for i in INTERFACES for c in (i.a, i.b)}
    errors += [f"{c}: element has no interface" for c in ELEMENT_BY_CODE if c not in used | EXCLUDED_ELEMENTS]
    return errors


def lit(predicate: str, en: str, de: str) -> list[str]:
    return [f'  {predicate} "{ttl_escape(en)}"@en ;', f'  {predicate} "{ttl_escape(de)}"@de ;']


def header(identifier: str, title: tuple[str, str], definition: tuple[str, str],
           note: tuple[str, str] | None, tops: list[str], refs: str) -> list[str]:
    return [
        ":scheme a skos:ConceptScheme ;",
        *lit("skos:prefLabel", *title),
        *lit("dcterms:title", *title),
        f'  dcterms:identifier "{identifier}" ;',
        f'  dcterms:creator "{CREATOR}" ;',
        f'  dcterms:issued "{ISSUED}"^^xsd:date ;',
        f"  dcterms:license <{LICENSE}> ;",
        f"  dcterms:source <{SOURCE}> ;",
        *([f"  dcterms:references {refs} ;"] if refs else []),
        *lit("skos:definition", *definition),
        *(lit("skos:scopeNote", *note) if note else []),
        "  skos:hasTopConcept",
        ",\n".join(f"    :{t}" for t in tops) + " .",
        "",
    ]


def interface_labels(itf: Interface) -> tuple[str, str]:
    a, b = ELEMENT_BY_CODE[itf.a], ELEMENT_BY_CODE[itf.b]
    return f"{a.label_en} / {b.label_en}", f"{a.label_de} / {b.label_de}"


def render_interfaces() -> str:
    out = [f"@prefix : <{IF_NS}> .", f"@prefix ifn: <{FN_NS}> .", PREFIXES]
    out += header("ElementInterface", ("Element interfaces and detail types", "Bauteilschnittstellen und Detailtypen"),
                  (SCHEME_DEF_EN, SCHEME_DEF_DE), (SCHEME_NOTE_EN, SCHEME_NOTE_DE),
                  [i.notation for i in INTERFACES], f"map:{MAP_ID}, ifn:scheme")
    for itf in INTERFACES:
        en, de = interface_labels(itf)
        out += [
            f":{itf.notation} a skos:Concept ;", "  skos:inScheme :scheme ;", "  skos:topConceptOf :scheme ;",
            f'  skos:notation "{itf.notation}" ;',
            *lit("skos:prefLabel", en, de),
            *lit("skos:definition", f"Interface between the elements {itf.a} and {itf.b}.",
                 f"Schnittstelle zwischen den Bauteilen {itf.a} und {itf.b}."),
            "  skos:narrower " + ", ".join(f":{itf.detail_notation(d)}" for d in itf.details) + " ;",
            f'  dcterms:identifier "{itf.notation}" .', "",
        ]
        for d in itf.details:
            code = itf.detail_notation(d)
            out += [
                f":{code} a skos:Concept ;", "  skos:inScheme :scheme ;", f"  skos:broader :{itf.notation} ;",
                f'  skos:notation "{code}" ;',
                *lit("skos:prefLabel", d.label_en, d.label_de),
                *lit("skos:definition", d.definition_en, d.definition_de),
                f'  pbs:interfaceGeometry "{d.geometry}" ;',
                "  pbs:interfaceFunction " + ", ".join(f"ifn:{FUNCTIONS[f][0]}" for f in d.functions) + " ;",
                f'  dcterms:identifier "{code}" .', "",
            ]
    return "\n".join(out).rstrip() + "\n"


def render_functions() -> str:
    out = [f"@prefix : <{FN_NS}> .", PREFIXES]
    out += header("InterfaceFunction", ("Interface functions", "Schnittstellenfunktionen"),
                  ("Functions a detail has to resolve where two elements meet. Required values stay in the project requirements.",
                   "Funktionen, die ein Detail an der Schnittstelle zweier Bauteile lösen muss. Anforderungswerte bleiben in den Projektanforderungen."),
                  None, [f[0] for f in FUNCTIONS.values()], "")
    for code, en, de, den, dde in FUNCTIONS.values():
        out += [f":{code} a skos:Concept ;", "  skos:inScheme :scheme ;", "  skos:topConceptOf :scheme ;",
                f'  skos:notation "{code}" ;', *lit("skos:prefLabel", en, de), *lit("skos:definition", den, dde),
                f'  dcterms:identifier "{code}" .', ""]
    return "\n".join(out).rstrip() + "\n"


def render_mapping() -> str:
    out = [f"@prefix if: <{IF_NS}> .", f"@prefix el: <{EL_NS}> .", PREFIXES,
           f"map:{MAP_ID} a dcterms:Dataset ;",
           *lit("dcterms:title", "Element interfaces to Elementplan elements mapping",
                "Mapping Bauteilschnittstellen zu Elementplan Bauteilen"),
           "  dcterms:references if:scheme, el:scheme ;", f'  dcterms:issued "{ISSUED}" ;',
           '  dcterms:description "Links each interface to the one or two elements that form it (pbs:interfaceElement; one value when an '
           'element meets another of the same kind) and each detail type to further elements usually shown in the detail '
           '(pbs:involvedElement). Regenerate with scripts/generate_interface_vocabulary.py."@en ;',
           '  dcterms:description "Verknüpft jede Schnittstelle mit dem oder den zwei Bauteilen, die sie bilden (pbs:interfaceElement; ein Wert, '
           'wenn zwei gleichartige Bauteile aufeinandertreffen), und jeden Detailtyp mit weiteren, üblicherweise im Detail gezeigten '
           'Bauteilen (pbs:involvedElement). Regenerieren mit scripts/generate_interface_vocabulary.py."@de .', ""]
    for itf in INTERFACES:
        pair = dict.fromkeys((itf.a, itf.b))
        out.append(f"if:{itf.notation} pbs:interfaceElement " + ", ".join(f"el:{c}" for c in pair) + " .")
        out += [f"if:{itf.detail_notation(d)} pbs:involvedElement " + ", ".join(f"el:{c}" for c in d.involved) + " ."
                for d in itf.details if d.involved]
        out.append("")
    return "\n".join(out).rstrip() + "\n"


def render_readme() -> str:
    n = sum(len(i.details) for i in INTERFACES)
    out = [
        "# Element interfaces and detail types", "",
        "Generated by `scripts/generate_interface_vocabulary.py` from `scripts/interface_data.py`. Do not edit by hand.", "",
        f"{len(INTERFACES)} interfaces, {n} detail types, {len(FUNCTIONS)} functions.", "",
        "## Structure", "",
        "| Level | Code | Example |", "|---|---|---|",
        "| Interface: two Elementplan elements | `IF-{A}-X-{B}` | `IF-WALL-EXT-X-WINDOW` |",
        "| Detail type: position at the interface | `DT-{A}-X-{B}-{POSITION}` | `DT-WALL-EXT-X-WINDOW-SILL` |",
        "| Project detail: detail type plus products | no code here | `DT-WALL-EXT-X-WINDOW-SILL` with `SWP-MASONRY`, `FaCP-RENDER-ETICS`, and a window product |",
        "", "## Rules", "",
        "1. Element codes come from the Elementplan vocabulary. The prefix `ARC-` is dropped inside interface codes.",
        "2. A pair has one code. The elements appear in Elementplan order.",
        "3. Where the host elements meet, the detail belongs to the host pair. Cladding, floor build-up, and other layers are involved elements. A covering forms its own pair only where the detail concerns the covering itself.",
        "4. Products do not create new codes. Valid products per element follow from `mapping/elementplan-elements-to-products.mapping.ttl`.",
        "5. `FURN` and `LAN-TREE` have no interfaces.",
        "", "## Functions", "", "| Code | English | Deutsch |", "|---|---|---|",
        *[f"| `{f[0]}` | {f[1]} | {f[2]} |" for f in FUNCTIONS.values()],
        "", "## Interfaces", "", "Each interface is listed once, under its first element.",
    ]
    for el in ELEMENTS:
        group = [i for i in INTERFACES if i.a == el.notation]
        if not group:
            continue
        out += ["", f"### {el.label_en} / {el.label_de} (`{el.notation}`)", "",
                "| Meets | Detail type | English | Deutsch | Geometry | Functions |", "|---|---|---|---|---|---|"]
        out += [f"| {ELEMENT_BY_CODE[i.b].label_en} | `{i.detail_notation(d)}` | {d.label_en} | {d.label_de} | {d.geometry} | "
                + ", ".join(FUNCTIONS[f][0].removeprefix("IFN-").lower() for f in d.functions) + " |"
                for i in group for d in i.details]
    return "\n".join(out) + "\n"


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true", help="Fail when committed files are stale.")
    args = parser.parse_args()
    errors = validate()
    outputs = {} if errors else {
        OUT_DIR / "element-interfaces.skos.ttl": render_interfaces(),
        OUT_DIR / "interface-functions.skos.ttl": render_functions(),
        OUT_DIR / "README.md": render_readme(),
        MAPPING_OUT: render_mapping(),
    }
    for path, text in outputs.items():
        if args.check:
            if not path.exists() or path.read_text(encoding="utf-8") != text:
                errors.append(f"stale: {path.relative_to(REPO_ROOT)}")
        else:
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_text(text, encoding="utf-8")
    for error in errors:
        print(f"ERROR: {error}", file=sys.stderr)
    if not errors:
        print(f"Interfaces OK: {len(INTERFACES)} interfaces, {sum(len(i.details) for i in INTERFACES)} detail types")
    return 1 if errors else 0


if __name__ == "__main__":
    raise SystemExit(main())
