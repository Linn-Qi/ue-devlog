<!-- language-switch:start -->
<p align="right">
  <a href="../../../../../records/project/2026-12-12-classroom-dream-retrospective/README.md"><kbd>中文</kbd></a> ·
  <a href="../../../../en/records/project/2026-12-12-classroom-dream-retrospective/README.md"><kbd>English</kbd></a> ·
  <a href="README.md"><kbd>Deutsch ✓</kbd></a>
</p>
<!-- language-switch:end -->

<a id="教室与梦境场景制作排错工具与分享完整复盘中文初稿"></a>

# Klassenraum und Traumwelt: Vollständiger Rückblick auf Produktion, Fehlersuche, Werkzeuge und Veröffentlichung (chinesischer Erstentwurf)

Zusammengestellt am: 2026-12-12. Projekt: **Ein Leben Mehr**. Diese Fassung ordnet zunächst den Text; Bild- und Videolinks ergänzt der Autor anschließend einzeln.

Dieser Bericht verbindet zuvor verstreute Arbeiten an Szenenproduktion, Houdini-Assets, UV- und Materialfehlern, der Bindung von Eltern-Kind-Animationen, UE-Lichtwerkzeugen und öffentlichem Teilen. Er ist eine Zwischenbilanz auf Grundlage der in dieser Sitzung sichtbaren Unterhaltung, der vom Nutzer bereitgestellten Screenshots und Protokolle, der statischen Prüfung hochgeladener Archive und vorhandener Repository-Aufzeichnungen; er entspricht keiner Wiederherstellung des gesamten Chatverlaufs. Abläufe ohne verlässlich bestimmbares Datum werden in ihrer Reihenfolge dokumentiert, ohne konkrete Zeitpunkte zu erfinden.

<a id="阅读入口"></a>

## Leseübersicht

| Dokument | Inhalt |
| --- | --- |
| [01 Szene und kreativer Prozess](01-scene-and-workflow.md) | Visuelle Ziele für normalen Klassenraum und Traumwelt, Aufgabenverteilung, KI-Zusammenarbeit, Kameraeinstellungen und vorhandene Ergebnisse |
| [02 Tische, Stühle, Bücher und UV-Fehlersuche](02-uv-debugging.md) | Von der 1126-Baseline zu gescheiterten Versuchen nach Schrauben-/Boolean-Änderungen, tatsächliche Fehler und die Entscheidung zum Abbruch |
| [03 Neue Assets im Projekt 120](03-imported-books-and-materials.md) | Zusätzliche Bücher und Schreibwaren, drei extern importierte Zweige, Probleme durch zusammengeführte Materialien und unvollständiger Status |
| [04 Vergleich von WorldLook und SceneCue](04-worldlook-scenecue.md) | Datenmodelle, Kurven, Vorschauwiederherstellung, Rig, gemeinsame Funktionen, funktionale Abwägungen, Abhängigkeiten und Grenzen der Herkunftszuordnung |
| [05 Einordnung und Teilen des Plugins](05-sharing-and-attribution.md) | Wiederfinden des Plugins, Verhältnis zwischen Python und Blueprints, Paketprüfung, Google Drive, Quellenangaben und öffentliche Vorstellung |
| [06 Zeitlinie und Abnahmebelege](06-timeline-and-evidence.md) | Frühere Erfolge, spätere Fehlschläge, aktuell offene Arbeiten, Screenshotnummern und Übergaberegeln |
| [Technischer Nachtrag und detaillierter Status](../../../RECENT_WORK.md) | Zufällige Anordnung auf Tischflächen, Details der alten UV-Zuordnung, spätere API-Fallstricke, Hard-Light-Farbmischung und Pavillon-HDA; zusammen mit der neuesten Abbruchentscheidung in diesem Verzeichnis lesen |
| [Bildverzeichnis und Hinweise](images/README.md) | Was jedes Bild belegen soll, vorgeschlagene Dateinamen und Einfügeweise |

<a id="项目做了什么"></a>

## Was das Projekt umsetzt

Das Projekt verwandelt einen alltäglichen Klassenraum in einen Traumraum, der sein Gefühl für Ordnung und Schwerkraft verliert. Der normale Zustand erzeugt Vertrautheit durch warmes Fensterlicht, geordnete Tische und Stühle, abgenutzte Oberflächen, Bücher und Schulranzen; im Traumzustand bleiben erkennbare Klassenraumobjekte erhalten, während Raumorientierung, Größenverhältnisse, Objektposen und die Beziehungen warmer und kalter Farben verändert werden. Prozedurale Modellierung, Cache-Animation und Lichtsteuerung dienen den Anforderungen dieser Szene.

Die Arbeit umfasst Blender, Houdini, Substance 3D Painter und Unreal Engine. Der Autor verantwortet visuelle Ziele, Szenenkomposition, Auswahl und Anpassung von Assets, Licht-/Materialabstimmung, tatsächliche Ausführung und Beurteilung der Ergebnisse; KI/Codex unterstützt bei Code, Diagnose, Methodendokumentation und Werkzeugimplementierung. Quellen externer Assets und Ansätze Dritter müssen getrennt angegeben werden.

<!-- 图 01：正常教室总览，建议文件名 images/01-classroom-normal.jpg -->
> Bild 01 folgt: fertige Ansicht des normalen Klassenraums.

<!-- 图 02：梦境教室总览，建议文件名 images/02-classroom-dream.jpg -->
> Bild 02 folgt: Traumansicht mit zum Normalzustand zuordenbaren Objekten.

<a id="当前结果与未完成事项"></a>

## Aktuelle Ergebnisse und offene Arbeiten

| Arbeit | Stand bei dieser Zusammenstellung | Grenzen der Belege |
| --- | --- | --- |
| Normaler Klassenraum/Traumklassenraum | Vom Nutzer bereitgestellte Renderbilder und Screenshots geteilter Videos liegen vor | Belegt entstandene Bilder; ersetzt keine Abnahme sämtlicher Projektzweige und Interaktionen |
| Kombination von Tischen/Stühlen und Klassenraum 1126 | Früher vom Nutzer als erfolgreich bestätigt | Den Umfang des ursprünglichen Belegs bei Frame 20 und der Dateiprüfung beibehalten |
| Tapetenabstand und drei Bücherregalmaterialien | Früherer Erfolg in begrenztem Umfang | Native Bücherregalprüfungen bei Frame 1 und bestätigte Nutzung in Painter |
| Aktualisierte UV-Referenz nach Verschieben der Klassenraumleuchten | Zunächst begrenzter Erfolg, nach weiteren Änderungen erneut neue Probleme | Der damalige Erfolg darf nicht auf spätere Versionen übertragen werden |
| Vergrößerte Türblatt-UVs | Früher vom Nutzer als erfolgreich bestätigt | Native Prüfung des aktuellen Frames und Painter, keine Abnahme einer neuen Gesamtanimation/UE-Version |
| Starres Folgen mit zwei Stash-Snapshots | Früher vom Nutzer als erfolgreich bestätigt | Treiberpunkte in allen ganzzahligen Frames 1–240; Mesh-Stichproben bei vier Frames |
| Tisch-/Stuhl-UVs nach neuen Schrauben/Boolean-Änderungen | In dieser Runde gescheitert, vom Autor ausdrücklich abgebrochen | Alte Reparaturwerkzeuge danach nicht automatisch erneut ausführen |
| Materialien und UVs neuer Bücher/Schreibwaren in 120 | Unvollständig | Native Skripte meldeten leere Ausgabe; für die drei externen Asset-Zweige fehlt eine Erfolgsbestätigung |
| Quellcodevergleich von SceneCue und WorldLook | Statischer Vergleich abgeschlossen | Keine Feststellung der ursprünglichen Urheberschaft und keine vollständige UE-Laufzeitprüfung |
| SceneCue im UE des Nutzers sichtbar | Screenshots bestätigen vorhandene C++-Klassen und Level-Actors | Belegt Laden und Platzierung, nicht erfolgreiche Tests sämtlicher Funktionen |
| Bereinigtes SceneCue-Paket zum Teilen | Vorbereitet und auf Dateiintegrität geprüft | Nicht neu kompiliert und nicht auf einem anderen Rechner installiert und getestet |
| Teilen über Google Drive | Vorgehen erläutert; der Autor entschied sich für den eigenen Upload | Keine Bestätigung eines stellvertretenden Uploads oder öffentlichen Links |
| Vorstellung in einer deutschsprachigen Community | Screenshot des veröffentlichten Beitrags vom Nutzer bereitgestellt | Konkrete öffentliche Bild- und Videolinks muss der Autor noch ergänzen |

<a id="与仓库旧记录的关系"></a>

## Verhältnis zu älteren Repository-Aufzeichnungen

Dies ist ein ergänzender Rückblick. Bereits erfolgreich abgeschlossene Teilbereiche werden nicht überschrieben, und gleichnamige Nodes werden nicht mit derselben Version gleichgesetzt.

- [Houdini-Hauptprotokoll](../../../Houdini.md): Verlauf von Quellgeometrie, UVs, Export und Zusammenführung in 1124/1125/1126.
- [2026-12-05 Tapeten und Bücherregal](../../houdini/2026-12-05-paper-bookcase/README.md): begrenzter Austausch, separate UVs und drei Materialien.
- [2026-12-06 Leuchten und UVs](../../houdini/2026-12-06-classroom-lights-uv/README.md): Zuordnung zwischen Quelle und Referenz, Materialslots und Rücksetzung.
- [2026-12-06 KI-Workflow](../../houdini/2026-12-06-ai-workflow/README.md): fünf Erkundungsebenen und parametrische Asset-Beispiele.
- [2026-12-06 Korridor-UVs](../../houdini/2026-12-06-corridor-uv/README.md): lokale kachelbare UVs und erste Viewport-Ergebnisse.
- [2026-12-09 Türblatt-UVs](../../houdini/2026-12-09-door-uv-centered/README.md): abschließende Transformation pro Flächenecke und tatsächliche Exportkette.
- [2026-12-09 Starres Folgen](../../houdini/2026-12-09-rigid-follow-stash/README.md): stabile Identität, zwei Snapshots und tatsächliche Elterntransformationen.
- [Ursprüngliches Traum-System-Protokoll](../../../Dream_System.md): frühere Arbeit an Blueprint Manager, Materialien und Sequencer; darf nicht unmittelbar als Implementierungsdokumentation von SceneCue gelten.
- [Umgebungsproduktion](../../../Environment.md), [Materialien](../../../Material.md), [Painter-Skripte und Wiederherstellung](../../../Substance_Painter_AI_Codec.md), [Interaktions-UI](../../../UI_System.md) und [Paketierung](../../../Packaging.md): bestehende Projektgeschichte bleibt erhalten; nicht sämtliche Inhalte wurden diesmal erneut abgenommen.

<a id="本次记录的方式"></a>

## Dokumentationsweise

Die Darstellung folgt „Ziel → tatsächliche Struktur → Maßnahmen und Fehlschläge → Ergebnis → Abnahmegrenzen“. Vorhandener Code, Skriptende, berechenbare Geometrie, ein vom Nutzer gesehenes Ergebnis, Malen in Painter, vollständiger Export, UE-Nutzung und Installation auf einem fremden Rechner werden getrennt erfasst. Insbesondere dürfen mathematische Offline-Prüfungen nicht als nativer Houdini-Erfolg bezeichnet werden und eine vorhandene DLL nicht als direkte Nutzbarkeit in jeder UE-Version.

Dieser Commit ordnet die Dokumentation. Er veröffentlicht weder Originalprojekte noch externe Modelle, private Bewertungen aus dem Chat, Plugin-Binärdateien oder Quellcode Dritter und verändert keine Modelle oder Plugin-Implementierungen. Unvollständige Arbeiten bleiben unvollständig, gescheiterte Versuche bleiben Fehlschläge.

