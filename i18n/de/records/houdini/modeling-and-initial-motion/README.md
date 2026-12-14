<!-- language-switch:start -->
<p align="right">
  <a href="../../../../en/records/houdini/modeling-and-initial-motion/README.md"><kbd>English</kbd></a> ·
  <a href="README.md"><kbd>Deutsch ✓</kbd></a> ·
  <a href="../../../../../records/houdini/modeling-and-initial-motion/README.md"><kbd>中文</kbd></a>
</p>
<!-- language-switch:end -->

# Prozedurale Klassenraum-Assets: parametrische Modellierung und Animationsausgabe

Für normalen Klassenraum und veränderten Traumraum entwickelte ich Möbel, Raumhülle und prozedurale Bewegung in Houdini. HDA-Regler und Geometriecaches verbinden die Arbeit mit Unreal Engine. Im Mittelpunkt stand die Abstimmung von Assetstruktur, Parametern, UVs und Animationsdaten.

[← Projektüberblick](../../../projects/ein-leben-mehr/README.md) · [Houdini](../../../Houdini.md)

[Ziele und Aufgaben](#pro-1) · [Systementwurf: Struktur, Steuerung und Bewegung](#pro-2) · [Parameterschnittstelle und Houdini Engine](#pro-3) · [Animation und Cache-Ausgabe](#pro-4) · [Performance und Produktionsentscheidungen](#pro-5) · [Ergebnis](#pro-6)

<a id="pro-1"></a>

## Ziele und Aufgaben

| Ziel | Umsetzung |
| --- | --- |
| Möbelmaße und Anordnung | Bauteiltrennung, Steuerpunkte und Zufallsattribute |
| Raumproportionen und Öffnungen | Parametrische Hülle, Booleans und HDA-Regler |
| Umgebungsbewegung | Attribute Wrangle / codegesteuerte Translation und Rotation |
| Szenenablauf in UE | Geometry Cache und Sequencer |

Frühe Geometrie und Netzwerke baute ich manuell. Codex unterstützte später Bewegungscode und Node-Verbindungen. Struktur, Regler, Parameter, Gestaltung und softwareübergreifende Prüfungen lagen bei mir.

<a id="pro-2"></a>

## Systementwurf: Struktur, Steuerung und Bewegung

Oberteile und Tragstrukturen der Möbel wurden getrennt organisiert. Verteilungspunkte steuerten Position und Höhe, sodass Varianten ohne individuelle Modellbearbeitung entstanden.

Auch in der Animation musste jedes Bauteil seinem Möbelsatz zugeordnet bleiben. Viele Pack-/Transform-Verschachtelungen und Punktnummerabhängigkeiten erschwerten die Wartung. Stabile Objektidentitäten, klare Transformhierarchie und eindeutige Steuerungsverantwortung wurden deshalb zentral. Pack und Subnet erfüllen unterschiedliche Aufgaben.

[![Systementwurf: Struktur, Steuerung und Bewegung](../../../../../records/project/2026-12-14-word-process-images/images/img019-bac0e5877f92.png)](../../../../../records/project/2026-12-14-word-process-images/images/img019-bac0e5877f92.png)

<a id="pro-3"></a>

## Parameterschnittstelle und Houdini Engine

Der Raum begann als anpassbares Volumen mit erzeugten Öffnungen. Diese bestimmten Fenster-/Türplatzierung, Lichteinfall und spätere Verformung und mussten dauerhaft in die Assetstruktur passen.

Häufige Maße und Regler wurden mit Wertebereichen im HDA bereitgestellt. Die UE-Anbindung erforderte passende Versionen, konsistente Namen und eine funktionierende Session. Bei Verbindungsfehlern wurde die Session vor Cook und Parameteraktualisierung neu erstellt.

[![Parameterschnittstelle und Houdini Engine](../../../../../records/project/2026-12-14-word-process-images/images/img008-afd872934cfb.png)](../../../../../records/project/2026-12-14-word-process-images/images/img008-afd872934cfb.png)

<a id="pro-4"></a>

## Animation und Cache-Ausgabe

Prozedurale Bewegung steuerte die Möbelverteilung; wichtige Objekte behielten gezielte Regler. Die wesentliche Animation entstand in Houdini, um ständige doppelte Berechnung zu vermeiden. Geometriecaches wurden anschließend in UE Sequencer eingesetzt.

Diese Ausgabe diente der Szenenanimation. Gameplay-Kollision, Physik und Interaktion sind eigene Implementierungen. Szenen-FPS, Cache-Abtastung und Wiedergaberate müssen ebenfalls abgestimmt sein.

[![Animation und Cache-Ausgabe](../../../../../records/project/2026-12-14-word-process-images/images/img024-daf247766cf7.png)](../../../../../records/project/2026-12-14-word-process-images/images/img024-daf247766cf7.png)

<a id="pro-5"></a>

## Performance und Produktionsentscheidungen

Wandverbiegung erforderte Segmente. Eine Unterteilung des gesamten Assets erhöhte jedoch Geometrie-, UV- und Cachekosten. Historische Tests ergaben ungefähr 2 GB für Stuhl- und 4 GB für Raumanimation; starke Reduktion beschädigte kleine Bauteile und Silhouetten.

Daraus folgte: Verformungsbereiche, niedrig aufgelöste Referenzen und UVs vor Details planen und nur notwendige Geometrie unterteilen.

[![Performance und Produktionsentscheidungen](../../../../../records/project/2026-12-14-word-process-images/images/img025-e470871bcb81.png)](../../../../../records/project/2026-12-14-word-process-images/images/img025-e470871bcb81.png)

<a id="pro-6"></a>

## Ergebnis

Es entstanden anpassbare Möbel, eine Raumhülle, Bewegungsprototypen und eine cachebasierte UE-Sequenzierung. Parameter müssen gemeinsam mit Objektidentität, UVs und Ausgabeanforderungen entworfen werden.

---

<a id="read-1"></a>
<a id="read-2"></a>
<a id="read-3"></a>
<a id="read-4"></a>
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

[Vollständige Node-Notizen und Prozessbilder](SOURCE_NOTES.md)
