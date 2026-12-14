# Construction detail type classification

Source: [`detail-types.skos.ttl`](sources/detail-type.ttl)

## Scheme

- **definition (de):** Klassifikation physischer Anschluesse zwischen Bauwerksbauteilen (z. B. Aussenwand zu Flachdach-Attika oder Aussenwand zu Fensterbruestung). Die Notation DT-{ENDPOINT_A}-X-{ENDPOINT_B}[-{POSITION}] ist der Wert von ConstructionDetail.detail_type. Abgrenzung zu ConnectionFunctionalType (Raumverbinder wie Tueren und Fenster als Oeffnungen).
- **definition (en):** Classification of physical junctions between building fabric elements (for example exterior wall to flat roof parapet, or exterior wall to window sill). Notation DT-{ENDPOINT_A}-X-{ENDPOINT_B}[-{POSITION}] is the ConstructionDetail.detail_type value. Distinct from ConnectionFunctionalType (space connectors such as doors and windows as openings).
- **prefLabel (de):** Konstruktionsdetail-Typ
- **prefLabel (en):** Construction detail type
- **title (en):** Construction Detail Type

## Hierarchy

```mermaid
classDiagram
direction TB
class n_DT_WALL_EXT_ABG_X_WALL_EXT_BLG["DT-WALL-EXT-ABG-X-WALL-EXT-BLG: Exterior wall above ground to below ground"]
class n_DT_WALL_EXT_X_DOOR_HEAD["DT-WALL-EXT-X-DOOR-HEAD: Exterior wall to door — head"]
class n_DT_WALL_EXT_X_DOOR_JAMB["DT-WALL-EXT-X-DOOR-JAMB: Exterior wall to door — jamb"]
class n_DT_WALL_EXT_X_DOOR_THRESHOLD["DT-WALL-EXT-X-DOOR-THRESHOLD: Exterior wall to door — threshold"]
class n_DT_WALL_EXT_X_FOOTING["DT-WALL-EXT-X-FOOTING: Exterior wall to footing"]
class n_DT_WALL_EXT_X_ROOF_FLAT_EAVES["DT-WALL-EXT-X-ROOF-FLAT-EAVES: Exterior wall to flat roof — eaves"]
class n_DT_WALL_EXT_X_ROOF_FLAT_PARAPET["DT-WALL-EXT-X-ROOF-FLAT-PARAPET: Exterior wall to flat roof — parapet"]
class n_DT_WALL_EXT_X_ROOF_PITCH_EAVES["DT-WALL-EXT-X-ROOF-PITCH-EAVES: Exterior wall to pitched roof — eaves"]
class n_DT_WALL_EXT_X_ROOF_PITCH_VERGE["DT-WALL-EXT-X-ROOF-PITCH-VERGE: Exterior wall to pitched roof — verge"]
class n_DT_WALL_EXT_X_SLAB_BASE["DT-WALL-EXT-X-SLAB-BASE: Exterior wall to base slab"]
class n_DT_WALL_EXT_X_WALL_INT_TEE["DT-WALL-EXT-X-WALL-INT-TEE: Exterior wall to interior wall — tee"]
class n_DT_WALL_EXT_X_WINDOW_HEAD["DT-WALL-EXT-X-WINDOW-HEAD: Exterior wall to window — head"]
class n_DT_WALL_EXT_X_WINDOW_JAMB["DT-WALL-EXT-X-WINDOW-JAMB: Exterior wall to window — jamb"]
class n_DT_WALL_EXT_X_WINDOW_SILL["DT-WALL-EXT-X-WINDOW-SILL: Exterior wall to window — sill"]
class n_DT_WALL_INT_X_SLAB_FLOOR_BASE["DT-WALL-INT-X-SLAB-FLOOR-BASE: Interior wall to floor slab — base"]
class n_DT_WALL_INT_X_SLAB_FLOOR_HEAD["DT-WALL-INT-X-SLAB-FLOOR-HEAD: Interior wall to floor slab — head"]
class n_WALL_EXT_ABG_X_WALL_EXT_BLG["WALL-EXT-ABG-X-WALL-EXT-BLG: Exterior wall above ground to below ground"]
class n_WALL_EXT_X_DOOR["WALL-EXT-X-DOOR: Exterior wall to exterior door"]
class n_WALL_EXT_X_FOOTING["WALL-EXT-X-FOOTING: Exterior wall to footing"]
class n_WALL_EXT_X_ROOF_FLAT["WALL-EXT-X-ROOF-FLAT: Exterior wall to flat roof"]
class n_WALL_EXT_X_ROOF_PITCH["WALL-EXT-X-ROOF-PITCH: Exterior wall to pitched roof"]
class n_WALL_EXT_X_SLAB_BASE["WALL-EXT-X-SLAB-BASE: Exterior wall to base slab"]
class n_WALL_EXT_X_WALL_INT["WALL-EXT-X-WALL-INT: Exterior wall to interior wall"]
class n_WALL_EXT_X_WINDOW["WALL-EXT-X-WINDOW: Exterior wall to window"]
class n_WALL_INT_X_SLAB_FLOOR["WALL-INT-X-SLAB-FLOOR: Interior wall to floor slab"]
n_WALL_EXT_ABG_X_WALL_EXT_BLG <|-- n_DT_WALL_EXT_ABG_X_WALL_EXT_BLG
n_WALL_EXT_X_DOOR <|-- n_DT_WALL_EXT_X_DOOR_HEAD
n_WALL_EXT_X_DOOR <|-- n_DT_WALL_EXT_X_DOOR_JAMB
n_WALL_EXT_X_DOOR <|-- n_DT_WALL_EXT_X_DOOR_THRESHOLD
n_WALL_EXT_X_FOOTING <|-- n_DT_WALL_EXT_X_FOOTING
n_WALL_EXT_X_ROOF_FLAT <|-- n_DT_WALL_EXT_X_ROOF_FLAT_EAVES
n_WALL_EXT_X_ROOF_FLAT <|-- n_DT_WALL_EXT_X_ROOF_FLAT_PARAPET
n_WALL_EXT_X_ROOF_PITCH <|-- n_DT_WALL_EXT_X_ROOF_PITCH_EAVES
n_WALL_EXT_X_ROOF_PITCH <|-- n_DT_WALL_EXT_X_ROOF_PITCH_VERGE
n_WALL_EXT_X_SLAB_BASE <|-- n_DT_WALL_EXT_X_SLAB_BASE
n_WALL_EXT_X_WALL_INT <|-- n_DT_WALL_EXT_X_WALL_INT_TEE
n_WALL_EXT_X_WINDOW <|-- n_DT_WALL_EXT_X_WINDOW_HEAD
n_WALL_EXT_X_WINDOW <|-- n_DT_WALL_EXT_X_WINDOW_JAMB
n_WALL_EXT_X_WINDOW <|-- n_DT_WALL_EXT_X_WINDOW_SILL
n_WALL_INT_X_SLAB_FLOOR <|-- n_DT_WALL_INT_X_SLAB_FLOOR_BASE
n_WALL_INT_X_SLAB_FLOOR <|-- n_DT_WALL_INT_X_SLAB_FLOOR_HEAD
```

## Concepts

<div class="pbs-vocab-concepts" data-default-lang="en" data-active-lang="en">
<div class="pbs-lang-switcher" role="group" aria-label="Language">
<button type="button" class="pbs-lang-btn" data-lang="de">DE</button>
<button type="button" class="pbs-lang-btn" data-lang="en">EN</button>
</div>
<table>
<thead>
<tr>
<th>Notation</th>
<th>Broader</th>
<th class="pbs-lang-col" data-lang="de" data-field="label">Label</th>
<th class="pbs-lang-col" data-lang="de" data-field="definition">Definition</th>
<th class="pbs-lang-col" data-lang="de" data-field="scope_note">Scope note</th>
<th class="pbs-lang-col" data-lang="en" data-field="label">Label</th>
<th class="pbs-lang-col" data-lang="en" data-field="definition">Definition</th>
<th class="pbs-lang-col" data-lang="en" data-field="scope_note">Scope note</th>
</tr>
</thead>
<tbody>
<tr>
<td>DOOR</td>
<td></td>
<td class="pbs-lang-col" data-lang="de" data-field="label">Endpunkt Tuer</td>
<td class="pbs-lang-col" data-lang="de" data-field="definition">Endpunkt-Token fuer eine Tuer in einer DT-*-Notation.</td>
<td class="pbs-lang-col" data-lang="de" data-field="scope_note">Kein detail_type. Huellendetails verwenden das Aussentuer-Bauteil.</td>
<td class="pbs-lang-col" data-lang="en" data-field="label">Door endpoint</td>
<td class="pbs-lang-col" data-lang="en" data-field="definition">Endpoint token for a door in a DT-* notation.</td>
<td class="pbs-lang-col" data-lang="en" data-field="scope_note">Not a detail_type. Envelope details use the exterior door element.</td>
</tr>
<tr>
<td>FOOTING</td>
<td></td>
<td class="pbs-lang-col" data-lang="de" data-field="label">Endpunkt Fundament</td>
<td class="pbs-lang-col" data-lang="de" data-field="definition">Endpunkt-Token fuer ein Fundament in einer DT-*-Notation.</td>
<td class="pbs-lang-col" data-lang="de" data-field="scope_note">Kein detail_type.</td>
<td class="pbs-lang-col" data-lang="en" data-field="label">Footing endpoint</td>
<td class="pbs-lang-col" data-lang="en" data-field="definition">Endpoint token for a footing in a DT-* notation.</td>
<td class="pbs-lang-col" data-lang="en" data-field="scope_note">Not a detail_type.</td>
</tr>
<tr>
<td>ROOF-FLAT</td>
<td></td>
<td class="pbs-lang-col" data-lang="de" data-field="label">Endpunkt Flachdach</td>
<td class="pbs-lang-col" data-lang="de" data-field="definition">Endpunkt-Token fuer eine Flachdachdecke in einer DT-*-Notation.</td>
<td class="pbs-lang-col" data-lang="de" data-field="scope_note">Kein detail_type.</td>
<td class="pbs-lang-col" data-lang="en" data-field="label">Flat roof endpoint</td>
<td class="pbs-lang-col" data-lang="en" data-field="definition">Endpoint token for a flat roof slab in a DT-* notation.</td>
<td class="pbs-lang-col" data-lang="en" data-field="scope_note">Not a detail_type.</td>
</tr>
<tr>
<td>ROOF-PITCH</td>
<td></td>
<td class="pbs-lang-col" data-lang="de" data-field="label">Endpunkt Steildach</td>
<td class="pbs-lang-col" data-lang="de" data-field="definition">Endpunkt-Token fuer ein Steildach in einer DT-*-Notation.</td>
<td class="pbs-lang-col" data-lang="de" data-field="scope_note">Kein detail_type.</td>
<td class="pbs-lang-col" data-lang="en" data-field="label">Pitched roof endpoint</td>
<td class="pbs-lang-col" data-lang="en" data-field="definition">Endpoint token for a pitched roof in a DT-* notation.</td>
<td class="pbs-lang-col" data-lang="en" data-field="scope_note">Not a detail_type.</td>
</tr>
<tr>
<td>SLAB-BASE</td>
<td></td>
<td class="pbs-lang-col" data-lang="de" data-field="label">Endpunkt Bodenplatte</td>
<td class="pbs-lang-col" data-lang="de" data-field="definition">Endpunkt-Token fuer eine Bodenplatte in einer DT-*-Notation.</td>
<td class="pbs-lang-col" data-lang="de" data-field="scope_note">Kein detail_type.</td>
<td class="pbs-lang-col" data-lang="en" data-field="label">Base slab endpoint</td>
<td class="pbs-lang-col" data-lang="en" data-field="definition">Endpoint token for a base slab in a DT-* notation.</td>
<td class="pbs-lang-col" data-lang="en" data-field="scope_note">Not a detail_type.</td>
</tr>
<tr>
<td>SLAB-FLOOR</td>
<td></td>
<td class="pbs-lang-col" data-lang="de" data-field="label">Endpunkt Geschossdecke</td>
<td class="pbs-lang-col" data-lang="de" data-field="definition">Endpunkt-Token fuer eine Geschossdecke in einer DT-*-Notation.</td>
<td class="pbs-lang-col" data-lang="de" data-field="scope_note">Kein detail_type.</td>
<td class="pbs-lang-col" data-lang="en" data-field="label">Floor slab endpoint</td>
<td class="pbs-lang-col" data-lang="en" data-field="definition">Endpoint token for a floor slab in a DT-* notation.</td>
<td class="pbs-lang-col" data-lang="en" data-field="scope_note">Not a detail_type.</td>
</tr>
<tr>
<td>TERRAIN-ABG</td>
<td></td>
<td class="pbs-lang-col" data-lang="de" data-field="label">Oberirdisch</td>
<td class="pbs-lang-col" data-lang="de" data-field="definition">Terrain-Facet: Anschluss oberhalb der Gelaendehoehe. Entspricht BelowTerrain=FALSE an den betroffenen Endpunkten bei der Projektpruefung.</td>
<td class="pbs-lang-col" data-lang="de" data-field="scope_note">Nur Facet; niemals als ConstructionDetail.detail_type zuweisen.</td>
<td class="pbs-lang-col" data-lang="en" data-field="label">Above ground</td>
<td class="pbs-lang-col" data-lang="en" data-field="definition">Terrain facet: junction above ground level. Maps to BelowTerrain=FALSE on the relevant endpoints when checking a project.</td>
<td class="pbs-lang-col" data-lang="en" data-field="scope_note">Facet only; never assign as ConstructionDetail.detail_type.</td>
</tr>
<tr>
<td>TERRAIN-BLG</td>
<td></td>
<td class="pbs-lang-col" data-lang="de" data-field="label">Unterirdisch</td>
<td class="pbs-lang-col" data-lang="de" data-field="definition">Terrain-Facet: Anschluss unterhalb der Gelaendehoehe. Entspricht BelowTerrain=TRUE an den betroffenen Endpunkten bei der Projektpruefung.</td>
<td class="pbs-lang-col" data-lang="de" data-field="scope_note">Nur Facet; niemals als ConstructionDetail.detail_type zuweisen.</td>
<td class="pbs-lang-col" data-lang="en" data-field="label">Below ground</td>
<td class="pbs-lang-col" data-lang="en" data-field="definition">Terrain facet: junction below ground level. Maps to BelowTerrain=TRUE on the relevant endpoints when checking a project.</td>
<td class="pbs-lang-col" data-lang="en" data-field="scope_note">Facet only; never assign as ConstructionDetail.detail_type.</td>
</tr>
<tr>
<td>TERRAIN-STRADDLE</td>
<td></td>
<td class="pbs-lang-col" data-lang="de" data-field="label">Gelaendeuebergang</td>
<td class="pbs-lang-col" data-lang="de" data-field="definition">Terrain-Facet: Anschluss, der ober- und unterirdische Bedingungen ueberspannt.</td>
<td class="pbs-lang-col" data-lang="de" data-field="scope_note">Nur Facet; niemals als ConstructionDetail.detail_type zuweisen.</td>
<td class="pbs-lang-col" data-lang="en" data-field="label">Straddling terrain</td>
<td class="pbs-lang-col" data-lang="en" data-field="definition">Terrain facet: junction that spans above- and below-ground conditions.</td>
<td class="pbs-lang-col" data-lang="en" data-field="scope_note">Facet only; never assign as ConstructionDetail.detail_type.</td>
</tr>
<tr>
<td>WALL-CLAD-EXT</td>
<td></td>
<td class="pbs-lang-col" data-lang="de" data-field="label">Endpunkt Aussenwandbekleidung</td>
<td class="pbs-lang-col" data-lang="de" data-field="definition">Endpunkt-Token fuer Aussenwandbekleidung in einer DT-*-Notation.</td>
<td class="pbs-lang-col" data-lang="de" data-field="scope_note">Kein detail_type.</td>
<td class="pbs-lang-col" data-lang="en" data-field="label">Exterior wall cladding endpoint</td>
<td class="pbs-lang-col" data-lang="en" data-field="definition">Endpoint token for exterior wall cladding in a DT-* notation.</td>
<td class="pbs-lang-col" data-lang="en" data-field="scope_note">Not a detail_type.</td>
</tr>
<tr>
<td>WALL-EXT</td>
<td></td>
<td class="pbs-lang-col" data-lang="de" data-field="label">Endpunkt Aussenwand</td>
<td class="pbs-lang-col" data-lang="de" data-field="definition">Endpunkt-Token fuer eine Aussenwand in einer DT-*-Notation.</td>
<td class="pbs-lang-col" data-lang="de" data-field="scope_note">Kein detail_type. Wird in DT-{ENDPOINT}-X-…-Zeichenketten verwendet und auf Elementplan-Bauteile gemappt.</td>
<td class="pbs-lang-col" data-lang="en" data-field="label">Exterior wall endpoint</td>
<td class="pbs-lang-col" data-lang="en" data-field="definition">Endpoint token for an exterior wall in a DT-* notation.</td>
<td class="pbs-lang-col" data-lang="en" data-field="scope_note">Not a detail_type. Used in DT-{ENDPOINT}-X-… strings and mapped to Elementplan elements.</td>
</tr>
<tr>
<td>WALL-EXT-ABG-X-WALL-EXT-BLG</td>
<td></td>
<td class="pbs-lang-col" data-lang="de" data-field="label">Aussenwand oberirdisch zu unterirdisch</td>
<td class="pbs-lang-col" data-lang="de" data-field="definition">Gruppierung fuer den Gelaendeuebergang einer Aussenwand von ober- zu unterirdischen Bedingungen.</td>
<td class="pbs-lang-col" data-lang="de" data-field="scope_note">Nur Gruppierung; als detail_type ein DT-*-Blatt zuweisen.</td>
<td class="pbs-lang-col" data-lang="en" data-field="label">Exterior wall above ground to below ground</td>
<td class="pbs-lang-col" data-lang="en" data-field="definition">Grouping for the terrain transition in an exterior wall from above-ground to below-ground conditions.</td>
<td class="pbs-lang-col" data-lang="en" data-field="scope_note">Grouping only; assign a DT-* leaf as detail_type.</td>
</tr>
<tr>
<td>DT-WALL-EXT-ABG-X-WALL-EXT-BLG</td>
<td>WALL-EXT-ABG-X-WALL-EXT-BLG</td>
<td class="pbs-lang-col" data-lang="de" data-field="label">Aussenwand oberirdisch zu unterirdisch</td>
<td class="pbs-lang-col" data-lang="de" data-field="definition">Gelaendeuebergangsdetail einer Aussenwand zwischen ober- und unterirdischen Bedingungen.</td>
<td class="pbs-lang-col" data-lang="de" data-field="scope_note"></td>
<td class="pbs-lang-col" data-lang="en" data-field="label">Exterior wall above ground to below ground</td>
<td class="pbs-lang-col" data-lang="en" data-field="definition">Terrain transition detail in an exterior wall between above-ground and below-ground conditions.</td>
<td class="pbs-lang-col" data-lang="en" data-field="scope_note"></td>
</tr>
<tr>
<td>WALL-EXT-X-DOOR</td>
<td></td>
<td class="pbs-lang-col" data-lang="de" data-field="label">Aussenwand zu Aussentuer</td>
<td class="pbs-lang-col" data-lang="de" data-field="definition">Gruppierung fuer Anschluesse zwischen Aussenwand und Aussentuer.</td>
<td class="pbs-lang-col" data-lang="de" data-field="scope_note">Nur Gruppierung; als detail_type ein DT-*-Blatt zuweisen.</td>
<td class="pbs-lang-col" data-lang="en" data-field="label">Exterior wall to exterior door</td>
<td class="pbs-lang-col" data-lang="en" data-field="definition">Grouping for junctions between an exterior wall and an exterior door.</td>
<td class="pbs-lang-col" data-lang="en" data-field="scope_note">Grouping only; assign a DT-* leaf as detail_type.</td>
</tr>
<tr>
<td>DT-WALL-EXT-X-DOOR-HEAD</td>
<td>WALL-EXT-X-DOOR</td>
<td class="pbs-lang-col" data-lang="de" data-field="label">Aussenwand zu Tuer — Sturz</td>
<td class="pbs-lang-col" data-lang="de" data-field="definition">Oberer (Sturz-) Anschluss einer Aussentuer in einer Aussenwand.</td>
<td class="pbs-lang-col" data-lang="de" data-field="scope_note"></td>
<td class="pbs-lang-col" data-lang="en" data-field="label">Exterior wall to door — head</td>
<td class="pbs-lang-col" data-lang="en" data-field="definition">Upper (head) junction of an exterior door in an exterior wall.</td>
<td class="pbs-lang-col" data-lang="en" data-field="scope_note"></td>
</tr>
<tr>
<td>DT-WALL-EXT-X-DOOR-JAMB</td>
<td>WALL-EXT-X-DOOR</td>
<td class="pbs-lang-col" data-lang="de" data-field="label">Aussenwand zu Tuer — Laibung</td>
<td class="pbs-lang-col" data-lang="de" data-field="definition">Seitlicher (Laibungs-) Anschluss einer Aussentuer in einer Aussenwand.</td>
<td class="pbs-lang-col" data-lang="de" data-field="scope_note"></td>
<td class="pbs-lang-col" data-lang="en" data-field="label">Exterior wall to door — jamb</td>
<td class="pbs-lang-col" data-lang="en" data-field="definition">Side (jamb) junction of an exterior door in an exterior wall.</td>
<td class="pbs-lang-col" data-lang="en" data-field="scope_note"></td>
</tr>
<tr>
<td>DT-WALL-EXT-X-DOOR-THRESHOLD</td>
<td>WALL-EXT-X-DOOR</td>
<td class="pbs-lang-col" data-lang="de" data-field="label">Aussenwand zu Tuer — Schwelle</td>
<td class="pbs-lang-col" data-lang="de" data-field="definition">Unterer (Schwellen-) Anschluss einer Aussentuer in einer Aussenwand.</td>
<td class="pbs-lang-col" data-lang="de" data-field="scope_note"></td>
<td class="pbs-lang-col" data-lang="en" data-field="label">Exterior wall to door — threshold</td>
<td class="pbs-lang-col" data-lang="en" data-field="definition">Lower (threshold) junction of an exterior door in an exterior wall.</td>
<td class="pbs-lang-col" data-lang="en" data-field="scope_note"></td>
</tr>
<tr>
<td>WALL-EXT-X-FOOTING</td>
<td></td>
<td class="pbs-lang-col" data-lang="de" data-field="label">Aussenwand zu Fundament</td>
<td class="pbs-lang-col" data-lang="de" data-field="definition">Gruppierung fuer Anschluesse zwischen Aussenwand und Fundament.</td>
<td class="pbs-lang-col" data-lang="de" data-field="scope_note">Nur Gruppierung; als detail_type ein DT-*-Blatt zuweisen. Typischerweise unterirdisch.</td>
<td class="pbs-lang-col" data-lang="en" data-field="label">Exterior wall to footing</td>
<td class="pbs-lang-col" data-lang="en" data-field="definition">Grouping for junctions between an exterior wall and a footing.</td>
<td class="pbs-lang-col" data-lang="en" data-field="scope_note">Grouping only; assign a DT-* leaf as detail_type. Typically below ground.</td>
</tr>
<tr>
<td>DT-WALL-EXT-X-FOOTING</td>
<td>WALL-EXT-X-FOOTING</td>
<td class="pbs-lang-col" data-lang="de" data-field="label">Aussenwand zu Fundament</td>
<td class="pbs-lang-col" data-lang="de" data-field="definition">Anschluss einer Aussenwand an ein Fundament, typischerweise unterirdisch.</td>
<td class="pbs-lang-col" data-lang="de" data-field="scope_note"></td>
<td class="pbs-lang-col" data-lang="en" data-field="label">Exterior wall to footing</td>
<td class="pbs-lang-col" data-lang="en" data-field="definition">Junction of an exterior wall with a footing, typically below ground.</td>
<td class="pbs-lang-col" data-lang="en" data-field="scope_note"></td>
</tr>
<tr>
<td>WALL-EXT-X-ROOF-FLAT</td>
<td></td>
<td class="pbs-lang-col" data-lang="de" data-field="label">Aussenwand zu Flachdach</td>
<td class="pbs-lang-col" data-lang="de" data-field="definition">Gruppierung fuer Anschluesse zwischen Aussenwand und Flachdach.</td>
<td class="pbs-lang-col" data-lang="de" data-field="scope_note">Nur Gruppierung; als detail_type ein DT-*-Blatt zuweisen.</td>
<td class="pbs-lang-col" data-lang="en" data-field="label">Exterior wall to flat roof</td>
<td class="pbs-lang-col" data-lang="en" data-field="definition">Grouping for junctions between an exterior wall and a flat roof.</td>
<td class="pbs-lang-col" data-lang="en" data-field="scope_note">Grouping only; assign a DT-* leaf as detail_type.</td>
</tr>
<tr>
<td>DT-WALL-EXT-X-ROOF-FLAT-EAVES</td>
<td>WALL-EXT-X-ROOF-FLAT</td>
<td class="pbs-lang-col" data-lang="de" data-field="label">Aussenwand zu Flachdach — Traufe</td>
<td class="pbs-lang-col" data-lang="de" data-field="definition">Traufaehnlicher Anschluss einer Aussenwand an ein Flachdach ohne Attikaaufstand.</td>
<td class="pbs-lang-col" data-lang="de" data-field="scope_note"></td>
<td class="pbs-lang-col" data-lang="en" data-field="label">Exterior wall to flat roof — eaves</td>
<td class="pbs-lang-col" data-lang="en" data-field="definition">Eaves-style junction of an exterior wall with a flat roof without a parapet upstand.</td>
<td class="pbs-lang-col" data-lang="en" data-field="scope_note"></td>
</tr>
<tr>
<td>DT-WALL-EXT-X-ROOF-FLAT-PARAPET</td>
<td>WALL-EXT-X-ROOF-FLAT</td>
<td class="pbs-lang-col" data-lang="de" data-field="label">Aussenwand zu Flachdach — Attika</td>
<td class="pbs-lang-col" data-lang="de" data-field="definition">Attika-Anschluss einer Aussenwand an ein Flachdach.</td>
<td class="pbs-lang-col" data-lang="de" data-field="scope_note"></td>
<td class="pbs-lang-col" data-lang="en" data-field="label">Exterior wall to flat roof — parapet</td>
<td class="pbs-lang-col" data-lang="en" data-field="definition">Parapet junction of an exterior wall with a flat roof.</td>
<td class="pbs-lang-col" data-lang="en" data-field="scope_note"></td>
</tr>
<tr>
<td>WALL-EXT-X-ROOF-PITCH</td>
<td></td>
<td class="pbs-lang-col" data-lang="de" data-field="label">Aussenwand zu Steildach</td>
<td class="pbs-lang-col" data-lang="de" data-field="definition">Gruppierung fuer Anschluesse zwischen Aussenwand und Steildach.</td>
<td class="pbs-lang-col" data-lang="de" data-field="scope_note">Nur Gruppierung; als detail_type ein DT-*-Blatt zuweisen.</td>
<td class="pbs-lang-col" data-lang="en" data-field="label">Exterior wall to pitched roof</td>
<td class="pbs-lang-col" data-lang="en" data-field="definition">Grouping for junctions between an exterior wall and a pitched roof.</td>
<td class="pbs-lang-col" data-lang="en" data-field="scope_note">Grouping only; assign a DT-* leaf as detail_type.</td>
</tr>
<tr>
<td>DT-WALL-EXT-X-ROOF-PITCH-EAVES</td>
<td>WALL-EXT-X-ROOF-PITCH</td>
<td class="pbs-lang-col" data-lang="de" data-field="label">Aussenwand zu Steildach — Traufe</td>
<td class="pbs-lang-col" data-lang="de" data-field="definition">Traufanschluss einer Aussenwand an ein Steildach.</td>
<td class="pbs-lang-col" data-lang="de" data-field="scope_note"></td>
<td class="pbs-lang-col" data-lang="en" data-field="label">Exterior wall to pitched roof — eaves</td>
<td class="pbs-lang-col" data-lang="en" data-field="definition">Eaves junction of an exterior wall with a pitched roof.</td>
<td class="pbs-lang-col" data-lang="en" data-field="scope_note"></td>
</tr>
<tr>
<td>DT-WALL-EXT-X-ROOF-PITCH-VERGE</td>
<td>WALL-EXT-X-ROOF-PITCH</td>
<td class="pbs-lang-col" data-lang="de" data-field="label">Aussenwand zu Steildach — Ortgang</td>
<td class="pbs-lang-col" data-lang="de" data-field="definition">Ortganganschluss einer Aussenwand an ein Steildach.</td>
<td class="pbs-lang-col" data-lang="de" data-field="scope_note"></td>
<td class="pbs-lang-col" data-lang="en" data-field="label">Exterior wall to pitched roof — verge</td>
<td class="pbs-lang-col" data-lang="en" data-field="definition">Verge (gable-end) junction of an exterior wall with a pitched roof.</td>
<td class="pbs-lang-col" data-lang="en" data-field="scope_note"></td>
</tr>
<tr>
<td>WALL-EXT-X-SLAB-BASE</td>
<td></td>
<td class="pbs-lang-col" data-lang="de" data-field="label">Aussenwand zu Bodenplatte</td>
<td class="pbs-lang-col" data-lang="de" data-field="definition">Gruppierung fuer Anschluesse zwischen Aussenwand und Bodenplatte.</td>
<td class="pbs-lang-col" data-lang="de" data-field="scope_note">Nur Gruppierung; als detail_type ein DT-*-Blatt zuweisen. Typischerweise unterirdisch.</td>
<td class="pbs-lang-col" data-lang="en" data-field="label">Exterior wall to base slab</td>
<td class="pbs-lang-col" data-lang="en" data-field="definition">Grouping for junctions between an exterior wall and a base slab.</td>
<td class="pbs-lang-col" data-lang="en" data-field="scope_note">Grouping only; assign a DT-* leaf as detail_type. Typically below ground.</td>
</tr>
<tr>
<td>DT-WALL-EXT-X-SLAB-BASE</td>
<td>WALL-EXT-X-SLAB-BASE</td>
<td class="pbs-lang-col" data-lang="de" data-field="label">Aussenwand zu Bodenplatte</td>
<td class="pbs-lang-col" data-lang="de" data-field="definition">Anschluss einer Aussenwand an eine Bodenplatte, typischerweise unterirdisch.</td>
<td class="pbs-lang-col" data-lang="de" data-field="scope_note"></td>
<td class="pbs-lang-col" data-lang="en" data-field="label">Exterior wall to base slab</td>
<td class="pbs-lang-col" data-lang="en" data-field="definition">Junction of an exterior wall with a base slab, typically below ground.</td>
<td class="pbs-lang-col" data-lang="en" data-field="scope_note"></td>
</tr>
<tr>
<td>WALL-EXT-X-WALL-INT</td>
<td></td>
<td class="pbs-lang-col" data-lang="de" data-field="label">Aussenwand zu Innenwand</td>
<td class="pbs-lang-col" data-lang="de" data-field="definition">Gruppierung fuer Anschluesse zwischen Aussenwand und Innenwand.</td>
<td class="pbs-lang-col" data-lang="de" data-field="scope_note">Nur Gruppierung; als detail_type ein DT-*-Blatt zuweisen.</td>
<td class="pbs-lang-col" data-lang="en" data-field="label">Exterior wall to interior wall</td>
<td class="pbs-lang-col" data-lang="en" data-field="definition">Grouping for junctions between an exterior wall and an interior wall.</td>
<td class="pbs-lang-col" data-lang="en" data-field="scope_note">Grouping only; assign a DT-* leaf as detail_type.</td>
</tr>
<tr>
<td>DT-WALL-EXT-X-WALL-INT-TEE</td>
<td>WALL-EXT-X-WALL-INT</td>
<td class="pbs-lang-col" data-lang="de" data-field="label">Aussenwand zu Innenwand — T-Stoss</td>
<td class="pbs-lang-col" data-lang="de" data-field="definition">T-Anschluss, an dem eine Innenwand auf eine Aussenwand trifft.</td>
<td class="pbs-lang-col" data-lang="de" data-field="scope_note"></td>
<td class="pbs-lang-col" data-lang="en" data-field="label">Exterior wall to interior wall — tee</td>
<td class="pbs-lang-col" data-lang="en" data-field="definition">Tee junction where an interior wall meets an exterior wall.</td>
<td class="pbs-lang-col" data-lang="en" data-field="scope_note"></td>
</tr>
<tr>
<td>WALL-EXT-X-WINDOW</td>
<td></td>
<td class="pbs-lang-col" data-lang="de" data-field="label">Aussenwand zu Fenster</td>
<td class="pbs-lang-col" data-lang="de" data-field="definition">Gruppierung fuer Anschluesse zwischen Aussenwand und Fenster.</td>
<td class="pbs-lang-col" data-lang="de" data-field="scope_note">Nur Gruppierung; als detail_type ein DT-*-Blatt zuweisen.</td>
<td class="pbs-lang-col" data-lang="en" data-field="label">Exterior wall to window</td>
<td class="pbs-lang-col" data-lang="en" data-field="definition">Grouping for junctions between an exterior wall and a window.</td>
<td class="pbs-lang-col" data-lang="en" data-field="scope_note">Grouping only; assign a DT-* leaf as detail_type.</td>
</tr>
<tr>
<td>DT-WALL-EXT-X-WINDOW-HEAD</td>
<td>WALL-EXT-X-WINDOW</td>
<td class="pbs-lang-col" data-lang="de" data-field="label">Aussenwand zu Fenster — Sturz</td>
<td class="pbs-lang-col" data-lang="de" data-field="definition">Oberer (Sturz-) Anschluss eines Fensters in einer Aussenwand.</td>
<td class="pbs-lang-col" data-lang="de" data-field="scope_note"></td>
<td class="pbs-lang-col" data-lang="en" data-field="label">Exterior wall to window — head</td>
<td class="pbs-lang-col" data-lang="en" data-field="definition">Upper (head) junction of a window in an exterior wall.</td>
<td class="pbs-lang-col" data-lang="en" data-field="scope_note"></td>
</tr>
<tr>
<td>DT-WALL-EXT-X-WINDOW-JAMB</td>
<td>WALL-EXT-X-WINDOW</td>
<td class="pbs-lang-col" data-lang="de" data-field="label">Aussenwand zu Fenster — Laibung</td>
<td class="pbs-lang-col" data-lang="de" data-field="definition">Seitlicher (Laibungs-) Anschluss eines Fensters in einer Aussenwand.</td>
<td class="pbs-lang-col" data-lang="de" data-field="scope_note"></td>
<td class="pbs-lang-col" data-lang="en" data-field="label">Exterior wall to window — jamb</td>
<td class="pbs-lang-col" data-lang="en" data-field="definition">Side (jamb) junction of a window in an exterior wall.</td>
<td class="pbs-lang-col" data-lang="en" data-field="scope_note"></td>
</tr>
<tr>
<td>DT-WALL-EXT-X-WINDOW-SILL</td>
<td>WALL-EXT-X-WINDOW</td>
<td class="pbs-lang-col" data-lang="de" data-field="label">Aussenwand zu Fenster — Bruestung</td>
<td class="pbs-lang-col" data-lang="de" data-field="definition">Unterer (Bruestungs-) Anschluss eines Fensters in einer Aussenwand.</td>
<td class="pbs-lang-col" data-lang="de" data-field="scope_note"></td>
<td class="pbs-lang-col" data-lang="en" data-field="label">Exterior wall to window — sill</td>
<td class="pbs-lang-col" data-lang="en" data-field="definition">Lower (sill) junction of a window in an exterior wall.</td>
<td class="pbs-lang-col" data-lang="en" data-field="scope_note"></td>
</tr>
<tr>
<td>WALL-INT</td>
<td></td>
<td class="pbs-lang-col" data-lang="de" data-field="label">Endpunkt Innenwand</td>
<td class="pbs-lang-col" data-lang="de" data-field="definition">Endpunkt-Token fuer eine Innenwand in einer DT-*-Notation.</td>
<td class="pbs-lang-col" data-lang="de" data-field="scope_note">Kein detail_type. Deckt tragende und nichttragende Innenwaende.</td>
<td class="pbs-lang-col" data-lang="en" data-field="label">Interior wall endpoint</td>
<td class="pbs-lang-col" data-lang="en" data-field="definition">Endpoint token for an interior wall in a DT-* notation.</td>
<td class="pbs-lang-col" data-lang="en" data-field="scope_note">Not a detail_type. Covers load-bearing and non-load-bearing interior walls.</td>
</tr>
<tr>
<td>WALL-INT-X-SLAB-FLOOR</td>
<td></td>
<td class="pbs-lang-col" data-lang="de" data-field="label">Innenwand zu Geschossdecke</td>
<td class="pbs-lang-col" data-lang="de" data-field="definition">Gruppierung fuer Anschluesse zwischen Innenwand und Geschossdecke.</td>
<td class="pbs-lang-col" data-lang="de" data-field="scope_note">Nur Gruppierung; als detail_type ein DT-*-Blatt zuweisen.</td>
<td class="pbs-lang-col" data-lang="en" data-field="label">Interior wall to floor slab</td>
<td class="pbs-lang-col" data-lang="en" data-field="definition">Grouping for junctions between an interior wall and a floor slab.</td>
<td class="pbs-lang-col" data-lang="en" data-field="scope_note">Grouping only; assign a DT-* leaf as detail_type.</td>
</tr>
<tr>
<td>DT-WALL-INT-X-SLAB-FLOOR-BASE</td>
<td>WALL-INT-X-SLAB-FLOOR</td>
<td class="pbs-lang-col" data-lang="de" data-field="label">Innenwand zu Geschossdecke — Fuss</td>
<td class="pbs-lang-col" data-lang="de" data-field="definition">Unterer Anschluss einer Innenwand an die Oberseite einer Geschossdecke.</td>
<td class="pbs-lang-col" data-lang="de" data-field="scope_note"></td>
<td class="pbs-lang-col" data-lang="en" data-field="label">Interior wall to floor slab — base</td>
<td class="pbs-lang-col" data-lang="en" data-field="definition">Lower junction of an interior wall with the top of a floor slab.</td>
<td class="pbs-lang-col" data-lang="en" data-field="scope_note"></td>
</tr>
<tr>
<td>DT-WALL-INT-X-SLAB-FLOOR-HEAD</td>
<td>WALL-INT-X-SLAB-FLOOR</td>
<td class="pbs-lang-col" data-lang="de" data-field="label">Innenwand zu Geschossdecke — Kopf</td>
<td class="pbs-lang-col" data-lang="de" data-field="definition">Oberer Anschluss einer Innenwand an die Unterseite einer Geschossdecke.</td>
<td class="pbs-lang-col" data-lang="de" data-field="scope_note"></td>
<td class="pbs-lang-col" data-lang="en" data-field="label">Interior wall to floor slab — head</td>
<td class="pbs-lang-col" data-lang="en" data-field="definition">Upper junction of an interior wall with the soffit of a floor slab.</td>
<td class="pbs-lang-col" data-lang="en" data-field="scope_note"></td>
</tr>
<tr>
<td>WINDOW</td>
<td></td>
<td class="pbs-lang-col" data-lang="de" data-field="label">Endpunkt Fenster</td>
<td class="pbs-lang-col" data-lang="de" data-field="definition">Endpunkt-Token fuer ein Fenster in einer DT-*-Notation.</td>
<td class="pbs-lang-col" data-lang="de" data-field="scope_note">Kein detail_type. Huellendetails verwenden das Aussenfenster-Bauteil.</td>
<td class="pbs-lang-col" data-lang="en" data-field="label">Window endpoint</td>
<td class="pbs-lang-col" data-lang="en" data-field="definition">Endpoint token for a window in a DT-* notation.</td>
<td class="pbs-lang-col" data-lang="en" data-field="scope_note">Not a detail_type. Envelope details use the exterior window element.</td>
</tr>
</tbody>
</table>
</div>
