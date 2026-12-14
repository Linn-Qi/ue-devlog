<!-- language-switch:start -->
<p align="right">
  <a href="../../../../en/records/houdini/uv-and-material-workflow/README.md"><kbd>English</kbd></a> ·
  <a href="README.md"><kbd>Deutsch ✓</kbd></a> ·
  <a href="../../../../../records/houdini/uv-and-material-workflow/README.md"><kbd>中文</kbd></a>
</p>
<!-- language-switch:end -->

# UVs und Animation: den Ablauf nach wiederholter Nacharbeit ändern

Nachdem die Möbel beweglich waren, wurden UVs zum Engpass. Im Viewport wirkte das Modell brauchbar, in Painter erschienen zersplitterte Inseln. Nach besseren statischen Texturen zeigte die Animation neue Probleme. Ich musste die Reihenfolge von Modellierung, UVs und Bemalung überdenken.

[← Portfolio](../../../README.md) · [Prozessübersicht](../../project/classroom-process-guide/README.md)

[Materialgruppen waren vorbereitet, die UVs noch nicht](#read-1) · [Statisch brauchbar, in Bewegung falsch zugeordnet](#read-2) · [Vor der Detailbemalung mit Schachbrett prüfen](#read-3) · [Topologieänderungen müssen vorhandene Texturen berücksichtigen](#read-4)

<a id="read-1"></a>

## Materialgruppen waren vorbereitet, die UVs noch nicht

Zunächst trennte ich Holz, Metall und Bauteile farblich und begann mit Materialien. In Painter waren Inseln zersplittert, Maßstab und Holzmaserung unpassend. Kleine Pinsel kaschierten Probleme aufwendig, lösten aber nicht die Ursache. Materialgruppen ersetzen keine Nähte, Abwicklung und sinnvolle Anordnung.

[![Materialgruppen waren vorbereitet, die UVs noch nicht](../../../../../records/houdini/uv-and-material-workflow/images/07-preview.webp)](../../../../../records/houdini/uv-and-material-workflow/images/07-original.png)

<a id="read-2"></a>

## Statisch brauchbar, in Bewegung falsch zugeordnet

Time Shift führte zur Verwirrung. Ich dachte, die UVs seien in Frame eins zurückgeblieben, und wollte sie der Animation folgen lassen. Entscheidend ist: Time Shift kann eine Ruhereferenz liefern. Aktuelle Geometrie muss weiterfließen, und Referenz-UVs müssen die richtigen Flächenecken erreichen. Bei stabiler Topologie dürfen UV-Werte unverändert bleiben.

[![Statisch brauchbar, in Bewegung falsch zugeordnet](../../../../../records/houdini/uv-and-material-workflow/images/08-preview.webp)](../../../../../records/houdini/uv-and-material-workflow/images/08-original.png)

<a id="read-3"></a>

## Vor der Detailbemalung mit Schachbrett prüfen

Nummerierte Schachbretter halfen bei Verzerrung, Dichte und Ausrichtung in verschiedenen Animationszuständen. Wände brauchten zusammenhängende bemalbare Flächen, Möbel passende Maserung und Proportionen. Wiederholende Texturen und individuelle Atlanten haben andere Anforderungen. Nicht jedes Feld muss vollständig gefüllt sein.

[![Vor der Detailbemalung mit Schachbrett prüfen](../../../../../records/project/2026-12-14-art-and-code-props/images/04-preview.webp)](../../../../../records/project/2026-12-14-art-and-code-props/images/04-original.png)

<a id="read-4"></a>

## Topologieänderungen müssen vorhandene Texturen berücksichtigen

Spätere Muttern und Öffnungen ließen sich nicht zuverlässig mit den alten bemalten UVs vereinbaren; ich stoppte die Änderung. Seitdem plane ich Verformung, spätere Bearbeitung und Texturübertragung vor der Verfeinerung genauer. Frühere statische Verbesserungen und die spätere gescheiterte Änderung bleiben verschiedene Ergebnisse.



---

<a id="layout-section-1"></a>
<a id="layout-section-2"></a>
<a id="layout-section-3"></a>
<a id="layout-section-4"></a>
<a id="layout-section-5"></a>
<a id="layout-section-6"></a>
<a id="nov08-09-continuation"></a>
<a id="layout-section-7"></a>
<a id="layout-section-8"></a>
<a id="layout-section-9"></a>
<a id="layout-section-10"></a>
<a id="wall-uv-and-window-integration"></a>
<a id="layout-section-11"></a>
<a id="layout-section-12"></a>
<a id="layout-section-13"></a>
<a id="checker-tests-nov19-20"></a>
<a id="layout-section-14"></a>
<a id="layout-section-15"></a>

[Alle Prozessbilder und ursprünglichen Produktionsnotizen](SOURCE_NOTES.md)
