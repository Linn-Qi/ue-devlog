<!-- language-switch:start -->
<p align="right">
  <a href="../en/Substance_Painter_AI_Codec.md"><kbd>English</kbd></a> ·
  <a href="Substance_Painter_AI_Codec.md"><kbd>Deutsch ✓</kbd></a> ·
  <a href="../../Substance_Painter_AI_Codec.md"><kbd>中文</kbd></a>
</p>
<!-- language-switch:end -->

<a id="substance-painter-ai-codec"></a>

# Codegestützter Painter-Materialworkflow

<a id="2026-11-26--旧石灰灰泥与-painter-python-工作流"></a>

## 2026-11-26 · Gealterter Kalkputz und der Painter-Python-Workflow

Ziel war realistischer alter Putz für Wände, Decke und Balken des Klassenraums. Die Referenz zeigte hellgraue bis gebrochen weiße Reste einer Deckschicht, einen wärmeren grauen freiliegenden Untergrund, längliche Kellenstriche und feine Sandporen, die vor allem aus der Nähe sichtbar werden. Dieser Fall wurde mit Substance 3D Painter 12.2.0 unter Windows bearbeitet. Der getestete Textursatz erschien in der Oberfläche als `ROOM_Ceili...` mit einer Auflösung von 2048 × 2048.

<a id="从参考图到填充层"></a>

## Von Referenzbildern zur Füllebene

1. Der KI zwei Bilder geben: eine Materialreferenz und einen Painter-Screenshot mit Textursatz, Ebenen und Viewport. Zielfläche, gewünschte Größenwirkung und realistisches Erscheinungsbild beschreiben.
2. Die erste Version erzeugte mit externem Python kachelbare Base-Color-, Roughness- und 16-Bit-Height-Maps. Bittiefe und Kachelränder der 4096 × 4096 PNGs wurden extern erzeugt und geprüft. Diese Prüfung betraf ausschließlich die Texturerzeugung.
3. Um Terminal, Installation von Abhängigkeiten und manuelles Kopieren zu vermeiden, wurde der Code mit der Standardbibliothek für das direkte Einfügen in Painters Python-Konsole neu geschrieben. Die tatsächlich verwendete Konsolenversion nutzte 2048. Es war eine eigenständige Neufassung; die 4K-Prüfungen der externen Version gelten nicht automatisch für sie.
4. Den Zieltextursatz auswählen und Base Color, Roughness sowie Height prüfen. Das Skript importiert die PNGs als Texture-Ressourcen in das aktuelle Projekt, erstellt `Weathered Lime Plaster` oben im Ebenenstapel, bindet die Kanäle und verwendet triplanare Projektion. Falls Metallic vorhanden ist, den Putz als nichtmetallisch einstellen.
5. Zuerst in der Base-Color-Ansicht den Anteil des freiliegenden Untergrunds und den Projektionsmaßstab prüfen, dann das Relief mit Seitenlicht in der Materialansicht beurteilen. Vor weiteren Schritten den aktiven Textursatz und Ebenennamen kontrollieren, um doppelte Füllebenen zu vermeiden.

<a id="故障记录"></a>

## Fehlerprotokoll

| Symptom | Ursache und Behandlung |
| --- | --- |
| `This method can't be called from a ScopedModification`, Stack verweist auf `set_selected_nodes` | Die Ebenenauswahl lag innerhalb eines Blocks für gebündelte Änderungen. Ebenen- und Kanaleinstellungen waren bereits bis zum letzten Schritt ausgeführt; die Materialebene war nachweislich vorhanden. `ls.set_selected_nodes([layer])` künftig außerhalb von `with ls.ScopedModification(...)` ausführen. Eine vorhandene Ebene manuell oder außerhalb des Blocks auswählen. |
| Flecken waren im Viewport sichtbar, aber Speichern und Speichern unter schlugen fehl | Das Protokoll meldete zunächst, dass `ResourceImage` das Bild `.../Temp/painter_lime_plaster_.../LimePlaster_Roughness.png` nicht laden konnte; anschließend ließ sich eine leere Oberfläche nicht serialisieren. Später wurde auch ein Height-Lesefehler beobachtet. Beim Verlassen von `TemporaryDirectory` wurden die Quelldateien gelöscht, die Painter beim Speichern noch benötigte. |
| Das Wiederherstellungsskript fand `make_lime_plaster` nicht | Die alte Funktion fehlte im aktuellen Konsolennamensraum. Wiederherstellungscode muss alle Importe, Funktionen und einen Einstiegspunkt enthalten, damit er in unterschiedlichen Ausführungskontexten der Konsole funktioniert. |
| Die Wiederherstellung meldete `NameError: name 'struct' is not defined` | Bei mehrzeiligem `exec` in der Konsole erhielten verschachtelte Funktionen die obersten Importe nicht aus dem erwarteten Gültigkeitsbereich. Die erfolgreiche Version verschob `struct`, `zlib` und `Path` in die Einstiegsfunktion und verwendete `exec(code, {})` für einen einheitlichen globalen Namensraum. |

<a id="保存失败时的恢复顺序"></a>

## Reihenfolge der Wiederherstellung bei Speicherfehlern

1. Im Schließen-Dialog auf Abbrechen klicken und das aktuelle Projekt offen lassen. Log öffnen, den ersten `ResourceImage`-Fehler vor dem Speicherfehler suchen und Dateinamen sowie vollständigen Pfad notieren.
2. Möglichst die ursprüngliche PNG unter dem im Protokoll genannten **ursprünglichen Pfad** wiederherstellen. Wenn Erzeugungsdaten vorliegen, ursprünglichen Generator, Auflösung, seed und wear übernehmen. Die Konsolenversion dieses Falls verwendete 2048, seed 41 und wear 0.48. Externe und Konsolenversion unterscheiden sich im Algorithmus.
3. Wenn die Originalbilder nicht sofort wiederherstellbar sind, nur für fehlende Dateien gültige PNGs im ursprünglichen Verzeichnis schreiben. Hier wurden 2048²-Platzhalter verwendet: RGB mit 8 Bit für Base Color, Graustufen mit 8 Bit für Roughness und Graustufen mit 16 Bit für Height. Vorhandene Dateien blieben erhalten. Roughness lag bei etwa 0.82, Height bei Mittelgrau. Bestehende Ebenen und Ressourcenbindungen erhalten und anschließend unter einem neuen `.spp` speichern.
4. Das **bestätigte Ergebnis** war, dass der Nutzer das Projekt nach Wiederherstellung der Platzhalter-PNGs speichern konnte. Die Putzdetails dieser Platzhalterkanäle mussten weiterhin rekonstruiert werden. Als Nächstes die endgültigen PNGs in einem dauerhaften Verzeichnis erzeugen, die vorhandene Füllebene neu zuweisen, speichern und eine Kopie zur Kanal- und Logprüfung erneut öffnen.

Erzeugte Dateien künftig in einem dauerhaft beschreibbaren Projekt-Ressourcenverzeichnis ablegen. Quelldateien behalten und mit der gespeicherten Kopie Schließen, erneutes Öffnen und erneutes Speichern prüfen. Ein sichtbares Muster im Viewport ist nur der erste Schritt; zur vollständigen Prüfung müssen alle drei Kanäle lesbar bleiben und das Projekt muss sich speichern und wieder öffnen lassen.

<a id="材质为什么会显得像橡皮泥"></a>

## Warum das Material wie Knetmasse wirkte

Eine frühe Version steuerte Height über die gesamte Maske des freiliegenden Untergrunds; dadurch wirkte der weiße Balken im Licht aufgebläht. Die meisten Flecken der Referenz sollten über Base Color dargestellt werden. Flache freiliegende Stellen können geringe Rauheitsunterschiede haben; Höhe sollte vor allem dünne Abblätterungskanten, feine Kratzer und Sandporen beschreiben.

In Painter zunächst die **Deckkraft des Height-Kanals** von `Weathered Lime Plaster` auf 0% setzen und denselben weißen Balken betrachten; danach ab etwa 10% schrittweise erhöhen. Bleiben Wölbungen bestehen, Height und Normal der darunterliegenden V07-Ebenen einzeln prüfen. Ist die Silhouette bereits flach und hart, während die Farbe noch an Tarnmuster erinnert, Grau-Weiß-Übergänge, Fleckenformen und Kratzrichtung anpassen. In Designer könnten großflächige Freilegung, Kellenstriche und mikroskopische Poren getrennt gesteuert und anschließend ausgerichtete PBR-Kanäle an Painter zur Projektion übergeben werden. Diese Arbeitsteilung ist ein Vorschlag für die nächste Runde; in diesem Fall erfolgte keine Umsetzung in Designer.

<a id="交给下一个-ai-的协作约定"></a>

## Vereinbarungen für die Zusammenarbeit mit der nächsten KI

- Standardmäßig eigenständigen Code liefern, der direkt in die SP-Python-Konsole eingefügt werden kann. Importe in Funktionen platzieren, Einstiegspunkt und Parameter klar angeben und Abhängigkeiten von früheren Skriptaufrufen, externen Terminals oder Drittanbieterpaketen vermeiden.
- Die Bedienperson wählt in Windows Painter den Textursatz, führt das Skript aus, speichert das Projekt und stellt Logs bereit. Die KI schlägt anhand der tatsächlichen Fehlerzeile eine minimale Korrektur vor und erläutert, welche Dateien, Ressourcen und Ebenen entstehen. Skriptgenerierungsprüfung, Ausführung in Painter und Speicherprüfung getrennt dokumentieren.
- Nach einem Fehler zuerst feststellen, welcher Schritt erreicht wurde. Bei fehlgeschlagener Auswahl die vorhandene Füllebene prüfen. Bei Speicherfehlern die Ressourcenfehler vor der Serialisierung verfolgen. Den Generator nicht standardmäßig erneut ausführen.
- Materialreferenz, aktuellen Viewport und Logs gemeinsam zeigen. Hilfreiche Rückmeldungen sind etwa „der weiße Balken wirkt im Seitenlicht gepolstert“, „Base Color ist normal und ohne Height verschwindet die Wölbung“ oder „Speichern unter meldet weiterhin einen Lesefehler der Roughness-PNG“.
- Die Repository-Protokolle verwenden allgemeine Pfade und angezeigte Textursatznamen. Bei der tatsächlichen Wiederherstellung gilt der aktuelle Painter-Logpfad.

[Adobe Painter: API für Füllebenen und Projektion](https://experienceleague.adobe.com/en/docs/substance-3d-dev/painter-python/api/substancepainter-package/layerstack-module/layers-and-effects/fill)
