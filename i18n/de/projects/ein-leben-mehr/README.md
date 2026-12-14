<!-- language-switch:start -->
<p align="right">
  <a href="../../../en/projects/ein-leben-mehr/README.md"><kbd>English</kbd></a> ·
  <a href="README.md"><kbd>Deutsch ✓</kbd></a> ·
  <a href="../../../../projects/ein-leben-mehr/README.md"><kbd>中文</kbd></a>
</p>
<!-- language-switch:end -->

# Ein Leben Mehr

**Environment Art, Licht & prozedurale Produktion**

[← Zurück zum Portfolio](../../README.md)

Ein narratives Umgebungsprojekt mit einem Klassenraum als Mittelpunkt. Komposition, Licht, Oberflächenmaterialien und prozedurale Bewegung verbinden den alltäglichen und den veränderten Raumzustand.

[![Normaler Klassenraum](../../../../records/project/2026-12-14-selected-covers/images/03-preview.webp)](../../../../records/project/2026-12-14-selected-covers/images/03-original.png)

[![Veränderter Klassenraum](../../../../records/project/2026-12-14-selected-covers/images/02-preview.webp)](../../../../records/project/2026-12-14-selected-covers/images/02-original.png)

## Mein Beitrag

Szenenkomposition, Licht und Farbe, Asset-Produktion und Integration, Oberflächenarbeit in Painter, prozedurale Houdini-Systeme und UE-Blueprint-Anbindung. AI/Codex unterstützte einige spätere Code- und Node-Operationen; Produktionsziele, visuelle Entscheidungen und Ergebniskontrolle lagen bei mir.

<a id="environment-lighting"></a>

## Umgebungs- und Lichtproduktion

### Komposition und räumliche Tiefe

Gemalte Farbstudien und Graustufenvergleiche bestimmen die Helligkeitsstruktur. Vordergrundrahmung, Klassenraummöbel und Außenkulisse legen die Blickfolge fest. Möbelrichtungen und gekrümmte Raumformen der Transformation richten sich nach dem Hauptlichtbereich.

[Farbstudien, Szeneniterationen und finale Bilder](../../records/environment/composition-and-value-development/README.md)

### Licht, Farbe und gezielte Details

Fensterlicht bildet die Helligkeitshierarchie des Raums; warme Holzoberflächen stehen kühleren Schattenbereichen gegenüber. Die Ausarbeitung konzentriert sich auf die Tür im Vordergrund, beleuchtete Stühle und Assets nahe dem Blickzentrum. Painter-Texturen und Farbmischung in UE-Materialien vereinheitlichen die Oberflächen.

[Wichtige Assets und Oberflächenausarbeitung](../../records/environment/focal-detail-and-color-finishing/README.md)

## Wie prozedurale Systeme das Bild unterstützen

Möbel und Raumhüllen bestehen aus einstellbaren Komponenten. Kontrollpunkte und HDA-Parameter steuern Maße und Anordnung; vorhandene Raumregeln erzeugen auch einen Flur. Python-/Node-Regeln unterstützen die Requisitengenerierung, gefolgt von Auswahl und Anpassung für das Kamerabild.

[![HDA](../../../../records/project/2026-12-14-word-process-images/images/img017-a851ea47f401.png)](../../records/houdini/modeling-and-initial-motion/README.md)

### Animation und Engine-Integration

Der Verformungsablauf trennt statische UV-Referenzen von dynamischer Geometrie und prüft die Texturzuordnung je Flächenecke. Eine dokumentierte Raumversion schloss einen Export von 40 Frames ab. Alembic Geometry Cache wird in UE über Sequencer abgespielt; Dream System organisiert die Umgebungsübergänge.

## Technische Details

| Produktionsbereich | Aufzeichnung |
| --- | --- |
| Parametrische Modellierung und HDA | [Parametrische Modellierung und HDA](../../records/houdini/modeling-and-initial-motion/README.md) |
| Animierte UVs und Texturkontinuität | [Animierte UVs und Texturkontinuität](../../records/houdini/uv-and-material-workflow/README.md) |
| Codegestützte Assets | [Codegestützte Assets](../../records/houdini/code-assisted-prop-production/README.md) |
| Blueprint-Interaktion und UI | [Blueprint-Interaktion und UI](../../UI_System.md) |
| Umgebungsübergänge | [Umgebungsübergänge](../../Dream_System.md) |

[Vollständiger Produktionsprozess](../../records/project/classroom-process-guide/README.md)

<details>
<summary>Produktionsaufzeichnungen und Prüfumfang</summary>

Versionsbezogene Cache-Kosten, Folgen von Topologieänderungen und unvollendete Experimente bleiben für die vertiefende technische Lektüre im Produktionsarchiv erhalten.

[Forschungs- und Produktionsarchiv](../../RESEARCH_ARCHIVE.md) · [Aktueller technischer Stand, Fehlersuche und eingestellte Arbeiten](../../RECENT_WORK.md)

</details>

[← Zurück zum Portfolio](../../README.md)
