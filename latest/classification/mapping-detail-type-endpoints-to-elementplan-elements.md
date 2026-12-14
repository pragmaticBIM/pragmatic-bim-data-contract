# Detail-type endpoints to Elementplan elements mapping

Source: [`detail-type-endpoints-to-elementplan-elements.mapping.ttl`](sources/mapping-detail-type-endpoints-to-elementplan-elements.ttl)

External target labels are not shipped in this repository; only codes and IRIs are shown.

## Dataset

- **description (de):** Ordnet DT-*-Endpunkt-Token den pragmaticBIM Elementplan-Bauteilkonzepten zu. Assemblies in ConstructionDetail-Saetzen sollen die passenden Referenz-Bauteil-IDs verwenden (z. B. WALL-EXT → architecture-wall-exterior). WALL-INT deckt tragende und nichttragende Innenwaende ab.
- **description (en):** Maps DT-* endpoint tokens to pragmaticBIM Elementplan element concepts. Assemblies in ConstructionDetail records should use the matching Reference element ids (for example WALL-EXT → architecture-wall-exterior). WALL-INT covers both load-bearing and non-load-bearing interior walls.
- **title (de):** Mapping Detail-Typ-Endpunkte zu Elementplan-Bauteilen
- **title (en):** Detail-type endpoints to Elementplan elements mapping

## Links

| Source | Relation | Targets |
| --- | --- | --- |
| `dt:EP-DOOR` | `relatedMatch` | `el:DOOR` |
| `dt:EP-FOOTING` | `relatedMatch` | `el:ARC-FOOTING` |
| `dt:EP-ROOF-FLAT` | `relatedMatch` | `el:ARC-ROOF-FLAT` |
| `dt:EP-ROOF-PITCH` | `relatedMatch` | `el:ARC-ROOF-PITCH` |
| `dt:EP-SLAB-BASE` | `relatedMatch` | `el:ARC-SLAB-BASE` |
| `dt:EP-SLAB-FLOOR` | `relatedMatch` | `el:ARC-SLAB-FLOOR` |
| `dt:EP-WALL-CLAD-EXT` | `relatedMatch` | `el:ARC-WALL-CLAD-EXT` |
| `dt:EP-WALL-EXT` | `relatedMatch` | `el:ARC-WALL-EXT` |
| `dt:EP-WALL-INT` | `relatedMatch` | `el:ARC-WALL-INT` |
| `dt:EP-WALL-INT` | `relatedMatch` | `el:ARC-WALL-INT-LB` |
| `dt:EP-WINDOW` | `relatedMatch` | `el:WINDOW` |
