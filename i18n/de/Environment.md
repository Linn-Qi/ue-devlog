<!-- language-switch:start -->
<p align="right">
  <a href="../en/Environment.md"><kbd>English</kbd></a> ·
  <a href="Environment.md"><kbd>Deutsch ✓</kbd></a> ·
  <a href="../../Environment.md"><kbd>中文</kbd></a>
</p>
<!-- language-switch:end -->

# Environment Art | Raum, Licht und Szenenintegration

[← Portfolio](README.md) · [Hauptprojekt](projects/ein-leben-mehr/README.md)

Das Klassenzimmer entwickelte sich vom Blockout zu zwei Bildzuständen: einem alltäglichen Raum und einer verfremdeten Umgebung. Meine Aufgaben umfassen Raumaufteilung, Komposition, Licht, Asset-Integration und Umgebungsanimation.

## Räumliche und visuelle Entwicklung

Im Blockout prüfte ich Raumproportionen, Laufwege, Interaktionspunkte und Kameraausschnitte. Gemalte Farbstudien und Graustufenvergleiche bestimmten Vordergrundrahmung, Mittelgrund und Hauptlichtbereich. Die Ausarbeitung der Assets folgt dieser Blickführung.

[![Klassenzimmer im Normalzustand](../../assets/previews/site/2f1739cc52aaffc9.webp)](../../records/project/2026-12-14-selected-covers/images/03-original.png)

## Licht und Asset-Integration

Lichttests begannen bereits im Blockout. Fensterlicht und Warm-Kalt-Beziehungen erzeugen räumliche Tiefe. Nach Versuchen mit gebackener und dynamischer Beleuchtung fiel die Wahl auf dynamisches Licht, um beide Umgebungszustände wiederholt abstimmen zu können. Importierte Assets wurden auf Maßstab, Pivot, Kollision und Materialien geprüft; wichtige Objekte wurden für den Kameraausschnitt überarbeitet oder neu aufgebaut.

## Umgebungsanimation

Größere Stoffbewegungen wurden in Blender simuliert und per Alembic nach UE übernommen. World Position Offset ergänzt dezente Sekundärbewegung mit direkt einstellbaren Parametern. Cache-Wiedergabe bewahrt die Simulation; WPO bietet einen anderen Umfang an Laufzeitsteuerung.

## Produktionsbereiche

| Bereich | Fallstudie |
| --- | --- |
| Komposition und Farbe | [Farbstudien, Helligkeitsprüfung und Szeneniteration](records/environment/composition-and-value-development/README.md) |
| Oberflächen | [Painter-Texturierung und UE-Integration](records/environment/texturing-and-look-development/README.md) |
| Hintergrund und Module | [Umgebungserweiterung und Wiederverwendung](records/environment/exterior-depth-and-detail/README.md) |
| Wichtige Assets | [Oberflächendetails und Farbausarbeitung](records/environment/focal-detail-and-color-finishing/README.md) |
| Weitere Umgebung | [Verlassenes Gebäude und Tageslicht](projects/abandoned-house/README.md) |

Die spätere Bildbesprechung analysierte Kameraaufnahmen, ohne in dieser Sitzung die UE-Szene zu verändern. Der Umfang steht im [Protokoll zur Bildbesprechung](records/unreal/2026-12-11-classroom-visual/README.md).

---

<a id="overview"></a>
<a id="phase-1--whiteboxing--spatial-exploration"></a>
<a id="goal"></a>
<a id="workflow"></a>
<a id="result"></a>
<a id="word-20261214-lighting"></a>
<a id="phase-2--lighting-exploration"></a>
<a id="challenge"></a>
<a id="workflow-1"></a>
<a id="result-1"></a>
<a id="phase-3--large-scale-asset-integration"></a>
<a id="workflow-2"></a>
<a id="result-2"></a>
<a id="lighting-investigation"></a>
<a id="challenge-1"></a>
<a id="observation"></a>
<a id="final-decision"></a>
<a id="reasons"></a>
<a id="result-3"></a>
<a id="environmental-animation"></a>
<a id="challenge-2"></a>
<a id="solution-a--alembic-animation"></a>
<a id="advantages"></a>
<a id="limitations"></a>
<a id="solution-b--world-position-offset"></a>
<a id="final-workflow"></a>
<a id="environment-validation"></a>
<a id="challenge-3"></a>
<a id="solution"></a>
<a id="result-4"></a>
<a id="visual-storytelling"></a>
<a id="key-takeaway"></a>
<a id="2026-12-12-中文补充正常教室与梦境空间"></a>
<a id="2026-12-12近期教室镜头视觉评审"></a>

[Ausführliche Produktionsnotizen und historische Screenshots](https://github.com/Linn-Qi/ue-devlog/blob/15c03396245ffd1eebace86025a138dc3fa625df/i18n/de/Environment.md) · [Ursprüngliche Aufzeichnungen](Environment_SOURCE_NOTES.md)
