# Interface function classification

Source: [`interface-functions.skos.ttl`](sources/interface-function.ttl)

## Scheme

- **definition (de):** Funktionen, die ein Konstruktionsdetail ueber den Anschlusspfad erfuellen muss (z. B. Luftdichtheit, Wasserableitung, Lastabtrag). Die Notation IFN-* ist der Wert von ConstructionDetail.functions[].function.
- **definition (en):** Functions that a construction detail must fulfil across the junction path (for example airtightness, water shedding, load transfer). Notation IFN-* is the ConstructionDetail.functions[].function value.
- **prefLabel (de):** Schnittstellenfunktion
- **prefLabel (en):** Interface function
- **title (en):** Interface Function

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
<td>IFN-AIRTIGHT</td>
<td></td>
<td class="pbs-lang-col" data-lang="de" data-field="label">Luftdichtheit</td>
<td class="pbs-lang-col" data-lang="de" data-field="definition">Durchgaengigkeit der luftdichten Ebene ueber den Anschluss.</td>
<td class="pbs-lang-col" data-lang="de" data-field="scope_note"></td>
<td class="pbs-lang-col" data-lang="en" data-field="label">Airtightness</td>
<td class="pbs-lang-col" data-lang="en" data-field="definition">Airtight layer continuity across the junction.</td>
<td class="pbs-lang-col" data-lang="en" data-field="scope_note"></td>
</tr>
<tr>
<td>IFN-FIRE</td>
<td></td>
<td class="pbs-lang-col" data-lang="de" data-field="label">Brandschutz</td>
<td class="pbs-lang-col" data-lang="de" data-field="definition">Durchgaengigkeit des Brandschutzes ueber den Anschluss.</td>
<td class="pbs-lang-col" data-lang="de" data-field="scope_note"></td>
<td class="pbs-lang-col" data-lang="en" data-field="label">Fire separation</td>
<td class="pbs-lang-col" data-lang="en" data-field="definition">Fire-resistance continuity across the junction.</td>
<td class="pbs-lang-col" data-lang="en" data-field="scope_note"></td>
</tr>
<tr>
<td>IFN-LOAD</td>
<td></td>
<td class="pbs-lang-col" data-lang="de" data-field="label">Lastabtrag</td>
<td class="pbs-lang-col" data-lang="de" data-field="definition">Tragender Lastpfad ueber den Anschluss.</td>
<td class="pbs-lang-col" data-lang="de" data-field="scope_note"></td>
<td class="pbs-lang-col" data-lang="en" data-field="label">Load transfer</td>
<td class="pbs-lang-col" data-lang="en" data-field="definition">Structural load path across the junction.</td>
<td class="pbs-lang-col" data-lang="en" data-field="scope_note"></td>
</tr>
<tr>
<td>IFN-MOVEMENT</td>
<td></td>
<td class="pbs-lang-col" data-lang="de" data-field="label">Bewegungsausgleich</td>
<td class="pbs-lang-col" data-lang="de" data-field="definition">Ausgleich unterschiedlicher Bewegungen ueber den Anschluss.</td>
<td class="pbs-lang-col" data-lang="de" data-field="scope_note"></td>
<td class="pbs-lang-col" data-lang="en" data-field="label">Movement joint</td>
<td class="pbs-lang-col" data-lang="en" data-field="definition">Allowance for differential movement across the junction.</td>
<td class="pbs-lang-col" data-lang="en" data-field="scope_note"></td>
</tr>
<tr>
<td>IFN-SOUND</td>
<td></td>
<td class="pbs-lang-col" data-lang="de" data-field="label">Schallschutz</td>
<td class="pbs-lang-col" data-lang="de" data-field="definition">Schallschutz-Durchgaengigkeit oder -Entkopplung ueber den Anschluss.</td>
<td class="pbs-lang-col" data-lang="de" data-field="scope_note"></td>
<td class="pbs-lang-col" data-lang="en" data-field="label">Sound insulation</td>
<td class="pbs-lang-col" data-lang="en" data-field="definition">Acoustic continuity or decoupling across the junction.</td>
<td class="pbs-lang-col" data-lang="en" data-field="scope_note"></td>
</tr>
<tr>
<td>IFN-THERMAL</td>
<td></td>
<td class="pbs-lang-col" data-lang="de" data-field="label">Waermeschutz</td>
<td class="pbs-lang-col" data-lang="de" data-field="definition">Durchgaengigkeit der Waermedaemmung ueber den Anschluss.</td>
<td class="pbs-lang-col" data-lang="de" data-field="scope_note"></td>
<td class="pbs-lang-col" data-lang="en" data-field="label">Thermal continuity</td>
<td class="pbs-lang-col" data-lang="en" data-field="definition">Thermal insulation continuity across the junction.</td>
<td class="pbs-lang-col" data-lang="en" data-field="scope_note"></td>
</tr>
<tr>
<td>IFN-WATER</td>
<td></td>
<td class="pbs-lang-col" data-lang="de" data-field="label">Wetter- / Wasserschutz</td>
<td class="pbs-lang-col" data-lang="de" data-field="definition">Wetter- und Wasserableitung bzw. Abdichtung ueber den Anschluss.</td>
<td class="pbs-lang-col" data-lang="de" data-field="scope_note"></td>
<td class="pbs-lang-col" data-lang="en" data-field="label">Weather / water protection</td>
<td class="pbs-lang-col" data-lang="en" data-field="definition">Weather and water shedding or waterproofing across the junction.</td>
<td class="pbs-lang-col" data-lang="en" data-field="scope_note"></td>
</tr>
</tbody>
</table>
</div>
