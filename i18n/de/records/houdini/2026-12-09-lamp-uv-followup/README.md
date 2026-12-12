<!-- language-switch:start -->
<p align="right">
  <a href="../../../../../records/houdini/2026-12-09-lamp-uv-followup/README.md"><kbd>中文</kbd></a> ·
  <a href="../../../../en/records/houdini/2026-12-09-lamp-uv-followup/README.md"><kbd>English</kbd></a> ·
  <a href="README.md"><kbd>Deutsch ✓</kbd></a>
</p>
<!-- language-switch:end -->

<a id="教室灯-uv-与位置调整后续审计补记"></a>

# UVs und Positionsänderungen der Klassenzimmerlampen: ergänzende Prüfnotizen

Zusammengestellt am 2026-12-12. Diese Seite ergänzt bisher nicht archivierte Unterlagen zur Prüfung der Lampen-UVs. **Sie ersetzt weder den Bericht über den begrenzten Erfolg vom 6. Dezember noch behauptet sie, die spätere Regression sei behoben.**

<a id="旧成功与后续回归应分开"></a>

## Früheren Erfolg und spätere Regression getrennt betrachten

Der [Bericht vom 6. Dezember](../2026-12-06-classroom-lights-uv/README.md) bestätigt für den damaligen Frame 1 den Anschluss der neuen UV-Referenz V2, 0 außerhalb liegende finale UV-Eckpunkte und den Erhalt der Papierabstände. Danach änderte der Nutzer erneut die vorgelagerte Lampenposition und meldete ein weiteres UV-Problem sowie geänderte UE-Materialslot-Indizes. Letzteres bleibt eine eigenständige offene Aufgabe.

Die vom Nutzer angegebenen ursprünglichen 18 UE-Slot-Indizes bleiben anhand der [ursprünglichen Materialslot-Liste](../../../../../records/houdini/2026-12-06-classroom-lights-uv/material_slots.json) geschützt. UE-Slots nicht aus der Aufzählungsreihenfolge neuer Gruppen ableiten und eine identische Menge von Materialnamen nicht mit identischen Importindizes gleichsetzen.

<a id="补充审计的实际数据"></a>

## Tatsächliche Daten der ergänzenden Prüfung

Die vorhandene Prüfzusammenfassung betrifft die in Frame **240** erfassten Eingaben:

| Daten | Aktuelle Eingabe | Ursprüngliche Referenz |
| --- | ---: | ---: |
| Punkte | 18,889 | 14,813 |
| Flächen | 24,145 | 20,444 |
| Flächeneckpunkte | 88,033 | 72,679 |
| Lampenflächen | 3,820 | 737 |

Zusätzlich wurden 618 weitere Deckenflächen außerhalb der Lampen identifiziert; für 19,263 andere Eingabeflächen wurden geordnete Topologie und Kennzeichnungen geprüft. Der Prüfplan erhält den bestehenden Positionsversatz des Bücherregals von ungefähr 0.04, statt die freigegebene Regalposition wegen der Lampen-UVs zurückzusetzen.

Dies sind erfasste Eingaben und Offline-Zuordnungsdaten. Sie dürfen weder als Anzahl des final unterteilten, reduzierten oder exportierten Meshes ausgegeben werden noch als Nachweis für eine bestandene native Endausgabe in Frame 240 dienen.

<a id="准备的处理方案和已做检查"></a>

## Vorbereiteter Ansatz und durchgeführte Prüfungen

Vorbereitet wurden Skripte zum lokalen Schreiben der Lampen-UVs und zum Ersetzen der Endausgabe. Geplant war, nur die Lampen zu bearbeiten und Geometrie, UVs, Materialien sowie Gruppenreihenfolge aller anderen Objekte zu schützen. Die Offline-Zusammenfassung verzeichnet 2,519 UV-Charts für die Lampen; separate Rasterprüfungen auf Überschneidungen bei 2048 Pixeln ergaben sowohl für Gehäuse als auch für Röhren 0.

Mock-HOM-Schreibtests decken die tatsächlich erfassten Lampengeometriedaten, den Schutz anderer Objekte und die Ablehnung absichtlich eingebrachter Änderungen an deren Positionen, UVs, Materialien und Gruppenreihenfolge ab. Das sind Offline-Algorithmus- und Schutzprüfungen. Auch eine Rasterprüfung auf Überlappungen beweist nicht, dass kontinuierliche Geometrie bei beliebiger Genauigkeit überschneidungsfrei ist.

Die aktuelle Umgebung besitzt kein natives Houdini. Das tatsächliche Klonen der Verformungskette, der finale Cook, die Prüfung der gesamten Animation, der reguläre Export und die UE-Abnahme sind noch nicht abgeschlossen. Vorbereitete Skripte oder der Status `prepared_pending_native_Houdini` dürfen nicht als erfolgreiche Reparatur dokumentiert werden.

<a id="已发现的归档兼容性问题"></a>

## Festgestelltes Kompatibilitätsproblem im Archiv

Das archivierte `audit_export_shell.py` enthält weiterhin einen Aufruf von `hou.Attrib.typeInfo()`. Spätere Dokumentationsprüfungen und eine native Fehlermeldung zeigen, dass dies nicht als verfügbare HOM-API behandelt werden darf. Für dieses Prüfskript gibt es keinen nativen Erfolgsnachweis; es sollte nicht unverändert erneut eingefügt und ausgeführt werden.

Attributmetadaten je nach tatsächlichem Zweck mit geprüften Methoden wie `dataType()`, `size()`, `qualifier()` und `options()` lesen. Beim Setzen der UV-Texturecoord-Semantik einen bestätigten VEX-/HOM-Weg verwenden. UV-, Material- oder Topologieschutz nicht entfernen, um einen API-Fehler zu umgehen.

Diese Aufzeichnung korrigiert die Nutzungshinweise und erhält das historische Skript. Sie behauptet nicht, dass das alte Skript bei dieser Archivierung umgeschrieben oder eine native Regressionsprüfung abgeschlossen wurde.

