# Abstract construction methods

Source: [`construction-methods.skos.ttl`](sources/construction-method.ttl)

## Scheme

- **definition (de):** Wie eine Produktklasse vor Ort erstellt wird: eine geordnete Abfolge von Schritten von den Baustellenvoraussetzungen bis zum fertigen Bauteil. Jedes Verfahren nennt sein Hauptprodukt und das Bauteil, das es erzeugt; Schrittdetails (Zustände, Checklisten, Toleranzen, Haltepunkte, Anforderungen) stehen im Verfahrens-YAML der pragmaticBIM Reference.
- **definition (en):** How a product class is built on site: an ordered sequence of steps from site preconditions to a finished element. Each method names its primary product and the element it produces; step detail (states, checklists, tolerances, hold points, requirements) lives in the pragmaticBIM Reference method YAML.
- **definition (fr):** Comment une classe de produit est réalisée sur chantier : une séquence ordonnée d'étapes des préconditions de chantier jusqu'à l'élément fini. Chaque procédé nomme son produit principal et l'élément qu'il produit ; le détail des étapes (états, listes de contrôle, tolérances, points d'arrêt, exigences) figure dans le YAML du procédé de la Référence pragmaticBIM.
- **definition (it):** Come una classe di prodotto viene realizzata in cantiere: una sequenza ordinata di fasi dalle precondizioni di cantiere fino all'elemento finito. Ogni metodo indica il prodotto principale e l'elemento che produce; i dettagli delle fasi (stati, checklist, tolleranze, punti di fermo, requisiti) sono nel YAML del metodo della pragmaticBIM Reference.
- **prefLabel (de):** Abstrakte Bauverfahren
- **prefLabel (en):** Abstract construction methods
- **prefLabel (fr):** Procédés de construction abstraits
- **prefLabel (it):** Metodi di costruzione astratti
- **title (en):** Abstract construction methods

## Concepts

<div class="pbs-vocab-concepts" data-default-lang="en" data-active-lang="en">
<div class="pbs-lang-switcher" role="group" aria-label="Language">
<button type="button" class="pbs-lang-btn" data-lang="de">DE</button>
<button type="button" class="pbs-lang-btn" data-lang="en">EN</button>
<button type="button" class="pbs-lang-btn" data-lang="fr">FR</button>
<button type="button" class="pbs-lang-btn" data-lang="it">IT</button>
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
<th class="pbs-lang-col" data-lang="fr" data-field="label">Label</th>
<th class="pbs-lang-col" data-lang="fr" data-field="definition">Definition</th>
<th class="pbs-lang-col" data-lang="fr" data-field="scope_note">Scope note</th>
<th class="pbs-lang-col" data-lang="it" data-field="label">Label</th>
<th class="pbs-lang-col" data-lang="it" data-field="definition">Definition</th>
<th class="pbs-lang-col" data-lang="it" data-field="scope_note">Scope note</th>
</tr>
</thead>
<tbody>
<tr>
<td>METHOD-ACCESS-FLOOR</td>
<td></td>
<td class="pbs-lang-col" data-lang="de" data-field="label">Doppelboden</td>
<td class="pbs-lang-col" data-lang="de" data-field="definition">Herausnehmbare Bodenplatten auf höhenverstellbaren Stützen mit Installationshohlraum darunter.</td>
<td class="pbs-lang-col" data-lang="de" data-field="scope_note">Schritte: 1. Stützen; 2. Installationen im Hohlraum; 3. Platten verlegen; 4. Sockelleisten und Übergänge.</td>
<td class="pbs-lang-col" data-lang="en" data-field="label">Access floor</td>
<td class="pbs-lang-col" data-lang="en" data-field="definition">Removable floor panels on adjustable pedestals with a service void beneath.</td>
<td class="pbs-lang-col" data-lang="en" data-field="scope_note">Steps: 1. Pedestals; 2. Services in the void; 3. Lay panels; 4. Skirting and transitions.</td>
<td class="pbs-lang-col" data-lang="fr" data-field="label">Plancher technique</td>
<td class="pbs-lang-col" data-lang="fr" data-field="definition">Panneaux de plancher amovibles sur plots réglables avec vide technique en dessous.</td>
<td class="pbs-lang-col" data-lang="fr" data-field="scope_note">Étapes: 1. Plots; 2. Installations dans le vide; 3. Pose des panneaux; 4. Plinthes et transitions.</td>
<td class="pbs-lang-col" data-lang="it" data-field="label">Pavimento sopraelevato</td>
<td class="pbs-lang-col" data-lang="it" data-field="definition">Pannelli di pavimento amovibili su piedini regolabili con vano impianti sottostante.</td>
<td class="pbs-lang-col" data-lang="it" data-field="scope_note">Fasi: 1. Piedini; 2. Impianti nel vano; 3. Posa dei pannelli; 4. Zoccolini e raccordi.</td>
</tr>
<tr>
<td>METHOD-ALUMINIUM-WINDOW</td>
<td></td>
<td class="pbs-lang-col" data-lang="de" data-field="label">Aluminiumfenster</td>
<td class="pbs-lang-col" data-lang="de" data-field="definition">Thermisch getrenntes Aluminiumfenster, in der Wandöffnung befestigt.</td>
<td class="pbs-lang-col" data-lang="de" data-field="scope_note">Schritte: 1. Öffnungskontrolle; 2. Rahmen befestigen; 3. Anschluss abdichten; 4. Verglasung und Flügel; 5. Fensterbank und Abschluss.</td>
<td class="pbs-lang-col" data-lang="en" data-field="label">Aluminium window</td>
<td class="pbs-lang-col" data-lang="en" data-field="definition">Thermally broken aluminium window fixed in the wall opening.</td>
<td class="pbs-lang-col" data-lang="en" data-field="scope_note">Steps: 1. Opening check; 2. Fix frame; 3. Seal connection; 4. Glazing and sashes; 5. Sill and finishing.</td>
<td class="pbs-lang-col" data-lang="fr" data-field="label">Fenêtre aluminium</td>
<td class="pbs-lang-col" data-lang="fr" data-field="definition">Fenêtre aluminium à rupture de pont thermique, fixée dans l&#x27;ouverture murale.</td>
<td class="pbs-lang-col" data-lang="fr" data-field="scope_note">Étapes: 1. Contrôle de l&#x27;ouverture; 2. Fixation du cadre; 3. Étanchéité du raccordement; 4. Vitrage et vantaux; 5. Appui et finition.</td>
<td class="pbs-lang-col" data-lang="it" data-field="label">Finestra in alluminio</td>
<td class="pbs-lang-col" data-lang="it" data-field="definition">Finestra in alluminio a taglio termico, fissata nell&#x27;apertura muraria.</td>
<td class="pbs-lang-col" data-lang="it" data-field="scope_note">Fasi: 1. Controllo dell&#x27;apertura; 2. Fissaggio del telaio; 3. Sigillatura del collegamento; 4. Vetrazione e ante; 5. Davanzale e finitura.</td>
</tr>
<tr>
<td>METHOD-ARTIFICIAL-STONE-FLOOR</td>
<td></td>
<td class="pbs-lang-col" data-lang="de" data-field="label">Kunststeinboden</td>
<td class="pbs-lang-col" data-lang="de" data-field="definition">Terrazzo- oder Kunststeinplatten im Kleber- oder Mörtelbett verlegt, verfugt, geschliffen und versiegelt.</td>
<td class="pbs-lang-col" data-lang="de" data-field="scope_note">Schritte: 1. Untergrundprüfung; 2. Grundieren und Spachteln; 3. Im Kleber verlegen; 4. Verfugen und Versiegeln; 5. Sockelleisten und Übergänge.</td>
<td class="pbs-lang-col" data-lang="en" data-field="label">Artificial stone floor</td>
<td class="pbs-lang-col" data-lang="en" data-field="definition">Terrazzo or artificial stone tiles laid in adhesive or mortar bed, grouted, ground, and sealed.</td>
<td class="pbs-lang-col" data-lang="en" data-field="scope_note">Steps: 1. Substrate check; 2. Prime and level; 3. Lay in adhesive; 4. Grout and seal; 5. Skirting and transitions.</td>
<td class="pbs-lang-col" data-lang="fr" data-field="label">Sol en pierre artificielle</td>
<td class="pbs-lang-col" data-lang="fr" data-field="definition">Carreaux en terrazzo ou pierre artificielle posés au mortier-colle ou au mortier, jointoyés, meulés et scellés.</td>
<td class="pbs-lang-col" data-lang="fr" data-field="scope_note">Étapes: 1. Contrôle du support; 2. Primaire et ragréage; 3. Pose au mortier-colle; 4. Jointoiement et étanchéité; 5. Plinthes et transitions.</td>
<td class="pbs-lang-col" data-lang="it" data-field="label">Pavimento in pietra artificiale</td>
<td class="pbs-lang-col" data-lang="it" data-field="definition">Piastrelle in terrazzo o pietra artificiale posate in colla o malta, stuccate, levigate e sigillate.</td>
<td class="pbs-lang-col" data-lang="it" data-field="scope_note">Fasi: 1. Controllo del supporto; 2. Primer e livellamento; 3. Posa in colla; 4. Stuccatura e sigillatura; 5. Zoccolini e raccordi.</td>
</tr>
<tr>
<td>METHOD-ARTIFICIAL-STONE-WALL-ANCHORED</td>
<td></td>
<td class="pbs-lang-col" data-lang="de" data-field="label">Verankerte Kunststeinbekleidung</td>
<td class="pbs-lang-col" data-lang="de" data-field="definition">Kunststeinplatten an Ankern vor der Wand versetzt.</td>
<td class="pbs-lang-col" data-lang="de" data-field="scope_note">Schritte: 1. Anker; 2. Platten versetzen.</td>
<td class="pbs-lang-col" data-lang="en" data-field="label">Anchored artificial stone wall cladding</td>
<td class="pbs-lang-col" data-lang="en" data-field="definition">Artificial stone panels hung on anchors in front of the wall.</td>
<td class="pbs-lang-col" data-lang="en" data-field="scope_note">Steps: 1. Anchors; 2. Hang panels.</td>
<td class="pbs-lang-col" data-lang="fr" data-field="label">Habillage mural en pierre artificielle ancrée</td>
<td class="pbs-lang-col" data-lang="fr" data-field="definition">Panneaux en pierre artificielle posés sur ancrages devant le mur.</td>
<td class="pbs-lang-col" data-lang="fr" data-field="scope_note">Étapes: 1. Ancrages; 2. Pose des panneaux.</td>
<td class="pbs-lang-col" data-lang="it" data-field="label">Rivestimento murale in pietra artificiale ancorata</td>
<td class="pbs-lang-col" data-lang="it" data-field="definition">Pannelli in pietra artificiale montati su ancoraggi davanti alla parete.</td>
<td class="pbs-lang-col" data-lang="it" data-field="scope_note">Fasi: 1. Ancoraggi; 2. Montaggio dei pannelli.</td>
</tr>
<tr>
<td>METHOD-ARTIFICIAL-STONE-WALL-BONDED</td>
<td></td>
<td class="pbs-lang-col" data-lang="de" data-field="label">Geklebte Kunststeinbekleidung</td>
<td class="pbs-lang-col" data-lang="de" data-field="definition">Kunststeinplatten im Kleber auf die Wand verlegt.</td>
<td class="pbs-lang-col" data-lang="de" data-field="scope_note">Schritte: 1. Untergrundprüfung; 2. Spachteln und Grundieren; 3. Im Kleber verlegen; 4. Verfugen und Versiegeln.</td>
<td class="pbs-lang-col" data-lang="en" data-field="label">Bonded artificial stone wall cladding</td>
<td class="pbs-lang-col" data-lang="en" data-field="definition">Artificial stone tiles bonded in adhesive on the wall.</td>
<td class="pbs-lang-col" data-lang="en" data-field="scope_note">Steps: 1. Substrate check; 2. Fill and prime; 3. Lay in adhesive; 4. Grout and seal.</td>
<td class="pbs-lang-col" data-lang="fr" data-field="label">Habillage mural en pierre artificielle collée</td>
<td class="pbs-lang-col" data-lang="fr" data-field="definition">Carreaux en pierre artificielle collés sur le mur.</td>
<td class="pbs-lang-col" data-lang="fr" data-field="scope_note">Étapes: 1. Contrôle du support; 2. Enduit et primaire; 3. Pose au mortier-colle; 4. Jointoiement et étanchéité.</td>
<td class="pbs-lang-col" data-lang="it" data-field="label">Rivestimento murale in pietra artificiale incollata</td>
<td class="pbs-lang-col" data-lang="it" data-field="definition">Piastrelle in pietra artificiale incollate sulla parete.</td>
<td class="pbs-lang-col" data-lang="it" data-field="scope_note">Fasi: 1. Controllo del supporto; 2. Stuccatura e primer; 3. Posa in colla; 4. Stuccatura e sigillatura.</td>
</tr>
<tr>
<td>METHOD-BALUSTER-RAILING</td>
<td></td>
<td class="pbs-lang-col" data-lang="de" data-field="label">Metallgeländer mit Stäben</td>
<td class="pbs-lang-col" data-lang="de" data-field="definition">Metallgeländer mit senkrechten Stäben zwischen Pfosten und Handlauf.</td>
<td class="pbs-lang-col" data-lang="de" data-field="scope_note">Schritte: 1. Pfosten und Befestigung; 2. Stäbe und Handlauf; 3. Höhen- und Öffnungskontrolle.</td>
<td class="pbs-lang-col" data-lang="en" data-field="label">Metal baluster railing</td>
<td class="pbs-lang-col" data-lang="en" data-field="definition">Metal railing with vertical balusters between posts and a handrail.</td>
<td class="pbs-lang-col" data-lang="en" data-field="scope_note">Steps: 1. Posts and fixings; 2. Balusters and handrail; 3. Height and opening check.</td>
<td class="pbs-lang-col" data-lang="fr" data-field="label">Garde-corps métallique à barreaux</td>
<td class="pbs-lang-col" data-lang="fr" data-field="definition">Garde-corps métallique à barreaux verticaux entre montants et main courante.</td>
<td class="pbs-lang-col" data-lang="fr" data-field="scope_note">Étapes: 1. Montants et fixations; 2. Barreaux et main courante; 3. Contrôle de hauteur et d&#x27;ouverture.</td>
<td class="pbs-lang-col" data-lang="it" data-field="label">Parapetto metallico a balustri</td>
<td class="pbs-lang-col" data-lang="it" data-field="definition">Parapetto metallico con balustri verticali tra montanti e corrimano.</td>
<td class="pbs-lang-col" data-lang="it" data-field="scope_note">Fasi: 1. Montanti e fissaggi; 2. Balustri e corrimano; 3. Controllo di altezza e aperture.</td>
</tr>
<tr>
<td>METHOD-BIPV-FACADE</td>
<td></td>
<td class="pbs-lang-col" data-lang="de" data-field="label">Gebäudeintegrierte Photovoltaikfassade</td>
<td class="pbs-lang-col" data-lang="de" data-field="definition">Photovoltaikmodule als Fassadenbekleidung auf hinterlüfteter Unterkonstruktion, an den Wechselrichter angeschlossen.</td>
<td class="pbs-lang-col" data-lang="de" data-field="scope_note">Schritte: 1. Wandhalter; 2. Dämmung; 3. Winddichtung und Tragprofile; 4. Bekleidung; 5. Elektrischer Anschluss; 6. Abschlüsse und Bleche.</td>
<td class="pbs-lang-col" data-lang="en" data-field="label">Building-integrated photovoltaic facade</td>
<td class="pbs-lang-col" data-lang="en" data-field="definition">Photovoltaic modules used as the facade cladding on a ventilated subframe, wired to the inverter.</td>
<td class="pbs-lang-col" data-lang="en" data-field="scope_note">Steps: 1. Brackets; 2. Insulation; 3. Wind barrier and rails; 4. Cladding; 5. Electrical connection; 6. Closures and flashings.</td>
<td class="pbs-lang-col" data-lang="fr" data-field="label">Façade photovoltaïque intégrée au bâtiment</td>
<td class="pbs-lang-col" data-lang="fr" data-field="definition">Modules photovoltaïques servant de bardage sur sous-construction ventilée, raccordés à l&#x27;onduleur.</td>
<td class="pbs-lang-col" data-lang="fr" data-field="scope_note">Étapes: 1. Consoles; 2. Isolation; 3. Pare-vent et profilés porteurs; 4. Bardage; 5. Raccordement électrique; 6. Habillages et tôles.</td>
<td class="pbs-lang-col" data-lang="it" data-field="label">Facciata fotovoltaica integrata nell&#x27;edificio</td>
<td class="pbs-lang-col" data-lang="it" data-field="definition">Moduli fotovoltaici usati come rivestimento di facciata su sottostruttura ventilata, collegati all&#x27;inverter.</td>
<td class="pbs-lang-col" data-lang="it" data-field="scope_note">Fasi: 1. Supporti a parete; 2. Isolamento; 3. Barriera al vento e profili portanti; 4. Rivestimento; 5. Collegamento elettrico; 6. Chiusure e lamierini.</td>
</tr>
<tr>
<td>METHOD-BONDED-SCREED</td>
<td></td>
<td class="pbs-lang-col" data-lang="de" data-field="label">Verbundestrich</td>
<td class="pbs-lang-col" data-lang="de" data-field="definition">Zementunterlagsboden direkt auf die vorbereitete Rohdecke verbunden.</td>
<td class="pbs-lang-col" data-lang="de" data-field="scope_note">Schritte: 1. Rohdecke vorbereiten; 2. Unterlagsboden einbringen; 3. Austrocknen.</td>
<td class="pbs-lang-col" data-lang="en" data-field="label">Bonded screed</td>
<td class="pbs-lang-col" data-lang="en" data-field="definition">Cement screed bonded directly to the prepared structural slab.</td>
<td class="pbs-lang-col" data-lang="en" data-field="scope_note">Steps: 1. Prepare slab; 2. Place screed; 3. Dry out.</td>
<td class="pbs-lang-col" data-lang="fr" data-field="label">Chape adhérente</td>
<td class="pbs-lang-col" data-lang="fr" data-field="definition">Chape ciment adhérente directement sur la dalle brute préparée.</td>
<td class="pbs-lang-col" data-lang="fr" data-field="scope_note">Étapes: 1. Préparer la dalle; 2. Mise en place de la chape; 3. Séchage.</td>
<td class="pbs-lang-col" data-lang="it" data-field="label">Massetto aderente</td>
<td class="pbs-lang-col" data-lang="it" data-field="definition">Massetto cementizio aderente direttamente sulla soletta grezza preparata.</td>
<td class="pbs-lang-col" data-lang="it" data-field="scope_note">Fasi: 1. Preparare la soletta; 2. Getto del massetto; 3. Essiccazione.</td>
</tr>
<tr>
<td>METHOD-BORED-PILE</td>
<td></td>
<td class="pbs-lang-col" data-lang="de" data-field="label">Bohrpfahl</td>
<td class="pbs-lang-col" data-lang="de" data-field="definition">Ortbetonpfahl, bis in die tragfähige Schicht gebohrt und mit Bewehrungskorb versehen.</td>
<td class="pbs-lang-col" data-lang="de" data-field="scope_note">Schritte: 1. Arbeitsebene und Absteckung; 2. Bohren und Betonieren; 3. Prüfung und Pfahlkopf.</td>
<td class="pbs-lang-col" data-lang="en" data-field="label">Bored pile</td>
<td class="pbs-lang-col" data-lang="en" data-field="definition">Cast-in-place concrete pile bored to the bearing stratum and reinforced with a cage.</td>
<td class="pbs-lang-col" data-lang="en" data-field="scope_note">Steps: 1. Piling platform and setting out; 2. Bore and cast; 3. Testing and cut-off.</td>
<td class="pbs-lang-col" data-lang="fr" data-field="label">Pieu foré</td>
<td class="pbs-lang-col" data-lang="fr" data-field="definition">Pieu en béton coulé en place foré jusqu&#x27;à la couche portante et armé d&#x27;une cage.</td>
<td class="pbs-lang-col" data-lang="fr" data-field="scope_note">Étapes: 1. Plateforme de travail et implantation; 2. Forage et bétonnage; 3. Essais et tête de pieu.</td>
<td class="pbs-lang-col" data-lang="it" data-field="label">Palo trivellato</td>
<td class="pbs-lang-col" data-lang="it" data-field="definition">Palo in calcestruzzo gettato in opera trivellato fino allo strato portante e armato con gabbia.</td>
<td class="pbs-lang-col" data-lang="it" data-field="scope_note">Fasi: 1. Piano di lavoro e tracciamento; 2. Trivellazione e getto; 3. Prove e testa del palo.</td>
</tr>
<tr>
<td>METHOD-BRICK-SLIP-ETICS</td>
<td></td>
<td class="pbs-lang-col" data-lang="de" data-field="label">Klinkerriemchen auf Aussenwärmedämmung</td>
<td class="pbs-lang-col" data-lang="de" data-field="definition">Klinkerriemchen in die Armierungsschicht einer Aussenwärmedämmung geklebt und verfugt.</td>
<td class="pbs-lang-col" data-lang="de" data-field="scope_note">Schritte: 1. Dämmung kleben und dübeln; 2. Armierungsschicht; 3. Riemchen kleben; 4. Verfugen.</td>
<td class="pbs-lang-col" data-lang="en" data-field="label">Brick slips on ETICS</td>
<td class="pbs-lang-col" data-lang="en" data-field="definition">Brick slips bonded into the reinforced base coat of an ETICS and pointed.</td>
<td class="pbs-lang-col" data-lang="en" data-field="scope_note">Steps: 1. Bond and anchor insulation; 2. Reinforced base coat; 3. Bond slips; 4. Pointing.</td>
<td class="pbs-lang-col" data-lang="fr" data-field="label">Plaquettes de brique sur isolation thermique par l&#x27;extérieur</td>
<td class="pbs-lang-col" data-lang="fr" data-field="definition">Plaquettes de brique collées dans le sous-enduit armé d&#x27;une isolation par l&#x27;extérieur et jointoyées.</td>
<td class="pbs-lang-col" data-lang="fr" data-field="scope_note">Étapes: 1. Coller et cheviller l&#x27;isolation; 2. Sous-enduit armé; 3. Coller les plaquettes; 4. Jointoiement.</td>
<td class="pbs-lang-col" data-lang="it" data-field="label">Listelli di mattone su cappotto termico</td>
<td class="pbs-lang-col" data-lang="it" data-field="definition">Listelli di mattone incollati nella rasatura armata di un cappotto e stuccati.</td>
<td class="pbs-lang-col" data-lang="it" data-field="scope_note">Fasi: 1. Incollare e tassellare l&#x27;isolamento; 2. Rasatura armata; 3. Incollare i listelli; 4. Stuccatura.</td>
</tr>
<tr>
<td>METHOD-BRICK-SLIP-VENTILATED-FACADE</td>
<td></td>
<td class="pbs-lang-col" data-lang="de" data-field="label">Hinterlüftete Klinkerriemchenfassade</td>
<td class="pbs-lang-col" data-lang="de" data-field="definition">Klinkerriemchen oder -paneele auf hinterlüftetem Schienensystem über Dämmung.</td>
<td class="pbs-lang-col" data-lang="de" data-field="scope_note">Schritte: 1. Wandhalter; 2. Dämmung; 3. Winddichtung und Tragprofile; 4. Bekleidung; 5. Abschlüsse und Bleche.</td>
<td class="pbs-lang-col" data-lang="en" data-field="label">Ventilated brick slip facade</td>
<td class="pbs-lang-col" data-lang="en" data-field="definition">Brick slips or brick panels hung on a ventilated rail system over insulation.</td>
<td class="pbs-lang-col" data-lang="en" data-field="scope_note">Steps: 1. Brackets; 2. Insulation; 3. Wind barrier and rails; 4. Cladding; 5. Closures and flashings.</td>
<td class="pbs-lang-col" data-lang="fr" data-field="label">Façade ventilée en plaquettes de brique</td>
<td class="pbs-lang-col" data-lang="fr" data-field="definition">Plaquettes ou panneaux de brique accrochés sur système de rails ventilé sur isolation.</td>
<td class="pbs-lang-col" data-lang="fr" data-field="scope_note">Étapes: 1. Consoles; 2. Isolation; 3. Pare-vent et profilés porteurs; 4. Bardage; 5. Habillages et tôles.</td>
<td class="pbs-lang-col" data-lang="it" data-field="label">Facciata ventilata in listelli di mattone</td>
<td class="pbs-lang-col" data-lang="it" data-field="definition">Listelli o pannelli di mattone montati su sistema di guide ventilato sopra isolamento.</td>
<td class="pbs-lang-col" data-lang="it" data-field="scope_note">Fasi: 1. Supporti a parete; 2. Isolamento; 3. Barriera al vento e profili portanti; 4. Rivestimento; 5. Chiusure e lamierini.</td>
</tr>
<tr>
<td>METHOD-CABLE-MESH-RAILING</td>
<td></td>
<td class="pbs-lang-col" data-lang="de" data-field="label">Seil- oder Netzgeländer</td>
<td class="pbs-lang-col" data-lang="de" data-field="definition">Geländer mit gespannten Seilen oder Edelstahlnetz zwischen Pfosten.</td>
<td class="pbs-lang-col" data-lang="de" data-field="scope_note">Schritte: 1. Pfosten und Befestigung; 2. Seile oder Netz; 3. Höhen- und Öffnungskontrolle.</td>
<td class="pbs-lang-col" data-lang="en" data-field="label">Cable or mesh railing</td>
<td class="pbs-lang-col" data-lang="en" data-field="definition">Railing with tensioned cables or stainless mesh between posts.</td>
<td class="pbs-lang-col" data-lang="en" data-field="scope_note">Steps: 1. Posts and fixings; 2. Cables or mesh; 3. Height and opening check.</td>
<td class="pbs-lang-col" data-lang="fr" data-field="label">Garde-corps à câbles ou à filet</td>
<td class="pbs-lang-col" data-lang="fr" data-field="definition">Garde-corps à câbles tendus ou filet inox entre montants.</td>
<td class="pbs-lang-col" data-lang="fr" data-field="scope_note">Étapes: 1. Montants et fixations; 2. Câbles ou filet; 3. Contrôle de hauteur et d&#x27;ouverture.</td>
<td class="pbs-lang-col" data-lang="it" data-field="label">Parapetto a cavi o a rete</td>
<td class="pbs-lang-col" data-lang="it" data-field="definition">Parapetto con cavi tesi o rete inox tra montanti.</td>
<td class="pbs-lang-col" data-lang="it" data-field="scope_note">Fasi: 1. Montanti e fissaggi; 2. Cavi o rete; 3. Controllo di altezza e aperture.</td>
</tr>
<tr>
<td>METHOD-CARPET-FLOOR</td>
<td></td>
<td class="pbs-lang-col" data-lang="de" data-field="label">Textiler Bodenbelag</td>
<td class="pbs-lang-col" data-lang="de" data-field="definition">Teppichbahnen oder -fliesen auf gespachteltem Unterlagsboden geklebt oder fixiert.</td>
<td class="pbs-lang-col" data-lang="de" data-field="scope_note">Schritte: 1. Untergrundprüfung; 2. Grundieren und Spachteln; 3. Verlegen und Kleben; 4. Sockelleisten und Übergänge.</td>
<td class="pbs-lang-col" data-lang="en" data-field="label">Textile carpet</td>
<td class="pbs-lang-col" data-lang="en" data-field="definition">Broadloom carpet or carpet tiles bonded or fixed with tackifier on levelled screed.</td>
<td class="pbs-lang-col" data-lang="en" data-field="scope_note">Steps: 1. Substrate check; 2. Prime and level; 3. Lay and bond; 4. Skirting and transitions.</td>
<td class="pbs-lang-col" data-lang="fr" data-field="label">Revêtement textile</td>
<td class="pbs-lang-col" data-lang="fr" data-field="definition">Moquette en lés ou en dalles collée ou fixée sur chape ragréée.</td>
<td class="pbs-lang-col" data-lang="fr" data-field="scope_note">Étapes: 1. Contrôle du support; 2. Primaire et ragréage; 3. Pose et collage; 4. Plinthes et transitions.</td>
<td class="pbs-lang-col" data-lang="it" data-field="label">Rivestimento tessile</td>
<td class="pbs-lang-col" data-lang="it" data-field="definition">Moquette in rotoli o piastrelle incollata o fissata su massetto livellato.</td>
<td class="pbs-lang-col" data-lang="it" data-field="scope_note">Fasi: 1. Controllo del supporto; 2. Primer e livellamento; 3. Posa e incollaggio; 4. Zoccolini e raccordi.</td>
</tr>
<tr>
<td>METHOD-CAVITY-FLOOR</td>
<td></td>
<td class="pbs-lang-col" data-lang="de" data-field="label">Hohlboden</td>
<td class="pbs-lang-col" data-lang="de" data-field="definition">Durchgehender Boden aus Platten oder Fliessestrich auf Stützen über einem Installationshohlraum, mit Revisionsöffnungen.</td>
<td class="pbs-lang-col" data-lang="de" data-field="scope_note">Schritte: 1. Stützen; 2. Installationen im Hohlraum; 3. Tragschicht; 4. Sockelleisten und Übergänge.</td>
<td class="pbs-lang-col" data-lang="en" data-field="label">Cavity floor</td>
<td class="pbs-lang-col" data-lang="en" data-field="definition">Continuous floor of boards or poured screed on pedestals over a service void, with access hatches.</td>
<td class="pbs-lang-col" data-lang="en" data-field="scope_note">Steps: 1. Pedestals; 2. Services in the void; 3. Deck; 4. Skirting and transitions.</td>
<td class="pbs-lang-col" data-lang="fr" data-field="label">Plancher creux</td>
<td class="pbs-lang-col" data-lang="fr" data-field="definition">Plancher continu en panneaux ou chape fluide sur plots au-dessus d&#x27;un vide technique, avec trappes de visite.</td>
<td class="pbs-lang-col" data-lang="fr" data-field="scope_note">Étapes: 1. Plots; 2. Installations dans le vide; 3. Couche porteuse; 4. Plinthes et transitions.</td>
<td class="pbs-lang-col" data-lang="it" data-field="label">Pavimento cavo</td>
<td class="pbs-lang-col" data-lang="it" data-field="definition">Pavimento continuo in pannelli o massetto fluido su piedini sopra un vano impianti, con aperture di ispezione.</td>
<td class="pbs-lang-col" data-lang="it" data-field="scope_note">Fasi: 1. Piedini; 2. Impianti nel vano; 3. Strato portante; 4. Zoccolini e raccordi.</td>
</tr>
<tr>
<td>METHOD-CERAMIC-TILE-FLOOR</td>
<td></td>
<td class="pbs-lang-col" data-lang="de" data-field="label">Keramischer Bodenbelag</td>
<td class="pbs-lang-col" data-lang="de" data-field="definition">Keramik- oder Feinsteinzeugplatten im Dünnbett auf Unterlagsboden verlegt, verfugt und versiegelt.</td>
<td class="pbs-lang-col" data-lang="de" data-field="scope_note">Schritte: 1. Untergrundprüfung; 2. Grundieren und Spachteln; 3. Im Kleber verlegen; 4. Verfugen und Versiegeln; 5. Sockelleisten und Übergänge.</td>
<td class="pbs-lang-col" data-lang="en" data-field="label">Ceramic tile floor</td>
<td class="pbs-lang-col" data-lang="en" data-field="definition">Ceramic or porcelain tiles laid in thin-bed adhesive on screed, grouted and sealed.</td>
<td class="pbs-lang-col" data-lang="en" data-field="scope_note">Steps: 1. Substrate check; 2. Prime and level; 3. Lay in adhesive; 4. Grout and seal; 5. Skirting and transitions.</td>
<td class="pbs-lang-col" data-lang="fr" data-field="label">Revêtement de sol céramique</td>
<td class="pbs-lang-col" data-lang="fr" data-field="definition">Carreaux céramiques ou grès cérame posés en couche mince sur chape, jointoyés et étanchés.</td>
<td class="pbs-lang-col" data-lang="fr" data-field="scope_note">Étapes: 1. Contrôle du support; 2. Primaire et ragréage; 3. Pose au mortier-colle; 4. Jointoiement et étanchéité; 5. Plinthes et transitions.</td>
<td class="pbs-lang-col" data-lang="it" data-field="label">Pavimentazione ceramica</td>
<td class="pbs-lang-col" data-lang="it" data-field="definition">Piastrelle ceramiche o gres porcellanato posate a letto sottile sul massetto, stuccate e sigillate.</td>
<td class="pbs-lang-col" data-lang="it" data-field="scope_note">Fasi: 1. Controllo del supporto; 2. Primer e livellamento; 3. Posa in colla; 4. Stuccatura e sigillatura; 5. Zoccolini e raccordi.</td>
</tr>
<tr>
<td>METHOD-CERAMIC-VENTILATED-FACADE</td>
<td></td>
<td class="pbs-lang-col" data-lang="de" data-field="label">Hinterlüftete Keramikfassade</td>
<td class="pbs-lang-col" data-lang="de" data-field="definition">Keramikplatten oder -baguettes auf hinterlüfteter Unterkonstruktion geklemmt.</td>
<td class="pbs-lang-col" data-lang="de" data-field="scope_note">Schritte: 1. Wandhalter; 2. Dämmung; 3. Winddichtung und Tragprofile; 4. Bekleidung; 5. Abschlüsse und Bleche.</td>
<td class="pbs-lang-col" data-lang="en" data-field="label">Ventilated ceramic facade</td>
<td class="pbs-lang-col" data-lang="en" data-field="definition">Ceramic tiles or baguettes clipped to a ventilated subframe over insulation.</td>
<td class="pbs-lang-col" data-lang="en" data-field="scope_note">Steps: 1. Brackets; 2. Insulation; 3. Wind barrier and rails; 4. Cladding; 5. Closures and flashings.</td>
<td class="pbs-lang-col" data-lang="fr" data-field="label">Façade ventilée céramique</td>
<td class="pbs-lang-col" data-lang="fr" data-field="definition">Carreaux ou baguettes céramiques clipsés sur sous-construction ventilée.</td>
<td class="pbs-lang-col" data-lang="fr" data-field="scope_note">Étapes: 1. Consoles; 2. Isolation; 3. Pare-vent et profilés porteurs; 4. Bardage; 5. Habillages et tôles.</td>
<td class="pbs-lang-col" data-lang="it" data-field="label">Facciata ventilata ceramica</td>
<td class="pbs-lang-col" data-lang="it" data-field="definition">Piastrelle o baguette ceramiche agganciate su sottostruttura ventilata.</td>
<td class="pbs-lang-col" data-lang="it" data-field="scope_note">Fasi: 1. Supporti a parete; 2. Isolamento; 3. Barriera al vento e profili portanti; 4. Rivestimento; 5. Chiusure e lamierini.</td>
</tr>
<tr>
<td>METHOD-CERAMIC-WALL-TILE</td>
<td></td>
<td class="pbs-lang-col" data-lang="de" data-field="label">Keramischer Wandbelag</td>
<td class="pbs-lang-col" data-lang="de" data-field="definition">Keramik- oder Feinsteinzeugplatten im Dünnbett geklebt, verfugt und versiegelt.</td>
<td class="pbs-lang-col" data-lang="de" data-field="scope_note">Schritte: 1. Untergrundprüfung; 2. Spachteln und Grundieren; 3. Im Kleber verlegen; 4. Verfugen und Versiegeln.</td>
<td class="pbs-lang-col" data-lang="en" data-field="label">Ceramic wall tile</td>
<td class="pbs-lang-col" data-lang="en" data-field="definition">Ceramic or porcelain tiles bonded in thin-bed adhesive, grouted and sealed.</td>
<td class="pbs-lang-col" data-lang="en" data-field="scope_note">Steps: 1. Substrate check; 2. Fill and prime; 3. Lay in adhesive; 4. Grout and seal.</td>
<td class="pbs-lang-col" data-lang="fr" data-field="label">Carrelage mural céramique</td>
<td class="pbs-lang-col" data-lang="fr" data-field="definition">Carreaux céramiques ou grès cérame collés en couche mince, jointoyés et étanchés.</td>
<td class="pbs-lang-col" data-lang="fr" data-field="scope_note">Étapes: 1. Contrôle du support; 2. Enduit et primaire; 3. Pose au mortier-colle; 4. Jointoiement et étanchéité.</td>
<td class="pbs-lang-col" data-lang="it" data-field="label">Rivestimento murale ceramico</td>
<td class="pbs-lang-col" data-lang="it" data-field="definition">Piastrelle ceramiche o gres porcellanato incollate a letto sottile, stuccate e sigillate.</td>
<td class="pbs-lang-col" data-lang="it" data-field="scope_note">Fasi: 1. Controllo del supporto; 2. Stuccatura e primer; 3. Posa in colla; 4. Stuccatura e sigillatura.</td>
</tr>
<tr>
<td>METHOD-CLAY-TILE-ROOF</td>
<td></td>
<td class="pbs-lang-col" data-lang="de" data-field="label">Tonziegeldach</td>
<td class="pbs-lang-col" data-lang="de" data-field="definition">Steildach mit Falz- oder Biberschwanzziegeln aus Ton auf Lattung über hinterlüftetem Unterdach.</td>
<td class="pbs-lang-col" data-lang="de" data-field="scope_note">Schritte: 1. Unterdach und Konterlattung; 2. Lattung; 3. Ziegel eindecken; 4. Anschlussbleche und Rinnen.</td>
<td class="pbs-lang-col" data-lang="en" data-field="label">Clay tile roof</td>
<td class="pbs-lang-col" data-lang="en" data-field="definition">Pitched roof covered with interlocking or plain clay tiles on battens over a ventilated underlay.</td>
<td class="pbs-lang-col" data-lang="en" data-field="scope_note">Steps: 1. Underlay and counter-battens; 2. Battens; 3. Lay tiles; 4. Flashings and gutters.</td>
<td class="pbs-lang-col" data-lang="fr" data-field="label">Toiture en tuiles de terre cuite</td>
<td class="pbs-lang-col" data-lang="fr" data-field="definition">Toiture en pente couverte de tuiles à emboîtement ou plates en terre cuite sur lattage sur sous-toiture ventilée.</td>
<td class="pbs-lang-col" data-lang="fr" data-field="scope_note">Étapes: 1. Sous-toiture et contre-lattage; 2. Lattage; 3. Pose des tuiles; 4. Solins et gouttières.</td>
<td class="pbs-lang-col" data-lang="it" data-field="label">Tetto in tegole di laterizio</td>
<td class="pbs-lang-col" data-lang="it" data-field="definition">Tetto a falda coperto con tegole ad incastro o marsigliesi in laterizio su listellatura sopra sottotetto ventilato.</td>
<td class="pbs-lang-col" data-lang="it" data-field="scope_note">Fasi: 1. Sottotetto e controlistellatura; 2. Listellatura; 3. Posa delle tegole; 4. Lamierini di raccordo e grondaie.</td>
</tr>
<tr>
<td>METHOD-CLT-SLAB</td>
<td></td>
<td class="pbs-lang-col" data-lang="de" data-field="label">Brettsperrholzdecke</td>
<td class="pbs-lang-col" data-lang="de" data-field="definition">Decke aus Brettsperrholzelementen, per Kran verlegt, zur Scheibe verbunden und luftdicht abgeklebt.</td>
<td class="pbs-lang-col" data-lang="de" data-field="scope_note">Schritte: 1. Elemente verlegen; 2. Verbinden; 3. Luftdichte Stösse; 4. Brandschutzabschottung.</td>
<td class="pbs-lang-col" data-lang="en" data-field="label">Cross-laminated timber slab</td>
<td class="pbs-lang-col" data-lang="en" data-field="definition">Slab of cross-laminated timber panels laid by crane, connected into a diaphragm, and sealed airtight.</td>
<td class="pbs-lang-col" data-lang="en" data-field="scope_note">Steps: 1. Erect elements; 2. Connect; 3. Airtight joints; 4. Firestop.</td>
<td class="pbs-lang-col" data-lang="fr" data-field="label">Dalle en bois lamellé-croisé</td>
<td class="pbs-lang-col" data-lang="fr" data-field="definition">Dalle en panneaux de bois lamellé-croisé posés à la grue, assemblés en diaphragme et collés étanches à l&#x27;air.</td>
<td class="pbs-lang-col" data-lang="fr" data-field="scope_note">Étapes: 1. Pose des éléments; 2. Assemblage; 3. Joints étanches à l&#x27;air; 4. Calfeutrement coupe-feu.</td>
<td class="pbs-lang-col" data-lang="it" data-field="label">Soletta in legno lamellare a strati incrociati</td>
<td class="pbs-lang-col" data-lang="it" data-field="definition">Soletta in pannelli XLAM posati a gru, collegati a diaframma e nastrati a tenuta all&#x27;aria.</td>
<td class="pbs-lang-col" data-lang="it" data-field="scope_note">Fasi: 1. Posa degli elementi; 2. Collegamento; 3. Giunti a tenuta all&#x27;aria; 4. Sigillatura antincendio.</td>
</tr>
<tr>
<td>METHOD-COMPOSITE-BEAM-SLAB</td>
<td></td>
<td class="pbs-lang-col" data-lang="de" data-field="label">Verbundträgerdecke</td>
<td class="pbs-lang-col" data-lang="de" data-field="definition">Betondecke auf Stahlträgern betoniert oder verlegt und über Verbundmittel mit ihnen zum Verbund gebracht.</td>
<td class="pbs-lang-col" data-lang="de" data-field="scope_note">Schritte: 1. Träger montieren; 2. Verbundmittel; 3. Spriessung; 4. Deckenschalung; 5. Bewehrung; 6. Einlagen und Aussparungen; 7. Betonieren und Nachbehandeln; 8. Brandschutz und Abschottung.</td>
<td class="pbs-lang-col" data-lang="en" data-field="label">Composite beam slab</td>
<td class="pbs-lang-col" data-lang="en" data-field="definition">Concrete slab cast or laid on steel beams and made to act compositely with them through shear connectors.</td>
<td class="pbs-lang-col" data-lang="en" data-field="scope_note">Steps: 1. Erect beams; 2. Shear connectors; 3. Shoring; 4. Deck formwork; 5. Reinforcement; 6. Embeds and openings; 7. Pour and cure; 8. Fire protection and firestop.</td>
<td class="pbs-lang-col" data-lang="fr" data-field="label">Dalle sur poutres mixtes</td>
<td class="pbs-lang-col" data-lang="fr" data-field="definition">Dalle béton coulée ou posée sur poutres acier et rendue mixte par des connecteurs.</td>
<td class="pbs-lang-col" data-lang="fr" data-field="scope_note">Étapes: 1. Montage des poutres; 2. Connecteurs; 3. Étaiement; 4. Coffrage de dalle; 5. Armature; 6. Inserts et réservations; 7. Bétonnage et cure; 8. Protection incendie et cloisonnement.</td>
<td class="pbs-lang-col" data-lang="it" data-field="label">Soletta su travi collaboranti</td>
<td class="pbs-lang-col" data-lang="it" data-field="definition">Soletta in calcestruzzo gettata o posata su travi in acciaio e resa collaborante tramite connettori.</td>
<td class="pbs-lang-col" data-lang="it" data-field="scope_note">Fasi: 1. Montaggio delle travi; 2. Connettori; 3. Puntellatura; 4. Cassero di soletta; 5. Armatura; 6. Inserti e vani; 7. Getto e maturazione; 8. Protezione antincendio e compartimentazione.</td>
</tr>
<tr>
<td>METHOD-COMPOSITE-DECK-SLAB</td>
<td></td>
<td class="pbs-lang-col" data-lang="de" data-field="label">Profilblech-Verbunddecke</td>
<td class="pbs-lang-col" data-lang="de" data-field="definition">Profilblech auf Stahlträgern als verlorene Schalung, mit Kopfbolzendübeln und Ortbetonauflage.</td>
<td class="pbs-lang-col" data-lang="de" data-field="scope_note">Schritte: 1. Profilblech verlegen; 2. Kopfbolzendübel; 3. Bewehrung; 4. Einlagen und Aussparungen; 5. Betonieren und Nachbehandeln; 6. Brandschutzabschottung.</td>
<td class="pbs-lang-col" data-lang="en" data-field="label">Composite slab on steel decking</td>
<td class="pbs-lang-col" data-lang="en" data-field="definition">Profiled steel decking laid on steel beams as permanent formwork, with shear studs and an in-situ concrete topping.</td>
<td class="pbs-lang-col" data-lang="en" data-field="scope_note">Steps: 1. Lay decking; 2. Shear studs; 3. Reinforcement; 4. Embeds and openings; 5. Pour and cure; 6. Firestop.</td>
<td class="pbs-lang-col" data-lang="fr" data-field="label">Dalle mixte sur bac acier</td>
<td class="pbs-lang-col" data-lang="fr" data-field="definition">Bac acier posé sur poutres comme coffrage perdu, avec connecteurs et chape béton coulée en place.</td>
<td class="pbs-lang-col" data-lang="fr" data-field="scope_note">Étapes: 1. Pose du bac acier; 2. Connecteurs; 3. Armature; 4. Inserts et réservations; 5. Bétonnage et cure; 6. Calfeutrement coupe-feu.</td>
<td class="pbs-lang-col" data-lang="it" data-field="label">Soletta collaborante su lamiera grecata</td>
<td class="pbs-lang-col" data-lang="it" data-field="definition">Lamiera grecata posata su travi come cassero a perdere, con pioli e soletta in calcestruzzo gettata in opera.</td>
<td class="pbs-lang-col" data-lang="it" data-field="scope_note">Fasi: 1. Posa della lamiera grecata; 2. Pioli; 3. Armatura; 4. Inserti e vani; 5. Getto e maturazione; 6. Sigillatura antincendio.</td>
</tr>
<tr>
<td>METHOD-CONCRETE-TILE-ROOF</td>
<td></td>
<td class="pbs-lang-col" data-lang="de" data-field="label">Betonziegeldach</td>
<td class="pbs-lang-col" data-lang="de" data-field="definition">Steildach mit Betondachsteinen auf Lattung über hinterlüftetem Unterdach.</td>
<td class="pbs-lang-col" data-lang="de" data-field="scope_note">Schritte: 1. Unterdach und Konterlattung; 2. Lattung; 3. Dachsteine eindecken; 4. Anschlussbleche und Rinnen.</td>
<td class="pbs-lang-col" data-lang="en" data-field="label">Concrete tile roof</td>
<td class="pbs-lang-col" data-lang="en" data-field="definition">Pitched roof covered with concrete roof tiles on battens over a ventilated underlay.</td>
<td class="pbs-lang-col" data-lang="en" data-field="scope_note">Steps: 1. Underlay and counter-battens; 2. Battens; 3. Lay tiles; 4. Flashings and gutters.</td>
<td class="pbs-lang-col" data-lang="fr" data-field="label">Toiture en tuiles de béton</td>
<td class="pbs-lang-col" data-lang="fr" data-field="definition">Toiture en pente couverte de tuiles de béton sur lattage sur sous-toiture ventilée.</td>
<td class="pbs-lang-col" data-lang="fr" data-field="scope_note">Étapes: 1. Sous-toiture et contre-lattage; 2. Lattage; 3. Pose des tuiles; 4. Solins et gouttières.</td>
<td class="pbs-lang-col" data-lang="it" data-field="label">Tetto in tegole di cemento</td>
<td class="pbs-lang-col" data-lang="it" data-field="definition">Tetto a falda coperto con tegole di cemento su listellatura sopra sottotetto ventilato.</td>
<td class="pbs-lang-col" data-lang="it" data-field="scope_note">Fasi: 1. Sottotetto e controlistellatura; 2. Listellatura; 3. Posa delle tegole; 4. Lamierini di raccordo e grondaie.</td>
</tr>
<tr>
<td>METHOD-CONTINUOUS-ROOFLIGHT</td>
<td></td>
<td class="pbs-lang-col" data-lang="de" data-field="label">Lichtband</td>
<td class="pbs-lang-col" data-lang="de" data-field="definition">Durchgehendes Lichtband aus Glas oder Polycarbonat auf langem Aufsatzkranz über einer Dachöffnung.</td>
<td class="pbs-lang-col" data-lang="de" data-field="scope_note">Schritte: 1. Aufsatzkranz; 2. An Dachabdichtung anschliessen; 3. Tragprofile und Verglasung.</td>
<td class="pbs-lang-col" data-lang="en" data-field="label">Continuous rooflight</td>
<td class="pbs-lang-col" data-lang="en" data-field="definition">Continuous rooflight of glazing or polycarbonate on a long upstand over a roof opening.</td>
<td class="pbs-lang-col" data-lang="en" data-field="scope_note">Steps: 1. Upstand; 2. Seal to roof waterproofing; 3. Frame and glazing.</td>
<td class="pbs-lang-col" data-lang="fr" data-field="label">Lanterneau continu</td>
<td class="pbs-lang-col" data-lang="fr" data-field="definition">Lanterneau continu en verre ou polycarbonate sur costière longue au-dessus d&#x27;une ouverture de toiture.</td>
<td class="pbs-lang-col" data-lang="fr" data-field="scope_note">Étapes: 1. Costière; 2. Raccordement à l&#x27;étanchéité de toiture; 3. Profilés porteurs et vitrage.</td>
<td class="pbs-lang-col" data-lang="it" data-field="label">Lucernario continuo</td>
<td class="pbs-lang-col" data-lang="it" data-field="definition">Lucernario continuo in vetro o policarbonato su rialzo lungo sopra un&#x27;apertura del tetto.</td>
<td class="pbs-lang-col" data-lang="it" data-field="scope_note">Fasi: 1. Rialzo; 2. Collegamento all&#x27;impermeabilizzazione del tetto; 3. Profili portanti e vetrazione.</td>
</tr>
<tr>
<td>METHOD-CURTAIN-WALL-STICK</td>
<td></td>
<td class="pbs-lang-col" data-lang="de" data-field="label">Pfosten-Riegel-Fassade</td>
<td class="pbs-lang-col" data-lang="de" data-field="definition">Vorhangfassade aus Pfosten und Riegeln, vor Ort auf Konsolen an den Deckenrändern montiert, verglast und abgedichtet.</td>
<td class="pbs-lang-col" data-lang="de" data-field="scope_note">Schritte: 1. Konsolen; 2. Pfosten und Riegel; 3. Anschlussfolien; 4. Verglasung und Füllungen; 5. Pressleisten und Deckschalen; 6. Brandschutz Deckenrand; 7. Wasserdichtheitsprüfung.</td>
<td class="pbs-lang-col" data-lang="en" data-field="label">Stick curtain wall</td>
<td class="pbs-lang-col" data-lang="en" data-field="definition">Curtain wall of mullions and transoms assembled on site on brackets at the slab edges, glazed and sealed in place.</td>
<td class="pbs-lang-col" data-lang="en" data-field="scope_note">Steps: 1. Brackets; 2. Mullions and transoms; 3. Connection membranes; 4. Glazing and infill panels; 5. Pressure plates and caps; 6. Slab edge firestop; 7. Water test.</td>
<td class="pbs-lang-col" data-lang="fr" data-field="label">Façade poteaux-traverses</td>
<td class="pbs-lang-col" data-lang="fr" data-field="definition">Mur-rideau en poteaux et traverses monté sur chantier sur consoles aux rives de dalle, vitrage et étanchéité en place.</td>
<td class="pbs-lang-col" data-lang="fr" data-field="scope_note">Étapes: 1. Consoles; 2. Poteaux et traverses; 3. Membranes de raccordement; 4. Vitrage et remplissages; 5. Profilés de pression et coiffes; 6. Calfeutrement coupe-feu en rive de dalle; 7. Essai d&#x27;étanchéité à l&#x27;eau.</td>
<td class="pbs-lang-col" data-lang="it" data-field="label">Facciata montanti-traversi</td>
<td class="pbs-lang-col" data-lang="it" data-field="definition">Facciata continua in montanti e traversi montata in cantiere su mensole ai bordi di soletta, vetrata e impermeabilizzata in opera.</td>
<td class="pbs-lang-col" data-lang="it" data-field="scope_note">Fasi: 1. Mensole; 2. Montanti e traversi; 3. Membrane di raccordo; 4. Vetrata e tamponamenti; 5. Pressori e coperture; 6. Sigillatura antincendio al bordo soletta; 7. Prova di impermeabilità all&#x27;acqua.</td>
</tr>
<tr>
<td>METHOD-CURTAIN-WALL-UNITISED</td>
<td></td>
<td class="pbs-lang-col" data-lang="de" data-field="label">Elementfassade</td>
<td class="pbs-lang-col" data-lang="de" data-field="definition">Vorhangfassade aus geschosshohen, im Werk verglasten Elementen, an Deckenrandkonsolen eingehängt und über Steck- und Pfostenstösse verbunden.</td>
<td class="pbs-lang-col" data-lang="de" data-field="scope_note">Schritte: 1. Konsolen; 2. Eingangskontrolle; 3. Elemente einhängen; 4. Stösse abdichten; 5. Brandschutz Deckenrand; 6. Wasserdichtheitsprüfung.</td>
<td class="pbs-lang-col" data-lang="en" data-field="label">Unitised curtain wall</td>
<td class="pbs-lang-col" data-lang="en" data-field="definition">Curtain wall of storey-high factory-glazed units hung from slab-edge brackets and joined by interlocking stack and mullion joints.</td>
<td class="pbs-lang-col" data-lang="en" data-field="scope_note">Steps: 1. Brackets; 2. Delivery check; 3. Hang units; 4. Seal joints; 5. Slab edge firestop; 6. Water test.</td>
<td class="pbs-lang-col" data-lang="fr" data-field="label">Façade en éléments</td>
<td class="pbs-lang-col" data-lang="fr" data-field="definition">Mur-rideau en éléments de hauteur d&#x27;étage vitrés en usine, accrochés à des consoles en rive de dalle et joints par emboîtements horizontaux et verticaux.</td>
<td class="pbs-lang-col" data-lang="fr" data-field="scope_note">Étapes: 1. Consoles; 2. Contrôle à réception; 3. Accrochage des éléments; 4. Étanchéité des joints; 5. Calfeutrement coupe-feu en rive de dalle; 6. Essai d&#x27;étanchéité à l&#x27;eau.</td>
<td class="pbs-lang-col" data-lang="it" data-field="label">Facciata a elementi</td>
<td class="pbs-lang-col" data-lang="it" data-field="definition">Facciata continua in elementi a tutta altezza vetrati in fabbrica, agganciati a mensole al bordo soletta e collegati con giunti ad incastro orizzontali e verticali.</td>
<td class="pbs-lang-col" data-lang="it" data-field="scope_note">Fasi: 1. Mensole; 2. Controllo in ingresso; 3. Aggancio elementi; 4. Impermeabilizzazione dei giunti; 5. Sigillatura antincendio al bordo soletta; 6. Prova di impermeabilità all&#x27;acqua.</td>
</tr>
<tr>
<td>METHOD-DRIVEN-PILE</td>
<td></td>
<td class="pbs-lang-col" data-lang="de" data-field="label">Rammpfahl</td>
<td class="pbs-lang-col" data-lang="de" data-field="definition">Betonfertig- oder Stahlpfahl, bis zum Abbruchkriterium gerammt.</td>
<td class="pbs-lang-col" data-lang="de" data-field="scope_note">Schritte: 1. Arbeitsebene und Absteckung; 2. Rammen; 3. Prüfung und Pfahlkopf.</td>
<td class="pbs-lang-col" data-lang="en" data-field="label">Driven pile</td>
<td class="pbs-lang-col" data-lang="en" data-field="definition">Precast concrete or steel pile driven to the set criterion.</td>
<td class="pbs-lang-col" data-lang="en" data-field="scope_note">Steps: 1. Piling platform and setting out; 2. Drive; 3. Testing and cut-off.</td>
<td class="pbs-lang-col" data-lang="fr" data-field="label">Pieu battu</td>
<td class="pbs-lang-col" data-lang="fr" data-field="definition">Pieu préfabriqué en béton ou acier battu jusqu&#x27;au critère d&#x27;arrêt.</td>
<td class="pbs-lang-col" data-lang="fr" data-field="scope_note">Étapes: 1. Plateforme de travail et implantation; 2. Battage; 3. Essais et tête de pieu.</td>
<td class="pbs-lang-col" data-lang="it" data-field="label">Palo battuto</td>
<td class="pbs-lang-col" data-lang="it" data-field="definition">Palo prefabbricato in calcestruzzo o acciaio battuto fino al criterio di rifiuto.</td>
<td class="pbs-lang-col" data-lang="it" data-field="scope_note">Fasi: 1. Piano di lavoro e tracciamento; 2. Battitura; 3. Prove e testa del palo.</td>
</tr>
<tr>
<td>METHOD-DRYWALL-PARTITION-SINGLE-STUD</td>
<td></td>
<td class="pbs-lang-col" data-lang="de" data-field="label">Einfachständerwand in Trockenbau</td>
<td class="pbs-lang-col" data-lang="de" data-field="definition">Nichttragende Innenwand auf einer Reihe Metallständer, beidseitig beplankt, mit Installationen im Hohlraum.</td>
<td class="pbs-lang-col" data-lang="de" data-field="scope_note">Schritte: 1. Unterkonstruktion; 2. Verstärkungen; 3. Beplankung Seite A; 4. Installationen; 5. Beplankung Seite B; 6. Brandschutzabschottung.</td>
<td class="pbs-lang-col" data-lang="en" data-field="label">Single-stud drywall partition</td>
<td class="pbs-lang-col" data-lang="en" data-field="definition">Non-load-bearing interior partition on one row of metal studs, boarded on both sides with services in the cavity.</td>
<td class="pbs-lang-col" data-lang="en" data-field="scope_note">Steps: 1. Frame; 2. Reinforcement; 3. Board side A; 4. Services; 5. Board side B; 6. Firestop.</td>
<td class="pbs-lang-col" data-lang="fr" data-field="label">Cloison à simple ossature en construction sèche</td>
<td class="pbs-lang-col" data-lang="fr" data-field="definition">Cloison intérieure non porteuse sur une rangée de montants métalliques, plaques des deux côtés, installations dans le vide.</td>
<td class="pbs-lang-col" data-lang="fr" data-field="scope_note">Étapes: 1. Ossature; 2. Renforts; 3. Plaquage côté A; 4. Installations; 5. Plaquage côté B; 6. Calfeutrement coupe-feu.</td>
<td class="pbs-lang-col" data-lang="it" data-field="label">Parete a montanti singoli in costruzione a secco</td>
<td class="pbs-lang-col" data-lang="it" data-field="definition">Parete interna non portante su una fila di montanti metallici, lastre su entrambi i lati, impianti nel vano.</td>
<td class="pbs-lang-col" data-lang="it" data-field="scope_note">Fasi: 1. Sottostruttura; 2. Rinforzi; 3. Lastre lato A; 4. Impianti; 5. Lastre lato B; 6. Sigillatura antincendio.</td>
</tr>
<tr>
<td>METHOD-EXTERIOR-PAINT-COATING</td>
<td></td>
<td class="pbs-lang-col" data-lang="de" data-field="label">Aussenanstrich</td>
<td class="pbs-lang-col" data-lang="de" data-field="definition">Schützender Anstrich oder Beschichtung auf Putz, Beton oder Mauerwerk.</td>
<td class="pbs-lang-col" data-lang="de" data-field="scope_note">Schritte: 1. Untergrund vorbereiten; 2. Beschichten.</td>
<td class="pbs-lang-col" data-lang="en" data-field="label">Exterior paint or coating</td>
<td class="pbs-lang-col" data-lang="en" data-field="definition">Protective paint or coating system applied on render, concrete, or masonry.</td>
<td class="pbs-lang-col" data-lang="en" data-field="scope_note">Steps: 1. Prepare surface; 2. Apply coats.</td>
<td class="pbs-lang-col" data-lang="fr" data-field="label">Peinture ou revêtement extérieur</td>
<td class="pbs-lang-col" data-lang="fr" data-field="definition">Système de peinture ou de revêtement protecteur appliqué sur enduit, béton ou maçonnerie.</td>
<td class="pbs-lang-col" data-lang="fr" data-field="scope_note">Étapes: 1. Préparer le support; 2. Application des couches.</td>
<td class="pbs-lang-col" data-lang="it" data-field="label">Verniciatura o rivestimento esterno</td>
<td class="pbs-lang-col" data-lang="it" data-field="definition">Sistema di verniciatura o rivestimento protettivo applicato su intonaco, calcestruzzo o muratura.</td>
<td class="pbs-lang-col" data-lang="it" data-field="scope_note">Fasi: 1. Preparare il supporto; 2. Applicazione degli strati.</td>
</tr>
<tr>
<td>METHOD-FACADE-GLAZING-UNIT</td>
<td></td>
<td class="pbs-lang-col" data-lang="de" data-field="label">Fassadenverglasungselement</td>
<td class="pbs-lang-col" data-lang="de" data-field="definition">Grosses festes oder öffenbares Verglasungselement in einer Fassadenöffnung oder zwischen Tragwerksteilen.</td>
<td class="pbs-lang-col" data-lang="de" data-field="scope_note">Schritte: 1. Öffnungskontrolle; 2. Rahmen befestigen; 3. Anschluss abdichten; 4. Verglasung und Flügel; 5. Fensterbank und Abschluss.</td>
<td class="pbs-lang-col" data-lang="en" data-field="label">Facade glazing unit</td>
<td class="pbs-lang-col" data-lang="en" data-field="definition">Large fixed or opening glazing unit set into a facade opening or between structural members.</td>
<td class="pbs-lang-col" data-lang="en" data-field="scope_note">Steps: 1. Opening check; 2. Fix frame; 3. Seal connection; 4. Glazing and sashes; 5. Sill and finishing.</td>
<td class="pbs-lang-col" data-lang="fr" data-field="label">Élément de vitrage de façade</td>
<td class="pbs-lang-col" data-lang="fr" data-field="definition">Grand élément de vitrage fixe ou ouvrant posé dans une ouverture de façade ou entre éléments porteurs.</td>
<td class="pbs-lang-col" data-lang="fr" data-field="scope_note">Étapes: 1. Contrôle de l&#x27;ouverture; 2. Fixation du cadre; 3. Étanchéité du raccordement; 4. Vitrage et vantaux; 5. Appui et finition.</td>
<td class="pbs-lang-col" data-lang="it" data-field="label">Elemento di vetrazione di facciata</td>
<td class="pbs-lang-col" data-lang="it" data-field="definition">Grande elemento di vetrazione fisso o apribile posato in un&#x27;apertura di facciata o tra elementi strutturali.</td>
<td class="pbs-lang-col" data-lang="it" data-field="scope_note">Fasi: 1. Controllo dell&#x27;apertura; 2. Fissaggio del telaio; 3. Sigillatura del collegamento; 4. Vetrazione e ante; 5. Davanzale e finitura.</td>
</tr>
<tr>
<td>METHOD-FIBRE-CEMENT-VENTILATED-FACADE</td>
<td></td>
<td class="pbs-lang-col" data-lang="de" data-field="label">Hinterlüftete Faserzementfassade</td>
<td class="pbs-lang-col" data-lang="de" data-field="definition">Faserzementplatten oder -schiefer auf hinterlüfteter Unterkonstruktion über Dämmung.</td>
<td class="pbs-lang-col" data-lang="de" data-field="scope_note">Schritte: 1. Wandhalter; 2. Dämmung; 3. Winddichtung und Tragprofile; 4. Bekleidung; 5. Abschlüsse und Bleche.</td>
<td class="pbs-lang-col" data-lang="en" data-field="label">Ventilated fibre-cement facade</td>
<td class="pbs-lang-col" data-lang="en" data-field="definition">Fibre-cement boards or slates fixed to a ventilated subframe over insulation.</td>
<td class="pbs-lang-col" data-lang="en" data-field="scope_note">Steps: 1. Brackets; 2. Insulation; 3. Wind barrier and rails; 4. Cladding; 5. Closures and flashings.</td>
<td class="pbs-lang-col" data-lang="fr" data-field="label">Façade ventilée en fibro-ciment</td>
<td class="pbs-lang-col" data-lang="fr" data-field="definition">Panneaux ou ardoises en fibro-ciment fixés sur sous-construction ventilée sur isolation.</td>
<td class="pbs-lang-col" data-lang="fr" data-field="scope_note">Étapes: 1. Consoles; 2. Isolation; 3. Pare-vent et profilés porteurs; 4. Bardage; 5. Habillages et tôles.</td>
<td class="pbs-lang-col" data-lang="it" data-field="label">Facciata ventilata in fibrocemento</td>
<td class="pbs-lang-col" data-lang="it" data-field="definition">Pannelli o lastre in fibrocemento fissati su sottostruttura ventilata sopra isolamento.</td>
<td class="pbs-lang-col" data-lang="it" data-field="scope_note">Fasi: 1. Supporti a parete; 2. Isolamento; 3. Barriera al vento e profili portanti; 4. Rivestimento; 5. Chiusure e lamierini.</td>
</tr>
<tr>
<td>METHOD-FLAT-ROOF-BITUMEN</td>
<td></td>
<td class="pbs-lang-col" data-lang="de" data-field="label">Bitumen-Flachdach</td>
<td class="pbs-lang-col" data-lang="de" data-field="definition">Warmdach mit Dampfbremse, Gefälledämmung und zweilagiger geflämmter Bitumenabdichtung.</td>
<td class="pbs-lang-col" data-lang="de" data-field="scope_note">Schritte: 1. Dampfbremse; 2. Gefälledämmung; 3. Bitumenabdichtung; 4. Abläufe und Notüberläufe; 5. Dichtheitsprüfung; 6. Schutzschicht.</td>
<td class="pbs-lang-col" data-lang="en" data-field="label">Bitumen flat roof</td>
<td class="pbs-lang-col" data-lang="en" data-field="definition">Warm flat roof with vapour control, tapered insulation, and two layers of torch-applied bitumen membrane.</td>
<td class="pbs-lang-col" data-lang="en" data-field="scope_note">Steps: 1. Vapour control layer; 2. Insulation to falls; 3. Bitumen membrane; 4. Outlets and overflows; 5. Watertightness test; 6. Protection layer.</td>
<td class="pbs-lang-col" data-lang="fr" data-field="label">Toiture plate bitume</td>
<td class="pbs-lang-col" data-lang="fr" data-field="definition">Toiture chaude avec frein vapeur, isolation en pente et étanchéité bitume bicouche soudée à la flamme.</td>
<td class="pbs-lang-col" data-lang="fr" data-field="scope_note">Étapes: 1. Frein vapeur; 2. Isolation en pente; 3. Étanchéité bitume; 4. Évacuations et trop-pleins; 5. Essai d&#x27;étanchéité; 6. Couche de protection.</td>
<td class="pbs-lang-col" data-lang="it" data-field="label">Tetto piano bituminoso</td>
<td class="pbs-lang-col" data-lang="it" data-field="definition">Tetto caldo con freno al vapore, isolamento in pendenza e impermeabilizzazione bituminosa a due strati saldata a fiamma.</td>
<td class="pbs-lang-col" data-lang="it" data-field="scope_note">Fasi: 1. Freno al vapore; 2. Isolamento in pendenza; 3. Impermeabilizzazione bituminosa; 4. Scarichi e sfioratori; 5. Prova di tenuta; 6. Strato di protezione.</td>
</tr>
<tr>
<td>METHOD-FLAT-ROOF-DOME</td>
<td></td>
<td class="pbs-lang-col" data-lang="de" data-field="label">Lichtkuppel</td>
<td class="pbs-lang-col" data-lang="de" data-field="definition">Acryl- oder Polycarbonatkuppel auf Aufsatzkranz, an die Flachdachabdichtung angeschlossen.</td>
<td class="pbs-lang-col" data-lang="de" data-field="scope_note">Schritte: 1. Aufsatzkranz; 2. An Dachabdichtung anschliessen; 3. Kuppel aufsetzen.</td>
<td class="pbs-lang-col" data-lang="en" data-field="label">Flat-roof dome</td>
<td class="pbs-lang-col" data-lang="en" data-field="definition">Acrylic or polycarbonate dome on an upstand sealed into the flat roof waterproofing.</td>
<td class="pbs-lang-col" data-lang="en" data-field="scope_note">Steps: 1. Upstand; 2. Seal to roof waterproofing; 3. Fit dome.</td>
<td class="pbs-lang-col" data-lang="fr" data-field="label">Coupole</td>
<td class="pbs-lang-col" data-lang="fr" data-field="definition">Coupole acrylique ou polycarbonate sur costière raccordée à l&#x27;étanchéité de toiture plate.</td>
<td class="pbs-lang-col" data-lang="fr" data-field="scope_note">Étapes: 1. Costière; 2. Raccordement à l&#x27;étanchéité de toiture; 3. Pose de la coupole.</td>
<td class="pbs-lang-col" data-lang="it" data-field="label">Cupola</td>
<td class="pbs-lang-col" data-lang="it" data-field="definition">Cupola in acrilico o policarbonato su rialzo collegato all&#x27;impermeabilizzazione del tetto piano.</td>
<td class="pbs-lang-col" data-lang="it" data-field="scope_note">Fasi: 1. Rialzo; 2. Collegamento all&#x27;impermeabilizzazione del tetto; 3. Posa della cupola.</td>
</tr>
<tr>
<td>METHOD-FLAT-ROOF-LIQUID</td>
<td></td>
<td class="pbs-lang-col" data-lang="de" data-field="label">Flüssigkunststoff-Flachdach</td>
<td class="pbs-lang-col" data-lang="de" data-field="definition">Flachdach mit armierter Flüssigabdichtung, nahtlos an Details.</td>
<td class="pbs-lang-col" data-lang="de" data-field="scope_note">Schritte: 1. Dampfbremse; 2. Gefälledämmung; 3. Flüssigabdichtung; 4. Abläufe und Notüberläufe; 5. Dichtheitsprüfung; 6. Schutzschicht.</td>
<td class="pbs-lang-col" data-lang="en" data-field="label">Liquid-applied flat roof</td>
<td class="pbs-lang-col" data-lang="en" data-field="definition">Flat roof waterproofed with a reinforced liquid-applied membrane, seamless at details.</td>
<td class="pbs-lang-col" data-lang="en" data-field="scope_note">Steps: 1. Vapour control layer; 2. Insulation to falls; 3. Liquid membrane; 4. Outlets and overflows; 5. Watertightness test; 6. Protection layer.</td>
<td class="pbs-lang-col" data-lang="fr" data-field="label">Toiture plate à étanchéité liquide</td>
<td class="pbs-lang-col" data-lang="fr" data-field="definition">Toiture plate étanchée avec membrane liquide armée, sans joints aux détails.</td>
<td class="pbs-lang-col" data-lang="fr" data-field="scope_note">Étapes: 1. Frein vapeur; 2. Isolation en pente; 3. Étanchéité liquide; 4. Évacuations et trop-pleins; 5. Essai d&#x27;étanchéité; 6. Couche de protection.</td>
<td class="pbs-lang-col" data-lang="it" data-field="label">Tetto piano a impermeabilizzazione liquida</td>
<td class="pbs-lang-col" data-lang="it" data-field="definition">Tetto piano impermeabilizzato con membrana liquida armata, senza giunti ai dettagli.</td>
<td class="pbs-lang-col" data-lang="it" data-field="scope_note">Fasi: 1. Freno al vapore; 2. Isolamento in pendenza; 3. Impermeabilizzazione liquida; 4. Scarichi e sfioratori; 5. Prova di tenuta; 6. Strato di protezione.</td>
</tr>
<tr>
<td>METHOD-FLAT-ROOF-SINGLE-PLY</td>
<td></td>
<td class="pbs-lang-col" data-lang="de" data-field="label">Kunststoffbahnen-Flachdach</td>
<td class="pbs-lang-col" data-lang="de" data-field="definition">Warmdach mit einlagiger Kunststoffbahn, mechanisch befestigt oder aufliegend, Nähte heissluftverschweisst.</td>
<td class="pbs-lang-col" data-lang="de" data-field="scope_note">Schritte: 1. Dampfbremse; 2. Gefälledämmung; 3. Kunststoffbahn; 4. Abläufe und Notüberläufe; 5. Dichtheitsprüfung; 6. Schutzschicht.</td>
<td class="pbs-lang-col" data-lang="en" data-field="label">Single-ply membrane flat roof</td>
<td class="pbs-lang-col" data-lang="en" data-field="definition">Warm flat roof with a single-ply synthetic membrane, mechanically fixed or ballasted, seams hot-air welded.</td>
<td class="pbs-lang-col" data-lang="en" data-field="scope_note">Steps: 1. Vapour control layer; 2. Insulation to falls; 3. Synthetic membrane; 4. Outlets and overflows; 5. Watertightness test; 6. Protection layer.</td>
<td class="pbs-lang-col" data-lang="fr" data-field="label">Toiture plate à membrane monocouche</td>
<td class="pbs-lang-col" data-lang="fr" data-field="definition">Toiture chaude avec membrane synthétique monocouche, fixée mécaniquement ou lestée, joints soudés à l&#x27;air chaud.</td>
<td class="pbs-lang-col" data-lang="fr" data-field="scope_note">Étapes: 1. Frein vapeur; 2. Isolation en pente; 3. Membrane synthétique; 4. Évacuations et trop-pleins; 5. Essai d&#x27;étanchéité; 6. Couche de protection.</td>
<td class="pbs-lang-col" data-lang="it" data-field="label">Tetto piano a membrana monostrato</td>
<td class="pbs-lang-col" data-lang="it" data-field="definition">Tetto caldo con membrana sintetica monostrato, fissata meccanicamente o zavorrata, giunti saldati ad aria calda.</td>
<td class="pbs-lang-col" data-lang="it" data-field="scope_note">Fasi: 1. Freno al vapore; 2. Isolamento in pendenza; 3. Membrana sintetica; 4. Scarichi e sfioratori; 5. Prova di tenuta; 6. Strato di protezione.</td>
</tr>
<tr>
<td>METHOD-FLOATING-SCREED</td>
<td></td>
<td class="pbs-lang-col" data-lang="de" data-field="label">Schwimmender Unterlagsboden</td>
<td class="pbs-lang-col" data-lang="de" data-field="definition">Unterlagsboden auf Wärme- und Trittschalldämmung, durch Randstreifen von den Wänden getrennt.</td>
<td class="pbs-lang-col" data-lang="de" data-field="scope_note">Schritte: 1. Dämmung und Randstreifen; 2. Unterlagsboden einbringen; 3. Austrocknen.</td>
<td class="pbs-lang-col" data-lang="en" data-field="label">Floating screed</td>
<td class="pbs-lang-col" data-lang="en" data-field="definition">Screed laid on thermal and impact sound insulation, separated from walls by edge strips.</td>
<td class="pbs-lang-col" data-lang="en" data-field="scope_note">Steps: 1. Insulation and edge strips; 2. Place screed; 3. Dry out.</td>
<td class="pbs-lang-col" data-lang="fr" data-field="label">Chape flottante</td>
<td class="pbs-lang-col" data-lang="fr" data-field="definition">Chape sur isolation thermique et phonique, désolidarisée des murs par bandes périphériques.</td>
<td class="pbs-lang-col" data-lang="fr" data-field="scope_note">Étapes: 1. Isolation et bandes périphériques; 2. Mise en place de la chape; 3. Séchage.</td>
<td class="pbs-lang-col" data-lang="it" data-field="label">Massetto galleggiante</td>
<td class="pbs-lang-col" data-lang="it" data-field="definition">Massetto su isolamento termico e al calpestio, separato dalle pareti con fasce perimetrali.</td>
<td class="pbs-lang-col" data-lang="it" data-field="scope_note">Fasi: 1. Isolamento e fasce perimetrali; 2. Getto del massetto; 3. Essiccazione.</td>
</tr>
<tr>
<td>METHOD-FOLDING-GATE</td>
<td></td>
<td class="pbs-lang-col" data-lang="de" data-field="label">Falttor</td>
<td class="pbs-lang-col" data-lang="de" data-field="definition">Tor aus gelenkig verbundenen Flügeln, die entlang einer Laufschiene zur Seite falten.</td>
<td class="pbs-lang-col" data-lang="de" data-field="scope_note">Schritte: 1. Öffnungskontrolle; 2. Führungen und Antrieb; 3. Torflügel; 4. Inbetriebnahme.</td>
<td class="pbs-lang-col" data-lang="en" data-field="label">Folding gate</td>
<td class="pbs-lang-col" data-lang="en" data-field="definition">Gate of hinged leaves folding to the side along a top track.</td>
<td class="pbs-lang-col" data-lang="en" data-field="scope_note">Steps: 1. Opening check; 2. Guides and drive; 3. Leaves; 4. Commissioning.</td>
<td class="pbs-lang-col" data-lang="fr" data-field="label">Porte pliante</td>
<td class="pbs-lang-col" data-lang="fr" data-field="definition">Porte à vantaux articulés se pliant latéralement le long d&#x27;un rail haut.</td>
<td class="pbs-lang-col" data-lang="fr" data-field="scope_note">Étapes: 1. Contrôle de l&#x27;ouverture; 2. Guidages et motorisation; 3. Vantaux; 4. Mise en service.</td>
<td class="pbs-lang-col" data-lang="it" data-field="label">Portone a libro</td>
<td class="pbs-lang-col" data-lang="it" data-field="definition">Portone a ante articolate che si ripiegano lateralmente lungo una guida superiore.</td>
<td class="pbs-lang-col" data-lang="it" data-field="scope_note">Fasi: 1. Controllo dell&#x27;apertura; 2. Guide e motore; 3. Ante; 4. Messa in servizio.</td>
</tr>
<tr>
<td>METHOD-FOUNDATION-DRAINAGE</td>
<td></td>
<td class="pbs-lang-col" data-lang="de" data-field="label">Sickerleitung und Schutzschicht</td>
<td class="pbs-lang-col" data-lang="de" data-field="definition">Sickerleitung, Filterschicht und Schutzplatten, die Wasser von den Untergeschosswänden fernhalten.</td>
<td class="pbs-lang-col" data-lang="de" data-field="scope_note">Schritte: 1. Sickerleitung verlegen; 2. Schutz und Filter; 3. Hinterfüllung.</td>
<td class="pbs-lang-col" data-lang="en" data-field="label">Foundation drainage and protection</td>
<td class="pbs-lang-col" data-lang="en" data-field="definition">Perimeter drain, filter layer, and protection boards that keep water away from the basement walls.</td>
<td class="pbs-lang-col" data-lang="en" data-field="scope_note">Steps: 1. Lay drain; 2. Protection and filter; 3. Backfill.</td>
<td class="pbs-lang-col" data-lang="fr" data-field="label">Drainage de fondation et couche de protection</td>
<td class="pbs-lang-col" data-lang="fr" data-field="definition">Drain périphérique, couche filtrante et panneaux de protection éloignant l&#x27;eau des murs de sous-sol.</td>
<td class="pbs-lang-col" data-lang="fr" data-field="scope_note">Étapes: 1. Pose du drain; 2. Protection et filtre; 3. Remblayage.</td>
<td class="pbs-lang-col" data-lang="it" data-field="label">Drenaggio di fondazione e strato di protezione</td>
<td class="pbs-lang-col" data-lang="it" data-field="definition">Dreno perimetrale, strato filtrante e pannelli di protezione che tengono l&#x27;acqua lontana dalle pareti di cantina.</td>
<td class="pbs-lang-col" data-lang="it" data-field="scope_note">Fasi: 1. Posa del dreno; 2. Protezione e filtro; 3. Rinterro.</td>
</tr>
<tr>
<td>METHOD-GLASS-DOOR-AUTOMATIC</td>
<td></td>
<td class="pbs-lang-col" data-lang="de" data-field="label">Automatische Glasschiebetür</td>
<td class="pbs-lang-col" data-lang="de" data-field="definition">Schiebe-, Dreh- oder Karusselltür aus Glas mit Antrieb und Sicherheitssensorik.</td>
<td class="pbs-lang-col" data-lang="de" data-field="scope_note">Schritte: 1. Öffnungskontrolle; 2. Rahmen und Antrieb setzen; 3. Anschluss abdichten; 4. Flügel einhängen; 5. Inbetriebnahme.</td>
<td class="pbs-lang-col" data-lang="en" data-field="label">Automatic glazed door</td>
<td class="pbs-lang-col" data-lang="en" data-field="definition">Sliding, swing, or revolving glazed door with powered drive and safety sensors.</td>
<td class="pbs-lang-col" data-lang="en" data-field="scope_note">Steps: 1. Opening check; 2. Set frame and drive; 3. Seal connection; 4. Hang leaves; 5. Commissioning.</td>
<td class="pbs-lang-col" data-lang="fr" data-field="label">Porte vitrée automatique</td>
<td class="pbs-lang-col" data-lang="fr" data-field="definition">Porte vitrée coulissante, battante ou tournante avec motorisation et capteurs de sécurité.</td>
<td class="pbs-lang-col" data-lang="fr" data-field="scope_note">Étapes: 1. Contrôle de l&#x27;ouverture; 2. Pose du cadre et de la motorisation; 3. Étanchéité du raccordement; 4. Pose des vantaux; 5. Mise en service.</td>
<td class="pbs-lang-col" data-lang="it" data-field="label">Porta vetrata automatica</td>
<td class="pbs-lang-col" data-lang="it" data-field="definition">Porta vetrata scorrevole, a battente o girevole con motore e sensori di sicurezza.</td>
<td class="pbs-lang-col" data-lang="it" data-field="scope_note">Fasi: 1. Controllo dell&#x27;apertura; 2. Posa del telaio e del motore; 3. Sigillatura del collegamento; 4. Montaggio delle ante; 5. Messa in servizio.</td>
</tr>
<tr>
<td>METHOD-GLASS-DOOR-FRAMED</td>
<td></td>
<td class="pbs-lang-col" data-lang="de" data-field="label">Gerahmte Glastür</td>
<td class="pbs-lang-col" data-lang="de" data-field="definition">Tür mit verglastem Flügel in Metall- oder Holzrahmen.</td>
<td class="pbs-lang-col" data-lang="de" data-field="scope_note">Schritte: 1. Öffnungskontrolle; 2. Zarge setzen; 3. Anschluss abdichten; 4. Türblatt einhängen und beschlagen; 5. Funktionsprüfung.</td>
<td class="pbs-lang-col" data-lang="en" data-field="label">Framed glazed door</td>
<td class="pbs-lang-col" data-lang="en" data-field="definition">Door with glazed leaf in a metal or wood frame.</td>
<td class="pbs-lang-col" data-lang="en" data-field="scope_note">Steps: 1. Opening check; 2. Set frame; 3. Seal connection; 4. Hang leaf and fit hardware; 5. Function test.</td>
<td class="pbs-lang-col" data-lang="fr" data-field="label">Porte vitrée à cadre</td>
<td class="pbs-lang-col" data-lang="fr" data-field="definition">Porte à vantail vitré dans un cadre métal ou bois.</td>
<td class="pbs-lang-col" data-lang="fr" data-field="scope_note">Étapes: 1. Contrôle de l&#x27;ouverture; 2. Pose de l&#x27;huisserie; 3. Étanchéité du raccordement; 4. Pose du vantail et de la quincaillerie; 5. Essai de fonctionnement.</td>
<td class="pbs-lang-col" data-lang="it" data-field="label">Porta vetrata a telaio</td>
<td class="pbs-lang-col" data-lang="it" data-field="definition">Porta con anta vetrata in telaio metallo o legno.</td>
<td class="pbs-lang-col" data-lang="it" data-field="scope_note">Fasi: 1. Controllo dell&#x27;apertura; 2. Posa del telaio; 3. Sigillatura del collegamento; 4. Montaggio dell&#x27;anta e della ferramenta; 5. Prova di funzionamento.</td>
</tr>
<tr>
<td>METHOD-GLASS-DOOR-FRAMELESS</td>
<td></td>
<td class="pbs-lang-col" data-lang="de" data-field="label">Ganzglastür</td>
<td class="pbs-lang-col" data-lang="de" data-field="definition">Einscheibensicherheitsglas-Flügel mit Eckbeschlägen, Drehlagern oder Laufschiene, ohne Rahmen.</td>
<td class="pbs-lang-col" data-lang="de" data-field="scope_note">Schritte: 1. Öffnungskontrolle; 2. Bodentürschliesser und Oberlager; 3. Türblatt einhängen und beschlagen; 4. Funktionsprüfung.</td>
<td class="pbs-lang-col" data-lang="en" data-field="label">Frameless glass door</td>
<td class="pbs-lang-col" data-lang="en" data-field="definition">Toughened glass leaf on patch fittings, pivots, or a top track, without a frame.</td>
<td class="pbs-lang-col" data-lang="en" data-field="scope_note">Steps: 1. Opening check; 2. Floor spring and top fittings; 3. Hang leaf and fit hardware; 4. Function test.</td>
<td class="pbs-lang-col" data-lang="fr" data-field="label">Porte tout verre</td>
<td class="pbs-lang-col" data-lang="fr" data-field="definition">Vantail en verre trempé sur ferrures d&#x27;angle, pivots ou rail haut, sans cadre.</td>
<td class="pbs-lang-col" data-lang="fr" data-field="scope_note">Étapes: 1. Contrôle de l&#x27;ouverture; 2. Ferme-porte encastré et ferrures hautes; 3. Pose du vantail et de la quincaillerie; 4. Essai de fonctionnement.</td>
<td class="pbs-lang-col" data-lang="it" data-field="label">Porta tutto vetro</td>
<td class="pbs-lang-col" data-lang="it" data-field="definition">Anta in vetro temperato su ferramenta d&#x27;angolo, perni o guida superiore, senza telaio.</td>
<td class="pbs-lang-col" data-lang="it" data-field="scope_note">Fasi: 1. Controllo dell&#x27;apertura; 2. Chiudiporta a pavimento e supporti superiori; 3. Montaggio dell&#x27;anta e della ferramenta; 4. Prova di funzionamento.</td>
</tr>
<tr>
<td>METHOD-GLASS-RAILING-FRAMED</td>
<td></td>
<td class="pbs-lang-col" data-lang="de" data-field="label">Gerahmtes Glasgeländer</td>
<td class="pbs-lang-col" data-lang="de" data-field="definition">Verbundsicherheitsglas in Rahmen oder Klemmprofil, mit Handlauf.</td>
<td class="pbs-lang-col" data-lang="de" data-field="scope_note">Schritte: 1. Pfosten und Befestigung; 2. Verglasung und Handlauf; 3. Höhen- und Öffnungskontrolle.</td>
<td class="pbs-lang-col" data-lang="en" data-field="label">Framed glass railing</td>
<td class="pbs-lang-col" data-lang="en" data-field="definition">Laminated safety glass panels held in a frame or base clamp profile, with handrail.</td>
<td class="pbs-lang-col" data-lang="en" data-field="scope_note">Steps: 1. Posts and fixings; 2. Glazing and handrail; 3. Height and opening check.</td>
<td class="pbs-lang-col" data-lang="fr" data-field="label">Garde-corps en verre encadré</td>
<td class="pbs-lang-col" data-lang="fr" data-field="definition">Verre de sécurité feuilleté tenu dans un cadre ou un profilé de serrage, avec main courante.</td>
<td class="pbs-lang-col" data-lang="fr" data-field="scope_note">Étapes: 1. Montants et fixations; 2. Vitrage et main courante; 3. Contrôle de hauteur et d&#x27;ouverture.</td>
<td class="pbs-lang-col" data-lang="it" data-field="label">Parapetto in vetro incorniciato</td>
<td class="pbs-lang-col" data-lang="it" data-field="definition">Vetro di sicurezza stratificato trattenuto in telaio o profilo a morsetto, con corrimano.</td>
<td class="pbs-lang-col" data-lang="it" data-field="scope_note">Fasi: 1. Montanti e fissaggi; 2. Vetratura e corrimano; 3. Controllo di altezza e aperture.</td>
</tr>
<tr>
<td>METHOD-GLASS-RAILING-POINT-FIXED</td>
<td></td>
<td class="pbs-lang-col" data-lang="de" data-field="label">Punktgehaltenes Glasgeländer</td>
<td class="pbs-lang-col" data-lang="de" data-field="definition">Tragendes Verbundsicherheitsglas, mit Punkthaltern am Deckenrand befestigt, ohne Pfosten.</td>
<td class="pbs-lang-col" data-lang="de" data-field="scope_note">Schritte: 1. Punkthalter; 2. Glas montieren; 3. Höhen- und Öffnungskontrolle.</td>
<td class="pbs-lang-col" data-lang="en" data-field="label">Point-fixed glass railing</td>
<td class="pbs-lang-col" data-lang="en" data-field="definition">Structural laminated glass panels fixed by point fittings to the slab edge, without posts.</td>
<td class="pbs-lang-col" data-lang="en" data-field="scope_note">Steps: 1. Point fittings; 2. Hang glass; 3. Height and opening check.</td>
<td class="pbs-lang-col" data-lang="fr" data-field="label">Garde-corps en verre à points</td>
<td class="pbs-lang-col" data-lang="fr" data-field="definition">Verre de sécurité feuilleté porteur fixé par points au bord de dalle, sans montants.</td>
<td class="pbs-lang-col" data-lang="fr" data-field="scope_note">Étapes: 1. Fixations ponctuelles; 2. Monter le verre; 3. Contrôle de hauteur et d&#x27;ouverture.</td>
<td class="pbs-lang-col" data-lang="it" data-field="label">Parapetto in vetro a punti</td>
<td class="pbs-lang-col" data-lang="it" data-field="definition">Vetro di sicurezza stratificato portante fissato a punti sul bordo di soletta, senza montanti.</td>
<td class="pbs-lang-col" data-lang="it" data-field="scope_note">Fasi: 1. Supporti a punto; 2. Montare il vetro; 3. Controllo di altezza e aperture.</td>
</tr>
<tr>
<td>METHOD-GREEN-ROOF-EXTENSIVE</td>
<td></td>
<td class="pbs-lang-col" data-lang="de" data-field="label">Extensive Dachbegrünung</td>
<td class="pbs-lang-col" data-lang="de" data-field="definition">Flachdach mit wurzelfester Abdichtung, dünner Substratschicht und pflegearmer Bepflanzung.</td>
<td class="pbs-lang-col" data-lang="de" data-field="scope_note">Schritte: 1. Dampfbremse; 2. Gefälledämmung; 3. Wurzelfeste Abdichtung; 4. Abläufe und Notüberläufe; 5. Dichtheitsprüfung; 6. Drän- und Filterschicht; 7. Substrat und Bepflanzung.</td>
<td class="pbs-lang-col" data-lang="en" data-field="label">Extensive green roof</td>
<td class="pbs-lang-col" data-lang="en" data-field="definition">Flat roof with root-resistant waterproofing, thin substrate layer, and low-maintenance planting.</td>
<td class="pbs-lang-col" data-lang="en" data-field="scope_note">Steps: 1. Vapour control layer; 2. Insulation to falls; 3. Root-resistant membrane; 4. Outlets and overflows; 5. Watertightness test; 6. Drainage and filter layers; 7. Substrate and planting.</td>
<td class="pbs-lang-col" data-lang="fr" data-field="label">Toiture végétalisée extensive</td>
<td class="pbs-lang-col" data-lang="fr" data-field="definition">Toiture plate avec étanchéité antiraçines, couche de substrat mince et plantation peu exigeante.</td>
<td class="pbs-lang-col" data-lang="fr" data-field="scope_note">Étapes: 1. Frein vapeur; 2. Isolation en pente; 3. Étanchéité antiraçines; 4. Évacuations et trop-pleins; 5. Essai d&#x27;étanchéité; 6. Couches de drainage et de filtration; 7. Substrat et plantation.</td>
<td class="pbs-lang-col" data-lang="it" data-field="label">Tetto verde estensivo</td>
<td class="pbs-lang-col" data-lang="it" data-field="definition">Tetto piano con impermeabilizzazione antiradice, strato di substrato sottile e vegetazione a bassa manutenzione.</td>
<td class="pbs-lang-col" data-lang="it" data-field="scope_note">Fasi: 1. Freno al vapore; 2. Isolamento in pendenza; 3. Impermeabilizzazione antiradice; 4. Scarichi e sfioratori; 5. Prova di tenuta; 6. Strati di drenaggio e filtrazione; 7. Substrato e vegetazione.</td>
</tr>
<tr>
<td>METHOD-GREEN-ROOF-INTENSIVE</td>
<td></td>
<td class="pbs-lang-col" data-lang="de" data-field="label">Intensive Dachbegrünung</td>
<td class="pbs-lang-col" data-lang="de" data-field="definition">Flachdach mit wurzelfester Abdichtung, tiefem Substrat und gärtnerischer Bepflanzung mit Bewässerung.</td>
<td class="pbs-lang-col" data-lang="de" data-field="scope_note">Schritte: 1. Dampfbremse; 2. Gefälledämmung; 3. Wurzelfeste Abdichtung; 4. Abläufe und Notüberläufe; 5. Dichtheitsprüfung; 6. Drän- und Filterschicht; 7. Substrat und Bepflanzung.</td>
<td class="pbs-lang-col" data-lang="en" data-field="label">Intensive green roof</td>
<td class="pbs-lang-col" data-lang="en" data-field="definition">Flat roof with root-resistant waterproofing, deep substrate, and garden planting with irrigation.</td>
<td class="pbs-lang-col" data-lang="en" data-field="scope_note">Steps: 1. Vapour control layer; 2. Insulation to falls; 3. Root-resistant membrane; 4. Outlets and overflows; 5. Watertightness test; 6. Drainage and filter layers; 7. Substrate and planting.</td>
<td class="pbs-lang-col" data-lang="fr" data-field="label">Toiture végétalisée intensive</td>
<td class="pbs-lang-col" data-lang="fr" data-field="definition">Toiture plate avec étanchéité antiraçines, substrat épais et plantation de jardin avec irrigation.</td>
<td class="pbs-lang-col" data-lang="fr" data-field="scope_note">Étapes: 1. Frein vapeur; 2. Isolation en pente; 3. Étanchéité antiraçines; 4. Évacuations et trop-pleins; 5. Essai d&#x27;étanchéité; 6. Couches de drainage et de filtration; 7. Substrat et plantation.</td>
<td class="pbs-lang-col" data-lang="it" data-field="label">Tetto verde intensivo</td>
<td class="pbs-lang-col" data-lang="it" data-field="definition">Tetto piano con impermeabilizzazione antiradice, substrato profondo e vegetazione da giardino con irrigazione.</td>
<td class="pbs-lang-col" data-lang="it" data-field="scope_note">Fasi: 1. Freno al vapore; 2. Isolamento in pendenza; 3. Impermeabilizzazione antiradice; 4. Scarichi e sfioratori; 5. Prova di tenuta; 6. Strati di drenaggio e filtrazione; 7. Substrato e vegetazione.</td>
</tr>
<tr>
<td>METHOD-GROUND-INJECTION</td>
<td></td>
<td class="pbs-lang-col" data-lang="de" data-field="label">Bodeninjektion</td>
<td class="pbs-lang-col" data-lang="de" data-field="definition">Injektionsgut in den Boden verpresst, um ihn unter oder neben dem Fundament zu verfestigen oder abzudichten.</td>
<td class="pbs-lang-col" data-lang="de" data-field="scope_note">Schritte: 1. Injektionsbohrungen; 2. Verpressen.</td>
<td class="pbs-lang-col" data-lang="en" data-field="label">Ground injection</td>
<td class="pbs-lang-col" data-lang="en" data-field="definition">Grout injected into the ground to strengthen or seal it under or beside the foundation.</td>
<td class="pbs-lang-col" data-lang="en" data-field="scope_note">Steps: 1. Drill injection holes; 2. Inject.</td>
<td class="pbs-lang-col" data-lang="fr" data-field="label">Injection de sol</td>
<td class="pbs-lang-col" data-lang="fr" data-field="definition">Coulis injecté dans le sol pour le consolider ou l&#x27;étancher sous ou à côté de la fondation.</td>
<td class="pbs-lang-col" data-lang="fr" data-field="scope_note">Étapes: 1. Forages d&#x27;injection; 2. Injecter.</td>
<td class="pbs-lang-col" data-lang="it" data-field="label">Iniezione del terreno</td>
<td class="pbs-lang-col" data-lang="it" data-field="definition">Miscela iniettata nel terreno per consolidarlo o impermeabilizzarlo sotto o accanto alla fondazione.</td>
<td class="pbs-lang-col" data-lang="it" data-field="scope_note">Fasi: 1. Fori di iniezione; 2. Iniettare.</td>
</tr>
<tr>
<td>METHOD-GYPSUM-CEILING-DIRECT</td>
<td></td>
<td class="pbs-lang-col" data-lang="de" data-field="label">Direkt befestigte Gipskartondecke</td>
<td class="pbs-lang-col" data-lang="de" data-field="definition">Gipskartonplatten auf Lattung oder Direktabhängern nahe der Rohdecke, ohne Installationshohlraum.</td>
<td class="pbs-lang-col" data-lang="de" data-field="scope_note">Schritte: 1. Lattung; 2. Beplanken und Spachteln.</td>
<td class="pbs-lang-col" data-lang="en" data-field="label">Direct-fixed gypsum board ceiling</td>
<td class="pbs-lang-col" data-lang="en" data-field="definition">Gypsum boards fixed on battens or direct hangers close to the slab, without a service void.</td>
<td class="pbs-lang-col" data-lang="en" data-field="scope_note">Steps: 1. Battens; 2. Board and fill.</td>
<td class="pbs-lang-col" data-lang="fr" data-field="label">Plafond en plaques de plâtre fixé directement</td>
<td class="pbs-lang-col" data-lang="fr" data-field="definition">Plaques de plâtre fixées sur lattage ou suspentes directes près de la dalle brute, sans plénum.</td>
<td class="pbs-lang-col" data-lang="fr" data-field="scope_note">Étapes: 1. Lattage; 2. Pose et enduit.</td>
<td class="pbs-lang-col" data-lang="it" data-field="label">Soffitto in cartongesso fissato direttamente</td>
<td class="pbs-lang-col" data-lang="it" data-field="definition">Lastre di cartongesso fissate su listellatura o pendini diretti vicino alla soletta grezza, senza vano impianti.</td>
<td class="pbs-lang-col" data-lang="it" data-field="scope_note">Fasi: 1. Listellatura; 2. Rivestimento e stuccatura.</td>
</tr>
<tr>
<td>METHOD-GYPSUM-CEILING-SUSPENDED</td>
<td></td>
<td class="pbs-lang-col" data-lang="de" data-field="label">Abgehängte Gipskartondecke</td>
<td class="pbs-lang-col" data-lang="de" data-field="definition">Gipskartonplatten auf abgehängte Metallunterkonstruktion geschraubt, Fugen bewehrt und gespachtelt.</td>
<td class="pbs-lang-col" data-lang="de" data-field="scope_note">Schritte: 1. Abhänger und Unterkonstruktion; 2. Freigabe Hohlraum; 3. Beplanken und Spachteln.</td>
<td class="pbs-lang-col" data-lang="en" data-field="label">Suspended gypsum board ceiling</td>
<td class="pbs-lang-col" data-lang="en" data-field="definition">Gypsum boards screwed to a suspended metal grid, joints taped and filled for a seamless finish.</td>
<td class="pbs-lang-col" data-lang="en" data-field="scope_note">Steps: 1. Hangers and grid; 2. Release of void; 3. Board and fill.</td>
<td class="pbs-lang-col" data-lang="fr" data-field="label">Plafond suspendu en plaques de plâtre</td>
<td class="pbs-lang-col" data-lang="fr" data-field="definition">Plaques de plâtre vissées sur ossature métallique suspendue, joints armés et enduits pour une finition sans joints.</td>
<td class="pbs-lang-col" data-lang="fr" data-field="scope_note">Étapes: 1. Suspentes et ossature; 2. Libération du plénum; 3. Pose et enduit.</td>
<td class="pbs-lang-col" data-lang="it" data-field="label">Controsoffitto in cartongesso</td>
<td class="pbs-lang-col" data-lang="it" data-field="definition">Lastre di cartongesso avvitate su sottostruttura metallica sospesa, giunti armati e stuccati per una finitura continua.</td>
<td class="pbs-lang-col" data-lang="it" data-field="scope_note">Fasi: 1. Pendini e sottostruttura; 2. Liberazione del vano; 3. Rivestimento e stuccatura.</td>
</tr>
<tr>
<td>METHOD-HANDRAIL</td>
<td></td>
<td class="pbs-lang-col" data-lang="de" data-field="label">Handlauf</td>
<td class="pbs-lang-col" data-lang="de" data-field="definition">Wand- oder pfostenmontierter Handlauf an Treppe oder Rampe, ohne absturzsichernde Füllung.</td>
<td class="pbs-lang-col" data-lang="de" data-field="scope_note">Schritte: 1. Halter; 2. Handlauf.</td>
<td class="pbs-lang-col" data-lang="en" data-field="label">Handrail</td>
<td class="pbs-lang-col" data-lang="en" data-field="definition">Wall-mounted or post-mounted handrail along a stair or ramp, without fall-protection infill.</td>
<td class="pbs-lang-col" data-lang="en" data-field="scope_note">Steps: 1. Brackets; 2. Rail.</td>
<td class="pbs-lang-col" data-lang="fr" data-field="label">Main courante</td>
<td class="pbs-lang-col" data-lang="fr" data-field="definition">Main courante murale ou sur montants le long d&#x27;un escalier ou d&#x27;une rampe, sans remplissage antichute.</td>
<td class="pbs-lang-col" data-lang="fr" data-field="scope_note">Étapes: 1. Supports; 2. Main courante.</td>
<td class="pbs-lang-col" data-lang="it" data-field="label">Corrimano</td>
<td class="pbs-lang-col" data-lang="it" data-field="definition">Corrimano a parete o su montanti lungo una scala o rampa, senza riempimento anticaduta.</td>
<td class="pbs-lang-col" data-lang="it" data-field="scope_note">Fasi: 1. Supporti; 2. Corrimano.</td>
</tr>
<tr>
<td>METHOD-HEATED-SCREED</td>
<td></td>
<td class="pbs-lang-col" data-lang="de" data-field="label">Heizunterlagsboden</td>
<td class="pbs-lang-col" data-lang="de" data-field="definition">Schwimmender Unterlagsboden mit eingebetteten Fussbodenheizungsrohren, mit kontrolliertem Aufheizprogramm getrocknet.</td>
<td class="pbs-lang-col" data-lang="de" data-field="scope_note">Schritte: 1. Dämmung und Randstreifen; 2. Heizrohre; 3. Unterlagsboden einbringen; 4. Aufheizprotokoll.</td>
<td class="pbs-lang-col" data-lang="en" data-field="label">Heated screed</td>
<td class="pbs-lang-col" data-lang="en" data-field="definition">Floating screed with embedded underfloor heating pipes, dried out by a controlled heating-up programme.</td>
<td class="pbs-lang-col" data-lang="en" data-field="scope_note">Steps: 1. Insulation and edge strips; 2. Heating pipes; 3. Place screed; 4. Heating-up programme.</td>
<td class="pbs-lang-col" data-lang="fr" data-field="label">Chape chauffante</td>
<td class="pbs-lang-col" data-lang="fr" data-field="definition">Chape flottante avec tubes de chauffage par le sol noyés, séchée par un protocole de mise en chauffe contrôlé.</td>
<td class="pbs-lang-col" data-lang="fr" data-field="scope_note">Étapes: 1. Isolation et bandes périphériques; 2. Tubes de chauffage; 3. Mise en place de la chape; 4. Protocole de mise en chauffe.</td>
<td class="pbs-lang-col" data-lang="it" data-field="label">Massetto riscaldato</td>
<td class="pbs-lang-col" data-lang="it" data-field="definition">Massetto galleggiante con tubi di riscaldamento a pavimento annegati, essiccato con protocollo di riscaldamento controllato.</td>
<td class="pbs-lang-col" data-lang="it" data-field="scope_note">Fasi: 1. Isolamento e fasce perimetrali; 2. Tubi di riscaldamento; 3. Getto del massetto; 4. Protocollo di riscaldamento.</td>
</tr>
<tr>
<td>METHOD-HPL-VENTILATED-FACADE</td>
<td></td>
<td class="pbs-lang-col" data-lang="de" data-field="label">Hinterlüftete HPL-Fassade</td>
<td class="pbs-lang-col" data-lang="de" data-field="definition">HPL- oder Kompaktplatten auf hinterlüfteter Unterkonstruktion über Dämmung.</td>
<td class="pbs-lang-col" data-lang="de" data-field="scope_note">Schritte: 1. Wandhalter; 2. Dämmung; 3. Winddichtung und Tragprofile; 4. Bekleidung; 5. Abschlüsse und Bleche.</td>
<td class="pbs-lang-col" data-lang="en" data-field="label">Ventilated HPL facade</td>
<td class="pbs-lang-col" data-lang="en" data-field="definition">HPL or compact laminate panels fixed to a ventilated subframe over insulation.</td>
<td class="pbs-lang-col" data-lang="en" data-field="scope_note">Steps: 1. Brackets; 2. Insulation; 3. Wind barrier and rails; 4. Cladding; 5. Closures and flashings.</td>
<td class="pbs-lang-col" data-lang="fr" data-field="label">Façade ventilée HPL</td>
<td class="pbs-lang-col" data-lang="fr" data-field="definition">Panneaux HPL ou compact fixés sur sous-construction ventilée sur isolation.</td>
<td class="pbs-lang-col" data-lang="fr" data-field="scope_note">Étapes: 1. Consoles; 2. Isolation; 3. Pare-vent et profilés porteurs; 4. Bardage; 5. Habillages et tôles.</td>
<td class="pbs-lang-col" data-lang="it" data-field="label">Facciata ventilata HPL</td>
<td class="pbs-lang-col" data-lang="it" data-field="definition">Pannelli HPL o compact fissati su sottostruttura ventilata sopra isolamento.</td>
<td class="pbs-lang-col" data-lang="it" data-field="scope_note">Fasi: 1. Supporti a parete; 2. Isolamento; 3. Barriera al vento e profili portanti; 4. Rivestimento; 5. Chiusure e lamierini.</td>
</tr>
<tr>
<td>METHOD-INSITU-BASEMENT-WALL</td>
<td></td>
<td class="pbs-lang-col" data-lang="de" data-field="label">Ortbeton-Untergeschosswand</td>
<td class="pbs-lang-col" data-lang="de" data-field="definition">Erdberührte Stahlbetonwand, in zweiseitiger Schalung auf der Bodenplatte betoniert.</td>
<td class="pbs-lang-col" data-lang="de" data-field="scope_note">Schritte: 1. Einmessen; 2. Bewehrung; 3. Schalung; 4. Betonieren und Nachbehandeln.</td>
<td class="pbs-lang-col" data-lang="en" data-field="label">In-situ basement wall</td>
<td class="pbs-lang-col" data-lang="en" data-field="definition">Reinforced concrete wall against the ground, cast in two-sided formwork on the base slab.</td>
<td class="pbs-lang-col" data-lang="en" data-field="scope_note">Steps: 1. Setting out; 2. Reinforcement; 3. Formwork; 4. Pour and cure.</td>
<td class="pbs-lang-col" data-lang="fr" data-field="label">Mur de sous-sol en béton coulé en place</td>
<td class="pbs-lang-col" data-lang="fr" data-field="definition">Mur en béton armé en contact avec le sol, coulé en coffrage bilatéral sur la dalle de base.</td>
<td class="pbs-lang-col" data-lang="fr" data-field="scope_note">Étapes: 1. Implantation; 2. Armature; 3. Coffrage; 4. Bétonnage et cure.</td>
<td class="pbs-lang-col" data-lang="it" data-field="label">Parete di cantina in calcestruzzo gettato in opera</td>
<td class="pbs-lang-col" data-lang="it" data-field="definition">Parete in calcestruzzo armato a contatto col terreno, gettata in cassero bilaterale sulla soletta di base.</td>
<td class="pbs-lang-col" data-lang="it" data-field="scope_note">Fasi: 1. Tracciamento; 2. Armatura; 3. Cassero; 4. Getto e maturazione.</td>
</tr>
<tr>
<td>METHOD-INSITU-CONCRETE-BEAM</td>
<td></td>
<td class="pbs-lang-col" data-lang="de" data-field="label">Ortbetonunterzug</td>
<td class="pbs-lang-col" data-lang="de" data-field="definition">Stahlbetonunterzug auf gespriesster Schalung betoniert, meist mit der Decke.</td>
<td class="pbs-lang-col" data-lang="de" data-field="scope_note">Schritte: 1. Spriessung und Einmessen; 2. Bewehrung; 3. Schalung; 4. Betonieren, Ausschalen, Nachbehandeln.</td>
<td class="pbs-lang-col" data-lang="en" data-field="label">In-situ concrete beam</td>
<td class="pbs-lang-col" data-lang="en" data-field="definition">Reinforced concrete beam cast on shored formwork, usually with the slab.</td>
<td class="pbs-lang-col" data-lang="en" data-field="scope_note">Steps: 1. Shoring and setting out; 2. Reinforcement; 3. Formwork; 4. Pour, strike, and cure.</td>
<td class="pbs-lang-col" data-lang="fr" data-field="label">Poutre (retombée) en béton coulé sur place</td>
<td class="pbs-lang-col" data-lang="fr" data-field="definition">Poutre en béton armé coulée sur coffrage étayé, généralement avec la dalle.</td>
<td class="pbs-lang-col" data-lang="fr" data-field="scope_note">Étapes: 1. Étaiement et implantation; 2. Armature; 3. Coffrage; 4. Bétonnage, décoffrage et cure.</td>
<td class="pbs-lang-col" data-lang="it" data-field="label">Trave ribassata in calcestruzzo gettato in opera</td>
<td class="pbs-lang-col" data-lang="it" data-field="definition">Trave in cemento armato gettata su cassero puntellato, di regola con la soletta.</td>
<td class="pbs-lang-col" data-lang="it" data-field="scope_note">Fasi: 1. Puntellamento e tracciamento; 2. Armatura; 3. Cassero; 4. Getto, scasseratura e stagionatura.</td>
</tr>
<tr>
<td>METHOD-INSITU-CONCRETE-COLUMN</td>
<td></td>
<td class="pbs-lang-col" data-lang="de" data-field="label">Ortbetonstütze</td>
<td class="pbs-lang-col" data-lang="de" data-field="definition">Stahlbetonstütze vor Ort in Schalung betoniert.</td>
<td class="pbs-lang-col" data-lang="de" data-field="scope_note">Schritte: 1. Einmessen; 2. Bewehrung; 3. Schalung; 4. Betonieren, Ausschalen, Nachbehandeln.</td>
<td class="pbs-lang-col" data-lang="en" data-field="label">In-situ concrete column</td>
<td class="pbs-lang-col" data-lang="en" data-field="definition">Reinforced concrete column cast in formwork on site.</td>
<td class="pbs-lang-col" data-lang="en" data-field="scope_note">Steps: 1. Setting out; 2. Reinforcement; 3. Formwork; 4. Pour, strike, and cure.</td>
<td class="pbs-lang-col" data-lang="fr" data-field="label">Poteau en béton coulé sur place</td>
<td class="pbs-lang-col" data-lang="fr" data-field="definition">Poteau en béton armé coulé en coffrage sur le chantier.</td>
<td class="pbs-lang-col" data-lang="fr" data-field="scope_note">Étapes: 1. Implantation; 2. Armature; 3. Coffrage; 4. Bétonnage, décoffrage et cure.</td>
<td class="pbs-lang-col" data-lang="it" data-field="label">Pilastro in calcestruzzo gettato in opera</td>
<td class="pbs-lang-col" data-lang="it" data-field="definition">Pilastro in cemento armato gettato in cassero in cantiere.</td>
<td class="pbs-lang-col" data-lang="it" data-field="scope_note">Fasi: 1. Tracciamento; 2. Armatura; 3. Cassero; 4. Getto, scasseratura e stagionatura.</td>
</tr>
<tr>
<td>METHOD-INSITU-CONCRETE-PARAPET</td>
<td></td>
<td class="pbs-lang-col" data-lang="de" data-field="label">Ortbetonbrüstung</td>
<td class="pbs-lang-col" data-lang="de" data-field="definition">Stahlbetonaufbordung am Deckenrand als Absturzsicherung betoniert.</td>
<td class="pbs-lang-col" data-lang="de" data-field="scope_note">Schritte: 1. Einmessen; 2. Bewehrung; 3. Schalung; 4. Betonieren, Ausschalen, Nachbehandeln; 5. Höhen- und Öffnungskontrolle.</td>
<td class="pbs-lang-col" data-lang="en" data-field="label">In-situ concrete parapet</td>
<td class="pbs-lang-col" data-lang="en" data-field="definition">Reinforced concrete upstand cast on the slab edge as fall protection.</td>
<td class="pbs-lang-col" data-lang="en" data-field="scope_note">Steps: 1. Setting out; 2. Reinforcement; 3. Formwork; 4. Pour, strike, and cure; 5. Height and opening check.</td>
<td class="pbs-lang-col" data-lang="fr" data-field="label">Garde-corps en béton coulé sur place</td>
<td class="pbs-lang-col" data-lang="fr" data-field="definition">Relevé en béton armé coulé au bord de dalle comme protection antichute.</td>
<td class="pbs-lang-col" data-lang="fr" data-field="scope_note">Étapes: 1. Implantation; 2. Armature; 3. Coffrage; 4. Bétonnage, décoffrage et cure; 5. Contrôle de hauteur et d&#x27;ouverture.</td>
<td class="pbs-lang-col" data-lang="it" data-field="label">Parapetto in calcestruzzo gettato in opera</td>
<td class="pbs-lang-col" data-lang="it" data-field="definition">Rialzo in cemento armato gettato sul bordo di soletta come protezione anticaduta.</td>
<td class="pbs-lang-col" data-lang="it" data-field="scope_note">Fasi: 1. Tracciamento; 2. Armatura; 3. Cassero; 4. Getto, scasseratura e stagionatura; 5. Controllo di altezza e aperture.</td>
</tr>
<tr>
<td>METHOD-INSITU-CONCRETE-SLAB</td>
<td></td>
<td class="pbs-lang-col" data-lang="de" data-field="label">Ortbetondecke</td>
<td class="pbs-lang-col" data-lang="de" data-field="definition">Stahlbetondecke vor Ort auf gespriesster Schalung betoniert.</td>
<td class="pbs-lang-col" data-lang="de" data-field="scope_note">Schritte: 1. Spriessung; 2. Deckenschalung; 3. Bewehrung; 4. Einlagen und Aussparungen; 5. Betonieren und Nachbehandeln; 6. Ausschalen; 7. Brandschutzabschottung.</td>
<td class="pbs-lang-col" data-lang="en" data-field="label">In-situ concrete slab</td>
<td class="pbs-lang-col" data-lang="en" data-field="definition">Reinforced concrete slab cast on shored formwork on site.</td>
<td class="pbs-lang-col" data-lang="en" data-field="scope_note">Steps: 1. Shoring; 2. Deck formwork; 3. Reinforcement; 4. Embeds and openings; 5. Pour and cure; 6. Strike; 7. Firestop.</td>
<td class="pbs-lang-col" data-lang="fr" data-field="label">Dalle en béton coulé en place</td>
<td class="pbs-lang-col" data-lang="fr" data-field="definition">Dalle en béton armé coulée sur site sur coffrage étayé.</td>
<td class="pbs-lang-col" data-lang="fr" data-field="scope_note">Étapes: 1. Étaiement; 2. Coffrage de dalle; 3. Armature; 4. Inserts et réservations; 5. Bétonnage et cure; 6. Décoffrage; 7. Calfeutrement coupe-feu.</td>
<td class="pbs-lang-col" data-lang="it" data-field="label">Soletta in calcestruzzo gettato in opera</td>
<td class="pbs-lang-col" data-lang="it" data-field="definition">Soletta in calcestruzzo armato gettata in cantiere su cassero puntellato.</td>
<td class="pbs-lang-col" data-lang="it" data-field="scope_note">Fasi: 1. Puntellatura; 2. Cassero di soletta; 3. Armatura; 4. Inserti e vani; 5. Getto e maturazione; 6. Scasseratura; 7. Sigillatura antincendio.</td>
</tr>
<tr>
<td>METHOD-INSITU-CONCRETE-STAIR</td>
<td></td>
<td class="pbs-lang-col" data-lang="de" data-field="label">Ortbetontreppe</td>
<td class="pbs-lang-col" data-lang="de" data-field="definition">Stahlbetonlauf vor Ort in Stufenschalung betoniert, oft akustisch getrennt.</td>
<td class="pbs-lang-col" data-lang="de" data-field="scope_note">Schritte: 1. Einmessen; 2. Bewehrung; 3. Schalung; 4. Betonieren, Ausschalen, Nachbehandeln.</td>
<td class="pbs-lang-col" data-lang="en" data-field="label">In-situ concrete stair</td>
<td class="pbs-lang-col" data-lang="en" data-field="definition">Reinforced concrete flight cast in stepped formwork on site, often acoustically separated.</td>
<td class="pbs-lang-col" data-lang="en" data-field="scope_note">Steps: 1. Setting out; 2. Reinforcement; 3. Formwork; 4. Pour, strike, and cure.</td>
<td class="pbs-lang-col" data-lang="fr" data-field="label">Escalier en béton coulé sur place</td>
<td class="pbs-lang-col" data-lang="fr" data-field="definition">Volée en béton armé coulée sur place en coffrage à marches, souvent désolidarisée acoustiquement.</td>
<td class="pbs-lang-col" data-lang="fr" data-field="scope_note">Étapes: 1. Implantation; 2. Armature; 3. Coffrage; 4. Bétonnage, décoffrage et cure.</td>
<td class="pbs-lang-col" data-lang="it" data-field="label">Scala in calcestruzzo gettato in opera</td>
<td class="pbs-lang-col" data-lang="it" data-field="definition">Rampa in cemento armato gettata in opera in cassero a gradini, spesso disgiunta acusticamente.</td>
<td class="pbs-lang-col" data-lang="it" data-field="scope_note">Fasi: 1. Tracciamento; 2. Armatura; 3. Cassero; 4. Getto, scasseratura e stagionatura.</td>
</tr>
<tr>
<td>METHOD-INSITU-CONCRETE-WALL</td>
<td></td>
<td class="pbs-lang-col" data-lang="de" data-field="label">Ortbetonwand</td>
<td class="pbs-lang-col" data-lang="de" data-field="definition">Stahlbetonwand vor Ort in Schalung betoniert, Einlagen und Aussparungen vor dem Betonieren gesetzt.</td>
<td class="pbs-lang-col" data-lang="de" data-field="scope_note">Schritte: 1. Einmessen; 2. Bewehrung; 3. Einlagen und Aussparungen; 4. Schalung; 5. Betonieren; 6. Ausschalen und Nachbehandeln.</td>
<td class="pbs-lang-col" data-lang="en" data-field="label">In-situ concrete wall</td>
<td class="pbs-lang-col" data-lang="en" data-field="definition">Reinforced concrete wall cast in formwork on site, with services and openings set before the pour.</td>
<td class="pbs-lang-col" data-lang="en" data-field="scope_note">Steps: 1. Setting out; 2. Reinforcement; 3. Embeds and openings; 4. Formwork; 5. Pour; 6. Strike and cure.</td>
<td class="pbs-lang-col" data-lang="fr" data-field="label">Mur en béton coulé en place</td>
<td class="pbs-lang-col" data-lang="fr" data-field="definition">Mur en béton armé coulé en coffrage sur chantier, réservations et inserts placés avant le bétonnage.</td>
<td class="pbs-lang-col" data-lang="fr" data-field="scope_note">Étapes: 1. Implantation; 2. Armature; 3. Inserts et réservations; 4. Coffrage; 5. Bétonnage; 6. Décoffrage et cure.</td>
<td class="pbs-lang-col" data-lang="it" data-field="label">Parete in calcestruzzo gettato in opera</td>
<td class="pbs-lang-col" data-lang="it" data-field="definition">Parete in cemento armato gettata in cassero in cantiere, inserti e aperture posizionati prima del getto.</td>
<td class="pbs-lang-col" data-lang="it" data-field="scope_note">Fasi: 1. Tracciamento; 2. Armatura; 3. Inserti e aperture; 4. Cassero; 5. Getto; 6. Scasseratura e stagionatura.</td>
</tr>
<tr>
<td>METHOD-INTERIOR-PAINT</td>
<td></td>
<td class="pbs-lang-col" data-lang="de" data-field="label">Innenanstrich</td>
<td class="pbs-lang-col" data-lang="de" data-field="definition">Anstrichsystem in mehreren Schichten auf gespachteltem und grundiertem Putz oder Platten.</td>
<td class="pbs-lang-col" data-lang="de" data-field="scope_note">Schritte: 1. Untergrundprüfung; 2. Spachteln und Grundieren; 3. Streichen.</td>
<td class="pbs-lang-col" data-lang="en" data-field="label">Interior paint</td>
<td class="pbs-lang-col" data-lang="en" data-field="definition">Paint system applied in coats on filled and primed plaster or board.</td>
<td class="pbs-lang-col" data-lang="en" data-field="scope_note">Steps: 1. Substrate check; 2. Fill and prime; 3. Paint.</td>
<td class="pbs-lang-col" data-lang="fr" data-field="label">Peinture intérieure</td>
<td class="pbs-lang-col" data-lang="fr" data-field="definition">Système de peinture appliqué en couches sur enduit ou plaques enduits et primairisés.</td>
<td class="pbs-lang-col" data-lang="fr" data-field="scope_note">Étapes: 1. Contrôle du support; 2. Enduit et primaire; 3. Peindre.</td>
<td class="pbs-lang-col" data-lang="it" data-field="label">Verniciatura interna</td>
<td class="pbs-lang-col" data-lang="it" data-field="definition">Sistema di verniciatura applicato a strati su intonaco o lastre stuccati e primati.</td>
<td class="pbs-lang-col" data-lang="it" data-field="scope_note">Fasi: 1. Controllo del supporto; 2. Stuccatura e primer; 3. Verniciare.</td>
</tr>
<tr>
<td>METHOD-LAMINATE-FLOOR</td>
<td></td>
<td class="pbs-lang-col" data-lang="de" data-field="label">Laminatboden</td>
<td class="pbs-lang-col" data-lang="de" data-field="definition">Laminatdielen mit Klickverbindung schwimmend auf Unterlage verlegt.</td>
<td class="pbs-lang-col" data-lang="de" data-field="scope_note">Schritte: 1. Untergrundprüfung; 2. Unterlage; 3. Verlegen und Kleben; 4. Sockelleisten und Übergänge.</td>
<td class="pbs-lang-col" data-lang="en" data-field="label">Laminate floor</td>
<td class="pbs-lang-col" data-lang="en" data-field="definition">Click-joined laminate boards laid floating on an underlay.</td>
<td class="pbs-lang-col" data-lang="en" data-field="scope_note">Steps: 1. Substrate check; 2. Underlay; 3. Lay and bond; 4. Skirting and transitions.</td>
<td class="pbs-lang-col" data-lang="fr" data-field="label">Sol stratifié</td>
<td class="pbs-lang-col" data-lang="fr" data-field="definition">Lames stratifiées à emboîtement posées flottantes sur sous-couche.</td>
<td class="pbs-lang-col" data-lang="fr" data-field="scope_note">Étapes: 1. Contrôle du support; 2. Sous-couche; 3. Pose et collage; 4. Plinthes et transitions.</td>
<td class="pbs-lang-col" data-lang="it" data-field="label">Pavimento laminato</td>
<td class="pbs-lang-col" data-lang="it" data-field="definition">Doghe laminate a click posate flottanti su sottofondo.</td>
<td class="pbs-lang-col" data-lang="it" data-field="scope_note">Fasi: 1. Controllo del supporto; 2. Sottofondo; 3. Posa e incollaggio; 4. Zoccolini e raccordi.</td>
</tr>
<tr>
<td>METHOD-LIGHTWEIGHT-CONCRETE-PANEL-WALL</td>
<td></td>
<td class="pbs-lang-col" data-lang="de" data-field="label">Leichtbeton-Elementwand</td>
<td class="pbs-lang-col" data-lang="de" data-field="definition">Wand aus geschosshohen, im Werk gefertigten Leichtbetonelementen, per Kran ins Mörtelbett versetzt und vor Ort verbunden.</td>
<td class="pbs-lang-col" data-lang="de" data-field="scope_note">Schritte: 1. Einmessen; 2. Eingangskontrolle; 3. Elemente versetzen; 4. Fugen; 5. Wandkopfanschluss; 6. Installationen; 7. Brandschutzabschottung.</td>
<td class="pbs-lang-col" data-lang="en" data-field="label">Lightweight concrete panel wall</td>
<td class="pbs-lang-col" data-lang="en" data-field="definition">Wall of storey-height lightweight concrete panels produced in the factory, set by crane on a mortar bed and joined on site.</td>
<td class="pbs-lang-col" data-lang="en" data-field="scope_note">Steps: 1. Setting out; 2. Delivery check; 3. Erect panels; 4. Joints; 5. Wall head connection; 6. Services; 7. Firestop.</td>
<td class="pbs-lang-col" data-lang="fr" data-field="label">Mur en éléments de béton léger</td>
<td class="pbs-lang-col" data-lang="fr" data-field="definition">Mur en éléments de béton léger de hauteur d&#x27;étage fabriqués en usine, posés à la grue sur lit de mortier et joints sur chantier.</td>
<td class="pbs-lang-col" data-lang="fr" data-field="scope_note">Étapes: 1. Implantation; 2. Contrôle à réception; 3. Pose des éléments; 4. Joints; 5. Raccordement en tête de mur; 6. Installations; 7. Calfeutrement coupe-feu.</td>
<td class="pbs-lang-col" data-lang="it" data-field="label">Parete in pannelli di calcestruzzo leggero</td>
<td class="pbs-lang-col" data-lang="it" data-field="definition">Parete in pannelli di calcestruzzo leggero a tutta altezza prodotti in fabbrica, posati a gru sul letto di malta e collegati in cantiere.</td>
<td class="pbs-lang-col" data-lang="it" data-field="scope_note">Fasi: 1. Tracciamento; 2. Controllo in ingresso; 3. Posizionamento elementi; 4. Giunti; 5. Collegamento in testa di parete; 6. Impianti; 7. Sigillatura antincendio.</td>
</tr>
<tr>
<td>METHOD-LIGHTWEIGHT-SLAB</td>
<td></td>
<td class="pbs-lang-col" data-lang="de" data-field="label">Leichtbau-Decke</td>
<td class="pbs-lang-col" data-lang="de" data-field="definition">Decke aus Leichtstahl- oder Holzrahmen mit tragender Beplankung und Schallschutzaufbau.</td>
<td class="pbs-lang-col" data-lang="de" data-field="scope_note">Schritte: 1. Tragrahmen; 2. Beplankung und Schallschutzlagen; 3. Brandschutzabschottung.</td>
<td class="pbs-lang-col" data-lang="en" data-field="label">Lightweight slab system</td>
<td class="pbs-lang-col" data-lang="en" data-field="definition">Slab of light steel or timber framing with structural boarding and an acoustic build-up.</td>
<td class="pbs-lang-col" data-lang="en" data-field="scope_note">Steps: 1. Framing; 2. Boarding and acoustic layers; 3. Firestop.</td>
<td class="pbs-lang-col" data-lang="fr" data-field="label">Plancher léger</td>
<td class="pbs-lang-col" data-lang="fr" data-field="definition">Plancher en ossature acier léger ou bois avec panneautage porteur et complexe acoustique.</td>
<td class="pbs-lang-col" data-lang="fr" data-field="scope_note">Étapes: 1. Ossature; 2. Panneautage et couches acoustiques; 3. Calfeutrement coupe-feu.</td>
<td class="pbs-lang-col" data-lang="it" data-field="label">Solaio leggero</td>
<td class="pbs-lang-col" data-lang="it" data-field="definition">Solaio in telaio di acciaio leggero o legno con tavolato portante e pacchetto acustico.</td>
<td class="pbs-lang-col" data-lang="it" data-field="scope_note">Fasi: 1. Telaio portante; 2. Tavolato e strati acustici; 3. Sigillatura antincendio.</td>
</tr>
<tr>
<td>METHOD-LIGHTWEIGHT-WALL</td>
<td></td>
<td class="pbs-lang-col" data-lang="de" data-field="label">Leichtbauwand</td>
<td class="pbs-lang-col" data-lang="de" data-field="definition">Gerippe- oder Paneelwand ohne monolithischen Kern auf Metallunterkonstruktion, geschlossen mit Paneelen bzw. Beplankung, Dämmung und Bahnen.</td>
<td class="pbs-lang-col" data-lang="de" data-field="scope_note">Schritte: 1. Unterkonstruktion; 2. Verstärkungen; 3. Dämmung; 4. Bahnen; 5. Installationen; 6. Paneele und Beplankung; 7. Brandschutzabschottung.</td>
<td class="pbs-lang-col" data-lang="en" data-field="label">Lightweight framed wall</td>
<td class="pbs-lang-col" data-lang="en" data-field="definition">Framed or panelised non-monolithic wall on a metal subframe, closed with panels or sheathing, insulation, and membranes.</td>
<td class="pbs-lang-col" data-lang="en" data-field="scope_note">Steps: 1. Subframe; 2. Reinforcement; 3. Insulation; 4. Membranes; 5. Services; 6. Panels and sheathing; 7. Firestop.</td>
<td class="pbs-lang-col" data-lang="fr" data-field="label">Mur léger à ossature</td>
<td class="pbs-lang-col" data-lang="fr" data-field="definition">Mur non monolithique à ossature ou panneaux sur sous-construction métallique, fermé avec panneaux ou plaquage, isolation et membranes.</td>
<td class="pbs-lang-col" data-lang="fr" data-field="scope_note">Étapes: 1. Sous-construction; 2. Renforts; 3. Isolation; 4. Membranes; 5. Installations; 6. Panneaux et plaquage; 7. Calfeutrement coupe-feu.</td>
<td class="pbs-lang-col" data-lang="it" data-field="label">Parete leggera a telaio</td>
<td class="pbs-lang-col" data-lang="it" data-field="definition">Parete non monolitica a telaio o a pannelli su sottostruttura metallica, chiusa con pannelli o lastre, isolamento e membrane.</td>
<td class="pbs-lang-col" data-lang="it" data-field="scope_note">Fasi: 1. Sottostruttura; 2. Rinforzi; 3. Isolamento; 4. Membrane; 5. Impianti; 6. Pannelli e rivestimento; 7. Sigillatura antincendio.</td>
</tr>
<tr>
<td>METHOD-LINOLEUM-FLOOR</td>
<td></td>
<td class="pbs-lang-col" data-lang="de" data-field="label">Linoleumbelag</td>
<td class="pbs-lang-col" data-lang="de" data-field="definition">Linoleumbahnen oder -platten auf gespachteltem Unterlagsboden geklebt, Nähte verschweisst.</td>
<td class="pbs-lang-col" data-lang="de" data-field="scope_note">Schritte: 1. Untergrundprüfung; 2. Grundieren und Spachteln; 3. Verlegen und Kleben; 4. Nähte verschweissen; 5. Sockelleisten und Übergänge.</td>
<td class="pbs-lang-col" data-lang="en" data-field="label">Linoleum floor</td>
<td class="pbs-lang-col" data-lang="en" data-field="definition">Linoleum sheet or tiles bonded to levelled screed, seams welded.</td>
<td class="pbs-lang-col" data-lang="en" data-field="scope_note">Steps: 1. Substrate check; 2. Prime and level; 3. Lay and bond; 4. Weld seams; 5. Skirting and transitions.</td>
<td class="pbs-lang-col" data-lang="fr" data-field="label">Revêtement linoleum</td>
<td class="pbs-lang-col" data-lang="fr" data-field="definition">Linoléum en lés ou en dalles collé sur chape ragréée, joints soudés.</td>
<td class="pbs-lang-col" data-lang="fr" data-field="scope_note">Étapes: 1. Contrôle du support; 2. Primaire et ragréage; 3. Pose et collage; 4. Soudure des joints; 5. Plinthes et transitions.</td>
<td class="pbs-lang-col" data-lang="it" data-field="label">Rivestimento in linoleum</td>
<td class="pbs-lang-col" data-lang="it" data-field="definition">Linoleum in rotoli o piastrelle incollato su massetto livellato, giunti saldati.</td>
<td class="pbs-lang-col" data-lang="it" data-field="scope_note">Fasi: 1. Controllo del supporto; 2. Primer e livellamento; 3. Posa e incollaggio; 4. Saldatura dei giunti; 5. Zoccolini e raccordi.</td>
</tr>
<tr>
<td>METHOD-LVT-FLOOR</td>
<td></td>
<td class="pbs-lang-col" data-lang="de" data-field="label">Vinyl- / LVT-Belag</td>
<td class="pbs-lang-col" data-lang="de" data-field="definition">Vinylbahnen oder Designbeläge auf gespachteltem Unterlagsboden geklebt oder als Klickdielen verlegt.</td>
<td class="pbs-lang-col" data-lang="de" data-field="scope_note">Schritte: 1. Untergrundprüfung; 2. Grundieren und Spachteln; 3. Verlegen und Kleben; 4. Sockelleisten und Übergänge.</td>
<td class="pbs-lang-col" data-lang="en" data-field="label">Vinyl / LVT floor</td>
<td class="pbs-lang-col" data-lang="en" data-field="definition">Vinyl sheet or luxury vinyl tiles bonded to levelled screed or laid as click planks.</td>
<td class="pbs-lang-col" data-lang="en" data-field="scope_note">Steps: 1. Substrate check; 2. Prime and level; 3. Lay and bond; 4. Skirting and transitions.</td>
<td class="pbs-lang-col" data-lang="fr" data-field="label">Revêtement vinyle / LVT</td>
<td class="pbs-lang-col" data-lang="fr" data-field="definition">Vinyle en lés ou dalles design collé sur chape ragréée ou posé en lames à emboîtement.</td>
<td class="pbs-lang-col" data-lang="fr" data-field="scope_note">Étapes: 1. Contrôle du support; 2. Primaire et ragréage; 3. Pose et collage; 4. Plinthes et transitions.</td>
<td class="pbs-lang-col" data-lang="it" data-field="label">Rivestimento vinilico / LVT</td>
<td class="pbs-lang-col" data-lang="it" data-field="definition">Vinile in rotoli o piastrelle design incollato su massetto livellato o posato a doghe click.</td>
<td class="pbs-lang-col" data-lang="it" data-field="scope_note">Fasi: 1. Controllo del supporto; 2. Primer e livellamento; 3. Posa e incollaggio; 4. Zoccolini e raccordi.</td>
</tr>
<tr>
<td>METHOD-MASONRY-PARAPET</td>
<td></td>
<td class="pbs-lang-col" data-lang="de" data-field="label">Gemauerte Brüstung</td>
<td class="pbs-lang-col" data-lang="de" data-field="definition">Gemauerte Aufbordung am Deckenrand mit Abdeckung, als Absturzsicherung.</td>
<td class="pbs-lang-col" data-lang="de" data-field="scope_note">Schritte: 1. Einmessen; 2. Aufmauern und Abdeckung; 3. Höhen- und Öffnungskontrolle.</td>
<td class="pbs-lang-col" data-lang="en" data-field="label">Masonry parapet</td>
<td class="pbs-lang-col" data-lang="en" data-field="definition">Masonry upstand built on the slab edge with a coping, as fall protection.</td>
<td class="pbs-lang-col" data-lang="en" data-field="scope_note">Steps: 1. Setting out; 2. Walling and coping; 3. Height and opening check.</td>
<td class="pbs-lang-col" data-lang="fr" data-field="label">Garde-corps en maçonnerie</td>
<td class="pbs-lang-col" data-lang="fr" data-field="definition">Relevé maçonné au bord de dalle avec couronnement, comme protection antichute.</td>
<td class="pbs-lang-col" data-lang="fr" data-field="scope_note">Étapes: 1. Implantation; 2. Maçonnerie et couronnement; 3. Contrôle de hauteur et d&#x27;ouverture.</td>
<td class="pbs-lang-col" data-lang="it" data-field="label">Parapetto in muratura</td>
<td class="pbs-lang-col" data-lang="it" data-field="definition">Rialzo in muratura sul bordo di soletta con copertina, come protezione anticaduta.</td>
<td class="pbs-lang-col" data-lang="it" data-field="scope_note">Fasi: 1. Tracciamento; 2. Muratura e copertina; 3. Controllo di altezza e aperture.</td>
</tr>
<tr>
<td>METHOD-MASONRY-WALL</td>
<td></td>
<td class="pbs-lang-col" data-lang="de" data-field="label">Mauerwerkswand</td>
<td class="pbs-lang-col" data-lang="de" data-field="definition">Wand vor Ort aus Backstein-, Block- oder Natursteinen in Mörtel gemauert, Schlitze für Installationen nach dem Abbinden.</td>
<td class="pbs-lang-col" data-lang="de" data-field="scope_note">Schritte: 1. Einmessen; 2. Erste Steinlage; 3. Aufmauern; 4. Wandkopf; 5. Installationen; 6. Brandschutzabschottung.</td>
<td class="pbs-lang-col" data-lang="en" data-field="label">Masonry wall</td>
<td class="pbs-lang-col" data-lang="en" data-field="definition">Wall laid on site from brick, block, or stone units in mortar, with chases for services cut after the wall has set.</td>
<td class="pbs-lang-col" data-lang="en" data-field="scope_note">Steps: 1. Setting out; 2. First course; 3. Walling; 4. Wall head; 5. Services; 6. Firestop.</td>
<td class="pbs-lang-col" data-lang="fr" data-field="label">Mur en maçonnerie</td>
<td class="pbs-lang-col" data-lang="fr" data-field="definition">Mur maçonné sur chantier en briques, blocs ou pierres naturelles au mortier, saignées pour installations après prise.</td>
<td class="pbs-lang-col" data-lang="fr" data-field="scope_note">Étapes: 1. Implantation; 2. Première assise; 3. Maçonnerie; 4. Couronnement de mur; 5. Installations; 6. Calfeutrement coupe-feu.</td>
<td class="pbs-lang-col" data-lang="it" data-field="label">Parete in muratura</td>
<td class="pbs-lang-col" data-lang="it" data-field="definition">Parete murata in cantiere in laterizi, blocchi o pietra naturale a malta, tracce per impianti dopo la presa.</td>
<td class="pbs-lang-col" data-lang="it" data-field="scope_note">Fasi: 1. Tracciamento; 2. Prima fila di blocchi; 3. Muratura; 4. Testata di parete; 5. Impianti; 6. Sigillatura antincendio.</td>
</tr>
<tr>
<td>METHOD-MEMBRANE-TANKING</td>
<td></td>
<td class="pbs-lang-col" data-lang="de" data-field="label">Schwarze Wanne</td>
<td class="pbs-lang-col" data-lang="de" data-field="definition">Durchgehende Abdichtungsbahn um Untergeschoss-Platte und -Wände, vor dem Hinterfüllen geschützt.</td>
<td class="pbs-lang-col" data-lang="de" data-field="scope_note">Schritte: 1. Magerbeton; 2. Sohlenabdichtung; 3. Wandabdichtung; 4. Schutzschicht.</td>
<td class="pbs-lang-col" data-lang="en" data-field="label">Membrane tanking</td>
<td class="pbs-lang-col" data-lang="en" data-field="definition">Continuous waterproofing membrane wrapped around the basement slab and walls, protected before backfill.</td>
<td class="pbs-lang-col" data-lang="en" data-field="scope_note">Steps: 1. Blinding; 2. Base membrane; 3. Wall membrane; 4. Protection layer.</td>
<td class="pbs-lang-col" data-lang="fr" data-field="label">Cuvelage noir</td>
<td class="pbs-lang-col" data-lang="fr" data-field="definition">Membrane d&#x27;étanchéité continue autour de la dalle et des murs de sous-sol, protégée avant remblayage.</td>
<td class="pbs-lang-col" data-lang="fr" data-field="scope_note">Étapes: 1. Béton de propreté; 2. Étanchéité de radier; 3. Étanchéité murale; 4. Couche de protection.</td>
<td class="pbs-lang-col" data-lang="it" data-field="label">Vasca nera</td>
<td class="pbs-lang-col" data-lang="it" data-field="definition">Membrana impermeabile continua intorno a soletta e pareti di cantina, protetta prima del rinterro.</td>
<td class="pbs-lang-col" data-lang="it" data-field="scope_note">Fasi: 1. Magrone; 2. Impermeabilizzazione del fondo; 3. Impermeabilizzazione a parete; 4. Strato di protezione.</td>
</tr>
<tr>
<td>METHOD-MEP-AIR-GRILLE</td>
<td></td>
<td class="pbs-lang-col" data-lang="de" data-field="label">Luftgitter</td>
<td class="pbs-lang-col" data-lang="de" data-field="definition">Zu-, Ab- oder Überströmgitter in der fertigen Wand oder Decke montiert und auf die Planluftmenge eingestellt.</td>
<td class="pbs-lang-col" data-lang="de" data-field="scope_note">Schritte: 1. Anschlusskasten montieren; 2. Gitter montieren; 3. Messen und einregulieren.</td>
<td class="pbs-lang-col" data-lang="en" data-field="label">Air grille</td>
<td class="pbs-lang-col" data-lang="en" data-field="definition">Supply, extract, or transfer grille fitted in the finished wall or ceiling and adjusted to its design air flow.</td>
<td class="pbs-lang-col" data-lang="en" data-field="scope_note">Steps: 1. Connect plenum; 2. Fit grille; 3. Measure and adjust.</td>
<td class="pbs-lang-col" data-lang="fr" data-field="label">Grille d&#x27;air</td>
<td class="pbs-lang-col" data-lang="fr" data-field="definition">Grille de soufflage, d&#x27;extraction ou de transfert montée dans le mur ou le plafond fini et réglée au débit d&#x27;air de projet.</td>
<td class="pbs-lang-col" data-lang="fr" data-field="scope_note">Étapes: 1. Monter le caisson de raccordement; 2. Monter la grille; 3. Mesurer et régler.</td>
<td class="pbs-lang-col" data-lang="it" data-field="label">Griglia d&#x27;aria</td>
<td class="pbs-lang-col" data-lang="it" data-field="definition">Griglia di mandata, estrazione o trasferimento montata nella parete o nel soffitto finito e regolata alla portata d&#x27;aria di progetto.</td>
<td class="pbs-lang-col" data-lang="it" data-field="scope_note">Fasi: 1. Montare il plenum di collegamento; 2. Montare la griglia; 3. Misurare e regolare.</td>
</tr>
<tr>
<td>METHOD-MEP-AIR-HANDLING-UNIT</td>
<td></td>
<td class="pbs-lang-col" data-lang="de" data-field="label">Lüftungsgerät</td>
<td class="pbs-lang-col" data-lang="de" data-field="definition">Lüftungsgerät aus Sektionen in der Technikzentrale montiert, an Kanäle, Register, Strom und Steuerung angeschlossen.</td>
<td class="pbs-lang-col" data-lang="de" data-field="scope_note">Schritte: 1. Einbringen und aufstellen; 2. Luftkanäle anschliessen; 3. Rohrleitungen anschliessen; 4. Druckprobe; 5. Spülen, füllen und dämmen; 6. Stromversorgung und Steuerung; 7. Inbetriebnahme.</td>
<td class="pbs-lang-col" data-lang="en" data-field="label">Air handling unit</td>
<td class="pbs-lang-col" data-lang="en" data-field="definition">Air handling unit assembled from sections in the plant room, connected to ductwork, coils, power, and controls.</td>
<td class="pbs-lang-col" data-lang="en" data-field="scope_note">Steps: 1. Bring in and set; 2. Connect ductwork; 3. Connect pipework; 4. Pressure test; 5. Flush, fill, and insulate; 6. Power and controls; 7. Commissioning.</td>
<td class="pbs-lang-col" data-lang="fr" data-field="label">Centrale de traitement d&#x27;air</td>
<td class="pbs-lang-col" data-lang="fr" data-field="definition">Centrale de traitement d&#x27;air assemblée par sections dans la centrale technique, raccordée aux gaines, batteries, alimentation et commande.</td>
<td class="pbs-lang-col" data-lang="fr" data-field="scope_note">Étapes: 1. Amener et poser; 2. Raccorder les gaines; 3. Raccorder les tuyauteries; 4. Essai de pression; 5. Rincer, remplir et isoler; 6. Alimentation et commande; 7. Mise en service.</td>
<td class="pbs-lang-col" data-lang="it" data-field="label">Unità di trattamento aria</td>
<td class="pbs-lang-col" data-lang="it" data-field="definition">Unità di trattamento aria assemblata a sezioni nella centrale tecnica, collegata a canali, batterie, alimentazione e comando.</td>
<td class="pbs-lang-col" data-lang="it" data-field="scope_note">Fasi: 1. Introdurre e posizionare; 2. Collegare i canali; 3. Collegare le tubazioni; 4. Prova di pressione; 5. Sciacquare, riempire e isolare; 6. Alimentazione e comando; 7. Messa in servizio.</td>
</tr>
<tr>
<td>METHOD-MEP-AIR-VALVE</td>
<td></td>
<td class="pbs-lang-col" data-lang="de" data-field="label">Luftventil oder Luftauslass</td>
<td class="pbs-lang-col" data-lang="de" data-field="definition">Zu- oder Abluftventil bzw. Luftauslass in der fertigen Decke oder Wand montiert und auf die Planluftmenge eingestellt.</td>
<td class="pbs-lang-col" data-lang="de" data-field="scope_note">Schritte: 1. Anschlusskasten montieren; 2. Ventil bzw. Auslass montieren; 3. Messen und einregulieren.</td>
<td class="pbs-lang-col" data-lang="en" data-field="label">Air valve or diffuser</td>
<td class="pbs-lang-col" data-lang="en" data-field="definition">Supply or extract air valve or diffuser fitted in the finished ceiling or wall and adjusted to its design air flow.</td>
<td class="pbs-lang-col" data-lang="en" data-field="scope_note">Steps: 1. Connect plenum; 2. Fit valve or diffuser; 3. Measure and adjust.</td>
<td class="pbs-lang-col" data-lang="fr" data-field="label">Bouche ou diffuseur d&#x27;air</td>
<td class="pbs-lang-col" data-lang="fr" data-field="definition">Bouche ou diffuseur de soufflage ou d&#x27;extraction monté dans le plafond ou le mur fini et réglé au débit d&#x27;air de projet.</td>
<td class="pbs-lang-col" data-lang="fr" data-field="scope_note">Étapes: 1. Monter le caisson de raccordement; 2. Monter la bouche ou le diffuseur; 3. Mesurer et régler.</td>
<td class="pbs-lang-col" data-lang="it" data-field="label">Bocchetta o diffusore d&#x27;aria</td>
<td class="pbs-lang-col" data-lang="it" data-field="definition">Bocchetta o diffusore di mandata o estrazione montato nel soffitto o nella parete finita e regolato alla portata d&#x27;aria di progetto.</td>
<td class="pbs-lang-col" data-lang="it" data-field="scope_note">Fasi: 1. Montare il plenum di collegamento; 2. Montare la bocchetta o il diffusore; 3. Misurare e regolare.</td>
</tr>
<tr>
<td>METHOD-MEP-BACKUP-GENERATOR</td>
<td></td>
<td class="pbs-lang-col" data-lang="de" data-field="label">Notstromaggregat</td>
<td class="pbs-lang-col" data-lang="de" data-field="definition">Diesel- oder Gasaggregat mit Abgas-, Brennstoff- und Kühlluftanschlüssen, auf die Notstromversorgung geschaltet.</td>
<td class="pbs-lang-col" data-lang="de" data-field="scope_note">Schritte: 1. Einbringen und aufstellen; 2. Abgas, Brennstoff und Kühlluft; 3. Kabel anschliessen; 4. Erstprüfung; 5. Einschalten und übergeben.</td>
<td class="pbs-lang-col" data-lang="en" data-field="label">Backup generator</td>
<td class="pbs-lang-col" data-lang="en" data-field="definition">Diesel or gas generator set with exhaust, fuel, and cooling air connections, coupled to the emergency supply.</td>
<td class="pbs-lang-col" data-lang="en" data-field="scope_note">Steps: 1. Bring in and set; 2. Exhaust, fuel, and cooling air; 3. Terminate cables; 4. Initial verification; 5. Energise and hand over.</td>
<td class="pbs-lang-col" data-lang="fr" data-field="label">Groupe électrogène de secours</td>
<td class="pbs-lang-col" data-lang="fr" data-field="definition">Groupe diesel ou gaz avec raccordements échappement, combustible et air de refroidissement, couplé à l&#x27;alimentation de secours.</td>
<td class="pbs-lang-col" data-lang="fr" data-field="scope_note">Étapes: 1. Amener et poser; 2. Échappement, combustible et air de refroidissement; 3. Raccorder les câbles; 4. Vérification initiale; 5. Mettre sous tension et remettre.</td>
<td class="pbs-lang-col" data-lang="it" data-field="label">Gruppo elettrogeno di emergenza</td>
<td class="pbs-lang-col" data-lang="it" data-field="definition">Gruppo diesel o a gas con collegamenti scarico, combustibile e aria di raffreddamento, collegato all&#x27;alimentazione di emergenza.</td>
<td class="pbs-lang-col" data-lang="it" data-field="scope_note">Fasi: 1. Introdurre e posizionare; 2. Scarico, combustibile e aria di raffreddamento; 3. Collegare i cavi; 4. Verifica iniziale; 5. Mettere in tensione e consegnare.</td>
</tr>
<tr>
<td>METHOD-MEP-BOILER</td>
<td></td>
<td class="pbs-lang-col" data-lang="de" data-field="label">Heizkessel</td>
<td class="pbs-lang-col" data-lang="de" data-field="definition">Gas-, Öl- oder Holzkessel im Heizraum aufgestellt und an Heizkreise, Brennstoffversorgung und Abgasanlage angeschlossen.</td>
<td class="pbs-lang-col" data-lang="de" data-field="scope_note">Schritte: 1. Einbringen und aufstellen; 2. Rohrleitungen anschliessen; 3. Druckprobe; 4. Spülen, füllen und dämmen; 5. Abgas- und Brennstoffanschluss; 6. Stromversorgung und Steuerung; 7. Inbetriebnahme.</td>
<td class="pbs-lang-col" data-lang="en" data-field="label">Boiler</td>
<td class="pbs-lang-col" data-lang="en" data-field="definition">Gas, oil, or biomass boiler set in the boiler room and connected to the heating circuits, fuel supply, and flue.</td>
<td class="pbs-lang-col" data-lang="en" data-field="scope_note">Steps: 1. Bring in and set; 2. Connect pipework; 3. Pressure test; 4. Flush, fill, and insulate; 5. Flue and fuel connection; 6. Power and controls; 7. Commissioning.</td>
<td class="pbs-lang-col" data-lang="fr" data-field="label">Chaudière</td>
<td class="pbs-lang-col" data-lang="fr" data-field="definition">Chaudière à gaz, mazout ou biomasse placée dans la chaufferie et raccordée aux circuits de chauffage, à l&#x27;alimentation en combustible et au conduit de fumée.</td>
<td class="pbs-lang-col" data-lang="fr" data-field="scope_note">Étapes: 1. Amener et poser; 2. Raccorder les tuyauteries; 3. Essai de pression; 4. Rincer, remplir et isoler; 5. Raccordement fumée et combustible; 6. Alimentation et commande; 7. Mise en service.</td>
<td class="pbs-lang-col" data-lang="it" data-field="label">Caldaia</td>
<td class="pbs-lang-col" data-lang="it" data-field="definition">Caldaia a gas, olio o biomassa posizionata nella centrale termica e collegata ai circuiti di riscaldamento, all&#x27;alimentazione di combustibile e al camino.</td>
<td class="pbs-lang-col" data-lang="it" data-field="scope_note">Fasi: 1. Introdurre e posizionare; 2. Collegare le tubazioni; 3. Prova di pressione; 4. Sciacquare, riempire e isolare; 5. Collegamento fumi e combustibile; 6. Alimentazione e comando; 7. Messa in servizio.</td>
</tr>
<tr>
<td>METHOD-MEP-CHILLED-BEAM</td>
<td></td>
<td class="pbs-lang-col" data-lang="de" data-field="label">Kühlbalken</td>
<td class="pbs-lang-col" data-lang="de" data-field="definition">Aktiver oder passiver Kühlbalken, an der Decke abgehängt und an den Kaltwasserkreis sowie bei aktiver Ausführung an die Zuluft angeschlossen.</td>
<td class="pbs-lang-col" data-lang="de" data-field="scope_note">Schritte: 1. Gerät montieren; 2. Wasserseitig anschliessen; 3. Druckprobe; 4. Füllen und dämmen; 5. Inbetriebnahme.</td>
<td class="pbs-lang-col" data-lang="en" data-field="label">Chilled beam</td>
<td class="pbs-lang-col" data-lang="en" data-field="definition">Active or passive chilled beam suspended from the slab and connected to the chilled water circuit and, if active, to the supply air.</td>
<td class="pbs-lang-col" data-lang="en" data-field="scope_note">Steps: 1. Mount unit; 2. Connect water; 3. Pressure test; 4. Fill and insulate; 5. Commissioning.</td>
<td class="pbs-lang-col" data-lang="fr" data-field="label">Poutre froide</td>
<td class="pbs-lang-col" data-lang="fr" data-field="definition">Poutre froide active ou passive suspendue à la dalle et raccordée au circuit d&#x27;eau glacée et, si active, à l&#x27;air de soufflage.</td>
<td class="pbs-lang-col" data-lang="fr" data-field="scope_note">Étapes: 1. Monter l&#x27;appareil; 2. Raccorder côté eau; 3. Essai de pression; 4. Remplir et isoler; 5. Mise en service.</td>
<td class="pbs-lang-col" data-lang="it" data-field="label">Trave fredda</td>
<td class="pbs-lang-col" data-lang="it" data-field="definition">Trave fredda attiva o passiva sospesa alla soletta e collegata al circuito acqua refrigerata e, se attiva, all&#x27;aria di mandata.</td>
<td class="pbs-lang-col" data-lang="it" data-field="scope_note">Fasi: 1. Montare l&#x27;apparecchio; 2. Collegare lato acqua; 3. Prova di pressione; 4. Riempire e isolare; 5. Messa in servizio.</td>
</tr>
<tr>
<td>METHOD-MEP-CHILLED-CEILING-PANEL</td>
<td></td>
<td class="pbs-lang-col" data-lang="de" data-field="label">Kühldeckenelement</td>
<td class="pbs-lang-col" data-lang="de" data-field="definition">Metalldeckenplatten mit wasserführenden Registern, im Deckenraster eingehängt und mit Schläuchen an den Kaltwasserkreis angeschlossen.</td>
<td class="pbs-lang-col" data-lang="de" data-field="scope_note">Schritte: 1. Platten einhängen; 2. Wasserseitig anschliessen; 3. Druckprobe; 4. Füllen und dämmen; 5. Inbetriebnahme.</td>
<td class="pbs-lang-col" data-lang="en" data-field="label">Chilled ceiling panel</td>
<td class="pbs-lang-col" data-lang="en" data-field="definition">Metal ceiling panels with water-carrying registers, hung in the ceiling grid and connected to the chilled water circuit with hoses.</td>
<td class="pbs-lang-col" data-lang="en" data-field="scope_note">Steps: 1. Hang panels; 2. Connect water; 3. Pressure test; 4. Fill and insulate; 5. Commissioning.</td>
<td class="pbs-lang-col" data-lang="fr" data-field="label">Panneau de plafond refroidissant</td>
<td class="pbs-lang-col" data-lang="fr" data-field="definition">Panneaux de plafond métalliques avec registres à eau, accrochés dans le treillis de plafond et raccordés au circuit d&#x27;eau glacée par flexibles.</td>
<td class="pbs-lang-col" data-lang="fr" data-field="scope_note">Étapes: 1. Accrocher les panneaux; 2. Raccorder côté eau; 3. Essai de pression; 4. Remplir et isoler; 5. Mise en service.</td>
<td class="pbs-lang-col" data-lang="it" data-field="label">Pannello soffitto raffreddante</td>
<td class="pbs-lang-col" data-lang="it" data-field="definition">Pannelli a soffitto metallici con registri ad acqua, agganciati alla griglia del soffitto e collegati al circuito acqua refrigerata con tubi flessibili.</td>
<td class="pbs-lang-col" data-lang="it" data-field="scope_note">Fasi: 1. Agganciare i pannelli; 2. Collegare lato acqua; 3. Prova di pressione; 4. Riempire e isolare; 5. Messa in servizio.</td>
</tr>
<tr>
<td>METHOD-MEP-CHILLER</td>
<td></td>
<td class="pbs-lang-col" data-lang="de" data-field="label">Kältemaschine</td>
<td class="pbs-lang-col" data-lang="de" data-field="definition">Kältemaschine in der Technikzentrale oder auf dem Dach aufgestellt und an Kaltwasser- und Rückkühlkreis angeschlossen.</td>
<td class="pbs-lang-col" data-lang="de" data-field="scope_note">Schritte: 1. Einbringen und aufstellen; 2. Rohrleitungen anschliessen; 3. Druckprobe; 4. Spülen, füllen und dämmen; 5. Kältekreis prüfen; 6. Stromversorgung und Steuerung; 7. Inbetriebnahme.</td>
<td class="pbs-lang-col" data-lang="en" data-field="label">Chiller</td>
<td class="pbs-lang-col" data-lang="en" data-field="definition">Chiller set in the plant room or on the roof and connected to the chilled water and recooling circuits.</td>
<td class="pbs-lang-col" data-lang="en" data-field="scope_note">Steps: 1. Bring in and set; 2. Connect pipework; 3. Pressure test; 4. Flush, fill, and insulate; 5. Check refrigerant circuit; 6. Power and controls; 7. Commissioning.</td>
<td class="pbs-lang-col" data-lang="fr" data-field="label">Groupe frigorifique</td>
<td class="pbs-lang-col" data-lang="fr" data-field="definition">Groupe frigorifique placé en centrale technique ou en toiture et raccordé aux circuits d&#x27;eau glacée et de refroidissement.</td>
<td class="pbs-lang-col" data-lang="fr" data-field="scope_note">Étapes: 1. Amener et poser; 2. Raccorder les tuyauteries; 3. Essai de pression; 4. Rincer, remplir et isoler; 5. Contrôler le circuit frigorifique; 6. Alimentation et commande; 7. Mise en service.</td>
<td class="pbs-lang-col" data-lang="it" data-field="label">Gruppo frigorifero</td>
<td class="pbs-lang-col" data-lang="it" data-field="definition">Gruppo frigorifero posizionato in centrale tecnica o sul tetto e collegato ai circuiti di acqua refrigerata e di raffreddamento.</td>
<td class="pbs-lang-col" data-lang="it" data-field="scope_note">Fasi: 1. Introdurre e posizionare; 2. Collegare le tubazioni; 3. Prova di pressione; 4. Sciacquare, riempire e isolare; 5. Controllare il circuito frigorifero; 6. Alimentazione e comando; 7. Messa in servizio.</td>
</tr>
<tr>
<td>METHOD-MEP-COMPRESSOR</td>
<td></td>
<td class="pbs-lang-col" data-lang="de" data-field="label">Druckluftkompressor</td>
<td class="pbs-lang-col" data-lang="de" data-field="definition">Kompressor mit Druckbehälter und Aufbereitung in der Technikzentrale aufgestellt und ans Druckluftnetz angeschlossen.</td>
<td class="pbs-lang-col" data-lang="de" data-field="scope_note">Schritte: 1. Einbringen und aufstellen; 2. Rohrleitungen anschliessen; 3. Druckprobe; 4. Stromversorgung und Steuerung; 5. Inbetriebnahme.</td>
<td class="pbs-lang-col" data-lang="en" data-field="label">Compressed air compressor</td>
<td class="pbs-lang-col" data-lang="en" data-field="definition">Compressor with receiver and air treatment set in the plant room and connected to the compressed air network.</td>
<td class="pbs-lang-col" data-lang="en" data-field="scope_note">Steps: 1. Bring in and set; 2. Connect pipework; 3. Pressure test; 4. Power and controls; 5. Commissioning.</td>
<td class="pbs-lang-col" data-lang="fr" data-field="label">Compresseur d&#x27;air comprimé</td>
<td class="pbs-lang-col" data-lang="fr" data-field="definition">Compresseur avec réservoir et traitement d&#x27;air placé en centrale technique et raccordé au réseau d&#x27;air comprimé.</td>
<td class="pbs-lang-col" data-lang="fr" data-field="scope_note">Étapes: 1. Amener et poser; 2. Raccorder les tuyauteries; 3. Essai de pression; 4. Alimentation et commande; 5. Mise en service.</td>
<td class="pbs-lang-col" data-lang="it" data-field="label">Compressore aria compressa</td>
<td class="pbs-lang-col" data-lang="it" data-field="definition">Compressore con serbatoio e trattamento aria posizionato in centrale tecnica e collegato alla rete di aria compressa.</td>
<td class="pbs-lang-col" data-lang="it" data-field="scope_note">Fasi: 1. Introdurre e posizionare; 2. Collegare le tubazioni; 3. Prova di pressione; 4. Alimentazione e comando; 5. Messa in servizio.</td>
</tr>
<tr>
<td>METHOD-MEP-DATA-OUTLET</td>
<td></td>
<td class="pbs-lang-col" data-lang="de" data-field="label">Datendose</td>
<td class="pbs-lang-col" data-lang="de" data-field="definition">Datendose als Abschluss eines horizontalen Kabels vom Patchpanel, als Übertragungsstrecke gemessen.</td>
<td class="pbs-lang-col" data-lang="de" data-field="scope_note">Schritte: 1. Rohinstallation; 2. Dose auflegen; 3. Strecke messen.</td>
<td class="pbs-lang-col" data-lang="en" data-field="label">Data outlet</td>
<td class="pbs-lang-col" data-lang="en" data-field="definition">Data outlet terminating a horizontal cable from the patch panel, certified as a permanent link.</td>
<td class="pbs-lang-col" data-lang="en" data-field="scope_note">Steps: 1. Rough-in; 2. Terminate outlet; 3. Certify link.</td>
<td class="pbs-lang-col" data-lang="fr" data-field="label">Prise de données</td>
<td class="pbs-lang-col" data-lang="fr" data-field="definition">Prise de données terminant un câble horizontal depuis le panneau de brassage, certifiée comme liaison permanente.</td>
<td class="pbs-lang-col" data-lang="fr" data-field="scope_note">Étapes: 1. Préinstallation; 2. Terminer la prise; 3. Certifier la liaison.</td>
<td class="pbs-lang-col" data-lang="it" data-field="label">Presa dati</td>
<td class="pbs-lang-col" data-lang="it" data-field="definition">Presa dati che termina un cavo orizzontale dal pannello di permutazione, certificata come collegamento permanente.</td>
<td class="pbs-lang-col" data-lang="it" data-field="scope_note">Fasi: 1. Preinstallazione; 2. Terminazione della presa; 3. Certificare il collegamento.</td>
</tr>
<tr>
<td>METHOD-MEP-DISTRICT-HEAT-SUBSTATION</td>
<td></td>
<td class="pbs-lang-col" data-lang="de" data-field="label">Wärmeübergabestation</td>
<td class="pbs-lang-col" data-lang="de" data-field="definition">Übergabestation mit Wärmetauscher, primärseitig am Fernwärmenetz und sekundärseitig an der Gebäudeheizung angeschlossen.</td>
<td class="pbs-lang-col" data-lang="de" data-field="scope_note">Schritte: 1. Einbringen und aufstellen; 2. Rohrleitungen anschliessen; 3. Druckprobe; 4. Spülen, füllen und dämmen; 5. Stromversorgung und Steuerung; 6. Inbetriebnahme.</td>
<td class="pbs-lang-col" data-lang="en" data-field="label">District heat substation</td>
<td class="pbs-lang-col" data-lang="en" data-field="definition">Heat exchanger substation connected to the district heating network on the primary side and the building heating on the secondary side.</td>
<td class="pbs-lang-col" data-lang="en" data-field="scope_note">Steps: 1. Bring in and set; 2. Connect pipework; 3. Pressure test; 4. Flush, fill, and insulate; 5. Power and controls; 6. Commissioning.</td>
<td class="pbs-lang-col" data-lang="fr" data-field="label">Sous-station de chaleur à distance</td>
<td class="pbs-lang-col" data-lang="fr" data-field="definition">Sous-station à échangeur raccordée au réseau de chaleur à distance côté primaire et au chauffage du bâtiment côté secondaire.</td>
<td class="pbs-lang-col" data-lang="fr" data-field="scope_note">Étapes: 1. Amener et poser; 2. Raccorder les tuyauteries; 3. Essai de pression; 4. Rincer, remplir et isoler; 5. Alimentation et commande; 6. Mise en service.</td>
<td class="pbs-lang-col" data-lang="it" data-field="label">Sottostazione di teleriscaldamento</td>
<td class="pbs-lang-col" data-lang="it" data-field="definition">Sottostazione con scambiatore collegata alla rete di teleriscaldamento sul lato primario e al riscaldamento dell&#x27;edificio sul lato secondario.</td>
<td class="pbs-lang-col" data-lang="it" data-field="scope_note">Fasi: 1. Introdurre e posizionare; 2. Collegare le tubazioni; 3. Prova di pressione; 4. Sciacquare, riempire e isolare; 5. Alimentazione e comando; 6. Messa in servizio.</td>
</tr>
<tr>
<td>METHOD-MEP-FAN</td>
<td></td>
<td class="pbs-lang-col" data-lang="de" data-field="label">Ventilator</td>
<td class="pbs-lang-col" data-lang="de" data-field="definition">Rohr-, Dach- oder Boxventilator im Kanalsystem eingebaut und an Strom und Steuerung angeschlossen.</td>
<td class="pbs-lang-col" data-lang="de" data-field="scope_note">Schritte: 1. Einbringen und aufstellen; 2. Luftkanäle anschliessen; 3. Stromversorgung und Steuerung; 4. Inbetriebnahme.</td>
<td class="pbs-lang-col" data-lang="en" data-field="label">Fan</td>
<td class="pbs-lang-col" data-lang="en" data-field="definition">Inline, roof, or box fan installed in the duct system and connected to power and controls.</td>
<td class="pbs-lang-col" data-lang="en" data-field="scope_note">Steps: 1. Bring in and set; 2. Connect ductwork; 3. Power and controls; 4. Commissioning.</td>
<td class="pbs-lang-col" data-lang="fr" data-field="label">Ventilateur</td>
<td class="pbs-lang-col" data-lang="fr" data-field="definition">Ventilateur en ligne, de toiture ou en caisson installé dans le réseau de gaines et raccordé à l&#x27;alimentation et à la commande.</td>
<td class="pbs-lang-col" data-lang="fr" data-field="scope_note">Étapes: 1. Amener et poser; 2. Raccorder les gaines; 3. Alimentation et commande; 4. Mise en service.</td>
<td class="pbs-lang-col" data-lang="it" data-field="label">Ventilatore</td>
<td class="pbs-lang-col" data-lang="it" data-field="definition">Ventilatore in linea, da tetto o a cassa installato nel sistema di canali e collegato ad alimentazione e comando.</td>
<td class="pbs-lang-col" data-lang="it" data-field="scope_note">Fasi: 1. Introdurre e posizionare; 2. Collegare i canali; 3. Alimentazione e comando; 4. Messa in servizio.</td>
</tr>
<tr>
<td>METHOD-MEP-FAN-COIL-COOLING</td>
<td></td>
<td class="pbs-lang-col" data-lang="de" data-field="label">Gebläsekonvektor (Kühlen)</td>
<td class="pbs-lang-col" data-lang="de" data-field="definition">Gebläsekonvektor für Kühlbetrieb, im Deckenhohlraum oder am Boden montiert, an Kaltwasserkreis und Kondensatablauf angeschlossen.</td>
<td class="pbs-lang-col" data-lang="de" data-field="scope_note">Schritte: 1. Gerät montieren; 2. Wasserseitig anschliessen; 3. Druckprobe; 4. Füllen und dämmen; 5. Inbetriebnahme.</td>
<td class="pbs-lang-col" data-lang="en" data-field="label">Fan coil (cooling)</td>
<td class="pbs-lang-col" data-lang="en" data-field="definition">Fan coil unit for cooling, mounted in the ceiling void or on the floor, connected to the chilled water circuit and condensate drain.</td>
<td class="pbs-lang-col" data-lang="en" data-field="scope_note">Steps: 1. Mount unit; 2. Connect water; 3. Pressure test; 4. Fill and insulate; 5. Commissioning.</td>
<td class="pbs-lang-col" data-lang="fr" data-field="label">Ventilo-convecteur (refroidissement)</td>
<td class="pbs-lang-col" data-lang="fr" data-field="definition">Ventilo-convecteur pour le refroidissement, monté dans le vide de plafond ou au sol, raccordé au circuit d&#x27;eau glacée et à l&#x27;évacuation des condensats.</td>
<td class="pbs-lang-col" data-lang="fr" data-field="scope_note">Étapes: 1. Monter l&#x27;appareil; 2. Raccorder côté eau; 3. Essai de pression; 4. Remplir et isoler; 5. Mise en service.</td>
<td class="pbs-lang-col" data-lang="it" data-field="label">Ventilconvettore (raffreddamento)</td>
<td class="pbs-lang-col" data-lang="it" data-field="definition">Ventilconvettore per raffreddamento, montato nel vano soffitto o a pavimento, collegato al circuito acqua refrigerata e allo scarico condensa.</td>
<td class="pbs-lang-col" data-lang="it" data-field="scope_note">Fasi: 1. Montare l&#x27;apparecchio; 2. Collegare lato acqua; 3. Prova di pressione; 4. Riempire e isolare; 5. Messa in servizio.</td>
</tr>
<tr>
<td>METHOD-MEP-FAN-COIL-HEATING</td>
<td></td>
<td class="pbs-lang-col" data-lang="de" data-field="label">Gebläsekonvektor (Heizen)</td>
<td class="pbs-lang-col" data-lang="de" data-field="definition">Gebläsekonvektor für Heizbetrieb, im Deckenhohlraum oder am Boden montiert und an den Heizkreis angeschlossen.</td>
<td class="pbs-lang-col" data-lang="de" data-field="scope_note">Schritte: 1. Gerät montieren; 2. Wasserseitig anschliessen; 3. Druckprobe; 4. Füllen und dämmen; 5. Inbetriebnahme.</td>
<td class="pbs-lang-col" data-lang="en" data-field="label">Fan coil (heating)</td>
<td class="pbs-lang-col" data-lang="en" data-field="definition">Fan coil unit for heating, mounted in the ceiling void or on the floor and connected to the heating circuit.</td>
<td class="pbs-lang-col" data-lang="en" data-field="scope_note">Steps: 1. Mount unit; 2. Connect water; 3. Pressure test; 4. Fill and insulate; 5. Commissioning.</td>
<td class="pbs-lang-col" data-lang="fr" data-field="label">Ventilo-convecteur (chauffage)</td>
<td class="pbs-lang-col" data-lang="fr" data-field="definition">Ventilo-convecteur pour le chauffage, monté dans le vide de plafond ou au sol et raccordé au circuit de chauffage.</td>
<td class="pbs-lang-col" data-lang="fr" data-field="scope_note">Étapes: 1. Monter l&#x27;appareil; 2. Raccorder côté eau; 3. Essai de pression; 4. Remplir et isoler; 5. Mise en service.</td>
<td class="pbs-lang-col" data-lang="it" data-field="label">Ventilconvettore (riscaldamento)</td>
<td class="pbs-lang-col" data-lang="it" data-field="definition">Ventilconvettore per riscaldamento, montato nel vano soffitto o a pavimento e collegato al circuito di riscaldamento.</td>
<td class="pbs-lang-col" data-lang="it" data-field="scope_note">Fasi: 1. Montare l&#x27;apparecchio; 2. Collegare lato acqua; 3. Prova di pressione; 4. Riempire e isolare; 5. Messa in servizio.</td>
</tr>
<tr>
<td>METHOD-MEP-FIRE-DAMPER</td>
<td></td>
<td class="pbs-lang-col" data-lang="de" data-field="label">Brandschutzklappe</td>
<td class="pbs-lang-col" data-lang="de" data-field="definition">Zertifizierte Brandschutzklappe in brandabschnittsbildender Wand oder Decke versetzt, gemäss Prüfung abgeschottet und an die Kanäle angeschlossen.</td>
<td class="pbs-lang-col" data-lang="de" data-field="scope_note">Schritte: 1. Klappe versetzen; 2. Abschotten; 3. Kanäle anschliessen; 4. Funktionsprüfung.</td>
<td class="pbs-lang-col" data-lang="en" data-field="label">Fire damper</td>
<td class="pbs-lang-col" data-lang="en" data-field="definition">Certified fire damper set in a fire-rated wall or slab, firestopped as tested, and connected to the ductwork.</td>
<td class="pbs-lang-col" data-lang="en" data-field="scope_note">Steps: 1. Set damper; 2. Firestop; 3. Connect ducts; 4. Function test.</td>
<td class="pbs-lang-col" data-lang="fr" data-field="label">Clapet coupe-feu</td>
<td class="pbs-lang-col" data-lang="fr" data-field="definition">Clapet coupe-feu certifié posé dans un mur ou une dalle coupe-feu, calfeutré coupe-feu selon l&#x27;essai, et raccordé aux gaines.</td>
<td class="pbs-lang-col" data-lang="fr" data-field="scope_note">Étapes: 1. Poser le clapet; 2. Calfeutrement coupe-feu; 3. Raccorder les gaines; 4. Essai de fonctionnement.</td>
<td class="pbs-lang-col" data-lang="it" data-field="label">Serranda tagliafuoco</td>
<td class="pbs-lang-col" data-lang="it" data-field="definition">Serranda tagliafuoco certificata posizionata in parete o soletta tagliafuoco, sigillata antincendio secondo la prova, e collegata ai canali.</td>
<td class="pbs-lang-col" data-lang="it" data-field="scope_note">Fasi: 1. Posizionare la serranda; 2. Sigillatura antincendio; 3. Collegare i canali; 4. Prova di funzionamento.</td>
</tr>
<tr>
<td>METHOD-MEP-FIRE-DAMPER-ACTUATOR</td>
<td></td>
<td class="pbs-lang-col" data-lang="de" data-field="label">Brandschutzklappen-Antrieb</td>
<td class="pbs-lang-col" data-lang="de" data-field="definition">Motorischer Antrieb an einer Brandschutzklappe, auf Gebäudeautomation oder Brandmeldezentrale aufgeschaltet und auf Schliesszeit geprüft.</td>
<td class="pbs-lang-col" data-lang="de" data-field="scope_note">Schritte: 1. Rohinstallation; 2. Antrieb montieren; 3. Funktionsprüfung.</td>
<td class="pbs-lang-col" data-lang="en" data-field="label">Fire damper actuator</td>
<td class="pbs-lang-col" data-lang="en" data-field="definition">Motorised actuator on a fire damper, wired to the building automation or fire alarm control, and tested for closing time.</td>
<td class="pbs-lang-col" data-lang="en" data-field="scope_note">Steps: 1. Rough-in; 2. Mount actuator; 3. Function test.</td>
<td class="pbs-lang-col" data-lang="fr" data-field="label">Actionneur de clapet coupe-feu</td>
<td class="pbs-lang-col" data-lang="fr" data-field="definition">Actionneur motorisé sur un clapet coupe-feu, câblé à l&#x27;automatisation du bâtiment ou à la centrale d&#x27;alarme incendie, et contrôlé pour le temps de fermeture.</td>
<td class="pbs-lang-col" data-lang="fr" data-field="scope_note">Étapes: 1. Préinstallation; 2. Monter l&#x27;actionneur; 3. Essai de fonctionnement.</td>
<td class="pbs-lang-col" data-lang="it" data-field="label">Attuatore serranda tagliafuoco</td>
<td class="pbs-lang-col" data-lang="it" data-field="definition">Attuatore motorizzato su serranda tagliafuoco, cablato all&#x27;automazione dell&#x27;edificio o alla centrale antincendio, e controllato per il tempo di chiusura.</td>
<td class="pbs-lang-col" data-lang="it" data-field="scope_note">Fasi: 1. Preinstallazione; 2. Montare l&#x27;attuatore; 3. Prova di funzionamento.</td>
</tr>
<tr>
<td>METHOD-MEP-FIRE-PUMP</td>
<td></td>
<td class="pbs-lang-col" data-lang="de" data-field="label">Löschwasserpumpe</td>
<td class="pbs-lang-col" data-lang="de" data-field="definition">Löschwasserpumpe für Sprinkler- oder Wandhydrantenanlage mit eigener gesicherter Stromversorgung und Prüfleitung.</td>
<td class="pbs-lang-col" data-lang="de" data-field="scope_note">Schritte: 1. Einbringen und aufstellen; 2. Rohrleitungen anschliessen; 3. Druckprobe; 4. Stromversorgung und Steuerung; 5. Inbetriebnahme.</td>
<td class="pbs-lang-col" data-lang="en" data-field="label">Fire pump</td>
<td class="pbs-lang-col" data-lang="en" data-field="definition">Fire pump set for a sprinkler or hose reel system, with its own protected power supply and test line.</td>
<td class="pbs-lang-col" data-lang="en" data-field="scope_note">Steps: 1. Bring in and set; 2. Connect pipework; 3. Pressure test; 4. Power and controls; 5. Commissioning.</td>
<td class="pbs-lang-col" data-lang="fr" data-field="label">Pompe incendie</td>
<td class="pbs-lang-col" data-lang="fr" data-field="definition">Pompe incendie pour installation sprinkler ou hydrants muraux, avec alimentation électrique protégée propre et ligne d&#x27;essai.</td>
<td class="pbs-lang-col" data-lang="fr" data-field="scope_note">Étapes: 1. Amener et poser; 2. Raccorder les tuyauteries; 3. Essai de pression; 4. Alimentation et commande; 5. Mise en service.</td>
<td class="pbs-lang-col" data-lang="it" data-field="label">Pompa antincendio</td>
<td class="pbs-lang-col" data-lang="it" data-field="definition">Pompa antincendio per impianto sprinkler o idranti a muro, con propria alimentazione elettrica protetta e linea di prova.</td>
<td class="pbs-lang-col" data-lang="it" data-field="scope_note">Fasi: 1. Introdurre e posizionare; 2. Collegare le tubazioni; 3. Prova di pressione; 4. Alimentazione e comando; 5. Messa in servizio.</td>
</tr>
<tr>
<td>METHOD-MEP-FLOOR-DRAIN</td>
<td></td>
<td class="pbs-lang-col" data-lang="de" data-field="label">Bodenablauf</td>
<td class="pbs-lang-col" data-lang="de" data-field="definition">Bodenablauf in Decke oder Unterlagsboden versetzt, an die Entwässerung angeschlossen, in die Abdichtung eingebunden und mit Rost versehen.</td>
<td class="pbs-lang-col" data-lang="de" data-field="scope_note">Schritte: 1. Ablaufkörper versetzen; 2. Dichtheitsprüfung; 3. In Abdichtung einbinden; 4. Rost montieren.</td>
<td class="pbs-lang-col" data-lang="en" data-field="label">Floor drain</td>
<td class="pbs-lang-col" data-lang="en" data-field="definition">Floor drain set in the slab or screed, connected to the drain, sealed into the waterproofing, and fitted with its grating.</td>
<td class="pbs-lang-col" data-lang="en" data-field="scope_note">Steps: 1. Set drain body; 2. Leak test; 3. Seal into waterproofing; 4. Fit grating.</td>
<td class="pbs-lang-col" data-lang="fr" data-field="label">Avaloir de sol</td>
<td class="pbs-lang-col" data-lang="fr" data-field="definition">Avaloir de sol posé dans la dalle ou la chape, raccordé à l&#x27;évacuation, intégré à l&#x27;étanchéité et équipé de sa grille.</td>
<td class="pbs-lang-col" data-lang="fr" data-field="scope_note">Étapes: 1. Poser le corps d&#x27;avaloir; 2. Essai d&#x27;étanchéité; 3. Intégrer à l&#x27;étanchéité; 4. Monter la grille.</td>
<td class="pbs-lang-col" data-lang="it" data-field="label">Scarico a pavimento</td>
<td class="pbs-lang-col" data-lang="it" data-field="definition">Scarico a pavimento posato nella soletta o nel massetto, collegato allo scarico, integrato nell&#x27;impermeabilizzazione e fornito di griglia.</td>
<td class="pbs-lang-col" data-lang="it" data-field="scope_note">Fasi: 1. Posizionare il corpo scarico; 2. Prova di tenuta; 3. Integrare nell&#x27;impermeabilizzazione; 4. Montare la griglia.</td>
</tr>
<tr>
<td>METHOD-MEP-FREE-COOLER</td>
<td></td>
<td class="pbs-lang-col" data-lang="de" data-field="label">Freecooler</td>
<td class="pbs-lang-col" data-lang="de" data-field="definition">Rückkühler auf dem Dach aufgestellt und mit Glykolgemisch an den Kühlkreis angeschlossen.</td>
<td class="pbs-lang-col" data-lang="de" data-field="scope_note">Schritte: 1. Einbringen und aufstellen; 2. Rohrleitungen anschliessen; 3. Druckprobe; 4. Spülen, füllen und dämmen; 5. Stromversorgung und Steuerung; 6. Inbetriebnahme.</td>
<td class="pbs-lang-col" data-lang="en" data-field="label">Free cooler</td>
<td class="pbs-lang-col" data-lang="en" data-field="definition">Dry cooler set on the roof and connected to the cooling circuit with a glycol mixture.</td>
<td class="pbs-lang-col" data-lang="en" data-field="scope_note">Steps: 1. Bring in and set; 2. Connect pipework; 3. Pressure test; 4. Flush, fill, and insulate; 5. Power and controls; 6. Commissioning.</td>
<td class="pbs-lang-col" data-lang="fr" data-field="label">Free cooler</td>
<td class="pbs-lang-col" data-lang="fr" data-field="definition">Aéroréfrigérant placé en toiture et raccordé au circuit de refroidissement avec mélange glycolé.</td>
<td class="pbs-lang-col" data-lang="fr" data-field="scope_note">Étapes: 1. Amener et poser; 2. Raccorder les tuyauteries; 3. Essai de pression; 4. Rincer, remplir et isoler; 5. Alimentation et commande; 6. Mise en service.</td>
<td class="pbs-lang-col" data-lang="it" data-field="label">Free cooler</td>
<td class="pbs-lang-col" data-lang="it" data-field="definition">Refrigeratore a secco posizionato sul tetto e collegato al circuito di raffreddamento con miscela glicole.</td>
<td class="pbs-lang-col" data-lang="it" data-field="scope_note">Fasi: 1. Introdurre e posizionare; 2. Collegare le tubazioni; 3. Prova di pressione; 4. Sciacquare, riempire e isolare; 5. Alimentazione e comando; 6. Messa in servizio.</td>
</tr>
<tr>
<td>METHOD-MEP-GAS-OUTLET</td>
<td></td>
<td class="pbs-lang-col" data-lang="de" data-field="label">Gasentnahmestelle</td>
<td class="pbs-lang-col" data-lang="de" data-field="definition">Gasentnahmeventil am Ende einer Gasleitung, auf Dichtheit geprüft und für den Geräteanschluss freigegeben.</td>
<td class="pbs-lang-col" data-lang="de" data-field="scope_note">Schritte: 1. Rohinstallation; 2. Gasdichtheitsprüfung; 3. Entnahmeventil montieren; 4. Funktionsprüfung.</td>
<td class="pbs-lang-col" data-lang="en" data-field="label">Gas outlet valve</td>
<td class="pbs-lang-col" data-lang="en" data-field="definition">Gas outlet valve at the end of a gas branch, tightness tested and released for connection of the appliance.</td>
<td class="pbs-lang-col" data-lang="en" data-field="scope_note">Steps: 1. Rough-in; 2. Gas tightness test; 3. Fit outlet valve; 4. Function test.</td>
<td class="pbs-lang-col" data-lang="fr" data-field="label">Prise de gaz</td>
<td class="pbs-lang-col" data-lang="fr" data-field="definition">Vanne de prise de gaz en extrémité d&#x27;une dérivation gaz, contrôlée pour l&#x27;étanchéité et libérée pour le raccordement de l&#x27;appareil.</td>
<td class="pbs-lang-col" data-lang="fr" data-field="scope_note">Étapes: 1. Préinstallation; 2. Essai d&#x27;étanchéité gaz; 3. Monter la vanne de prise; 4. Essai de fonctionnement.</td>
<td class="pbs-lang-col" data-lang="it" data-field="label">Presa gas</td>
<td class="pbs-lang-col" data-lang="it" data-field="definition">Valvola di presa gas all&#x27;estremità di una derivazione gas, controllata per la tenuta e rilasciata per il collegamento dell&#x27;apparecchio.</td>
<td class="pbs-lang-col" data-lang="it" data-field="scope_note">Fasi: 1. Preinstallazione; 2. Prova di tenuta gas; 3. Montare la valvola di presa; 4. Prova di funzionamento.</td>
</tr>
<tr>
<td>METHOD-MEP-GAS-REGULATOR</td>
<td></td>
<td class="pbs-lang-col" data-lang="de" data-field="label">Gasdruckregler</td>
<td class="pbs-lang-col" data-lang="de" data-field="definition">Gasdruckregler beim Gashausanschluss mit Hauptabsperrarmatur und Zähler montiert.</td>
<td class="pbs-lang-col" data-lang="de" data-field="scope_note">Schritte: 1. Regler montieren; 2. Rohrleitungen anschliessen; 3. Gasdichtheitsprüfung; 4. Inbetriebnahme.</td>
<td class="pbs-lang-col" data-lang="en" data-field="label">Gas pressure regulator</td>
<td class="pbs-lang-col" data-lang="en" data-field="definition">Gas pressure regulator mounted at the gas service entry with main shut-off valve and meter.</td>
<td class="pbs-lang-col" data-lang="en" data-field="scope_note">Steps: 1. Mount regulator; 2. Connect pipework; 3. Gas tightness test; 4. Commissioning.</td>
<td class="pbs-lang-col" data-lang="fr" data-field="label">Détendeur de gaz</td>
<td class="pbs-lang-col" data-lang="fr" data-field="definition">Détendeur de gaz monté au branchement gaz avec vanne d&#x27;arrêt principale et compteur.</td>
<td class="pbs-lang-col" data-lang="fr" data-field="scope_note">Étapes: 1. Monter le détendeur; 2. Raccorder les tuyauteries; 3. Essai d&#x27;étanchéité gaz; 4. Mise en service.</td>
<td class="pbs-lang-col" data-lang="it" data-field="label">Riduttore di pressione gas</td>
<td class="pbs-lang-col" data-lang="it" data-field="definition">Riduttore di pressione gas montato all&#x27;allaccio gas con valvola di intercettazione principale e contatore.</td>
<td class="pbs-lang-col" data-lang="it" data-field="scope_note">Fasi: 1. Montare il riduttore; 2. Collegare le tubazioni; 3. Prova di tenuta gas; 4. Messa in servizio.</td>
</tr>
<tr>
<td>METHOD-MEP-GREASE-SEPARATOR</td>
<td></td>
<td class="pbs-lang-col" data-lang="de" data-field="label">Fettabscheider</td>
<td class="pbs-lang-col" data-lang="de" data-field="definition">Fettabscheider im Erdreich oder im Untergeschoss eingebaut und zwischen Küchenentwässerung und Kanalisation geschaltet.</td>
<td class="pbs-lang-col" data-lang="de" data-field="scope_note">Schritte: 1. Einbringen und aufstellen; 2. Rohrleitungen anschliessen; 3. Dichtheitsprüfung; 4. Inbetriebnahme.</td>
<td class="pbs-lang-col" data-lang="en" data-field="label">Grease separator</td>
<td class="pbs-lang-col" data-lang="en" data-field="definition">Grease separator set in the ground or in the basement and connected between kitchen drainage and sewer.</td>
<td class="pbs-lang-col" data-lang="en" data-field="scope_note">Steps: 1. Bring in and set; 2. Connect pipework; 3. Leak test; 4. Commissioning.</td>
<td class="pbs-lang-col" data-lang="fr" data-field="label">Séparateur à graisses</td>
<td class="pbs-lang-col" data-lang="fr" data-field="definition">Séparateur à graisses placé en terre ou en sous-sol et intercalé entre l&#x27;évacuation de cuisine et l&#x27;égout.</td>
<td class="pbs-lang-col" data-lang="fr" data-field="scope_note">Étapes: 1. Amener et poser; 2. Raccorder les tuyauteries; 3. Essai d&#x27;étanchéité; 4. Mise en service.</td>
<td class="pbs-lang-col" data-lang="it" data-field="label">Separatore di grassi</td>
<td class="pbs-lang-col" data-lang="it" data-field="definition">Separatore di grassi posizionato nel terreno o nel piano interrato e intercalato tra lo scarico cucina e la fognatura.</td>
<td class="pbs-lang-col" data-lang="it" data-field="scope_note">Fasi: 1. Introdurre e posizionare; 2. Collegare le tubazioni; 3. Prova di tenuta; 4. Messa in servizio.</td>
</tr>
<tr>
<td>METHOD-MEP-HEAT-PUMP-AIR</td>
<td></td>
<td class="pbs-lang-col" data-lang="de" data-field="label">Luft-Wasser-Wärmepumpe</td>
<td class="pbs-lang-col" data-lang="de" data-field="definition">Luft-Wasser-Wärmepumpe innen oder aussen aufgestellt und an Heizung, Kondensatablauf, Strom und Steuerung angeschlossen.</td>
<td class="pbs-lang-col" data-lang="de" data-field="scope_note">Schritte: 1. Einbringen und aufstellen; 2. Rohrleitungen anschliessen; 3. Druckprobe; 4. Spülen, füllen und dämmen; 5. Stromversorgung und Steuerung; 6. Inbetriebnahme.</td>
<td class="pbs-lang-col" data-lang="en" data-field="label">Air-source heat pump</td>
<td class="pbs-lang-col" data-lang="en" data-field="definition">Air-to-water heat pump set indoors or outdoors and connected to the heating system, condensate drain, power, and controls.</td>
<td class="pbs-lang-col" data-lang="en" data-field="scope_note">Steps: 1. Bring in and set; 2. Connect pipework; 3. Pressure test; 4. Flush, fill, and insulate; 5. Power and controls; 6. Commissioning.</td>
<td class="pbs-lang-col" data-lang="fr" data-field="label">Pompe à chaleur air-eau</td>
<td class="pbs-lang-col" data-lang="fr" data-field="definition">Pompe à chaleur air-eau placée à l&#x27;intérieur ou à l&#x27;extérieur et raccordée au chauffage, à l&#x27;évacuation des condensats, à l&#x27;alimentation et à la commande.</td>
<td class="pbs-lang-col" data-lang="fr" data-field="scope_note">Étapes: 1. Amener et poser; 2. Raccorder les tuyauteries; 3. Essai de pression; 4. Rincer, remplir et isoler; 5. Alimentation et commande; 6. Mise en service.</td>
<td class="pbs-lang-col" data-lang="it" data-field="label">Pompa di calore aria-acqua</td>
<td class="pbs-lang-col" data-lang="it" data-field="definition">Pompa di calore aria-acqua posizionata all&#x27;interno o all&#x27;esterno e collegata al riscaldamento, allo scarico condensa, all&#x27;alimentazione e al comando.</td>
<td class="pbs-lang-col" data-lang="it" data-field="scope_note">Fasi: 1. Introdurre e posizionare; 2. Collegare le tubazioni; 3. Prova di pressione; 4. Sciacquare, riempire e isolare; 5. Alimentazione e comando; 6. Messa in servizio.</td>
</tr>
<tr>
<td>METHOD-MEP-HEAT-PUMP-GROUND</td>
<td></td>
<td class="pbs-lang-col" data-lang="de" data-field="label">Sole-Wasser-Wärmepumpe</td>
<td class="pbs-lang-col" data-lang="de" data-field="definition">Sole-Wasser-Wärmepumpe, angeschlossen an Erdwärmesonden und Heizung.</td>
<td class="pbs-lang-col" data-lang="de" data-field="scope_note">Schritte: 1. Erdwärmesonden bohren; 2. Einbringen und aufstellen; 3. Rohrleitungen anschliessen; 4. Druckprobe; 5. Spülen, füllen und dämmen; 6. Stromversorgung und Steuerung; 7. Inbetriebnahme.</td>
<td class="pbs-lang-col" data-lang="en" data-field="label">Ground-source heat pump</td>
<td class="pbs-lang-col" data-lang="en" data-field="definition">Brine-to-water heat pump connected to borehole heat exchangers and the heating system.</td>
<td class="pbs-lang-col" data-lang="en" data-field="scope_note">Steps: 1. Drill borehole heat exchangers; 2. Bring in and set; 3. Connect pipework; 4. Pressure test; 5. Flush, fill, and insulate; 6. Power and controls; 7. Commissioning.</td>
<td class="pbs-lang-col" data-lang="fr" data-field="label">Pompe à chaleur saumure-eau</td>
<td class="pbs-lang-col" data-lang="fr" data-field="definition">Pompe à chaleur saumure-eau raccordée aux sondes géothermiques et au chauffage.</td>
<td class="pbs-lang-col" data-lang="fr" data-field="scope_note">Étapes: 1. Forer les sondes géothermiques; 2. Amener et poser; 3. Raccorder les tuyauteries; 4. Essai de pression; 5. Rincer, remplir et isoler; 6. Alimentation et commande; 7. Mise en service.</td>
<td class="pbs-lang-col" data-lang="it" data-field="label">Pompa di calore salamoia-acqua</td>
<td class="pbs-lang-col" data-lang="it" data-field="definition">Pompa di calore salamoia-acqua collegata alle sonde geotermiche e al riscaldamento.</td>
<td class="pbs-lang-col" data-lang="it" data-field="scope_note">Fasi: 1. Perforare le sonde geotermiche; 2. Introdurre e posizionare; 3. Collegare le tubazioni; 4. Prova di pressione; 5. Sciacquare, riempire e isolare; 6. Alimentazione e comando; 7. Messa in servizio.</td>
</tr>
<tr>
<td>METHOD-MEP-HEAT-PUMP-WATER</td>
<td></td>
<td class="pbs-lang-col" data-lang="de" data-field="label">Wasser-Wasser-Wärmepumpe</td>
<td class="pbs-lang-col" data-lang="de" data-field="definition">Wasser-Wasser-Wärmepumpe, die Grund- oder Oberflächenwasser über Förder- und Rückgabebrunnen nutzt.</td>
<td class="pbs-lang-col" data-lang="de" data-field="scope_note">Schritte: 1. Brunnen erstellen; 2. Einbringen und aufstellen; 3. Rohrleitungen anschliessen; 4. Druckprobe; 5. Spülen, füllen und dämmen; 6. Stromversorgung und Steuerung; 7. Inbetriebnahme.</td>
<td class="pbs-lang-col" data-lang="en" data-field="label">Water-source heat pump</td>
<td class="pbs-lang-col" data-lang="en" data-field="definition">Water-to-water heat pump using groundwater or surface water through a supply and return well.</td>
<td class="pbs-lang-col" data-lang="en" data-field="scope_note">Steps: 1. Build wells; 2. Bring in and set; 3. Connect pipework; 4. Pressure test; 5. Flush, fill, and insulate; 6. Power and controls; 7. Commissioning.</td>
<td class="pbs-lang-col" data-lang="fr" data-field="label">Pompe à chaleur eau-eau</td>
<td class="pbs-lang-col" data-lang="fr" data-field="definition">Pompe à chaleur eau-eau utilisant l&#x27;eau souterraine ou de surface via un puits de captage et de restitution.</td>
<td class="pbs-lang-col" data-lang="fr" data-field="scope_note">Étapes: 1. Réaliser les puits; 2. Amener et poser; 3. Raccorder les tuyauteries; 4. Essai de pression; 5. Rincer, remplir et isoler; 6. Alimentation et commande; 7. Mise en service.</td>
<td class="pbs-lang-col" data-lang="it" data-field="label">Pompa di calore acqua-acqua</td>
<td class="pbs-lang-col" data-lang="it" data-field="definition">Pompa di calore acqua-acqua che utilizza acqua di falda o superficiale tramite pozzo di prelievo e di restituzione.</td>
<td class="pbs-lang-col" data-lang="it" data-field="scope_note">Fasi: 1. Realizzare i pozzi; 2. Introdurre e posizionare; 3. Collegare le tubazioni; 4. Prova di pressione; 5. Sciacquare, riempire e isolare; 6. Alimentazione e comando; 7. Messa in servizio.</td>
</tr>
<tr>
<td>METHOD-MEP-HOSE-REEL</td>
<td></td>
<td class="pbs-lang-col" data-lang="de" data-field="label">Wandhydrant</td>
<td class="pbs-lang-col" data-lang="de" data-field="definition">Wandhydrantenschrank, an die Löschwasserversorgung angeschlossen, auf Durchfluss und Druck geprüft und signalisiert.</td>
<td class="pbs-lang-col" data-lang="de" data-field="scope_note">Schritte: 1. Schrank setzen; 2. Rohinstallation; 3. Druckprobe; 4. Durchflussprüfung und Signalisation.</td>
<td class="pbs-lang-col" data-lang="en" data-field="label">Hose reel</td>
<td class="pbs-lang-col" data-lang="en" data-field="definition">Hose reel cabinet connected to the fire-fighting water supply, tested for flow and pressure, and signed.</td>
<td class="pbs-lang-col" data-lang="en" data-field="scope_note">Steps: 1. Set cabinet; 2. Rough-in; 3. Pressure test; 4. Flow test and signage.</td>
<td class="pbs-lang-col" data-lang="fr" data-field="label">Hydrant mural</td>
<td class="pbs-lang-col" data-lang="fr" data-field="definition">Armoire d&#x27;hydrant mural raccordée à l&#x27;alimentation en eau d&#x27;extinction, contrôlée en débit et pression, et signalisée.</td>
<td class="pbs-lang-col" data-lang="fr" data-field="scope_note">Étapes: 1. Poser l&#x27;armoire; 2. Préinstallation; 3. Essai de pression; 4. Essai de débit et signalisation.</td>
<td class="pbs-lang-col" data-lang="it" data-field="label">Idrante a muro</td>
<td class="pbs-lang-col" data-lang="it" data-field="definition">Armadio idrante a muro collegato all&#x27;alimentazione acqua antincendio, controllato per portata e pressione, e segnalato.</td>
<td class="pbs-lang-col" data-lang="it" data-field="scope_note">Fasi: 1. Posizionare l&#x27;armadio; 2. Preinstallazione; 3. Prova di pressione; 4. Prova di portata e segnaletica.</td>
</tr>
<tr>
<td>METHOD-MEP-LIFTING-STATION</td>
<td></td>
<td class="pbs-lang-col" data-lang="de" data-field="label">Hebeanlage</td>
<td class="pbs-lang-col" data-lang="de" data-field="definition">Abwasserhebeanlage unterhalb der Rückstauebene, die über eine Rückstauschleife in die Kanalisation fördert.</td>
<td class="pbs-lang-col" data-lang="de" data-field="scope_note">Schritte: 1. Einbringen und aufstellen; 2. Rohrleitungen anschliessen; 3. Dichtheitsprüfung; 4. Stromversorgung und Steuerung; 5. Inbetriebnahme.</td>
<td class="pbs-lang-col" data-lang="en" data-field="label">Lifting station</td>
<td class="pbs-lang-col" data-lang="en" data-field="definition">Wastewater lifting station set below the backflow level, discharging over a backflow loop into the sewer.</td>
<td class="pbs-lang-col" data-lang="en" data-field="scope_note">Steps: 1. Bring in and set; 2. Connect pipework; 3. Leak test; 4. Power and controls; 5. Commissioning.</td>
<td class="pbs-lang-col" data-lang="fr" data-field="label">Poste de relevage</td>
<td class="pbs-lang-col" data-lang="fr" data-field="definition">Poste de relevage des eaux usées situé sous le niveau de refoulement, refoulant via une boucle anti-retour vers l&#x27;égout.</td>
<td class="pbs-lang-col" data-lang="fr" data-field="scope_note">Étapes: 1. Amener et poser; 2. Raccorder les tuyauteries; 3. Essai d&#x27;étanchéité; 4. Alimentation et commande; 5. Mise en service.</td>
<td class="pbs-lang-col" data-lang="it" data-field="label">Stazione di sollevamento</td>
<td class="pbs-lang-col" data-lang="it" data-field="definition">Stazione di sollevamento acque reflue sotto il livello di riflusso, che scarica tramite anello antireflusso nella fognatura.</td>
<td class="pbs-lang-col" data-lang="it" data-field="scope_note">Fasi: 1. Introdurre e posizionare; 2. Collegare le tubazioni; 3. Prova di tenuta; 4. Alimentazione e comando; 5. Messa in servizio.</td>
</tr>
<tr>
<td>METHOD-MEP-LIGHT-FIXTURE</td>
<td></td>
<td class="pbs-lang-col" data-lang="de" data-field="label">Leuchte</td>
<td class="pbs-lang-col" data-lang="de" data-field="definition">Decken- oder Wandleuchte an einem Lichtstromkreis, nach der Deckenoberfläche montiert.</td>
<td class="pbs-lang-col" data-lang="de" data-field="scope_note">Schritte: 1. Rohinstallation; 2. Leuchte montieren; 3. Erstprüfung.</td>
<td class="pbs-lang-col" data-lang="en" data-field="label">Light fixture</td>
<td class="pbs-lang-col" data-lang="en" data-field="definition">Ceiling or wall luminaire connected to a lighting circuit and fitted after the ceiling finish.</td>
<td class="pbs-lang-col" data-lang="en" data-field="scope_note">Steps: 1. Rough-in; 2. Fit luminaire; 3. Initial verification.</td>
<td class="pbs-lang-col" data-lang="fr" data-field="label">Luminaire</td>
<td class="pbs-lang-col" data-lang="fr" data-field="definition">Luminaire de plafond ou de mur raccordé à un circuit d&#x27;éclairage et monté après le revêtement de plafond.</td>
<td class="pbs-lang-col" data-lang="fr" data-field="scope_note">Étapes: 1. Préinstallation; 2. Monter le luminaire; 3. Vérification initiale.</td>
<td class="pbs-lang-col" data-lang="it" data-field="label">Apparecchio di illuminazione</td>
<td class="pbs-lang-col" data-lang="it" data-field="definition">Apparecchio a soffitto o a parete collegato a un circuito di illuminazione e montato dopo la finitura del soffitto.</td>
<td class="pbs-lang-col" data-lang="it" data-field="scope_note">Fasi: 1. Preinstallazione; 2. Montare il luminare; 3. Verifica iniziale.</td>
</tr>
<tr>
<td>METHOD-MEP-MAIN-DISTRIBUTION-BOARD</td>
<td></td>
<td class="pbs-lang-col" data-lang="de" data-field="label">Hauptverteilung</td>
<td class="pbs-lang-col" data-lang="de" data-field="definition">Niederspannungs-Hauptverteilung im Elektroraum aufgestellt und an Hausanschluss und Abgänge angeschlossen.</td>
<td class="pbs-lang-col" data-lang="de" data-field="scope_note">Schritte: 1. Einbringen und aufstellen; 2. Kabel anschliessen; 3. Erstprüfung; 4. Einschalten und übergeben.</td>
<td class="pbs-lang-col" data-lang="en" data-field="label">Main distribution board</td>
<td class="pbs-lang-col" data-lang="en" data-field="definition">Main low-voltage distribution board set in the electrical room and connected to the service entry and outgoing feeders.</td>
<td class="pbs-lang-col" data-lang="en" data-field="scope_note">Steps: 1. Bring in and set; 2. Terminate cables; 3. Initial verification; 4. Energise and hand over.</td>
<td class="pbs-lang-col" data-lang="fr" data-field="label">Tableau principal</td>
<td class="pbs-lang-col" data-lang="fr" data-field="definition">Tableau principal basse tension placé dans le local électrique et raccordé au branchement et aux départs.</td>
<td class="pbs-lang-col" data-lang="fr" data-field="scope_note">Étapes: 1. Amener et poser; 2. Raccorder les câbles; 3. Vérification initiale; 4. Mettre sous tension et remettre.</td>
<td class="pbs-lang-col" data-lang="it" data-field="label">Quadro principale</td>
<td class="pbs-lang-col" data-lang="it" data-field="definition">Quadro principale di bassa tensione posizionato nel locale elettrico e collegato all&#x27;allaccio e alle uscite.</td>
<td class="pbs-lang-col" data-lang="it" data-field="scope_note">Fasi: 1. Introdurre e posizionare; 2. Collegare i cavi; 3. Verifica iniziale; 4. Mettere in tensione e consegnare.</td>
</tr>
<tr>
<td>METHOD-MEP-NETWORK-RACK</td>
<td></td>
<td class="pbs-lang-col" data-lang="de" data-field="label">Netzwerkrack und Switch</td>
<td class="pbs-lang-col" data-lang="de" data-field="definition">Netzwerkrack im Technikraum aufgestellt, aktive Switches montiert, versorgt und konfiguriert.</td>
<td class="pbs-lang-col" data-lang="de" data-field="scope_note">Schritte: 1. Rack aufstellen; 2. Switches montieren; 3. Patchen und konfigurieren.</td>
<td class="pbs-lang-col" data-lang="en" data-field="label">Network rack and switch</td>
<td class="pbs-lang-col" data-lang="en" data-field="definition">Network rack set in the communications room with active switches mounted, powered, and configured.</td>
<td class="pbs-lang-col" data-lang="en" data-field="scope_note">Steps: 1. Set rack; 2. Mount switches; 3. Patch and configure.</td>
<td class="pbs-lang-col" data-lang="fr" data-field="label">Baie réseau et switch</td>
<td class="pbs-lang-col" data-lang="fr" data-field="definition">Baie réseau placée dans le local technique, switches actifs montés, alimentés et configurés.</td>
<td class="pbs-lang-col" data-lang="fr" data-field="scope_note">Étapes: 1. Poser la baie; 2. Monter les switches; 3. Brasser et configurer.</td>
<td class="pbs-lang-col" data-lang="it" data-field="label">Rack di rete e switch</td>
<td class="pbs-lang-col" data-lang="it" data-field="definition">Rack di rete posizionato nel locale tecnico, switch attivi montati, alimentati e configurati.</td>
<td class="pbs-lang-col" data-lang="it" data-field="scope_note">Fasi: 1. Posizionare il rack; 2. Montare gli switch; 3. Patchare e configurare.</td>
</tr>
<tr>
<td>METHOD-MEP-PATCH-PANEL</td>
<td></td>
<td class="pbs-lang-col" data-lang="de" data-field="label">Patchpanel</td>
<td class="pbs-lang-col" data-lang="de" data-field="definition">Patchpanel im Rack montiert, horizontale Kabel aufgelegt und Übertragungsstrecken gemessen.</td>
<td class="pbs-lang-col" data-lang="de" data-field="scope_note">Schritte: 1. Panel montieren; 2. Kabel auflegen; 3. Strecken messen.</td>
<td class="pbs-lang-col" data-lang="en" data-field="label">Patch panel</td>
<td class="pbs-lang-col" data-lang="en" data-field="definition">Patch panel mounted in the rack with horizontal cables terminated and permanent links certified.</td>
<td class="pbs-lang-col" data-lang="en" data-field="scope_note">Steps: 1. Mount panel; 2. Terminate cables; 3. Certify links.</td>
<td class="pbs-lang-col" data-lang="fr" data-field="label">Panneau de brassage</td>
<td class="pbs-lang-col" data-lang="fr" data-field="definition">Panneau de brassage monté dans le rack, câbles horizontaux raccordés et liaisons permanentes certifiées.</td>
<td class="pbs-lang-col" data-lang="fr" data-field="scope_note">Étapes: 1. Monter le panneau; 2. Poser les câbles; 3. Certifier les liaisons.</td>
<td class="pbs-lang-col" data-lang="it" data-field="label">Pannello di permutazione</td>
<td class="pbs-lang-col" data-lang="it" data-field="definition">Pannello di permutazione montato nel rack, cavi orizzontali terminati e collegamenti permanenti certificati.</td>
<td class="pbs-lang-col" data-lang="it" data-field="scope_note">Fasi: 1. Montare il pannello; 2. Posare i cavi; 3. Certificare i collegamenti.</td>
</tr>
<tr>
<td>METHOD-MEP-PRESSURE-BOOSTER</td>
<td></td>
<td class="pbs-lang-col" data-lang="de" data-field="label">Druckerhöhungsanlage</td>
<td class="pbs-lang-col" data-lang="de" data-field="definition">Druckerhöhungsanlage für Trinkwasser beim Hausanschluss aufgestellt und ans Verteilnetz angeschlossen.</td>
<td class="pbs-lang-col" data-lang="de" data-field="scope_note">Schritte: 1. Einbringen und aufstellen; 2. Rohrleitungen anschliessen; 3. Druckprobe; 4. Spülen, füllen und dämmen; 5. Stromversorgung und Steuerung; 6. Inbetriebnahme.</td>
<td class="pbs-lang-col" data-lang="en" data-field="label">Pressure booster</td>
<td class="pbs-lang-col" data-lang="en" data-field="definition">Drinking water pressure booster set at the service entry and connected to the supply network.</td>
<td class="pbs-lang-col" data-lang="en" data-field="scope_note">Steps: 1. Bring in and set; 2. Connect pipework; 3. Pressure test; 4. Flush, fill, and insulate; 5. Power and controls; 6. Commissioning.</td>
<td class="pbs-lang-col" data-lang="fr" data-field="label">Surpresseur</td>
<td class="pbs-lang-col" data-lang="fr" data-field="definition">Surpresseur d&#x27;eau potable placé au branchement et raccordé au réseau de distribution.</td>
<td class="pbs-lang-col" data-lang="fr" data-field="scope_note">Étapes: 1. Amener et poser; 2. Raccorder les tuyauteries; 3. Essai de pression; 4. Rincer, remplir et isoler; 5. Alimentation et commande; 6. Mise en service.</td>
<td class="pbs-lang-col" data-lang="it" data-field="label">Gruppo di aumento di pressione</td>
<td class="pbs-lang-col" data-lang="it" data-field="definition">Gruppo di aumento di pressione per acqua potabile posizionato all&#x27;allaccio e collegato alla rete di distribuzione.</td>
<td class="pbs-lang-col" data-lang="it" data-field="scope_note">Fasi: 1. Introdurre e posizionare; 2. Collegare le tubazioni; 3. Prova di pressione; 4. Sciacquare, riempire e isolare; 5. Alimentazione e comando; 6. Messa in servizio.</td>
</tr>
<tr>
<td>METHOD-MEP-RADIATOR</td>
<td></td>
<td class="pbs-lang-col" data-lang="de" data-field="label">Heizkörper</td>
<td class="pbs-lang-col" data-lang="de" data-field="definition">Platten- oder Röhrenradiator an der fertigen Wand montiert, an den Heizkreis angeschlossen und hydraulisch abgeglichen.</td>
<td class="pbs-lang-col" data-lang="de" data-field="scope_note">Schritte: 1. Rohinstallation; 2. Druckprobe; 3. Heizkörper montieren; 4. Füllen und abgleichen.</td>
<td class="pbs-lang-col" data-lang="en" data-field="label">Radiator</td>
<td class="pbs-lang-col" data-lang="en" data-field="definition">Panel or column radiator hung on the finished wall, connected to the heating circuit, and hydraulically balanced.</td>
<td class="pbs-lang-col" data-lang="en" data-field="scope_note">Steps: 1. Rough-in; 2. Pressure test; 3. Hang radiator; 4. Fill and balance.</td>
<td class="pbs-lang-col" data-lang="fr" data-field="label">Radiateur</td>
<td class="pbs-lang-col" data-lang="fr" data-field="definition">Radiateur à panneaux ou à colonnes accroché au mur fini, raccordé au circuit de chauffage et équilibré hydrauliquement.</td>
<td class="pbs-lang-col" data-lang="fr" data-field="scope_note">Étapes: 1. Préinstallation; 2. Essai de pression; 3. Accrocher le radiateur; 4. Remplir et équilibrer.</td>
<td class="pbs-lang-col" data-lang="it" data-field="label">Radiatore</td>
<td class="pbs-lang-col" data-lang="it" data-field="definition">Radiatore a pannelli o a colonne appeso alla parete finita, collegato al circuito di riscaldamento e bilanciato idraulicamente.</td>
<td class="pbs-lang-col" data-lang="it" data-field="scope_note">Fasi: 1. Preinstallazione; 2. Prova di pressione; 3. Appendere il radiatore; 4. Riempire e bilanciare.</td>
</tr>
<tr>
<td>METHOD-MEP-SENSOR-ACTUATOR</td>
<td></td>
<td class="pbs-lang-col" data-lang="de" data-field="label">Sensor oder Aktor</td>
<td class="pbs-lang-col" data-lang="de" data-field="definition">Raum- oder Feldsensor bzw. Aktor am KNX- oder BACnet-Bus, adressiert und Datenpunkt für Datenpunkt geprüft.</td>
<td class="pbs-lang-col" data-lang="de" data-field="scope_note">Schritte: 1. Rohinstallation; 2. Gerät montieren; 3. Adressieren und parametrieren; 4. Datenpunkttest.</td>
<td class="pbs-lang-col" data-lang="en" data-field="label">Sensor or actuator</td>
<td class="pbs-lang-col" data-lang="en" data-field="definition">Room or field sensor or actuator wired to the KNX or BACnet bus, addressed, and tested data point by data point.</td>
<td class="pbs-lang-col" data-lang="en" data-field="scope_note">Steps: 1. Rough-in; 2. Fit device; 3. Address and parametrise; 4. Data point test.</td>
<td class="pbs-lang-col" data-lang="fr" data-field="label">Capteur ou actionneur</td>
<td class="pbs-lang-col" data-lang="fr" data-field="definition">Capteur ou actionneur de pièce ou de terrain câblé sur le bus KNX ou BACnet, adressé et contrôlé point de données par point de données.</td>
<td class="pbs-lang-col" data-lang="fr" data-field="scope_note">Étapes: 1. Préinstallation; 2. Monter l&#x27;appareil; 3. Adresser et paramétrer; 4. Essai des points de données.</td>
<td class="pbs-lang-col" data-lang="it" data-field="label">Sensore o attuatore</td>
<td class="pbs-lang-col" data-lang="it" data-field="definition">Sensore o attuatore ambiente o di campo cablato sul bus KNX o BACnet, indirizzato e controllato punto dati per punto dati.</td>
<td class="pbs-lang-col" data-lang="it" data-field="scope_note">Fasi: 1. Preinstallazione; 2. Montare l&#x27;apparecchio; 3. Indirizzare e parametrizzare; 4. Prova dei punti dati.</td>
</tr>
<tr>
<td>METHOD-MEP-SERVER</td>
<td></td>
<td class="pbs-lang-col" data-lang="de" data-field="label">Server</td>
<td class="pbs-lang-col" data-lang="de" data-field="definition">Server in einem Rack im gekühlten Serverraum montiert, über gesicherte Stromkreise versorgt und ans Netz angeschlossen.</td>
<td class="pbs-lang-col" data-lang="de" data-field="scope_note">Schritte: 1. Server montieren; 2. Strom und Netzwerk anschliessen; 3. Inbetriebnahme.</td>
<td class="pbs-lang-col" data-lang="en" data-field="label">Server</td>
<td class="pbs-lang-col" data-lang="en" data-field="definition">Server mounted in a rack in a cooled server room, powered from protected circuits and connected to the network.</td>
<td class="pbs-lang-col" data-lang="en" data-field="scope_note">Steps: 1. Mount server; 2. Connect power and network; 3. Commissioning.</td>
<td class="pbs-lang-col" data-lang="fr" data-field="label">Serveur</td>
<td class="pbs-lang-col" data-lang="fr" data-field="definition">Serveur monté dans une baie en salle serveurs climatisée, alimenté par circuits protégés et raccordé au réseau.</td>
<td class="pbs-lang-col" data-lang="fr" data-field="scope_note">Étapes: 1. Monter le serveur; 2. Raccorder alimentation et réseau; 3. Mise en service.</td>
<td class="pbs-lang-col" data-lang="it" data-field="label">Server</td>
<td class="pbs-lang-col" data-lang="it" data-field="definition">Server montato in un rack in sala server climatizzata, alimentato da circuiti protetti e collegato alla rete.</td>
<td class="pbs-lang-col" data-lang="it" data-field="scope_note">Fasi: 1. Montare il server; 2. Collegare alimentazione e rete; 3. Messa in servizio.</td>
</tr>
<tr>
<td>METHOD-MEP-SHOWER</td>
<td></td>
<td class="pbs-lang-col" data-lang="de" data-field="label">Dusche</td>
<td class="pbs-lang-col" data-lang="de" data-field="definition">Dusche mit Unterputz-Grundkörper in der Wand, in die Abdichtung eingebunden und nach dem Plattenbelag montiert.</td>
<td class="pbs-lang-col" data-lang="de" data-field="scope_note">Schritte: 1. Rohinstallation; 2. Druckprobe; 3. In Abdichtung einbinden; 4. Apparat montieren; 5. Spülen und Funktionsprüfung.</td>
<td class="pbs-lang-col" data-lang="en" data-field="label">Shower</td>
<td class="pbs-lang-col" data-lang="en" data-field="definition">Shower with concealed mixer body set in the wall, sealed into the waterproofing, and fitted after tiling.</td>
<td class="pbs-lang-col" data-lang="en" data-field="scope_note">Steps: 1. Rough-in; 2. Pressure test; 3. Seal into waterproofing; 4. Fit fixture; 5. Flush and function test.</td>
<td class="pbs-lang-col" data-lang="fr" data-field="label">Douche</td>
<td class="pbs-lang-col" data-lang="fr" data-field="definition">Douche avec corps de mitigeur encastré dans le mur, intégré à l&#x27;étanchéité et montée après le carrelage.</td>
<td class="pbs-lang-col" data-lang="fr" data-field="scope_note">Étapes: 1. Préinstallation; 2. Essai de pression; 3. Intégrer à l&#x27;étanchéité; 4. Monter l&#x27;appareil sanitaire; 5. Rinçage et essai de fonctionnement.</td>
<td class="pbs-lang-col" data-lang="it" data-field="label">Doccia</td>
<td class="pbs-lang-col" data-lang="it" data-field="definition">Doccia con corpo miscelatore a incasso nella parete, integrato nell&#x27;impermeabilizzazione e montata dopo la piastrellatura.</td>
<td class="pbs-lang-col" data-lang="it" data-field="scope_note">Fasi: 1. Preinstallazione; 2. Prova di pressione; 3. Integrare nell&#x27;impermeabilizzazione; 4. Montare l&#x27;apparecchio sanitario; 5. Sciacquatura e prova di funzionamento.</td>
</tr>
<tr>
<td>METHOD-MEP-SINK-DRAIN</td>
<td></td>
<td class="pbs-lang-col" data-lang="de" data-field="label">Spülbeckenablauf</td>
<td class="pbs-lang-col" data-lang="de" data-field="definition">Abwasseranschluss für Spül- oder Waschbecken, Siphon zusammen mit dem Apparat montiert.</td>
<td class="pbs-lang-col" data-lang="de" data-field="scope_note">Schritte: 1. Rohinstallation Abwasser; 2. Dichtheitsprüfung; 3. Siphon montieren; 4. Ablaufprüfung.</td>
<td class="pbs-lang-col" data-lang="en" data-field="label">Sink drain</td>
<td class="pbs-lang-col" data-lang="en" data-field="definition">Drain connection for a sink or basin, with the trap fitted together with the fixture.</td>
<td class="pbs-lang-col" data-lang="en" data-field="scope_note">Steps: 1. Drain rough-in; 2. Leak test; 3. Fit trap; 4. Drain test.</td>
<td class="pbs-lang-col" data-lang="fr" data-field="label">Évacuation d&#x27;évier</td>
<td class="pbs-lang-col" data-lang="fr" data-field="definition">Raccordement d&#x27;évacuation pour évier ou lavabo, siphon monté avec l&#x27;appareil.</td>
<td class="pbs-lang-col" data-lang="fr" data-field="scope_note">Étapes: 1. Préinstallation évacuation; 2. Essai d&#x27;étanchéité; 3. Monter le siphon; 4. Essai d&#x27;évacuation.</td>
<td class="pbs-lang-col" data-lang="it" data-field="label">Scarico lavello</td>
<td class="pbs-lang-col" data-lang="it" data-field="definition">Collegamento scarico per lavello o lavabo, sifone montato insieme all&#x27;apparecchio.</td>
<td class="pbs-lang-col" data-lang="it" data-field="scope_note">Fasi: 1. Preinstallazione scarichi; 2. Prova di tenuta; 3. Montare il sifone; 4. Prova di scarico.</td>
</tr>
<tr>
<td>METHOD-MEP-SMOKE-DETECTOR</td>
<td></td>
<td class="pbs-lang-col" data-lang="de" data-field="label">Rauchmelder</td>
<td class="pbs-lang-col" data-lang="de" data-field="definition">Automatischer Rauchmelder an einer Meldelinie, nach der Deckenoberfläche montiert und mit der Brandmeldezentrale geprüft.</td>
<td class="pbs-lang-col" data-lang="de" data-field="scope_note">Schritte: 1. Rohinstallation; 2. Melder montieren; 3. Programmieren und prüfen.</td>
<td class="pbs-lang-col" data-lang="en" data-field="label">Smoke detector</td>
<td class="pbs-lang-col" data-lang="en" data-field="definition">Automatic smoke detector on a detector line, mounted after the ceiling finish and tested with the fire alarm control panel.</td>
<td class="pbs-lang-col" data-lang="en" data-field="scope_note">Steps: 1. Rough-in; 2. Mount detectors; 3. Programme and test.</td>
<td class="pbs-lang-col" data-lang="fr" data-field="label">Détecteur de fumée</td>
<td class="pbs-lang-col" data-lang="fr" data-field="definition">Détecteur de fumée automatique sur une ligne de détection, monté après le revêtement de plafond et contrôlé avec la centrale d&#x27;alarme incendie.</td>
<td class="pbs-lang-col" data-lang="fr" data-field="scope_note">Étapes: 1. Préinstallation; 2. Monter les détecteurs; 3. Programmer et contrôler.</td>
<td class="pbs-lang-col" data-lang="it" data-field="label">Rilevatore di fumo</td>
<td class="pbs-lang-col" data-lang="it" data-field="definition">Rilevatore di fumo automatico su una linea di rivelazione, montato dopo la finitura del soffitto e controllato con la centrale antincendio.</td>
<td class="pbs-lang-col" data-lang="it" data-field="scope_note">Fasi: 1. Preinstallazione; 2. Montare i rilevatori; 3. Programmare e controllare.</td>
</tr>
<tr>
<td>METHOD-MEP-SOCKET-OUTLET</td>
<td></td>
<td class="pbs-lang-col" data-lang="de" data-field="label">Steckdose</td>
<td class="pbs-lang-col" data-lang="de" data-field="definition">Unterputz- oder Aufputzsteckdose an einem Endstromkreis, vor dem Verputzen vorinstalliert und nach der Wandoberfläche montiert.</td>
<td class="pbs-lang-col" data-lang="de" data-field="scope_note">Schritte: 1. Rohinstallation; 2. Gerät montieren; 3. Erstprüfung.</td>
<td class="pbs-lang-col" data-lang="en" data-field="label">Socket outlet</td>
<td class="pbs-lang-col" data-lang="en" data-field="definition">Flush or surface socket outlet on a final circuit, roughed in before plastering and fitted after the wall finish.</td>
<td class="pbs-lang-col" data-lang="en" data-field="scope_note">Steps: 1. Rough-in; 2. Fit device; 3. Initial verification.</td>
<td class="pbs-lang-col" data-lang="fr" data-field="label">Prise de courant</td>
<td class="pbs-lang-col" data-lang="fr" data-field="definition">Prise encastrée ou en saillie sur un circuit final, préinstallée avant le crépi et montée après le revêtement mural.</td>
<td class="pbs-lang-col" data-lang="fr" data-field="scope_note">Étapes: 1. Préinstallation; 2. Monter l&#x27;appareil; 3. Vérification initiale.</td>
<td class="pbs-lang-col" data-lang="it" data-field="label">Presa di corrente</td>
<td class="pbs-lang-col" data-lang="it" data-field="definition">Presa ad incasso o a vista su circuito terminale, preinstallata prima dell&#x27;intonaco e montata dopo la finitura murale.</td>
<td class="pbs-lang-col" data-lang="it" data-field="scope_note">Fasi: 1. Preinstallazione; 2. Montare l&#x27;apparecchio; 3. Verifica iniziale.</td>
</tr>
<tr>
<td>METHOD-MEP-SPRINKLER-HEAD</td>
<td></td>
<td class="pbs-lang-col" data-lang="de" data-field="label">Sprinklerkopf</td>
<td class="pbs-lang-col" data-lang="de" data-field="definition">Sprinklerkopf an einem Abgang des Sprinklernetzes, im Deckenraster positioniert und nach der Deckenoberfläche montiert.</td>
<td class="pbs-lang-col" data-lang="de" data-field="scope_note">Schritte: 1. Rohinstallation; 2. Druckprobe; 3. Köpfe montieren; 4. Abnahme.</td>
<td class="pbs-lang-col" data-lang="en" data-field="label">Sprinkler head</td>
<td class="pbs-lang-col" data-lang="en" data-field="definition">Sprinkler head on a drop from the sprinkler network, positioned in the ceiling grid and fitted after the ceiling finish.</td>
<td class="pbs-lang-col" data-lang="en" data-field="scope_note">Steps: 1. Rough-in; 2. Pressure test; 3. Fit heads; 4. Acceptance.</td>
<td class="pbs-lang-col" data-lang="fr" data-field="label">Tête de sprinkler</td>
<td class="pbs-lang-col" data-lang="fr" data-field="definition">Tête de sprinkler sur un départ du réseau sprinkler, positionnée dans le treillis de plafond et montée après le revêtement de plafond.</td>
<td class="pbs-lang-col" data-lang="fr" data-field="scope_note">Étapes: 1. Préinstallation; 2. Essai de pression; 3. Monter les têtes; 4. Réception.</td>
<td class="pbs-lang-col" data-lang="it" data-field="label">Testina sprinkler</td>
<td class="pbs-lang-col" data-lang="it" data-field="definition">Testina sprinkler su un ramo della rete sprinkler, posizionata nella griglia del soffitto e montata dopo la finitura del soffitto.</td>
<td class="pbs-lang-col" data-lang="it" data-field="scope_note">Fasi: 1. Preinstallazione; 2. Prova di pressione; 3. Montare le testine; 4. Collaudo.</td>
</tr>
<tr>
<td>METHOD-MEP-SUB-DISTRIBUTION-BOARD</td>
<td></td>
<td class="pbs-lang-col" data-lang="de" data-field="label">Unterverteilung</td>
<td class="pbs-lang-col" data-lang="de" data-field="definition">Geschoss- oder Bereichsunterverteilung in Steigzone oder Wandnische montiert und an Zuleitung und Endstromkreise angeschlossen.</td>
<td class="pbs-lang-col" data-lang="de" data-field="scope_note">Schritte: 1. Gehäuse montieren; 2. Kabel anschliessen; 3. Erstprüfung; 4. Einschalten und übergeben.</td>
<td class="pbs-lang-col" data-lang="en" data-field="label">Sub-distribution board</td>
<td class="pbs-lang-col" data-lang="en" data-field="definition">Floor or area sub-distribution board mounted in a riser or wall recess and connected to its feeder and final circuits.</td>
<td class="pbs-lang-col" data-lang="en" data-field="scope_note">Steps: 1. Mount enclosure; 2. Terminate cables; 3. Initial verification; 4. Energise and hand over.</td>
<td class="pbs-lang-col" data-lang="fr" data-field="label">Tableau secondaire</td>
<td class="pbs-lang-col" data-lang="fr" data-field="definition">Tableau secondaire d&#x27;étage ou de zone monté dans une gaine ou niche murale et raccordé à son arrivée et aux circuits finaux.</td>
<td class="pbs-lang-col" data-lang="fr" data-field="scope_note">Étapes: 1. Monter l&#x27;enveloppe; 2. Raccorder les câbles; 3. Vérification initiale; 4. Mettre sous tension et remettre.</td>
<td class="pbs-lang-col" data-lang="it" data-field="label">Quadro secondario</td>
<td class="pbs-lang-col" data-lang="it" data-field="definition">Quadro secondario di piano o di zona montato in colonna o nicchia a parete e collegato alla sua alimentazione e ai circuiti finali.</td>
<td class="pbs-lang-col" data-lang="it" data-field="scope_note">Fasi: 1. Montare l&#x27;involucro; 2. Collegare i cavi; 3. Verifica iniziale; 4. Mettere in tensione e consegnare.</td>
</tr>
<tr>
<td>METHOD-MEP-SWITCH</td>
<td></td>
<td class="pbs-lang-col" data-lang="de" data-field="label">Schalter</td>
<td class="pbs-lang-col" data-lang="de" data-field="definition">Licht- oder Storenschalter an einem Endstromkreis, vor dem Verputzen vorinstalliert und nach der Wandoberfläche montiert.</td>
<td class="pbs-lang-col" data-lang="de" data-field="scope_note">Schritte: 1. Rohinstallation; 2. Gerät montieren; 3. Erstprüfung.</td>
<td class="pbs-lang-col" data-lang="en" data-field="label">Switch</td>
<td class="pbs-lang-col" data-lang="en" data-field="definition">Light or blind switch on a final circuit, roughed in before plastering and fitted after the wall finish.</td>
<td class="pbs-lang-col" data-lang="en" data-field="scope_note">Steps: 1. Rough-in; 2. Fit device; 3. Initial verification.</td>
<td class="pbs-lang-col" data-lang="fr" data-field="label">Interrupteur</td>
<td class="pbs-lang-col" data-lang="fr" data-field="definition">Interrupteur d&#x27;éclairage ou de store sur un circuit final, préinstallé avant le crépi et monté après le revêtement mural.</td>
<td class="pbs-lang-col" data-lang="fr" data-field="scope_note">Étapes: 1. Préinstallation; 2. Monter l&#x27;appareil; 3. Vérification initiale.</td>
<td class="pbs-lang-col" data-lang="it" data-field="label">Interruttore</td>
<td class="pbs-lang-col" data-lang="it" data-field="definition">Interruttore luce o tende su circuito terminale, preinstallato prima dell&#x27;intonaco e montato dopo la finitura murale.</td>
<td class="pbs-lang-col" data-lang="it" data-field="scope_note">Fasi: 1. Preinstallazione; 2. Montare l&#x27;apparecchio; 3. Verifica iniziale.</td>
</tr>
<tr>
<td>METHOD-MEP-TAP</td>
<td></td>
<td class="pbs-lang-col" data-lang="de" data-field="label">Wasserhahn</td>
<td class="pbs-lang-col" data-lang="de" data-field="definition">Waschtisch- oder Spültischarmatur, an Kalt- und Warmwasser angeschlossen und nach der Wandoberfläche montiert.</td>
<td class="pbs-lang-col" data-lang="de" data-field="scope_note">Schritte: 1. Rohinstallation; 2. Druckprobe; 3. Apparat montieren; 4. Spülen und Funktionsprüfung.</td>
<td class="pbs-lang-col" data-lang="en" data-field="label">Tap</td>
<td class="pbs-lang-col" data-lang="en" data-field="definition">Basin or sink tap connected to cold and hot water branches and fitted after the wall finish.</td>
<td class="pbs-lang-col" data-lang="en" data-field="scope_note">Steps: 1. Rough-in; 2. Pressure test; 3. Fit fixture; 4. Flush and function test.</td>
<td class="pbs-lang-col" data-lang="fr" data-field="label">Robinet</td>
<td class="pbs-lang-col" data-lang="fr" data-field="definition">Robinetterie de lavabo ou d&#x27;évier raccordée aux dérivations d&#x27;eau froide et chaude et montée après le revêtement mural.</td>
<td class="pbs-lang-col" data-lang="fr" data-field="scope_note">Étapes: 1. Préinstallation; 2. Essai de pression; 3. Monter l&#x27;appareil sanitaire; 4. Rinçage et essai de fonctionnement.</td>
<td class="pbs-lang-col" data-lang="it" data-field="label">Rubinetto</td>
<td class="pbs-lang-col" data-lang="it" data-field="definition">Rubinetteria di lavabo o lavello collegata alle derivazioni di acqua fredda e calda e montata dopo la finitura murale.</td>
<td class="pbs-lang-col" data-lang="it" data-field="scope_note">Fasi: 1. Preinstallazione; 2. Prova di pressione; 3. Montare l&#x27;apparecchio sanitario; 4. Sciacquatura e prova di funzionamento.</td>
</tr>
<tr>
<td>METHOD-MEP-TRANSFORMER</td>
<td></td>
<td class="pbs-lang-col" data-lang="de" data-field="label">Transformator</td>
<td class="pbs-lang-col" data-lang="de" data-field="definition">Mittelspannungstransformator in der Trafostation aufgestellt und an Mittel- und Niederspannungsnetz angeschlossen.</td>
<td class="pbs-lang-col" data-lang="de" data-field="scope_note">Schritte: 1. Einbringen und aufstellen; 2. Kabel anschliessen; 3. Erstprüfung; 4. Einschalten und übergeben.</td>
<td class="pbs-lang-col" data-lang="en" data-field="label">Transformer</td>
<td class="pbs-lang-col" data-lang="en" data-field="definition">Medium-voltage transformer set in a transformer room and connected to the medium- and low-voltage network.</td>
<td class="pbs-lang-col" data-lang="en" data-field="scope_note">Steps: 1. Bring in and set; 2. Terminate cables; 3. Initial verification; 4. Energise and hand over.</td>
<td class="pbs-lang-col" data-lang="fr" data-field="label">Transformateur</td>
<td class="pbs-lang-col" data-lang="fr" data-field="definition">Transformateur moyenne tension placé dans le local transformateur et raccordé aux réseaux MT et BT.</td>
<td class="pbs-lang-col" data-lang="fr" data-field="scope_note">Étapes: 1. Amener et poser; 2. Raccorder les câbles; 3. Vérification initiale; 4. Mettre sous tension et remettre.</td>
<td class="pbs-lang-col" data-lang="it" data-field="label">Trasformatore</td>
<td class="pbs-lang-col" data-lang="it" data-field="definition">Trasformatore di media tensione posizionato nel locale trasformatore e collegato alle reti MT e BT.</td>
<td class="pbs-lang-col" data-lang="it" data-field="scope_note">Fasi: 1. Introdurre e posizionare; 2. Collegare i cavi; 3. Verifica iniziale; 4. Mettere in tensione e consegnare.</td>
</tr>
<tr>
<td>METHOD-MEP-UNDERFLOOR-HEATING-MANIFOLD</td>
<td></td>
<td class="pbs-lang-col" data-lang="de" data-field="label">Heizkreisverteiler Fussbodenheizung</td>
<td class="pbs-lang-col" data-lang="de" data-field="definition">Verteiler im Wandschrank, an Steigleitung und Fussbodenheizkreise angeschlossen, vor dem Einbringen des Unterlagsbodens geprüft.</td>
<td class="pbs-lang-col" data-lang="de" data-field="scope_note">Schritte: 1. Verteilerschrank setzen; 2. Steigleitung und Heizkreise anschliessen; 3. Druckprobe; 4. Abgleichen und aufheizen.</td>
<td class="pbs-lang-col" data-lang="en" data-field="label">Underfloor heating manifold</td>
<td class="pbs-lang-col" data-lang="en" data-field="definition">Manifold in a wall cabinet connected to the riser and to the underfloor heating loops, tested before the screed is laid.</td>
<td class="pbs-lang-col" data-lang="en" data-field="scope_note">Steps: 1. Set manifold cabinet; 2. Connect riser and loops; 3. Pressure test; 4. Balance and heat up.</td>
<td class="pbs-lang-col" data-lang="fr" data-field="label">Collecteur de chauffage par le sol</td>
<td class="pbs-lang-col" data-lang="fr" data-field="definition">Collecteur dans une armoire murale raccordé à la colonne et aux boucles de chauffage par le sol, contrôlé avant la pose de la chape.</td>
<td class="pbs-lang-col" data-lang="fr" data-field="scope_note">Étapes: 1. Poser l&#x27;armoire de collecteur; 2. Raccorder la colonne et les boucles; 3. Essai de pression; 4. Équilibrer et chauffer.</td>
<td class="pbs-lang-col" data-lang="it" data-field="label">Collettore riscaldamento a pavimento</td>
<td class="pbs-lang-col" data-lang="it" data-field="definition">Collettore in armadio a parete collegato alla colonna e ai circuiti di riscaldamento a pavimento, controllato prima della posa del massetto.</td>
<td class="pbs-lang-col" data-lang="it" data-field="scope_note">Fasi: 1. Posizionare l&#x27;armadio collettore; 2. Collegare la colonna e i circuiti; 3. Prova di pressione; 4. Bilanciare e riscaldare.</td>
</tr>
<tr>
<td>METHOD-MEP-UPS</td>
<td></td>
<td class="pbs-lang-col" data-lang="de" data-field="label">USV-Anlage</td>
<td class="pbs-lang-col" data-lang="de" data-field="definition">USV-Schränke und Batteriegestelle in belüftetem Raum aufgestellt und zwischen Einspeisung und geschützte Stromkreise geschaltet.</td>
<td class="pbs-lang-col" data-lang="de" data-field="scope_note">Schritte: 1. Einbringen und aufstellen; 2. Batterien einbauen; 3. Kabel anschliessen; 4. Erstprüfung; 5. Einschalten und übergeben.</td>
<td class="pbs-lang-col" data-lang="en" data-field="label">Uninterruptible power supply</td>
<td class="pbs-lang-col" data-lang="en" data-field="definition">UPS cabinets and battery racks set in a ventilated room and connected between supply and protected circuits.</td>
<td class="pbs-lang-col" data-lang="en" data-field="scope_note">Steps: 1. Bring in and set; 2. Install batteries; 3. Terminate cables; 4. Initial verification; 5. Energise and hand over.</td>
<td class="pbs-lang-col" data-lang="fr" data-field="label">Alimentation sans interruption (ASI)</td>
<td class="pbs-lang-col" data-lang="fr" data-field="definition">Armoires UPS et racks de batteries placés dans un local ventilé et intercalés entre alimentation et circuits protégés.</td>
<td class="pbs-lang-col" data-lang="fr" data-field="scope_note">Étapes: 1. Amener et poser; 2. Installer les batteries; 3. Raccorder les câbles; 4. Vérification initiale; 5. Mettre sous tension et remettre.</td>
<td class="pbs-lang-col" data-lang="it" data-field="label">Gruppo di continuità (UPS)</td>
<td class="pbs-lang-col" data-lang="it" data-field="definition">Armadi UPS e rack batterie posizionati in un locale ventilato e intercalati tra alimentazione e circuiti protetti.</td>
<td class="pbs-lang-col" data-lang="it" data-field="scope_note">Fasi: 1. Introdurre e posizionare; 2. Installare le batterie; 3. Collegare i cavi; 4. Verifica iniziale; 5. Mettere in tensione e consegnare.</td>
</tr>
<tr>
<td>METHOD-MEP-WATER-HEATER</td>
<td></td>
<td class="pbs-lang-col" data-lang="de" data-field="label">Wassererwärmer</td>
<td class="pbs-lang-col" data-lang="de" data-field="definition">Wassererwärmer mit Speicher, angeschlossen an Kaltwasser, Warmwasser, Zirkulation und Wärmeerzeuger.</td>
<td class="pbs-lang-col" data-lang="de" data-field="scope_note">Schritte: 1. Einbringen und aufstellen; 2. Rohrleitungen anschliessen; 3. Druckprobe; 4. Spülen, füllen und dämmen; 5. Stromversorgung und Steuerung; 6. Inbetriebnahme.</td>
<td class="pbs-lang-col" data-lang="en" data-field="label">Water heater</td>
<td class="pbs-lang-col" data-lang="en" data-field="definition">Domestic hot water heater with storage connected to cold water, hot water, circulation, and heat source.</td>
<td class="pbs-lang-col" data-lang="en" data-field="scope_note">Steps: 1. Bring in and set; 2. Connect pipework; 3. Pressure test; 4. Flush, fill, and insulate; 5. Power and controls; 6. Commissioning.</td>
<td class="pbs-lang-col" data-lang="fr" data-field="label">Chauffe-eau</td>
<td class="pbs-lang-col" data-lang="fr" data-field="definition">Chauffe-eau avec stockage raccordé à l&#x27;eau froide, l&#x27;eau chaude, la circulation et le générateur de chaleur.</td>
<td class="pbs-lang-col" data-lang="fr" data-field="scope_note">Étapes: 1. Amener et poser; 2. Raccorder les tuyauteries; 3. Essai de pression; 4. Rincer, remplir et isoler; 5. Alimentation et commande; 6. Mise en service.</td>
<td class="pbs-lang-col" data-lang="it" data-field="label">Scaldacqua</td>
<td class="pbs-lang-col" data-lang="it" data-field="definition">Scaldacqua con accumulo collegato ad acqua fredda, acqua calda, circolazione e generatore di calore.</td>
<td class="pbs-lang-col" data-lang="it" data-field="scope_note">Fasi: 1. Introdurre e posizionare; 2. Collegare le tubazioni; 3. Prova di pressione; 4. Sciacquare, riempire e isolare; 5. Alimentazione e comando; 6. Messa in servizio.</td>
</tr>
<tr>
<td>METHOD-MEP-WC-FLUSH</td>
<td></td>
<td class="pbs-lang-col" data-lang="de" data-field="label">WC-Spülkasten</td>
<td class="pbs-lang-col" data-lang="de" data-field="definition">Unterputz-Spülkasten im Vorwand-Installationselement, durch die Wand geschlossen und mit der Betätigungsplatte abgeschlossen.</td>
<td class="pbs-lang-col" data-lang="de" data-field="scope_note">Schritte: 1. Installationselement setzen; 2. Druckprobe; 3. Betätigungsplatte montieren; 4. Spülen und Funktionsprüfung.</td>
<td class="pbs-lang-col" data-lang="en" data-field="label">WC flush cistern</td>
<td class="pbs-lang-col" data-lang="en" data-field="definition">Concealed cistern in a pre-wall installation frame, closed by the wall and finished with the flush plate.</td>
<td class="pbs-lang-col" data-lang="en" data-field="scope_note">Steps: 1. Set installation frame; 2. Pressure test; 3. Fit flush plate; 4. Flush and function test.</td>
<td class="pbs-lang-col" data-lang="fr" data-field="label">Réservoir de chasse WC</td>
<td class="pbs-lang-col" data-lang="fr" data-field="definition">Réservoir encastré dans un élément d&#x27;installation en pré-mur, fermé par le mur et terminé par la plaque de déclenchement.</td>
<td class="pbs-lang-col" data-lang="fr" data-field="scope_note">Étapes: 1. Poser l&#x27;élément d&#x27;installation; 2. Essai de pression; 3. Monter la plaque de déclenchement; 4. Rinçage et essai de fonctionnement.</td>
<td class="pbs-lang-col" data-lang="it" data-field="label">Cassetta di risciacquo WC</td>
<td class="pbs-lang-col" data-lang="it" data-field="definition">Cassetta a incasso in elemento di installazione a predoso, chiusa dalla parete e completata con la placca di azionamento.</td>
<td class="pbs-lang-col" data-lang="it" data-field="scope_note">Fasi: 1. Posizionare l&#x27;elemento di installazione; 2. Prova di pressione; 3. Montare la placca di azionamento; 4. Sciacquatura e prova di funzionamento.</td>
</tr>
<tr>
<td>METHOD-MEP-WC-OUTLET</td>
<td></td>
<td class="pbs-lang-col" data-lang="de" data-field="label">WC-Ablauf</td>
<td class="pbs-lang-col" data-lang="de" data-field="definition">WC-Abwasseranschluss im Installationselement, WC-Schale nach der Wandoberfläche montiert.</td>
<td class="pbs-lang-col" data-lang="de" data-field="scope_note">Schritte: 1. Rohinstallation Abwasser; 2. Dichtheitsprüfung; 3. WC-Schale montieren; 4. Spülprüfung.</td>
<td class="pbs-lang-col" data-lang="en" data-field="label">WC outlet</td>
<td class="pbs-lang-col" data-lang="en" data-field="definition">WC drain connection in the installation frame, with the WC pan fitted after the wall finish.</td>
<td class="pbs-lang-col" data-lang="en" data-field="scope_note">Steps: 1. Drain rough-in; 2. Leak test; 3. Fit WC pan; 4. Flush test.</td>
<td class="pbs-lang-col" data-lang="fr" data-field="label">Évacuation WC</td>
<td class="pbs-lang-col" data-lang="fr" data-field="definition">Raccordement d&#x27;évacuation WC dans l&#x27;élément d&#x27;installation, cuvette WC montée après le revêtement mural.</td>
<td class="pbs-lang-col" data-lang="fr" data-field="scope_note">Étapes: 1. Préinstallation évacuation; 2. Essai d&#x27;étanchéité; 3. Monter la cuvette WC; 4. Essai de chasse.</td>
<td class="pbs-lang-col" data-lang="it" data-field="label">Scarico WC</td>
<td class="pbs-lang-col" data-lang="it" data-field="definition">Collegamento scarico WC nell&#x27;elemento di installazione, vaso WC montato dopo la finitura murale.</td>
<td class="pbs-lang-col" data-lang="it" data-field="scope_note">Fasi: 1. Preinstallazione scarichi; 2. Prova di tenuta; 3. Montare il vaso WC; 4. Prova di scarico.</td>
</tr>
<tr>
<td>METHOD-MEP-WIFI-ACCESS-POINT</td>
<td></td>
<td class="pbs-lang-col" data-lang="de" data-field="label">WLAN-Access-Point</td>
<td class="pbs-lang-col" data-lang="de" data-field="definition">Deckenmontierter Access Point, über das Datenkabel gespeist und für die geplante Abdeckung konfiguriert.</td>
<td class="pbs-lang-col" data-lang="de" data-field="scope_note">Schritte: 1. Rohinstallation; 2. Access Point montieren; 3. Konfigurieren und Abdeckung messen.</td>
<td class="pbs-lang-col" data-lang="en" data-field="label">WiFi access point</td>
<td class="pbs-lang-col" data-lang="en" data-field="definition">Ceiling-mounted access point powered over the data cable and configured for the planned coverage.</td>
<td class="pbs-lang-col" data-lang="en" data-field="scope_note">Steps: 1. Rough-in; 2. Mount access point; 3. Configure and measure coverage.</td>
<td class="pbs-lang-col" data-lang="fr" data-field="label">Point d&#x27;accès WiFi</td>
<td class="pbs-lang-col" data-lang="fr" data-field="definition">Point d&#x27;accès monté au plafond, alimenté par le câble de données et configuré pour la couverture prévue.</td>
<td class="pbs-lang-col" data-lang="fr" data-field="scope_note">Étapes: 1. Préinstallation; 2. Monter le point d&#x27;accès; 3. Configurer et mesurer la couverture.</td>
<td class="pbs-lang-col" data-lang="it" data-field="label">Access point WiFi</td>
<td class="pbs-lang-col" data-lang="it" data-field="definition">Access point montato a soffitto, alimentato tramite cavo dati e configurato per la copertura prevista.</td>
<td class="pbs-lang-col" data-lang="it" data-field="scope_note">Fasi: 1. Preinstallazione; 2. Montare l&#x27;access point; 3. Configurare e misurare la copertura.</td>
</tr>
<tr>
<td>METHOD-METAL-COMPOSITE-VENTILATED-FACADE</td>
<td></td>
<td class="pbs-lang-col" data-lang="de" data-field="label">Hinterlüftete Aluminium-Verbundfassade</td>
<td class="pbs-lang-col" data-lang="de" data-field="definition">Aluminium-Verbundkassetten an hinterlüfteter Unterkonstruktion über Dämmung.</td>
<td class="pbs-lang-col" data-lang="de" data-field="scope_note">Schritte: 1. Wandhalter; 2. Dämmung; 3. Winddichtung und Tragprofile; 4. Bekleidung; 5. Abschlüsse und Bleche.</td>
<td class="pbs-lang-col" data-lang="en" data-field="label">Ventilated metal composite facade</td>
<td class="pbs-lang-col" data-lang="en" data-field="definition">Metal composite cassettes hung on a ventilated subframe over insulation.</td>
<td class="pbs-lang-col" data-lang="en" data-field="scope_note">Steps: 1. Brackets; 2. Insulation; 3. Wind barrier and rails; 4. Cladding; 5. Closures and flashings.</td>
<td class="pbs-lang-col" data-lang="fr" data-field="label">Façade ventilée en composite aluminium</td>
<td class="pbs-lang-col" data-lang="fr" data-field="definition">Cassettes en composite aluminium accrochées sur sous-construction ventilée sur isolation.</td>
<td class="pbs-lang-col" data-lang="fr" data-field="scope_note">Étapes: 1. Consoles; 2. Isolation; 3. Pare-vent et profilés porteurs; 4. Bardage; 5. Habillages et tôles.</td>
<td class="pbs-lang-col" data-lang="it" data-field="label">Facciata ventilata in composito di alluminio</td>
<td class="pbs-lang-col" data-lang="it" data-field="definition">Cassette in composito di alluminio montate su sottostruttura ventilata sopra isolamento.</td>
<td class="pbs-lang-col" data-lang="it" data-field="scope_note">Fasi: 1. Supporti a parete; 2. Isolamento; 3. Barriera al vento e profili portanti; 4. Rivestimento; 5. Chiusure e lamierini.</td>
</tr>
<tr>
<td>METHOD-METAL-DOOR</td>
<td></td>
<td class="pbs-lang-col" data-lang="de" data-field="label">Metalltür</td>
<td class="pbs-lang-col" data-lang="de" data-field="definition">Stahl- oder Aluminiumtür mit Metallzarge, für innen oder aussen.</td>
<td class="pbs-lang-col" data-lang="de" data-field="scope_note">Schritte: 1. Öffnungskontrolle; 2. Zarge setzen; 3. Anschluss abdichten; 4. Türblatt einhängen und beschlagen; 5. Funktionsprüfung.</td>
<td class="pbs-lang-col" data-lang="en" data-field="label">Metal door</td>
<td class="pbs-lang-col" data-lang="en" data-field="definition">Steel or aluminium door set with metal frame, for interior or exterior use.</td>
<td class="pbs-lang-col" data-lang="en" data-field="scope_note">Steps: 1. Opening check; 2. Set frame; 3. Seal connection; 4. Hang leaf and fit hardware; 5. Function test.</td>
<td class="pbs-lang-col" data-lang="fr" data-field="label">Porte métallique</td>
<td class="pbs-lang-col" data-lang="fr" data-field="definition">Bloc-porte acier ou aluminium avec huisserie métallique, pour intérieur ou extérieur.</td>
<td class="pbs-lang-col" data-lang="fr" data-field="scope_note">Étapes: 1. Contrôle de l&#x27;ouverture; 2. Pose de l&#x27;huisserie; 3. Étanchéité du raccordement; 4. Pose du vantail et de la quincaillerie; 5. Essai de fonctionnement.</td>
<td class="pbs-lang-col" data-lang="it" data-field="label">Porta metallica</td>
<td class="pbs-lang-col" data-lang="it" data-field="definition">Blocco porta in acciaio o alluminio con telaio metallico, per interno o esterno.</td>
<td class="pbs-lang-col" data-lang="it" data-field="scope_note">Fasi: 1. Controllo dell&#x27;apertura; 2. Posa del telaio; 3. Sigillatura del collegamento; 4. Montaggio dell&#x27;anta e della ferramenta; 5. Prova di funzionamento.</td>
</tr>
<tr>
<td>METHOD-METAL-GRID-CEILING</td>
<td></td>
<td class="pbs-lang-col" data-lang="de" data-field="label">Metallrasterdecke</td>
<td class="pbs-lang-col" data-lang="de" data-field="definition">Offene Metallraster- oder Zellendecke an abgehängtem Tragsystem.</td>
<td class="pbs-lang-col" data-lang="de" data-field="scope_note">Schritte: 1. Abhänger und Unterkonstruktion; 2. Freigabe Hohlraum; 3. Rastermodule einhängen.</td>
<td class="pbs-lang-col" data-lang="en" data-field="label">Metal grid ceiling</td>
<td class="pbs-lang-col" data-lang="en" data-field="definition">Open metal grid or cell ceiling hung from a suspended carrier system.</td>
<td class="pbs-lang-col" data-lang="en" data-field="scope_note">Steps: 1. Hangers and grid; 2. Release of void; 3. Hang grid modules.</td>
<td class="pbs-lang-col" data-lang="fr" data-field="label">Plafond à grille métallique</td>
<td class="pbs-lang-col" data-lang="fr" data-field="definition">Plafond ouvert à grille ou cellules métalliques suspendu à un système porteur.</td>
<td class="pbs-lang-col" data-lang="fr" data-field="scope_note">Étapes: 1. Suspentes et ossature; 2. Libération du plénum; 3. Accrochage des modules de grille.</td>
<td class="pbs-lang-col" data-lang="it" data-field="label">Controsoffitto a griglia metallica</td>
<td class="pbs-lang-col" data-lang="it" data-field="definition">Controsoffitto aperto a griglia o celle metalliche sospeso a un sistema portante.</td>
<td class="pbs-lang-col" data-lang="it" data-field="scope_note">Fasi: 1. Pendini e sottostruttura; 2. Liberazione del vano; 3. Montaggio dei moduli a griglia.</td>
</tr>
<tr>
<td>METHOD-METAL-PANEL-CEILING</td>
<td></td>
<td class="pbs-lang-col" data-lang="de" data-field="label">Metallpaneeldecke</td>
<td class="pbs-lang-col" data-lang="de" data-field="definition">Metallkassetten oder -paneele in abgehängtes Tragsystem geklemmt oder eingelegt.</td>
<td class="pbs-lang-col" data-lang="de" data-field="scope_note">Schritte: 1. Abhänger und Unterkonstruktion; 2. Freigabe Hohlraum; 3. Platten einlegen.</td>
<td class="pbs-lang-col" data-lang="en" data-field="label">Metal panel ceiling</td>
<td class="pbs-lang-col" data-lang="en" data-field="definition">Metal tray or plank panels clipped or laid into a suspended carrier system.</td>
<td class="pbs-lang-col" data-lang="en" data-field="scope_note">Steps: 1. Hangers and grid; 2. Release of void; 3. Lay in panels.</td>
<td class="pbs-lang-col" data-lang="fr" data-field="label">Plafond à panneaux métalliques</td>
<td class="pbs-lang-col" data-lang="fr" data-field="definition">Cassettes ou lames métalliques clipsées ou posées dans un système porteur suspendu.</td>
<td class="pbs-lang-col" data-lang="fr" data-field="scope_note">Étapes: 1. Suspentes et ossature; 2. Libération du plénum; 3. Pose des panneaux.</td>
<td class="pbs-lang-col" data-lang="it" data-field="label">Controsoffitto a pannelli metallici</td>
<td class="pbs-lang-col" data-lang="it" data-field="definition">Cassette o doghe metalliche agganciate o inserite in un sistema portante sospeso.</td>
<td class="pbs-lang-col" data-lang="it" data-field="scope_note">Fasi: 1. Pendini e sottostruttura; 2. Liberazione del vano; 3. Inserimento dei pannelli.</td>
</tr>
<tr>
<td>METHOD-METAL-SHEET-CEILING</td>
<td></td>
<td class="pbs-lang-col" data-lang="de" data-field="label">Metallblechdecke</td>
<td class="pbs-lang-col" data-lang="de" data-field="definition">Grossformatige gelochte oder glatte Metallbleche auf abgehängtem Tragsystem befestigt.</td>
<td class="pbs-lang-col" data-lang="de" data-field="scope_note">Schritte: 1. Abhänger und Unterkonstruktion; 2. Freigabe Hohlraum; 3. Bleche montieren.</td>
<td class="pbs-lang-col" data-lang="en" data-field="label">Metal sheet ceiling</td>
<td class="pbs-lang-col" data-lang="en" data-field="definition">Large-format perforated or plain metal sheets fixed to a suspended carrier system.</td>
<td class="pbs-lang-col" data-lang="en" data-field="scope_note">Steps: 1. Hangers and grid; 2. Release of void; 3. Fix sheets.</td>
<td class="pbs-lang-col" data-lang="fr" data-field="label">Plafond en tôle métallique</td>
<td class="pbs-lang-col" data-lang="fr" data-field="definition">Grandes tôles métalliques perforées ou lisses fixées sur système porteur suspendu.</td>
<td class="pbs-lang-col" data-lang="fr" data-field="scope_note">Étapes: 1. Suspentes et ossature; 2. Libération du plénum; 3. Montage des tôles.</td>
<td class="pbs-lang-col" data-lang="it" data-field="label">Controsoffitto in lamiera metallica</td>
<td class="pbs-lang-col" data-lang="it" data-field="definition">Lamiere metalliche di grande formato forate o lisce fissate su sistema portante sospeso.</td>
<td class="pbs-lang-col" data-lang="it" data-field="scope_note">Fasi: 1. Pendini e sottostruttura; 2. Liberazione del vano; 3. Montaggio delle lamiere.</td>
</tr>
<tr>
<td>METHOD-METAL-SHEET-ROOF</td>
<td></td>
<td class="pbs-lang-col" data-lang="de" data-field="label">Metallblechdach</td>
<td class="pbs-lang-col" data-lang="de" data-field="definition">Stehfalz- oder Profilblechdach auf Schalung mit Trennlage.</td>
<td class="pbs-lang-col" data-lang="de" data-field="scope_note">Schritte: 1. Unterdach und Konterlattung; 2. Schalung und Trennlage; 3. Bleche verlegen; 4. Anschlussbleche und Rinnen.</td>
<td class="pbs-lang-col" data-lang="en" data-field="label">Metal sheet roof</td>
<td class="pbs-lang-col" data-lang="en" data-field="definition">Standing-seam or profiled metal sheet roof on boarding with a separation layer.</td>
<td class="pbs-lang-col" data-lang="en" data-field="scope_note">Steps: 1. Underlay and counter-battens; 2. Boarding and separation layer; 3. Lay sheets; 4. Flashings and gutters.</td>
<td class="pbs-lang-col" data-lang="fr" data-field="label">Toiture en tôle métallique</td>
<td class="pbs-lang-col" data-lang="fr" data-field="definition">Toiture en tôle à joints debout ou profilée sur voligeage avec couche de séparation.</td>
<td class="pbs-lang-col" data-lang="fr" data-field="scope_note">Étapes: 1. Sous-toiture et contre-lattage; 2. Voligeage et couche de séparation; 3. Pose des tôles; 4. Solins et gouttières.</td>
<td class="pbs-lang-col" data-lang="it" data-field="label">Tetto in lamiera metallica</td>
<td class="pbs-lang-col" data-lang="it" data-field="definition">Tetto in lamiera a aggraffatura o profilata su tavolato con strato di separazione.</td>
<td class="pbs-lang-col" data-lang="it" data-field="scope_note">Fasi: 1. Sottotetto e controlistellatura; 2. Tavolato e strato di separazione; 3. Posa delle lamiere; 4. Lamierini di raccordo e grondaie.</td>
</tr>
<tr>
<td>METHOD-MICROPILE</td>
<td></td>
<td class="pbs-lang-col" data-lang="de" data-field="label">Mikropfahl</td>
<td class="pbs-lang-col" data-lang="de" data-field="definition">Gebohrter Pfahl kleinen Durchmessers mit Stahlstab oder -rohr, unter Druck verpresst.</td>
<td class="pbs-lang-col" data-lang="de" data-field="scope_note">Schritte: 1. Arbeitsebene und Absteckung; 2. Bohren und Verpressen; 3. Prüfung und Pfahlkopf.</td>
<td class="pbs-lang-col" data-lang="en" data-field="label">Micropile</td>
<td class="pbs-lang-col" data-lang="en" data-field="definition">Small-diameter drilled pile with a steel bar or tube, grouted under pressure.</td>
<td class="pbs-lang-col" data-lang="en" data-field="scope_note">Steps: 1. Piling platform and setting out; 2. Drill and grout; 3. Testing and cut-off.</td>
<td class="pbs-lang-col" data-lang="fr" data-field="label">Micropieu</td>
<td class="pbs-lang-col" data-lang="fr" data-field="definition">Pieu foré de petit diamètre avec barre ou tube d&#x27;acier, injecté sous pression.</td>
<td class="pbs-lang-col" data-lang="fr" data-field="scope_note">Étapes: 1. Plateforme de travail et implantation; 2. Forage et injection; 3. Essais et tête de pieu.</td>
<td class="pbs-lang-col" data-lang="it" data-field="label">Micropalo</td>
<td class="pbs-lang-col" data-lang="it" data-field="definition">Palo trivellato di piccolo diametro con barra o tubo d&#x27;acciaio, iniettato sotto pressione.</td>
<td class="pbs-lang-col" data-lang="it" data-field="scope_note">Fasi: 1. Piano di lavoro e tracciamento; 2. Trivellazione e iniezione; 3. Prove e testa del palo.</td>
</tr>
<tr>
<td>METHOD-MINERAL-FIBRE-CEILING</td>
<td></td>
<td class="pbs-lang-col" data-lang="de" data-field="label">Mineralfaser-Akustikdecke</td>
<td class="pbs-lang-col" data-lang="de" data-field="definition">Mineralfaserplatten in sichtbare oder verdeckte abgehängte Metallunterkonstruktion eingelegt.</td>
<td class="pbs-lang-col" data-lang="de" data-field="scope_note">Schritte: 1. Abhänger und Unterkonstruktion; 2. Freigabe Hohlraum; 3. Platten einlegen.</td>
<td class="pbs-lang-col" data-lang="en" data-field="label">Mineral-fibre acoustic ceiling</td>
<td class="pbs-lang-col" data-lang="en" data-field="definition">Mineral-fibre tiles laid into a suspended exposed or concealed metal grid.</td>
<td class="pbs-lang-col" data-lang="en" data-field="scope_note">Steps: 1. Hangers and grid; 2. Release of void; 3. Lay in panels.</td>
<td class="pbs-lang-col" data-lang="fr" data-field="label">Plafond acoustique en fibres minérales</td>
<td class="pbs-lang-col" data-lang="fr" data-field="definition">Dalles en fibres minérales posées dans une ossature métallique suspendue apparente ou cachée.</td>
<td class="pbs-lang-col" data-lang="fr" data-field="scope_note">Étapes: 1. Suspentes et ossature; 2. Libération du plénum; 3. Pose des panneaux.</td>
<td class="pbs-lang-col" data-lang="it" data-field="label">Controsoffitto acustico in fibre minerali</td>
<td class="pbs-lang-col" data-lang="it" data-field="definition">Pannelli in fibre minerali inseriti in sottostruttura metallica sospesa a vista o nascosta.</td>
<td class="pbs-lang-col" data-lang="it" data-field="scope_note">Fasi: 1. Pendini e sottostruttura; 2. Liberazione del vano; 3. Inserimento dei pannelli.</td>
</tr>
<tr>
<td>METHOD-NATURAL-STONE-FLOOR</td>
<td></td>
<td class="pbs-lang-col" data-lang="de" data-field="label">Natursteinboden</td>
<td class="pbs-lang-col" data-lang="de" data-field="definition">Natursteinplatten im Kleber- oder Mörtelbett verlegt, verfugt und imprägniert.</td>
<td class="pbs-lang-col" data-lang="de" data-field="scope_note">Schritte: 1. Untergrundprüfung; 2. Grundieren und Spachteln; 3. Im Kleber verlegen; 4. Verfugen und Versiegeln; 5. Sockelleisten und Übergänge.</td>
<td class="pbs-lang-col" data-lang="en" data-field="label">Natural stone floor</td>
<td class="pbs-lang-col" data-lang="en" data-field="definition">Natural stone slabs laid in adhesive or mortar bed, grouted and impregnated.</td>
<td class="pbs-lang-col" data-lang="en" data-field="scope_note">Steps: 1. Substrate check; 2. Prime and level; 3. Lay in adhesive; 4. Grout and seal; 5. Skirting and transitions.</td>
<td class="pbs-lang-col" data-lang="fr" data-field="label">Sol en pierre naturelle</td>
<td class="pbs-lang-col" data-lang="fr" data-field="definition">Dalles en pierre naturelle posées au mortier-colle ou au mortier, jointoyées et imprégnées.</td>
<td class="pbs-lang-col" data-lang="fr" data-field="scope_note">Étapes: 1. Contrôle du support; 2. Primaire et ragréage; 3. Pose au mortier-colle; 4. Jointoiement et étanchéité; 5. Plinthes et transitions.</td>
<td class="pbs-lang-col" data-lang="it" data-field="label">Pavimento in pietra naturale</td>
<td class="pbs-lang-col" data-lang="it" data-field="definition">Lastre in pietra naturale posate in colla o malta, stuccate e impregnate.</td>
<td class="pbs-lang-col" data-lang="it" data-field="scope_note">Fasi: 1. Controllo del supporto; 2. Primer e livellamento; 3. Posa in colla; 4. Stuccatura e sigillatura; 5. Zoccolini e raccordi.</td>
</tr>
<tr>
<td>METHOD-NATURAL-STONE-VENTILATED-FACADE</td>
<td></td>
<td class="pbs-lang-col" data-lang="de" data-field="label">Hinterlüftete Natursteinfassade</td>
<td class="pbs-lang-col" data-lang="de" data-field="definition">Natursteinplatten an Ankern oder Schienen vor Dämmung mit Hinterlüftung.</td>
<td class="pbs-lang-col" data-lang="de" data-field="scope_note">Schritte: 1. Wandhalter; 2. Dämmung; 3. Winddichtung und Tragprofile; 4. Bekleidung; 5. Abschlüsse und Bleche.</td>
<td class="pbs-lang-col" data-lang="en" data-field="label">Ventilated natural stone facade</td>
<td class="pbs-lang-col" data-lang="en" data-field="definition">Natural stone slabs hung on anchors or rails in front of insulation with a ventilated cavity.</td>
<td class="pbs-lang-col" data-lang="en" data-field="scope_note">Steps: 1. Brackets; 2. Insulation; 3. Wind barrier and rails; 4. Cladding; 5. Closures and flashings.</td>
<td class="pbs-lang-col" data-lang="fr" data-field="label">Façade ventilée en pierre naturelle</td>
<td class="pbs-lang-col" data-lang="fr" data-field="definition">Dalles en pierre naturelle accrochées sur ancrages ou rails devant l&#x27;isolation avec lame d&#x27;air.</td>
<td class="pbs-lang-col" data-lang="fr" data-field="scope_note">Étapes: 1. Consoles; 2. Isolation; 3. Pare-vent et profilés porteurs; 4. Bardage; 5. Habillages et tôles.</td>
<td class="pbs-lang-col" data-lang="it" data-field="label">Facciata ventilata in pietra naturale</td>
<td class="pbs-lang-col" data-lang="it" data-field="definition">Lastre in pietra naturale montate su ancoraggi o guide davanti all&#x27;isolamento con intercapedine ventilata.</td>
<td class="pbs-lang-col" data-lang="it" data-field="scope_note">Fasi: 1. Supporti a parete; 2. Isolamento; 3. Barriera al vento e profili portanti; 4. Rivestimento; 5. Chiusure e lamierini.</td>
</tr>
<tr>
<td>METHOD-NATURAL-STONE-WALL-ANCHORED</td>
<td></td>
<td class="pbs-lang-col" data-lang="de" data-field="label">Verankerte Natursteinbekleidung</td>
<td class="pbs-lang-col" data-lang="de" data-field="definition">Natursteinplatten an nichtrostenden Ankern vor der Wand versetzt.</td>
<td class="pbs-lang-col" data-lang="de" data-field="scope_note">Schritte: 1. Anker; 2. Platten versetzen.</td>
<td class="pbs-lang-col" data-lang="en" data-field="label">Anchored natural stone wall cladding</td>
<td class="pbs-lang-col" data-lang="en" data-field="definition">Natural stone slabs hung on stainless anchors in front of the wall.</td>
<td class="pbs-lang-col" data-lang="en" data-field="scope_note">Steps: 1. Anchors; 2. Hang panels.</td>
<td class="pbs-lang-col" data-lang="fr" data-field="label">Habillage mural en pierre naturelle ancrée</td>
<td class="pbs-lang-col" data-lang="fr" data-field="definition">Dalles en pierre naturelle posées sur ancrages inoxydables devant le mur.</td>
<td class="pbs-lang-col" data-lang="fr" data-field="scope_note">Étapes: 1. Ancrages; 2. Pose des panneaux.</td>
<td class="pbs-lang-col" data-lang="it" data-field="label">Rivestimento murale in pietra naturale ancorata</td>
<td class="pbs-lang-col" data-lang="it" data-field="definition">Lastre in pietra naturale montate su ancoraggi inossidabili davanti alla parete.</td>
<td class="pbs-lang-col" data-lang="it" data-field="scope_note">Fasi: 1. Ancoraggi; 2. Montaggio dei pannelli.</td>
</tr>
<tr>
<td>METHOD-NATURAL-STONE-WALL-BONDED</td>
<td></td>
<td class="pbs-lang-col" data-lang="de" data-field="label">Geklebte Natursteinbekleidung</td>
<td class="pbs-lang-col" data-lang="de" data-field="definition">Dünne Natursteinplatten im Kleber auf die Wand verlegt.</td>
<td class="pbs-lang-col" data-lang="de" data-field="scope_note">Schritte: 1. Untergrundprüfung; 2. Spachteln und Grundieren; 3. Im Kleber verlegen; 4. Verfugen und Versiegeln.</td>
<td class="pbs-lang-col" data-lang="en" data-field="label">Bonded natural stone wall cladding</td>
<td class="pbs-lang-col" data-lang="en" data-field="definition">Thin natural stone slabs bonded in adhesive on the wall.</td>
<td class="pbs-lang-col" data-lang="en" data-field="scope_note">Steps: 1. Substrate check; 2. Fill and prime; 3. Lay in adhesive; 4. Grout and seal.</td>
<td class="pbs-lang-col" data-lang="fr" data-field="label">Habillage mural en pierre naturelle collée</td>
<td class="pbs-lang-col" data-lang="fr" data-field="definition">Dalles minces en pierre naturelle collées sur le mur.</td>
<td class="pbs-lang-col" data-lang="fr" data-field="scope_note">Étapes: 1. Contrôle du support; 2. Enduit et primaire; 3. Pose au mortier-colle; 4. Jointoiement et étanchéité.</td>
<td class="pbs-lang-col" data-lang="it" data-field="label">Rivestimento murale in pietra naturale incollata</td>
<td class="pbs-lang-col" data-lang="it" data-field="definition">Lastre sottili in pietra naturale incollate sulla parete.</td>
<td class="pbs-lang-col" data-lang="it" data-field="scope_note">Fasi: 1. Controllo del supporto; 2. Stuccatura e primer; 3. Posa in colla; 4. Stuccatura e sigillatura.</td>
</tr>
<tr>
<td>METHOD-PAD-FOOTING</td>
<td></td>
<td class="pbs-lang-col" data-lang="de" data-field="label">Einzelfundament</td>
<td class="pbs-lang-col" data-lang="de" data-field="definition">Bewehrtes Einzelfundament unter einer Stütze, in einer Fundamentgrube betoniert.</td>
<td class="pbs-lang-col" data-lang="de" data-field="scope_note">Schritte: 1. Magerbeton; 2. Bewehrung; 3. Betonieren und Nachbehandeln.</td>
<td class="pbs-lang-col" data-lang="en" data-field="label">Pad footing</td>
<td class="pbs-lang-col" data-lang="en" data-field="definition">Isolated reinforced concrete footing under a column, cast in an excavated pit.</td>
<td class="pbs-lang-col" data-lang="en" data-field="scope_note">Steps: 1. Blinding; 2. Reinforcement; 3. Pour and cure.</td>
<td class="pbs-lang-col" data-lang="fr" data-field="label">Semelle isolée</td>
<td class="pbs-lang-col" data-lang="fr" data-field="definition">Semelle isolée en béton armé sous un poteau, coulée dans une fouille.</td>
<td class="pbs-lang-col" data-lang="fr" data-field="scope_note">Étapes: 1. Béton de propreté; 2. Armature; 3. Bétonnage et cure.</td>
<td class="pbs-lang-col" data-lang="it" data-field="label">Plinto isolato</td>
<td class="pbs-lang-col" data-lang="it" data-field="definition">Plinto isolato in calcestruzzo armato sotto un pilastro, gettato in una fossa.</td>
<td class="pbs-lang-col" data-lang="it" data-field="scope_note">Fasi: 1. Magrone; 2. Armatura; 3. Getto e maturazione.</td>
</tr>
<tr>
<td>METHOD-PARQUET-FLOOR</td>
<td></td>
<td class="pbs-lang-col" data-lang="de" data-field="label">Parkett</td>
<td class="pbs-lang-col" data-lang="de" data-field="definition">Massiv- oder Mehrschichtparkett auf Unterlagsboden geklebt, geschliffen und behandelt.</td>
<td class="pbs-lang-col" data-lang="de" data-field="scope_note">Schritte: 1. Untergrundprüfung; 2. Grundieren und Spachteln; 3. Verlegen und Kleben; 4. Schleifen und Behandeln; 5. Sockelleisten und Übergänge.</td>
<td class="pbs-lang-col" data-lang="en" data-field="label">Parquet floor</td>
<td class="pbs-lang-col" data-lang="en" data-field="definition">Solid or engineered wood parquet glued to screed, sanded and finished.</td>
<td class="pbs-lang-col" data-lang="en" data-field="scope_note">Steps: 1. Substrate check; 2. Prime and level; 3. Lay and bond; 4. Sand and finish; 5. Skirting and transitions.</td>
<td class="pbs-lang-col" data-lang="fr" data-field="label">Parquet</td>
<td class="pbs-lang-col" data-lang="fr" data-field="definition">Parquet massif ou multicouche collé sur chape, poncé et traité.</td>
<td class="pbs-lang-col" data-lang="fr" data-field="scope_note">Étapes: 1. Contrôle du support; 2. Primaire et ragréage; 3. Pose et collage; 4. Ponçage et finition; 5. Plinthes et transitions.</td>
<td class="pbs-lang-col" data-lang="it" data-field="label">Parquet</td>
<td class="pbs-lang-col" data-lang="it" data-field="definition">Parquet massiccio o multistrato incollato sul massetto, levigato e trattato.</td>
<td class="pbs-lang-col" data-lang="it" data-field="scope_note">Fasi: 1. Controllo del supporto; 2. Primer e livellamento; 3. Posa e incollaggio; 4. Levigatura e trattamento; 5. Zoccolini e raccordi.</td>
</tr>
<tr>
<td>METHOD-PERFORATED-METAL-RAILING</td>
<td></td>
<td class="pbs-lang-col" data-lang="de" data-field="label">Lochblechgeländer</td>
<td class="pbs-lang-col" data-lang="de" data-field="definition">Geländer mit Füllungen aus Loch- oder Streckmetall zwischen Pfosten.</td>
<td class="pbs-lang-col" data-lang="de" data-field="scope_note">Schritte: 1. Pfosten und Befestigung; 2. Füllungen und Handlauf; 3. Höhen- und Öffnungskontrolle.</td>
<td class="pbs-lang-col" data-lang="en" data-field="label">Perforated metal railing</td>
<td class="pbs-lang-col" data-lang="en" data-field="definition">Railing with perforated or expanded metal infill panels between posts.</td>
<td class="pbs-lang-col" data-lang="en" data-field="scope_note">Steps: 1. Posts and fixings; 2. Infill panels and handrail; 3. Height and opening check.</td>
<td class="pbs-lang-col" data-lang="fr" data-field="label">Garde-corps en tôle perforée</td>
<td class="pbs-lang-col" data-lang="fr" data-field="definition">Garde-corps avec remplissages en tôle perforée ou déployée entre montants.</td>
<td class="pbs-lang-col" data-lang="fr" data-field="scope_note">Étapes: 1. Montants et fixations; 2. Remplissages et main courante; 3. Contrôle de hauteur et d&#x27;ouverture.</td>
<td class="pbs-lang-col" data-lang="it" data-field="label">Parapetto in lamiera forata</td>
<td class="pbs-lang-col" data-lang="it" data-field="definition">Parapetto con riempimenti in lamiera forata o stirata tra montanti.</td>
<td class="pbs-lang-col" data-lang="it" data-field="scope_note">Fasi: 1. Montanti e fissaggi; 2. Riempimenti e corrimano; 3. Controllo di altezza e aperture.</td>
</tr>
<tr>
<td>METHOD-PERMANENT-SHORING-WALL</td>
<td></td>
<td class="pbs-lang-col" data-lang="de" data-field="label">Dauerhafter Baugrubenabschluss</td>
<td class="pbs-lang-col" data-lang="de" data-field="definition">Bohrpfahl-, Spund- oder verankerte Wand, die die Baugrube sichert und Teil des Bauwerks bleibt.</td>
<td class="pbs-lang-col" data-lang="de" data-field="scope_note">Schritte: 1. Leitwand und Absteckung; 2. Wandelemente herstellen; 3. Aushub und Verankerung.</td>
<td class="pbs-lang-col" data-lang="en" data-field="label">Permanent excavation support wall</td>
<td class="pbs-lang-col" data-lang="en" data-field="definition">Bored pile, sheet pile, or anchored wall that supports the excavation and stays part of the building.</td>
<td class="pbs-lang-col" data-lang="en" data-field="scope_note">Steps: 1. Guide wall and setting out; 2. Install wall elements; 3. Excavate and anchor.</td>
<td class="pbs-lang-col" data-lang="fr" data-field="label">Paroi de soutènement permanente</td>
<td class="pbs-lang-col" data-lang="fr" data-field="definition">Paroi en pieux forés, palplanches ou ancrée qui soutient la fouille et reste partie de l&#x27;ouvrage.</td>
<td class="pbs-lang-col" data-lang="fr" data-field="scope_note">Étapes: 1. Murets-guides et implantation; 2. Exécution des éléments de paroi; 3. Fouille et ancrage.</td>
<td class="pbs-lang-col" data-lang="it" data-field="label">Parete di sostegno permanente dello scavo</td>
<td class="pbs-lang-col" data-lang="it" data-field="definition">Parete a pali trivellati, palancole o ancorata che sostiene lo scavo e resta parte dell&#x27;edificio.</td>
<td class="pbs-lang-col" data-lang="it" data-field="scope_note">Fasi: 1. Muri guida e tracciamento; 2. Realizzazione degli elementi di parete; 3. Scavo e ancoraggio.</td>
</tr>
<tr>
<td>METHOD-PITCHED-ROOF-WINDOW</td>
<td></td>
<td class="pbs-lang-col" data-lang="de" data-field="label">Dachflächenfenster</td>
<td class="pbs-lang-col" data-lang="de" data-field="definition">Dachfenster zwischen den Sparren mit Eindeckrahmen zur Dacheindeckung.</td>
<td class="pbs-lang-col" data-lang="de" data-field="scope_note">Schritte: 1. Öffnungskontrolle; 2. Rahmen befestigen; 3. Anschluss abdichten; 4. Verglasung und Flügel.</td>
<td class="pbs-lang-col" data-lang="en" data-field="label">Pitched roof window</td>
<td class="pbs-lang-col" data-lang="en" data-field="definition">Roof window set between rafters with a flashing kit to the roof covering.</td>
<td class="pbs-lang-col" data-lang="en" data-field="scope_note">Steps: 1. Opening check; 2. Fix frame; 3. Seal connection; 4. Glazing and sashes.</td>
<td class="pbs-lang-col" data-lang="fr" data-field="label">Fenêtre de toit</td>
<td class="pbs-lang-col" data-lang="fr" data-field="definition">Fenêtre de toit posée entre chevrons avec kit d&#x27;habillage vers la couverture.</td>
<td class="pbs-lang-col" data-lang="fr" data-field="scope_note">Étapes: 1. Contrôle de l&#x27;ouverture; 2. Fixation du cadre; 3. Étanchéité du raccordement; 4. Vitrage et vantaux.</td>
<td class="pbs-lang-col" data-lang="it" data-field="label">Finestra da tetto</td>
<td class="pbs-lang-col" data-lang="it" data-field="definition">Finestra da tetto posata tra i travetti con kit di scossalina verso la copertura.</td>
<td class="pbs-lang-col" data-lang="it" data-field="scope_note">Fasi: 1. Controllo dell&#x27;apertura; 2. Fissaggio del telaio; 3. Sigillatura del collegamento; 4. Vetrazione e ante.</td>
</tr>
<tr>
<td>METHOD-PRECAST-BASEMENT-WALL</td>
<td></td>
<td class="pbs-lang-col" data-lang="de" data-field="label">Betonelement-Untergeschosswand</td>
<td class="pbs-lang-col" data-lang="de" data-field="definition">Untergeschosswand aus Fertig- oder Doppelwandelementen, auf der Bodenplatte versetzt und vor Ort verfüllt bzw. verbunden.</td>
<td class="pbs-lang-col" data-lang="de" data-field="scope_note">Schritte: 1. Einmessen; 2. Elemente versetzen; 3. Kernbeton und Fugen.</td>
<td class="pbs-lang-col" data-lang="en" data-field="label">Precast basement wall</td>
<td class="pbs-lang-col" data-lang="en" data-field="definition">Basement wall of precast or double-wall elements set on the base slab and filled or connected on site.</td>
<td class="pbs-lang-col" data-lang="en" data-field="scope_note">Steps: 1. Setting out; 2. Set elements; 3. Core fill and joints.</td>
<td class="pbs-lang-col" data-lang="fr" data-field="label">Mur de sous-sol en éléments préfabriqués</td>
<td class="pbs-lang-col" data-lang="fr" data-field="definition">Mur de sous-sol en éléments préfabriqués ou double paroi, posés sur la dalle de base et remplis ou assemblés sur site.</td>
<td class="pbs-lang-col" data-lang="fr" data-field="scope_note">Étapes: 1. Implantation; 2. Pose des éléments; 3. Béton de noyau et joints.</td>
<td class="pbs-lang-col" data-lang="it" data-field="label">Parete di cantina in elementi prefabbricati</td>
<td class="pbs-lang-col" data-lang="it" data-field="definition">Parete di cantina in elementi prefabbricati o a doppia parete, posati sulla soletta di base e riempiti o collegati in cantiere.</td>
<td class="pbs-lang-col" data-lang="it" data-field="scope_note">Fasi: 1. Tracciamento; 2. Posa degli elementi; 3. Calcestruzzo del nucleo e giunti.</td>
</tr>
<tr>
<td>METHOD-PRECAST-CONCRETE-BEAM</td>
<td></td>
<td class="pbs-lang-col" data-lang="de" data-field="label">Betonfertigträger</td>
<td class="pbs-lang-col" data-lang="de" data-field="definition">Im Werk gefertigter Betonträger, per Kran auf Lager versetzt und vor Ort verbunden.</td>
<td class="pbs-lang-col" data-lang="de" data-field="scope_note">Schritte: 1. Einmessen; 2. Element versetzen; 3. Anschlüsse vergiessen.</td>
<td class="pbs-lang-col" data-lang="en" data-field="label">Precast concrete beam</td>
<td class="pbs-lang-col" data-lang="en" data-field="definition">Factory-made concrete beam set on bearings by crane and connected on site.</td>
<td class="pbs-lang-col" data-lang="en" data-field="scope_note">Steps: 1. Setting out; 2. Set element; 3. Grout connections.</td>
<td class="pbs-lang-col" data-lang="fr" data-field="label">Poutre en béton préfabriqué</td>
<td class="pbs-lang-col" data-lang="fr" data-field="definition">Poutre en béton fabriquée en usine, posée à la grue sur appuis et assemblée sur place.</td>
<td class="pbs-lang-col" data-lang="fr" data-field="scope_note">Étapes: 1. Implantation; 2. Pose de l&#x27;élément; 3. Scellement des assemblages.</td>
<td class="pbs-lang-col" data-lang="it" data-field="label">Trave in calcestruzzo prefabbricato</td>
<td class="pbs-lang-col" data-lang="it" data-field="definition">Trave in calcestruzzo prodotta in fabbrica, posata a gru sugli appoggi e collegata in opera.</td>
<td class="pbs-lang-col" data-lang="it" data-field="scope_note">Fasi: 1. Tracciamento; 2. Posa dell&#x27;elemento; 3. Sigillatura dei collegamenti.</td>
</tr>
<tr>
<td>METHOD-PRECAST-CONCRETE-COLUMN</td>
<td></td>
<td class="pbs-lang-col" data-lang="de" data-field="label">Betonfertigstütze</td>
<td class="pbs-lang-col" data-lang="de" data-field="definition">Im Werk gefertigte Betonstütze, per Kran versetzt und in Köcher oder Hülsen vergossen.</td>
<td class="pbs-lang-col" data-lang="de" data-field="scope_note">Schritte: 1. Einmessen; 2. Element versetzen; 3. Anschlüsse vergiessen.</td>
<td class="pbs-lang-col" data-lang="en" data-field="label">Precast concrete column</td>
<td class="pbs-lang-col" data-lang="en" data-field="definition">Factory-made concrete column set by crane and grouted into pocket or sleeves.</td>
<td class="pbs-lang-col" data-lang="en" data-field="scope_note">Steps: 1. Setting out; 2. Set element; 3. Grout connections.</td>
<td class="pbs-lang-col" data-lang="fr" data-field="label">Poteau en béton préfabriqué</td>
<td class="pbs-lang-col" data-lang="fr" data-field="definition">Poteau en béton fabriqué en usine, posé à la grue et injecté dans réservation ou manchons.</td>
<td class="pbs-lang-col" data-lang="fr" data-field="scope_note">Étapes: 1. Implantation; 2. Pose de l&#x27;élément; 3. Scellement des assemblages.</td>
<td class="pbs-lang-col" data-lang="it" data-field="label">Pilastro in calcestruzzo prefabbricato</td>
<td class="pbs-lang-col" data-lang="it" data-field="definition">Pilastro in calcestruzzo prodotto in fabbrica, posato a gru e iniettato in pozzetto o manicotti.</td>
<td class="pbs-lang-col" data-lang="it" data-field="scope_note">Fasi: 1. Tracciamento; 2. Posa dell&#x27;elemento; 3. Sigillatura dei collegamenti.</td>
</tr>
<tr>
<td>METHOD-PRECAST-CONCRETE-STAIR</td>
<td></td>
<td class="pbs-lang-col" data-lang="de" data-field="label">Betonfertigtreppe</td>
<td class="pbs-lang-col" data-lang="de" data-field="definition">Im Werk gefertigter Betontreppenlauf, per Kran auf Trittschalllager an den Podesten versetzt.</td>
<td class="pbs-lang-col" data-lang="de" data-field="scope_note">Schritte: 1. Einmessen; 2. Element versetzen; 3. Anschlüsse vergiessen.</td>
<td class="pbs-lang-col" data-lang="en" data-field="label">Precast concrete stair</td>
<td class="pbs-lang-col" data-lang="en" data-field="definition">Factory-made concrete flight set by crane on acoustic bearings at the landings.</td>
<td class="pbs-lang-col" data-lang="en" data-field="scope_note">Steps: 1. Setting out; 2. Set element; 3. Grout connections.</td>
<td class="pbs-lang-col" data-lang="fr" data-field="label">Escalier en béton préfabriqué</td>
<td class="pbs-lang-col" data-lang="fr" data-field="definition">Volée en béton fabriquée en usine, posée à la grue sur appuis antivibratoires aux paliers.</td>
<td class="pbs-lang-col" data-lang="fr" data-field="scope_note">Étapes: 1. Implantation; 2. Pose de l&#x27;élément; 3. Scellement des assemblages.</td>
<td class="pbs-lang-col" data-lang="it" data-field="label">Scala in calcestruzzo prefabbricato</td>
<td class="pbs-lang-col" data-lang="it" data-field="definition">Rampa in calcestruzzo prodotta in fabbrica, posata a gru su appoggi anticalpestio ai pianerottoli.</td>
<td class="pbs-lang-col" data-lang="it" data-field="scope_note">Fasi: 1. Tracciamento; 2. Posa dell&#x27;elemento; 3. Sigillatura dei collegamenti.</td>
</tr>
<tr>
<td>METHOD-PRECAST-PARAPET</td>
<td></td>
<td class="pbs-lang-col" data-lang="de" data-field="label">Betonfertigteilbrüstung</td>
<td class="pbs-lang-col" data-lang="de" data-field="definition">Im Werk gefertigte Brüstungselemente aus Beton, am Deckenrand versetzt und verbunden.</td>
<td class="pbs-lang-col" data-lang="de" data-field="scope_note">Schritte: 1. Einmessen; 2. Element versetzen; 3. Anschlüsse vergiessen; 4. Höhen- und Öffnungskontrolle.</td>
<td class="pbs-lang-col" data-lang="en" data-field="label">Precast parapet</td>
<td class="pbs-lang-col" data-lang="en" data-field="definition">Factory-made concrete parapet elements set on the slab edge and connected.</td>
<td class="pbs-lang-col" data-lang="en" data-field="scope_note">Steps: 1. Setting out; 2. Set element; 3. Grout connections; 4. Height and opening check.</td>
<td class="pbs-lang-col" data-lang="fr" data-field="label">Garde-corps préfabriqué en béton</td>
<td class="pbs-lang-col" data-lang="fr" data-field="definition">Éléments de garde-corps en béton fabriqués en usine, posés au bord de dalle et assemblés.</td>
<td class="pbs-lang-col" data-lang="fr" data-field="scope_note">Étapes: 1. Implantation; 2. Pose de l&#x27;élément; 3. Scellement des assemblages; 4. Contrôle de hauteur et d&#x27;ouverture.</td>
<td class="pbs-lang-col" data-lang="it" data-field="label">Parapetto prefabbricato in calcestruzzo</td>
<td class="pbs-lang-col" data-lang="it" data-field="definition">Elementi di parapetto in calcestruzzo prodotti in fabbrica, posati sul bordo di soletta e collegati.</td>
<td class="pbs-lang-col" data-lang="it" data-field="scope_note">Fasi: 1. Tracciamento; 2. Posa dell&#x27;elemento; 3. Sigillatura dei collegamenti; 4. Controllo di altezza e aperture.</td>
</tr>
<tr>
<td>METHOD-PREFAB-CONCRETE-SLAB</td>
<td></td>
<td class="pbs-lang-col" data-lang="de" data-field="label">Betonelementdecke</td>
<td class="pbs-lang-col" data-lang="de" data-field="definition">Decke aus vorgefertigten Betonelementen oder Hohldielen, per Kran verlegt, mit Ortbetonergänzung und Fugenverguss.</td>
<td class="pbs-lang-col" data-lang="de" data-field="scope_note">Schritte: 1. Spriessung; 2. Elemente verlegen; 3. Fugen- und Aufbetonbewehrung; 4. Einlagen und Aussparungen; 5. Aufbeton und Fugenverguss; 6. Spriessung entfernen; 7. Brandschutzabschottung.</td>
<td class="pbs-lang-col" data-lang="en" data-field="label">Precast concrete slab</td>
<td class="pbs-lang-col" data-lang="en" data-field="definition">Slab of precast concrete planks or hollow-core units set by crane, with in-situ topping and joint grouting.</td>
<td class="pbs-lang-col" data-lang="en" data-field="scope_note">Steps: 1. Shoring; 2. Set elements; 3. Joint and topping reinforcement; 4. Embeds and openings; 5. Topping and joint grout; 6. Remove shoring; 7. Firestop.</td>
<td class="pbs-lang-col" data-lang="fr" data-field="label">Dalle en éléments préfabriqués</td>
<td class="pbs-lang-col" data-lang="fr" data-field="definition">Dalle en prédalles ou hourdis préfabriqués posés à la grue, avec chape rapportée et scellement des joints.</td>
<td class="pbs-lang-col" data-lang="fr" data-field="scope_note">Étapes: 1. Étaiement; 2. Pose des éléments; 3. Armature des joints et de la chape rapportée; 4. Inserts et réservations; 5. Chape rapportée et scellement des joints; 6. Retrait de l&#x27;étaiement; 7. Calfeutrement coupe-feu.</td>
<td class="pbs-lang-col" data-lang="it" data-field="label">Soletta in elementi prefabbricati</td>
<td class="pbs-lang-col" data-lang="it" data-field="definition">Soletta in predalles o lastre alveolari prefabbricate posate a gru, con soletta collaborante e stilatura dei giunti.</td>
<td class="pbs-lang-col" data-lang="it" data-field="scope_note">Fasi: 1. Puntellatura; 2. Posa degli elementi; 3. Armatura dei giunti e della soletta collaborante; 4. Inserti e vani; 5. Soletta collaborante e stilatura dei giunti; 6. Rimozione della puntellatura; 7. Sigillatura antincendio.</td>
</tr>
<tr>
<td>METHOD-PREFAB-CONCRETE-WALL</td>
<td></td>
<td class="pbs-lang-col" data-lang="de" data-field="label">Betonelementwand</td>
<td class="pbs-lang-col" data-lang="de" data-field="definition">Wand aus vorgefertigten Normalbetonelementen mit werkseitigen Einlagen, per Kran auf Futterplatten versetzt und durch Vergiessen verbunden.</td>
<td class="pbs-lang-col" data-lang="de" data-field="scope_note">Schritte: 1. Einmessen; 2. Eingangskontrolle; 3. Elemente versetzen; 4. Verbinden; 5. Fugen; 6. Brandschutzabschottung.</td>
<td class="pbs-lang-col" data-lang="en" data-field="label">Precast concrete wall</td>
<td class="pbs-lang-col" data-lang="en" data-field="definition">Wall of precast normal-weight concrete elements with factory-set embeds, set by crane on shims and connected by grouting.</td>
<td class="pbs-lang-col" data-lang="en" data-field="scope_note">Steps: 1. Setting out; 2. Delivery check; 3. Erect elements; 4. Connect; 5. Joints; 6. Firestop.</td>
<td class="pbs-lang-col" data-lang="fr" data-field="label">Mur en éléments préfabriqués en béton</td>
<td class="pbs-lang-col" data-lang="fr" data-field="definition">Mur en éléments préfabriqués de béton normal avec inserts d&#x27;usine, posés à la grue sur cales et reliés par injection.</td>
<td class="pbs-lang-col" data-lang="fr" data-field="scope_note">Étapes: 1. Implantation; 2. Contrôle à réception; 3. Pose des éléments; 4. Raccordement; 5. Joints; 6. Calfeutrement coupe-feu.</td>
<td class="pbs-lang-col" data-lang="it" data-field="label">Parete in elementi prefabbricati di calcestruzzo</td>
<td class="pbs-lang-col" data-lang="it" data-field="definition">Parete in elementi prefabbricati di calcestruzzo normale con inserti di fabbrica, posati a gru su piastre di regolazione e collegati per iniezione.</td>
<td class="pbs-lang-col" data-lang="it" data-field="scope_note">Fasi: 1. Tracciamento; 2. Controllo in ingresso; 3. Posizionamento elementi; 4. Collegamento; 5. Giunti; 6. Sigillatura antincendio.</td>
</tr>
<tr>
<td>METHOD-PREFAB-MODULAR-METAL-FACADE</td>
<td></td>
<td class="pbs-lang-col" data-lang="de" data-field="label">Vorgefertigte Metall-Modulfassade</td>
<td class="pbs-lang-col" data-lang="de" data-field="definition">Geschosshohe Metall-Fassadenmodule mit integrierter Dämmung und Bekleidung, an Ankern eingehängt.</td>
<td class="pbs-lang-col" data-lang="de" data-field="scope_note">Schritte: 1. Anker; 2. Eingangskontrolle; 3. Module einhängen; 4. Fugen und Abschlüsse.</td>
<td class="pbs-lang-col" data-lang="en" data-field="label">Prefabricated modular metal facade</td>
<td class="pbs-lang-col" data-lang="en" data-field="definition">Storey-high metal facade modules with integrated insulation and cladding, hung on anchors.</td>
<td class="pbs-lang-col" data-lang="en" data-field="scope_note">Steps: 1. Anchors; 2. Delivery check; 3. Hang modules; 4. Joints and closures.</td>
<td class="pbs-lang-col" data-lang="fr" data-field="label">Façade métallique modulaire préfabriquée</td>
<td class="pbs-lang-col" data-lang="fr" data-field="definition">Modules de façade métalliques de hauteur d&#x27;étage avec isolation et bardage intégrés, accrochés sur ancrages.</td>
<td class="pbs-lang-col" data-lang="fr" data-field="scope_note">Étapes: 1. Ancrages; 2. Contrôle à la livraison; 3. Accrochage des modules; 4. Joints et habillages.</td>
<td class="pbs-lang-col" data-lang="it" data-field="label">Facciata metallica modulare prefabbricata</td>
<td class="pbs-lang-col" data-lang="it" data-field="definition">Moduli di facciata metallici a tutta altezza con isolamento e rivestimento integrati, montati su ancoraggi.</td>
<td class="pbs-lang-col" data-lang="it" data-field="scope_note">Fasi: 1. Ancoraggi; 2. Controllo in ingresso; 3. Montaggio dei moduli; 4. Giunti e chiusure.</td>
</tr>
<tr>
<td>METHOD-PREFAB-MODULAR-TIMBER-FACADE</td>
<td></td>
<td class="pbs-lang-col" data-lang="de" data-field="label">Vorgefertigte Holz-Modulfassade</td>
<td class="pbs-lang-col" data-lang="de" data-field="definition">Geschosshohe Holzrahmen-Fassadenmodule mit Dämmung und Bekleidung, an Ankern eingehängt.</td>
<td class="pbs-lang-col" data-lang="de" data-field="scope_note">Schritte: 1. Anker; 2. Eingangskontrolle; 3. Module einhängen; 4. Fugen und Abschlüsse.</td>
<td class="pbs-lang-col" data-lang="en" data-field="label">Prefabricated modular timber facade</td>
<td class="pbs-lang-col" data-lang="en" data-field="definition">Storey-high timber frame facade modules with insulation and cladding, hung on anchors.</td>
<td class="pbs-lang-col" data-lang="en" data-field="scope_note">Steps: 1. Anchors; 2. Delivery check; 3. Hang modules; 4. Joints and closures.</td>
<td class="pbs-lang-col" data-lang="fr" data-field="label">Façade bois modulaire préfabriquée</td>
<td class="pbs-lang-col" data-lang="fr" data-field="definition">Modules de façade à ossature bois de hauteur d&#x27;étage avec isolation et bardage, accrochés sur ancrages.</td>
<td class="pbs-lang-col" data-lang="fr" data-field="scope_note">Étapes: 1. Ancrages; 2. Contrôle à la livraison; 3. Accrochage des modules; 4. Joints et habillages.</td>
<td class="pbs-lang-col" data-lang="it" data-field="label">Facciata in legno modulare prefabbricata</td>
<td class="pbs-lang-col" data-lang="it" data-field="definition">Moduli di facciata a telaio ligneo a tutta altezza con isolamento e rivestimento, montati su ancoraggi.</td>
<td class="pbs-lang-col" data-lang="it" data-field="scope_note">Fasi: 1. Ancoraggi; 2. Controllo in ingresso; 3. Montaggio dei moduli; 4. Giunti e chiusure.</td>
</tr>
<tr>
<td>METHOD-PV-ROOF-INTEGRATED</td>
<td></td>
<td class="pbs-lang-col" data-lang="de" data-field="label">Indach-Photovoltaik</td>
<td class="pbs-lang-col" data-lang="de" data-field="definition">Photovoltaikmodule anstelle der Dacheindeckung, in wasserführendem Montagesystem auf Lattung verlegt.</td>
<td class="pbs-lang-col" data-lang="de" data-field="scope_note">Schritte: 1. Unterdach und Konterlattung; 2. Lattung; 3. Montagesystem und Module; 4. Elektrischer Anschluss; 5. Anschlussbleche und Rinnen.</td>
<td class="pbs-lang-col" data-lang="en" data-field="label">Roof-integrated photovoltaics</td>
<td class="pbs-lang-col" data-lang="en" data-field="definition">Photovoltaic modules replacing the roof covering, laid in a watertight mounting system on battens.</td>
<td class="pbs-lang-col" data-lang="en" data-field="scope_note">Steps: 1. Underlay and counter-battens; 2. Battens; 3. Mounting system and modules; 4. Electrical connection; 5. Flashings and gutters.</td>
<td class="pbs-lang-col" data-lang="fr" data-field="label">Photovoltaïque intégré en toiture</td>
<td class="pbs-lang-col" data-lang="fr" data-field="definition">Modules photovoltaïques remplaçant la couverture, posés dans un système de montage étanche sur lattage.</td>
<td class="pbs-lang-col" data-lang="fr" data-field="scope_note">Étapes: 1. Sous-toiture et contre-lattage; 2. Lattage; 3. Système de montage et modules; 4. Raccordement électrique; 5. Solins et gouttières.</td>
<td class="pbs-lang-col" data-lang="it" data-field="label">Fotovoltaico integrato in copertura</td>
<td class="pbs-lang-col" data-lang="it" data-field="definition">Moduli fotovoltaici in sostituzione della copertura, posati in un sistema di montaggio impermeabile su listellatura.</td>
<td class="pbs-lang-col" data-lang="it" data-field="scope_note">Fasi: 1. Sottotetto e controlistellatura; 2. Listellatura; 3. Sistema di montaggio e moduli; 4. Collegamento elettrico; 5. Lamierini di raccordo e grondaie.</td>
</tr>
<tr>
<td>METHOD-PV-ROOF-MOUNTED</td>
<td></td>
<td class="pbs-lang-col" data-lang="de" data-field="label">Aufdach-Photovoltaik</td>
<td class="pbs-lang-col" data-lang="de" data-field="definition">Photovoltaikmodule auf Montagegestell über der fertigen Dacheindeckung, ballastiert oder durch sie befestigt.</td>
<td class="pbs-lang-col" data-lang="de" data-field="scope_note">Schritte: 1. Montagegestell; 2. Module; 3. Elektrischer Anschluss.</td>
<td class="pbs-lang-col" data-lang="en" data-field="label">Rack-mounted roof photovoltaics</td>
<td class="pbs-lang-col" data-lang="en" data-field="definition">Photovoltaic modules on a mounting rack over the finished roof covering, ballasted or fixed through it.</td>
<td class="pbs-lang-col" data-lang="en" data-field="scope_note">Steps: 1. Mounting rack; 2. Modules; 3. Electrical connection.</td>
<td class="pbs-lang-col" data-lang="fr" data-field="label">Photovoltaïque sur toiture</td>
<td class="pbs-lang-col" data-lang="fr" data-field="definition">Modules photovoltaïques sur châssis au-dessus de la couverture finie, lestés ou fixés à travers celle-ci.</td>
<td class="pbs-lang-col" data-lang="fr" data-field="scope_note">Étapes: 1. Châssis de montage; 2. Modules; 3. Raccordement électrique.</td>
<td class="pbs-lang-col" data-lang="it" data-field="label">Fotovoltaico su tetto</td>
<td class="pbs-lang-col" data-lang="it" data-field="definition">Moduli fotovoltaici su telaio sopra la copertura finita, zavorrati o fissati attraverso di essa.</td>
<td class="pbs-lang-col" data-lang="it" data-field="scope_note">Fasi: 1. Telaio di montaggio; 2. Moduli; 3. Collegamento elettrico.</td>
</tr>
<tr>
<td>METHOD-PVC-DOOR</td>
<td></td>
<td class="pbs-lang-col" data-lang="de" data-field="label">Kunststofftür</td>
<td class="pbs-lang-col" data-lang="de" data-field="definition">Kunststofftür mit verstärkten Profilen, in der Wand eingebaut.</td>
<td class="pbs-lang-col" data-lang="de" data-field="scope_note">Schritte: 1. Öffnungskontrolle; 2. Zarge setzen; 3. Anschluss abdichten; 4. Türblatt einhängen und beschlagen; 5. Funktionsprüfung.</td>
<td class="pbs-lang-col" data-lang="en" data-field="label">PVC door</td>
<td class="pbs-lang-col" data-lang="en" data-field="definition">PVC door with reinforced profiles, set into the wall.</td>
<td class="pbs-lang-col" data-lang="en" data-field="scope_note">Steps: 1. Opening check; 2. Set frame; 3. Seal connection; 4. Hang leaf and fit hardware; 5. Function test.</td>
<td class="pbs-lang-col" data-lang="fr" data-field="label">Porte PVC</td>
<td class="pbs-lang-col" data-lang="fr" data-field="definition">Porte PVC à profilés renforcés, posée dans le mur.</td>
<td class="pbs-lang-col" data-lang="fr" data-field="scope_note">Étapes: 1. Contrôle de l&#x27;ouverture; 2. Pose de l&#x27;huisserie; 3. Étanchéité du raccordement; 4. Pose du vantail et de la quincaillerie; 5. Essai de fonctionnement.</td>
<td class="pbs-lang-col" data-lang="it" data-field="label">Porta in PVC</td>
<td class="pbs-lang-col" data-lang="it" data-field="definition">Porta in PVC con profili rinforzati, posata nella parete.</td>
<td class="pbs-lang-col" data-lang="it" data-field="scope_note">Fasi: 1. Controllo dell&#x27;apertura; 2. Posa del telaio; 3. Sigillatura del collegamento; 4. Montaggio dell&#x27;anta e della ferramenta; 5. Prova di funzionamento.</td>
</tr>
<tr>
<td>METHOD-PVC-WINDOW</td>
<td></td>
<td class="pbs-lang-col" data-lang="de" data-field="label">Kunststofffenster</td>
<td class="pbs-lang-col" data-lang="de" data-field="definition">Kunststofffenster mit verstärkten Profilen und Isolierverglasung, in der Wandöffnung befestigt.</td>
<td class="pbs-lang-col" data-lang="de" data-field="scope_note">Schritte: 1. Öffnungskontrolle; 2. Rahmen befestigen; 3. Anschluss abdichten; 4. Verglasung und Flügel; 5. Fensterbank und Abschluss.</td>
<td class="pbs-lang-col" data-lang="en" data-field="label">PVC window</td>
<td class="pbs-lang-col" data-lang="en" data-field="definition">PVC window with reinforced profiles and insulating glazing, fixed in the wall opening.</td>
<td class="pbs-lang-col" data-lang="en" data-field="scope_note">Steps: 1. Opening check; 2. Fix frame; 3. Seal connection; 4. Glazing and sashes; 5. Sill and finishing.</td>
<td class="pbs-lang-col" data-lang="fr" data-field="label">Fenêtre PVC</td>
<td class="pbs-lang-col" data-lang="fr" data-field="definition">Fenêtre PVC à profilés renforcés et vitrage isolant, fixée dans l&#x27;ouverture murale.</td>
<td class="pbs-lang-col" data-lang="fr" data-field="scope_note">Étapes: 1. Contrôle de l&#x27;ouverture; 2. Fixation du cadre; 3. Étanchéité du raccordement; 4. Vitrage et vantaux; 5. Appui et finition.</td>
<td class="pbs-lang-col" data-lang="it" data-field="label">Finestra in PVC</td>
<td class="pbs-lang-col" data-lang="it" data-field="definition">Finestra in PVC con profili rinforzati e vetrocamera, fissata nell&#x27;apertura muraria.</td>
<td class="pbs-lang-col" data-lang="it" data-field="scope_note">Fasi: 1. Controllo dell&#x27;apertura; 2. Fissaggio del telaio; 3. Sigillatura del collegamento; 4. Vetrazione e ante; 5. Davanzale e finitura.</td>
</tr>
<tr>
<td>METHOD-RAFT-FOUNDATION</td>
<td></td>
<td class="pbs-lang-col" data-lang="de" data-field="label">Fundamentplatte</td>
<td class="pbs-lang-col" data-lang="de" data-field="definition">Bewehrte Bodenplatte, die die Gebäudelast über die ganze Grundfläche verteilt, auf Magerbeton und Dämmung wo vorgegeben.</td>
<td class="pbs-lang-col" data-lang="de" data-field="scope_note">Schritte: 1. Magerbeton; 2. Dämmung unter Platte; 3. Randschalung und Einlagen; 4. Bewehrung; 5. Betonieren und Nachbehandeln.</td>
<td class="pbs-lang-col" data-lang="en" data-field="label">Raft foundation</td>
<td class="pbs-lang-col" data-lang="en" data-field="definition">Reinforced concrete base slab spreading the building load over the whole footprint, on blinding and insulation where specified.</td>
<td class="pbs-lang-col" data-lang="en" data-field="scope_note">Steps: 1. Blinding; 2. Under-slab insulation; 3. Edge formwork and embeds; 4. Reinforcement; 5. Pour and cure.</td>
<td class="pbs-lang-col" data-lang="fr" data-field="label">Radier</td>
<td class="pbs-lang-col" data-lang="fr" data-field="definition">Dalle de fondation en béton armé répartissant la charge sur toute l&#x27;emprise, sur béton de propreté et isolation selon prescription.</td>
<td class="pbs-lang-col" data-lang="fr" data-field="scope_note">Étapes: 1. Béton de propreté; 2. Isolation sous dalle; 3. Coffrage de rive et inserts; 4. Armature; 5. Bétonnage et cure.</td>
<td class="pbs-lang-col" data-lang="it" data-field="label">Platea di fondazione</td>
<td class="pbs-lang-col" data-lang="it" data-field="definition">Platea in calcestruzzo armato che ripartisce il carico su tutta l&#x27;impronta, su magrone e isolamento dove prescritto.</td>
<td class="pbs-lang-col" data-lang="it" data-field="scope_note">Fasi: 1. Magrone; 2. Isolamento sotto la platea; 3. Cassero di bordo e inserti; 4. Armatura; 5. Getto e maturazione.</td>
</tr>
<tr>
<td>METHOD-RAMMED-EARTH-WALL</td>
<td></td>
<td class="pbs-lang-col" data-lang="de" data-field="label">Stampflehmwand</td>
<td class="pbs-lang-col" data-lang="de" data-field="definition">Wand aus vor Ort lagenweise in Schalung verdichtetem Lehm, auf erhöhtem Sockel erstellt und bis zur Austrocknung vor Regen geschützt.</td>
<td class="pbs-lang-col" data-lang="de" data-field="scope_note">Schritte: 1. Sockel; 2. Mischungsfreigabe; 3. Schalung; 4. Stampfen; 5. Ausschalen und Schützen.</td>
<td class="pbs-lang-col" data-lang="en" data-field="label">Rammed earth wall</td>
<td class="pbs-lang-col" data-lang="en" data-field="definition">Wall of earth compacted in layers in formwork on site, built on a raised base and protected from rain until dry.</td>
<td class="pbs-lang-col" data-lang="en" data-field="scope_note">Steps: 1. Base; 2. Mix approval; 3. Formwork; 4. Ramming; 5. Strike and protect.</td>
<td class="pbs-lang-col" data-lang="fr" data-field="label">Mur en pisé</td>
<td class="pbs-lang-col" data-lang="fr" data-field="definition">Mur en terre compactée par couches en coffrage sur chantier, construit sur socle surélevé et protégé de la pluie jusqu&#x27;au séchage.</td>
<td class="pbs-lang-col" data-lang="fr" data-field="scope_note">Étapes: 1. Socle; 2. Approbation du mélange; 3. Coffrage; 4. Pilonnage; 5. Décoffrage et protection.</td>
<td class="pbs-lang-col" data-lang="it" data-field="label">Parete in terra battuta</td>
<td class="pbs-lang-col" data-lang="it" data-field="definition">Parete in terra compressa a strati in cassero in cantiere, costruita su zoccolo rialzato e protetta dalla pioggia fino all&#x27;asciugatura.</td>
<td class="pbs-lang-col" data-lang="it" data-field="scope_note">Fasi: 1. Zoccolo; 2. Approvazione della miscela; 3. Cassero; 4. Battitura; 5. Scasseratura e protezione.</td>
</tr>
<tr>
<td>METHOD-RENDER-ETICS</td>
<td></td>
<td class="pbs-lang-col" data-lang="de" data-field="label">Verputzte Aussenwärmedämmung</td>
<td class="pbs-lang-col" data-lang="de" data-field="definition">Dämmplatten auf die Wand geklebt und gedübelt, armierter Grundputz und Deckputz.</td>
<td class="pbs-lang-col" data-lang="de" data-field="scope_note">Schritte: 1. Sockelprofil; 2. Dämmung kleben und dübeln; 3. Armierungsschicht; 4. Deckputz.</td>
<td class="pbs-lang-col" data-lang="en" data-field="label">Render on ETICS</td>
<td class="pbs-lang-col" data-lang="en" data-field="definition">Insulation boards bonded and anchored to the wall, reinforced base coat, and finishing render.</td>
<td class="pbs-lang-col" data-lang="en" data-field="scope_note">Steps: 1. Base profile; 2. Bond and anchor insulation; 3. Reinforced base coat; 4. Finishing render.</td>
<td class="pbs-lang-col" data-lang="fr" data-field="label">Enduit sur isolation thermique par l&#x27;extérieur</td>
<td class="pbs-lang-col" data-lang="fr" data-field="definition">Panneaux d&#x27;isolation collés et chevillés au mur, sous-enduit armé et enduit de finition.</td>
<td class="pbs-lang-col" data-lang="fr" data-field="scope_note">Étapes: 1. Profilé de socle; 2. Coller et cheviller l&#x27;isolation; 3. Sous-enduit armé; 4. Enduit de finition.</td>
<td class="pbs-lang-col" data-lang="it" data-field="label">Intonaco su cappotto termico</td>
<td class="pbs-lang-col" data-lang="it" data-field="definition">Pannelli isolanti incollati e tassellati alla parete, rasatura armata e intonaco di finitura.</td>
<td class="pbs-lang-col" data-lang="it" data-field="scope_note">Fasi: 1. Profilo di zoccolo; 2. Incollare e tassellare l&#x27;isolamento; 3. Rasatura armata; 4. Intonaco di finitura.</td>
</tr>
<tr>
<td>METHOD-ROLLING-GATE</td>
<td></td>
<td class="pbs-lang-col" data-lang="de" data-field="label">Rolltor</td>
<td class="pbs-lang-col" data-lang="de" data-field="definition">Tor aus Lamellen, die sich auf einer Welle über der Öffnung aufwickeln, mit Antrieb.</td>
<td class="pbs-lang-col" data-lang="de" data-field="scope_note">Schritte: 1. Öffnungskontrolle; 2. Führungen und Antrieb; 3. Welle und Behang; 4. Inbetriebnahme.</td>
<td class="pbs-lang-col" data-lang="en" data-field="label">Rolling gate</td>
<td class="pbs-lang-col" data-lang="en" data-field="definition">Gate of slats coiling on a barrel above the opening, with powered drive.</td>
<td class="pbs-lang-col" data-lang="en" data-field="scope_note">Steps: 1. Opening check; 2. Guides and drive; 3. Barrel and curtain; 4. Commissioning.</td>
<td class="pbs-lang-col" data-lang="fr" data-field="label">Porte enroulable</td>
<td class="pbs-lang-col" data-lang="fr" data-field="definition">Porte à lames s&#x27;enroulant sur un axe au-dessus de l&#x27;ouverture, avec motorisation.</td>
<td class="pbs-lang-col" data-lang="fr" data-field="scope_note">Étapes: 1. Contrôle de l&#x27;ouverture; 2. Guidages et motorisation; 3. Axe et tablier; 4. Mise en service.</td>
<td class="pbs-lang-col" data-lang="it" data-field="label">Portone avvolgibile</td>
<td class="pbs-lang-col" data-lang="it" data-field="definition">Portone a stecche che si avvolgono su un rullo sopra l&#x27;apertura, con motore.</td>
<td class="pbs-lang-col" data-lang="it" data-field="scope_note">Fasi: 1. Controllo dell&#x27;apertura; 2. Guide e motore; 3. Rullo e manto; 4. Messa in servizio.</td>
</tr>
<tr>
<td>METHOD-SEAMLESS-RESIN-FLOOR</td>
<td></td>
<td class="pbs-lang-col" data-lang="de" data-field="label">Fugenloser Kunstharzbelag</td>
<td class="pbs-lang-col" data-lang="de" data-field="definition">Epoxid-, Polyurethan- oder Methacrylatbeschichtung, fugenlos in Schichten auf vorbereiteten Unterlagsboden oder Beton aufgetragen.</td>
<td class="pbs-lang-col" data-lang="de" data-field="scope_note">Schritte: 1. Untergrundprüfung; 2. Kugelstrahlen und Grundieren; 3. Beschichten; 4. Sockelleisten und Übergänge.</td>
<td class="pbs-lang-col" data-lang="en" data-field="label">Seamless resin floor</td>
<td class="pbs-lang-col" data-lang="en" data-field="definition">Epoxy, polyurethane, or methacrylate coating applied seamlessly in layers on prepared screed or concrete.</td>
<td class="pbs-lang-col" data-lang="en" data-field="scope_note">Steps: 1. Substrate check; 2. Shot-blast and prime; 3. Apply coating; 4. Skirting and transitions.</td>
<td class="pbs-lang-col" data-lang="fr" data-field="label">Revêtement résine sans joints</td>
<td class="pbs-lang-col" data-lang="fr" data-field="definition">Revêtement époxy, polyuréthane ou méthacrylate appliqué sans joints en couches sur chape ou béton préparé.</td>
<td class="pbs-lang-col" data-lang="fr" data-field="scope_note">Étapes: 1. Contrôle du support; 2. Grenaillage et primaire; 3. Application du revêtement; 4. Plinthes et transitions.</td>
<td class="pbs-lang-col" data-lang="it" data-field="label">Rivestimento resinoso continuo</td>
<td class="pbs-lang-col" data-lang="it" data-field="definition">Rivestimento epoxy, poliuretanico o metacrilato applicato senza giunti a strati su massetto o calcestruzzo preparato.</td>
<td class="pbs-lang-col" data-lang="it" data-field="scope_note">Fasi: 1. Controllo del supporto; 2. Pallinatura e primer; 3. Applicazione del rivestimento; 4. Zoccolini e raccordi.</td>
</tr>
<tr>
<td>METHOD-SEAMLESS-WALL-COATING</td>
<td></td>
<td class="pbs-lang-col" data-lang="de" data-field="label">Fugenlose Wandbeschichtung</td>
<td class="pbs-lang-col" data-lang="de" data-field="definition">Fugenlose mineralische oder Kunstharzbeschichtung, in Schichten auf vorbereitete Wand gespachtelt.</td>
<td class="pbs-lang-col" data-lang="de" data-field="scope_note">Schritte: 1. Untergrundprüfung; 2. Spachteln und Grundieren; 3. Beschichten.</td>
<td class="pbs-lang-col" data-lang="en" data-field="label">Seamless wall coating</td>
<td class="pbs-lang-col" data-lang="en" data-field="definition">Seamless mineral or resin coating trowelled in layers on prepared wall.</td>
<td class="pbs-lang-col" data-lang="en" data-field="scope_note">Steps: 1. Substrate check; 2. Fill and prime; 3. Apply coating.</td>
<td class="pbs-lang-col" data-lang="fr" data-field="label">Revêtement mural sans joints</td>
<td class="pbs-lang-col" data-lang="fr" data-field="definition">Revêtement minéral ou résine sans joints, appliqué à la taloche en couches sur mur préparé.</td>
<td class="pbs-lang-col" data-lang="fr" data-field="scope_note">Étapes: 1. Contrôle du support; 2. Enduit et primaire; 3. Application du revêtement.</td>
<td class="pbs-lang-col" data-lang="it" data-field="label">Rivestimento murale continuo</td>
<td class="pbs-lang-col" data-lang="it" data-field="definition">Rivestimento minerale o resinoso continuo, spatolato a strati su parete preparata.</td>
<td class="pbs-lang-col" data-lang="it" data-field="scope_note">Fasi: 1. Controllo del supporto; 2. Stuccatura e primer; 3. Applicazione del rivestimento.</td>
</tr>
<tr>
<td>METHOD-SECTIONAL-GATE</td>
<td></td>
<td class="pbs-lang-col" data-lang="de" data-field="label">Sektionaltor</td>
<td class="pbs-lang-col" data-lang="de" data-field="definition">Deckenlauftor aus gelenkig verbundenen Paneelen in seitlichen Laufschienen, mit Antrieb.</td>
<td class="pbs-lang-col" data-lang="de" data-field="scope_note">Schritte: 1. Öffnungskontrolle; 2. Führungen und Antrieb; 3. Paneele und Federn; 4. Inbetriebnahme.</td>
<td class="pbs-lang-col" data-lang="en" data-field="label">Sectional gate</td>
<td class="pbs-lang-col" data-lang="en" data-field="definition">Overhead gate of hinged horizontal panels running in side tracks, with powered drive.</td>
<td class="pbs-lang-col" data-lang="en" data-field="scope_note">Steps: 1. Opening check; 2. Guides and drive; 3. Panels and springs; 4. Commissioning.</td>
<td class="pbs-lang-col" data-lang="fr" data-field="label">Porte sectionnelle</td>
<td class="pbs-lang-col" data-lang="fr" data-field="definition">Porte à panneaux horizontaux articulés coulissant dans des rails latéraux, avec motorisation.</td>
<td class="pbs-lang-col" data-lang="fr" data-field="scope_note">Étapes: 1. Contrôle de l&#x27;ouverture; 2. Guidages et motorisation; 3. Panneaux et ressorts; 4. Mise en service.</td>
<td class="pbs-lang-col" data-lang="it" data-field="label">Portone sezionale</td>
<td class="pbs-lang-col" data-lang="it" data-field="definition">Portone a pannelli orizzontali articolati scorrevoli in guide laterali, con motore.</td>
<td class="pbs-lang-col" data-lang="it" data-field="scope_note">Fasi: 1. Controllo dell&#x27;apertura; 2. Guide e motore; 3. Pannelli e molle; 4. Messa in servizio.</td>
</tr>
<tr>
<td>METHOD-SLATE-ROOF</td>
<td></td>
<td class="pbs-lang-col" data-lang="de" data-field="label">Naturschieferdach</td>
<td class="pbs-lang-col" data-lang="de" data-field="definition">Steildach aus Naturschiefer, auf Schalung oder Lattung genagelt oder gehakt.</td>
<td class="pbs-lang-col" data-lang="de" data-field="scope_note">Schritte: 1. Unterdach und Konterlattung; 2. Schalung oder Lattung; 3. Schiefer decken; 4. Anschlussbleche und Rinnen.</td>
<td class="pbs-lang-col" data-lang="en" data-field="label">Natural slate roof</td>
<td class="pbs-lang-col" data-lang="en" data-field="definition">Pitched roof of natural slates nailed or hooked on boarding or battens.</td>
<td class="pbs-lang-col" data-lang="en" data-field="scope_note">Steps: 1. Underlay and counter-battens; 2. Boarding or battens; 3. Lay slates; 4. Flashings and gutters.</td>
<td class="pbs-lang-col" data-lang="fr" data-field="label">Toiture en ardoise naturelle</td>
<td class="pbs-lang-col" data-lang="fr" data-field="definition">Toiture en pente en ardoises naturelles clouées ou crochetées sur voligeage ou lattage.</td>
<td class="pbs-lang-col" data-lang="fr" data-field="scope_note">Étapes: 1. Sous-toiture et contre-lattage; 2. Voligeage ou lattage; 3. Pose des ardoises; 4. Solins et gouttières.</td>
<td class="pbs-lang-col" data-lang="it" data-field="label">Tetto in ardesia naturale</td>
<td class="pbs-lang-col" data-lang="it" data-field="definition">Tetto a falda in ardesia naturale inchiodata o agganciata su tavolato o listellatura.</td>
<td class="pbs-lang-col" data-lang="it" data-field="scope_note">Fasi: 1. Sottotetto e controlistellatura; 2. Tavolato o listellatura; 3. Posa delle ardesie; 4. Lamierini di raccordo e grondaie.</td>
</tr>
<tr>
<td>METHOD-SLIDING-GATE</td>
<td></td>
<td class="pbs-lang-col" data-lang="de" data-field="label">Schiebetor</td>
<td class="pbs-lang-col" data-lang="de" data-field="definition">Torflügel auf Laufschiene oder freitragend verschiebbar, mit Antrieb.</td>
<td class="pbs-lang-col" data-lang="de" data-field="scope_note">Schritte: 1. Öffnungskontrolle; 2. Führungen und Antrieb; 3. Torflügel; 4. Inbetriebnahme.</td>
<td class="pbs-lang-col" data-lang="en" data-field="label">Sliding gate</td>
<td class="pbs-lang-col" data-lang="en" data-field="definition">Gate leaf sliding along a track or cantilevered, with powered drive.</td>
<td class="pbs-lang-col" data-lang="en" data-field="scope_note">Steps: 1. Opening check; 2. Guides and drive; 3. Leaf; 4. Commissioning.</td>
<td class="pbs-lang-col" data-lang="fr" data-field="label">Portail coulissant</td>
<td class="pbs-lang-col" data-lang="fr" data-field="definition">Vantail de portail coulissant sur rail ou en porte-à-faux, avec motorisation.</td>
<td class="pbs-lang-col" data-lang="fr" data-field="scope_note">Étapes: 1. Contrôle de l&#x27;ouverture; 2. Guidages et motorisation; 3. Vantail; 4. Mise en service.</td>
<td class="pbs-lang-col" data-lang="it" data-field="label">Cancello scorrevole</td>
<td class="pbs-lang-col" data-lang="it" data-field="definition">Anta di cancello scorrevole su binario o a sbalzo, con motore.</td>
<td class="pbs-lang-col" data-lang="it" data-field="scope_note">Fasi: 1. Controllo dell&#x27;apertura; 2. Guide e motore; 3. Anta; 4. Messa in servizio.</td>
</tr>
<tr>
<td>METHOD-SOIL-REPLACEMENT</td>
<td></td>
<td class="pbs-lang-col" data-lang="de" data-field="label">Bodenersatz</td>
<td class="pbs-lang-col" data-lang="de" data-field="definition">Ungeeigneter Boden unter dem Fundament ausgehoben und durch verdichtetes Kiesmaterial ersetzt.</td>
<td class="pbs-lang-col" data-lang="de" data-field="scope_note">Schritte: 1. Ungeeigneten Boden ausheben; 2. Einbauen und Verdichten.</td>
<td class="pbs-lang-col" data-lang="en" data-field="label">Soil replacement</td>
<td class="pbs-lang-col" data-lang="en" data-field="definition">Unsuitable soil under the foundation dug out and replaced by compacted granular fill.</td>
<td class="pbs-lang-col" data-lang="en" data-field="scope_note">Steps: 1. Excavate unsuitable soil; 2. Fill and compact.</td>
<td class="pbs-lang-col" data-lang="fr" data-field="label">Substitution de sol</td>
<td class="pbs-lang-col" data-lang="fr" data-field="definition">Sol inapte sous la fondation excavé et remplacé par un remblai granulaire compacté.</td>
<td class="pbs-lang-col" data-lang="fr" data-field="scope_note">Étapes: 1. Excavation du sol inapte; 2. Mise en place et compactage.</td>
<td class="pbs-lang-col" data-lang="it" data-field="label">Sostituzione del terreno</td>
<td class="pbs-lang-col" data-lang="it" data-field="definition">Terreno inadatto sotto la fondazione scavato e sostituito con riempimento granulare compattato.</td>
<td class="pbs-lang-col" data-lang="it" data-field="scope_note">Fasi: 1. Scavo del terreno inadatto; 2. Posa in opera e compattazione.</td>
</tr>
<tr>
<td>METHOD-STANDING-SEAM-FACADE</td>
<td></td>
<td class="pbs-lang-col" data-lang="de" data-field="label">Stehfalz-Metallfassade</td>
<td class="pbs-lang-col" data-lang="de" data-field="definition">Metallbahnen mit Stehfalz auf Schalung oder hinterlüfteter Unterkonstruktion.</td>
<td class="pbs-lang-col" data-lang="de" data-field="scope_note">Schritte: 1. Wandhalter; 2. Dämmung; 3. Winddichtung und Tragprofile; 4. Bekleidung; 5. Abschlüsse und Bleche.</td>
<td class="pbs-lang-col" data-lang="en" data-field="label">Standing-seam metal facade</td>
<td class="pbs-lang-col" data-lang="en" data-field="definition">Metal sheet trays joined by standing seams on boarding or a ventilated subframe.</td>
<td class="pbs-lang-col" data-lang="en" data-field="scope_note">Steps: 1. Brackets; 2. Insulation; 3. Wind barrier and rails; 4. Cladding; 5. Closures and flashings.</td>
<td class="pbs-lang-col" data-lang="fr" data-field="label">Façade métallique à joints debout</td>
<td class="pbs-lang-col" data-lang="fr" data-field="definition">Bandes de tôle jointes par joints debout sur voligeage ou sous-construction ventilée.</td>
<td class="pbs-lang-col" data-lang="fr" data-field="scope_note">Étapes: 1. Consoles; 2. Isolation; 3. Pare-vent et profilés porteurs; 4. Bardage; 5. Habillages et tôles.</td>
<td class="pbs-lang-col" data-lang="it" data-field="label">Facciata metallica a aggraffatura</td>
<td class="pbs-lang-col" data-lang="it" data-field="definition">Nastri metallici uniti a aggraffatura su tavolato o sottostruttura ventilata.</td>
<td class="pbs-lang-col" data-lang="it" data-field="scope_note">Fasi: 1. Supporti a parete; 2. Isolamento; 3. Barriera al vento e profili portanti; 4. Rivestimento; 5. Chiusure e lamierini.</td>
</tr>
<tr>
<td>METHOD-STEEL-BEAM</td>
<td></td>
<td class="pbs-lang-col" data-lang="de" data-field="label">Stahlträger</td>
<td class="pbs-lang-col" data-lang="de" data-field="definition">Gewalzter oder geschweisster Stahlträger, an Stützen oder Wände geschraubt und brandgeschützt.</td>
<td class="pbs-lang-col" data-lang="de" data-field="scope_note">Schritte: 1. Einmessen; 2. Montieren und verschrauben; 3. Brandschutz.</td>
<td class="pbs-lang-col" data-lang="en" data-field="label">Steel beam</td>
<td class="pbs-lang-col" data-lang="en" data-field="definition">Rolled or welded steel beam bolted to columns or walls and fire-protected.</td>
<td class="pbs-lang-col" data-lang="en" data-field="scope_note">Steps: 1. Setting out; 2. Erect and bolt; 3. Fire protection.</td>
<td class="pbs-lang-col" data-lang="fr" data-field="label">Poutre en acier</td>
<td class="pbs-lang-col" data-lang="fr" data-field="definition">Poutre en acier laminée ou soudée, boulonnée aux poteaux ou murs et protégée au feu.</td>
<td class="pbs-lang-col" data-lang="fr" data-field="scope_note">Étapes: 1. Implantation; 2. Monter et boulonner; 3. Protection incendie.</td>
<td class="pbs-lang-col" data-lang="it" data-field="label">Trave in acciaio</td>
<td class="pbs-lang-col" data-lang="it" data-field="definition">Trave in acciaio laminata o saldata, bullonata a pilastri o pareti e protetta al fuoco.</td>
<td class="pbs-lang-col" data-lang="it" data-field="scope_note">Fasi: 1. Tracciamento; 2. Montare e bullonare; 3. Protezione antincendio.</td>
</tr>
<tr>
<td>METHOD-STEEL-COLUMN</td>
<td></td>
<td class="pbs-lang-col" data-lang="de" data-field="label">Stahlstütze</td>
<td class="pbs-lang-col" data-lang="de" data-field="definition">Stahlstütze auf untergossener Fussplatte, mit dem Tragwerk verschraubt und brandgeschützt.</td>
<td class="pbs-lang-col" data-lang="de" data-field="scope_note">Schritte: 1. Einmessen; 2. Montieren und verschrauben; 3. Brandschutz.</td>
<td class="pbs-lang-col" data-lang="en" data-field="label">Steel column</td>
<td class="pbs-lang-col" data-lang="en" data-field="definition">Steel column on a grouted base plate, bolted to the structure and fire-protected.</td>
<td class="pbs-lang-col" data-lang="en" data-field="scope_note">Steps: 1. Setting out; 2. Erect and bolt; 3. Fire protection.</td>
<td class="pbs-lang-col" data-lang="fr" data-field="label">Poteau en acier</td>
<td class="pbs-lang-col" data-lang="fr" data-field="definition">Poteau en acier sur platine de pied injectée, boulonné à la structure et protégé au feu.</td>
<td class="pbs-lang-col" data-lang="fr" data-field="scope_note">Étapes: 1. Implantation; 2. Monter et boulonner; 3. Protection incendie.</td>
<td class="pbs-lang-col" data-lang="it" data-field="label">Pilastro in acciaio</td>
<td class="pbs-lang-col" data-lang="it" data-field="definition">Pilastro in acciaio su piastra di base iniettata, bullonato alla struttura e protetto al fuoco.</td>
<td class="pbs-lang-col" data-lang="it" data-field="scope_note">Fasi: 1. Tracciamento; 2. Montare e bullonare; 3. Protezione antincendio.</td>
</tr>
<tr>
<td>METHOD-STEEL-FRAME-WALL</td>
<td></td>
<td class="pbs-lang-col" data-lang="de" data-field="label">Stahlskelettwand</td>
<td class="pbs-lang-col" data-lang="de" data-field="definition">Wand mit primärem Stahltragwerk auf Ankern montiert, brandgeschützt, anschliessend ausgefacht, gedämmt und beplankt.</td>
<td class="pbs-lang-col" data-lang="de" data-field="scope_note">Schritte: 1. Anker und Fussplatten; 2. Tragwerk montieren; 3. Brandschutz Stahl; 4. Ausfachung und Dämmung; 5. Beplankung und Bahnen.</td>
<td class="pbs-lang-col" data-lang="en" data-field="label">Steel frame wall</td>
<td class="pbs-lang-col" data-lang="en" data-field="definition">Wall with a primary steel frame erected on anchors, fire-protected, then infilled, insulated, and sheathed.</td>
<td class="pbs-lang-col" data-lang="en" data-field="scope_note">Steps: 1. Anchors and base plates; 2. Erect frame; 3. Fire protection of steel; 4. Infill and insulation; 5. Sheathing and membranes.</td>
<td class="pbs-lang-col" data-lang="fr" data-field="label">Mur à ossature acier</td>
<td class="pbs-lang-col" data-lang="fr" data-field="definition">Mur avec ossature primaire en acier montée sur ancrages, protégée au feu, puis remplie, isolée et plaquée.</td>
<td class="pbs-lang-col" data-lang="fr" data-field="scope_note">Étapes: 1. Ancrages et plaques de base; 2. Montage de l&#x27;ossature; 3. Protection incendie de l&#x27;acier; 4. Remplissage et isolation; 5. Plaquage et membranes.</td>
<td class="pbs-lang-col" data-lang="it" data-field="label">Parete a telaio in acciaio</td>
<td class="pbs-lang-col" data-lang="it" data-field="definition">Parete con telaio primario in acciaio montato su ancoraggi, protetto al fuoco, poi tamponato, isolato e rivestito.</td>
<td class="pbs-lang-col" data-lang="it" data-field="scope_note">Fasi: 1. Ancoraggi e piastre di base; 2. Montaggio del telaio; 3. Protezione antincendio dell&#x27;acciaio; 4. Tamponamento e isolamento; 5. Rivestimento e membrane.</td>
</tr>
<tr>
<td>METHOD-STEEL-STAIR</td>
<td></td>
<td class="pbs-lang-col" data-lang="de" data-field="label">Stahltreppe</td>
<td class="pbs-lang-col" data-lang="de" data-field="definition">Stahlwangen mit Stufen aus Stahl, Gitterrost oder anderem Material, mit dem Tragwerk verschraubt.</td>
<td class="pbs-lang-col" data-lang="de" data-field="scope_note">Schritte: 1. Einmessen; 2. Montieren und verschrauben; 3. Brandschutz.</td>
<td class="pbs-lang-col" data-lang="en" data-field="label">Steel stair</td>
<td class="pbs-lang-col" data-lang="en" data-field="definition">Steel stringers with treads of steel, grating, or another material, bolted to the structure.</td>
<td class="pbs-lang-col" data-lang="en" data-field="scope_note">Steps: 1. Setting out; 2. Erect and bolt; 3. Fire protection.</td>
<td class="pbs-lang-col" data-lang="fr" data-field="label">Escalier en acier</td>
<td class="pbs-lang-col" data-lang="fr" data-field="definition">Limons en acier avec marches en acier, caillebotis ou autre matériau, boulonnés à la structure.</td>
<td class="pbs-lang-col" data-lang="fr" data-field="scope_note">Étapes: 1. Implantation; 2. Monter et boulonner; 3. Protection incendie.</td>
<td class="pbs-lang-col" data-lang="it" data-field="label">Scala in acciaio</td>
<td class="pbs-lang-col" data-lang="it" data-field="definition">Coschiali in acciaio con pedate in acciaio, grigliato o altro materiale, bullonati alla struttura.</td>
<td class="pbs-lang-col" data-lang="it" data-field="scope_note">Fasi: 1. Tracciamento; 2. Montare e bullonare; 3. Protezione antincendio.</td>
</tr>
<tr>
<td>METHOD-STEEL-WINDOW</td>
<td></td>
<td class="pbs-lang-col" data-lang="de" data-field="label">Stahlfenster</td>
<td class="pbs-lang-col" data-lang="de" data-field="definition">Stahlfenster mit schlanken Profilen, in der Wandöffnung befestigt.</td>
<td class="pbs-lang-col" data-lang="de" data-field="scope_note">Schritte: 1. Öffnungskontrolle; 2. Rahmen befestigen; 3. Anschluss abdichten; 4. Verglasung und Flügel; 5. Fensterbank und Abschluss.</td>
<td class="pbs-lang-col" data-lang="en" data-field="label">Steel window</td>
<td class="pbs-lang-col" data-lang="en" data-field="definition">Steel window with slim profiles, fixed in the wall opening.</td>
<td class="pbs-lang-col" data-lang="en" data-field="scope_note">Steps: 1. Opening check; 2. Fix frame; 3. Seal connection; 4. Glazing and sashes; 5. Sill and finishing.</td>
<td class="pbs-lang-col" data-lang="fr" data-field="label">Fenêtre acier</td>
<td class="pbs-lang-col" data-lang="fr" data-field="definition">Fenêtre acier à profilés fins, fixée dans l&#x27;ouverture murale.</td>
<td class="pbs-lang-col" data-lang="fr" data-field="scope_note">Étapes: 1. Contrôle de l&#x27;ouverture; 2. Fixation du cadre; 3. Étanchéité du raccordement; 4. Vitrage et vantaux; 5. Appui et finition.</td>
<td class="pbs-lang-col" data-lang="it" data-field="label">Finestra in acciaio</td>
<td class="pbs-lang-col" data-lang="it" data-field="definition">Finestra in acciaio a profili snelli, fissata nell&#x27;apertura muraria.</td>
<td class="pbs-lang-col" data-lang="it" data-field="scope_note">Fasi: 1. Controllo dell&#x27;apertura; 2. Fissaggio del telaio; 3. Sigillatura del collegamento; 4. Vetrazione e ante; 5. Davanzale e finitura.</td>
</tr>
<tr>
<td>METHOD-STRETCH-MEMBRANE-CEILING</td>
<td></td>
<td class="pbs-lang-col" data-lang="de" data-field="label">Spanndecke</td>
<td class="pbs-lang-col" data-lang="de" data-field="definition">PVC- oder Stoffmembran unter der Rohdecke in Randprofile gespannt.</td>
<td class="pbs-lang-col" data-lang="de" data-field="scope_note">Schritte: 1. Randprofile; 2. Freigabe Hohlraum; 3. Membran spannen.</td>
<td class="pbs-lang-col" data-lang="en" data-field="label">Stretch membrane ceiling</td>
<td class="pbs-lang-col" data-lang="en" data-field="definition">PVC or fabric membrane stretched into perimeter profiles below the slab.</td>
<td class="pbs-lang-col" data-lang="en" data-field="scope_note">Steps: 1. Perimeter profiles; 2. Release of void; 3. Stretch membrane.</td>
<td class="pbs-lang-col" data-lang="fr" data-field="label">Plafond tendu</td>
<td class="pbs-lang-col" data-lang="fr" data-field="definition">Membrane PVC ou tissu tendue dans des profilés périphériques sous la dalle.</td>
<td class="pbs-lang-col" data-lang="fr" data-field="scope_note">Étapes: 1. Profilés périphériques; 2. Libération du plénum; 3. Tension de la membrane.</td>
<td class="pbs-lang-col" data-lang="it" data-field="label">Soffitto teso</td>
<td class="pbs-lang-col" data-lang="it" data-field="definition">Membrana in PVC o tessuto tesa in profili perimetrali sotto la soletta.</td>
<td class="pbs-lang-col" data-lang="it" data-field="scope_note">Fasi: 1. Profili perimetrali; 2. Liberazione del vano; 3. Tensione della membrana.</td>
</tr>
<tr>
<td>METHOD-STRETCHED-FABRIC-WALL</td>
<td></td>
<td class="pbs-lang-col" data-lang="de" data-field="label">Gespannte Stoffwand</td>
<td class="pbs-lang-col" data-lang="de" data-field="definition">Stoff in Randprofile vor der Wand gespannt, mit Akustikfüllung.</td>
<td class="pbs-lang-col" data-lang="de" data-field="scope_note">Schritte: 1. Randprofile; 2. Akustikfüllung; 3. Stoff spannen.</td>
<td class="pbs-lang-col" data-lang="en" data-field="label">Stretched fabric wall</td>
<td class="pbs-lang-col" data-lang="en" data-field="definition">Fabric stretched into perimeter profiles in front of the wall, with acoustic infill.</td>
<td class="pbs-lang-col" data-lang="en" data-field="scope_note">Steps: 1. Perimeter profiles; 2. Acoustic infill; 3. Stretch fabric.</td>
<td class="pbs-lang-col" data-lang="fr" data-field="label">Mur tendu en tissu</td>
<td class="pbs-lang-col" data-lang="fr" data-field="definition">Tissu tendu dans des profilés périphériques devant le mur, avec remplissage acoustique.</td>
<td class="pbs-lang-col" data-lang="fr" data-field="scope_note">Étapes: 1. Profilés périphériques; 2. Remplissage acoustique; 3. Tension du tissu.</td>
<td class="pbs-lang-col" data-lang="it" data-field="label">Parete in tessuto teso</td>
<td class="pbs-lang-col" data-lang="it" data-field="definition">Tessuto teso in profili perimetrali davanti alla parete, con riempimento acustico.</td>
<td class="pbs-lang-col" data-lang="it" data-field="scope_note">Fasi: 1. Profili perimetrali; 2. Riempimento acustico; 3. Tensione del tessuto.</td>
</tr>
<tr>
<td>METHOD-STRIP-FOOTING</td>
<td></td>
<td class="pbs-lang-col" data-lang="de" data-field="label">Streifenfundament</td>
<td class="pbs-lang-col" data-lang="de" data-field="definition">Durchlaufendes bewehrtes Fundament unter einer Wand, im Graben oder in Schalung betoniert.</td>
<td class="pbs-lang-col" data-lang="de" data-field="scope_note">Schritte: 1. Magerbeton; 2. Seitenschalung; 3. Bewehrung; 4. Betonieren und Nachbehandeln.</td>
<td class="pbs-lang-col" data-lang="en" data-field="label">Strip footing</td>
<td class="pbs-lang-col" data-lang="en" data-field="definition">Continuous reinforced concrete footing under a wall, cast in a trench or formwork.</td>
<td class="pbs-lang-col" data-lang="en" data-field="scope_note">Steps: 1. Blinding; 2. Side formwork; 3. Reinforcement; 4. Pour and cure.</td>
<td class="pbs-lang-col" data-lang="fr" data-field="label">Semelle filante</td>
<td class="pbs-lang-col" data-lang="fr" data-field="definition">Semelle continue en béton armé sous un mur, coulée en tranchée ou en coffrage.</td>
<td class="pbs-lang-col" data-lang="fr" data-field="scope_note">Étapes: 1. Béton de propreté; 2. Coffrage latéral; 3. Armature; 4. Bétonnage et cure.</td>
<td class="pbs-lang-col" data-lang="it" data-field="label">Fondazione continua</td>
<td class="pbs-lang-col" data-lang="it" data-field="definition">Fondazione continua in calcestruzzo armato sotto una parete, gettata in scavo o in cassero.</td>
<td class="pbs-lang-col" data-lang="it" data-field="scope_note">Fasi: 1. Magrone; 2. Cassero laterale; 3. Armatura; 4. Getto e maturazione.</td>
</tr>
<tr>
<td>METHOD-SYNTHETIC-PANEL-CEILING</td>
<td></td>
<td class="pbs-lang-col" data-lang="de" data-field="label">Kunststoffpaneeldecke</td>
<td class="pbs-lang-col" data-lang="de" data-field="definition">Kunststoff- oder Verbundpaneele in abgehängte Unterkonstruktion eingelegt oder befestigt.</td>
<td class="pbs-lang-col" data-lang="de" data-field="scope_note">Schritte: 1. Abhänger und Unterkonstruktion; 2. Freigabe Hohlraum; 3. Platten einlegen.</td>
<td class="pbs-lang-col" data-lang="en" data-field="label">Synthetic panel ceiling</td>
<td class="pbs-lang-col" data-lang="en" data-field="definition">Synthetic or composite panels laid into or fixed to a suspended grid.</td>
<td class="pbs-lang-col" data-lang="en" data-field="scope_note">Steps: 1. Hangers and grid; 2. Release of void; 3. Lay in panels.</td>
<td class="pbs-lang-col" data-lang="fr" data-field="label">Plafond à panneaux synthétiques</td>
<td class="pbs-lang-col" data-lang="fr" data-field="definition">Panneaux synthétiques ou composites posés ou fixés sur ossature suspendue.</td>
<td class="pbs-lang-col" data-lang="fr" data-field="scope_note">Étapes: 1. Suspentes et ossature; 2. Libération du plénum; 3. Pose des panneaux.</td>
<td class="pbs-lang-col" data-lang="it" data-field="label">Controsoffitto a pannelli sintetici</td>
<td class="pbs-lang-col" data-lang="it" data-field="definition">Pannelli sintetici o compositi inseriti o fissati su sottostruttura sospesa.</td>
<td class="pbs-lang-col" data-lang="it" data-field="scope_note">Fasi: 1. Pendini e sottostruttura; 2. Liberazione del vano; 3. Inserimento dei pannelli.</td>
</tr>
<tr>
<td>METHOD-SYNTHETIC-VENTILATED-FACADE</td>
<td></td>
<td class="pbs-lang-col" data-lang="de" data-field="label">Hinterlüftete Kunststofffassade</td>
<td class="pbs-lang-col" data-lang="de" data-field="definition">Kunststoffpaneele auf hinterlüfteter Unterkonstruktion über Dämmung.</td>
<td class="pbs-lang-col" data-lang="de" data-field="scope_note">Schritte: 1. Wandhalter; 2. Dämmung; 3. Winddichtung und Tragprofile; 4. Bekleidung; 5. Abschlüsse und Bleche.</td>
<td class="pbs-lang-col" data-lang="en" data-field="label">Ventilated synthetic facade</td>
<td class="pbs-lang-col" data-lang="en" data-field="definition">Synthetic panels fixed to a ventilated subframe over insulation.</td>
<td class="pbs-lang-col" data-lang="en" data-field="scope_note">Steps: 1. Brackets; 2. Insulation; 3. Wind barrier and rails; 4. Cladding; 5. Closures and flashings.</td>
<td class="pbs-lang-col" data-lang="fr" data-field="label">Façade ventilée synthétique</td>
<td class="pbs-lang-col" data-lang="fr" data-field="definition">Panneaux synthétiques fixés sur sous-construction ventilée sur isolation.</td>
<td class="pbs-lang-col" data-lang="fr" data-field="scope_note">Étapes: 1. Consoles; 2. Isolation; 3. Pare-vent et profilés porteurs; 4. Bardage; 5. Habillages et tôles.</td>
<td class="pbs-lang-col" data-lang="it" data-field="label">Facciata ventilata sintetica</td>
<td class="pbs-lang-col" data-lang="it" data-field="definition">Pannelli sintetici fissati su sottostruttura ventilata sopra isolamento.</td>
<td class="pbs-lang-col" data-lang="it" data-field="scope_note">Fasi: 1. Supporti a parete; 2. Isolamento; 3. Barriera al vento e profili portanti; 4. Rivestimento; 5. Chiusure e lamierini.</td>
</tr>
<tr>
<td>METHOD-SYNTHETIC-WALL-PANEL</td>
<td></td>
<td class="pbs-lang-col" data-lang="de" data-field="label">Kunststoffwandverkleidung</td>
<td class="pbs-lang-col" data-lang="de" data-field="definition">Kunststoff- oder Kompaktplatten auf Lattung befestigt oder auf die Wand geklebt.</td>
<td class="pbs-lang-col" data-lang="de" data-field="scope_note">Schritte: 1. Lattung; 2. Platten montieren.</td>
<td class="pbs-lang-col" data-lang="en" data-field="label">Synthetic wall panelling</td>
<td class="pbs-lang-col" data-lang="en" data-field="definition">Synthetic or compact panels fixed to battens or bonded to the wall.</td>
<td class="pbs-lang-col" data-lang="en" data-field="scope_note">Steps: 1. Battens; 2. Fix panels.</td>
<td class="pbs-lang-col" data-lang="fr" data-field="label">Habillage mural synthétique</td>
<td class="pbs-lang-col" data-lang="fr" data-field="definition">Panneaux synthétiques ou compact fixés sur lattage ou collés au mur.</td>
<td class="pbs-lang-col" data-lang="fr" data-field="scope_note">Étapes: 1. Lattage; 2. Montage des panneaux.</td>
<td class="pbs-lang-col" data-lang="it" data-field="label">Rivestimento murale sintetico</td>
<td class="pbs-lang-col" data-lang="it" data-field="definition">Pannelli sintetici o compact fissati su listellatura o incollati alla parete.</td>
<td class="pbs-lang-col" data-lang="it" data-field="scope_note">Fasi: 1. Listellatura; 2. Montaggio dei pannelli.</td>
</tr>
<tr>
<td>METHOD-SYSTEM-PARTITION</td>
<td></td>
<td class="pbs-lang-col" data-lang="de" data-field="label">Systemtrennwand</td>
<td class="pbs-lang-col" data-lang="de" data-field="definition">Nichttragende Innenwand aus vorgefertigten, demontierbaren Pfosten, Paneelen und Verglasungen, auf dem Fertigboden montiert.</td>
<td class="pbs-lang-col" data-lang="de" data-field="scope_note">Schritte: 1. Einmessen; 2. Boden- und Deckenschienen; 3. Pfosten; 4. Installationen; 5. Paneele und Verglasung; 6. Türen.</td>
<td class="pbs-lang-col" data-lang="en" data-field="label">Demountable system partition</td>
<td class="pbs-lang-col" data-lang="en" data-field="definition">Non-load-bearing interior partition of prefabricated, demountable posts, panels, and glazing, mounted on the finished floor.</td>
<td class="pbs-lang-col" data-lang="en" data-field="scope_note">Steps: 1. Setting out; 2. Floor and ceiling rails; 3. Posts; 4. Services; 5. Panels and glazing; 6. Doors.</td>
<td class="pbs-lang-col" data-lang="fr" data-field="label">Cloison système démontable</td>
<td class="pbs-lang-col" data-lang="fr" data-field="definition">Cloison intérieure non porteuse en poteaux, panneaux et vitrages préfabriqués démontables, montée sur le sol fini.</td>
<td class="pbs-lang-col" data-lang="fr" data-field="scope_note">Étapes: 1. Implantation; 2. Rails de sol et de plafond; 3. Poteaux; 4. Installations; 5. Panneaux et vitrage; 6. Portes.</td>
<td class="pbs-lang-col" data-lang="it" data-field="label">Parete sistema smontabile</td>
<td class="pbs-lang-col" data-lang="it" data-field="definition">Parete interna non portante in montanti, pannelli e vetrate prefabbricati smontabili, montata sul pavimento finito.</td>
<td class="pbs-lang-col" data-lang="it" data-field="scope_note">Fasi: 1. Tracciamento; 2. Guide a pavimento e a soffitto; 3. Montanti; 4. Impianti; 5. Pannelli e vetrata; 6. Porte.</td>
</tr>
<tr>
<td>METHOD-TEXTILE-WALL-COVERING</td>
<td></td>
<td class="pbs-lang-col" data-lang="de" data-field="label">Geklebter textiler Wandbelag</td>
<td class="pbs-lang-col" data-lang="de" data-field="definition">Textiler Wandbelag in Bahnen auf vorbereitete Wand geklebt.</td>
<td class="pbs-lang-col" data-lang="de" data-field="scope_note">Schritte: 1. Untergrundprüfung; 2. Spachteln und Grundieren; 3. Kleben.</td>
<td class="pbs-lang-col" data-lang="en" data-field="label">Bonded textile wall covering</td>
<td class="pbs-lang-col" data-lang="en" data-field="definition">Textile wall covering bonded in lengths on prepared wall.</td>
<td class="pbs-lang-col" data-lang="en" data-field="scope_note">Steps: 1. Substrate check; 2. Fill and prime; 3. Hang.</td>
<td class="pbs-lang-col" data-lang="fr" data-field="label">Revêtement mural textile collé</td>
<td class="pbs-lang-col" data-lang="fr" data-field="definition">Revêtement mural textile collé en lés sur mur préparé.</td>
<td class="pbs-lang-col" data-lang="fr" data-field="scope_note">Étapes: 1. Contrôle du support; 2. Enduit et primaire; 3. Collage.</td>
<td class="pbs-lang-col" data-lang="it" data-field="label">Rivestimento murale tessile incollato</td>
<td class="pbs-lang-col" data-lang="it" data-field="definition">Rivestimento murale tessile incollato a rotoli su parete preparata.</td>
<td class="pbs-lang-col" data-lang="it" data-field="scope_note">Fasi: 1. Controllo del supporto; 2. Stuccatura e primer; 3. Incollaggio.</td>
</tr>
<tr>
<td>METHOD-TIMBER-BEAM</td>
<td></td>
<td class="pbs-lang-col" data-lang="de" data-field="label">Holzträger</td>
<td class="pbs-lang-col" data-lang="de" data-field="definition">Vollholz- oder Brettschichtholzträger, auf Auflager gesetzt und mit Stahlverbindern verbunden.</td>
<td class="pbs-lang-col" data-lang="de" data-field="scope_note">Schritte: 1. Einmessen; 2. Montieren und verbinden.</td>
<td class="pbs-lang-col" data-lang="en" data-field="label">Timber beam</td>
<td class="pbs-lang-col" data-lang="en" data-field="definition">Solid or glulam timber beam set on bearings and connected with metal fasteners.</td>
<td class="pbs-lang-col" data-lang="en" data-field="scope_note">Steps: 1. Setting out; 2. Erect and connect.</td>
<td class="pbs-lang-col" data-lang="fr" data-field="label">Poutre en bois</td>
<td class="pbs-lang-col" data-lang="fr" data-field="definition">Poutre en bois massif ou en lamellé-collé, posée sur appuis et assemblée avec connecteurs métalliques.</td>
<td class="pbs-lang-col" data-lang="fr" data-field="scope_note">Étapes: 1. Implantation; 2. Monter et assembler.</td>
<td class="pbs-lang-col" data-lang="it" data-field="label">Trave in legno</td>
<td class="pbs-lang-col" data-lang="it" data-field="definition">Trave in legno massiccio o lamellare, posata su appoggi e collegata con connettori metallici.</td>
<td class="pbs-lang-col" data-lang="it" data-field="scope_note">Fasi: 1. Tracciamento; 2. Montare e collegare.</td>
</tr>
<tr>
<td>METHOD-TIMBER-CLAY-SLAB</td>
<td></td>
<td class="pbs-lang-col" data-lang="de" data-field="label">Holz-Lehm-Decke</td>
<td class="pbs-lang-col" data-lang="de" data-field="definition">Holzdecke mit Lehmfüllung für Masse, Schallschutz und Feuchtepufferung.</td>
<td class="pbs-lang-col" data-lang="de" data-field="scope_note">Schritte: 1. Elemente verlegen; 2. Verbinden; 3. Lehmfüllung; 4. Brandschutzabschottung.</td>
<td class="pbs-lang-col" data-lang="en" data-field="label">Timber–clay slab</td>
<td class="pbs-lang-col" data-lang="en" data-field="definition">Timber slab with a clay infill layer for mass, sound insulation, and moisture buffering.</td>
<td class="pbs-lang-col" data-lang="en" data-field="scope_note">Steps: 1. Erect elements; 2. Connect; 3. Clay infill; 4. Firestop.</td>
<td class="pbs-lang-col" data-lang="fr" data-field="label">Plancher bois–terre</td>
<td class="pbs-lang-col" data-lang="fr" data-field="definition">Plancher bois avec remplissage terre pour masse, isolation acoustique et régulation d&#x27;humidité.</td>
<td class="pbs-lang-col" data-lang="fr" data-field="scope_note">Étapes: 1. Pose des éléments; 2. Assemblage; 3. Remplissage terre; 4. Calfeutrement coupe-feu.</td>
<td class="pbs-lang-col" data-lang="it" data-field="label">Solaio legno–terra cruda</td>
<td class="pbs-lang-col" data-lang="it" data-field="definition">Solaio in legno con riempimento in terra cruda per massa, isolamento acustico e regolazione dell&#x27;umidità.</td>
<td class="pbs-lang-col" data-lang="it" data-field="scope_note">Fasi: 1. Posa degli elementi; 2. Collegamento; 3. Riempimento in terra cruda; 4. Sigillatura antincendio.</td>
</tr>
<tr>
<td>METHOD-TIMBER-COLUMN</td>
<td></td>
<td class="pbs-lang-col" data-lang="de" data-field="label">Holzstütze</td>
<td class="pbs-lang-col" data-lang="de" data-field="definition">Vollholz- oder Brettschichtholzstütze auf Stahlschuh, mit dem Tragwerk verbunden.</td>
<td class="pbs-lang-col" data-lang="de" data-field="scope_note">Schritte: 1. Einmessen; 2. Montieren und verbinden.</td>
<td class="pbs-lang-col" data-lang="en" data-field="label">Timber column</td>
<td class="pbs-lang-col" data-lang="en" data-field="definition">Solid or glulam timber column on a steel shoe, connected to the structure.</td>
<td class="pbs-lang-col" data-lang="en" data-field="scope_note">Steps: 1. Setting out; 2. Erect and connect.</td>
<td class="pbs-lang-col" data-lang="fr" data-field="label">Poteau en bois</td>
<td class="pbs-lang-col" data-lang="fr" data-field="definition">Poteau en bois massif ou en lamellé-collé sur sabot en acier, relié à la structure.</td>
<td class="pbs-lang-col" data-lang="fr" data-field="scope_note">Étapes: 1. Implantation; 2. Monter et assembler.</td>
<td class="pbs-lang-col" data-lang="it" data-field="label">Pilastro in legno</td>
<td class="pbs-lang-col" data-lang="it" data-field="definition">Pilastro in legno massiccio o lamellare su scarpa in acciaio, collegato alla struttura.</td>
<td class="pbs-lang-col" data-lang="it" data-field="scope_note">Fasi: 1. Tracciamento; 2. Montare e collegare.</td>
</tr>
<tr>
<td>METHOD-TIMBER-CONCRETE-INSITU-SLAB</td>
<td></td>
<td class="pbs-lang-col" data-lang="de" data-field="label">Holz-Beton-Verbunddecke mit Ortbeton</td>
<td class="pbs-lang-col" data-lang="de" data-field="definition">Holzdecke mit Verbundmitteln und vor Ort betonierter Ortbetonschicht.</td>
<td class="pbs-lang-col" data-lang="de" data-field="scope_note">Schritte: 1. Elemente verlegen; 2. Verbinden; 3. Spriessung; 4. Verbundmittel und Trennlage; 5. Bewehrung; 6. Betonieren und Nachbehandeln; 7. Brandschutzabschottung.</td>
<td class="pbs-lang-col" data-lang="en" data-field="label">In-situ timber–concrete composite slab</td>
<td class="pbs-lang-col" data-lang="en" data-field="definition">Timber slab with shear connectors and an in-situ concrete topping cast on site.</td>
<td class="pbs-lang-col" data-lang="en" data-field="scope_note">Steps: 1. Erect elements; 2. Connect; 3. Shoring; 4. Shear connectors and separation layer; 5. Reinforcement; 6. Pour and cure; 7. Firestop.</td>
<td class="pbs-lang-col" data-lang="fr" data-field="label">Dalle mixte bois–béton coulée en place</td>
<td class="pbs-lang-col" data-lang="fr" data-field="definition">Plancher bois avec connecteurs et chape béton coulée en place sur site.</td>
<td class="pbs-lang-col" data-lang="fr" data-field="scope_note">Étapes: 1. Pose des éléments; 2. Assemblage; 3. Étaiement; 4. Connecteurs et couche de séparation; 5. Armature; 6. Bétonnage et cure; 7. Calfeutrement coupe-feu.</td>
<td class="pbs-lang-col" data-lang="it" data-field="label">Soletta collaborante legno–calcestruzzo gettata in opera</td>
<td class="pbs-lang-col" data-lang="it" data-field="definition">Solaio in legno con connettori e soletta in calcestruzzo gettata in cantiere.</td>
<td class="pbs-lang-col" data-lang="it" data-field="scope_note">Fasi: 1. Posa degli elementi; 2. Collegamento; 3. Puntellatura; 4. Connettori e strato di separazione; 5. Armatura; 6. Getto e maturazione; 7. Sigillatura antincendio.</td>
</tr>
<tr>
<td>METHOD-TIMBER-CONCRETE-PRECAST-SLAB</td>
<td></td>
<td class="pbs-lang-col" data-lang="de" data-field="label">Holz-Beton-Verbunddecke aus Elementen</td>
<td class="pbs-lang-col" data-lang="de" data-field="definition">Im Werk gefertigte Holz-Beton-Verbundelemente, per Kran verlegt und vor Ort verbunden.</td>
<td class="pbs-lang-col" data-lang="de" data-field="scope_note">Schritte: 1. Elemente verlegen; 2. Verbinden; 3. Brandschutzabschottung.</td>
<td class="pbs-lang-col" data-lang="en" data-field="label">Precast timber–concrete composite slab</td>
<td class="pbs-lang-col" data-lang="en" data-field="definition">Factory-made timber–concrete composite elements set by crane and connected on site.</td>
<td class="pbs-lang-col" data-lang="en" data-field="scope_note">Steps: 1. Erect elements; 2. Connect; 3. Firestop.</td>
<td class="pbs-lang-col" data-lang="fr" data-field="label">Dalle mixte bois–béton en éléments préfabriqués</td>
<td class="pbs-lang-col" data-lang="fr" data-field="definition">Éléments mixtes bois–béton fabriqués en usine, posés à la grue et assemblés sur site.</td>
<td class="pbs-lang-col" data-lang="fr" data-field="scope_note">Étapes: 1. Pose des éléments; 2. Assemblage; 3. Calfeutrement coupe-feu.</td>
<td class="pbs-lang-col" data-lang="it" data-field="label">Soletta collaborante legno–calcestruzzo in elementi prefabbricati</td>
<td class="pbs-lang-col" data-lang="it" data-field="definition">Elementi collaboranti legno–calcestruzzo prodotti in fabbrica, posati a gru e collegati in cantiere.</td>
<td class="pbs-lang-col" data-lang="it" data-field="scope_note">Fasi: 1. Posa degli elementi; 2. Collegamento; 3. Sigillatura antincendio.</td>
</tr>
<tr>
<td>METHOD-TIMBER-FRAME-WALL</td>
<td></td>
<td class="pbs-lang-col" data-lang="de" data-field="label">Holzrahmenbauwand</td>
<td class="pbs-lang-col" data-lang="de" data-field="definition">Wand aus vorgefertigten Holzrahmenelementen mit Dämmung zwischen den Ständern, auf einer Schwelle montiert und vor Ort geschlossen.</td>
<td class="pbs-lang-col" data-lang="de" data-field="scope_note">Schritte: 1. Schwelle; 2. Elemente montieren; 3. Verbinden; 4. Luftdichtheitsschicht; 5. Installationen; 6. Innenbeplankung; 7. Brandschutzabschottung.</td>
<td class="pbs-lang-col" data-lang="en" data-field="label">Timber frame wall</td>
<td class="pbs-lang-col" data-lang="en" data-field="definition">Wall of prefabricated timber stud elements with insulation between the studs, erected on a sill plate and closed on site.</td>
<td class="pbs-lang-col" data-lang="en" data-field="scope_note">Steps: 1. Sill plate; 2. Erect elements; 3. Connect; 4. Airtight layer; 5. Services; 6. Interior lining; 7. Firestop.</td>
<td class="pbs-lang-col" data-lang="fr" data-field="label">Mur à ossature bois</td>
<td class="pbs-lang-col" data-lang="fr" data-field="definition">Mur en éléments préfabriqués à ossature bois avec isolation entre montants, monté sur une sole et fermé sur chantier.</td>
<td class="pbs-lang-col" data-lang="fr" data-field="scope_note">Étapes: 1. Sole; 2. Montage des éléments; 3. Raccordement; 4. Couche d&#x27;étanchéité à l&#x27;air; 5. Installations; 6. Plaquage intérieur; 7. Calfeutrement coupe-feu.</td>
<td class="pbs-lang-col" data-lang="it" data-field="label">Parete a telaio ligneo</td>
<td class="pbs-lang-col" data-lang="it" data-field="definition">Parete in elementi prefabbricati a telaio ligneo con isolamento tra i montanti, montata su una travetta di base e chiusa in cantiere.</td>
<td class="pbs-lang-col" data-lang="it" data-field="scope_note">Fasi: 1. Travetta di base; 2. Montaggio elementi; 3. Collegamento; 4. Strato di tenuta all&#x27;aria; 5. Impianti; 6. Rivestimento interno; 7. Sigillatura antincendio.</td>
</tr>
<tr>
<td>METHOD-TIMBER-RAILING</td>
<td></td>
<td class="pbs-lang-col" data-lang="de" data-field="label">Holzgeländer</td>
<td class="pbs-lang-col" data-lang="de" data-field="definition">Holzpfosten, -füllung und -handlauf an Decke oder Treppe befestigt.</td>
<td class="pbs-lang-col" data-lang="de" data-field="scope_note">Schritte: 1. Pfosten und Befestigung; 2. Füllung und Handlauf; 3. Höhen- und Öffnungskontrolle.</td>
<td class="pbs-lang-col" data-lang="en" data-field="label">Timber railing</td>
<td class="pbs-lang-col" data-lang="en" data-field="definition">Timber posts, infill, and handrail fixed to the slab or stair.</td>
<td class="pbs-lang-col" data-lang="en" data-field="scope_note">Steps: 1. Posts and fixings; 2. Infill and handrail; 3. Height and opening check.</td>
<td class="pbs-lang-col" data-lang="fr" data-field="label">Garde-corps en bois</td>
<td class="pbs-lang-col" data-lang="fr" data-field="definition">Montants, remplissage et main courante en bois fixés à la dalle ou à l&#x27;escalier.</td>
<td class="pbs-lang-col" data-lang="fr" data-field="scope_note">Étapes: 1. Montants et fixations; 2. Remplissage et main courante; 3. Contrôle de hauteur et d&#x27;ouverture.</td>
<td class="pbs-lang-col" data-lang="it" data-field="label">Parapetto in legno</td>
<td class="pbs-lang-col" data-lang="it" data-field="definition">Montanti, riempimento e corrimano in legno fissati alla soletta o alla scala.</td>
<td class="pbs-lang-col" data-lang="it" data-field="scope_note">Fasi: 1. Montanti e fissaggi; 2. Riempimento e corrimano; 3. Controllo di altezza e aperture.</td>
</tr>
<tr>
<td>METHOD-TIMBER-SLAB</td>
<td></td>
<td class="pbs-lang-col" data-lang="de" data-field="label">Holzbalkendecke</td>
<td class="pbs-lang-col" data-lang="de" data-field="definition">Decke aus Holzbalken oder Kastenelementen mit tragender Beplankung, Schalldämmung und Beschwerung gemäss Vorgabe.</td>
<td class="pbs-lang-col" data-lang="de" data-field="scope_note">Schritte: 1. Elemente verlegen; 2. Verbinden; 3. Dämmung und Beschwerung; 4. Brandschutzabschottung.</td>
<td class="pbs-lang-col" data-lang="en" data-field="label">Timber joist slab</td>
<td class="pbs-lang-col" data-lang="en" data-field="definition">Slab of timber joists or box elements with structural boarding, sound insulation, and ballast as specified.</td>
<td class="pbs-lang-col" data-lang="en" data-field="scope_note">Steps: 1. Erect elements; 2. Connect; 3. Insulation and ballast; 4. Firestop.</td>
<td class="pbs-lang-col" data-lang="fr" data-field="label">Plancher à poutres en bois</td>
<td class="pbs-lang-col" data-lang="fr" data-field="definition">Plancher en solives ou caissons bois avec panneautage porteur, isolation acoustique et lestage selon prescription.</td>
<td class="pbs-lang-col" data-lang="fr" data-field="scope_note">Étapes: 1. Pose des éléments; 2. Assemblage; 3. Isolation et lestage; 4. Calfeutrement coupe-feu.</td>
<td class="pbs-lang-col" data-lang="it" data-field="label">Solaio a travetti in legno</td>
<td class="pbs-lang-col" data-lang="it" data-field="definition">Solaio a travetti o elementi a cassetta in legno con tavolato portante, isolamento acustico e zavorra secondo specifica.</td>
<td class="pbs-lang-col" data-lang="it" data-field="scope_note">Fasi: 1. Posa degli elementi; 2. Collegamento; 3. Isolamento e zavorra; 4. Sigillatura antincendio.</td>
</tr>
<tr>
<td>METHOD-TIMBER-SOLID-WALL</td>
<td></td>
<td class="pbs-lang-col" data-lang="de" data-field="label">Holzmassivwand</td>
<td class="pbs-lang-col" data-lang="de" data-field="definition">Wand aus Brettsperrholz- oder Brettstapelelementen, per Kran versetzt, mit Stahlverbindern verbunden und an den Stössen luftdicht abgeklebt.</td>
<td class="pbs-lang-col" data-lang="de" data-field="scope_note">Schritte: 1. Schwelle und Ausgleich; 2. Elemente versetzen; 3. Verbinden; 4. Luftdichte Stösse; 5. Installationen; 6. Brandschutzabschottung.</td>
<td class="pbs-lang-col" data-lang="en" data-field="label">Solid timber wall</td>
<td class="pbs-lang-col" data-lang="en" data-field="definition">Wall of cross- or dowel-laminated timber panels set by crane, connected with metal fasteners, and sealed airtight at the joints.</td>
<td class="pbs-lang-col" data-lang="en" data-field="scope_note">Steps: 1. Sill and levelling strip; 2. Erect panels; 3. Connect; 4. Airtight joints; 5. Services; 6. Firestop.</td>
<td class="pbs-lang-col" data-lang="fr" data-field="label">Mur en bois massif</td>
<td class="pbs-lang-col" data-lang="fr" data-field="definition">Mur en panneaux de bois lamellé-croisé ou empilé, posés à la grue, reliés par connecteurs métalliques et joints collés étanches à l&#x27;air.</td>
<td class="pbs-lang-col" data-lang="fr" data-field="scope_note">Étapes: 1. Sole et bande de nivellement; 2. Pose des éléments; 3. Raccordement; 4. Joints étanches à l&#x27;air; 5. Installations; 6. Calfeutrement coupe-feu.</td>
<td class="pbs-lang-col" data-lang="it" data-field="label">Parete in legno massiccio</td>
<td class="pbs-lang-col" data-lang="it" data-field="definition">Parete in pannelli di legno lamellare a strati incrociati o a listelli, posati a gru, collegati con connettori metallici e giunti nastrati a tenuta d&#x27;aria.</td>
<td class="pbs-lang-col" data-lang="it" data-field="scope_note">Fasi: 1. Travetta di base e livellamento; 2. Posizionamento elementi; 3. Collegamento; 4. Giunti a tenuta d&#x27;aria; 5. Impianti; 6. Sigillatura antincendio.</td>
</tr>
<tr>
<td>METHOD-TIMBER-STAIR</td>
<td></td>
<td class="pbs-lang-col" data-lang="de" data-field="label">Holztreppe</td>
<td class="pbs-lang-col" data-lang="de" data-field="definition">Holztreppe mit Wangen und Stufen, vom Schreiner vorgefertigt und am Tragwerk befestigt.</td>
<td class="pbs-lang-col" data-lang="de" data-field="scope_note">Schritte: 1. Einmessen; 2. Montieren und verbinden.</td>
<td class="pbs-lang-col" data-lang="en" data-field="label">Timber stair</td>
<td class="pbs-lang-col" data-lang="en" data-field="definition">Timber stair with stringers and treads, prefabricated by the joiner and fixed to the structure.</td>
<td class="pbs-lang-col" data-lang="en" data-field="scope_note">Steps: 1. Setting out; 2. Erect and connect.</td>
<td class="pbs-lang-col" data-lang="fr" data-field="label">Escalier en bois</td>
<td class="pbs-lang-col" data-lang="fr" data-field="definition">Escalier en bois avec limons et marches, préfabriqué par le menuisier et fixé à la structure.</td>
<td class="pbs-lang-col" data-lang="fr" data-field="scope_note">Étapes: 1. Implantation; 2. Monter et assembler.</td>
<td class="pbs-lang-col" data-lang="it" data-field="label">Scala in legno</td>
<td class="pbs-lang-col" data-lang="it" data-field="definition">Scala in legno con coschiali e pedate, prefabbricata dal falegname e fissata alla struttura.</td>
<td class="pbs-lang-col" data-lang="it" data-field="scope_note">Fasi: 1. Tracciamento; 2. Montare e collegare.</td>
</tr>
<tr>
<td>METHOD-TIMBER-VENTILATED-FACADE</td>
<td></td>
<td class="pbs-lang-col" data-lang="de" data-field="label">Hinterlüftete Holzfassade</td>
<td class="pbs-lang-col" data-lang="de" data-field="definition">Holzschalung oder -schindeln auf Lattung über Dämmung und Winddichtung.</td>
<td class="pbs-lang-col" data-lang="de" data-field="scope_note">Schritte: 1. Wandhalter; 2. Dämmung; 3. Winddichtung und Tragprofile; 4. Bekleidung; 5. Abschlüsse und Bleche.</td>
<td class="pbs-lang-col" data-lang="en" data-field="label">Ventilated timber facade</td>
<td class="pbs-lang-col" data-lang="en" data-field="definition">Timber boards or shingles on battens over insulation and a wind barrier.</td>
<td class="pbs-lang-col" data-lang="en" data-field="scope_note">Steps: 1. Brackets; 2. Insulation; 3. Wind barrier and rails; 4. Cladding; 5. Closures and flashings.</td>
<td class="pbs-lang-col" data-lang="fr" data-field="label">Façade ventilée en bois</td>
<td class="pbs-lang-col" data-lang="fr" data-field="definition">Bardage ou bardeaux de bois sur lattage sur isolation et pare-vent.</td>
<td class="pbs-lang-col" data-lang="fr" data-field="scope_note">Étapes: 1. Consoles; 2. Isolation; 3. Pare-vent et profilés porteurs; 4. Bardage; 5. Habillages et tôles.</td>
<td class="pbs-lang-col" data-lang="it" data-field="label">Facciata ventilata in legno</td>
<td class="pbs-lang-col" data-lang="it" data-field="definition">Tavole o scandole di legno su listellatura sopra isolamento e barriera al vento.</td>
<td class="pbs-lang-col" data-lang="it" data-field="scope_note">Fasi: 1. Supporti a parete; 2. Isolamento; 3. Barriera al vento e profili portanti; 4. Rivestimento; 5. Chiusure e lamierini.</td>
</tr>
<tr>
<td>METHOD-UP-OVER-GATE</td>
<td></td>
<td class="pbs-lang-col" data-lang="de" data-field="label">Schwingtor</td>
<td class="pbs-lang-col" data-lang="de" data-field="definition">Einteiliges Tor, das mit Federausgleich nach oben unter die Decke schwingt.</td>
<td class="pbs-lang-col" data-lang="de" data-field="scope_note">Schritte: 1. Öffnungskontrolle; 2. Führungen und Antrieb; 3. Torblatt und Federn; 4. Inbetriebnahme.</td>
<td class="pbs-lang-col" data-lang="en" data-field="label">Up-and-over gate</td>
<td class="pbs-lang-col" data-lang="en" data-field="definition">Single-panel gate swinging up and under the ceiling on counterbalance springs.</td>
<td class="pbs-lang-col" data-lang="en" data-field="scope_note">Steps: 1. Opening check; 2. Guides and drive; 3. Panel and springs; 4. Commissioning.</td>
<td class="pbs-lang-col" data-lang="fr" data-field="label">Porte basculante</td>
<td class="pbs-lang-col" data-lang="fr" data-field="definition">Porte monobloc basculant vers le haut sous le plafond grâce à des ressorts de compensation.</td>
<td class="pbs-lang-col" data-lang="fr" data-field="scope_note">Étapes: 1. Contrôle de l&#x27;ouverture; 2. Guidages et motorisation; 3. Panneau et ressorts; 4. Mise en service.</td>
<td class="pbs-lang-col" data-lang="it" data-field="label">Portone basculante</td>
<td class="pbs-lang-col" data-lang="it" data-field="definition">Portone monoblocco che oscilla verso l&#x27;alto sotto il soffitto con molle di bilanciamento.</td>
<td class="pbs-lang-col" data-lang="it" data-field="scope_note">Fasi: 1. Controllo dell&#x27;apertura; 2. Guide e motore; 3. Anta e molle; 4. Messa in servizio.</td>
</tr>
<tr>
<td>METHOD-WALLPAPER</td>
<td></td>
<td class="pbs-lang-col" data-lang="de" data-field="label">Tapete</td>
<td class="pbs-lang-col" data-lang="de" data-field="definition">Papier-, Vlies- oder Vinyltapete in Bahnen auf vorbereitete Wand geklebt.</td>
<td class="pbs-lang-col" data-lang="de" data-field="scope_note">Schritte: 1. Untergrundprüfung; 2. Spachteln und Grundieren; 3. Tapezieren.</td>
<td class="pbs-lang-col" data-lang="en" data-field="label">Wallpaper</td>
<td class="pbs-lang-col" data-lang="en" data-field="definition">Paper, fleece, or vinyl wallpaper hung in lengths on prepared wall.</td>
<td class="pbs-lang-col" data-lang="en" data-field="scope_note">Steps: 1. Substrate check; 2. Fill and prime; 3. Hang.</td>
<td class="pbs-lang-col" data-lang="fr" data-field="label">Papier peint</td>
<td class="pbs-lang-col" data-lang="fr" data-field="definition">Papier peint, intissé ou vinyle collé en lés sur mur préparé.</td>
<td class="pbs-lang-col" data-lang="fr" data-field="scope_note">Étapes: 1. Contrôle du support; 2. Enduit et primaire; 3. Pose.</td>
<td class="pbs-lang-col" data-lang="it" data-field="label">Carta da parati</td>
<td class="pbs-lang-col" data-lang="it" data-field="definition">Carta da parati, tessuto non tessuto o vinile incollata a rotoli su parete preparata.</td>
<td class="pbs-lang-col" data-lang="it" data-field="scope_note">Fasi: 1. Controllo del supporto; 2. Stuccatura e primer; 3. Posare.</td>
</tr>
<tr>
<td>METHOD-WATERTIGHT-CONCRETE</td>
<td></td>
<td class="pbs-lang-col" data-lang="de" data-field="label">Weisse Wanne</td>
<td class="pbs-lang-col" data-lang="de" data-field="definition">Untergeschoss-Platte und -Wände aus wasserundurchlässigem Beton mit abgedichteten Arbeitsfugen, ohne Abdichtungsbahn.</td>
<td class="pbs-lang-col" data-lang="de" data-field="scope_note">Schritte: 1. Magerbeton; 2. Fugenabdichtung; 3. Bewehrung; 4. Betonieren und Nachbehandeln; 5. Dichtheitskontrolle.</td>
<td class="pbs-lang-col" data-lang="en" data-field="label">Watertight concrete basement</td>
<td class="pbs-lang-col" data-lang="en" data-field="definition">Basement slab and walls of watertight concrete with sealed construction joints, keeping out ground water without a membrane.</td>
<td class="pbs-lang-col" data-lang="en" data-field="scope_note">Steps: 1. Blinding; 2. Joint sealing; 3. Reinforcement; 4. Pour and cure; 5. Leak check.</td>
<td class="pbs-lang-col" data-lang="fr" data-field="label">Cuvelage blanc</td>
<td class="pbs-lang-col" data-lang="fr" data-field="definition">Dalle et murs de sous-sol en béton étanche avec joints de construction étanchés, sans membrane.</td>
<td class="pbs-lang-col" data-lang="fr" data-field="scope_note">Étapes: 1. Béton de propreté; 2. Étanchéité des joints; 3. Armature; 4. Bétonnage et cure; 5. Contrôle d&#x27;étanchéité.</td>
<td class="pbs-lang-col" data-lang="it" data-field="label">Vasca bianca</td>
<td class="pbs-lang-col" data-lang="it" data-field="definition">Soletta e pareti di cantina in calcestruzzo impermeabile con giunti di ripresa sigillati, senza membrana.</td>
<td class="pbs-lang-col" data-lang="it" data-field="scope_note">Fasi: 1. Magrone; 2. Sigillatura dei giunti; 3. Armatura; 4. Getto e maturazione; 5. Controllo di tenuta.</td>
</tr>
<tr>
<td>METHOD-WOOD-CEILING</td>
<td></td>
<td class="pbs-lang-col" data-lang="de" data-field="label">Holzdecke</td>
<td class="pbs-lang-col" data-lang="de" data-field="definition">Holzbretter, -latten oder -paneele auf Lattung oder abgehängter Unterkonstruktion, mit Akustikhinterlage wo vorgegeben.</td>
<td class="pbs-lang-col" data-lang="de" data-field="scope_note">Schritte: 1. Abhänger und Unterkonstruktion; 2. Freigabe Hohlraum; 3. Verkleidung montieren.</td>
<td class="pbs-lang-col" data-lang="en" data-field="label">Wood ceiling lining</td>
<td class="pbs-lang-col" data-lang="en" data-field="definition">Wood boards, slats, or panels fixed to battens or a suspended grid, with acoustic backing where specified.</td>
<td class="pbs-lang-col" data-lang="en" data-field="scope_note">Steps: 1. Hangers and grid; 2. Release of void; 3. Fix lining.</td>
<td class="pbs-lang-col" data-lang="fr" data-field="label">Habillage de plafond en bois</td>
<td class="pbs-lang-col" data-lang="fr" data-field="definition">Planches, lattes ou panneaux de bois fixés sur lattage ou ossature suspendue, avec sous-couche acoustique où prescrit.</td>
<td class="pbs-lang-col" data-lang="fr" data-field="scope_note">Étapes: 1. Suspentes et ossature; 2. Libération du plénum; 3. Montage de l&#x27;habillage.</td>
<td class="pbs-lang-col" data-lang="it" data-field="label">Rivestimento di soffitto in legno</td>
<td class="pbs-lang-col" data-lang="it" data-field="definition">Assi, listelli o pannelli di legno fissati su listellatura o sottostruttura sospesa, con sottofondo acustico dove prescritto.</td>
<td class="pbs-lang-col" data-lang="it" data-field="scope_note">Fasi: 1. Pendini e sottostruttura; 2. Liberazione del vano; 3. Montaggio del rivestimento.</td>
</tr>
<tr>
<td>METHOD-WOOD-ENTRANCE-DOOR</td>
<td></td>
<td class="pbs-lang-col" data-lang="de" data-field="label">Holz-Haustür</td>
<td class="pbs-lang-col" data-lang="de" data-field="definition">Gedämmte Holz-Haustür in der Aussenwand mit luft- und schlagregendichtem Anschluss.</td>
<td class="pbs-lang-col" data-lang="de" data-field="scope_note">Schritte: 1. Öffnungskontrolle; 2. Zarge setzen; 3. Anschluss abdichten; 4. Türblatt einhängen und beschlagen; 5. Funktionsprüfung.</td>
<td class="pbs-lang-col" data-lang="en" data-field="label">Wood entrance door</td>
<td class="pbs-lang-col" data-lang="en" data-field="definition">Insulated wood entrance door set into the exterior wall with airtight and weathertight connections.</td>
<td class="pbs-lang-col" data-lang="en" data-field="scope_note">Steps: 1. Opening check; 2. Set frame; 3. Seal connection; 4. Hang leaf and fit hardware; 5. Function test.</td>
<td class="pbs-lang-col" data-lang="fr" data-field="label">Porte d&#x27;entrée en bois</td>
<td class="pbs-lang-col" data-lang="fr" data-field="definition">Porte d&#x27;entrée bois isolée posée dans le mur extérieur avec raccordements étanches à l&#x27;air et à la pluie battante.</td>
<td class="pbs-lang-col" data-lang="fr" data-field="scope_note">Étapes: 1. Contrôle de l&#x27;ouverture; 2. Pose de l&#x27;huisserie; 3. Étanchéité du raccordement; 4. Pose du vantail et de la quincaillerie; 5. Essai de fonctionnement.</td>
<td class="pbs-lang-col" data-lang="it" data-field="label">Porta d&#x27;ingresso in legno</td>
<td class="pbs-lang-col" data-lang="it" data-field="definition">Porta d&#x27;ingresso in legno isolata posata nella parete esterna con collegamenti a tenuta all&#x27;aria e alla pioggia battente.</td>
<td class="pbs-lang-col" data-lang="it" data-field="scope_note">Fasi: 1. Controllo dell&#x27;apertura; 2. Posa del telaio; 3. Sigillatura del collegamento; 4. Montaggio dell&#x27;anta e della ferramenta; 5. Prova di funzionamento.</td>
</tr>
<tr>
<td>METHOD-WOOD-INTERIOR-DOOR</td>
<td></td>
<td class="pbs-lang-col" data-lang="de" data-field="label">Holz-Innentür</td>
<td class="pbs-lang-col" data-lang="de" data-field="definition">Holztürblatt in Holz- oder Stahlzarge in einer Innenwand.</td>
<td class="pbs-lang-col" data-lang="de" data-field="scope_note">Schritte: 1. Öffnungskontrolle; 2. Zarge setzen; 3. Türblatt einhängen und beschlagen; 4. Funktionsprüfung.</td>
<td class="pbs-lang-col" data-lang="en" data-field="label">Interior wood door</td>
<td class="pbs-lang-col" data-lang="en" data-field="definition">Wood door leaf hung in a wood or steel frame set in an interior wall.</td>
<td class="pbs-lang-col" data-lang="en" data-field="scope_note">Steps: 1. Opening check; 2. Set frame; 3. Hang leaf and fit hardware; 4. Function test.</td>
<td class="pbs-lang-col" data-lang="fr" data-field="label">Porte intérieure en bois</td>
<td class="pbs-lang-col" data-lang="fr" data-field="definition">Vantail bois dans une huisserie bois ou acier posée dans une cloison intérieure.</td>
<td class="pbs-lang-col" data-lang="fr" data-field="scope_note">Étapes: 1. Contrôle de l&#x27;ouverture; 2. Pose de l&#x27;huisserie; 3. Pose du vantail et de la quincaillerie; 4. Essai de fonctionnement.</td>
<td class="pbs-lang-col" data-lang="it" data-field="label">Porta interna in legno</td>
<td class="pbs-lang-col" data-lang="it" data-field="definition">Anta in legno in telaio legno o acciaio posato in una parete interna.</td>
<td class="pbs-lang-col" data-lang="it" data-field="scope_note">Fasi: 1. Controllo dell&#x27;apertura; 2. Posa del telaio; 3. Montaggio dell&#x27;anta e della ferramenta; 4. Prova di funzionamento.</td>
</tr>
<tr>
<td>METHOD-WOOD-METAL-DOOR</td>
<td></td>
<td class="pbs-lang-col" data-lang="de" data-field="label">Holz-Metall-Tür</td>
<td class="pbs-lang-col" data-lang="de" data-field="definition">Holztür mit äusserer Metallschale, in der Aussenwand eingebaut.</td>
<td class="pbs-lang-col" data-lang="de" data-field="scope_note">Schritte: 1. Öffnungskontrolle; 2. Zarge setzen; 3. Anschluss abdichten; 4. Türblatt einhängen und beschlagen; 5. Funktionsprüfung.</td>
<td class="pbs-lang-col" data-lang="en" data-field="label">Wood–metal composite door</td>
<td class="pbs-lang-col" data-lang="en" data-field="definition">Wood door with metal outer shell, set into the exterior wall.</td>
<td class="pbs-lang-col" data-lang="en" data-field="scope_note">Steps: 1. Opening check; 2. Set frame; 3. Seal connection; 4. Hang leaf and fit hardware; 5. Function test.</td>
<td class="pbs-lang-col" data-lang="fr" data-field="label">Porte composite bois–métal</td>
<td class="pbs-lang-col" data-lang="fr" data-field="definition">Porte bois avec enveloppe métallique extérieure, posée dans le mur extérieur.</td>
<td class="pbs-lang-col" data-lang="fr" data-field="scope_note">Étapes: 1. Contrôle de l&#x27;ouverture; 2. Pose de l&#x27;huisserie; 3. Étanchéité du raccordement; 4. Pose du vantail et de la quincaillerie; 5. Essai de fonctionnement.</td>
<td class="pbs-lang-col" data-lang="it" data-field="label">Porta composita legno–metallo</td>
<td class="pbs-lang-col" data-lang="it" data-field="definition">Porta in legno con involucro metallico esterno, posata nella parete esterna.</td>
<td class="pbs-lang-col" data-lang="it" data-field="scope_note">Fasi: 1. Controllo dell&#x27;apertura; 2. Posa del telaio; 3. Sigillatura del collegamento; 4. Montaggio dell&#x27;anta e della ferramenta; 5. Prova di funzionamento.</td>
</tr>
<tr>
<td>METHOD-WOOD-METAL-WINDOW</td>
<td></td>
<td class="pbs-lang-col" data-lang="de" data-field="label">Holz-Metall-Fenster</td>
<td class="pbs-lang-col" data-lang="de" data-field="definition">Holzfenster mit Aluminium-Wetterschale, in der Wandöffnung mit abgedichteten Anschlüssen befestigt.</td>
<td class="pbs-lang-col" data-lang="de" data-field="scope_note">Schritte: 1. Öffnungskontrolle; 2. Rahmen befestigen; 3. Anschluss abdichten; 4. Verglasung und Flügel; 5. Fensterbank und Abschluss.</td>
<td class="pbs-lang-col" data-lang="en" data-field="label">Wood–metal window</td>
<td class="pbs-lang-col" data-lang="en" data-field="definition">Wood window with aluminium weather shell, fixed in the wall opening with sealed connections.</td>
<td class="pbs-lang-col" data-lang="en" data-field="scope_note">Steps: 1. Opening check; 2. Fix frame; 3. Seal connection; 4. Glazing and sashes; 5. Sill and finishing.</td>
<td class="pbs-lang-col" data-lang="fr" data-field="label">Fenêtre bois–métal</td>
<td class="pbs-lang-col" data-lang="fr" data-field="definition">Fenêtre bois avec enveloppe aluminium, fixée dans l&#x27;ouverture murale avec raccordements étanches.</td>
<td class="pbs-lang-col" data-lang="fr" data-field="scope_note">Étapes: 1. Contrôle de l&#x27;ouverture; 2. Fixation du cadre; 3. Étanchéité du raccordement; 4. Vitrage et vantaux; 5. Appui et finition.</td>
<td class="pbs-lang-col" data-lang="it" data-field="label">Finestra legno–metallo</td>
<td class="pbs-lang-col" data-lang="it" data-field="definition">Finestra in legno con involucro in alluminio, fissata nell&#x27;apertura muraria con collegamenti sigillati.</td>
<td class="pbs-lang-col" data-lang="it" data-field="scope_note">Fasi: 1. Controllo dell&#x27;apertura; 2. Fissaggio del telaio; 3. Sigillatura del collegamento; 4. Vetrazione e ante; 5. Davanzale e finitura.</td>
</tr>
<tr>
<td>METHOD-WOOD-RATED-DOOR</td>
<td></td>
<td class="pbs-lang-col" data-lang="de" data-field="label">Brandschutz-, Rauchschutz- oder Schallschutz-Holztür</td>
<td class="pbs-lang-col" data-lang="de" data-field="definition">Zertifiziertes Holztürelement, exakt wie geprüft eingebaut, mit klassifizierten Dichtungen und Türschliesser.</td>
<td class="pbs-lang-col" data-lang="de" data-field="scope_note">Schritte: 1. Öffnungskontrolle; 2. Zarge setzen; 3. Türblatt einhängen und beschlagen; 4. Funktionsprüfung.</td>
<td class="pbs-lang-col" data-lang="en" data-field="label">Fire, smoke or acoustic rated wood door</td>
<td class="pbs-lang-col" data-lang="en" data-field="definition">Certified rated wood door set installed exactly as tested, with rated seals and closer.</td>
<td class="pbs-lang-col" data-lang="en" data-field="scope_note">Steps: 1. Opening check; 2. Set frame; 3. Hang leaf and fit hardware; 4. Function test.</td>
<td class="pbs-lang-col" data-lang="fr" data-field="label">Porte bois coupe-feu, coupe-fumée ou acoustique</td>
<td class="pbs-lang-col" data-lang="fr" data-field="definition">Bloc-porte bois certifié, posé exactement comme essayé, avec joints classés et ferme-porte.</td>
<td class="pbs-lang-col" data-lang="fr" data-field="scope_note">Étapes: 1. Contrôle de l&#x27;ouverture; 2. Pose de l&#x27;huisserie; 3. Pose du vantail et de la quincaillerie; 4. Essai de fonctionnement.</td>
<td class="pbs-lang-col" data-lang="it" data-field="label">Porta in legno tagliafuoco, tagliafumo o acustica</td>
<td class="pbs-lang-col" data-lang="it" data-field="definition">Blocco porta in legno certificato, montato esattamente come collaudato, con guarnizioni classificate e chiudiporta.</td>
<td class="pbs-lang-col" data-lang="it" data-field="scope_note">Fasi: 1. Controllo dell&#x27;apertura; 2. Posa del telaio; 3. Montaggio dell&#x27;anta e della ferramenta; 4. Prova di funzionamento.</td>
</tr>
<tr>
<td>METHOD-WOOD-SHINGLE-ROOF</td>
<td></td>
<td class="pbs-lang-col" data-lang="de" data-field="label">Holzschindeldach</td>
<td class="pbs-lang-col" data-lang="de" data-field="definition">Steildach aus gespaltenen oder gesägten Holzschindeln in mehreren Lagen auf Lattung.</td>
<td class="pbs-lang-col" data-lang="de" data-field="scope_note">Schritte: 1. Unterdach und Konterlattung; 2. Lattung; 3. Schindeln decken; 4. Anschlussbleche und Rinnen.</td>
<td class="pbs-lang-col" data-lang="en" data-field="label">Wood shingle roof</td>
<td class="pbs-lang-col" data-lang="en" data-field="definition">Pitched roof of split or sawn wood shingles in multiple layers on battens.</td>
<td class="pbs-lang-col" data-lang="en" data-field="scope_note">Steps: 1. Underlay and counter-battens; 2. Battens; 3. Lay shingles; 4. Flashings and gutters.</td>
<td class="pbs-lang-col" data-lang="fr" data-field="label">Toiture en bardeaux de bois</td>
<td class="pbs-lang-col" data-lang="fr" data-field="definition">Toiture en pente en bardeaux de bois fendus ou sciés en plusieurs couches sur lattage.</td>
<td class="pbs-lang-col" data-lang="fr" data-field="scope_note">Étapes: 1. Sous-toiture et contre-lattage; 2. Lattage; 3. Pose des bardeaux; 4. Solins et gouttières.</td>
<td class="pbs-lang-col" data-lang="it" data-field="label">Tetto in scandole di legno</td>
<td class="pbs-lang-col" data-lang="it" data-field="definition">Tetto a falda in scandole di legno spaccate o segate in più strati su listellatura.</td>
<td class="pbs-lang-col" data-lang="it" data-field="scope_note">Fasi: 1. Sottotetto e controlistellatura; 2. Listellatura; 3. Posa delle scandole; 4. Lamierini di raccordo e grondaie.</td>
</tr>
<tr>
<td>METHOD-WOOD-WALL-PANEL</td>
<td></td>
<td class="pbs-lang-col" data-lang="de" data-field="label">Holzwandverkleidung</td>
<td class="pbs-lang-col" data-lang="de" data-field="definition">Holzpaneele oder Bretter auf Lattung befestigt, mit Akustikhinterlage wo vorgegeben.</td>
<td class="pbs-lang-col" data-lang="de" data-field="scope_note">Schritte: 1. Lattung; 2. Paneele montieren.</td>
<td class="pbs-lang-col" data-lang="en" data-field="label">Wood wall panelling</td>
<td class="pbs-lang-col" data-lang="en" data-field="definition">Wood panels or boards fixed to battens, with acoustic backing where specified.</td>
<td class="pbs-lang-col" data-lang="en" data-field="scope_note">Steps: 1. Battens; 2. Fix panels.</td>
<td class="pbs-lang-col" data-lang="fr" data-field="label">Lambris mural en bois</td>
<td class="pbs-lang-col" data-lang="fr" data-field="definition">Panneaux ou planches de bois fixés sur lattage, avec sous-couche acoustique où prescrit.</td>
<td class="pbs-lang-col" data-lang="fr" data-field="scope_note">Étapes: 1. Lattage; 2. Montage des panneaux.</td>
<td class="pbs-lang-col" data-lang="it" data-field="label">Rivestimento murale in legno</td>
<td class="pbs-lang-col" data-lang="it" data-field="definition">Pannelli o assi di legno fissati su listellatura, con sottofondo acustico dove prescritto.</td>
<td class="pbs-lang-col" data-lang="it" data-field="scope_note">Fasi: 1. Listellatura; 2. Montaggio dei pannelli.</td>
</tr>
<tr>
<td>METHOD-WOOD-WINDOW</td>
<td></td>
<td class="pbs-lang-col" data-lang="de" data-field="label">Holzfenster</td>
<td class="pbs-lang-col" data-lang="de" data-field="definition">Holzfenster mit Isolierverglasung, in der Wandöffnung mit abgedichteten Anschlüssen befestigt.</td>
<td class="pbs-lang-col" data-lang="de" data-field="scope_note">Schritte: 1. Öffnungskontrolle; 2. Rahmen befestigen; 3. Anschluss abdichten; 4. Verglasung und Flügel; 5. Fensterbank und Abschluss.</td>
<td class="pbs-lang-col" data-lang="en" data-field="label">Wood window</td>
<td class="pbs-lang-col" data-lang="en" data-field="definition">Wood window with insulating glazing, fixed in the wall opening with sealed connections.</td>
<td class="pbs-lang-col" data-lang="en" data-field="scope_note">Steps: 1. Opening check; 2. Fix frame; 3. Seal connection; 4. Glazing and sashes; 5. Sill and finishing.</td>
<td class="pbs-lang-col" data-lang="fr" data-field="label">Fenêtre en bois</td>
<td class="pbs-lang-col" data-lang="fr" data-field="definition">Fenêtre bois à vitrage isolant, fixée dans l&#x27;ouverture murale avec raccordements étanches.</td>
<td class="pbs-lang-col" data-lang="fr" data-field="scope_note">Étapes: 1. Contrôle de l&#x27;ouverture; 2. Fixation du cadre; 3. Étanchéité du raccordement; 4. Vitrage et vantaux; 5. Appui et finition.</td>
<td class="pbs-lang-col" data-lang="it" data-field="label">Finestra in legno</td>
<td class="pbs-lang-col" data-lang="it" data-field="definition">Finestra in legno con vetrocamera, fissata nell&#x27;apertura muraria con collegamenti sigillati.</td>
<td class="pbs-lang-col" data-lang="it" data-field="scope_note">Fasi: 1. Controllo dell&#x27;apertura; 2. Fissaggio del telaio; 3. Sigillatura del collegamento; 4. Vetrazione e ante; 5. Davanzale e finitura.</td>
</tr>
</tbody>
</table>
</div>
