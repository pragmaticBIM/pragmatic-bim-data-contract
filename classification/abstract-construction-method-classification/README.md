# Construction methods

How a product class is built on site: an ordered graph of steps that turns site
preconditions into a finished element. A method links the **product** that names the
construction type (`SWP-DRYWALL`, …) to the **element** it produces
(`architecture-wall-interior`, …).

**Source of truth:** the [pragmaticBIM Reference](https://github.com/pragmaticBIM/pragmaticBIM-reference)
`construction-methods/` folder (Elementplan `ConstructionMethod` records). This
directory only holds the generated SKOS index. Trades and tolerances stay in this
contract as classifications.

Methods exist only for active, top-level product classes that crews actually build.
`*-OTH` fallbacks, `*-SPECIAL` catch-alls, deprecated notations, and LCA layer children
get no method. One product can carry several method variants (for example single-stud
and double-stud drywall); each variant is its own method.

## Files

| Path | Role |
|------|------|
| *(Reference)* `construction-methods/*.yaml` | Source of truth (Elementplan `ConstructionMethod`) |
| *(Reference)* `construction-methods/_site-gates.yaml` | Shared preconditions a method may `require` |
| `construction-methods.skos.ttl` | Generated SKOS index (ids, labels, step sequence) |
| `../mapping/construction-methods-to-products.mapping.ttl` | Generated: method to product |
| `../mapping/construction-methods-to-elements.mapping.ttl` | Generated: method to result and added elements |

Trades and tolerances referenced by steps live in `../abstract-trade-classification/`
and `../abstract-tolerance-classification/`.

After editing a method in the Reference, run from this repo (with the Reference
checkout next to it, or `PBS_REFERENCE_PATH` set):

```
python scripts/generate_construction_method_vocabulary.py
python scripts/sync_site.py
```

`--check` validates the Reference YAML and fails if the generated TTL is stale.
