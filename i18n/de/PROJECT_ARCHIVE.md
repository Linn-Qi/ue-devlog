<!-- language-switch:start -->
<p align="right">
  <a href="../en/PROJECT_ARCHIVE.md"><kbd>English</kbd></a> ·
  <a href="PROJECT_ARCHIVE.md"><kbd>Deutsch ✓</kbd></a> ·
  <a href="../../PROJECT_ARCHIVE.md"><kbd>中文</kbd></a>
</p>
<!-- language-switch:end -->

[← Zurück zum Portfolio](README.md)

<a id="ein-leben-mehr"></a>

# Ein Leben Mehr

Projekt für narrative Umgebungen und Technical Art (UE5)

## Kompetenzen und Lesewege durch das Portfolio

[Prozedurale Umgebungen, Echtzeit-Technical-Art und Cinematic-Produktion](CAPABILITIES.md): der Übergang von Cinematic-Forschung zur Spiele- und Engine-Entwicklung, gegliedert in Engine, Licht, digitale Menschen und filmische Erzählung; XR/VR ist eine bereichsübergreifende Anwendung.

<a id="最新中文完整复盘2026-12-12"></a>

## Neuester vollständiger Rückblick (2026-12-12)

[Klassenraum und Traumumgebung: Produktion, UV-Fehlersuche, Vergleich von SceneCue und WorldLook sowie Veröffentlichung](records/project/2026-12-12-classroom-dream-retrospective/README.md)

Behandelt die Bildgestaltung und die Zusammenarbeit mit KI, bestätigte Ausgangsstände, später gescheiterte und gestoppte Reparaturversuche an Tischen und Stühlen, die noch nicht abgeschlossene Material- und UV-Arbeit an drei importierten Buch- und Schreibwarenzweigen, einen Funktionsvergleich anhand des Plugin-Quellcodes sowie ein vorbereitetes Weitergabepaket und Quellenangaben. Positionen für einzelne Abbildungen sind vorgesehen; Status und Prüfumfang werden für jede Aufgabe getrennt dokumentiert.

<a id="本会话技术补记与状态核对2026-12-12"></a>

## Technischer Nachtrag und Statusprüfung dieser Sitzung (2026-12-12)

Die [Übersicht des aktuellen technischen Stands](RECENT_WORK.md) ergänzt die zufällige Platzierung von Bücherstapeln auf Tischen, die gemessene Zuordnung alter UVs nach Boolean-Änderungen, den Unwrap-Plan für drei Requisiten und API-Fehler, weitere Prüfungen der Lampen-UVs, die Hard-Light-Mischung und die HDA-Verpackung des Pavillons. Sie ergänzt den vollständigen Rückblick oben und erhält dessen spätere Stoppentscheidungen und Nachweise zur SceneCue-Weitergabe.

Für das starre Mitführen der Bücher im Tischfach und den ersten Frame der Stapelplatzierung liegen native Nachweise vor. Die UV-Arbeit an Tischen, Stühlen und neuen Requisiten bleibt unvollständig und wird nicht automatisch fortgesetzt. Für den Pavillon liegen bisher nur der Verpackungsquellcode und Offline-Prüfungen vor; ein tatsächlicher HDA-Export und UE-Bake wurden noch nicht abgenommen. Hard Light an der Decke bleibt ein Vorschlag; dafür wurde das UE-Projekt in dieser Runde nicht geändert.

<a id="project-overview"></a>

## Projektüberblick

Ein Leben Mehr ist ein in Unreal Engine 5 entwickeltes Projekt für narrative Umgebungen. Im Mittelpunkt stehen interaktives Erzählen, Atmosphäre und die Lösung technischer Probleme.

Ausgehend von einem Hintergrund in Licht- und Umgebungsdesign entwickelte sich das Projekt zu einem vollständigen Echtzeit-Produktionsablauf mit Interaktionssystemen, Materialentwicklung, Environment Art, Fehlersuche, Optimierung und Paketierung.

Das Projekt verbindet gestalterische Ausrichtung und technische Umsetzung zu einem emotional geprägten interaktiven Erlebnis.

<a id="my-responsibilities"></a>

## Meine Aufgaben

- Environment Art
- Lichtgestaltung
- Blueprint-Entwicklung
- Materialerstellung
- Interaktionsdesign
- Technische Fehlersuche
- Paketierung und Bereitstellung

<a id="technical-breakdown"></a>

## Technische Aufschlüsselung

<a id="ui-interaction-system"></a>

### UI-Interaktionssystem

Interaktionsarchitektur auf Basis des PlayerController

Zustandsbasierte UI-Verwaltung (CurrentUI / IsUIOpen)

Registrierungssystem für Interaktionsobjekte

Kommunikation über Blueprint Interfaces

Stufenbasierte Fortschrittssteuerung

Verwaltung des UI-Lebenszyklus

[Vollständiges UI-Entwicklungsprotokoll](UI_System.md)

<a id="dream-transformation-system"></a>

### Traumtransformationssystem

Globaler Manager für die Traumtransformation

Steuerung über eine Material Parameter Collection

Umschalten von Umgebungszuständen in Echtzeit

Sequencer-Integration

Zentrale Übergangssteuerung

Vorschau im Editor

[Vollständige Beschreibung des Traumsystems](Dream_System.md)

<a id="environment-production-pipeline"></a>

### Produktionsablauf für die Umgebung

Blockout → Beleuchtung → Asset-Platzierung → Materialverfeinerung

Arbeitsablauf mit Blender + Substance Painter + UE5

Eigener Ablauf zur Rekonstruktion von Assets

Kollisionsprüfung und Fehlersuche in der Umgebung

Szenenoptimierung

[Entwicklungsprotokoll der Umgebung](Environment.md)

<a id="material-workflow"></a>

### Material-Workflow

Entwicklung von PBR-Materialien

Fehlersuche bei Glasmaterialien

Dynamische Materialinstanzen

Animation mit World Position Offset

Materialmischung für den Traumzustand

[Beschreibung des Material-Workflows](Material.md)

<a id="substance-painter-ai-codec"></a>

### Substance Painter AI Codec

Technisches Protokoll zu gealtertem Kalkputz, der Python-Konsole in Painter, der Projektwiederherstellung nach fehlenden Texturen und der Zusammenarbeit mit KI.

[Substance-Painter-AI-Codec-Workflow](Substance_Painter_AI_Codec.md)

<a id="houdini"></a>

### Houdini

Prozedurale Klassenraum-Assets, UV- und Materialabläufe sowie die Erzeugung von Stadt- und Waldumgebungen.

[2026-12-06: Fünf Entwicklungsstufen des KI-gestützten Asset-Workflows und native Pavillonprüfung](records/houdini/2026-12-06-ai-workflow/README.md)

[2026-12-06: Schachbrett-UV-Fehlersuche an Flurwand, Boden und Decke – Nodes, Reparaturprinzipien und Rücksetzung](records/houdini/2026-12-06-corridor-uv/README.md)

[2026-12-05: Papierabstände, Quad-Bücherregal und getrennte UV-/Materialsätze – einschließlich Painter-Abnahme](records/houdini/2026-12-05-paper-bookcase/README.md)

[Houdini-Entwicklungsprotokoll](Houdini.md)

<a id="packaging--deployment"></a>

### Paketierung und Bereitstellung

Asset-Prüfung

Bereinigung von Kollisionen

Projektoptimierung

Map-Konfiguration

Fehlersuche in der Visual-Studio-Toolchain

Abschließender Windows-Paketierungsablauf

[Entwicklungsprotokoll zur Paketierung](Packaging.md)

<a id="key-technical-achievements"></a>

## Zentrale technische Ergebnisse

Aufbau eines skalierbaren Interaktionsframeworks

Entwurf einer wiederverwendbaren Blueprint-Architektur

Umsetzung eines globalen Umgebungstransformationssystems

Aufbau eines vollständigen Environment-Art-Workflows

Lösung komplexer Paketierungs- und Bereitstellungsprobleme

Verbindung gestalterischer und technischer Arbeitsabläufe

<a id="background"></a>

## Hintergrund

Bachelorabschluss in Licht- und Umgebungsdesign an der Communication University of China.

Mehrere Auszeichnungen bei den 21. Asian Design Academy Awards, darunter Gold-, Silber- und Excellence-Auszeichnungen in den Bereichen Licht-, Raum-, Kultur- und ökologisches Design.

Dieser Hintergrund prägt den Schwerpunkt des Projekts auf Atmosphäre, Erzählen, Spielerführung und räumliche Komposition.

## Neue Produktionserfahrungen (2026-12-12)

[Tisch- und Stuhlproduktion sowie UE-Updates: Flächenausrichtung, Transform und Dateinamen](records/houdini/2026-12-12-deskchair-production-lessons/README.md). Drei rückblickende Erfahrungen unterscheiden Pack/Reverse, Transform-Aufgaben und Reimport/Bake; drei originale Prozessbilder sind eingebunden.

## Früheres Projekt | Audiovisuelle Echtzeitinstallation 2024

[TouchDesigner × Rhino × Unreal Engine × DMX / MagicQ: Raumprojektion und virtuelle Bühnenbeleuchtung (2024)](records/virtual-production/2024-realtime-audiovisual-dmx/README.md). Eigenständige historische Fallstudie mit Nachweisen, Produktionsüberblick, klaren Verifikationsgrenzen sowie chinesischer, englischer und deutscher Fassung; nicht Teil von *Ein Leben Mehr*.
