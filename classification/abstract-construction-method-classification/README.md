# Construction methods

How a product class is built on site: an ordered graph of steps that turns site
preconditions into a finished element. A method links the **product** that names the
construction type (`SWP-DRYWALL`, …) to the **element** it produces
(`element/architecture-wall-interior`, …).

Methods exist only for active, top-level product classes that crews actually build.
`*-OTH` fallbacks, `*-SPECIAL` catch-alls, deprecated notations, and LCA layer children
get no method. One product can carry several method variants (for example single-stud
and double-stud drywall); each variant is its own method.

Covered: wall and slab separators, foundations, floor, wall, ceiling, facade, and roof
coverings, doors, windows, columns, beams, stairs, railings, and MEP units and
terminals. Not covered: site facilities (temporary works) and outdoor floor surface
permeability classes.

## Files

| Path | Role |
|------|------|
| `methods/*.yaml` | Source of truth: either one method per file (file stem = method id) or a family file |
| `site-gates.yaml` | Shared preconditions a method may `require` without producing them |
| `construction-methods.skos.ttl` | Generated SKOS index (ids, labels, step sequence) |
| `../mapping/construction-methods-to-products.mapping.ttl` | Generated: method to product |
| `../mapping/construction-methods-to-elements.mapping.ttl` | Generated: method to result and added elements |

Trades and tolerances referenced by steps live in `../abstract-trade-classification/`
and `../abstract-tolerance-classification/`.

After editing a method, run:

```
python scripts/generate_construction_method_vocabulary.py
python scripts/sync_site.py
```

`--check` validates the YAML and fails if the generated TTL is stale.

## Method fields

| Field | Required | Meaning |
|-------|----------|---------|
| `id` | yes | `method/{english-kebab}`; equals the file stem |
| `label` | yes | `{en, de, fr, it}` |
| `definition` | yes | `{en, de, fr, it}` |
| `product` | yes | Primary product, `product/{notation in lower case}`; must be an active concept |
| `trade` | yes | Trade that leads the method (trade identifier) |
| `result` | yes | Element CURIE or list of element CURIEs the method produces; `[]` when the reference has no element yet |
| `steps` | yes | Ordered list of steps (at least one) |

## Family files

A family file groups the methods of one product family (for example
`methods/facade-coverings.yaml`). It has two top-level keys:

- `templates`: steps shared by several methods, each defined once as a YAML anchor (`&name`).
- `methods`: the list of methods.

A method reuses a template unchanged with `- *name`, or overrides single fields with a
merge key:

```yaml
steps:
  - *brackets
  - <<: *cladding
    adds: [product/facp-hpl-panel]
```

The generator sees the expanded steps, so the same validation rules apply.

## Step fields

| Field | Required | Meaning |
|-------|----------|---------|
| `id` | yes | Kebab-case, unique within the method |
| `label` | yes | `{en, de, fr, it}` |
| `requires` | yes | States that must exist before the step starts |
| `produces` | yes | States the step creates; unique within the method |
| `adds` | no | Element or product CURIEs the step brings into the building |
| `trades` | no | Trades working in this step besides the leading trade |
| `checklist` | no | List of `{en, de, fr, it}` items checked when the step is done |
| `tolerances` | no | Tolerance identifiers measured at the end of the step |
| `hold_point` | no | `{en, de, fr, it}`: inspection that must pass before the next step |
| `meets` | no | Requirement CURIEs (`requirement/{norm}[-{clause}]`) verified in this step |

States are local to the method. Each `requires` entry must be produced by an earlier
step or be listed in `site-gates.yaml`. Requirement CURIEs are opaque references until
a norm-clause vocabulary exists.

## Example

```yaml
id: method/drywall-partition-single-stud
product: product/swp-drywall
trade: drywall
result: element/architecture-wall-interior
steps:
  - id: frame
    requires: [rough-construction-dry]
    adds: [product/swp-drywall]
    produces: [frame-standing]
    tolerances: [verticality]
  - id: services
    requires: [frame-standing]
    trades: [electrical, plumbing]
    produces: [services-installed]
```
