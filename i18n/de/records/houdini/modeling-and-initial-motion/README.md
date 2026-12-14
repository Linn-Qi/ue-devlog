<!-- language-switch:start -->
<p align="right">
  <a href="../../../../en/records/houdini/modeling-and-initial-motion/README.md"><kbd>English</kbd></a> ·
  <a href="README.md"><kbd>Deutsch ✓</kbd></a> ·
  <a href="../../../../../records/houdini/modeling-and-initial-motion/README.md"><kbd>中文</kbd></a>
</p>
<!-- language-switch:end -->

# Ein prozeduraler Klassenraum: Modellierung und Bewegung

Ich wollte einen geordneten Klassenraum, der sich in einen Traumraum verwandeln kann. Ausgehend von Möbeln und Raumhülle machte ich Maße, Anordnung, Öffnungen und Bewegung zu veränderbaren Regeln.

[← Portfolio](../../../README.md) · [Prozessübersicht](../../project/classroom-process-guide/README.md)

[Möbel aus steuerbaren Teilen aufbauen](#read-1) · [Raumhülle und Parameter](#read-2) · [Bewegung in Houdini ausarbeiten, dann nach UE bringen](#read-3) · [Erfahrungen aus dem Prototyp](#read-4)

<a id="read-1"></a>

## Möbel aus steuerbaren Teilen aufbauen

Die frühen Möbel entstanden durch manuell verbundene Nodes. Getrennte Tischplatten und Gestelle erlaubten je einen Steuerpunkt für Höhe und Platzierung. Spätere Änderungen machten stabile Objektidentitäten wichtig: Auch nach Löschen, Umordnen oder Zusammenführen muss jedes Teil dem richtigen Tisch gehören.

[![Möbel aus steuerbaren Teilen aufbauen](../../../../../records/project/2026-12-14-word-process-images/images/img019-bac0e5877f92.png)](../../../../../records/project/2026-12-14-word-process-images/images/img019-bac0e5877f92.png)

<a id="read-2"></a>

## Raumhülle und Parameter

Ich begann mit einem anpassbaren Raumvolumen und Boolean-Öffnungen. Dabei berücksichtigte ich spätere Fenster, Türen und den Lichteinfall. Über HDA-Parameter wurden Einstellungen in UE zugänglich. Passende Versionen und das Neuerstellen einer getrennten Session waren wichtige Schritte für die Verbindung.

[![Raumhülle und Parameter](../../../../../records/project/2026-12-14-word-process-images/images/img008-afd872934cfb.png)](../../../../../records/project/2026-12-14-word-process-images/images/img008-afd872934cfb.png)

<a id="read-3"></a>

## Bewegung in Houdini ausarbeiten, dann nach UE bringen

Zufällige Möbelbewegung und Raumverbiegung formten nach und nach den Traumraum. Codex half später bei Bewegungscode und Node-Verbindungen; Richtung, Parameter und Bildwirkung bestimmte ich. Zur Begrenzung des Rechenaufwands arbeitete ich vor allem in Houdini und brachte Caches für Sequencer nach UE. Gameplay-Kollision und Interaktion blieben eigene Aufgaben.

[![Bewegung in Houdini ausarbeiten, dann nach UE bringen](../../../../../records/project/2026-12-14-word-process-images/images/img024-daf247766cf7.png)](../../../../../records/project/2026-12-14-word-process-images/images/img024-daf247766cf7.png)

<a id="read-4"></a>

## Erfahrungen aus dem Prototyp

Die teuerste Nacharbeit entstand durch ungeklärte Entscheidungen am Anfang. Frühe Unterteilung verteuerte Geometrie, UVs und Export; zu viele Verschachtelungen erschwerten lokale Änderungen. Künftig würde ich Identitäten, Verformung und UVs vor Details festlegen. Rechenintensive frühe Effekte wurden verworfen und halfen, das Budget einzugrenzen.



---

<a id="layout-section-1"></a>
<a id="asset-packaging"></a>
<a id="layout-section-2"></a>
<a id="session"></a>
<a id="layout-section-3"></a>
<a id="desk-height"></a>
<a id="layout-section-4"></a>
<a id="curves"></a>
<a id="layout-section-5"></a>
<a id="boolean"></a>
<a id="layout-section-6"></a>
<a id="preview"></a>
<a id="layout-section-7"></a>
<a id="animation"></a>
<a id="layout-section-8"></a>
<a id="uv"></a>
<a id="layout-section-9"></a>
<a id="props"></a>
<a id="layout-section-10"></a>
<a id="early-effects-experiment"></a>
<a id="layout-section-11"></a>
<a id="next-time"></a>
<a id="layout-section-12"></a>

[Alle Prozessbilder und ursprünglichen Produktionsnotizen](SOURCE_NOTES.md)
