<!-- language-switch:start -->
<p align="right">
  <a href="../../../../../records/houdini/2026-12-10-new-props-uv/README.md"><kbd>中文</kbd></a> ·
  <a href="../../../../en/records/houdini/2026-12-10-new-props-uv/README.md"><kbd>English</kbd></a> ·
  <a href="README.md"><kbd>Deutsch ✓</kbd></a>
</p>
<!-- language-switch:end -->

<a id="120hip-新增道具-uv-分离与补展范围变更及待验证方案"></a>

# UV-Trennung und ergänzende Abwicklung neuer Requisiten in 120.hip: geänderter Umfang und noch zu prüfender Ansatz

- Zusammengestellt am: 2026-12-12.
- Die Arbeiten fanden in den jüngsten Sitzungen statt; das genaue Datum jedes Versuchs wird weder erschlossen noch erfunden.
- Projekt: `120.hip`, Houdini FX 21.0.440 / Python 3.11.
- Status: **Die drei Quellzweige und das Exportnetzwerk wurden ausgelesen, Ansatz und ausgelieferter Code wurden überarbeitet; die neueste lokale Abnahme ist weiterhin nicht abgeschlossen.**

> Zusammen mit dem Hauptrückblick vom selben Tag lesen: [Spätere leere Ausgaben in 120 und Umfang des Arbeitsstopps](../../project/2026-12-12-classroom-dream-retrospective/03-imported-books-and-materials.md) hält auch die spätere Rückmeldung fest, dass die drei ausdrücklich festgelegten Zweige weiterhin nicht erfolgreich waren. Diese Seite ergänzt die früheren Ansätze und API-Iterationen. „Erneute Prüfung ausstehend“ darf nicht suggerieren, dass die Arbeit automatisch weiterläuft; die Gesamtaufgabe bleibt unvollständig und wird nicht neu gestartet.

<a id="用户改动后的任务范围"></a>

## Aufgabenbereich nach der Änderung durch den Nutzer

Der Nutzer beendete die weitere Bearbeitung der alten Tisch- und Stuhl-UVs und verlangte ausdrücklich, Tische, Stühle und alle anderen Objekte im bestehenden Zustand zu belassen. Nur die neu hinzugefügten book L, post und book L1 sollten ergänzte, getrennte und vergrößerte UVs erhalten, damit ihre Materialien in Substance 3D Painter (SP) getrennt erstellt werden können.

Diese Arbeit erlaubt eine neue Abwicklung der drei hinzugefügten Requisiten. Sie erlaubt jedoch nicht, deshalb den alten Atlas der Tische, Stühle oder des gesamten Klassenzimmers neu zu packen. Ihr Ziel unterscheidet sich von der früheren Aufgabe, die ursprünglichen SP-UVs der Tische und Stühle wiederherzustellen, und muss getrennt dokumentiert werden.

Die Auslieferung folgte weiterhin der bereits erklärten Anforderung des Nutzers: Code bereitstellen, der direkt in die Houdini Python Shell kopiert und ausgeführt werden kann. Ein Download-Link oder Dateiauswahldialog darf nicht als Erfüllung dieser Anforderung gelten; diesmal wurde eine einzeilige Form mit `exec(...)` geliefert. Einige Fortsetzungsskripte benötigen Funktionen und Daten, die in derselben Shell erhalten geblieben sind. Diese Voraussetzung muss genannt werden; der Code darf nicht als vollständig eigenständiger Installer dargestellt werden.

<a id="从工程读取的实际支线"></a>

## Tatsächlich aus dem Projekt ausgelesene Zweige

Nach dem Entpacken des hochgeladenen mehrteiligen Archivs lag `120.hip` vor; die Knotenstruktur der HIP-Datei wurde ausgelesen. Die drei tatsächlichen Namen und ihre Hauptpfade lauten:

| Bezeichnung des Nutzers | Ursprünglicher File SOP und Hauptpfad | Eingang in `merge1` |
|---|---|---:|
| book L | `booookl → transform12 → merge8 → copytopoints9 → BOOK2` | Eingang 5 |
| post | `post → transform13 → merge11 → copytopoints10 → MAT_BOOK4 → BOOK3` | Eingang 6 |
| book L1 | `booookl1 → transform14 → merge12 → copytopoints11 → MAT_BOOK5 → BOOK4` | Eingang 7 |

`booookl` und `booookl1` verweisen auf `SM_BookStack_07.FBX`; `post` verweist auf `SM_PostItContainer_03.FBX`. Das hochgeladene Archiv enthält nur die HIP-Datei; die File SOPs verweisen weiterhin auf externe Assets auf dem Rechner des Nutzers. Das Auslesen der HIP-Verbindungen bedeutet nicht, dass diese FBXs in der Analyseumgebung erfolgreich gecookt wurden; dort ist auch keine native Houdini-Laufzeit vorhanden.

Die bereits eingerichtete Bewegung ist weiterhin im Netzwerk vorhanden:

- Die Zielpunkte von `copytopoints9` kommen von `BOOKSTACK_FOLLOW_DESK`, der bestehenden Bindung, durch die der Bücherstapel im Tischfach dem Tisch folgt.
- Die Zielpunkte von `copytopoints11` kommen von `BOOK_DESKTOP_RANDOM`, der früheren zufälligen Platzierung der Bücherstapel auf der Tischplatte.
- Nach der Zusammenführung mit den anderen Objekten durchlaufen die drei Zweige weiterhin die gemeinsame abschließende Polygonreduktion und `clean1 → pack3 → rop_alembic1`.

Die neue UV-Arbeit darf diese Zielpunkte nicht erneut zufällig verteilen und die bestehende Kette für das starre Folgen nicht ersetzen.

<a id="texture-set-与-uv-重叠是两个问题"></a>

## Texture Sets und UV-Überlappungen sind zwei verschiedene Probleme

Bestätigt wurde, dass die Zweige `post` und `book L1` über `MAT_BOOK4` und `MAT_BOOK5` auf denselben Materialpfad `/mat/MAT_BOOK_OPEN` überschrieben werden. Die Enden aller drei Zweige verwenden weiterhin denselben Flächengruppennamen `MAT_BOOK1`. Allerdings besitzt `booookl → BOOK2` keinen entsprechenden Material-Override-Knoten, und die Quell-FBX wurde nicht mitgeliefert. Allein anhand der HIP-Struktur lässt sich daher nicht beweisen, dass die tatsächlichen Materialpfade auf jeder Fläche aller drei Zweige gleich sind.

Derzeit lässt sich bestätigen, dass die für diese Aufgabe verlangten drei unabhängigen Kategorien noch nicht eingerichtet sind. Gemeinsame Materialien und gleichnamige Face Sets sind mögliche Ursachen für die Zusammenfassung, die geprüft werden müssen; die konkreten FBX-Materialien und Mitglieder der exportierten Face Sets müssen weiterhin lokal geprüft werden. Das bloße Verschieben von UV-Inseln erzeugt nicht automatisch drei separat bemalbare Materialsätze. Eine noch nicht praktisch geprüfte Vermutung über Materialien darf nicht als alleinige Grundursache dokumentiert werden.

Der Ansatz behandelt deshalb beide Punkte:

1. Den drei neuen Objektkategorien die getrennten Materialslots `SP_BOOK_L`, `SP_POST` und `SP_BOOK_L1` zuweisen.
2. Die UV-Inseln innerhalb jeder Kategorie abwickeln und anordnen, Stapelung deaktivieren und jeweils einen eigenen 0–1-Bereich verwenden.

Dass verschiedene Texture Sets jeweils 0–1 verwenden, ist normal. Die UVs der drei Materialien müssen nicht zwangsweise zu einem großen Atlas verbunden werden. Die Trennung der Materialien und mögliche Überlappungen innerhalb von Inseln oder zwischen ihnen sind getrennt zu prüfen.

<a id="第一版尝试及停止原因"></a>

## Erster Versuch und Grund des Stopps

Die erste Fassung sollte die vorhandenen UV-Nähte der importierten FBX beibehalten und nur den statischen Prototyp vor dem Kopieren mit UV Layout neu anordnen. Das neu angeordnete Ergebnis wurde in einem temporären Vertex-Attribut mitgeführt, während das ursprüngliche `uv` weiterhin an der bisherigen Reduktion teilnahm. Erst an der finalen Ausgabe sollten neue UVs, Materialien und Gruppen auf die neuen Objekte geschrieben werden.

Damit sollte verhindert werden, dass geänderte vorgelagerte UV-Nähte die Verteilung der gemeinsamen QEM-Reduktion verändern. Ein temporäres float3 vor Copy to Points muss außerdem ausdrücklich als `texturecoord` gekennzeichnet sein; andernfalls kann ein gewöhnliches Vektor-Attribut mit der Drehung der Kopien transformiert werden, wodurch die Bewegung die UVs verfälscht.

Die erste Fassung stoppte auf dem Rechner des Nutzers bei der Prüfung auf UV-Flächen mit Fläche null am Prototyp; das Reparaturergebnis wurde nicht angeschlossen. Die Prüffunktion verwendete für beliebige Polygone eine Fächertriangulierung vom ersten Eckpunkt aus. Ein Ergebnis mit Fläche null hat zwei mögliche Erklärungen:

- Die sichtbare 3D-Fläche besitzt eine Fläche, ihre UVs sind aber tatsächlich zu einer Linie oder einem Punkt kollabiert und müssen abgewickelt werden.
- Ein n-gon enthält kollineare Eckpunkte. Die Fächeraufteilung erzeugt dann ein Dreieck, das auch in 3D die Fläche null hat; daraus lässt sich nicht schließen, dass die gesamte importierte UV-Fläche tatsächlich kollabiert ist.

Dieser Fehler darf daher nicht als „Beweis, dass alle importierten UVs kaputt sind“ bezeichnet werden. Die Prüfung auf Fläche null darf auch nicht einfach entfernt werden, um die Installation fortzusetzen. Bei konkaven oder nicht planaren n-gons ist eine gewöhnliche Fächeraufteilung ebenfalls kein Ersatz für eine tatsächliche Triangulierung.

Ein weiteres erkanntes strukturelles Risiko: Wenn Auto Seam / Flatten neue Nähte erzeugt, die Reduktion zum Schutz der alten Geometrie die temporären UVs aber ignoriert, kann das ursprüngliche QEM weiterhin über diese neuen Nähte hinweg interpolieren. Eine gültige Anordnung am Quellprototyp garantiert keine gültigen neuen UVs nach der abschließenden Reduktion. Dies ist eine bei der Entwurfsprüfung erkannte Grenze, kein Abnahmebefund eines tatsächlich beschädigten Endbildes auf dem Rechner des Nutzers.

<a id="后版改为在最终减面之后补展"></a>

## Die spätere Fassung wickelt nach der abschließenden Reduktion ab

Die spätere Fassung ändert keine alten Reduktionsparameter mehr und führt keine neuen UV-Nähte in das gemeinsame QEM ein:

1. Die Frames 1, 40 und 240 des ursprünglichen `clean1` als eingefrorene Referenzstände auslesen.
2. Identitätsmarkierungen der Requisiten nur an den drei neuen Eingängen von `merge1` schreiben.
3. Die aktuelle Ausgabe neu berechnen und vollständige Geometrie, Attribute und ursprüngliche UVs mit den Referenzständen vergleichen, um zu bestätigen, dass die Markierungen das ursprüngliche Ergebnis nicht verändert haben.
4. Für diese drei Frames identische finale Topologie verlangen; andernfalls stoppen, statt eine Bindung anhand alter Indizes zu erzwingen.
5. Aus Frame 1 nach der abschließenden Reduktion eine statische Referenz erstellen, die Identität jeder ursprünglichen Flächenecke erhalten und die drei neuen Requisitenkategorien getrennt auswählen.
6. Jede Kategorie mit Auto Seam → UV Flatten → UV Layout abwickeln; Ziel sind getrennte 0–1-Bereiche ohne Inselstapelung, mit 8 Pixeln Padding bei Search Resolution 4096 und Freiraum an den Rändern.
7. Beim Zurückschreiben der Referenz-UVs auf die ursprüngliche animierte Ausgabe „Referenzflächennummer / lokale Ecke → aktuelle Flächenecke“ zuordnen; gleiche globale Vertex-Speicherindizes nicht stillschweigend voraussetzen.
8. Abschließend nur UVs, Materialpfade und Materialgruppen dieser drei Objektkategorien ändern und danach die nicht betroffene Geometrie, alten UVs, alten Materialien und Gruppen erneut prüfen.
9. Erst nach bestandenen Prüfungen an `pack3` anschließen und OBJ + MTL für SP ausgeben.

Die Knotenparameter müssen für die tatsächliche Version geprüft werden. Die Einheit von `padding` in UV Layout sind Pixel der Search Resolution; nur den Wert zu ändern und eine andere Auflösung beizubehalten reicht nicht. 4096 wird anhand der Menübeschriftung gewählt, ohne ein internes `resN`-Token zu erraten. Einige Parameter wie `existinguvs` und `outputgroups` sind Zustände von Oberflächenordnern und keine Aktivierungsschalter.

Die spätere Fassung packt die einzelnen Kopien in den Atlas ihrer jeweiligen Kategorie. Das unterscheidet sich von der ersten Fassung, in der Kopien derselben Kategorie die Prototyp-UVs teilen. Dadurch lassen sie sich leichter getrennt bemalen; je mehr Kopien eine Kategorie enthält, desto geringer ist aber die Texeldichte pro Kopie. Nicht jede Kopie erhält eine eigene unabhängige 4K-Textur. Diese Abwägung darf im Archiv nicht vermischt werden.

Stabile Topologie ist eine Voraussetzung dieser Fassung. Der Vergleich von drei Frames ist ein vorgesehener Prüfpunkt, keine abgeschlossene vollständige Prüfung aller Frames. Der Rückschreibknoten enthält außerdem Laufzeitprüfungen für Topologie und Identität, damit nach Modelländerungen oder bei unterschiedlicher Topologie zwischen Frames nicht weiter falsch geschrieben wird.

<a id="本方案中的本机失败与-api-修订"></a>

## Lokale Fehler und API-Überarbeitungen dieses Ansatzes

Die spätere Fassung berechnete lokal die Referenzstände der Frames 1, 40 und 240 und stieß dann bei den Schutzprüfungen auf: `hou.Attrib` besitzt kein `typeInfo()`. Der Prüfcode hatte eine nicht existierende HOM-API aufgerufen. Dies darf weder dem Modell des Nutzers zugeschrieben noch als Nichtreagieren von Houdini erklärt werden. Der Fehlerpfad stellte die Verkabelung dieses Versuchs wieder her und entfernte die dabei neu erstellten Knoten.

Nach Abgleich mit der offiziellen HOM-Dokumentation wurde die Attributtypbeschreibung auf `qualifier()` umgestellt und eine kleine Vorprüfung mit Dreiecksgeometrie ergänzt, die das Lesen von String-, Integer-, Float- und globalen Attributen abdeckt. `numericDataType()` wird nur für numerische Attribute verwendet; dieselbe Unterstützung darf für String-Attribute nicht vorausgesetzt werden.

Um die Wartezeit für die erneute Berechnung der drei teuren Referenzframes zu verkürzen, versuchte der Fortsetzungscode, die bereits eingefrorene Referenzgeometrie aus dem Traceback der vorherigen Ausnahme zurückzugewinnen:

- Nur das anfängliche Auslesen der drei Referenzframes wird wiederverwendet.
- Die nachfolgend markierte Ausgabe und die finale Ausgabe werden weiterhin neu abgerufen und streng verglichen.
- Wird keine eingefrorene Referenz gefunden, wird sie regulär erneut ausgelesen.
- Positionen, Animation und alte UVs der Referenz werden nicht zurückgeschrieben; keine Schutzbedingungen werden übersprungen.

Die API-Überarbeitung und der Vorprüfcode wurden ausgeliefert. **Die derzeit sichtbaren Belege enthalten danach kein lokales `SUCCESS`, keine erfolgreiche OBJ-Ausgabe und keine bestätigte SP-Einfuhr.** „Die Überarbeitung wurde kompiliert / bereitgestellt“ darf nicht als „Die lokale Reparatur hat bestanden“ dokumentiert werden.

<a id="已完成的离线工具验证"></a>

## Abgeschlossene Offline-Prüfung der Werkzeuge

Ein NumPy-Prüfer für Überlappungen von UV-Dreiecken wurde geschrieben:

- Räumliche Buckets und Bounding Boxes filtern Kandidaten.
- Ein strenger Separating-Axis-Test mit den Normalen der sechs Kanten zweier Dreiecke erkennt Überlappungen mit positiver Fläche.
- Nur gemeinsam genutzte Kanten oder Eckpunkte sind erlaubt; deckungsgleiche Dreiecke, Einschluss und kleine Überschneidungen werden erkannt.
- Nicht endliche Zahlenwerte oder degenerierte UV-Dreiecke führen zu Fehlern.

Die synthetischen Tests bestanden; die Offline-Prüfung von 9800 nicht überlappenden Dreiecken dauerte ungefähr 0.52 Sekunden. Die Prüfung verwendet eine UV-Abstandstoleranz; wesentlich kleinere Berührungen werden als numerischer Kontakt behandelt. Dies validiert den Algorithmus, beweist aber keine erfolgreiche Abwicklung der drei tatsächlichen Assets. Gewöhnliche konkave Polygone dürfen diesem Prüfer nicht ohne tatsächliche Triangulierung übergeben werden.

<a id="当前状态"></a>

## Aktueller Stand

| Punkt | Status |
|---|---|
| Entpacken von `120.hip`, Auslesen der drei Quellzweige und der gemeinsamen Reduktionskette | Strukturprüfung abgeschlossen |
| Drei Texture Sets und Ziel der UV-Trennung | Geklärt und in den Ansatz aufgenommen |
| Reine Layout-Fassung auf den Quellprototypen | Lokal bei der Prüfung auf Fläche null gestoppt und zurückgerollt |
| Abwicklung nach der Reduktion | Geschrieben und ausgeliefert; native Schutzprüfung wegen falschem API-Aufruf gestoppt |
| Überarbeitungen für `qualifier()`, API-Vorprüfung und Wiederverwendung eingefrorener Referenzen | Ausgeliefert; lokale Wiederholungsprüfung ausstehend |
| Synthetische Tests des UV-Überlappungsalgorithmus | Offline bestanden |
| Finale Schutzprüfungen für Modelle / alte UVs / Materialien der drei Zweige | Keine vollständigen Erfolgsbelege sichtbar |
| Tatsächliche OBJ- und MTL-Ausgabe sowie Anzeige von drei Sets in SP | Keine Erfolgsbelege sichtbar |

Das Skript ist so entworfen, dass es die HIP-Datei nicht automatisch speichert und den bestehenden Alembic-Export nicht ausführt. OBJ-Dateinamen, Texture-Set-Hinweise und `SUCCESS`-Strings im Erfolgszweig sind nur Code, keine Protokolle, die erzeugte Dateien oder eine bestandene SP-Abnahme belegen.

Der zuvor ausdrücklich vom Nutzer bestätigte Erfolg war die starre Bindung des Bücherstapels im Tischfach an den Tisch, nicht diese Runde der UV-Trennung. Die beiden Einträge sollten aufeinander verweisen, dürfen aber keinen gemeinsamen Erfolgsstatus erhalten.

<a id="归档证据索引"></a>

## Index der archivierten Belege

Für die spätere Aufbereitung werden nur Text und kurze Quelldateinamen aufgeführt; Modellbinärdateien, vollständige Bindungstabellen für Flächenecken und persönliche Datenträgerpfade werden nicht veröffentlicht.

- `graph.json`, `index.json`: Ergebnisse des Auslesens der Knoten- und Verbindungsstruktur von `120.hip`.
- `install_props_uv.py` / `repair_new_props_120.py`: anfänglicher Layout-Ansatz auf den Quellprototypen; der aktuelle lokale Quellcode wurde auf `qualifier()` umgestellt. Dadurch darf der frühere lokale Fehler durch die falsche API nicht aus der Historie verschwinden.
- `continue_after_reduce.py`: Ansatz zur Auswahl der drei neuen Objektkategorien nach der Reduktion, Abwicklung, Rückschreiben nach Flächenecken und Schutzprüfung.
- `continue_api_fix.py`: API-Vorprüfung, überarbeitetes Attributlesen und Wiederverwendung eingefrorener Referenzstände.
- `CONTINUE_AFTER_REDUCE_ONE_LINE.txt`, `CONTINUE_API_FIX_ONE_LINE.txt`: kopierbare Fortsetzungsfassungen für dieselbe Python Shell.
- `uv_overlap.py`: NumPy-Überlappungsprüfer und synthetische Tests.
- Dokumentationsauszüge zu `Attrib.txt`, `Geometry.txt`, `uvautoseam`, `uvflatten` und `uvlayout`: Grundlage für den Abgleich von APIs und Knotenparametern.

Das Abschlusskriterium bleibt, dass alle Schutzprüfungen lokal bestehen und in SP die richtigen drei Texture Sets mit brauchbaren UVs erscheinen. Der Vorgang kann derzeit nicht als abgeschlossen archiviert werden.
