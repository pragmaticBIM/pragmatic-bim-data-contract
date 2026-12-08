# Element interfaces and detail types

Source: [`element-interfaces.skos.ttl`](sources/element-interface.ttl)

## Scheme

- **definition (de):** Schnittstellen zwischen Bauteilen und die dort nötigen Detailtypen. Eine Schnittstelle (IF-*) ist ein Paar von Elementplan-Bauteilen, die aufeinandertreffen. Ein Detailtyp (DT-*) ist eine Lage oder Bedingung an dieser Schnittstelle.
- **definition (en):** Interfaces between building elements and the detail types needed at them. An interface (IF-*) is a pair of Elementplan elements that meet. A detail type (DT-*) is one position or condition at that interface.
- **prefLabel (de):** Bauteilschnittstellen und Detailtypen
- **prefLabel (en):** Element interfaces and detail types
- **title (de):** Bauteilschnittstellen und Detailtypen
- **title (en):** Element interfaces and detail types

## Hierarchy

Hierarchy diagram omitted (168 concepts; Mermaid render limit is 80 nodes). See the Concepts table below or the source TTL.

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
<td>IF-BEAM-X-BEAM</td>
<td></td>
<td class="pbs-lang-col" data-lang="de" data-field="label">Unterzug oder Überzug / Unterzug oder Überzug</td>
<td class="pbs-lang-col" data-lang="de" data-field="definition">Schnittstelle zwischen den Bauteilen ARC-BEAM und ARC-BEAM.</td>
<td class="pbs-lang-col" data-lang="de" data-field="scope_note"></td>
<td class="pbs-lang-col" data-lang="en" data-field="label">Beam / Beam</td>
<td class="pbs-lang-col" data-lang="en" data-field="definition">Interface between the elements ARC-BEAM and ARC-BEAM.</td>
<td class="pbs-lang-col" data-lang="en" data-field="scope_note"></td>
</tr>
<tr>
<td>DT-BEAM-X-BEAM-BEARING</td>
<td>IF-BEAM-X-BEAM</td>
<td class="pbs-lang-col" data-lang="de" data-field="label">Träger an Träger</td>
<td class="pbs-lang-col" data-lang="de" data-field="definition">Ein Nebenträger ist an einen Hauptträger angeschlossen, oder zwei Träger sind gestossen.</td>
<td class="pbs-lang-col" data-lang="de" data-field="scope_note"></td>
<td class="pbs-lang-col" data-lang="en" data-field="label">Beam to beam</td>
<td class="pbs-lang-col" data-lang="en" data-field="definition">A secondary beam is joined to a primary beam, or two beams are spliced.</td>
<td class="pbs-lang-col" data-lang="en" data-field="scope_note"></td>
</tr>
<tr>
<td>IF-CEILING-X-CEILING</td>
<td></td>
<td class="pbs-lang-col" data-lang="de" data-field="label">Abhangdecke / Abhangdecke</td>
<td class="pbs-lang-col" data-lang="de" data-field="definition">Schnittstelle zwischen den Bauteilen ARC-CEILING und ARC-CEILING.</td>
<td class="pbs-lang-col" data-lang="de" data-field="scope_note"></td>
<td class="pbs-lang-col" data-lang="en" data-field="label">Suspended ceiling / Suspended ceiling</td>
<td class="pbs-lang-col" data-lang="en" data-field="definition">Interface between the elements ARC-CEILING and ARC-CEILING.</td>
<td class="pbs-lang-col" data-lang="en" data-field="scope_note"></td>
</tr>
<tr>
<td>DT-CEILING-X-CEILING-TRANSITION</td>
<td>IF-CEILING-X-CEILING</td>
<td class="pbs-lang-col" data-lang="de" data-field="label">Deckenwechsel</td>
<td class="pbs-lang-col" data-lang="de" data-field="definition">Zwei abgehängte Decken unterschiedlicher Art oder Höhe treffen zusammen.</td>
<td class="pbs-lang-col" data-lang="de" data-field="scope_note"></td>
<td class="pbs-lang-col" data-lang="en" data-field="label">Change of ceiling</td>
<td class="pbs-lang-col" data-lang="en" data-field="definition">Two suspended ceilings of different type or height meet.</td>
<td class="pbs-lang-col" data-lang="en" data-field="scope_note"></td>
</tr>
<tr>
<td>IF-COLUMN-X-BEAM</td>
<td></td>
<td class="pbs-lang-col" data-lang="de" data-field="label">Stütze / Unterzug oder Überzug</td>
<td class="pbs-lang-col" data-lang="de" data-field="definition">Schnittstelle zwischen den Bauteilen ARC-COLUMN und ARC-BEAM.</td>
<td class="pbs-lang-col" data-lang="de" data-field="scope_note"></td>
<td class="pbs-lang-col" data-lang="en" data-field="label">Column / Beam</td>
<td class="pbs-lang-col" data-lang="en" data-field="definition">Interface between the elements ARC-COLUMN and ARC-BEAM.</td>
<td class="pbs-lang-col" data-lang="en" data-field="scope_note"></td>
</tr>
<tr>
<td>DT-COLUMN-X-BEAM-BEARING</td>
<td>IF-COLUMN-X-BEAM</td>
<td class="pbs-lang-col" data-lang="de" data-field="label">Träger an Stütze</td>
<td class="pbs-lang-col" data-lang="de" data-field="definition">Ein Träger liegt auf einer Stütze auf oder ist mit ihr verbunden.</td>
<td class="pbs-lang-col" data-lang="de" data-field="scope_note"></td>
<td class="pbs-lang-col" data-lang="en" data-field="label">Beam to column</td>
<td class="pbs-lang-col" data-lang="en" data-field="definition">A beam bears on or is joined to a column.</td>
<td class="pbs-lang-col" data-lang="en" data-field="scope_note"></td>
</tr>
<tr>
<td>IF-FLOOR-COV-X-DOOR</td>
<td></td>
<td class="pbs-lang-col" data-lang="de" data-field="label">Bodenaufbau / Tür</td>
<td class="pbs-lang-col" data-lang="de" data-field="definition">Schnittstelle zwischen den Bauteilen ARC-FLOOR-COV und DOOR.</td>
<td class="pbs-lang-col" data-lang="de" data-field="scope_note"></td>
<td class="pbs-lang-col" data-lang="en" data-field="label">Floor build-up / Door</td>
<td class="pbs-lang-col" data-lang="en" data-field="definition">Interface between the elements ARC-FLOOR-COV and DOOR.</td>
<td class="pbs-lang-col" data-lang="en" data-field="scope_note"></td>
</tr>
<tr>
<td>DT-FLOOR-COV-X-DOOR-THRESHOLD</td>
<td>IF-FLOOR-COV-X-DOOR</td>
<td class="pbs-lang-col" data-lang="de" data-field="label">Innentür Schwelle</td>
<td class="pbs-lang-col" data-lang="de" data-field="definition">Der Bodenaufbau trifft auf eine Innentür oder läuft unter ihr durch.</td>
<td class="pbs-lang-col" data-lang="de" data-field="scope_note"></td>
<td class="pbs-lang-col" data-lang="en" data-field="label">Interior door threshold</td>
<td class="pbs-lang-col" data-lang="en" data-field="definition">The floor build-up meets or passes under an interior door.</td>
<td class="pbs-lang-col" data-lang="en" data-field="scope_note"></td>
</tr>
<tr>
<td>IF-FLOOR-COV-X-FLOOR-COV</td>
<td></td>
<td class="pbs-lang-col" data-lang="de" data-field="label">Bodenaufbau / Bodenaufbau</td>
<td class="pbs-lang-col" data-lang="de" data-field="definition">Schnittstelle zwischen den Bauteilen ARC-FLOOR-COV und ARC-FLOOR-COV.</td>
<td class="pbs-lang-col" data-lang="de" data-field="scope_note"></td>
<td class="pbs-lang-col" data-lang="en" data-field="label">Floor build-up / Floor build-up</td>
<td class="pbs-lang-col" data-lang="en" data-field="definition">Interface between the elements ARC-FLOOR-COV and ARC-FLOOR-COV.</td>
<td class="pbs-lang-col" data-lang="en" data-field="scope_note"></td>
</tr>
<tr>
<td>DT-FLOOR-COV-X-FLOOR-COV-MOVEMENT-JOINT</td>
<td>IF-FLOOR-COV-X-FLOOR-COV</td>
<td class="pbs-lang-col" data-lang="de" data-field="label">Dilatationsfuge Unterlagsboden</td>
<td class="pbs-lang-col" data-lang="de" data-field="definition">Fuge durch Unterlagsboden und Belag, die zwei Bodenfelder trennt.</td>
<td class="pbs-lang-col" data-lang="de" data-field="scope_note"></td>
<td class="pbs-lang-col" data-lang="en" data-field="label">Screed movement joint</td>
<td class="pbs-lang-col" data-lang="en" data-field="definition">Joint through screed and finish that separates two floor fields.</td>
<td class="pbs-lang-col" data-lang="en" data-field="scope_note"></td>
</tr>
<tr>
<td>DT-FLOOR-COV-X-FLOOR-COV-TRANSITION</td>
<td>IF-FLOOR-COV-X-FLOOR-COV</td>
<td class="pbs-lang-col" data-lang="de" data-field="label">Belagswechsel</td>
<td class="pbs-lang-col" data-lang="de" data-field="definition">Zwei Bodenaufbauten mit unterschiedlichem Belag oder unterschiedlicher Höhe treffen zusammen.</td>
<td class="pbs-lang-col" data-lang="de" data-field="scope_note"></td>
<td class="pbs-lang-col" data-lang="en" data-field="label">Change of floor finish</td>
<td class="pbs-lang-col" data-lang="en" data-field="definition">Two floor build-ups with different finish or height meet.</td>
<td class="pbs-lang-col" data-lang="en" data-field="scope_note"></td>
</tr>
<tr>
<td>IF-FOOTING-X-COLUMN</td>
<td></td>
<td class="pbs-lang-col" data-lang="de" data-field="label">Fundament / Stütze</td>
<td class="pbs-lang-col" data-lang="de" data-field="definition">Schnittstelle zwischen den Bauteilen ARC-FOOTING und ARC-COLUMN.</td>
<td class="pbs-lang-col" data-lang="de" data-field="scope_note"></td>
<td class="pbs-lang-col" data-lang="en" data-field="label">Footing / Column</td>
<td class="pbs-lang-col" data-lang="en" data-field="definition">Interface between the elements ARC-FOOTING and ARC-COLUMN.</td>
<td class="pbs-lang-col" data-lang="en" data-field="scope_note"></td>
</tr>
<tr>
<td>DT-FOOTING-X-COLUMN-FOOT</td>
<td>IF-FOOTING-X-COLUMN</td>
<td class="pbs-lang-col" data-lang="de" data-field="label">Stützenfuss auf Fundament</td>
<td class="pbs-lang-col" data-lang="de" data-field="definition">Eine Stütze steht auf einem Fundament.</td>
<td class="pbs-lang-col" data-lang="de" data-field="scope_note"></td>
<td class="pbs-lang-col" data-lang="en" data-field="label">Column on footing</td>
<td class="pbs-lang-col" data-lang="en" data-field="definition">A column stands on a footing.</td>
<td class="pbs-lang-col" data-lang="en" data-field="scope_note"></td>
</tr>
<tr>
<td>IF-ROOF-FLAT-X-DOOR</td>
<td></td>
<td class="pbs-lang-col" data-lang="de" data-field="label">Flachdach / Tür</td>
<td class="pbs-lang-col" data-lang="de" data-field="definition">Schnittstelle zwischen den Bauteilen ARC-ROOF-FLAT und DOOR.</td>
<td class="pbs-lang-col" data-lang="de" data-field="scope_note"></td>
<td class="pbs-lang-col" data-lang="en" data-field="label">Flat roof / Door</td>
<td class="pbs-lang-col" data-lang="en" data-field="definition">Interface between the elements ARC-ROOF-FLAT and DOOR.</td>
<td class="pbs-lang-col" data-lang="en" data-field="scope_note"></td>
</tr>
<tr>
<td>DT-ROOF-FLAT-X-DOOR-THRESHOLD</td>
<td>IF-ROOF-FLAT-X-DOOR</td>
<td class="pbs-lang-col" data-lang="de" data-field="label">Türschwelle an Dachterrasse</td>
<td class="pbs-lang-col" data-lang="de" data-field="definition">Unterer Anschluss einer Aussentür an ein Flachdach oder eine Dachterrasse.</td>
<td class="pbs-lang-col" data-lang="de" data-field="scope_note"></td>
<td class="pbs-lang-col" data-lang="en" data-field="label">Door threshold at roof terrace</td>
<td class="pbs-lang-col" data-lang="en" data-field="definition">Lower connection of an exterior door to a flat roof or roof terrace.</td>
<td class="pbs-lang-col" data-lang="en" data-field="scope_note"></td>
</tr>
<tr>
<td>IF-ROOF-FLAT-X-RAILING</td>
<td></td>
<td class="pbs-lang-col" data-lang="de" data-field="label">Flachdach / Geländer und Absturzsicherung</td>
<td class="pbs-lang-col" data-lang="de" data-field="definition">Schnittstelle zwischen den Bauteilen ARC-ROOF-FLAT und ARC-RAILING.</td>
<td class="pbs-lang-col" data-lang="de" data-field="scope_note"></td>
<td class="pbs-lang-col" data-lang="en" data-field="label">Flat roof / Railing and fall protection</td>
<td class="pbs-lang-col" data-lang="en" data-field="definition">Interface between the elements ARC-ROOF-FLAT and ARC-RAILING.</td>
<td class="pbs-lang-col" data-lang="en" data-field="scope_note"></td>
</tr>
<tr>
<td>DT-ROOF-FLAT-X-RAILING-FIXING</td>
<td>IF-ROOF-FLAT-X-RAILING</td>
<td class="pbs-lang-col" data-lang="de" data-field="label">Geländer auf Flachdach</td>
<td class="pbs-lang-col" data-lang="de" data-field="definition">Ein Geländer oder eine Absturzsicherung ist am Flachdach oder dessen Rand befestigt.</td>
<td class="pbs-lang-col" data-lang="de" data-field="scope_note"></td>
<td class="pbs-lang-col" data-lang="en" data-field="label">Railing on flat roof</td>
<td class="pbs-lang-col" data-lang="en" data-field="definition">A railing or fall protection is fixed to the flat roof or its edge.</td>
<td class="pbs-lang-col" data-lang="en" data-field="scope_note"></td>
</tr>
<tr>
<td>IF-ROOF-FLAT-X-ROOF-DRAIN</td>
<td></td>
<td class="pbs-lang-col" data-lang="de" data-field="label">Flachdach / Gefälledämmung</td>
<td class="pbs-lang-col" data-lang="de" data-field="definition">Schnittstelle zwischen den Bauteilen ARC-ROOF-FLAT und ARC-ROOF-DRAIN.</td>
<td class="pbs-lang-col" data-lang="de" data-field="scope_note"></td>
<td class="pbs-lang-col" data-lang="en" data-field="label">Flat roof / Tapered roof insulation</td>
<td class="pbs-lang-col" data-lang="en" data-field="definition">Interface between the elements ARC-ROOF-FLAT and ARC-ROOF-DRAIN.</td>
<td class="pbs-lang-col" data-lang="en" data-field="scope_note"></td>
</tr>
<tr>
<td>DT-ROOF-FLAT-X-ROOF-DRAIN-OUTLET</td>
<td>IF-ROOF-FLAT-X-ROOF-DRAIN</td>
<td class="pbs-lang-col" data-lang="de" data-field="label">Dachwassereinlauf</td>
<td class="pbs-lang-col" data-lang="de" data-field="definition">Tiefpunkt der Gefälledämmung mit Dachwassereinlauf durch das Flachdach.</td>
<td class="pbs-lang-col" data-lang="de" data-field="scope_note"></td>
<td class="pbs-lang-col" data-lang="en" data-field="label">Roof outlet</td>
<td class="pbs-lang-col" data-lang="en" data-field="definition">Low point of the tapered insulation with the roof outlet through the flat roof.</td>
<td class="pbs-lang-col" data-lang="en" data-field="scope_note"></td>
</tr>
<tr>
<td>IF-ROOF-FLAT-X-ROOF-FLAT</td>
<td></td>
<td class="pbs-lang-col" data-lang="de" data-field="label">Flachdach / Flachdach</td>
<td class="pbs-lang-col" data-lang="de" data-field="definition">Schnittstelle zwischen den Bauteilen ARC-ROOF-FLAT und ARC-ROOF-FLAT.</td>
<td class="pbs-lang-col" data-lang="de" data-field="scope_note"></td>
<td class="pbs-lang-col" data-lang="en" data-field="label">Flat roof / Flat roof</td>
<td class="pbs-lang-col" data-lang="en" data-field="definition">Interface between the elements ARC-ROOF-FLAT and ARC-ROOF-FLAT.</td>
<td class="pbs-lang-col" data-lang="en" data-field="scope_note"></td>
</tr>
<tr>
<td>DT-ROOF-FLAT-X-ROOF-FLAT-MOVEMENT-JOINT</td>
<td>IF-ROOF-FLAT-X-ROOF-FLAT</td>
<td class="pbs-lang-col" data-lang="de" data-field="label">Dilatationsfuge Flachdach</td>
<td class="pbs-lang-col" data-lang="de" data-field="definition">Fuge durch Tragwerk, Dämmung und Abdichtung zwischen zwei Dachabschnitten.</td>
<td class="pbs-lang-col" data-lang="de" data-field="scope_note"></td>
<td class="pbs-lang-col" data-lang="en" data-field="label">Flat roof movement joint</td>
<td class="pbs-lang-col" data-lang="en" data-field="definition">Joint through structure, insulation, and waterproofing between two roof sections.</td>
<td class="pbs-lang-col" data-lang="en" data-field="scope_note"></td>
</tr>
<tr>
<td>IF-ROOF-FLAT-X-ROOF-PITCH</td>
<td></td>
<td class="pbs-lang-col" data-lang="de" data-field="label">Flachdach / Steildach</td>
<td class="pbs-lang-col" data-lang="de" data-field="definition">Schnittstelle zwischen den Bauteilen ARC-ROOF-FLAT und ARC-ROOF-PITCH.</td>
<td class="pbs-lang-col" data-lang="de" data-field="scope_note"></td>
<td class="pbs-lang-col" data-lang="en" data-field="label">Flat roof / Pitched roof</td>
<td class="pbs-lang-col" data-lang="en" data-field="definition">Interface between the elements ARC-ROOF-FLAT and ARC-ROOF-PITCH.</td>
<td class="pbs-lang-col" data-lang="en" data-field="scope_note"></td>
</tr>
<tr>
<td>DT-ROOF-FLAT-X-ROOF-PITCH-TRANSITION</td>
<td>IF-ROOF-FLAT-X-ROOF-PITCH</td>
<td class="pbs-lang-col" data-lang="de" data-field="label">Flachdach an Steildach</td>
<td class="pbs-lang-col" data-lang="de" data-field="definition">Ein Flachdach trifft auf ein Steildach.</td>
<td class="pbs-lang-col" data-lang="de" data-field="scope_note"></td>
<td class="pbs-lang-col" data-lang="en" data-field="label">Flat roof to pitched roof</td>
<td class="pbs-lang-col" data-lang="en" data-field="definition">A flat roof meets a pitched roof.</td>
<td class="pbs-lang-col" data-lang="en" data-field="scope_note"></td>
</tr>
<tr>
<td>IF-ROOF-FLAT-X-WINDOW</td>
<td></td>
<td class="pbs-lang-col" data-lang="de" data-field="label">Flachdach / Fenster</td>
<td class="pbs-lang-col" data-lang="de" data-field="definition">Schnittstelle zwischen den Bauteilen ARC-ROOF-FLAT und WINDOW.</td>
<td class="pbs-lang-col" data-lang="de" data-field="scope_note"></td>
<td class="pbs-lang-col" data-lang="en" data-field="label">Flat roof / Window</td>
<td class="pbs-lang-col" data-lang="en" data-field="definition">Interface between the elements ARC-ROOF-FLAT and WINDOW.</td>
<td class="pbs-lang-col" data-lang="en" data-field="scope_note"></td>
</tr>
<tr>
<td>DT-ROOF-FLAT-X-WINDOW-ROOFLIGHT</td>
<td>IF-ROOF-FLAT-X-WINDOW</td>
<td class="pbs-lang-col" data-lang="de" data-field="label">Oberlicht im Flachdach</td>
<td class="pbs-lang-col" data-lang="de" data-field="definition">Umlaufender Anschluss eines Oberlichts an das Flachdach.</td>
<td class="pbs-lang-col" data-lang="de" data-field="scope_note"></td>
<td class="pbs-lang-col" data-lang="en" data-field="label">Rooflight in flat roof</td>
<td class="pbs-lang-col" data-lang="en" data-field="definition">Perimeter connection of a rooflight to the flat roof.</td>
<td class="pbs-lang-col" data-lang="en" data-field="scope_note"></td>
</tr>
<tr>
<td>DT-ROOF-FLAT-X-WINDOW-THRESHOLD</td>
<td>IF-ROOF-FLAT-X-WINDOW</td>
<td class="pbs-lang-col" data-lang="de" data-field="label">Bodentiefes Fenster an Dachterrasse</td>
<td class="pbs-lang-col" data-lang="de" data-field="definition">Unterer Anschluss eines bodentiefen Fensters an ein als Terrasse genutztes Flachdach.</td>
<td class="pbs-lang-col" data-lang="de" data-field="scope_note"></td>
<td class="pbs-lang-col" data-lang="en" data-field="label">Floor-level window at roof terrace</td>
<td class="pbs-lang-col" data-lang="en" data-field="definition">Lower connection of a floor-level window to a flat roof used as a terrace.</td>
<td class="pbs-lang-col" data-lang="en" data-field="scope_note"></td>
</tr>
<tr>
<td>IF-ROOF-PITCH-X-ROOF-PITCH</td>
<td></td>
<td class="pbs-lang-col" data-lang="de" data-field="label">Steildach / Steildach</td>
<td class="pbs-lang-col" data-lang="de" data-field="definition">Schnittstelle zwischen den Bauteilen ARC-ROOF-PITCH und ARC-ROOF-PITCH.</td>
<td class="pbs-lang-col" data-lang="de" data-field="scope_note"></td>
<td class="pbs-lang-col" data-lang="en" data-field="label">Pitched roof / Pitched roof</td>
<td class="pbs-lang-col" data-lang="en" data-field="definition">Interface between the elements ARC-ROOF-PITCH and ARC-ROOF-PITCH.</td>
<td class="pbs-lang-col" data-lang="en" data-field="scope_note"></td>
</tr>
<tr>
<td>DT-ROOF-PITCH-X-ROOF-PITCH-HIP</td>
<td>IF-ROOF-PITCH-X-ROOF-PITCH</td>
<td class="pbs-lang-col" data-lang="de" data-field="label">Grat</td>
<td class="pbs-lang-col" data-lang="de" data-field="definition">Zwei Dachflächen treffen an einer geneigten Aussenkante zusammen.</td>
<td class="pbs-lang-col" data-lang="de" data-field="scope_note"></td>
<td class="pbs-lang-col" data-lang="en" data-field="label">Hip</td>
<td class="pbs-lang-col" data-lang="en" data-field="definition">Two roof slopes meet at a sloping external edge.</td>
<td class="pbs-lang-col" data-lang="en" data-field="scope_note"></td>
</tr>
<tr>
<td>DT-ROOF-PITCH-X-ROOF-PITCH-RIDGE</td>
<td>IF-ROOF-PITCH-X-ROOF-PITCH</td>
<td class="pbs-lang-col" data-lang="de" data-field="label">First</td>
<td class="pbs-lang-col" data-lang="de" data-field="definition">Zwei Dachflächen treffen an der oberen horizontalen Kante zusammen.</td>
<td class="pbs-lang-col" data-lang="de" data-field="scope_note"></td>
<td class="pbs-lang-col" data-lang="en" data-field="label">Ridge</td>
<td class="pbs-lang-col" data-lang="en" data-field="definition">Two roof slopes meet at the upper horizontal edge.</td>
<td class="pbs-lang-col" data-lang="en" data-field="scope_note"></td>
</tr>
<tr>
<td>DT-ROOF-PITCH-X-ROOF-PITCH-VALLEY</td>
<td>IF-ROOF-PITCH-X-ROOF-PITCH</td>
<td class="pbs-lang-col" data-lang="de" data-field="label">Kehle</td>
<td class="pbs-lang-col" data-lang="de" data-field="definition">Zwei Dachflächen treffen an einer geneigten Innenkante zusammen, in der Wasser abläuft.</td>
<td class="pbs-lang-col" data-lang="de" data-field="scope_note"></td>
<td class="pbs-lang-col" data-lang="en" data-field="label">Valley</td>
<td class="pbs-lang-col" data-lang="en" data-field="definition">Two roof slopes meet at a sloping internal edge that collects water.</td>
<td class="pbs-lang-col" data-lang="en" data-field="scope_note"></td>
</tr>
<tr>
<td>IF-ROOF-PITCH-X-WINDOW</td>
<td></td>
<td class="pbs-lang-col" data-lang="de" data-field="label">Steildach / Fenster</td>
<td class="pbs-lang-col" data-lang="de" data-field="definition">Schnittstelle zwischen den Bauteilen ARC-ROOF-PITCH und WINDOW.</td>
<td class="pbs-lang-col" data-lang="de" data-field="scope_note"></td>
<td class="pbs-lang-col" data-lang="en" data-field="label">Pitched roof / Window</td>
<td class="pbs-lang-col" data-lang="en" data-field="definition">Interface between the elements ARC-ROOF-PITCH and WINDOW.</td>
<td class="pbs-lang-col" data-lang="en" data-field="scope_note"></td>
</tr>
<tr>
<td>DT-ROOF-PITCH-X-WINDOW-ROOF-WINDOW</td>
<td>IF-ROOF-PITCH-X-WINDOW</td>
<td class="pbs-lang-col" data-lang="de" data-field="label">Dachfenster im Steildach</td>
<td class="pbs-lang-col" data-lang="de" data-field="definition">Umlaufender Anschluss eines Dachfensters an das Steildach.</td>
<td class="pbs-lang-col" data-lang="de" data-field="scope_note"></td>
<td class="pbs-lang-col" data-lang="en" data-field="label">Roof window in pitched roof</td>
<td class="pbs-lang-col" data-lang="en" data-field="definition">Perimeter connection of a roof window to the pitched roof.</td>
<td class="pbs-lang-col" data-lang="en" data-field="scope_note"></td>
</tr>
<tr>
<td>IF-SLAB-BALCONY-X-RAILING</td>
<td></td>
<td class="pbs-lang-col" data-lang="de" data-field="label">Balkon / Geländer und Absturzsicherung</td>
<td class="pbs-lang-col" data-lang="de" data-field="definition">Schnittstelle zwischen den Bauteilen ARC-SLAB-BALCONY und ARC-RAILING.</td>
<td class="pbs-lang-col" data-lang="de" data-field="scope_note"></td>
<td class="pbs-lang-col" data-lang="en" data-field="label">Balcony slab / Railing and fall protection</td>
<td class="pbs-lang-col" data-lang="en" data-field="definition">Interface between the elements ARC-SLAB-BALCONY and ARC-RAILING.</td>
<td class="pbs-lang-col" data-lang="en" data-field="scope_note"></td>
</tr>
<tr>
<td>DT-SLAB-BALCONY-X-RAILING-FIXING</td>
<td>IF-SLAB-BALCONY-X-RAILING</td>
<td class="pbs-lang-col" data-lang="de" data-field="label">Geländer an Balkonplatte</td>
<td class="pbs-lang-col" data-lang="de" data-field="definition">Ein Geländer ist auf oder an der Stirn der Balkonplatte befestigt.</td>
<td class="pbs-lang-col" data-lang="de" data-field="scope_note"></td>
<td class="pbs-lang-col" data-lang="en" data-field="label">Railing on balcony slab</td>
<td class="pbs-lang-col" data-lang="en" data-field="definition">A railing is fixed to the top or front of the balcony slab.</td>
<td class="pbs-lang-col" data-lang="en" data-field="scope_note"></td>
</tr>
<tr>
<td>IF-SLAB-BASE-X-COLUMN</td>
<td></td>
<td class="pbs-lang-col" data-lang="de" data-field="label">Bodenplatte / Stütze</td>
<td class="pbs-lang-col" data-lang="de" data-field="definition">Schnittstelle zwischen den Bauteilen ARC-SLAB-BASE und ARC-COLUMN.</td>
<td class="pbs-lang-col" data-lang="de" data-field="scope_note"></td>
<td class="pbs-lang-col" data-lang="en" data-field="label">Base slab / Column</td>
<td class="pbs-lang-col" data-lang="en" data-field="definition">Interface between the elements ARC-SLAB-BASE and ARC-COLUMN.</td>
<td class="pbs-lang-col" data-lang="en" data-field="scope_note"></td>
</tr>
<tr>
<td>DT-SLAB-BASE-X-COLUMN-FOOT</td>
<td>IF-SLAB-BASE-X-COLUMN</td>
<td class="pbs-lang-col" data-lang="de" data-field="label">Stützenfuss auf Bodenplatte</td>
<td class="pbs-lang-col" data-lang="de" data-field="definition">Eine Stütze steht auf der Bodenplatte.</td>
<td class="pbs-lang-col" data-lang="de" data-field="scope_note"></td>
<td class="pbs-lang-col" data-lang="en" data-field="label">Column on base slab</td>
<td class="pbs-lang-col" data-lang="en" data-field="definition">A column stands on the base slab.</td>
<td class="pbs-lang-col" data-lang="en" data-field="scope_note"></td>
</tr>
<tr>
<td>IF-SLAB-BASE-X-DOOR</td>
<td></td>
<td class="pbs-lang-col" data-lang="de" data-field="label">Bodenplatte / Tür</td>
<td class="pbs-lang-col" data-lang="de" data-field="definition">Schnittstelle zwischen den Bauteilen ARC-SLAB-BASE und DOOR.</td>
<td class="pbs-lang-col" data-lang="de" data-field="scope_note"></td>
<td class="pbs-lang-col" data-lang="en" data-field="label">Base slab / Door</td>
<td class="pbs-lang-col" data-lang="en" data-field="definition">Interface between the elements ARC-SLAB-BASE and DOOR.</td>
<td class="pbs-lang-col" data-lang="en" data-field="scope_note"></td>
</tr>
<tr>
<td>DT-SLAB-BASE-X-DOOR-THRESHOLD</td>
<td>IF-SLAB-BASE-X-DOOR</td>
<td class="pbs-lang-col" data-lang="de" data-field="label">Aussentürschwelle auf Bodenplatte</td>
<td class="pbs-lang-col" data-lang="de" data-field="definition">Unterer Anschluss einer Aussentür an die Bodenplatte.</td>
<td class="pbs-lang-col" data-lang="de" data-field="scope_note"></td>
<td class="pbs-lang-col" data-lang="en" data-field="label">Exterior door threshold on base slab</td>
<td class="pbs-lang-col" data-lang="en" data-field="definition">Lower connection of an exterior door to the base slab.</td>
<td class="pbs-lang-col" data-lang="en" data-field="scope_note"></td>
</tr>
<tr>
<td>IF-SLAB-BASE-X-FOOTING</td>
<td></td>
<td class="pbs-lang-col" data-lang="de" data-field="label">Bodenplatte / Fundament</td>
<td class="pbs-lang-col" data-lang="de" data-field="definition">Schnittstelle zwischen den Bauteilen ARC-SLAB-BASE und ARC-FOOTING.</td>
<td class="pbs-lang-col" data-lang="de" data-field="scope_note"></td>
<td class="pbs-lang-col" data-lang="en" data-field="label">Base slab / Footing</td>
<td class="pbs-lang-col" data-lang="en" data-field="definition">Interface between the elements ARC-SLAB-BASE and ARC-FOOTING.</td>
<td class="pbs-lang-col" data-lang="en" data-field="scope_note"></td>
</tr>
<tr>
<td>DT-SLAB-BASE-X-FOOTING-BEARING</td>
<td>IF-SLAB-BASE-X-FOOTING</td>
<td class="pbs-lang-col" data-lang="de" data-field="label">Bodenplatte auf Fundament</td>
<td class="pbs-lang-col" data-lang="de" data-field="definition">Die Bodenplatte liegt auf einem Fundament auf oder ist mit ihm verbunden.</td>
<td class="pbs-lang-col" data-lang="de" data-field="scope_note"></td>
<td class="pbs-lang-col" data-lang="en" data-field="label">Base slab on footing</td>
<td class="pbs-lang-col" data-lang="en" data-field="definition">The base slab bears on or is joined to a footing.</td>
<td class="pbs-lang-col" data-lang="en" data-field="scope_note"></td>
</tr>
<tr>
<td>IF-SLAB-BASE-X-SLAB-BASE</td>
<td></td>
<td class="pbs-lang-col" data-lang="de" data-field="label">Bodenplatte / Bodenplatte</td>
<td class="pbs-lang-col" data-lang="de" data-field="definition">Schnittstelle zwischen den Bauteilen ARC-SLAB-BASE und ARC-SLAB-BASE.</td>
<td class="pbs-lang-col" data-lang="de" data-field="scope_note"></td>
<td class="pbs-lang-col" data-lang="en" data-field="label">Base slab / Base slab</td>
<td class="pbs-lang-col" data-lang="en" data-field="definition">Interface between the elements ARC-SLAB-BASE and ARC-SLAB-BASE.</td>
<td class="pbs-lang-col" data-lang="en" data-field="scope_note"></td>
</tr>
<tr>
<td>DT-SLAB-BASE-X-SLAB-BASE-JOINT</td>
<td>IF-SLAB-BASE-X-SLAB-BASE</td>
<td class="pbs-lang-col" data-lang="de" data-field="label">Fuge Bodenplatte</td>
<td class="pbs-lang-col" data-lang="de" data-field="definition">Arbeits- oder Dilatationsfuge zwischen zwei Abschnitten der Bodenplatte.</td>
<td class="pbs-lang-col" data-lang="de" data-field="scope_note"></td>
<td class="pbs-lang-col" data-lang="en" data-field="label">Base slab joint</td>
<td class="pbs-lang-col" data-lang="en" data-field="definition">Construction or movement joint between two sections of the base slab.</td>
<td class="pbs-lang-col" data-lang="en" data-field="scope_note"></td>
</tr>
<tr>
<td>IF-SLAB-BASE-X-STAIR</td>
<td></td>
<td class="pbs-lang-col" data-lang="de" data-field="label">Bodenplatte / Treppe</td>
<td class="pbs-lang-col" data-lang="de" data-field="definition">Schnittstelle zwischen den Bauteilen ARC-SLAB-BASE und ARC-STAIR.</td>
<td class="pbs-lang-col" data-lang="de" data-field="scope_note"></td>
<td class="pbs-lang-col" data-lang="en" data-field="label">Base slab / Stair</td>
<td class="pbs-lang-col" data-lang="en" data-field="definition">Interface between the elements ARC-SLAB-BASE and ARC-STAIR.</td>
<td class="pbs-lang-col" data-lang="en" data-field="scope_note"></td>
</tr>
<tr>
<td>DT-SLAB-BASE-X-STAIR-FOOT</td>
<td>IF-SLAB-BASE-X-STAIR</td>
<td class="pbs-lang-col" data-lang="de" data-field="label">Treppenfuss auf Bodenplatte</td>
<td class="pbs-lang-col" data-lang="de" data-field="definition">Der unterste Treppenlauf beginnt auf der Bodenplatte.</td>
<td class="pbs-lang-col" data-lang="de" data-field="scope_note"></td>
<td class="pbs-lang-col" data-lang="en" data-field="label">Stair foot on base slab</td>
<td class="pbs-lang-col" data-lang="en" data-field="definition">The lowest stair flight starts on the base slab.</td>
<td class="pbs-lang-col" data-lang="en" data-field="scope_note"></td>
</tr>
<tr>
<td>IF-SLAB-BASE-X-WINDOW</td>
<td></td>
<td class="pbs-lang-col" data-lang="de" data-field="label">Bodenplatte / Fenster</td>
<td class="pbs-lang-col" data-lang="de" data-field="definition">Schnittstelle zwischen den Bauteilen ARC-SLAB-BASE und WINDOW.</td>
<td class="pbs-lang-col" data-lang="de" data-field="scope_note"></td>
<td class="pbs-lang-col" data-lang="en" data-field="label">Base slab / Window</td>
<td class="pbs-lang-col" data-lang="en" data-field="definition">Interface between the elements ARC-SLAB-BASE and WINDOW.</td>
<td class="pbs-lang-col" data-lang="en" data-field="scope_note"></td>
</tr>
<tr>
<td>DT-SLAB-BASE-X-WINDOW-THRESHOLD</td>
<td>IF-SLAB-BASE-X-WINDOW</td>
<td class="pbs-lang-col" data-lang="de" data-field="label">Bodentiefes Fenster auf Terrainhöhe</td>
<td class="pbs-lang-col" data-lang="de" data-field="definition">Unterer Anschluss eines bodentiefen Fensters an die Bodenplatte.</td>
<td class="pbs-lang-col" data-lang="de" data-field="scope_note"></td>
<td class="pbs-lang-col" data-lang="en" data-field="label">Floor-level window at ground level</td>
<td class="pbs-lang-col" data-lang="en" data-field="definition">Lower connection of a floor-level window to the base slab.</td>
<td class="pbs-lang-col" data-lang="en" data-field="scope_note"></td>
</tr>
<tr>
<td>IF-SLAB-FLOOR-X-BEAM</td>
<td></td>
<td class="pbs-lang-col" data-lang="de" data-field="label">Geschossdecke / Unterzug oder Überzug</td>
<td class="pbs-lang-col" data-lang="de" data-field="definition">Schnittstelle zwischen den Bauteilen ARC-SLAB-FLOOR und ARC-BEAM.</td>
<td class="pbs-lang-col" data-lang="de" data-field="scope_note"></td>
<td class="pbs-lang-col" data-lang="en" data-field="label">Floor slab / Beam</td>
<td class="pbs-lang-col" data-lang="en" data-field="definition">Interface between the elements ARC-SLAB-FLOOR and ARC-BEAM.</td>
<td class="pbs-lang-col" data-lang="en" data-field="scope_note"></td>
</tr>
<tr>
<td>DT-SLAB-FLOOR-X-BEAM-BEARING</td>
<td>IF-SLAB-FLOOR-X-BEAM</td>
<td class="pbs-lang-col" data-lang="de" data-field="label">Geschossdecke auf Träger</td>
<td class="pbs-lang-col" data-lang="de" data-field="definition">Die Geschossdecke liegt auf einem Träger auf oder ist mit ihm verbunden.</td>
<td class="pbs-lang-col" data-lang="de" data-field="scope_note"></td>
<td class="pbs-lang-col" data-lang="en" data-field="label">Floor slab on beam</td>
<td class="pbs-lang-col" data-lang="en" data-field="definition">The floor slab bears on or is joined to a beam.</td>
<td class="pbs-lang-col" data-lang="en" data-field="scope_note"></td>
</tr>
<tr>
<td>IF-SLAB-FLOOR-X-COLUMN</td>
<td></td>
<td class="pbs-lang-col" data-lang="de" data-field="label">Geschossdecke / Stütze</td>
<td class="pbs-lang-col" data-lang="de" data-field="definition">Schnittstelle zwischen den Bauteilen ARC-SLAB-FLOOR und ARC-COLUMN.</td>
<td class="pbs-lang-col" data-lang="de" data-field="scope_note"></td>
<td class="pbs-lang-col" data-lang="en" data-field="label">Floor slab / Column</td>
<td class="pbs-lang-col" data-lang="en" data-field="definition">Interface between the elements ARC-SLAB-FLOOR and ARC-COLUMN.</td>
<td class="pbs-lang-col" data-lang="en" data-field="scope_note"></td>
</tr>
<tr>
<td>DT-SLAB-FLOOR-X-COLUMN-FOOT</td>
<td>IF-SLAB-FLOOR-X-COLUMN</td>
<td class="pbs-lang-col" data-lang="de" data-field="label">Stützenfuss auf Geschossdecke</td>
<td class="pbs-lang-col" data-lang="de" data-field="definition">Eine Stütze steht auf der Geschossdecke.</td>
<td class="pbs-lang-col" data-lang="de" data-field="scope_note"></td>
<td class="pbs-lang-col" data-lang="en" data-field="label">Column foot on slab</td>
<td class="pbs-lang-col" data-lang="en" data-field="definition">A column stands on the floor slab.</td>
<td class="pbs-lang-col" data-lang="en" data-field="scope_note"></td>
</tr>
<tr>
<td>DT-SLAB-FLOOR-X-COLUMN-HEAD</td>
<td>IF-SLAB-FLOOR-X-COLUMN</td>
<td class="pbs-lang-col" data-lang="de" data-field="label">Stützenkopf an Geschossdecke</td>
<td class="pbs-lang-col" data-lang="de" data-field="definition">Die Geschossdecke liegt auf einer Stütze auf.</td>
<td class="pbs-lang-col" data-lang="de" data-field="scope_note"></td>
<td class="pbs-lang-col" data-lang="en" data-field="label">Column head at slab</td>
<td class="pbs-lang-col" data-lang="en" data-field="definition">The floor slab bears on a column.</td>
<td class="pbs-lang-col" data-lang="en" data-field="scope_note"></td>
</tr>
<tr>
<td>IF-SLAB-FLOOR-X-DOOR</td>
<td></td>
<td class="pbs-lang-col" data-lang="de" data-field="label">Geschossdecke / Tür</td>
<td class="pbs-lang-col" data-lang="de" data-field="definition">Schnittstelle zwischen den Bauteilen ARC-SLAB-FLOOR und DOOR.</td>
<td class="pbs-lang-col" data-lang="de" data-field="scope_note"></td>
<td class="pbs-lang-col" data-lang="en" data-field="label">Floor slab / Door</td>
<td class="pbs-lang-col" data-lang="en" data-field="definition">Interface between the elements ARC-SLAB-FLOOR and DOOR.</td>
<td class="pbs-lang-col" data-lang="en" data-field="scope_note"></td>
</tr>
<tr>
<td>DT-SLAB-FLOOR-X-DOOR-THRESHOLD</td>
<td>IF-SLAB-FLOOR-X-DOOR</td>
<td class="pbs-lang-col" data-lang="de" data-field="label">Aussentürschwelle auf Geschossdecke</td>
<td class="pbs-lang-col" data-lang="de" data-field="definition">Unterer Anschluss einer Aussentür an die Geschossdecke, auch beim Zugang zu einem Balkon.</td>
<td class="pbs-lang-col" data-lang="de" data-field="scope_note"></td>
<td class="pbs-lang-col" data-lang="en" data-field="label">Exterior door threshold on floor slab</td>
<td class="pbs-lang-col" data-lang="en" data-field="definition">Lower connection of an exterior door to the floor slab, including access to a balcony.</td>
<td class="pbs-lang-col" data-lang="en" data-field="scope_note"></td>
</tr>
<tr>
<td>IF-SLAB-FLOOR-X-RAILING</td>
<td></td>
<td class="pbs-lang-col" data-lang="de" data-field="label">Geschossdecke / Geländer und Absturzsicherung</td>
<td class="pbs-lang-col" data-lang="de" data-field="definition">Schnittstelle zwischen den Bauteilen ARC-SLAB-FLOOR und ARC-RAILING.</td>
<td class="pbs-lang-col" data-lang="de" data-field="scope_note"></td>
<td class="pbs-lang-col" data-lang="en" data-field="label">Floor slab / Railing and fall protection</td>
<td class="pbs-lang-col" data-lang="en" data-field="definition">Interface between the elements ARC-SLAB-FLOOR and ARC-RAILING.</td>
<td class="pbs-lang-col" data-lang="en" data-field="scope_note"></td>
</tr>
<tr>
<td>DT-SLAB-FLOOR-X-RAILING-FIXING</td>
<td>IF-SLAB-FLOOR-X-RAILING</td>
<td class="pbs-lang-col" data-lang="de" data-field="label">Geländer an Deckenrand</td>
<td class="pbs-lang-col" data-lang="de" data-field="definition">Ein Geländer ist am freien Rand einer Geschossdecke befestigt.</td>
<td class="pbs-lang-col" data-lang="de" data-field="scope_note"></td>
<td class="pbs-lang-col" data-lang="en" data-field="label">Railing at slab edge</td>
<td class="pbs-lang-col" data-lang="en" data-field="definition">A railing is fixed to the open edge of a floor slab.</td>
<td class="pbs-lang-col" data-lang="en" data-field="scope_note"></td>
</tr>
<tr>
<td>IF-SLAB-FLOOR-X-SLAB-BALCONY</td>
<td></td>
<td class="pbs-lang-col" data-lang="de" data-field="label">Geschossdecke / Balkon</td>
<td class="pbs-lang-col" data-lang="de" data-field="definition">Schnittstelle zwischen den Bauteilen ARC-SLAB-FLOOR und ARC-SLAB-BALCONY.</td>
<td class="pbs-lang-col" data-lang="de" data-field="scope_note"></td>
<td class="pbs-lang-col" data-lang="en" data-field="label">Floor slab / Balcony slab</td>
<td class="pbs-lang-col" data-lang="en" data-field="definition">Interface between the elements ARC-SLAB-FLOOR and ARC-SLAB-BALCONY.</td>
<td class="pbs-lang-col" data-lang="en" data-field="scope_note"></td>
</tr>
<tr>
<td>DT-SLAB-FLOOR-X-SLAB-BALCONY-THERMAL-BREAK</td>
<td>IF-SLAB-FLOOR-X-SLAB-BALCONY</td>
<td class="pbs-lang-col" data-lang="de" data-field="label">Kragplattenanschluss</td>
<td class="pbs-lang-col" data-lang="de" data-field="definition">Die Balkonplatte ist thermisch getrennt an die Geschossdecke angeschlossen.</td>
<td class="pbs-lang-col" data-lang="de" data-field="scope_note"></td>
<td class="pbs-lang-col" data-lang="en" data-field="label">Balcony slab connection</td>
<td class="pbs-lang-col" data-lang="en" data-field="definition">The balcony slab is connected to the floor slab through a thermal break.</td>
<td class="pbs-lang-col" data-lang="en" data-field="scope_note"></td>
</tr>
<tr>
<td>IF-SLAB-FLOOR-X-SLAB-FLOOR</td>
<td></td>
<td class="pbs-lang-col" data-lang="de" data-field="label">Geschossdecke / Geschossdecke</td>
<td class="pbs-lang-col" data-lang="de" data-field="definition">Schnittstelle zwischen den Bauteilen ARC-SLAB-FLOOR und ARC-SLAB-FLOOR.</td>
<td class="pbs-lang-col" data-lang="de" data-field="scope_note"></td>
<td class="pbs-lang-col" data-lang="en" data-field="label">Floor slab / Floor slab</td>
<td class="pbs-lang-col" data-lang="en" data-field="definition">Interface between the elements ARC-SLAB-FLOOR and ARC-SLAB-FLOOR.</td>
<td class="pbs-lang-col" data-lang="en" data-field="scope_note"></td>
</tr>
<tr>
<td>DT-SLAB-FLOOR-X-SLAB-FLOOR-JOINT</td>
<td>IF-SLAB-FLOOR-X-SLAB-FLOOR</td>
<td class="pbs-lang-col" data-lang="de" data-field="label">Fuge Geschossdecke</td>
<td class="pbs-lang-col" data-lang="de" data-field="definition">Arbeits-, Element- oder Dilatationsfuge zwischen zwei Deckenabschnitten.</td>
<td class="pbs-lang-col" data-lang="de" data-field="scope_note"></td>
<td class="pbs-lang-col" data-lang="en" data-field="label">Floor slab joint</td>
<td class="pbs-lang-col" data-lang="en" data-field="definition">Construction, element, or movement joint between two slab sections.</td>
<td class="pbs-lang-col" data-lang="en" data-field="scope_note"></td>
</tr>
<tr>
<td>DT-SLAB-FLOOR-X-SLAB-FLOOR-STEP</td>
<td>IF-SLAB-FLOOR-X-SLAB-FLOOR</td>
<td class="pbs-lang-col" data-lang="de" data-field="label">Deckenversatz</td>
<td class="pbs-lang-col" data-lang="de" data-field="definition">Zwei Deckenabschnitte auf unterschiedlicher Höhe treffen zusammen.</td>
<td class="pbs-lang-col" data-lang="de" data-field="scope_note"></td>
<td class="pbs-lang-col" data-lang="en" data-field="label">Floor slab step</td>
<td class="pbs-lang-col" data-lang="en" data-field="definition">Two slab sections at different heights meet.</td>
<td class="pbs-lang-col" data-lang="en" data-field="scope_note"></td>
</tr>
<tr>
<td>IF-SLAB-FLOOR-X-STAIR</td>
<td></td>
<td class="pbs-lang-col" data-lang="de" data-field="label">Geschossdecke / Treppe</td>
<td class="pbs-lang-col" data-lang="de" data-field="definition">Schnittstelle zwischen den Bauteilen ARC-SLAB-FLOOR und ARC-STAIR.</td>
<td class="pbs-lang-col" data-lang="de" data-field="scope_note"></td>
<td class="pbs-lang-col" data-lang="en" data-field="label">Floor slab / Stair</td>
<td class="pbs-lang-col" data-lang="en" data-field="definition">Interface between the elements ARC-SLAB-FLOOR and ARC-STAIR.</td>
<td class="pbs-lang-col" data-lang="en" data-field="scope_note"></td>
</tr>
<tr>
<td>DT-SLAB-FLOOR-X-STAIR-SUPPORT</td>
<td>IF-SLAB-FLOOR-X-STAIR</td>
<td class="pbs-lang-col" data-lang="de" data-field="label">Treppenauflager Geschossdecke</td>
<td class="pbs-lang-col" data-lang="de" data-field="definition">Ein Treppenlauf beginnt oder endet an der Geschossdecke.</td>
<td class="pbs-lang-col" data-lang="de" data-field="scope_note"></td>
<td class="pbs-lang-col" data-lang="en" data-field="label">Stair to floor slab</td>
<td class="pbs-lang-col" data-lang="en" data-field="definition">A stair flight starts or ends at the floor slab.</td>
<td class="pbs-lang-col" data-lang="en" data-field="scope_note"></td>
</tr>
<tr>
<td>IF-SLAB-FLOOR-X-WINDOW</td>
<td></td>
<td class="pbs-lang-col" data-lang="de" data-field="label">Geschossdecke / Fenster</td>
<td class="pbs-lang-col" data-lang="de" data-field="definition">Schnittstelle zwischen den Bauteilen ARC-SLAB-FLOOR und WINDOW.</td>
<td class="pbs-lang-col" data-lang="de" data-field="scope_note"></td>
<td class="pbs-lang-col" data-lang="en" data-field="label">Floor slab / Window</td>
<td class="pbs-lang-col" data-lang="en" data-field="definition">Interface between the elements ARC-SLAB-FLOOR and WINDOW.</td>
<td class="pbs-lang-col" data-lang="en" data-field="scope_note"></td>
</tr>
<tr>
<td>DT-SLAB-FLOOR-X-WINDOW-THRESHOLD</td>
<td>IF-SLAB-FLOOR-X-WINDOW</td>
<td class="pbs-lang-col" data-lang="de" data-field="label">Bodentiefes Fenster auf Geschossdecke</td>
<td class="pbs-lang-col" data-lang="de" data-field="definition">Unterer Anschluss eines bodentiefen Fensters an die Geschossdecke.</td>
<td class="pbs-lang-col" data-lang="de" data-field="scope_note"></td>
<td class="pbs-lang-col" data-lang="en" data-field="label">Floor-level window on floor slab</td>
<td class="pbs-lang-col" data-lang="en" data-field="definition">Lower connection of a floor-level window to the floor slab.</td>
<td class="pbs-lang-col" data-lang="en" data-field="scope_note"></td>
</tr>
<tr>
<td>IF-STAIR-X-RAILING</td>
<td></td>
<td class="pbs-lang-col" data-lang="de" data-field="label">Treppe / Geländer und Absturzsicherung</td>
<td class="pbs-lang-col" data-lang="de" data-field="definition">Schnittstelle zwischen den Bauteilen ARC-STAIR und ARC-RAILING.</td>
<td class="pbs-lang-col" data-lang="de" data-field="scope_note"></td>
<td class="pbs-lang-col" data-lang="en" data-field="label">Stair / Railing and fall protection</td>
<td class="pbs-lang-col" data-lang="en" data-field="definition">Interface between the elements ARC-STAIR and ARC-RAILING.</td>
<td class="pbs-lang-col" data-lang="en" data-field="scope_note"></td>
</tr>
<tr>
<td>DT-STAIR-X-RAILING-FIXING</td>
<td>IF-STAIR-X-RAILING</td>
<td class="pbs-lang-col" data-lang="de" data-field="label">Geländer an Treppe</td>
<td class="pbs-lang-col" data-lang="de" data-field="definition">Ein Geländer ist am Treppenlauf oder Podest befestigt.</td>
<td class="pbs-lang-col" data-lang="de" data-field="scope_note"></td>
<td class="pbs-lang-col" data-lang="en" data-field="label">Railing on stair</td>
<td class="pbs-lang-col" data-lang="en" data-field="definition">A railing is fixed to the stair flight or landing.</td>
<td class="pbs-lang-col" data-lang="en" data-field="scope_note"></td>
</tr>
<tr>
<td>IF-WALL-CLAD-EXT-X-WALL-CLAD-EXT</td>
<td></td>
<td class="pbs-lang-col" data-lang="de" data-field="label">Fassadenbekleidung / Fassadenbekleidung</td>
<td class="pbs-lang-col" data-lang="de" data-field="definition">Schnittstelle zwischen den Bauteilen ARC-WALL-CLAD-EXT und ARC-WALL-CLAD-EXT.</td>
<td class="pbs-lang-col" data-lang="de" data-field="scope_note"></td>
<td class="pbs-lang-col" data-lang="en" data-field="label">Facade cladding / Facade cladding</td>
<td class="pbs-lang-col" data-lang="en" data-field="definition">Interface between the elements ARC-WALL-CLAD-EXT and ARC-WALL-CLAD-EXT.</td>
<td class="pbs-lang-col" data-lang="en" data-field="scope_note"></td>
</tr>
<tr>
<td>DT-WALL-CLAD-EXT-X-WALL-CLAD-EXT-PANEL-JOINT</td>
<td>IF-WALL-CLAD-EXT-X-WALL-CLAD-EXT</td>
<td class="pbs-lang-col" data-lang="de" data-field="label">Bekleidungsfuge</td>
<td class="pbs-lang-col" data-lang="de" data-field="definition">Regelfuge zwischen Teilen derselben Bekleidung.</td>
<td class="pbs-lang-col" data-lang="de" data-field="scope_note"></td>
<td class="pbs-lang-col" data-lang="en" data-field="label">Cladding joint</td>
<td class="pbs-lang-col" data-lang="en" data-field="definition">Regular joint between parts of the same cladding.</td>
<td class="pbs-lang-col" data-lang="en" data-field="scope_note"></td>
</tr>
<tr>
<td>DT-WALL-CLAD-EXT-X-WALL-CLAD-EXT-TRANSITION</td>
<td>IF-WALL-CLAD-EXT-X-WALL-CLAD-EXT</td>
<td class="pbs-lang-col" data-lang="de" data-field="label">Materialwechsel Bekleidung</td>
<td class="pbs-lang-col" data-lang="de" data-field="definition">Zwei unterschiedliche Bekleidungsprodukte treffen auf derselben Aussenwand zusammen.</td>
<td class="pbs-lang-col" data-lang="de" data-field="scope_note"></td>
<td class="pbs-lang-col" data-lang="en" data-field="label">Change of cladding</td>
<td class="pbs-lang-col" data-lang="en" data-field="definition">Two different cladding products meet on the same exterior wall.</td>
<td class="pbs-lang-col" data-lang="en" data-field="scope_note"></td>
</tr>
<tr>
<td>IF-WALL-CLAD-X-FLOOR-COV</td>
<td></td>
<td class="pbs-lang-col" data-lang="de" data-field="label">Innenwandbekleidung / Bodenaufbau</td>
<td class="pbs-lang-col" data-lang="de" data-field="definition">Schnittstelle zwischen den Bauteilen ARC-WALL-CLAD und ARC-FLOOR-COV.</td>
<td class="pbs-lang-col" data-lang="de" data-field="scope_note"></td>
<td class="pbs-lang-col" data-lang="en" data-field="label">Interior wall covering / Floor build-up</td>
<td class="pbs-lang-col" data-lang="en" data-field="definition">Interface between the elements ARC-WALL-CLAD and ARC-FLOOR-COV.</td>
<td class="pbs-lang-col" data-lang="en" data-field="scope_note"></td>
</tr>
<tr>
<td>DT-WALL-CLAD-X-FLOOR-COV-SKIRTING</td>
<td>IF-WALL-CLAD-X-FLOOR-COV</td>
<td class="pbs-lang-col" data-lang="de" data-field="label">Sockelleiste</td>
<td class="pbs-lang-col" data-lang="de" data-field="definition">Die Wandbekleidung trifft in einem trockenen Raum auf den Bodenbelag.</td>
<td class="pbs-lang-col" data-lang="de" data-field="scope_note"></td>
<td class="pbs-lang-col" data-lang="en" data-field="label">Skirting</td>
<td class="pbs-lang-col" data-lang="en" data-field="definition">The wall covering meets the floor finish in a dry room.</td>
<td class="pbs-lang-col" data-lang="en" data-field="scope_note"></td>
</tr>
<tr>
<td>DT-WALL-CLAD-X-FLOOR-COV-WET-ROOM</td>
<td>IF-WALL-CLAD-X-FLOOR-COV</td>
<td class="pbs-lang-col" data-lang="de" data-field="label">Wand-Boden-Anschluss Nassraum</td>
<td class="pbs-lang-col" data-lang="de" data-field="definition">Die Abdichtung unter der Wandbekleidung ist mit der Bodenabdichtung verbunden.</td>
<td class="pbs-lang-col" data-lang="de" data-field="scope_note"></td>
<td class="pbs-lang-col" data-lang="en" data-field="label">Wet-room wall to floor</td>
<td class="pbs-lang-col" data-lang="en" data-field="definition">The waterproofing under the wall covering is joined to the floor waterproofing.</td>
<td class="pbs-lang-col" data-lang="en" data-field="scope_note"></td>
</tr>
<tr>
<td>IF-WALL-EXT-X-BEAM</td>
<td></td>
<td class="pbs-lang-col" data-lang="de" data-field="label">Aussenwand / Unterzug oder Überzug</td>
<td class="pbs-lang-col" data-lang="de" data-field="definition">Schnittstelle zwischen den Bauteilen ARC-WALL-EXT und ARC-BEAM.</td>
<td class="pbs-lang-col" data-lang="de" data-field="scope_note"></td>
<td class="pbs-lang-col" data-lang="en" data-field="label">Exterior wall / Beam</td>
<td class="pbs-lang-col" data-lang="en" data-field="definition">Interface between the elements ARC-WALL-EXT and ARC-BEAM.</td>
<td class="pbs-lang-col" data-lang="en" data-field="scope_note"></td>
</tr>
<tr>
<td>DT-WALL-EXT-X-BEAM-BEARING</td>
<td>IF-WALL-EXT-X-BEAM</td>
<td class="pbs-lang-col" data-lang="de" data-field="label">Trägerauflager Aussenwand</td>
<td class="pbs-lang-col" data-lang="de" data-field="definition">Ein Träger liegt auf oder in der Aussenwand auf.</td>
<td class="pbs-lang-col" data-lang="de" data-field="scope_note"></td>
<td class="pbs-lang-col" data-lang="en" data-field="label">Beam bearing on facade</td>
<td class="pbs-lang-col" data-lang="en" data-field="definition">A beam bears on or in the exterior wall.</td>
<td class="pbs-lang-col" data-lang="en" data-field="scope_note"></td>
</tr>
<tr>
<td>IF-WALL-EXT-X-CEILING</td>
<td></td>
<td class="pbs-lang-col" data-lang="de" data-field="label">Aussenwand / Abhangdecke</td>
<td class="pbs-lang-col" data-lang="de" data-field="definition">Schnittstelle zwischen den Bauteilen ARC-WALL-EXT und ARC-CEILING.</td>
<td class="pbs-lang-col" data-lang="de" data-field="scope_note"></td>
<td class="pbs-lang-col" data-lang="en" data-field="label">Exterior wall / Suspended ceiling</td>
<td class="pbs-lang-col" data-lang="en" data-field="definition">Interface between the elements ARC-WALL-EXT and ARC-CEILING.</td>
<td class="pbs-lang-col" data-lang="en" data-field="scope_note"></td>
</tr>
<tr>
<td>DT-WALL-EXT-X-CEILING-EDGE</td>
<td>IF-WALL-EXT-X-CEILING</td>
<td class="pbs-lang-col" data-lang="de" data-field="label">Decke an Fassade</td>
<td class="pbs-lang-col" data-lang="de" data-field="definition">Die abgehängte Decke endet an der Innenseite der Aussenwand.</td>
<td class="pbs-lang-col" data-lang="de" data-field="scope_note"></td>
<td class="pbs-lang-col" data-lang="en" data-field="label">Ceiling to facade</td>
<td class="pbs-lang-col" data-lang="en" data-field="definition">The suspended ceiling ends at the inner side of the exterior wall.</td>
<td class="pbs-lang-col" data-lang="en" data-field="scope_note"></td>
</tr>
<tr>
<td>IF-WALL-EXT-X-COLUMN</td>
<td></td>
<td class="pbs-lang-col" data-lang="de" data-field="label">Aussenwand / Stütze</td>
<td class="pbs-lang-col" data-lang="de" data-field="definition">Schnittstelle zwischen den Bauteilen ARC-WALL-EXT und ARC-COLUMN.</td>
<td class="pbs-lang-col" data-lang="de" data-field="scope_note"></td>
<td class="pbs-lang-col" data-lang="en" data-field="label">Exterior wall / Column</td>
<td class="pbs-lang-col" data-lang="en" data-field="definition">Interface between the elements ARC-WALL-EXT and ARC-COLUMN.</td>
<td class="pbs-lang-col" data-lang="en" data-field="scope_note"></td>
</tr>
<tr>
<td>DT-WALL-EXT-X-COLUMN-ABUTMENT</td>
<td>IF-WALL-EXT-X-COLUMN</td>
<td class="pbs-lang-col" data-lang="de" data-field="label">Stütze an Fassade</td>
<td class="pbs-lang-col" data-lang="de" data-field="definition">Eine Stütze steht in oder unmittelbar hinter der Aussenwand.</td>
<td class="pbs-lang-col" data-lang="de" data-field="scope_note"></td>
<td class="pbs-lang-col" data-lang="en" data-field="label">Column at facade</td>
<td class="pbs-lang-col" data-lang="en" data-field="definition">A column stands in or directly behind the exterior wall.</td>
<td class="pbs-lang-col" data-lang="en" data-field="scope_note"></td>
</tr>
<tr>
<td>IF-WALL-EXT-X-DOOR</td>
<td></td>
<td class="pbs-lang-col" data-lang="de" data-field="label">Aussenwand / Tür</td>
<td class="pbs-lang-col" data-lang="de" data-field="definition">Schnittstelle zwischen den Bauteilen ARC-WALL-EXT und DOOR.</td>
<td class="pbs-lang-col" data-lang="de" data-field="scope_note"></td>
<td class="pbs-lang-col" data-lang="en" data-field="label">Exterior wall / Door</td>
<td class="pbs-lang-col" data-lang="en" data-field="definition">Interface between the elements ARC-WALL-EXT and DOOR.</td>
<td class="pbs-lang-col" data-lang="en" data-field="scope_note"></td>
</tr>
<tr>
<td>DT-WALL-EXT-X-DOOR-HEAD</td>
<td>IF-WALL-EXT-X-DOOR</td>
<td class="pbs-lang-col" data-lang="de" data-field="label">Aussentür Sturz</td>
<td class="pbs-lang-col" data-lang="de" data-field="definition">Oberer Türanschluss an die Aussenwand.</td>
<td class="pbs-lang-col" data-lang="de" data-field="scope_note"></td>
<td class="pbs-lang-col" data-lang="en" data-field="label">Exterior door head</td>
<td class="pbs-lang-col" data-lang="en" data-field="definition">Upper door connection to the exterior wall.</td>
<td class="pbs-lang-col" data-lang="en" data-field="scope_note"></td>
</tr>
<tr>
<td>DT-WALL-EXT-X-DOOR-JAMB</td>
<td>IF-WALL-EXT-X-DOOR</td>
<td class="pbs-lang-col" data-lang="de" data-field="label">Aussentür Leibung</td>
<td class="pbs-lang-col" data-lang="de" data-field="definition">Seitlicher Türanschluss an die Aussenwand.</td>
<td class="pbs-lang-col" data-lang="de" data-field="scope_note"></td>
<td class="pbs-lang-col" data-lang="en" data-field="label">Exterior door jamb</td>
<td class="pbs-lang-col" data-lang="en" data-field="definition">Lateral door connection to the exterior wall.</td>
<td class="pbs-lang-col" data-lang="en" data-field="scope_note"></td>
</tr>
<tr>
<td>IF-WALL-EXT-X-FLOOR-COV</td>
<td></td>
<td class="pbs-lang-col" data-lang="de" data-field="label">Aussenwand / Bodenaufbau</td>
<td class="pbs-lang-col" data-lang="de" data-field="definition">Schnittstelle zwischen den Bauteilen ARC-WALL-EXT und ARC-FLOOR-COV.</td>
<td class="pbs-lang-col" data-lang="de" data-field="scope_note"></td>
<td class="pbs-lang-col" data-lang="en" data-field="label">Exterior wall / Floor build-up</td>
<td class="pbs-lang-col" data-lang="en" data-field="definition">Interface between the elements ARC-WALL-EXT and ARC-FLOOR-COV.</td>
<td class="pbs-lang-col" data-lang="en" data-field="scope_note"></td>
</tr>
<tr>
<td>DT-WALL-EXT-X-FLOOR-COV-EDGE</td>
<td>IF-WALL-EXT-X-FLOOR-COV</td>
<td class="pbs-lang-col" data-lang="de" data-field="label">Bodenaufbau an Fassade</td>
<td class="pbs-lang-col" data-lang="de" data-field="definition">Der Bodenaufbau endet mit Randdämmstreifen an der Innenseite der Aussenwand.</td>
<td class="pbs-lang-col" data-lang="de" data-field="scope_note"></td>
<td class="pbs-lang-col" data-lang="en" data-field="label">Floor build-up to facade</td>
<td class="pbs-lang-col" data-lang="en" data-field="definition">The floor build-up ends at the inner side of the exterior wall with an edge strip.</td>
<td class="pbs-lang-col" data-lang="en" data-field="scope_note"></td>
</tr>
<tr>
<td>IF-WALL-EXT-X-FOOTING</td>
<td></td>
<td class="pbs-lang-col" data-lang="de" data-field="label">Aussenwand / Fundament</td>
<td class="pbs-lang-col" data-lang="de" data-field="definition">Schnittstelle zwischen den Bauteilen ARC-WALL-EXT und ARC-FOOTING.</td>
<td class="pbs-lang-col" data-lang="de" data-field="scope_note"></td>
<td class="pbs-lang-col" data-lang="en" data-field="label">Exterior wall / Footing</td>
<td class="pbs-lang-col" data-lang="en" data-field="definition">Interface between the elements ARC-WALL-EXT and ARC-FOOTING.</td>
<td class="pbs-lang-col" data-lang="en" data-field="scope_note"></td>
</tr>
<tr>
<td>DT-WALL-EXT-X-FOOTING-FOOT</td>
<td>IF-WALL-EXT-X-FOOTING</td>
<td class="pbs-lang-col" data-lang="de" data-field="label">Aussenwand auf Fundament</td>
<td class="pbs-lang-col" data-lang="de" data-field="definition">Die Aussenwand steht direkt auf dem Fundament.</td>
<td class="pbs-lang-col" data-lang="de" data-field="scope_note"></td>
<td class="pbs-lang-col" data-lang="en" data-field="label">Exterior wall on footing</td>
<td class="pbs-lang-col" data-lang="en" data-field="definition">The exterior wall stands directly on the footing.</td>
<td class="pbs-lang-col" data-lang="en" data-field="scope_note"></td>
</tr>
<tr>
<td>IF-WALL-EXT-X-RAILING</td>
<td></td>
<td class="pbs-lang-col" data-lang="de" data-field="label">Aussenwand / Geländer und Absturzsicherung</td>
<td class="pbs-lang-col" data-lang="de" data-field="definition">Schnittstelle zwischen den Bauteilen ARC-WALL-EXT und ARC-RAILING.</td>
<td class="pbs-lang-col" data-lang="de" data-field="scope_note"></td>
<td class="pbs-lang-col" data-lang="en" data-field="label">Exterior wall / Railing and fall protection</td>
<td class="pbs-lang-col" data-lang="en" data-field="definition">Interface between the elements ARC-WALL-EXT and ARC-RAILING.</td>
<td class="pbs-lang-col" data-lang="en" data-field="scope_note"></td>
</tr>
<tr>
<td>DT-WALL-EXT-X-RAILING-FIXING</td>
<td>IF-WALL-EXT-X-RAILING</td>
<td class="pbs-lang-col" data-lang="de" data-field="label">Geländerbefestigung an Fassade</td>
<td class="pbs-lang-col" data-lang="de" data-field="definition">Ein Geländer ist an der Aussenwand befestigt, zum Beispiel vor einem bodentiefen Fenster.</td>
<td class="pbs-lang-col" data-lang="de" data-field="scope_note"></td>
<td class="pbs-lang-col" data-lang="en" data-field="label">Railing fixed to facade</td>
<td class="pbs-lang-col" data-lang="en" data-field="definition">A railing is fixed to the exterior wall, for example in front of a floor-level window.</td>
<td class="pbs-lang-col" data-lang="en" data-field="scope_note"></td>
</tr>
<tr>
<td>IF-WALL-EXT-X-ROOF-FLAT</td>
<td></td>
<td class="pbs-lang-col" data-lang="de" data-field="label">Aussenwand / Flachdach</td>
<td class="pbs-lang-col" data-lang="de" data-field="definition">Schnittstelle zwischen den Bauteilen ARC-WALL-EXT und ARC-ROOF-FLAT.</td>
<td class="pbs-lang-col" data-lang="de" data-field="scope_note"></td>
<td class="pbs-lang-col" data-lang="en" data-field="label">Exterior wall / Flat roof</td>
<td class="pbs-lang-col" data-lang="en" data-field="definition">Interface between the elements ARC-WALL-EXT and ARC-ROOF-FLAT.</td>
<td class="pbs-lang-col" data-lang="en" data-field="scope_note"></td>
</tr>
<tr>
<td>DT-WALL-EXT-X-ROOF-FLAT-PARAPET</td>
<td>IF-WALL-EXT-X-ROOF-FLAT</td>
<td class="pbs-lang-col" data-lang="de" data-field="label">Attika</td>
<td class="pbs-lang-col" data-lang="de" data-field="definition">Die Aussenwand ragt über das Flachdach hinaus und bildet dessen Rand.</td>
<td class="pbs-lang-col" data-lang="de" data-field="scope_note"></td>
<td class="pbs-lang-col" data-lang="en" data-field="label">Parapet</td>
<td class="pbs-lang-col" data-lang="en" data-field="definition">The exterior wall rises above the flat roof and forms its edge.</td>
<td class="pbs-lang-col" data-lang="en" data-field="scope_note"></td>
</tr>
<tr>
<td>DT-WALL-EXT-X-ROOF-FLAT-RISING-WALL</td>
<td>IF-WALL-EXT-X-ROOF-FLAT</td>
<td class="pbs-lang-col" data-lang="de" data-field="label">Flachdach an aufgehender Fassade</td>
<td class="pbs-lang-col" data-lang="de" data-field="definition">Das Flachdach endet an einer Aussenwand, die nach oben weiterläuft.</td>
<td class="pbs-lang-col" data-lang="de" data-field="scope_note"></td>
<td class="pbs-lang-col" data-lang="en" data-field="label">Flat roof to rising facade</td>
<td class="pbs-lang-col" data-lang="en" data-field="definition">The flat roof ends at an exterior wall that continues upwards.</td>
<td class="pbs-lang-col" data-lang="en" data-field="scope_note"></td>
</tr>
<tr>
<td>DT-WALL-EXT-X-ROOF-FLAT-ROOF-EDGE</td>
<td>IF-WALL-EXT-X-ROOF-FLAT</td>
<td class="pbs-lang-col" data-lang="de" data-field="label">Flachdachrand ohne Attika</td>
<td class="pbs-lang-col" data-lang="de" data-field="definition">Das Flachdach überdeckt die Wandkrone und endet mit Randabschluss oder Vordach.</td>
<td class="pbs-lang-col" data-lang="de" data-field="scope_note"></td>
<td class="pbs-lang-col" data-lang="en" data-field="label">Flat roof edge without parapet</td>
<td class="pbs-lang-col" data-lang="en" data-field="definition">The flat roof covers the top of the exterior wall and ends with an edge trim or overhang.</td>
<td class="pbs-lang-col" data-lang="en" data-field="scope_note"></td>
</tr>
<tr>
<td>IF-WALL-EXT-X-ROOF-PITCH</td>
<td></td>
<td class="pbs-lang-col" data-lang="de" data-field="label">Aussenwand / Steildach</td>
<td class="pbs-lang-col" data-lang="de" data-field="definition">Schnittstelle zwischen den Bauteilen ARC-WALL-EXT und ARC-ROOF-PITCH.</td>
<td class="pbs-lang-col" data-lang="de" data-field="scope_note"></td>
<td class="pbs-lang-col" data-lang="en" data-field="label">Exterior wall / Pitched roof</td>
<td class="pbs-lang-col" data-lang="en" data-field="definition">Interface between the elements ARC-WALL-EXT and ARC-ROOF-PITCH.</td>
<td class="pbs-lang-col" data-lang="en" data-field="scope_note"></td>
</tr>
<tr>
<td>DT-WALL-EXT-X-ROOF-PITCH-EAVES</td>
<td>IF-WALL-EXT-X-ROOF-PITCH</td>
<td class="pbs-lang-col" data-lang="de" data-field="label">Traufe</td>
<td class="pbs-lang-col" data-lang="de" data-field="definition">Der untere Rand des Steildachs trifft auf die Aussenwand.</td>
<td class="pbs-lang-col" data-lang="de" data-field="scope_note"></td>
<td class="pbs-lang-col" data-lang="en" data-field="label">Eaves</td>
<td class="pbs-lang-col" data-lang="en" data-field="definition">The lower edge of the pitched roof meets the exterior wall.</td>
<td class="pbs-lang-col" data-lang="en" data-field="scope_note"></td>
</tr>
<tr>
<td>DT-WALL-EXT-X-ROOF-PITCH-RISING-WALL</td>
<td>IF-WALL-EXT-X-ROOF-PITCH</td>
<td class="pbs-lang-col" data-lang="de" data-field="label">Steildach an aufgehender Fassade</td>
<td class="pbs-lang-col" data-lang="de" data-field="definition">Das Steildach endet an einer Aussenwand, die nach oben weiterläuft.</td>
<td class="pbs-lang-col" data-lang="de" data-field="scope_note"></td>
<td class="pbs-lang-col" data-lang="en" data-field="label">Pitched roof to rising facade</td>
<td class="pbs-lang-col" data-lang="en" data-field="definition">The pitched roof ends at an exterior wall that continues upwards.</td>
<td class="pbs-lang-col" data-lang="en" data-field="scope_note"></td>
</tr>
<tr>
<td>DT-WALL-EXT-X-ROOF-PITCH-VERGE</td>
<td>IF-WALL-EXT-X-ROOF-PITCH</td>
<td class="pbs-lang-col" data-lang="de" data-field="label">Ortgang</td>
<td class="pbs-lang-col" data-lang="de" data-field="definition">Der geneigte Rand des Steildachs trifft auf die Giebelwand.</td>
<td class="pbs-lang-col" data-lang="de" data-field="scope_note"></td>
<td class="pbs-lang-col" data-lang="en" data-field="label">Verge</td>
<td class="pbs-lang-col" data-lang="en" data-field="definition">The sloping edge of the pitched roof meets the gable wall.</td>
<td class="pbs-lang-col" data-lang="en" data-field="scope_note"></td>
</tr>
<tr>
<td>IF-WALL-EXT-X-SLAB-BALCONY</td>
<td></td>
<td class="pbs-lang-col" data-lang="de" data-field="label">Aussenwand / Balkon</td>
<td class="pbs-lang-col" data-lang="de" data-field="definition">Schnittstelle zwischen den Bauteilen ARC-WALL-EXT und ARC-SLAB-BALCONY.</td>
<td class="pbs-lang-col" data-lang="de" data-field="scope_note"></td>
<td class="pbs-lang-col" data-lang="en" data-field="label">Exterior wall / Balcony slab</td>
<td class="pbs-lang-col" data-lang="en" data-field="definition">Interface between the elements ARC-WALL-EXT and ARC-SLAB-BALCONY.</td>
<td class="pbs-lang-col" data-lang="en" data-field="scope_note"></td>
</tr>
<tr>
<td>DT-WALL-EXT-X-SLAB-BALCONY-UPSTAND</td>
<td>IF-WALL-EXT-X-SLAB-BALCONY</td>
<td class="pbs-lang-col" data-lang="de" data-field="label">Balkonanschluss an Fassade</td>
<td class="pbs-lang-col" data-lang="de" data-field="definition">Die Balkonfläche endet mit einer Abdichtungsaufbordung an der Aussenwand.</td>
<td class="pbs-lang-col" data-lang="de" data-field="scope_note"></td>
<td class="pbs-lang-col" data-lang="en" data-field="label">Balcony upstand at facade</td>
<td class="pbs-lang-col" data-lang="en" data-field="definition">The balcony surface ends at the exterior wall with a waterproofing upstand.</td>
<td class="pbs-lang-col" data-lang="en" data-field="scope_note"></td>
</tr>
<tr>
<td>IF-WALL-EXT-X-SLAB-BASE</td>
<td></td>
<td class="pbs-lang-col" data-lang="de" data-field="label">Aussenwand / Bodenplatte</td>
<td class="pbs-lang-col" data-lang="de" data-field="definition">Schnittstelle zwischen den Bauteilen ARC-WALL-EXT und ARC-SLAB-BASE.</td>
<td class="pbs-lang-col" data-lang="de" data-field="scope_note"></td>
<td class="pbs-lang-col" data-lang="en" data-field="label">Exterior wall / Base slab</td>
<td class="pbs-lang-col" data-lang="en" data-field="definition">Interface between the elements ARC-WALL-EXT and ARC-SLAB-BASE.</td>
<td class="pbs-lang-col" data-lang="en" data-field="scope_note"></td>
</tr>
<tr>
<td>DT-WALL-EXT-X-SLAB-BASE-BELOW-GROUND</td>
<td>IF-WALL-EXT-X-SLAB-BASE</td>
<td class="pbs-lang-col" data-lang="de" data-field="label">Wandfuss im Erdreich</td>
<td class="pbs-lang-col" data-lang="de" data-field="definition">Die Aussenwand steht unter Terrain auf der Bodenplatte.</td>
<td class="pbs-lang-col" data-lang="de" data-field="scope_note"></td>
<td class="pbs-lang-col" data-lang="en" data-field="label">Basement wall foot</td>
<td class="pbs-lang-col" data-lang="en" data-field="definition">The exterior wall stands on the base slab below ground level.</td>
<td class="pbs-lang-col" data-lang="en" data-field="scope_note"></td>
</tr>
<tr>
<td>DT-WALL-EXT-X-SLAB-BASE-PLINTH</td>
<td>IF-WALL-EXT-X-SLAB-BASE</td>
<td class="pbs-lang-col" data-lang="de" data-field="label">Fassadensockel</td>
<td class="pbs-lang-col" data-lang="de" data-field="definition">Die Aussenwand steht auf Terrainhöhe auf der Bodenplatte.</td>
<td class="pbs-lang-col" data-lang="de" data-field="scope_note"></td>
<td class="pbs-lang-col" data-lang="en" data-field="label">Facade plinth</td>
<td class="pbs-lang-col" data-lang="en" data-field="definition">The exterior wall stands on the base slab at ground level.</td>
<td class="pbs-lang-col" data-lang="en" data-field="scope_note"></td>
</tr>
<tr>
<td>IF-WALL-EXT-X-SLAB-FLOOR</td>
<td></td>
<td class="pbs-lang-col" data-lang="de" data-field="label">Aussenwand / Geschossdecke</td>
<td class="pbs-lang-col" data-lang="de" data-field="definition">Schnittstelle zwischen den Bauteilen ARC-WALL-EXT und ARC-SLAB-FLOOR.</td>
<td class="pbs-lang-col" data-lang="de" data-field="scope_note"></td>
<td class="pbs-lang-col" data-lang="en" data-field="label">Exterior wall / Floor slab</td>
<td class="pbs-lang-col" data-lang="en" data-field="definition">Interface between the elements ARC-WALL-EXT and ARC-SLAB-FLOOR.</td>
<td class="pbs-lang-col" data-lang="en" data-field="scope_note"></td>
</tr>
<tr>
<td>DT-WALL-EXT-X-SLAB-FLOOR-BEARING</td>
<td>IF-WALL-EXT-X-SLAB-FLOOR</td>
<td class="pbs-lang-col" data-lang="de" data-field="label">Deckenauflager Aussenwand</td>
<td class="pbs-lang-col" data-lang="de" data-field="definition">Die Geschossdecke liegt auf der tragenden Aussenwand auf.</td>
<td class="pbs-lang-col" data-lang="de" data-field="scope_note"></td>
<td class="pbs-lang-col" data-lang="en" data-field="label">Floor slab bearing on facade</td>
<td class="pbs-lang-col" data-lang="en" data-field="definition">The floor slab bears on the load-bearing exterior wall.</td>
<td class="pbs-lang-col" data-lang="en" data-field="scope_note"></td>
</tr>
<tr>
<td>DT-WALL-EXT-X-SLAB-FLOOR-OVERHANG</td>
<td>IF-WALL-EXT-X-SLAB-FLOOR</td>
<td class="pbs-lang-col" data-lang="de" data-field="label">Aussenwand auf Auskragung</td>
<td class="pbs-lang-col" data-lang="de" data-field="definition">Die Aussenwand steht auf einer Geschossdecke, deren Unterseite an Aussenluft grenzt.</td>
<td class="pbs-lang-col" data-lang="de" data-field="scope_note"></td>
<td class="pbs-lang-col" data-lang="en" data-field="label">Exterior wall on overhanging slab</td>
<td class="pbs-lang-col" data-lang="en" data-field="definition">The exterior wall stands on a floor slab whose underside is exposed to the outside.</td>
<td class="pbs-lang-col" data-lang="en" data-field="scope_note"></td>
</tr>
<tr>
<td>DT-WALL-EXT-X-SLAB-FLOOR-SLAB-EDGE</td>
<td>IF-WALL-EXT-X-SLAB-FLOOR</td>
<td class="pbs-lang-col" data-lang="de" data-field="label">Fassade vor Deckenstirn</td>
<td class="pbs-lang-col" data-lang="de" data-field="definition">Eine nichttragende Aussenwand oder Vorhangfassade läuft vor der Deckenstirn durch und ist daran befestigt.</td>
<td class="pbs-lang-col" data-lang="de" data-field="scope_note"></td>
<td class="pbs-lang-col" data-lang="en" data-field="label">Facade passing the slab edge</td>
<td class="pbs-lang-col" data-lang="en" data-field="definition">A non-load-bearing exterior wall or curtain wall passes in front of the slab edge and is fixed to it.</td>
<td class="pbs-lang-col" data-lang="en" data-field="scope_note"></td>
</tr>
<tr>
<td>IF-WALL-EXT-X-WALL-CLAD-EXT</td>
<td></td>
<td class="pbs-lang-col" data-lang="de" data-field="label">Aussenwand / Fassadenbekleidung</td>
<td class="pbs-lang-col" data-lang="de" data-field="definition">Schnittstelle zwischen den Bauteilen ARC-WALL-EXT und ARC-WALL-CLAD-EXT.</td>
<td class="pbs-lang-col" data-lang="de" data-field="scope_note"></td>
<td class="pbs-lang-col" data-lang="en" data-field="label">Exterior wall / Facade cladding</td>
<td class="pbs-lang-col" data-lang="en" data-field="definition">Interface between the elements ARC-WALL-EXT and ARC-WALL-CLAD-EXT.</td>
<td class="pbs-lang-col" data-lang="en" data-field="scope_note"></td>
</tr>
<tr>
<td>DT-WALL-EXT-X-WALL-CLAD-EXT-ATTACHMENT</td>
<td>IF-WALL-EXT-X-WALL-CLAD-EXT</td>
<td class="pbs-lang-col" data-lang="de" data-field="label">Befestigung durch die Bekleidung</td>
<td class="pbs-lang-col" data-lang="de" data-field="definition">Ein aussenliegendes Anbauteil ist durch Bekleidung und Dämmung an der Aussenwand befestigt.</td>
<td class="pbs-lang-col" data-lang="de" data-field="scope_note"></td>
<td class="pbs-lang-col" data-lang="en" data-field="label">Attachment through the cladding</td>
<td class="pbs-lang-col" data-lang="en" data-field="definition">An external attachment is fixed to the exterior wall through cladding and insulation.</td>
<td class="pbs-lang-col" data-lang="en" data-field="scope_note"></td>
</tr>
<tr>
<td>DT-WALL-EXT-X-WALL-CLAD-EXT-CAVITY-BARRIER</td>
<td>IF-WALL-EXT-X-WALL-CLAD-EXT</td>
<td class="pbs-lang-col" data-lang="de" data-field="label">Brandriegel in der Fassade</td>
<td class="pbs-lang-col" data-lang="de" data-field="definition">Riegel in der Dämmung oder Hinterlüftung, der die Brandausbreitung über die Fassade begrenzt.</td>
<td class="pbs-lang-col" data-lang="de" data-field="scope_note"></td>
<td class="pbs-lang-col" data-lang="en" data-field="label">Cavity fire barrier</td>
<td class="pbs-lang-col" data-lang="en" data-field="definition">Barrier in the insulation or ventilated cavity that limits fire spread across the facade.</td>
<td class="pbs-lang-col" data-lang="en" data-field="scope_note"></td>
</tr>
<tr>
<td>DT-WALL-EXT-X-WALL-CLAD-EXT-FIELD</td>
<td>IF-WALL-EXT-X-WALL-CLAD-EXT</td>
<td class="pbs-lang-col" data-lang="de" data-field="label">Bekleidungsaufbau und Befestigung</td>
<td class="pbs-lang-col" data-lang="de" data-field="definition">Regelaufbau der Fassadenbekleidung auf der Aussenwand mit Dämmung und Befestigung.</td>
<td class="pbs-lang-col" data-lang="de" data-field="scope_note"></td>
<td class="pbs-lang-col" data-lang="en" data-field="label">Cladding build-up and fixing</td>
<td class="pbs-lang-col" data-lang="en" data-field="definition">Regular build-up of the facade cladding on the exterior wall, with insulation and fixing.</td>
<td class="pbs-lang-col" data-lang="en" data-field="scope_note"></td>
</tr>
<tr>
<td>DT-WALL-EXT-X-WALL-CLAD-EXT-LOWER-EDGE</td>
<td>IF-WALL-EXT-X-WALL-CLAD-EXT</td>
<td class="pbs-lang-col" data-lang="de" data-field="label">Unterer Abschluss Bekleidung</td>
<td class="pbs-lang-col" data-lang="de" data-field="definition">Die Bekleidung endet unten, während die Aussenwand weiterläuft, inklusive Zuluftöffnung bei Hinterlüftung.</td>
<td class="pbs-lang-col" data-lang="de" data-field="scope_note"></td>
<td class="pbs-lang-col" data-lang="en" data-field="label">Cladding lower edge</td>
<td class="pbs-lang-col" data-lang="en" data-field="definition">The cladding ends at the bottom while the exterior wall continues, including the air inlet of a ventilated cavity.</td>
<td class="pbs-lang-col" data-lang="en" data-field="scope_note"></td>
</tr>
<tr>
<td>IF-WALL-EXT-X-WALL-EXT</td>
<td></td>
<td class="pbs-lang-col" data-lang="de" data-field="label">Aussenwand / Aussenwand</td>
<td class="pbs-lang-col" data-lang="de" data-field="definition">Schnittstelle zwischen den Bauteilen ARC-WALL-EXT und ARC-WALL-EXT.</td>
<td class="pbs-lang-col" data-lang="de" data-field="scope_note"></td>
<td class="pbs-lang-col" data-lang="en" data-field="label">Exterior wall / Exterior wall</td>
<td class="pbs-lang-col" data-lang="en" data-field="definition">Interface between the elements ARC-WALL-EXT and ARC-WALL-EXT.</td>
<td class="pbs-lang-col" data-lang="en" data-field="scope_note"></td>
</tr>
<tr>
<td>DT-WALL-EXT-X-WALL-EXT-CORNER-EXTERNAL</td>
<td>IF-WALL-EXT-X-WALL-EXT</td>
<td class="pbs-lang-col" data-lang="de" data-field="label">Fassade Aussenecke</td>
<td class="pbs-lang-col" data-lang="de" data-field="definition">Zwei Aussenwände treffen an einer nach aussen vorspringenden Ecke zusammen.</td>
<td class="pbs-lang-col" data-lang="de" data-field="scope_note"></td>
<td class="pbs-lang-col" data-lang="en" data-field="label">Facade external corner</td>
<td class="pbs-lang-col" data-lang="en" data-field="definition">Two exterior walls meet at a corner projecting outwards.</td>
<td class="pbs-lang-col" data-lang="en" data-field="scope_note"></td>
</tr>
<tr>
<td>DT-WALL-EXT-X-WALL-EXT-CORNER-INTERNAL</td>
<td>IF-WALL-EXT-X-WALL-EXT</td>
<td class="pbs-lang-col" data-lang="de" data-field="label">Fassade Innenecke</td>
<td class="pbs-lang-col" data-lang="de" data-field="definition">Zwei Aussenwände treffen an einer zurückspringenden Ecke zusammen.</td>
<td class="pbs-lang-col" data-lang="de" data-field="scope_note"></td>
<td class="pbs-lang-col" data-lang="en" data-field="label">Facade internal corner</td>
<td class="pbs-lang-col" data-lang="en" data-field="definition">Two exterior walls meet at a corner recessed into the building.</td>
<td class="pbs-lang-col" data-lang="en" data-field="scope_note"></td>
</tr>
<tr>
<td>DT-WALL-EXT-X-WALL-EXT-MOVEMENT-JOINT</td>
<td>IF-WALL-EXT-X-WALL-EXT</td>
<td class="pbs-lang-col" data-lang="de" data-field="label">Fassade Dilatationsfuge</td>
<td class="pbs-lang-col" data-lang="de" data-field="definition">Vertikale Fuge, die zwei Aussenwandabschnitte trennt, damit sie sich unabhängig bewegen können.</td>
<td class="pbs-lang-col" data-lang="de" data-field="scope_note"></td>
<td class="pbs-lang-col" data-lang="en" data-field="label">Facade movement joint</td>
<td class="pbs-lang-col" data-lang="en" data-field="definition">Vertical joint separating two exterior wall sections so they can move independently.</td>
<td class="pbs-lang-col" data-lang="en" data-field="scope_note"></td>
</tr>
<tr>
<td>DT-WALL-EXT-X-WALL-EXT-TRANSITION</td>
<td>IF-WALL-EXT-X-WALL-EXT</td>
<td class="pbs-lang-col" data-lang="de" data-field="label">Wechsel der Aussenwandkonstruktion</td>
<td class="pbs-lang-col" data-lang="de" data-field="definition">Zwei Aussenwände unterschiedlicher Konstruktion treffen in derselben Ebene neben- oder übereinander zusammen.</td>
<td class="pbs-lang-col" data-lang="de" data-field="scope_note"></td>
<td class="pbs-lang-col" data-lang="en" data-field="label">Change of exterior wall construction</td>
<td class="pbs-lang-col" data-lang="en" data-field="definition">Two exterior walls of different construction meet in the same plane, side by side or one above the other.</td>
<td class="pbs-lang-col" data-lang="en" data-field="scope_note"></td>
</tr>
<tr>
<td>IF-WALL-EXT-X-WALL-INT</td>
<td></td>
<td class="pbs-lang-col" data-lang="de" data-field="label">Aussenwand / Nichttragende Innenwand</td>
<td class="pbs-lang-col" data-lang="de" data-field="definition">Schnittstelle zwischen den Bauteilen ARC-WALL-EXT und ARC-WALL-INT.</td>
<td class="pbs-lang-col" data-lang="de" data-field="scope_note"></td>
<td class="pbs-lang-col" data-lang="en" data-field="label">Exterior wall / Non-load-bearing interior wall</td>
<td class="pbs-lang-col" data-lang="en" data-field="definition">Interface between the elements ARC-WALL-EXT and ARC-WALL-INT.</td>
<td class="pbs-lang-col" data-lang="en" data-field="scope_note"></td>
</tr>
<tr>
<td>DT-WALL-EXT-X-WALL-INT-TEE</td>
<td>IF-WALL-EXT-X-WALL-INT</td>
<td class="pbs-lang-col" data-lang="de" data-field="label">Nichttragende Innenwand an Fassade</td>
<td class="pbs-lang-col" data-lang="de" data-field="definition">Eine nichttragende Innenwand endet an der Innenseite der Aussenwand, auch an einem Fassadenpfosten.</td>
<td class="pbs-lang-col" data-lang="de" data-field="scope_note"></td>
<td class="pbs-lang-col" data-lang="en" data-field="label">Partition to facade</td>
<td class="pbs-lang-col" data-lang="en" data-field="definition">A non-load-bearing interior wall ends at the inner side of the exterior wall, including at a facade mullion.</td>
<td class="pbs-lang-col" data-lang="en" data-field="scope_note"></td>
</tr>
<tr>
<td>IF-WALL-EXT-X-WALL-INT-LB</td>
<td></td>
<td class="pbs-lang-col" data-lang="de" data-field="label">Aussenwand / Tragende Innenwand</td>
<td class="pbs-lang-col" data-lang="de" data-field="definition">Schnittstelle zwischen den Bauteilen ARC-WALL-EXT und ARC-WALL-INT-LB.</td>
<td class="pbs-lang-col" data-lang="de" data-field="scope_note"></td>
<td class="pbs-lang-col" data-lang="en" data-field="label">Exterior wall / Load-bearing interior wall</td>
<td class="pbs-lang-col" data-lang="en" data-field="definition">Interface between the elements ARC-WALL-EXT and ARC-WALL-INT-LB.</td>
<td class="pbs-lang-col" data-lang="en" data-field="scope_note"></td>
</tr>
<tr>
<td>DT-WALL-EXT-X-WALL-INT-LB-TEE</td>
<td>IF-WALL-EXT-X-WALL-INT-LB</td>
<td class="pbs-lang-col" data-lang="de" data-field="label">Tragende Innenwand an Fassade</td>
<td class="pbs-lang-col" data-lang="de" data-field="definition">Eine tragende Innenwand endet an der Innenseite der Aussenwand.</td>
<td class="pbs-lang-col" data-lang="de" data-field="scope_note"></td>
<td class="pbs-lang-col" data-lang="en" data-field="label">Load-bearing interior wall to facade</td>
<td class="pbs-lang-col" data-lang="en" data-field="definition">A load-bearing interior wall ends at the inner side of the exterior wall.</td>
<td class="pbs-lang-col" data-lang="en" data-field="scope_note"></td>
</tr>
<tr>
<td>IF-WALL-EXT-X-WINDOW</td>
<td></td>
<td class="pbs-lang-col" data-lang="de" data-field="label">Aussenwand / Fenster</td>
<td class="pbs-lang-col" data-lang="de" data-field="definition">Schnittstelle zwischen den Bauteilen ARC-WALL-EXT und WINDOW.</td>
<td class="pbs-lang-col" data-lang="de" data-field="scope_note"></td>
<td class="pbs-lang-col" data-lang="en" data-field="label">Exterior wall / Window</td>
<td class="pbs-lang-col" data-lang="en" data-field="definition">Interface between the elements ARC-WALL-EXT and WINDOW.</td>
<td class="pbs-lang-col" data-lang="en" data-field="scope_note"></td>
</tr>
<tr>
<td>DT-WALL-EXT-X-WINDOW-HEAD</td>
<td>IF-WALL-EXT-X-WINDOW</td>
<td class="pbs-lang-col" data-lang="de" data-field="label">Fenstersturz</td>
<td class="pbs-lang-col" data-lang="de" data-field="definition">Oberer Fensteranschluss an die Aussenwand, inklusive Sonnenschutz, falls vorhanden.</td>
<td class="pbs-lang-col" data-lang="de" data-field="scope_note"></td>
<td class="pbs-lang-col" data-lang="en" data-field="label">Window head</td>
<td class="pbs-lang-col" data-lang="en" data-field="definition">Upper window connection to the exterior wall, including sun shading where present.</td>
<td class="pbs-lang-col" data-lang="en" data-field="scope_note"></td>
</tr>
<tr>
<td>DT-WALL-EXT-X-WINDOW-JAMB</td>
<td>IF-WALL-EXT-X-WINDOW</td>
<td class="pbs-lang-col" data-lang="de" data-field="label">Fensterleibung</td>
<td class="pbs-lang-col" data-lang="de" data-field="definition">Seitlicher Fensteranschluss an die Aussenwand.</td>
<td class="pbs-lang-col" data-lang="de" data-field="scope_note"></td>
<td class="pbs-lang-col" data-lang="en" data-field="label">Window jamb</td>
<td class="pbs-lang-col" data-lang="en" data-field="definition">Lateral window connection to the exterior wall.</td>
<td class="pbs-lang-col" data-lang="en" data-field="scope_note"></td>
</tr>
<tr>
<td>DT-WALL-EXT-X-WINDOW-SILL</td>
<td>IF-WALL-EXT-X-WINDOW</td>
<td class="pbs-lang-col" data-lang="de" data-field="label">Fensterbrüstung</td>
<td class="pbs-lang-col" data-lang="de" data-field="definition">Unterer Fensteranschluss an die Aussenwand.</td>
<td class="pbs-lang-col" data-lang="de" data-field="scope_note"></td>
<td class="pbs-lang-col" data-lang="en" data-field="label">Window sill</td>
<td class="pbs-lang-col" data-lang="en" data-field="definition">Lower window connection to the exterior wall.</td>
<td class="pbs-lang-col" data-lang="en" data-field="scope_note"></td>
</tr>
<tr>
<td>IF-WALL-INT-LB-X-BEAM</td>
<td></td>
<td class="pbs-lang-col" data-lang="de" data-field="label">Tragende Innenwand / Unterzug oder Überzug</td>
<td class="pbs-lang-col" data-lang="de" data-field="definition">Schnittstelle zwischen den Bauteilen ARC-WALL-INT-LB und ARC-BEAM.</td>
<td class="pbs-lang-col" data-lang="de" data-field="scope_note"></td>
<td class="pbs-lang-col" data-lang="en" data-field="label">Load-bearing interior wall / Beam</td>
<td class="pbs-lang-col" data-lang="en" data-field="definition">Interface between the elements ARC-WALL-INT-LB and ARC-BEAM.</td>
<td class="pbs-lang-col" data-lang="en" data-field="scope_note"></td>
</tr>
<tr>
<td>DT-WALL-INT-LB-X-BEAM-BEARING</td>
<td>IF-WALL-INT-LB-X-BEAM</td>
<td class="pbs-lang-col" data-lang="de" data-field="label">Trägerauflager Innenwand</td>
<td class="pbs-lang-col" data-lang="de" data-field="definition">Ein Träger liegt auf oder in einer tragenden Innenwand auf.</td>
<td class="pbs-lang-col" data-lang="de" data-field="scope_note"></td>
<td class="pbs-lang-col" data-lang="en" data-field="label">Beam bearing on interior wall</td>
<td class="pbs-lang-col" data-lang="en" data-field="definition">A beam bears on or in a load-bearing interior wall.</td>
<td class="pbs-lang-col" data-lang="en" data-field="scope_note"></td>
</tr>
<tr>
<td>IF-WALL-INT-LB-X-CEILING</td>
<td></td>
<td class="pbs-lang-col" data-lang="de" data-field="label">Tragende Innenwand / Abhangdecke</td>
<td class="pbs-lang-col" data-lang="de" data-field="definition">Schnittstelle zwischen den Bauteilen ARC-WALL-INT-LB und ARC-CEILING.</td>
<td class="pbs-lang-col" data-lang="de" data-field="scope_note"></td>
<td class="pbs-lang-col" data-lang="en" data-field="label">Load-bearing interior wall / Suspended ceiling</td>
<td class="pbs-lang-col" data-lang="en" data-field="definition">Interface between the elements ARC-WALL-INT-LB and ARC-CEILING.</td>
<td class="pbs-lang-col" data-lang="en" data-field="scope_note"></td>
</tr>
<tr>
<td>DT-WALL-INT-LB-X-CEILING-EDGE</td>
<td>IF-WALL-INT-LB-X-CEILING</td>
<td class="pbs-lang-col" data-lang="de" data-field="label">Decke an tragender Innenwand</td>
<td class="pbs-lang-col" data-lang="de" data-field="definition">Die abgehängte Decke endet an einer tragenden Innenwand.</td>
<td class="pbs-lang-col" data-lang="de" data-field="scope_note"></td>
<td class="pbs-lang-col" data-lang="en" data-field="label">Ceiling to load-bearing wall</td>
<td class="pbs-lang-col" data-lang="en" data-field="definition">The suspended ceiling ends at a load-bearing interior wall.</td>
<td class="pbs-lang-col" data-lang="en" data-field="scope_note"></td>
</tr>
<tr>
<td>IF-WALL-INT-LB-X-DOOR</td>
<td></td>
<td class="pbs-lang-col" data-lang="de" data-field="label">Tragende Innenwand / Tür</td>
<td class="pbs-lang-col" data-lang="de" data-field="definition">Schnittstelle zwischen den Bauteilen ARC-WALL-INT-LB und DOOR.</td>
<td class="pbs-lang-col" data-lang="de" data-field="scope_note"></td>
<td class="pbs-lang-col" data-lang="en" data-field="label">Load-bearing interior wall / Door</td>
<td class="pbs-lang-col" data-lang="en" data-field="definition">Interface between the elements ARC-WALL-INT-LB and DOOR.</td>
<td class="pbs-lang-col" data-lang="en" data-field="scope_note"></td>
</tr>
<tr>
<td>DT-WALL-INT-LB-X-DOOR-PERIMETER</td>
<td>IF-WALL-INT-LB-X-DOOR</td>
<td class="pbs-lang-col" data-lang="de" data-field="label">Türzarge in tragender Innenwand</td>
<td class="pbs-lang-col" data-lang="de" data-field="definition">Anschluss der Türzarge an Sturz und Leibung einer tragenden Innenwand.</td>
<td class="pbs-lang-col" data-lang="de" data-field="scope_note"></td>
<td class="pbs-lang-col" data-lang="en" data-field="label">Door frame in load-bearing wall</td>
<td class="pbs-lang-col" data-lang="en" data-field="definition">Head and jamb connection of a door frame to a load-bearing interior wall.</td>
<td class="pbs-lang-col" data-lang="en" data-field="scope_note"></td>
</tr>
<tr>
<td>IF-WALL-INT-LB-X-FLOOR-COV</td>
<td></td>
<td class="pbs-lang-col" data-lang="de" data-field="label">Tragende Innenwand / Bodenaufbau</td>
<td class="pbs-lang-col" data-lang="de" data-field="definition">Schnittstelle zwischen den Bauteilen ARC-WALL-INT-LB und ARC-FLOOR-COV.</td>
<td class="pbs-lang-col" data-lang="de" data-field="scope_note"></td>
<td class="pbs-lang-col" data-lang="en" data-field="label">Load-bearing interior wall / Floor build-up</td>
<td class="pbs-lang-col" data-lang="en" data-field="definition">Interface between the elements ARC-WALL-INT-LB and ARC-FLOOR-COV.</td>
<td class="pbs-lang-col" data-lang="en" data-field="scope_note"></td>
</tr>
<tr>
<td>DT-WALL-INT-LB-X-FLOOR-COV-EDGE</td>
<td>IF-WALL-INT-LB-X-FLOOR-COV</td>
<td class="pbs-lang-col" data-lang="de" data-field="label">Bodenaufbau an tragender Innenwand</td>
<td class="pbs-lang-col" data-lang="de" data-field="definition">Der Bodenaufbau endet mit Randdämmstreifen an einer tragenden Innenwand.</td>
<td class="pbs-lang-col" data-lang="de" data-field="scope_note"></td>
<td class="pbs-lang-col" data-lang="en" data-field="label">Floor build-up to load-bearing wall</td>
<td class="pbs-lang-col" data-lang="en" data-field="definition">The floor build-up ends at a load-bearing interior wall with an edge strip.</td>
<td class="pbs-lang-col" data-lang="en" data-field="scope_note"></td>
</tr>
<tr>
<td>IF-WALL-INT-LB-X-ROOF-FLAT</td>
<td></td>
<td class="pbs-lang-col" data-lang="de" data-field="label">Tragende Innenwand / Flachdach</td>
<td class="pbs-lang-col" data-lang="de" data-field="definition">Schnittstelle zwischen den Bauteilen ARC-WALL-INT-LB und ARC-ROOF-FLAT.</td>
<td class="pbs-lang-col" data-lang="de" data-field="scope_note"></td>
<td class="pbs-lang-col" data-lang="en" data-field="label">Load-bearing interior wall / Flat roof</td>
<td class="pbs-lang-col" data-lang="en" data-field="definition">Interface between the elements ARC-WALL-INT-LB and ARC-ROOF-FLAT.</td>
<td class="pbs-lang-col" data-lang="en" data-field="scope_note"></td>
</tr>
<tr>
<td>DT-WALL-INT-LB-X-ROOF-FLAT-BEARING</td>
<td>IF-WALL-INT-LB-X-ROOF-FLAT</td>
<td class="pbs-lang-col" data-lang="de" data-field="label">Flachdachauflager Innenwand</td>
<td class="pbs-lang-col" data-lang="de" data-field="definition">Das Flachdach liegt auf einer tragenden Innenwand auf.</td>
<td class="pbs-lang-col" data-lang="de" data-field="scope_note"></td>
<td class="pbs-lang-col" data-lang="en" data-field="label">Flat roof bearing on interior wall</td>
<td class="pbs-lang-col" data-lang="en" data-field="definition">The flat roof bears on a load-bearing interior wall.</td>
<td class="pbs-lang-col" data-lang="en" data-field="scope_note"></td>
</tr>
<tr>
<td>IF-WALL-INT-LB-X-ROOF-PITCH</td>
<td></td>
<td class="pbs-lang-col" data-lang="de" data-field="label">Tragende Innenwand / Steildach</td>
<td class="pbs-lang-col" data-lang="de" data-field="definition">Schnittstelle zwischen den Bauteilen ARC-WALL-INT-LB und ARC-ROOF-PITCH.</td>
<td class="pbs-lang-col" data-lang="de" data-field="scope_note"></td>
<td class="pbs-lang-col" data-lang="en" data-field="label">Load-bearing interior wall / Pitched roof</td>
<td class="pbs-lang-col" data-lang="en" data-field="definition">Interface between the elements ARC-WALL-INT-LB and ARC-ROOF-PITCH.</td>
<td class="pbs-lang-col" data-lang="en" data-field="scope_note"></td>
</tr>
<tr>
<td>DT-WALL-INT-LB-X-ROOF-PITCH-HEAD</td>
<td>IF-WALL-INT-LB-X-ROOF-PITCH</td>
<td class="pbs-lang-col" data-lang="de" data-field="label">Tragende Innenwand an Steildach</td>
<td class="pbs-lang-col" data-lang="de" data-field="definition">Eine tragende Innenwand endet an der Unterseite des Steildachs.</td>
<td class="pbs-lang-col" data-lang="de" data-field="scope_note"></td>
<td class="pbs-lang-col" data-lang="en" data-field="label">Load-bearing wall to pitched roof</td>
<td class="pbs-lang-col" data-lang="en" data-field="definition">A load-bearing interior wall ends at the underside of the pitched roof.</td>
<td class="pbs-lang-col" data-lang="en" data-field="scope_note"></td>
</tr>
<tr>
<td>IF-WALL-INT-LB-X-SLAB-BASE</td>
<td></td>
<td class="pbs-lang-col" data-lang="de" data-field="label">Tragende Innenwand / Bodenplatte</td>
<td class="pbs-lang-col" data-lang="de" data-field="definition">Schnittstelle zwischen den Bauteilen ARC-WALL-INT-LB und ARC-SLAB-BASE.</td>
<td class="pbs-lang-col" data-lang="de" data-field="scope_note"></td>
<td class="pbs-lang-col" data-lang="en" data-field="label">Load-bearing interior wall / Base slab</td>
<td class="pbs-lang-col" data-lang="en" data-field="definition">Interface between the elements ARC-WALL-INT-LB and ARC-SLAB-BASE.</td>
<td class="pbs-lang-col" data-lang="en" data-field="scope_note"></td>
</tr>
<tr>
<td>DT-WALL-INT-LB-X-SLAB-BASE-FOOT</td>
<td>IF-WALL-INT-LB-X-SLAB-BASE</td>
<td class="pbs-lang-col" data-lang="de" data-field="label">Tragende Innenwand auf Bodenplatte</td>
<td class="pbs-lang-col" data-lang="de" data-field="definition">Eine tragende Innenwand steht auf der Bodenplatte.</td>
<td class="pbs-lang-col" data-lang="de" data-field="scope_note"></td>
<td class="pbs-lang-col" data-lang="en" data-field="label">Load-bearing wall on base slab</td>
<td class="pbs-lang-col" data-lang="en" data-field="definition">A load-bearing interior wall stands on the base slab.</td>
<td class="pbs-lang-col" data-lang="en" data-field="scope_note"></td>
</tr>
<tr>
<td>IF-WALL-INT-LB-X-SLAB-FLOOR</td>
<td></td>
<td class="pbs-lang-col" data-lang="de" data-field="label">Tragende Innenwand / Geschossdecke</td>
<td class="pbs-lang-col" data-lang="de" data-field="definition">Schnittstelle zwischen den Bauteilen ARC-WALL-INT-LB und ARC-SLAB-FLOOR.</td>
<td class="pbs-lang-col" data-lang="de" data-field="scope_note"></td>
<td class="pbs-lang-col" data-lang="en" data-field="label">Load-bearing interior wall / Floor slab</td>
<td class="pbs-lang-col" data-lang="en" data-field="definition">Interface between the elements ARC-WALL-INT-LB and ARC-SLAB-FLOOR.</td>
<td class="pbs-lang-col" data-lang="en" data-field="scope_note"></td>
</tr>
<tr>
<td>DT-WALL-INT-LB-X-SLAB-FLOOR-BEARING</td>
<td>IF-WALL-INT-LB-X-SLAB-FLOOR</td>
<td class="pbs-lang-col" data-lang="de" data-field="label">Deckenauflager Innenwand</td>
<td class="pbs-lang-col" data-lang="de" data-field="definition">Die Geschossdecke liegt auf einer tragenden Innenwand auf, mit oder ohne weiterlaufende Wand darüber.</td>
<td class="pbs-lang-col" data-lang="de" data-field="scope_note"></td>
<td class="pbs-lang-col" data-lang="en" data-field="label">Floor slab bearing on interior wall</td>
<td class="pbs-lang-col" data-lang="en" data-field="definition">The floor slab bears on a load-bearing interior wall, with or without a wall continuing above.</td>
<td class="pbs-lang-col" data-lang="en" data-field="scope_note"></td>
</tr>
<tr>
<td>IF-WALL-INT-LB-X-STAIR</td>
<td></td>
<td class="pbs-lang-col" data-lang="de" data-field="label">Tragende Innenwand / Treppe</td>
<td class="pbs-lang-col" data-lang="de" data-field="definition">Schnittstelle zwischen den Bauteilen ARC-WALL-INT-LB und ARC-STAIR.</td>
<td class="pbs-lang-col" data-lang="de" data-field="scope_note"></td>
<td class="pbs-lang-col" data-lang="en" data-field="label">Load-bearing interior wall / Stair</td>
<td class="pbs-lang-col" data-lang="en" data-field="definition">Interface between the elements ARC-WALL-INT-LB and ARC-STAIR.</td>
<td class="pbs-lang-col" data-lang="en" data-field="scope_note"></td>
</tr>
<tr>
<td>DT-WALL-INT-LB-X-STAIR-SUPPORT</td>
<td>IF-WALL-INT-LB-X-STAIR</td>
<td class="pbs-lang-col" data-lang="de" data-field="label">Treppe an tragender Innenwand</td>
<td class="pbs-lang-col" data-lang="de" data-field="definition">Ein Treppenlauf oder Podest ist an einer tragenden Innenwand aufgelagert oder läuft an ihr entlang.</td>
<td class="pbs-lang-col" data-lang="de" data-field="scope_note"></td>
<td class="pbs-lang-col" data-lang="en" data-field="label">Stair to load-bearing wall</td>
<td class="pbs-lang-col" data-lang="en" data-field="definition">A stair flight or landing is supported by or runs along a load-bearing interior wall.</td>
<td class="pbs-lang-col" data-lang="en" data-field="scope_note"></td>
</tr>
<tr>
<td>IF-WALL-INT-LB-X-WALL-INT</td>
<td></td>
<td class="pbs-lang-col" data-lang="de" data-field="label">Tragende Innenwand / Nichttragende Innenwand</td>
<td class="pbs-lang-col" data-lang="de" data-field="definition">Schnittstelle zwischen den Bauteilen ARC-WALL-INT-LB und ARC-WALL-INT.</td>
<td class="pbs-lang-col" data-lang="de" data-field="scope_note"></td>
<td class="pbs-lang-col" data-lang="en" data-field="label">Load-bearing interior wall / Non-load-bearing interior wall</td>
<td class="pbs-lang-col" data-lang="en" data-field="definition">Interface between the elements ARC-WALL-INT-LB and ARC-WALL-INT.</td>
<td class="pbs-lang-col" data-lang="en" data-field="scope_note"></td>
</tr>
<tr>
<td>DT-WALL-INT-LB-X-WALL-INT-TEE</td>
<td>IF-WALL-INT-LB-X-WALL-INT</td>
<td class="pbs-lang-col" data-lang="de" data-field="label">Nichttragende an tragende Innenwand</td>
<td class="pbs-lang-col" data-lang="de" data-field="definition">Eine nichttragende Innenwand endet an einer tragenden Innenwand.</td>
<td class="pbs-lang-col" data-lang="de" data-field="scope_note"></td>
<td class="pbs-lang-col" data-lang="en" data-field="label">Partition to load-bearing wall</td>
<td class="pbs-lang-col" data-lang="en" data-field="definition">A non-load-bearing interior wall ends at a load-bearing interior wall.</td>
<td class="pbs-lang-col" data-lang="en" data-field="scope_note"></td>
</tr>
<tr>
<td>IF-WALL-INT-LB-X-WALL-INT-LB</td>
<td></td>
<td class="pbs-lang-col" data-lang="de" data-field="label">Tragende Innenwand / Tragende Innenwand</td>
<td class="pbs-lang-col" data-lang="de" data-field="definition">Schnittstelle zwischen den Bauteilen ARC-WALL-INT-LB und ARC-WALL-INT-LB.</td>
<td class="pbs-lang-col" data-lang="de" data-field="scope_note"></td>
<td class="pbs-lang-col" data-lang="en" data-field="label">Load-bearing interior wall / Load-bearing interior wall</td>
<td class="pbs-lang-col" data-lang="en" data-field="definition">Interface between the elements ARC-WALL-INT-LB and ARC-WALL-INT-LB.</td>
<td class="pbs-lang-col" data-lang="en" data-field="scope_note"></td>
</tr>
<tr>
<td>DT-WALL-INT-LB-X-WALL-INT-LB-CORNER-TEE</td>
<td>IF-WALL-INT-LB-X-WALL-INT-LB</td>
<td class="pbs-lang-col" data-lang="de" data-field="label">Stoss tragender Innenwände</td>
<td class="pbs-lang-col" data-lang="de" data-field="definition">Zwei tragende Innenwände treffen an Ecke, T-Stoss oder Kreuzung zusammen.</td>
<td class="pbs-lang-col" data-lang="de" data-field="scope_note"></td>
<td class="pbs-lang-col" data-lang="en" data-field="label">Load-bearing interior wall junction</td>
<td class="pbs-lang-col" data-lang="en" data-field="definition">Two load-bearing interior walls meet at a corner, T-junction, or crossing.</td>
<td class="pbs-lang-col" data-lang="en" data-field="scope_note"></td>
</tr>
<tr>
<td>IF-WALL-INT-LB-X-WINDOW</td>
<td></td>
<td class="pbs-lang-col" data-lang="de" data-field="label">Tragende Innenwand / Fenster</td>
<td class="pbs-lang-col" data-lang="de" data-field="definition">Schnittstelle zwischen den Bauteilen ARC-WALL-INT-LB und WINDOW.</td>
<td class="pbs-lang-col" data-lang="de" data-field="scope_note"></td>
<td class="pbs-lang-col" data-lang="en" data-field="label">Load-bearing interior wall / Window</td>
<td class="pbs-lang-col" data-lang="en" data-field="definition">Interface between the elements ARC-WALL-INT-LB and WINDOW.</td>
<td class="pbs-lang-col" data-lang="en" data-field="scope_note"></td>
</tr>
<tr>
<td>DT-WALL-INT-LB-X-WINDOW-PERIMETER</td>
<td>IF-WALL-INT-LB-X-WINDOW</td>
<td class="pbs-lang-col" data-lang="de" data-field="label">Innenfenster in tragender Innenwand</td>
<td class="pbs-lang-col" data-lang="de" data-field="definition">Umlaufender Anschluss eines Innenfensters an eine tragende Innenwand.</td>
<td class="pbs-lang-col" data-lang="de" data-field="scope_note"></td>
<td class="pbs-lang-col" data-lang="en" data-field="label">Interior window in load-bearing wall</td>
<td class="pbs-lang-col" data-lang="en" data-field="definition">Perimeter connection of an interior window to a load-bearing interior wall.</td>
<td class="pbs-lang-col" data-lang="en" data-field="scope_note"></td>
</tr>
<tr>
<td>IF-WALL-INT-X-CEILING</td>
<td></td>
<td class="pbs-lang-col" data-lang="de" data-field="label">Nichttragende Innenwand / Abhangdecke</td>
<td class="pbs-lang-col" data-lang="de" data-field="definition">Schnittstelle zwischen den Bauteilen ARC-WALL-INT und ARC-CEILING.</td>
<td class="pbs-lang-col" data-lang="de" data-field="scope_note"></td>
<td class="pbs-lang-col" data-lang="en" data-field="label">Non-load-bearing interior wall / Suspended ceiling</td>
<td class="pbs-lang-col" data-lang="en" data-field="definition">Interface between the elements ARC-WALL-INT and ARC-CEILING.</td>
<td class="pbs-lang-col" data-lang="en" data-field="scope_note"></td>
</tr>
<tr>
<td>DT-WALL-INT-X-CEILING-EDGE</td>
<td>IF-WALL-INT-X-CEILING</td>
<td class="pbs-lang-col" data-lang="de" data-field="label">Decke an nichttragender Innenwand</td>
<td class="pbs-lang-col" data-lang="de" data-field="definition">Die abgehängte Decke endet an einer Innenwand, die bis zur Rohdecke läuft.</td>
<td class="pbs-lang-col" data-lang="de" data-field="scope_note"></td>
<td class="pbs-lang-col" data-lang="en" data-field="label">Ceiling to partition</td>
<td class="pbs-lang-col" data-lang="en" data-field="definition">The suspended ceiling ends at a partition that continues to the structural slab.</td>
<td class="pbs-lang-col" data-lang="en" data-field="scope_note"></td>
</tr>
<tr>
<td>DT-WALL-INT-X-CEILING-HEAD</td>
<td>IF-WALL-INT-X-CEILING</td>
<td class="pbs-lang-col" data-lang="de" data-field="label">Nichttragende Innenwand bis abgehängte Decke</td>
<td class="pbs-lang-col" data-lang="de" data-field="definition">Eine nichttragende Innenwand endet an der Unterseite der abgehängten Decke.</td>
<td class="pbs-lang-col" data-lang="de" data-field="scope_note"></td>
<td class="pbs-lang-col" data-lang="en" data-field="label">Partition ending at ceiling</td>
<td class="pbs-lang-col" data-lang="en" data-field="definition">A partition ends at the underside of the suspended ceiling.</td>
<td class="pbs-lang-col" data-lang="en" data-field="scope_note"></td>
</tr>
<tr>
<td>IF-WALL-INT-X-DOOR</td>
<td></td>
<td class="pbs-lang-col" data-lang="de" data-field="label">Nichttragende Innenwand / Tür</td>
<td class="pbs-lang-col" data-lang="de" data-field="definition">Schnittstelle zwischen den Bauteilen ARC-WALL-INT und DOOR.</td>
<td class="pbs-lang-col" data-lang="de" data-field="scope_note"></td>
<td class="pbs-lang-col" data-lang="en" data-field="label">Non-load-bearing interior wall / Door</td>
<td class="pbs-lang-col" data-lang="en" data-field="definition">Interface between the elements ARC-WALL-INT and DOOR.</td>
<td class="pbs-lang-col" data-lang="en" data-field="scope_note"></td>
</tr>
<tr>
<td>DT-WALL-INT-X-DOOR-PERIMETER</td>
<td>IF-WALL-INT-X-DOOR</td>
<td class="pbs-lang-col" data-lang="de" data-field="label">Türzarge in nichttragender Innenwand</td>
<td class="pbs-lang-col" data-lang="de" data-field="definition">Anschluss der Türzarge an Sturz und Leibung einer nichttragenden Innenwand.</td>
<td class="pbs-lang-col" data-lang="de" data-field="scope_note"></td>
<td class="pbs-lang-col" data-lang="en" data-field="label">Door frame in partition</td>
<td class="pbs-lang-col" data-lang="en" data-field="definition">Head and jamb connection of a door frame to a partition.</td>
<td class="pbs-lang-col" data-lang="en" data-field="scope_note"></td>
</tr>
<tr>
<td>IF-WALL-INT-X-FLOOR-COV</td>
<td></td>
<td class="pbs-lang-col" data-lang="de" data-field="label">Nichttragende Innenwand / Bodenaufbau</td>
<td class="pbs-lang-col" data-lang="de" data-field="definition">Schnittstelle zwischen den Bauteilen ARC-WALL-INT und ARC-FLOOR-COV.</td>
<td class="pbs-lang-col" data-lang="de" data-field="scope_note"></td>
<td class="pbs-lang-col" data-lang="en" data-field="label">Non-load-bearing interior wall / Floor build-up</td>
<td class="pbs-lang-col" data-lang="en" data-field="definition">Interface between the elements ARC-WALL-INT and ARC-FLOOR-COV.</td>
<td class="pbs-lang-col" data-lang="en" data-field="scope_note"></td>
</tr>
<tr>
<td>DT-WALL-INT-X-FLOOR-COV-EDGE</td>
<td>IF-WALL-INT-X-FLOOR-COV</td>
<td class="pbs-lang-col" data-lang="de" data-field="label">Bodenaufbau an nichttragender Innenwand</td>
<td class="pbs-lang-col" data-lang="de" data-field="definition">Der Bodenaufbau endet an einer Innenwand, die auf der Rohdecke steht.</td>
<td class="pbs-lang-col" data-lang="de" data-field="scope_note"></td>
<td class="pbs-lang-col" data-lang="en" data-field="label">Floor build-up to partition</td>
<td class="pbs-lang-col" data-lang="en" data-field="definition">The floor build-up ends at a partition that stands on the structural slab.</td>
<td class="pbs-lang-col" data-lang="en" data-field="scope_note"></td>
</tr>
<tr>
<td>DT-WALL-INT-X-FLOOR-COV-FOOT</td>
<td>IF-WALL-INT-X-FLOOR-COV</td>
<td class="pbs-lang-col" data-lang="de" data-field="label">Nichttragende Innenwand auf Bodenaufbau</td>
<td class="pbs-lang-col" data-lang="de" data-field="definition">Eine nichttragende Innenwand steht auf dem Unterlagsboden oder dem fertigen Boden.</td>
<td class="pbs-lang-col" data-lang="de" data-field="scope_note"></td>
<td class="pbs-lang-col" data-lang="en" data-field="label">Partition on floor build-up</td>
<td class="pbs-lang-col" data-lang="en" data-field="definition">A partition stands on the screed or the finished floor.</td>
<td class="pbs-lang-col" data-lang="en" data-field="scope_note"></td>
</tr>
<tr>
<td>IF-WALL-INT-X-ROOF-FLAT</td>
<td></td>
<td class="pbs-lang-col" data-lang="de" data-field="label">Nichttragende Innenwand / Flachdach</td>
<td class="pbs-lang-col" data-lang="de" data-field="definition">Schnittstelle zwischen den Bauteilen ARC-WALL-INT und ARC-ROOF-FLAT.</td>
<td class="pbs-lang-col" data-lang="de" data-field="scope_note"></td>
<td class="pbs-lang-col" data-lang="en" data-field="label">Non-load-bearing interior wall / Flat roof</td>
<td class="pbs-lang-col" data-lang="en" data-field="definition">Interface between the elements ARC-WALL-INT and ARC-ROOF-FLAT.</td>
<td class="pbs-lang-col" data-lang="en" data-field="scope_note"></td>
</tr>
<tr>
<td>DT-WALL-INT-X-ROOF-FLAT-HEAD</td>
<td>IF-WALL-INT-X-ROOF-FLAT</td>
<td class="pbs-lang-col" data-lang="de" data-field="label">Wandkopf an Flachdach</td>
<td class="pbs-lang-col" data-lang="de" data-field="definition">Eine nichttragende Innenwand endet an der Unterseite der Flachdachkonstruktion.</td>
<td class="pbs-lang-col" data-lang="de" data-field="scope_note"></td>
<td class="pbs-lang-col" data-lang="en" data-field="label">Partition head at flat roof</td>
<td class="pbs-lang-col" data-lang="en" data-field="definition">A partition ends at the underside of the flat roof structure.</td>
<td class="pbs-lang-col" data-lang="en" data-field="scope_note"></td>
</tr>
<tr>
<td>IF-WALL-INT-X-ROOF-PITCH</td>
<td></td>
<td class="pbs-lang-col" data-lang="de" data-field="label">Nichttragende Innenwand / Steildach</td>
<td class="pbs-lang-col" data-lang="de" data-field="definition">Schnittstelle zwischen den Bauteilen ARC-WALL-INT und ARC-ROOF-PITCH.</td>
<td class="pbs-lang-col" data-lang="de" data-field="scope_note"></td>
<td class="pbs-lang-col" data-lang="en" data-field="label">Non-load-bearing interior wall / Pitched roof</td>
<td class="pbs-lang-col" data-lang="en" data-field="definition">Interface between the elements ARC-WALL-INT and ARC-ROOF-PITCH.</td>
<td class="pbs-lang-col" data-lang="en" data-field="scope_note"></td>
</tr>
<tr>
<td>DT-WALL-INT-X-ROOF-PITCH-HEAD</td>
<td>IF-WALL-INT-X-ROOF-PITCH</td>
<td class="pbs-lang-col" data-lang="de" data-field="label">Wandkopf an Steildach</td>
<td class="pbs-lang-col" data-lang="de" data-field="definition">Eine nichttragende Innenwand endet an der Unterseite des Steildachs.</td>
<td class="pbs-lang-col" data-lang="de" data-field="scope_note"></td>
<td class="pbs-lang-col" data-lang="en" data-field="label">Partition head at pitched roof</td>
<td class="pbs-lang-col" data-lang="en" data-field="definition">A partition ends at the underside of the pitched roof.</td>
<td class="pbs-lang-col" data-lang="en" data-field="scope_note"></td>
</tr>
<tr>
<td>IF-WALL-INT-X-SLAB-BASE</td>
<td></td>
<td class="pbs-lang-col" data-lang="de" data-field="label">Nichttragende Innenwand / Bodenplatte</td>
<td class="pbs-lang-col" data-lang="de" data-field="definition">Schnittstelle zwischen den Bauteilen ARC-WALL-INT und ARC-SLAB-BASE.</td>
<td class="pbs-lang-col" data-lang="de" data-field="scope_note"></td>
<td class="pbs-lang-col" data-lang="en" data-field="label">Non-load-bearing interior wall / Base slab</td>
<td class="pbs-lang-col" data-lang="en" data-field="definition">Interface between the elements ARC-WALL-INT and ARC-SLAB-BASE.</td>
<td class="pbs-lang-col" data-lang="en" data-field="scope_note"></td>
</tr>
<tr>
<td>DT-WALL-INT-X-SLAB-BASE-FOOT</td>
<td>IF-WALL-INT-X-SLAB-BASE</td>
<td class="pbs-lang-col" data-lang="de" data-field="label">Nichttragende Innenwand auf Bodenplatte</td>
<td class="pbs-lang-col" data-lang="de" data-field="definition">Eine nichttragende Innenwand steht auf der Bodenplatte.</td>
<td class="pbs-lang-col" data-lang="de" data-field="scope_note"></td>
<td class="pbs-lang-col" data-lang="en" data-field="label">Partition on base slab</td>
<td class="pbs-lang-col" data-lang="en" data-field="definition">A partition stands on the base slab.</td>
<td class="pbs-lang-col" data-lang="en" data-field="scope_note"></td>
</tr>
<tr>
<td>IF-WALL-INT-X-SLAB-FLOOR</td>
<td></td>
<td class="pbs-lang-col" data-lang="de" data-field="label">Nichttragende Innenwand / Geschossdecke</td>
<td class="pbs-lang-col" data-lang="de" data-field="definition">Schnittstelle zwischen den Bauteilen ARC-WALL-INT und ARC-SLAB-FLOOR.</td>
<td class="pbs-lang-col" data-lang="de" data-field="scope_note"></td>
<td class="pbs-lang-col" data-lang="en" data-field="label">Non-load-bearing interior wall / Floor slab</td>
<td class="pbs-lang-col" data-lang="en" data-field="definition">Interface between the elements ARC-WALL-INT and ARC-SLAB-FLOOR.</td>
<td class="pbs-lang-col" data-lang="en" data-field="scope_note"></td>
</tr>
<tr>
<td>DT-WALL-INT-X-SLAB-FLOOR-FOOT</td>
<td>IF-WALL-INT-X-SLAB-FLOOR</td>
<td class="pbs-lang-col" data-lang="de" data-field="label">Wandfuss auf Geschossdecke</td>
<td class="pbs-lang-col" data-lang="de" data-field="definition">Eine nichttragende Innenwand steht auf der Rohdecke.</td>
<td class="pbs-lang-col" data-lang="de" data-field="scope_note"></td>
<td class="pbs-lang-col" data-lang="en" data-field="label">Partition foot on slab</td>
<td class="pbs-lang-col" data-lang="en" data-field="definition">A partition stands on the structural floor slab.</td>
<td class="pbs-lang-col" data-lang="en" data-field="scope_note"></td>
</tr>
<tr>
<td>DT-WALL-INT-X-SLAB-FLOOR-HEAD</td>
<td>IF-WALL-INT-X-SLAB-FLOOR</td>
<td class="pbs-lang-col" data-lang="de" data-field="label">Wandkopf an Geschossdecke</td>
<td class="pbs-lang-col" data-lang="de" data-field="definition">Eine nichttragende Innenwand endet an der Unterseite der Geschossdecke und lässt die Deckendurchbiegung zu.</td>
<td class="pbs-lang-col" data-lang="de" data-field="scope_note"></td>
<td class="pbs-lang-col" data-lang="en" data-field="label">Partition head at slab</td>
<td class="pbs-lang-col" data-lang="en" data-field="definition">A partition ends at the underside of the floor slab and allows for slab deflection.</td>
<td class="pbs-lang-col" data-lang="en" data-field="scope_note"></td>
</tr>
<tr>
<td>IF-WALL-INT-X-WALL-INT</td>
<td></td>
<td class="pbs-lang-col" data-lang="de" data-field="label">Nichttragende Innenwand / Nichttragende Innenwand</td>
<td class="pbs-lang-col" data-lang="de" data-field="definition">Schnittstelle zwischen den Bauteilen ARC-WALL-INT und ARC-WALL-INT.</td>
<td class="pbs-lang-col" data-lang="de" data-field="scope_note"></td>
<td class="pbs-lang-col" data-lang="en" data-field="label">Non-load-bearing interior wall / Non-load-bearing interior wall</td>
<td class="pbs-lang-col" data-lang="en" data-field="definition">Interface between the elements ARC-WALL-INT and ARC-WALL-INT.</td>
<td class="pbs-lang-col" data-lang="en" data-field="scope_note"></td>
</tr>
<tr>
<td>DT-WALL-INT-X-WALL-INT-CORNER-TEE</td>
<td>IF-WALL-INT-X-WALL-INT</td>
<td class="pbs-lang-col" data-lang="de" data-field="label">Stoss nichttragender Innenwände</td>
<td class="pbs-lang-col" data-lang="de" data-field="definition">Zwei nichttragende Innenwände treffen an Ecke, T-Stoss oder Kreuzung zusammen.</td>
<td class="pbs-lang-col" data-lang="de" data-field="scope_note"></td>
<td class="pbs-lang-col" data-lang="en" data-field="label">Partition junction</td>
<td class="pbs-lang-col" data-lang="en" data-field="definition">Two non-load-bearing interior walls meet at a corner, T-junction, or crossing.</td>
<td class="pbs-lang-col" data-lang="en" data-field="scope_note"></td>
</tr>
<tr>
<td>IF-WALL-INT-X-WINDOW</td>
<td></td>
<td class="pbs-lang-col" data-lang="de" data-field="label">Nichttragende Innenwand / Fenster</td>
<td class="pbs-lang-col" data-lang="de" data-field="definition">Schnittstelle zwischen den Bauteilen ARC-WALL-INT und WINDOW.</td>
<td class="pbs-lang-col" data-lang="de" data-field="scope_note"></td>
<td class="pbs-lang-col" data-lang="en" data-field="label">Non-load-bearing interior wall / Window</td>
<td class="pbs-lang-col" data-lang="en" data-field="definition">Interface between the elements ARC-WALL-INT and WINDOW.</td>
<td class="pbs-lang-col" data-lang="en" data-field="scope_note"></td>
</tr>
<tr>
<td>DT-WALL-INT-X-WINDOW-ABUTMENT</td>
<td>IF-WALL-INT-X-WINDOW</td>
<td class="pbs-lang-col" data-lang="de" data-field="label">Nichttragende Innenwand an Fassadenfenster</td>
<td class="pbs-lang-col" data-lang="de" data-field="definition">Eine nichttragende Innenwand endet am Rahmen oder Pfosten eines Aussenfensters.</td>
<td class="pbs-lang-col" data-lang="de" data-field="scope_note"></td>
<td class="pbs-lang-col" data-lang="en" data-field="label">Partition to facade window</td>
<td class="pbs-lang-col" data-lang="en" data-field="definition">A partition ends at the frame or mullion of an exterior window.</td>
<td class="pbs-lang-col" data-lang="en" data-field="scope_note"></td>
</tr>
<tr>
<td>DT-WALL-INT-X-WINDOW-PERIMETER</td>
<td>IF-WALL-INT-X-WINDOW</td>
<td class="pbs-lang-col" data-lang="de" data-field="label">Innenfenster in nichttragender Innenwand</td>
<td class="pbs-lang-col" data-lang="de" data-field="definition">Umlaufender Anschluss eines Innenfensters an eine nichttragende Innenwand.</td>
<td class="pbs-lang-col" data-lang="de" data-field="scope_note"></td>
<td class="pbs-lang-col" data-lang="en" data-field="label">Interior window in partition</td>
<td class="pbs-lang-col" data-lang="en" data-field="definition">Perimeter connection of an interior window to a partition.</td>
<td class="pbs-lang-col" data-lang="en" data-field="scope_note"></td>
</tr>
</tbody>
</table>
</div>
