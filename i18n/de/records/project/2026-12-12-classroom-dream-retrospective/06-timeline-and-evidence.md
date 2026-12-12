<!-- language-switch:start -->
<p align="right">
  <a href="../../../../../records/project/2026-12-12-classroom-dream-retrospective/06-timeline-and-evidence.md"><kbd>中文</kbd></a> ·
  <a href="../../../../en/records/project/2026-12-12-classroom-dream-retrospective/06-timeline-and-evidence.md"><kbd>English</kbd></a> ·
  <a href="06-timeline-and-evidence.md"><kbd>Deutsch ✓</kbd></a>
</p>
<!-- language-switch:end -->

<a id="06时间线证据与后续交接"></a>

# 06 | Zeitlinie, Belege und weitere Übergabe

[Zurück zur Übersicht](README.md)

<a id="1-时间线如何阅读"></a>

## 1. Wie die Zeitlinie zu lesen ist

„Bestehende Aufzeichnung“ bedeutet, dass im Repository bereits ein eigenes Protokoll existiert; „Nutzerrückmeldung“ bedeutet, dass Ausführung oder visuelle Beurteilung vom Autor stammen; „statische Prüfung“ bezeichnet das Lesen hochgeladener Dateien und des Quellcodes; ein „Diskussionsvorschlag“ ist nicht automatisch ein abgeschlossenes Ergebnis. Zahlen in Dateinamen sind keine verlässlichen Ereignisdaten. Für mehrere jüngere Abläufe fehlen genaue Zeitangaben; sie werden unten in Gesprächsreihenfolge aufgeführt.

<a id="2-已有历史成果索引"></a>

## 2. Verzeichnis vorhandener historischer Ergebnisse

| Datum/Phase | Arbeit | Vorhandene Belege und Umfang | Einstieg |
| --- | --- | --- | --- |
| Frühes UE-Projekt | Umgebung, Materialien, Interaktion, Traum-Manager, Sequencer, Paketierung | Ursprüngliche Repository-Protokolle und Screenshots; diesmal nicht alles erneut abgenommen | [Umgebung](../../../Environment.md), [Materialien](../../../Material.md), [UI](../../../UI_System.md), [Traum](../../../Dream_System.md), [Paketierung](../../../Packaging.md) |
| 2026-11-18 | Installation, Kompilierung und Untersuchung von WorldLook/SceneCue | Erinnerung des Nutzers und PowerShell-Screenshots; Header der nun hochgeladenen DLLs erlauben Prüfung der Build-Reihenfolge | [Plugin-Vergleich](04-worldlook-scenecue.md) |
| 2026-11-24 | UV-Zuordnung nach Änderung der Tisch-/Stuhlanzahl; Bücher umgehen alte UV-Überschreibung der Gesamtszene | Frühere begrenzte Zuordnung, Speicherung und bestätigte Nutzervorschau; keine allgemeine Reparatur beliebiger Topologie | [Houdini-Hauptprotokoll](../../../Houdini.md) |
| 2026-11-25 | Korrekte Klassenraumkörper-UVs in der ursprünglichen Hauptanimationskette, mit erhaltener Unterteilung usw. | Nutzer bestätigte 40 Frames, über 4 GB, mehr als zehn Minuten Export und zeigte SP/UE; keine automatische Zertifizierung jeder Fläche in jedem Frame | [Houdini-Hauptprotokoll](../../../Houdini.md) |
| 2026-11-26 | Vollständige 1126-Kombination | Übernahme aller `/obj/other`-Datensätze und Dateiprüfung; Nutzer bestätigte Form bei Frame 20 | [1126-Archiv](../../../../../records/houdini/2026-11-26-1126-merge/manifest.json) |
| 2026-11-26 | Alter Putz in Painter, Skripte und Wiederherstellung der Speicherung | Fehlende Ressourcen, API-/Gültigkeitsbereichsprobleme und wieder mögliches Speichern nach Wiederherstellung eines Platzhalter-PNG; Materialdetails separat wiederherzustellen | [Painter-Protokoll](../../../Substance_Painter_AI_Codec.md) |
| 2026-12-05 | Tapetenabstand, Bücherregal-Neuaufbau, drei Materialien | Tapetenberechnung bei Frames 47/1; sechs Bücherregalstufen bei Frame 1, 462 Vierecke und bestätigtes Malen in Painter | [Tapeten und Bücherregal](../../houdini/2026-12-05-paper-bookcase/README.md) |
| 2026-12-06 | KI-gestützter Workflow und parametrischer Pavillon | Native Ausführung und eine UV-Prüfung bei Biegung; keine erweiterte Zertifizierung aller Assets/UE-Szenen | [KI-Workflow](../../houdini/2026-12-06-ai-workflow/README.md) |
| 2026-12-06 | Korridorwand-/Boden-/Decken-UVs | Erste Nutzerrückmeldung zu verbessertem Viewport; vollständige Abschlussprotokolle und erneute Exportprüfung fehlen | [Korridor-UVs](../../houdini/2026-12-06-corridor-uv/README.md) |
| 2026-12-06 | Klassenraum-UV-Zuordnung nach Leuchtenverschiebung | V2 nativ bei Frame 1 erfolgreich; spätere Quelländerung beschädigte sie erneut, neue Zuordnungsprobleme sind getrennt zu behandeln | [Leuchten und UVs](../../houdini/2026-12-06-classroom-lights-uv/README.md) |
| 2026-12-09 | Türblatt-UVs in der Mitte des ursprünglichen Atlas vergrößert | 6129 Ecken bei Frame 240 geändert, Flächenanteil des Türholzes 14.53%, Bestätigung durch Painter-Nutzer | [Türblatt](../../houdini/2026-12-09-door-uv-centered/README.md) |
| 2026-12-09 | Starres Folgen mit zwei Stash-Snapshots | Vorlagenpunkte in allen ganzzahligen Frames 1–240; tatsächliches Mesh bei Frames 1/25/48/240, lokaler Maximalfehler etwa 1.41e-6 | [Starres Folgen](../../houdini/2026-12-09-rigid-follow-stash/README.md) |

Die Tabelle fasst die Originalaufzeichnungen zusammen, ohne sämtliche Inhalte als erneut erfolgreich im aktuellen Projekt auszugeben. Insbesondere ersetzt ein früher erfolgreicher Klassenraumexport keine Abnahme neuer Tische/Stühle, neuer Bücher oder späterer Materialslots.

<a id="3-本次对话的后续过程"></a>

## 3. Weiterer Verlauf dieser Unterhaltung

| Reihenfolge | Ziel und Eingabe | Was geschah | Abschließender Status |
| --- | --- | --- | --- |
| A | Flackernde Bücher in 1126 | Altes chair auszublenden half nicht; Verbindungsskript meldete InvalidInput; Nutzer verlangte Änderungen an den Quellgeneratoren python2/BF2_python2 | Keine abschließende Reparaturbestätigung |
| B | Neue Beschläge/Löcher an outside-Tischen/-Stühlen | Fünf Archivteile bereitgestellt, Nodes gelesen; wiederholte Fehler bei temporärem Eingang/Zuordnung/Cook | Nicht erfolgreich |
| C | Letzter uv_fix-Versuch | Nutzer verlangte zuerst die Historie und dann ausschließlich neue Stuhlschrauben und Bohrungen | Nutzer bestätigte Fehlschlag und verlangte Abbruch |
| D | Wechsel zu Projekt 120 | Vorhandene Tische/Stühle schützen, nur neue Buch-/Schreibwarenmaterialien und UVs bearbeiten | Umfang später begrenzt |
| E | Drei extern importierte Assets | booookl, post, booookl1 gelesen; Hinweise auf nachgelagerte Materialzusammenführung gefunden; nativ leere Ausgabe | Unvollständig, nicht neu gestartet |
| F | Zufriedenstellendes Licht-/Wetterwerkzeug wiederfinden | Von mehreren BPs in Content zu SceneCue/WorldLook in Plugins gewechselt; Verlaufsfragmente gesucht | Mehrere Ebenen von Assets und Implementierung bestätigt |
| G | Anleitung und vollständiges SceneCue hochgeladen | Dokumentation, C++, Python und DLL gelesen; Kandidatenpaket vorbereitet | Statische Prüfung abgeschlossen, keine rechnerübergreifende Installationsprüfung |
| H | WorldLook und SceneCue gemeinsam hochgeladen | Struktur, Funktionen, Abhängigkeiten, Standardwerte und Zeiten verglichen | Vergleich der zwei konkreten hochgeladenen Pakete abgeschlossen |
| I | Mit Gruppenmitgliedern teilen | GitHub und Drive besprochen; Autor wählte eigenen Drive-Upload; chinesische/deutsche Texte und Tabellen | Texte zusammengestellt, Downloadlink unbestätigt |
| J | Normal-/Traumpräsentation | Nutzer lieferte fertige Bild-Screenshots, Videovorschau und deutschen Community-Beitrag | Bild- und öffentliche Präsentationsbelege vorhanden |
| K | Dieser Bericht | Autor verlangte detaillierte GitHub-Dokumentation, zunächst auf Chinesisch, später Bilder einzeln ergänzen | Dokumentationsaufgabe dieses Verzeichnisses |

<a id="4-哪些事情不能混成一个成功"></a>

## 4. Was nicht zu einem einzigen „Erfolg“ vermischt werden darf

| Belegebene | Was sie belegt | Beispiel im Projekt |
| --- | --- | --- |
| Quellcode lesen | Datenstrukturen und Codepfade sind vorhanden | SceneCue Lane, Preview/Restore, Rig |
| Dateiintegrität | Identität erhaltener Inhalte, Archive oder DLLs | Einzeldatei-Hashes des Pakets, ZIP CRC |
| Offline-Mathematik/Simulation | Teilverhalten des geprüften Algorithmus und der Testdaten | Buchflächenzahlen und UV-Rechteckanordnung; Gegenbeispiel früherer Mocks, die nicht vorhandene APIs zuließen |
| Native Node-Ausführung | Tatsächliche Ausführung für bestimmte Frames/Eingaben | Sechs Bücherregalstufen und aktueller Türblatt-Frame |
| Visuelle Nutzerbestätigung | Konkret betrachteter Inhalt erfüllt die Anforderung | Normaler Klassenraum, Traumbild, Türblatt-Layout in Painter |
| Export/nachgelagerte Nutzung | Entsprechende Datei durchlief die reale Ausgabekette und war nutzbar | Historischer 40-Frame-Klassenraumexport; kein Ersatz für neue 120-Assets |
| Installation bei Dritten | Andere Umgebung kann laden und laut Anleitung funktionieren | Für SceneCue aktuell keine solche Bestätigung |

Jede neue Aufzeichnung muss diese Unterschiede bewahren. Allein „Ausführung beendet“ oder ein erzeugter Node belegt nicht, dass die Reparatur in der aktuellen Anzeige-/Exportkette wirkt.

<a id="5-源文件与产物身份"></a>

## 5. Identität von Quelldateien und Ergebnissen

Nachfolgend die Prüfsummen der in dieser Sitzung analysierten Archive zum Abgleich für Personen mit denselben Dateien. Es handelt sich weder um Downloadadressen, Urhebernachweise noch Laufzeitgarantien. Diese großen Dateien wurden hier nicht hochgeladen.

| Datei/Ergebnis | SHA-256 |
| --- | --- |
| SceneCue.7z (bei beiden Uploads identisch) | `43a2f35216989ae53b8748c3d65c6f0b7bd5be1b02ed12e7ce7980e9ae585974` |
| WorldLook.7z | `94612901dd024f1788845fa0215814db8910442b0fb2b6a4c4c8d4974725189f` |
| SceneCue_UE5.6.1_Win64_review.zip | `9da03cd2cb2d8f3c6ff42bd87c61fec772fb66ac64ddef59db2a390ea33884da` |

Houdini-spezifische Flächennummern, alte UV-Bereiche, vollständige Projektpfade und nicht allgemeingültige Installer werden hier nicht als wiederverwendbare Schnittstellen veröffentlicht. Ein anderes Projekt verlangt eine neue Prüfung; gleichnamige Dateien oder alte Hashes dürfen Prüfungen nicht umgehen.

<a id="6-以后继续时保留的规则"></a>

## 6. Regeln für eine spätere Fortsetzung

1. Zuerst bestätigen, welche Aufgabe genau fortgesetzt wird. Weder die zuletzt gescheiterte Tisch-/Stuhlarbeit noch die 120-Bücher wurden automatisch neu gestartet.
2. Neueste einschlägige Erfolgsaufzeichnung prüfen, dann tatsächlich aktives Projekt und Endausgang lesen; neuere Ergebnisse nicht mit einer früher korrekten Quelle überschreiben.
3. Fertige Materialien, UVs, Animation, Papierabstände, Bücherregal und Materialslot-/Gruppenreihenfolge strikt schützen; wegen eines lokalen Problems nicht die ganze Szene neu abwickeln.
4. Eigenständiger Code mit klarer Ausführungsumgebung, einem Ziel und Rücksetzung; der Nutzer braucht vollständig kopierbaren Code ohne alte Shell-Variablen.
5. Native leere Ausgabe separat mit konkretem Node und echtem Fehler melden; ein für den Nutzer sichtbares Modell nicht als nicht vorhanden bezeichnen.
6. UVs über tatsächliche Primitives/lokale Flächenecken vergleichen; Normalen und Tangenten entsprechend der erwarteten Bewegung prüfen und nicht mit UV-Koordinaten verwechseln.
7. Materialgruppen, Flächenmaterialpfade, Painter Texture Sets und UE-Slots getrennt prüfen; nicht nur Cd ändern oder vorhandene Slots alphabetisch sortieren.
8. Bei SceneCue C++, Erzeugungsskripte, Blueprints, Cue, Kurven, Levelinstanzen und Abhängigkeiten getrennt dokumentieren; aus Namen nicht auf enthaltene Bestandteile schließen.
9. Aus Ermutigung des Autors weder Referenzbeziehungen noch Werkzeugreife oder Fehlerstatus stärker darstellen, als die Belege tragen; technische Fehler ebenso wenig in persönliche Fähigkeitsurteile umdeuten.
10. Vom Nutzer ausdrücklich beendete Wege bleiben beendet. Neue Fehlersuche, Plugin-Löschung, Veröffentlichung oder Projektänderung erfordern eine neue ausdrückliche Aufgabe.

<a id="7-当前可选择的后续事项"></a>

## 7. Derzeit wählbare Folgearbeiten

- Bilder, Bildunterschriften und Projektvideolinks einzeln zu dieser chinesischen Rückschau ergänzen.
- Tatsächliche Referenzquellen und Downloadlinks ergänzen und klarstellen, ob Plugin-Implementierung oder finale visuelle Presets geteilt werden.
- Bei einer späteren SceneCue-Demonstration tatsächliche Director-/Cue-Bedienung aufnehmen: Endpunkte erfassen, unterschiedliche Kanalabläufe, Preview/Restore; reale Ergebnisse einzeln dokumentieren.
- Bei anderer UE-Zielversion für diese Umgebung kompilieren und Installation prüfen; Modul-BuildId nicht verfälschen.

Diese Punkte dienen nur der Übergabe und wurden während dieser Dokumentationsarbeit nicht ausgeführt.

