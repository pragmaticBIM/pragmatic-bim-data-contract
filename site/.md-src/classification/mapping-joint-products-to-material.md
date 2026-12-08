# Joint products to material mapping

Source: [`abstract-joint-products-to-material.mapping.ttl`](sources/mapping-joint-products-to-material.ttl)

External target labels are not shipped in this repository; only codes and IRIs are shown.

## Dataset

- **description (de):** Ordnet abstrakte Anschlussprodukte dominanten Materialklassen zu. skos:closeMatch, wo eine Substanz in der Klasse überwiegt, skos:relatedMatch für Alternativen; Klassen, die in mehreren Substanzen erhältlich sind, haben nur relatedMatch.
- **description (en):** Maps abstract joint products to dominant-substance material classes. Uses skos:closeMatch where one substance is dominant in the class and skos:relatedMatch for alternatives; classes sold in several substances have relatedMatch only.
- **title (de):** Mapping abstrakter Anschlussprodukte nach Material
- **title (en):** Abstract joint products to material mapping

## Links

| Source | Relation | Targets |
| --- | --- | --- |
| `jtp:JTP-AIRTIGHT-TAPE` | `closeMatch` | `mat:MAT-PLA` |
| `jtp:JTP-ANCHOR` | `closeMatch` | `mat:MAT-MET-STL` |
| `jtp:JTP-ANCHOR` | `relatedMatch` | `mat:MAT-PLA` |
| `jtp:JTP-DECOUPLING-STRIP` | `closeMatch` | `mat:MAT-PLA` |
| `jtp:JTP-DECOUPLING-STRIP` | `relatedMatch` | `mat:MAT-INS` |
| `jtp:JTP-INSULATION-PIECE` | `closeMatch` | `mat:MAT-INS` |
| `jtp:JTP-INSULATION-PIECE` | `relatedMatch` | `mat:MAT-INS-MWO` |
| `jtp:JTP-INSULATION-PIECE` | `relatedMatch` | `mat:MAT-PLA` |
| `jtp:JTP-JOINT-FOAM` | `closeMatch` | `mat:MAT-PLA` |
| `jtp:JTP-JOINT-FOAM` | `relatedMatch` | `mat:MAT-INS` |
| `jtp:JTP-JOINT-WOOL` | `closeMatch` | `mat:MAT-INS` |
| `jtp:JTP-JOINT-WOOL` | `relatedMatch` | `mat:MAT-INS-MWO` |
| `jtp:JTP-METAL-COPING` | `closeMatch` | `mat:MAT-MET` |
| `jtp:JTP-METAL-COPING` | `relatedMatch` | `mat:MAT-MET-ALU` |
| `jtp:JTP-METAL-COPING` | `relatedMatch` | `mat:MAT-MET-STL` |
| `jtp:JTP-METAL-SILL` | `closeMatch` | `mat:MAT-MET` |
| `jtp:JTP-METAL-SILL` | `relatedMatch` | `mat:MAT-MET-ALU` |
| `jtp:JTP-METAL-SILL` | `relatedMatch` | `mat:MAT-MET-STL` |
| `jtp:JTP-MORTAR-BED` | `relatedMatch` | `mat:MAT-CONC` |
| `jtp:JTP-OTH` | `closeMatch` | `mat:MAT-OTH` |
| `jtp:JTP-REVEAL-LINING` | `relatedMatch` | `mat:MAT-GYP` |
| `jtp:JTP-REVEAL-LINING` | `relatedMatch` | `mat:MAT-WOD` |
| `jtp:JTP-SCREW` | `closeMatch` | `mat:MAT-MET-STL` |
| `jtp:JTP-SEALANT` | `closeMatch` | `mat:MAT-PLA` |
| `jtp:JTP-SUPPORT-BLOCK` | `relatedMatch` | `mat:MAT-PLA` |
| `jtp:JTP-SUPPORT-BLOCK` | `relatedMatch` | `mat:MAT-WOD` |
| `jtp:JTP-WATERPROOFING-STRIP` | `relatedMatch` | `mat:MAT-ASP` |
| `jtp:JTP-WATERPROOFING-STRIP` | `relatedMatch` | `mat:MAT-PLA` |
| `jtp:JTP-WEATHER-TAPE` | `closeMatch` | `mat:MAT-PLA` |
| `jtp:JTP-WINDOW-BOARD` | `relatedMatch` | `mat:MAT-MSN` |
| `jtp:JTP-WINDOW-BOARD` | `relatedMatch` | `mat:MAT-WOD` |
