# Classification

SKOS vocabularies, mapping bridges, and reference diagrams for the data contract
`Classification` slot (`classification_scheme`, `classification_code`,
`classification_uri`, …).

- **classifications** — abstract vocabularies and crosswalks to project code lists
- **diagrams** — generated hierarchy and overview views (see [Presentation visualizations](#presentation-visualizations))

**License:** CC-BY-4.0 — sourced from [pragmatic-bim-public-rules](https://github.com/simondilhas/pragmatic-bim-public-rules).

## Layout

```
classification/
├── abstract-room-classification/       # SKOS + JSON — space activity (area) vocabulary
├── abstract-room-name-classification/  # SKOS — normalized room name types
├── abstract-metric-definition/         # SKOS — building-level area, volume, count metrics
├── abstract-ratio-definition/          # SKOS — dimensionless building KPIs
├── abstract-separator-classification/  # SKOS — wall and slab separator roles
├── abstract-connector-classification/  # SKOS — physical connection types (door, window, duct, …)
├── abstract-roles/                     # SKOS + YAML
├── abstract-document-function/         # SKOS
├── abstract-material-classification/   # SKOS
├── abstract-covering-product-classification/  # SKOS — floor, wall, ceiling, facade, roof covering products
├── abstract-foundation-product-classification/  # SKOS — foundation products
├── abstract-site-setup-classification/  # SKOS — temporary site facility products
├── abstract-site-condition-classification/  # SKOS — site conditions (legal limits, access, utility connections, design intent, existing, construction)
├── abstract-separator-product-classification/  # SKOS — wall and slab separator products
├── abstract-connector-product-classification/  # SKOS — door and window connector products
├── abstract-member-product-classification/  # SKOS — column, beam, stair, railing products
├── abstract-joint-product-classification/  # SKOS — products at junctions: joint fillings, tapes, sealants, flashings, fixings
├── abstract-construction-method-classification/  # generated SKOS — construction methods (YAML lives in the Reference)
├── abstract-trade-classification/      # SKOS — construction trades used by method steps
├── abstract-tolerance-classification/  # SKOS — tolerance kinds measured in method steps
├── abstract-mep-product-classification/  # SKOS — MEP unit and terminal products
├── abstract-usecase-classification/    # SKOS — project lifecycle use cases
├── abstract-person-relationship-classification/  # SKOS — CRM person relationship predicates
├── abstract-topic-classification/      # SKOS — general person interests for CRM/LLM extraction
├── abstract-company-sector-classification/  # SKOS — industry sectors for company classification
├── abstract-domain-classification/     # SKOS — BIM discipline domains (ARC, STR, MEP)
├── abstract-model-classification/      # SKOS — BIM discipline-model types (Fachmodelle)
├── abstract-use-classification/        # SKOS — building uses (Nutzungen), one per gross volume
├── abstract-cost-classification/       # SKOS — cost project types and life-cycle cost groups (Hochbau + Tiefbau)
├── pragmaticbim-elementplan-classification/  # SKOS — cost-relevant Elementplan elements with reference quantity
└── mapping/                            # bridge TTL files
```

| Path | Role |
|------|------|
| `abstract-room-classification/` | Building space and activity vocabulary |
| `abstract-room-name-classification/` | Normalized abstract room name types |
| `abstract-metric-definition/` | Building-level area, volume, and count metrics |
| `abstract-ratio-definition/` | Dimensionless building KPIs (quotients of metrics) |
| `abstract-separator-classification/` | Wall and slab separator roles |
| `abstract-connector-classification/` | Functional connection types (electrical, access, ventilation, …) |
| `abstract-roles/` | Workflow participant roles |
| `abstract-document-function/` | Document function vocabulary |
| `abstract-material-classification/` | Abstract material categories |
| `abstract-covering-product-classification/` | Floor, wall, ceiling, facade, and roof covering product types |
| `abstract-foundation-product-classification/` | Foundation product types (raft, strip, pile, slab-on-grade, …) |
| `abstract-site-setup-classification/` | Temporary site facility products (crane, enclosure, logistics surfaces, accommodation, site services) |
| `abstract-site-condition-classification/` | Site conditions a site sets for a project: legal limits (building line, setbacks, easements), access, utility connections (water, wastewater, electricity, telecom, gas, thermal networks), design intent, existing buildings and trees, construction access and logistics area. Type only; fact, constraint, or requirement status and source stay on the item |
| `abstract-separator-product-classification/` | Wall and slab separator product types (interior/exterior via wall role classification) |
| `abstract-connector-product-classification/` | Door and window connector product types (interior/exterior via BKP context) |
| `abstract-member-product-classification/` | Column, beam, stair, and railing product types (material or infill based) |
| `abstract-joint-product-classification/` | Product types used where two elements meet (joint fillings, tapes, sealants, flashings, linings, fixings); referenced by the parts of construction details. No data sheets in the Reference yet |
| `abstract-mep-product-classification/` | MEP unit (producer/converter) and terminal (end device) product types |
| `abstract-construction-method-classification/` | How a product class is built on site. Method YAML lives in the pragmaticBIM Reference (`construction-methods/`); this folder holds the generated SKOS index and mappings from `scripts/generate_construction_method_vocabulary.py`. Methods exist only for active top-level products, not for `*-OTH`, `*-SPECIAL`, deprecated, or LCA layer concepts; site facility products are not covered. See [its README](abstract-construction-method-classification/README.md) |
| `abstract-trade-classification/` | Construction trades (Gewerke) that lead a method or work in a step |
| `abstract-tolerance-classification/` | Kinds of dimensional deviation measured at the end of a step (verticality, flatness, …); limit values stay in the project specification |
| `abstract-usecase-classification/` | Project lifecycle use cases (ordering, design, QA, construction, handover, operation, deconstruction) |
| `abstract-person-relationship-classification/` | CRM person relationship predicates (knows, works_at, key account manager, has_interest, …) |
| `abstract-topic-classification/` | General person interests (music, sport, travel, …) for CRM stories and LLM extraction |
| `abstract-company-sector-classification/` | Industry and sector taxonomy for classifying organizations in CRM |
| `abstract-domain-classification/` | BIM discipline domains (architecture, structural, MEP) used as file-name prefix |
| `abstract-model-classification/` | BIM discipline-model types (Fachmodelle) used as file-name model token |
| `abstract-use-classification/` | Building uses (Nutzungen) such as housing, retail, or parking; each gross volume carries exactly one use |
| `abstract-cost-classification/` | Open cost structure: project types (`CPT-*`, buildings and civil works) and life-cycle cost groups (`CG-*`, categories → groups → sub-groups), numbering aligned with ICMS 3; generated by `scripts/generate_cost_group_vocabulary.py` |
| `pragmaticbim-elementplan-classification/` | Cost-relevant pragmaticBIM Elementplan elements, each with one reference quantity and price unit |
| `mapping/` | Crosswalks from abstract concepts to external code lists (SIA, D0165, BKP, …) |

## Product classes and data sheets

The product vocabularies identify each product class: notation, label, a short `skos:definition` of what it is, hierarchy, IFC class, and the mapping bridges to KBOB, BKP and materials. They carry no tender text. The data sheet of each top concept (name in four languages, tender text, application notes) lives in the [pragmaticBIM Reference](https://github.com/pragmaticBIM/pragmaticbim-reference/tree/main/products), one file per notation, and the classification docs link to it.

### Notation language

`skos:notation` (and matching concept local names) use **English** UPPER-KEBAB tokens only: `{PREFIX}-{ENGLISH}[-{VARIANT}…]`. Bilingual human text stays on `prefLabel` / `definition` / `scopeNote` (`@en` / `@de`). `dcterms:identifier` is English kebab-case for reference data sheets.

Allowed non-word tokens: English industry abbreviations already used in these schemes (`INSITU`, `PRECAST`, `PREFAB`, `RC`, `CLT`, …), envelope LCA suffixes (`INS`, `SUB`, `FIN`, …), and documented MEP discipline codes (`ELEC`, `VENT`, `FW`, `WW`, …). Do not encode German/DACH trade words (`ORTBETON`, `LEICHTBAU`, `HOLZ`, `LEHM`, `WDVS`, `HBV`, `GLZ`, `BLT`, …) in notation — put those in `@de` labels only.

Renames keep the old concept with `owl:deprecated` + `dcterms:isReplacedBy` pointing at the English replacement.

## Mapping bridges

| File | Links |
|------|-------|
| `mapping/connection-functional-to-physical-type.mapping.ttl` | Connection functional types → ConnectionPhysicalType enum values |
| `mapping/mep-product-to-connection-functional-type.mapping.ttl` | MEP unit and terminal products → ConnectionFunctionalType disciplines |
| `mapping/mep-product-to-ifc-class.mapping.ttl` | MEP unit and terminal products → IFC entity class hints |
| `mapping/elementplan-elements-to-products.mapping.ttl` | Elementplan elements → product scheme that differentiates them for pricing, plus fallback product |
| `mapping/abstract-site-conditions-to-site-facility-products.mapping.ttl` | Construction site conditions (access, logistics area) → site facility products typically placed in them |
| `mapping/abstract-site-conditions-to-connection-functional-type.mapping.ttl` | Utility connections of the site (water, wastewater, electricity, …) → connection functional type of the medium |
| `mapping/separator-role-to-space-activity.mapping.ttl` | Abstract separator roles → space activity |
| `mapping/abstract-room-classification-to-d0165.mapping.ttl` | Space activity → SIA D0165 area codes |
| `mapping/d0165-to-abstract-room-classification.mapping.ttl` | D0165 → space activity (reverse) |
| `mapping/abstract-room-classification-to-sia416.mapping.ttl` | Space activity → SIA 416 area classes |
| `mapping/abstract-room-name-to-space-activity.mapping.ttl` | Room name → space activity |
| `mapping/room-name-notation-v1-to-v2.mapping.ttl` | Mnemonic v1 room name codes → numeric v2 codes |
| `mapping/armasuisse-room-name-to-abstract-room-name.mapping.ttl` | armasuisse Raumliste → abstract room names |
| `mapping/outdoor-floor-surfaces-to-outdoor-room-name.mapping.ttl` | Outdoor floor surfaces (AOF) → outdoor room names (RN-OUT-*) |
| `mapping/roof-covering-products-to-outdoor-room-name.mapping.ttl` | Roof covering products (RCP) → outdoor room names on flat roofs (RN-OUT-*) |
| `mapping/abstract-covering-products-to-material.mapping.ttl` | Abstract covering products → dominant material classes |
| `mapping/abstract-roles-to-bkp.mapping.ttl` | Workflow roles → BKP cost lines |
| `mapping/abstract-model-to-domain.mapping.ttl` | Discipline-model types → domain (ARC / STR / MEP) |
| `mapping/abstract-use-to-space-activity.mapping.ttl` | Building uses → space activity |
| `mapping/abstract-use-to-sia416.mapping.ttl` | Building uses → SIA 416 area class of the gross volume |
| `mapping/abstract-use-to-sia380-1.mapping.ttl` | Building uses → SIA 380/1 building categories I–XII |
| `mapping/abstract-model-to-bkp-delivered-by.mapping.ttl` | Discipline-model types → BKP Honorar lines (planner who delivers the model) |
| `mapping/abstract-model-to-bkp-delivered-from.mapping.ttl` | Discipline-model types → BKP construction cost groups (works the model content is taken from) |
| `mapping/kbob-document-types-to-document-function.mapping.ttl` | KBOB/IPB document type catalogue → abstract document function classes |
| `mapping/abstract-material-to-uniclass-ma.mapping.ttl` | Abstract material → Uniclass Ma |
| `mapping/abstract-metric-to-sia416.mapping.ttl` | Abstract building metrics → SIA 416 |
| `mapping/abstract-metric-to-din277.mapping.ttl` | Abstract building metrics → DIN 277 |
| `mapping/abstract-metric-to-iso9836.mapping.ttl` | Abstract building metrics → ISO 9836 |
| `mapping/abstract-metric-to-rics-ipms.mapping.ttl` | Abstract building metrics → RICS IPMS |
| `mapping/abstract-ratio-to-sia416.mapping.ttl` | Abstract building ratios → SIA 416 quotients |
| `mapping/qto-buccaneer-to-abstract-metric.mapping.ttl` | qto_buccaneer metric keys → abstract metrics (guideline) |
| `mapping/qto-buccaneer-to-abstract-ratio.mapping.ttl` | qto_buccaneer ratio keys → abstract ratios (guideline) |
| `mapping/abstract-covering-products-to-bkp.mapping.ttl` | Abstract covering products → BKP 281/282/283 (Ausbau 2) and 215.5/226/227 (facade, Rohbau 2) |
| `mapping/abstract-covering-products-to-din276.mapping.ttl` | Abstract covering products → DIN 276:2018 Kostengruppen (e.g. `353`, `345`, `335`) by reference |
| `mapping/abstract-covering-products-to-onorm-b1801.mapping.ttl` | Abstract covering products → ÖNORM B 1801-1 Leistungsgliederung (e.g. `4.H11`, `4.H44`) by reference |
| `mapping/abstract-foundation-products-to-bkp.mapping.ttl` | Abstract foundation products → BKP 211.5 / 17x (Fundation, Sicherung, Abdichtung) |
| `mapping/abstract-foundation-products-to-din276.mapping.ttl` | Abstract foundation products → DIN 276:2018 Kostengruppen (e.g. `322`, `323`, `325`) by reference |
| `mapping/abstract-foundation-products-to-onorm-b1801.mapping.ttl` | Abstract foundation products → ÖNORM B 1801-1 Leistungsgliederung (e.g. `2.H07`, `2.H04`) by reference |
| `mapping/abstract-roof-covering-products-to-bkp.mapping.ttl` | Abstract roof covering products → BKP 224.0 / 224.1 / 222 (Rohbau 2) |
| `mapping/abstract-roof-covering-products-to-din276.mapping.ttl` | Abstract roof covering products → DIN 276:2018 Kostengruppen (e.g. `363`, `442`) by reference |
| `mapping/abstract-roof-covering-products-to-onorm-b1801.mapping.ttl` | Abstract roof covering products → ÖNORM B 1801-1 Leistungsgliederung (e.g. `2.H09`, `3.H51`) by reference |
| `mapping/abstract-mep-products-to-bkp.mapping.ttl` | Abstract MEP unit and terminal products → BKP 23 / 24 / 25 building services cost lines |
| `mapping/abstract-mep-products-to-din276.mapping.ttl` | Abstract MEP products → DIN 276:2018 Kostengruppen (e.g. `421`, `431`, `444`) by reference |
| `mapping/abstract-mep-products-to-onorm-b1801.mapping.ttl` | Abstract MEP products → ÖNORM B 1801-1 Leistungsgliederung (e.g. `3.H41`, `3.H51`) by reference |
| `mapping/abstract-separator-products-to-material.mapping.ttl` | Abstract separator products → dominant material classes |
| `mapping/abstract-separator-products-to-bkp.mapping.ttl` | Abstract separator products → BKP 211–215 / 277 cost lines |
| `mapping/abstract-separator-products-to-din276.mapping.ttl` | Abstract separator products → DIN 276:2018 Kostengruppen (e.g. `331`, `341`, `351`) by reference |
| `mapping/abstract-separator-products-to-onorm-b1801.mapping.ttl` | Abstract separator products → ÖNORM B 1801-1 Leistungsgliederung (e.g. `2.H07`, `4.H39`) by reference |
| `mapping/abstract-connector-products-to-material.mapping.ttl` | Abstract door and window connector products → dominant material classes |
| `mapping/abstract-joint-products-to-material.mapping.ttl` | Abstract joint products → dominant material classes |
| `mapping/abstract-joint-products-to-kbob-ecobilans.mapping.ttl` | Abstract joint products → KBOB ecobilans rows of possible substances |
| `mapping/abstract-connector-products-to-bkp.mapping.ttl` | Abstract door and window connector products → BKP 221.x / 272 / 273 / 224 cost lines |
| `mapping/abstract-connector-products-to-din276.mapping.ttl` | Abstract connector products → DIN 276:2018 Kostengruppen (e.g. `334`, `344`, `362`) by reference |
| `mapping/abstract-connector-products-to-onorm-b1801.mapping.ttl` | Abstract connector products → ÖNORM B 1801-1 Leistungsgliederung (e.g. `2.H36`, `2.H37`) by reference |
| `mapping/kbob-ecobilans-baumat.skos.ttl` | KBOB ecobilans Baumaterialien vocabulary (row notations and IRIs; generated from Excel) |
| `mapping/kbob-ecobilans-layer-recipes.json` | Default layer quantity rules for composite product carbon decomposition |
| `mapping/abstract-floor-covering-products-to-kbob-ecobilans.mapping.ttl` | Abstract floor covering products → KBOB ecobilans Baumaterialien rows |
| `mapping/abstract-wall-covering-products-to-kbob-ecobilans.mapping.ttl` | Abstract wall covering products → KBOB ecobilans Baumaterialien rows |
| `mapping/abstract-ceiling-covering-products-to-kbob-ecobilans.mapping.ttl` | Abstract ceiling covering products → KBOB ecobilans Baumaterialien rows |
| `mapping/abstract-facade-covering-products-to-kbob-ecobilans.mapping.ttl` | Abstract facade covering products → KBOB ecobilans Baumaterialien rows |
| `mapping/abstract-roof-covering-products-to-kbob-ecobilans.mapping.ttl` | Abstract roof covering products → KBOB ecobilans Baumaterialien rows |
| `mapping/abstract-wall-separator-products-to-kbob-ecobilans.mapping.ttl` | Abstract wall separator products → KBOB ecobilans Baumaterialien rows |
| `mapping/abstract-slab-separator-products-to-kbob-ecobilans.mapping.ttl` | Abstract slab separator products → KBOB ecobilans Baumaterialien rows |
| `mapping/abstract-window-connector-products-to-kbob-ecobilans.mapping.ttl` | Abstract window connector products → KBOB ecobilans Baumaterialien rows |
| `mapping/abstract-door-connector-products-to-kbob-ecobilans.mapping.ttl` | Abstract door connector products → KBOB ecobilans Baumaterialien rows |
| `mapping/abstract-cost-groups-to-icms.mapping.ttl` | Cost project types and cost groups → ICMS 3 codes (by reference) |
| `mapping/abstract-cost-groups-to-ebkp-h.mapping.ttl` | Cost groups → eBKP-H (SN 506 511) codes, e.g. `C01.01` (by reference) |
| `mapping/abstract-cost-groups-to-ebkp-t.mapping.ttl` | Cost groups → eBKP-T (SN 506 512) codes, e.g. `M01` (by reference) |
| `mapping/person-relationship-type-to-target-kind.mapping.ttl` | Person relationship predicates → PersonRelationship target slot (related_person, related_company, related_topic) |
| `mapping/construction-methods-to-products.mapping.ttl` | Construction methods → product class they build (generated) |
| `mapping/construction-methods-to-elements.mapping.ttl` | Construction methods → reference elements they produce and add (generated) |

Bridge files reference external IRIs by code. Full proprietary KBOB vocabularies and LCA indicator values are **not** redistributed in this repository — only row notations, concept IRIs, and mapping links. Obtain indicator values from the official KBOB ecobilans dataset. Product scheme nodes declare the mapping bridge via `dcterms:references` (see covering, separator, and window connector product vocabularies).

Local authoring may use a gitignored JSON extract under `temp/` to validate mapping notations; do not commit KBOB workbook or JSON extracts.

The same rule applies to cost standards. ICMS (copyright ICMS Coalition), eBKP-H and eBKP-T (CRB) are referenced by code only through `skos:exactMatch`, `skos:closeMatch`, `skos:broadMatch`, `skos:narrowMatch` and `skos:relatedMatch` from the open `CG-*` cost groups; no titles, definitions or reference quantities are redistributed. Licence holders resolve the codes against their own copy. Reference extracts used to verify notations live under the gitignored `temp/cost-standards/`. Edit [`scripts/cost_group_data.py`](../scripts/cost_group_data.py) and run `python scripts/generate_cost_group_vocabulary.py` instead of editing the generated TTL.

Product-class bridges to **DIN 276:2018** (DIN) and **ÖNORM B 1801-1:2022** Leistungsgliederung (Austrian Standards) follow the same code-only rule: notations via `skos:closeMatch` / `skos:relatedMatch` only; no standard titles or definitions are redistributed. ÖNORM IRI local names encode the dot as underscore (e.g. `onorm1801:2_H07` = `2.H07`).

## Subsystem product classification

Envelope products (facade `FaCP-*`, roof `RCP-*`, foundation `FDP-*`) follow a **subsystem model**: assign **one parent topConcept** per element. That code drives baseline cost as a bundled installation. Internal layer narrowers (`*-INS`, `*-SUB`, `*-FIN`, and legacy suffixes such as `*-RENDER`, `*-MEM`, `*-FRAME`) are **LCA decomposition only** — not user-assignable product classifications.

| Slot | Scheme | Required? | Drives cost? | Example |
|------|--------|-----------|--------------|---------|
| `classification_code` (primary) | Envelope product | Yes | Yes — whole subsystem | `FaCP-PREFAB-MODULAR-METAL` |
| LCA layer narrowers | Same envelope scheme | No | No — carbon only | `FaCP-RENDER-ETICS-INS` |
| `material_category` or 2nd `classifications[]` | `abstract-material-classification` | Optional | No alone | `MAT-INS-MWO` |

**Carbon patterns:**

- **Bundled** — single KBOB row on the parent (e.g. `FaCP-PREFAB-MODULAR-METAL`, pitched roof tiles).
- **Layer recipe sum** — parent + `mapping/kbob-ecobilans-layer-recipes.json` decomposes into internal layers (e.g. `FaCP-RENDER-ETICS`, `RCP-FLAT-BITUMEN`).

**Generic internal layer roles** (new systems): `-INS` (insulation), `-SUB` (substructure/frame), `-FIN` (finish/cladding/membrane). Legacy suffixes remain unchanged.

**`MAT-INS*` usage:** tags dominant **substance**, not envelope product type. Pair with a parent subsystem code when material is known. Use alone only as an early-design fallback when the system type is not yet known — resolve to a parent product before cost sign-off. Layer `-INS` narrowers map to `MAT-INS*` via [`abstract-covering-products-to-material.mapping.ttl`](mapping/abstract-covering-products-to-material.mapping.ttl).

**Assignment decision tree:**

```
Known subsystem type (ETICS / FaCP-RENDER-ETICS, prefab metal, bitumen flat roof, raft foundation)?
  YES → classification_code = parent FaCP-* / RCP-* / FDP-*
        cost = parent baseline entry
        carbon = direct (bundled) OR layer_recipe_sum (composite)
        optional: material_category = MAT-INS* if substance known

Only material known, no system?
  YES → material_category = MAT-INS* (early design fallback)
        resolve to parent product before cost sign-off

BIM models separate insulation layer element?
  Prefer inherit parent subsystem from assembly/context;
  do NOT assign layer notation as primary classification_code
```

Do **not** use `MAT-INS` as primary `classification_code` on boundary elements when a subsystem parent exists. Do **not** add standalone assignable insulation topConcepts (e.g. generic roof insulation) — insulation belongs under the parent subsystem or as optional material metadata.

## MEP product classification

MEP unit (`MUP-*`) and terminal (`MTP-*`) products classify generating/converting plant and end devices on `Equipment`. They align with `SystemType.unit` and `SystemType.terminal` when elements are grouped in `IfcSystem`.

| Slot | Scheme | Required? | Example |
|------|--------|-----------|---------|
| `classifications[].classification_code` | `AbstractMepUnitProduct` or `AbstractMepTerminalProduct` | When product type is known | `MUP-VENT-AHU` |
| `equipment_type` | PBS enum | Yes (IFC-derived) | `hvac`, `electrical`, `plumbing`, `fire_safety`, `controls` |
| Parent `System.system_type` | PBS enum | When grouped in `IfcSystem` | `unit` vs `terminal` |
| Parent system functional context | Via system assignment | Validates discipline | ventilation system → `MUP-VENT-*` / `MTP-VENT-*` |

**Validation rule (documented, not enforced in schema yet):** the discipline token in `MUP-*` / `MTP-*` notation must be compatible with the parent system's `ConnectionFunctionalType` (via [`mep-product-to-connection-functional-type.mapping.ttl`](mapping/mep-product-to-connection-functional-type.mapping.ttl)). `MTP-FIRE-*` cross-cutting terminals are exempt — discipline is inherited from the inline host system.

**Notation:** `{PREFIX}-{DISC}-{PRODUCT}` where `PREFIX` is `MUP` or `MTP`, and `DISC` is `ELEC`, `DATA`, `VENT`, `HEAT`, `COOL`, `FW`, `WW`, `SM`, or `FIRE` (terminals only, cross-cutting).

IFC ingestion hints: [`mep-product-to-ifc-class.mapping.ttl`](mapping/mep-product-to-ifc-class.mapping.ttl).

## Room name notation (v2)

Building space name classification uses a three-level numeric code (similar to D0165 / Uniclass):

| Level | Pattern | Example | Assignable on `IfcSpace` |
|-------|---------|---------|--------------------------|
| Category | `RN-{CC}` | `RN-03` Circulation | No |
| Subgroup | `RN-{CC}-{GG}` | `RN-03-10` Horizontal circulation | No |
| Leaf | `RN-{CC}-{GG}-{LL}` | `RN-03-10-01` Corridor | Yes (`SpaceNameType`) |

- Source of truth: [`scripts/room_name_data.py`](../scripts/room_name_data.py)
- Regenerate SKOS, enum, and mappings: `python scripts/generate_room_name_vocabulary.py`
- v1 mnemonic codes (`RN-CIR-COR`, …) map to v2 via [`mapping/room-name-notation-v1-to-v2.mapping.ttl`](mapping/room-name-notation-v1-to-v2.mapping.ttl)
- Concept IRIs (`RN_CIR_COR`, …) are stable; only notation and enum keys changed

## Published documentation

Human-readable reference docs are generated from the SKOS and mapping TTL files:

- **Live site:** [schema.pragmaticbim.ch/classification](https://schema.pragmaticbim.ch/classification/)
- **Regenerate locally:** `python scripts/build_classification_docs.py` (or `python scripts/build_site.py` for schema + classifications)
- **Catalog:** [`catalog.yaml`](catalog.yaml) lists vocabularies and mappings included in the docs

Abstract product **unit prices** are a separate cost enrichment layer keyed by SKOS product notation from the vocabularies above. That layer (LinkML module, price data, and reference cost model) is unpublished working material and lives outside the contract under `temp/cost/`.

CI validates that committed `site/.md-src/classification/` matches the TTL sources (`schema-generation.yml`).

## Presentation visualizations

Generate interactive and static views from the repo root:

```bash
python classification/scripts/visualize.py
```

Outputs land in `classification/out/`:

| File | Use |
|------|-----|
| `room-hierarchy.html` | Full-screen sunburst (offline, no CDN); best for live presentation |
| `room-tree.svg` | Static tree for PowerPoint / Keynote / PDF |
| `room-hierarchy.mmd` | Mermaid source for Markdown-based slides |
| `classification-overview.html` | Room + separator vocabs + role→space mapping table |

Room-only (no separator/mapping pages):

```bash
python classification/scripts/visualize.py --room-only
```

## Related

- [`contract/README.md`](../contract/README.md) — data contract schema and `Classification` slot definition
- [`contract/mapping/README.md`](../contract/mapping/README.md) — IFC ingestion populates `classifications[]` from `IfcRelAssociatesClassification`
