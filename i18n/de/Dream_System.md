<!-- language-switch:start -->
<p align="right">
  <a href="../en/Dream_System.md"><kbd>English</kbd></a> ·
  <a href="Dream_System.md"><kbd>Deutsch ✓</kbd></a> ·
  <a href="../../Dream_System.md"><kbd>中文</kbd></a>
</p>
<!-- language-switch:end -->

# Dream System | Umgebungszustände und Erzählablauf

[← Portfolio](README.md) · [Hauptprojekt](projects/ein-leben-mehr/README.md)

Normalzustand und verfremdetes Klassenzimmer unterscheiden sich in Materialien, Licht, Bewegung und Kameraereignissen. Das ursprüngliche Blueprint-System koordiniert diese Änderungen über `BP_DreamTransformManager` im Erzählablauf.

[![Verfremdetes Klassenzimmer](../../assets/previews/site/c8534499f22cfa15.webp)](../../records/project/2026-12-14-selected-covers/images/02-original.png)

## Aufgaben der Blueprints

| Modul | Aufgabe |
| --- | --- |
| Übergangsmanager | Empfängt Traumereignisse und löst Bildänderungen sowie zeitliche Abläufe aus |
| Materialparameter | Mischen zwei Oberflächenzustände mit einem gemeinsamen Steuerwert |
| Sequencer | Koordiniert Kamera, Wiedergabeereignisse, Licht und Materialänderungen |
| Spiegelinteraktion | Startet Verzögerungen, Objektanimation, Sichtbarkeit und Manager |
| Editor-Vorschau | Prüft den Zielzustand ohne wiederholtes Abspielen der Sequenz |
| Einstellungen am Sequenzende | Erhalten den veränderten Zustand nach der Wiedergabe |

## Verbindung von Gestaltung und Umsetzung

Beide Zustände nutzen dieselbe räumliche Grundlage, unterscheiden sich aber in Helligkeit, Farbe und Objektausrichtung. Houdini-Geometrievorschauen und UE-Bilder dokumentieren die visuelle Entwicklung. Einzelbilder belegen weder die vollständige Animation noch die Controller-Verknüpfung oder Plugin-Ausführung.

[Komposition und Farbstudien](records/environment/composition-and-value-development/README.md) · [Raumwiederverwendung und Lichtiteration](records/environment/exterior-depth-and-detail/README.md#photoshop-reuse-and-lighting)

## SceneCue und weitere Werkzeuge

SceneCue ist eine separate C++-Plugin-Arbeit mit Cue-Kanälen, individuellen Kurven, begrenztem Preview/Restore und optionalem SkyRig. Die Verbindung zwischen ursprünglichem Manager, persönlichen `BP_Lighting_Dream`-Assets und SceneCue muss anhand konkreter Assets geprüft werden; Namen allein reichen dafür nicht aus.

[SceneCue/WorldLook: Vergleich und Belege](records/project/2026-12-12-classroom-dream-retrospective/04-worldlook-scenecue.md) · [Quellen, Verantwortung und Freigabeumfang](records/project/2026-12-12-classroom-dream-retrospective/05-sharing-and-attribution.md)

Das Pavillon-HDA ist eine weitere Aufgabe. Bislang liegen Quellskripte und Offline-Prüfungen vor. Export und UE-Bake-Status stehen im [HDA-Protokoll](records/houdini/2026-12-11-pavilion-hda/README.md).

---

<a id="overview"></a>
<a id="word-20261214-dream"></a>
<a id="design-goal"></a>
<a id="dream-transformation-manager"></a>
<a id="solution"></a>
<a id="result"></a>
<a id="material-transition-workflow"></a>
<a id="challenge"></a>
<a id="solution-1"></a>
<a id="result-1"></a>
<a id="sequencer-integration"></a>
<a id="goal"></a>
<a id="workflow"></a>
<a id="result-2"></a>
<a id="editor-preview-workflow"></a>
<a id="challenge-1"></a>
<a id="solution-2"></a>
<a id="benefits"></a>
<a id="key-takeaway"></a>
<a id="mirror-trigger-system"></a>
<a id="goal-1"></a>
<a id="workflow-1"></a>
<a id="result-3"></a>
<a id="state-persistence"></a>
<a id="challenge-2"></a>
<a id="solution-3"></a>
<a id="result-4"></a>
<a id="technical-highlights"></a>
<a id="key-takeaway-1"></a>
<a id="2026-12-12-中文补充scenecue-与现有梦境蓝图的区别"></a>
<a id="2026-12-12-技术补记原蓝图scenecue-与凉亭-hda-分开"></a>
<a id="photoshop-to-dream-art"></a>

[Ausführliche Produktionsnotizen und historische Screenshots](https://github.com/Linn-Qi/ue-devlog/blob/15c03396245ffd1eebace86025a138dc3fa625df/i18n/de/Dream_System.md) · [Ursprüngliche Aufzeichnungen](Dream_System_SOURCE_NOTES.md)
