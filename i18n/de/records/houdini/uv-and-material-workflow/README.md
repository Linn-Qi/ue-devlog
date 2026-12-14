<!-- language-switch:start -->
<p align="right">
  <a href="../../../../en/records/houdini/uv-and-material-workflow/README.md"><kbd>English</kbd></a> ·
  <a href="README.md"><kbd>Deutsch ✓</kbd></a> ·
  <a href="../../../../../records/houdini/uv-and-material-workflow/README.md"><kbd>中文</kbd></a>
</p>
<!-- language-switch:end -->

# UV-Pipeline für animierte Assets: Referenzabbildung und Topologiezuordnung

Die Aufgabe verband Houdini, Substance Painter und UE: Bemalte Texturen sollten auf prozeduralen Möbeln und dem verformten Raum erhalten bleiben. Die Herausforderung verlagerte sich von der Abwicklungsqualität zur Zuordnung zwischen animierter Geometrie und Referenz-UVs.

[← Projektüberblick](../../../projects/ein-leben-mehr/README.md) · [Houdini](../../../Houdini.md)

[Diagnose](#pro-1) · [Pipeline: Referenz-UVs und aktuelle Geometrie](#pro-2) · [Prüfung und Iteration](#pro-3) · [Auswirkungen auf die Produktion](#pro-4) · [Ergebnis](#pro-5)

<a id="pro-1"></a>


## Vergleich der UV-Layout-Stadien

| Frühe fragmentierte Inseln | Verbessertes statisches Layout |
| --- | --- |
| [![Frühe fragmentierte Inseln](../../../../../records/houdini/uv-and-material-workflow/images/07-preview.webp)](../../../../../records/houdini/uv-and-material-workflow/images/07-original.png) | [![Verbessertes statisches Layout](../../../../../records/houdini/uv-and-material-workflow/images/nov08-09/04-preview.webp)](../../../../../records/houdini/uv-and-material-workflow/images/nov08-09/04-original.png) |

Der Vergleich zeigt die Verbesserung des statischen UV-Layouts. Texturkontinuität in der Animation erfordert zusätzlich eine geprüfte Zuordnung der Flächenecken zwischen dynamischer Geometrie und Referenz.


## Diagnose

| Phase | Symptom | Prüfung |
| --- | --- | --- |
| Painter-Import | Zersplitterte Inseln, wenig bemalbare Fläche | Nähte, Inselfläche, Texeldichte und Materialzuweisung |
| Holzoberflächen | Uneinheitliche Maserung | Inselausrichtung zum Bauteil |
| Animation | Statisch brauchbar, bewegt falsch zugeordnet | Live-Eingang, Attributebene und Topologiezuordnung |
| Neue Öffnungen/Muttern | Alte Texturen nicht zuverlässig erhalten | Topologieänderung, UV-Transfer und Reprojektion |

Farbgruppen für Holz, Metall und Bauteile halfen der Materialauswahl, lösten aber keine Nähte oder Layoutprobleme. Der Aufwand für das Übermalen kleiner Inseln machte den vorgelagerten Fehler sichtbar.

[![Diagnose](../../../../../records/houdini/uv-and-material-workflow/images/07-preview.webp)](../../../../../records/houdini/uv-and-material-workflow/images/07-original.png)

<a id="pro-2"></a>

## Pipeline: Referenz-UVs und aktuelle Geometrie

Das frühe Netzwerk verband Time Shift, UV Unwrap, UV Layout und Attribute Copy. Time Shift tastet einen festen Zeitpunkt ab; seine bloße Existenz ist nicht der Animationsfehler.

Wichtige Bedingungen:

1. Die finale Ausgabe verwendet aktuelle Geometrie.
2. Ebene und Kopierumfang von `uv` sind definiert; Bewegungsattribute bleiben erhalten.
3. Punkte, Primitive und lokale Flächenecken sind zuverlässig zugeordnet.
4. Nach Reduktion, Booleans oder neuer Topologie wird diese Zuordnung erneut geprüft.

Bei stabiler Topologie können UV-Werte unverändert bleiben, während sich die Oberfläche bewegt. Eine neue Abwicklung in jedem Frame ist dafür nicht nötig und kann Layoutsprünge und Rechenkosten erzeugen.

[![Pipeline: Referenz-UVs und aktuelle Geometrie](../../../../../records/houdini/uv-and-material-workflow/images/08-preview.webp)](../../../../../records/houdini/uv-and-material-workflow/images/08-original.png)

<a id="pro-3"></a>

## Prüfung und Iteration

Nummerierte Schachbretter zeigten Verzerrung, Ausrichtung und Dichte im statischen und bewegten Zustand. Wände brauchten zusammenhängende bemalbare Bereiche; Möbel zusätzlich passende Größenverhältnisse und Maserungsrichtungen.

`0–1`-Atlas, Texturwiederholung und Texeldichte lösen verschiedene Aufgaben. Ihr Zweck sollte vor der Bemalung feststehen, ebenso Inselfläche und Abstand.

[![Prüfung und Iteration](../../../../../records/project/2026-12-14-art-and-code-props/images/04-preview.webp)](../../../../../records/project/2026-12-14-art-and-code-props/images/04-original.png)

<a id="pro-4"></a>

## Auswirkungen auf die Produktion

Struktur und UVs wurden vor detaillierter Texturierung geklärt; Animation und Export mussten früher geprüft werden.

Eine spätere Möbeländerung mit Muttern/Öffnungen bewahrte die alte Bemalung nicht zuverlässig und wurde gestoppt. Topologieänderungen brauchen deshalb einen eigenen UV-/Texturtransferplan. Statische Verbesserung, Animationszuordnung und Kompatibilität nach Topologieänderungen sind getrennte Aufgaben.

<a id="pro-5"></a>

## Ergebnis

Die wiederverwendbare Diagnosereihenfolge lautet **Eingang und Attribute → Topologiezuordnung → Layout und Texturwirkung**. Node-Zustände, Revisionen und spätere Reparaturen stehen in den vollständigen technischen Notizen.

---

<a id="read-1"></a>
<a id="read-2"></a>
<a id="read-3"></a>
<a id="read-4"></a>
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

[Vollständige Node-Notizen und Prozessbilder](SOURCE_NOTES.md)
