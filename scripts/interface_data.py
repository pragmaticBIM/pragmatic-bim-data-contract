"""Source data for the element interface classification.

An interface is an unordered pair of Elementplan elements that meet. A detail type is one
position or condition at that interface which needs its own detail drawing. Element codes
come from scripts/element_data.py; no element is defined here.
Consumed by scripts/generate_interface_vocabulary.py.
"""

from __future__ import annotations

import sys
from dataclasses import dataclass
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

from element_data import ELEMENTS  # noqa: E402

IF_NS = "https://pragmaticbim.ch/c/element-interface/"
FN_NS = "https://pragmaticbim.ch/c/interface-function/"
ISSUED = "2026-12-08"

ELEMENT_BY_CODE = {e.notation: e for e in ELEMENTS}
ELEMENT_ORDER = {e.notation: i for i, e in enumerate(ELEMENTS)}
# Elements without standard building details at their interfaces.
EXCLUDED_ELEMENTS = {"FURN", "LAN-TREE"}

# key: (notation, label en, label de, definition en, definition de)
FUNCTIONS: dict[str, tuple[str, str, str, str, str]] = {
    "L": ("IFN-LOAD", "Load transfer", "Lastabtragung",
          "Forces pass from one element to the other.",
          "Kräfte werden von einem Bauteil auf das andere übertragen."),
    "T": ("IFN-THERMAL", "Thermal continuity", "Wärmedämmung",
          "The insulation layer continues across the interface or the thermal bridge is limited.",
          "Die Dämmebene läuft über die Schnittstelle weiter oder die Wärmebrücke ist begrenzt."),
    "A": ("IFN-AIRTIGHT", "Airtightness", "Luftdichtheit",
          "The airtight layer of both elements is connected.",
          "Die Luftdichtheitsebenen beider Bauteile sind verbunden."),
    "W": ("IFN-WATER", "Water protection", "Feuchteschutz",
          "Rain, ground water, or service water is kept out or drained.",
          "Regen-, Grund- oder Brauchwasser wird abgehalten oder abgeleitet."),
    "F": ("IFN-FIRE", "Fire separation", "Brandschutz",
          "Fire and smoke do not pass along or through the interface.",
          "Feuer und Rauch breiten sich nicht entlang oder durch die Schnittstelle aus."),
    "S": ("IFN-SOUND", "Sound insulation", "Schallschutz",
          "Airborne, impact, or flanking sound transmission is limited.",
          "Luft-, Tritt- oder Flankenschallübertragung ist begrenzt."),
    "M": ("IFN-MOVEMENT", "Movement and tolerance", "Bewegung und Toleranz",
          "Deformation, shrinkage, thermal expansion, and building tolerances are taken up.",
          "Verformung, Schwinden, Wärmedehnung und Bautoleranzen werden aufgenommen."),
    "G": ("IFN-FALL-PROTECTION", "Fall protection", "Absturzsicherung",
          "The fixing resists the loads of persons leaning on or falling against it.",
          "Die Befestigung nimmt die Lasten von Personen auf, die sich anlehnen oder dagegen stürzen."),
}

GEOMETRIES = {"line", "point", "surface"}


@dataclass(frozen=True)
class DetailType:
    position: str
    label_en: str
    label_de: str
    definition_en: str
    definition_de: str
    functions: str
    geometry: str = "line"
    involved: tuple[str, ...] = ()


def short(code: str) -> str:
    return code.removeprefix("ARC-")


@dataclass(frozen=True)
class Interface:
    a: str
    b: str
    details: tuple[DetailType, ...]

    @property
    def stem(self) -> str:
        return f"{short(self.a)}-X-{short(self.b)}"

    @property
    def notation(self) -> str:
        return f"IF-{self.stem}"

    def detail_notation(self, detail: DetailType) -> str:
        return f"DT-{self.stem}-{detail.position}"


D = DetailType
WE, WL, WI = "ARC-WALL-EXT", "ARC-WALL-INT-LB", "ARC-WALL-INT"
CE, CI, FC, CL = "ARC-WALL-CLAD-EXT", "ARC-WALL-CLAD", "ARC-FLOOR-COV", "ARC-CEILING"
SB, SF, SY = "ARC-SLAB-BASE", "ARC-SLAB-FLOOR", "ARC-SLAB-BALCONY"
RF, RP, RD = "ARC-ROOF-FLAT", "ARC-ROOF-PITCH", "ARC-ROOF-DRAIN"
FO, CO, BE, ST, RA = "ARC-FOOTING", "ARC-COLUMN", "ARC-BEAM", "ARC-STAIR", "ARC-RAILING"
WN, DR = "WINDOW", "DOOR"

INTERFACES: list[Interface] = [
    # Exterior wall
    Interface(WE, WE, (
        D("CORNER-EXTERNAL", "Facade external corner", "Fassade Aussenecke",
          "Two exterior walls meet at a corner projecting outwards.",
          "Zwei Aussenwände treffen an einer nach aussen vorspringenden Ecke zusammen.", "LTAW", involved=(CE,)),
        D("CORNER-INTERNAL", "Facade internal corner", "Fassade Innenecke",
          "Two exterior walls meet at a corner recessed into the building.",
          "Zwei Aussenwände treffen an einer zurückspringenden Ecke zusammen.", "LTAW", involved=(CE,)),
        D("MOVEMENT-JOINT", "Facade movement joint", "Fassade Dilatationsfuge",
          "Vertical joint separating two exterior wall sections so they can move independently.",
          "Vertikale Fuge, die zwei Aussenwandabschnitte trennt, damit sie sich unabhängig bewegen können.", "TAWFM", involved=(CE,)),
        D("TRANSITION", "Change of exterior wall construction", "Wechsel der Aussenwandkonstruktion",
          "Two exterior walls of different construction meet in the same plane, side by side or one above the other.",
          "Zwei Aussenwände unterschiedlicher Konstruktion treffen in derselben Ebene neben- oder übereinander zusammen.", "LTAWM", involved=(CE,)),
    )),
    Interface(WE, WL, (
        D("TEE", "Load-bearing interior wall to facade", "Tragende Innenwand an Fassade",
          "A load-bearing interior wall ends at the inner side of the exterior wall.",
          "Eine tragende Innenwand endet an der Innenseite der Aussenwand.", "LTFS"),
    )),
    Interface(WE, WI, (
        D("TEE", "Partition to facade", "Nichttragende Innenwand an Fassade",
          "A non-load-bearing interior wall ends at the inner side of the exterior wall, including at a facade mullion.",
          "Eine nichttragende Innenwand endet an der Innenseite der Aussenwand, auch an einem Fassadenpfosten.", "AFSM"),
    )),
    Interface(WE, CE, (
        D("FIELD", "Cladding build-up and fixing", "Bekleidungsaufbau und Befestigung",
          "Regular build-up of the facade cladding on the exterior wall, with insulation and fixing.",
          "Regelaufbau der Fassadenbekleidung auf der Aussenwand mit Dämmung und Befestigung.", "LTWM", "surface"),
        D("LOWER-EDGE", "Cladding lower edge", "Unterer Abschluss Bekleidung",
          "The cladding ends at the bottom while the exterior wall continues, including the air inlet of a ventilated cavity.",
          "Die Bekleidung endet unten, während die Aussenwand weiterläuft, inklusive Zuluftöffnung bei Hinterlüftung.", "TW"),
        D("CAVITY-BARRIER", "Cavity fire barrier", "Brandriegel in der Fassade",
          "Barrier in the insulation or ventilated cavity that limits fire spread across the facade.",
          "Riegel in der Dämmung oder Hinterlüftung, der die Brandausbreitung über die Fassade begrenzt.", "F"),
        D("ATTACHMENT", "Attachment through the cladding", "Befestigung durch die Bekleidung",
          "An external attachment is fixed to the exterior wall through cladding and insulation.",
          "Ein aussenliegendes Anbauteil ist durch Bekleidung und Dämmung an der Aussenwand befestigt.", "LTW", "point"),
    )),
    Interface(WE, FC, (
        D("EDGE", "Floor build-up to facade", "Bodenaufbau an Fassade",
          "The floor build-up ends at the inner side of the exterior wall with an edge strip.",
          "Der Bodenaufbau endet mit Randdämmstreifen an der Innenseite der Aussenwand.", "SM", involved=(CI,)),
    )),
    Interface(WE, CL, (
        D("EDGE", "Ceiling to facade", "Decke an Fassade",
          "The suspended ceiling ends at the inner side of the exterior wall.",
          "Die abgehängte Decke endet an der Innenseite der Aussenwand.", "SM", involved=(CI,)),
    )),
    Interface(WE, SB, (
        D("PLINTH", "Facade plinth", "Fassadensockel",
          "The exterior wall stands on the base slab at ground level.",
          "Die Aussenwand steht auf Terrainhöhe auf der Bodenplatte.", "LTAW", involved=(CE, FC)),
        D("BELOW-GROUND", "Basement wall foot", "Wandfuss im Erdreich",
          "The exterior wall stands on the base slab below ground level.",
          "Die Aussenwand steht unter Terrain auf der Bodenplatte.", "LTW", involved=(FC,)),
    )),
    Interface(WE, SF, (
        D("BEARING", "Floor slab bearing on facade", "Deckenauflager Aussenwand",
          "The floor slab bears on the load-bearing exterior wall.",
          "Die Geschossdecke liegt auf der tragenden Aussenwand auf.", "LTAFS", involved=(CE, FC)),
        D("SLAB-EDGE", "Facade passing the slab edge", "Fassade vor Deckenstirn",
          "A non-load-bearing exterior wall or curtain wall passes in front of the slab edge and is fixed to it.",
          "Eine nichttragende Aussenwand oder Vorhangfassade läuft vor der Deckenstirn durch und ist daran befestigt.", "LTFSM", involved=(FC, CL)),
        D("OVERHANG", "Exterior wall on overhanging slab", "Aussenwand auf Auskragung",
          "The exterior wall stands on a floor slab whose underside is exposed to the outside.",
          "Die Aussenwand steht auf einer Geschossdecke, deren Unterseite an Aussenluft grenzt.", "LTAW", involved=(CE, FC)),
    )),
    Interface(WE, SY, (
        D("UPSTAND", "Balcony upstand at facade", "Balkonanschluss an Fassade",
          "The balcony surface ends at the exterior wall with a waterproofing upstand.",
          "Die Balkonfläche endet mit einer Abdichtungsaufbordung an der Aussenwand.", "TW", involved=(CE,)),
    )),
    Interface(WE, RF, (
        D("PARAPET", "Parapet", "Attika",
          "The exterior wall rises above the flat roof and forms its edge.",
          "Die Aussenwand ragt über das Flachdach hinaus und bildet dessen Rand.", "LTAW", involved=(CE,)),
        D("ROOF-EDGE", "Flat roof edge without parapet", "Flachdachrand ohne Attika",
          "The flat roof covers the top of the exterior wall and ends with an edge trim or overhang.",
          "Das Flachdach überdeckt die Wandkrone und endet mit Randabschluss oder Vordach.", "LTAW", involved=(CE,)),
        D("RISING-WALL", "Flat roof to rising facade", "Flachdach an aufgehender Fassade",
          "The flat roof ends at an exterior wall that continues upwards.",
          "Das Flachdach endet an einer Aussenwand, die nach oben weiterläuft.", "LTAW", involved=(CE,)),
    )),
    Interface(WE, RP, (
        D("EAVES", "Eaves", "Traufe",
          "The lower edge of the pitched roof meets the exterior wall.",
          "Der untere Rand des Steildachs trifft auf die Aussenwand.", "LTAW", involved=(CE,)),
        D("VERGE", "Verge", "Ortgang",
          "The sloping edge of the pitched roof meets the gable wall.",
          "Der geneigte Rand des Steildachs trifft auf die Giebelwand.", "LTAW", involved=(CE,)),
        D("RISING-WALL", "Pitched roof to rising facade", "Steildach an aufgehender Fassade",
          "The pitched roof ends at an exterior wall that continues upwards.",
          "Das Steildach endet an einer Aussenwand, die nach oben weiterläuft.", "LTAW", involved=(CE,)),
    )),
    Interface(WE, FO, (
        D("FOOT", "Exterior wall on footing", "Aussenwand auf Fundament",
          "The exterior wall stands directly on the footing.",
          "Die Aussenwand steht direkt auf dem Fundament.", "LTW"),
    )),
    Interface(WE, CO, (
        D("ABUTMENT", "Column at facade", "Stütze an Fassade",
          "A column stands in or directly behind the exterior wall.",
          "Eine Stütze steht in oder unmittelbar hinter der Aussenwand.", "TAM"),
    )),
    Interface(WE, BE, (
        D("BEARING", "Beam bearing on facade", "Trägerauflager Aussenwand",
          "A beam bears on or in the exterior wall.",
          "Ein Träger liegt auf oder in der Aussenwand auf.", "LTA", "point"),
    )),
    Interface(WE, RA, (
        D("FIXING", "Railing fixed to facade", "Geländerbefestigung an Fassade",
          "A railing is fixed to the exterior wall, for example in front of a floor-level window.",
          "Ein Geländer ist an der Aussenwand befestigt, zum Beispiel vor einem bodentiefen Fenster.", "LTWG", "point", (CE, WN)),
    )),
    Interface(WE, WN, (
        D("HEAD", "Window head", "Fenstersturz",
          "Upper window connection to the exterior wall, including sun shading where present.",
          "Oberer Fensteranschluss an die Aussenwand, inklusive Sonnenschutz, falls vorhanden.", "LTAWSM", involved=(CE, CI)),
        D("JAMB", "Window jamb", "Fensterleibung",
          "Lateral window connection to the exterior wall.",
          "Seitlicher Fensteranschluss an die Aussenwand.", "LTAWSM", involved=(CE, CI)),
        D("SILL", "Window sill", "Fensterbrüstung",
          "Lower window connection to the exterior wall.",
          "Unterer Fensteranschluss an die Aussenwand.", "LTAWSM", involved=(CE, CI)),
    )),
    Interface(WE, DR, (
        D("HEAD", "Exterior door head", "Aussentür Sturz",
          "Upper door connection to the exterior wall.",
          "Oberer Türanschluss an die Aussenwand.", "LTAWM", involved=(CE, CI)),
        D("JAMB", "Exterior door jamb", "Aussentür Leibung",
          "Lateral door connection to the exterior wall.",
          "Seitlicher Türanschluss an die Aussenwand.", "LTAWM", involved=(CE, CI)),
    )),
    # Load-bearing interior wall
    Interface(WL, WL, (
        D("CORNER-TEE", "Load-bearing interior wall junction", "Stoss tragender Innenwände",
          "Two load-bearing interior walls meet at a corner, T-junction, or crossing.",
          "Zwei tragende Innenwände treffen an Ecke, T-Stoss oder Kreuzung zusammen.", "LFS"),
    )),
    Interface(WL, WI, (
        D("TEE", "Partition to load-bearing wall", "Nichttragende an tragende Innenwand",
          "A non-load-bearing interior wall ends at a load-bearing interior wall.",
          "Eine nichttragende Innenwand endet an einer tragenden Innenwand.", "FSM"),
    )),
    Interface(WL, FC, (
        D("EDGE", "Floor build-up to load-bearing wall", "Bodenaufbau an tragender Innenwand",
          "The floor build-up ends at a load-bearing interior wall with an edge strip.",
          "Der Bodenaufbau endet mit Randdämmstreifen an einer tragenden Innenwand.", "SM", involved=(CI,)),
    )),
    Interface(WL, CL, (
        D("EDGE", "Ceiling to load-bearing wall", "Decke an tragender Innenwand",
          "The suspended ceiling ends at a load-bearing interior wall.",
          "Die abgehängte Decke endet an einer tragenden Innenwand.", "SM", involved=(CI,)),
    )),
    Interface(WL, SB, (
        D("FOOT", "Load-bearing wall on base slab", "Tragende Innenwand auf Bodenplatte",
          "A load-bearing interior wall stands on the base slab.",
          "Eine tragende Innenwand steht auf der Bodenplatte.", "LTW", involved=(FC,)),
    )),
    Interface(WL, SF, (
        D("BEARING", "Floor slab bearing on interior wall", "Deckenauflager Innenwand",
          "The floor slab bears on a load-bearing interior wall, with or without a wall continuing above.",
          "Die Geschossdecke liegt auf einer tragenden Innenwand auf, mit oder ohne weiterlaufende Wand darüber.", "LFS", involved=(FC,)),
    )),
    Interface(WL, RF, (
        D("BEARING", "Flat roof bearing on interior wall", "Flachdachauflager Innenwand",
          "The flat roof bears on a load-bearing interior wall.",
          "Das Flachdach liegt auf einer tragenden Innenwand auf.", "LFSM"),
    )),
    Interface(WL, RP, (
        D("HEAD", "Load-bearing wall to pitched roof", "Tragende Innenwand an Steildach",
          "A load-bearing interior wall ends at the underside of the pitched roof.",
          "Eine tragende Innenwand endet an der Unterseite des Steildachs.", "LTAFS"),
    )),
    Interface(WL, BE, (
        D("BEARING", "Beam bearing on interior wall", "Trägerauflager Innenwand",
          "A beam bears on or in a load-bearing interior wall.",
          "Ein Träger liegt auf oder in einer tragenden Innenwand auf.", "LFS", "point"),
    )),
    Interface(WL, ST, (
        D("SUPPORT", "Stair to load-bearing wall", "Treppe an tragender Innenwand",
          "A stair flight or landing is supported by or runs along a load-bearing interior wall.",
          "Ein Treppenlauf oder Podest ist an einer tragenden Innenwand aufgelagert oder läuft an ihr entlang.", "LS"),
    )),
    Interface(WL, WN, (
        D("PERIMETER", "Interior window in load-bearing wall", "Innenfenster in tragender Innenwand",
          "Perimeter connection of an interior window to a load-bearing interior wall.",
          "Umlaufender Anschluss eines Innenfensters an eine tragende Innenwand.", "FSM", involved=(CI,)),
    )),
    Interface(WL, DR, (
        D("PERIMETER", "Door frame in load-bearing wall", "Türzarge in tragender Innenwand",
          "Head and jamb connection of a door frame to a load-bearing interior wall.",
          "Anschluss der Türzarge an Sturz und Leibung einer tragenden Innenwand.", "FSM", involved=(CI,)),
    )),
    # Non-load-bearing interior wall
    Interface(WI, WI, (
        D("CORNER-TEE", "Partition junction", "Stoss nichttragender Innenwände",
          "Two non-load-bearing interior walls meet at a corner, T-junction, or crossing.",
          "Zwei nichttragende Innenwände treffen an Ecke, T-Stoss oder Kreuzung zusammen.", "FS"),
    )),
    Interface(WI, FC, (
        D("EDGE", "Floor build-up to partition", "Bodenaufbau an nichttragender Innenwand",
          "The floor build-up ends at a partition that stands on the structural slab.",
          "Der Bodenaufbau endet an einer Innenwand, die auf der Rohdecke steht.", "SM", involved=(CI,)),
        D("FOOT", "Partition on floor build-up", "Nichttragende Innenwand auf Bodenaufbau",
          "A partition stands on the screed or the finished floor.",
          "Eine nichttragende Innenwand steht auf dem Unterlagsboden oder dem fertigen Boden.", "FS"),
    )),
    Interface(WI, CL, (
        D("EDGE", "Ceiling to partition", "Decke an nichttragender Innenwand",
          "The suspended ceiling ends at a partition that continues to the structural slab.",
          "Die abgehängte Decke endet an einer Innenwand, die bis zur Rohdecke läuft.", "SM"),
        D("HEAD", "Partition ending at ceiling", "Nichttragende Innenwand bis abgehängte Decke",
          "A partition ends at the underside of the suspended ceiling.",
          "Eine nichttragende Innenwand endet an der Unterseite der abgehängten Decke.", "FSM"),
    )),
    Interface(WI, SB, (
        D("FOOT", "Partition on base slab", "Nichttragende Innenwand auf Bodenplatte",
          "A partition stands on the base slab.",
          "Eine nichttragende Innenwand steht auf der Bodenplatte.", "WS", involved=(FC,)),
    )),
    Interface(WI, SF, (
        D("HEAD", "Partition head at slab", "Wandkopf an Geschossdecke",
          "A partition ends at the underside of the floor slab and allows for slab deflection.",
          "Eine nichttragende Innenwand endet an der Unterseite der Geschossdecke und lässt die Deckendurchbiegung zu.", "FSM", involved=(CL,)),
        D("FOOT", "Partition foot on slab", "Wandfuss auf Geschossdecke",
          "A partition stands on the structural floor slab.",
          "Eine nichttragende Innenwand steht auf der Rohdecke.", "FS", involved=(FC,)),
    )),
    Interface(WI, RF, (
        D("HEAD", "Partition head at flat roof", "Wandkopf an Flachdach",
          "A partition ends at the underside of the flat roof structure.",
          "Eine nichttragende Innenwand endet an der Unterseite der Flachdachkonstruktion.", "FSM"),
    )),
    Interface(WI, RP, (
        D("HEAD", "Partition head at pitched roof", "Wandkopf an Steildach",
          "A partition ends at the underside of the pitched roof.",
          "Eine nichttragende Innenwand endet an der Unterseite des Steildachs.", "AFSM"),
    )),
    Interface(WI, WN, (
        D("ABUTMENT", "Partition to facade window", "Nichttragende Innenwand an Fassadenfenster",
          "A partition ends at the frame or mullion of an exterior window.",
          "Eine nichttragende Innenwand endet am Rahmen oder Pfosten eines Aussenfensters.", "FSM"),
        D("PERIMETER", "Interior window in partition", "Innenfenster in nichttragender Innenwand",
          "Perimeter connection of an interior window to a partition.",
          "Umlaufender Anschluss eines Innenfensters an eine nichttragende Innenwand.", "FSM", involved=(CI,)),
    )),
    Interface(WI, DR, (
        D("PERIMETER", "Door frame in partition", "Türzarge in nichttragender Innenwand",
          "Head and jamb connection of a door frame to a partition.",
          "Anschluss der Türzarge an Sturz und Leibung einer nichttragenden Innenwand.", "FSM", involved=(CI,)),
    )),
    # Coverings
    Interface(CE, CE, (
        D("PANEL-JOINT", "Cladding joint", "Bekleidungsfuge",
          "Regular joint between parts of the same cladding.",
          "Regelfuge zwischen Teilen derselben Bekleidung.", "WM"),
        D("TRANSITION", "Change of cladding", "Materialwechsel Bekleidung",
          "Two different cladding products meet on the same exterior wall.",
          "Zwei unterschiedliche Bekleidungsprodukte treffen auf derselben Aussenwand zusammen.", "WM"),
    )),
    Interface(CI, FC, (
        D("SKIRTING", "Skirting", "Sockelleiste",
          "The wall covering meets the floor finish in a dry room.",
          "Die Wandbekleidung trifft in einem trockenen Raum auf den Bodenbelag.", "SM"),
        D("WET-ROOM", "Wet-room wall to floor", "Wand-Boden-Anschluss Nassraum",
          "The waterproofing under the wall covering is joined to the floor waterproofing.",
          "Die Abdichtung unter der Wandbekleidung ist mit der Bodenabdichtung verbunden.", "WSM"),
    )),
    Interface(FC, FC, (
        D("TRANSITION", "Change of floor finish", "Belagswechsel",
          "Two floor build-ups with different finish or height meet.",
          "Zwei Bodenaufbauten mit unterschiedlichem Belag oder unterschiedlicher Höhe treffen zusammen.", "SM"),
        D("MOVEMENT-JOINT", "Screed movement joint", "Dilatationsfuge Unterlagsboden",
          "Joint through screed and finish that separates two floor fields.",
          "Fuge durch Unterlagsboden und Belag, die zwei Bodenfelder trennt.", "SM"),
    )),
    Interface(FC, DR, (
        D("THRESHOLD", "Interior door threshold", "Innentür Schwelle",
          "The floor build-up meets or passes under an interior door.",
          "Der Bodenaufbau trifft auf eine Innentür oder läuft unter ihr durch.", "FSM"),
    )),
    Interface(CL, CL, (
        D("TRANSITION", "Change of ceiling", "Deckenwechsel",
          "Two suspended ceilings of different type or height meet.",
          "Zwei abgehängte Decken unterschiedlicher Art oder Höhe treffen zusammen.", "M"),
    )),
    # Slabs
    Interface(SB, SB, (
        D("JOINT", "Base slab joint", "Fuge Bodenplatte",
          "Construction or movement joint between two sections of the base slab.",
          "Arbeits- oder Dilatationsfuge zwischen zwei Abschnitten der Bodenplatte.", "LWM"),
    )),
    Interface(SB, FO, (
        D("BEARING", "Base slab on footing", "Bodenplatte auf Fundament",
          "The base slab bears on or is joined to a footing.",
          "Die Bodenplatte liegt auf einem Fundament auf oder ist mit ihm verbunden.", "LTW"),
    )),
    Interface(SB, CO, (
        D("FOOT", "Column on base slab", "Stützenfuss auf Bodenplatte",
          "A column stands on the base slab.",
          "Eine Stütze steht auf der Bodenplatte.", "LTW", "point", (FC,)),
    )),
    Interface(SB, ST, (
        D("FOOT", "Stair foot on base slab", "Treppenfuss auf Bodenplatte",
          "The lowest stair flight starts on the base slab.",
          "Der unterste Treppenlauf beginnt auf der Bodenplatte.", "LS", involved=(FC,)),
    )),
    Interface(SB, WN, (
        D("THRESHOLD", "Floor-level window at ground level", "Bodentiefes Fenster auf Terrainhöhe",
          "Lower connection of a floor-level window to the base slab.",
          "Unterer Anschluss eines bodentiefen Fensters an die Bodenplatte.", "LTAW", involved=(FC,)),
    )),
    Interface(SB, DR, (
        D("THRESHOLD", "Exterior door threshold on base slab", "Aussentürschwelle auf Bodenplatte",
          "Lower connection of an exterior door to the base slab.",
          "Unterer Anschluss einer Aussentür an die Bodenplatte.", "LTAW", involved=(FC,)),
    )),
    Interface(SF, SF, (
        D("JOINT", "Floor slab joint", "Fuge Geschossdecke",
          "Construction, element, or movement joint between two slab sections.",
          "Arbeits-, Element- oder Dilatationsfuge zwischen zwei Deckenabschnitten.", "LFSM"),
        D("STEP", "Floor slab step", "Deckenversatz",
          "Two slab sections at different heights meet.",
          "Zwei Deckenabschnitte auf unterschiedlicher Höhe treffen zusammen.", "L"),
    )),
    Interface(SF, SY, (
        D("THERMAL-BREAK", "Balcony slab connection", "Kragplattenanschluss",
          "The balcony slab is connected to the floor slab through a thermal break.",
          "Die Balkonplatte ist thermisch getrennt an die Geschossdecke angeschlossen.", "LTFS", involved=(WE,)),
    )),
    Interface(SF, CO, (
        D("HEAD", "Column head at slab", "Stützenkopf an Geschossdecke",
          "The floor slab bears on a column.",
          "Die Geschossdecke liegt auf einer Stütze auf.", "LF", "point"),
        D("FOOT", "Column foot on slab", "Stützenfuss auf Geschossdecke",
          "A column stands on the floor slab.",
          "Eine Stütze steht auf der Geschossdecke.", "L", "point", (FC,)),
    )),
    Interface(SF, BE, (
        D("BEARING", "Floor slab on beam", "Geschossdecke auf Träger",
          "The floor slab bears on or is joined to a beam.",
          "Die Geschossdecke liegt auf einem Träger auf oder ist mit ihm verbunden.", "LF"),
    )),
    Interface(SF, ST, (
        D("SUPPORT", "Stair to floor slab", "Treppenauflager Geschossdecke",
          "A stair flight starts or ends at the floor slab.",
          "Ein Treppenlauf beginnt oder endet an der Geschossdecke.", "LS", involved=(FC,)),
    )),
    Interface(SF, RA, (
        D("FIXING", "Railing at slab edge", "Geländer an Deckenrand",
          "A railing is fixed to the open edge of a floor slab.",
          "Ein Geländer ist am freien Rand einer Geschossdecke befestigt.", "LG", "point", (FC,)),
    )),
    Interface(SF, WN, (
        D("THRESHOLD", "Floor-level window on floor slab", "Bodentiefes Fenster auf Geschossdecke",
          "Lower connection of a floor-level window to the floor slab.",
          "Unterer Anschluss eines bodentiefen Fensters an die Geschossdecke.", "LTAWFS", involved=(SY, FC, CE)),
    )),
    Interface(SF, DR, (
        D("THRESHOLD", "Exterior door threshold on floor slab", "Aussentürschwelle auf Geschossdecke",
          "Lower connection of an exterior door to the floor slab, including access to a balcony.",
          "Unterer Anschluss einer Aussentür an die Geschossdecke, auch beim Zugang zu einem Balkon.", "LTAWS", involved=(SY, FC)),
    )),
    Interface(SY, RA, (
        D("FIXING", "Railing on balcony slab", "Geländer an Balkonplatte",
          "A railing is fixed to the top or front of the balcony slab.",
          "Ein Geländer ist auf oder an der Stirn der Balkonplatte befestigt.", "LWG", "point"),
    )),
    # Roofs
    Interface(RF, RF, (
        D("MOVEMENT-JOINT", "Flat roof movement joint", "Dilatationsfuge Flachdach",
          "Joint through structure, insulation, and waterproofing between two roof sections.",
          "Fuge durch Tragwerk, Dämmung und Abdichtung zwischen zwei Dachabschnitten.", "TAWFM"),
    )),
    Interface(RF, RP, (
        D("TRANSITION", "Flat roof to pitched roof", "Flachdach an Steildach",
          "A flat roof meets a pitched roof.",
          "Ein Flachdach trifft auf ein Steildach.", "TAW"),
    )),
    Interface(RF, RD, (
        D("OUTLET", "Roof outlet", "Dachwassereinlauf",
          "Low point of the tapered insulation with the roof outlet through the flat roof.",
          "Tiefpunkt der Gefälledämmung mit Dachwassereinlauf durch das Flachdach.", "TAW", "point"),
    )),
    Interface(RF, RA, (
        D("FIXING", "Railing on flat roof", "Geländer auf Flachdach",
          "A railing or fall protection is fixed to the flat roof or its edge.",
          "Ein Geländer oder eine Absturzsicherung ist am Flachdach oder dessen Rand befestigt.", "LTWG", "point"),
    )),
    Interface(RF, WN, (
        D("ROOFLIGHT", "Rooflight in flat roof", "Oberlicht im Flachdach",
          "Perimeter connection of a rooflight to the flat roof.",
          "Umlaufender Anschluss eines Oberlichts an das Flachdach.", "LTAW"),
        D("THRESHOLD", "Floor-level window at roof terrace", "Bodentiefes Fenster an Dachterrasse",
          "Lower connection of a floor-level window to a flat roof used as a terrace.",
          "Unterer Anschluss eines bodentiefen Fensters an ein als Terrasse genutztes Flachdach.", "LTAW", involved=(FC,)),
    )),
    Interface(RF, DR, (
        D("THRESHOLD", "Door threshold at roof terrace", "Türschwelle an Dachterrasse",
          "Lower connection of an exterior door to a flat roof or roof terrace.",
          "Unterer Anschluss einer Aussentür an ein Flachdach oder eine Dachterrasse.", "LTAW", involved=(FC,)),
    )),
    Interface(RP, RP, (
        D("RIDGE", "Ridge", "First",
          "Two roof slopes meet at the upper horizontal edge.",
          "Zwei Dachflächen treffen an der oberen horizontalen Kante zusammen.", "LTAW"),
        D("HIP", "Hip", "Grat",
          "Two roof slopes meet at a sloping external edge.",
          "Zwei Dachflächen treffen an einer geneigten Aussenkante zusammen.", "LTAW"),
        D("VALLEY", "Valley", "Kehle",
          "Two roof slopes meet at a sloping internal edge that collects water.",
          "Zwei Dachflächen treffen an einer geneigten Innenkante zusammen, in der Wasser abläuft.", "LTAW"),
    )),
    Interface(RP, WN, (
        D("ROOF-WINDOW", "Roof window in pitched roof", "Dachfenster im Steildach",
          "Perimeter connection of a roof window to the pitched roof.",
          "Umlaufender Anschluss eines Dachfensters an das Steildach.", "LTAW"),
    )),
    # Members
    Interface(FO, CO, (
        D("FOOT", "Column on footing", "Stützenfuss auf Fundament",
          "A column stands on a footing.",
          "Eine Stütze steht auf einem Fundament.", "LW", "point"),
    )),
    Interface(CO, BE, (
        D("BEARING", "Beam to column", "Träger an Stütze",
          "A beam bears on or is joined to a column.",
          "Ein Träger liegt auf einer Stütze auf oder ist mit ihr verbunden.", "LF", "point"),
    )),
    Interface(BE, BE, (
        D("BEARING", "Beam to beam", "Träger an Träger",
          "A secondary beam is joined to a primary beam, or two beams are spliced.",
          "Ein Nebenträger ist an einen Hauptträger angeschlossen, oder zwei Träger sind gestossen.", "LF", "point"),
    )),
    Interface(ST, RA, (
        D("FIXING", "Railing on stair", "Geländer an Treppe",
          "A railing is fixed to the stair flight or landing.",
          "Ein Geländer ist am Treppenlauf oder Podest befestigt.", "LG", "point"),
    )),
]
