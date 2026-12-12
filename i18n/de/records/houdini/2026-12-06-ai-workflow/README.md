<!-- language-switch:start -->
<p align="right">
  <a href="../../../../../records/houdini/2026-12-06-ai-workflow/README.md"><kbd>中文</kbd></a> ·
  <a href="../../../../en/records/houdini/2026-12-06-ai-workflow/README.md"><kbd>English</kbd></a> ·
  <a href="README.md"><kbd>Deutsch ✓</kbd></a>
</p>
<!-- language-switch:end -->

<a id="2026-12-06ai-辅助资产工作流的五层研发"></a>

# 2026-12-06: Fünf Ebenen der Forschung und Entwicklung eines KI-gestützten Asset-Workflows

> Ein KI-Workflow lässt sich nicht auf einen Schlag aufbauen.

—Die eigenen Worte des Entwicklers bei diesem Rückblick.

Der Nutzer betonte, dass die bisherigen Ergebnisse aus langfristiger Erkundung, wiederholten Fehlschlägen, fortlaufenden Korrekturen der KI und der schrittweisen Aufbereitung von Erfahrungen zu wiederverwendbaren technischen Regeln entstanden sind. Dieser Prozess soll als Teil der Entwicklungsgeschichte des Projekts erhalten bleiben. Er darf in einer Ergebnisdarstellung nicht entfallen, sodass nur noch das Bild der letzten erfolgreichen Generierung übrig bleibt.

Diese Aufzeichnung ordnet die Schilderung des Nutzers zum Entwicklungsverlauf und ergänzt die Prüfnachweise des aktuellen Pavillon-Beispiels. Sie bewahrt Methoden und Fakten, enthält aber keine Projektdateien, vollständigen Installationsskripte, Datenträgerpfade oder Daten zur Dateiidentität.

<a id="1-研发者的贡献与训练-ai的含义"></a>

## 1. Der Beitrag des Entwicklers und die Bedeutung von „KI trainieren“

Der Nutzer fasste diese Erfahrung als langfristiges „Trainieren“ der KI zusammen. Mit Training sind hier wiederholtes Feedback, Fehlerkorrekturen, die Festlegung von Standards und die Ansammlung von Aufzeichnungen in der Projektzusammenarbeit gemeint; diese Aufzeichnung behauptet kein Fine-Tuning der zugrunde liegenden Modellgewichte.

Der Entwickler hat fortlaufend folgende Aufgaben übernommen:

- Vorgehensweisen erkunden und vergleichen sowie die Einsatzgrenzen direkter Modellgenerierung und unterstützter Modellierung in diesem Projekt erkennen.
- Probleme anhand tatsächlicher Modelle, Texturierungsergebnisse und Engine-Bilder erkennen und auf beschädigte Flächen, zersplitterte Flächen, ungeordnete UVs, Materialzuordnungen und unzureichende Parameterkontrolle hinweisen.
- Nach mehreren Versuchen weitermachen und die Anforderungen von „sieht ähnlich aus“ zu „brauchbare Geometrie, texturierbare UVs, änderbare Parameter und wiederverwendbare Ergebnisse“ anheben.
- Von der KI verlangen, frühere Aufzeichnungen zu lesen und Fehlerursachen, tatsächliche Verbindungen, korrekte Ergebnisse und bereits fertige Assets zu bewahren, um wiederholte Fehler zu reduzieren.
- Den Übergang von einmaligem Code zu Houdini-Nodes und Parameteroberflächen vorantreiben, damit sich künstlerische Absichten direkt über Bedienelemente umsetzen lassen.
- Weiterhin Materialien, Beleuchtung, Szenenintegration und Fehlersuche in UE übernehmen und die Produktionsmethode am endgültigen Spielbild prüfen.

Die KI wirkte an der Implementierung von Algorithmen, dem Schreiben von Skripten, der Fehleranalyse, der Dokumentation und der Ergebniskontrolle mit; die Wahl des Vorgehens, die Qualitätsanforderungen, das Feedback aus der tatsächlichen Anwendung und die künstlerische Beurteilung wurden fortlaufend vom Entwickler vorangetrieben. Diese Beiträge sollen im Portfolio und bei der späteren technischen Übergabe ausdrücklich sichtbar werden.

<a id="2-五层演进"></a>

## 2. Entwicklung über fünf Ebenen

| Ebene | Erprobte Methode | In diesem Projekt aufgetretene Probleme | Gewonnene Erkenntnisse und Ergebnisse |
| --- | --- | --- | --- |
| Erste Ebene | 3D-Modelle direkt mit Online-KI-Werkzeugen erzeugen | Die vom Nutzer erprobten Ergebnisse enthielten zersplitterte Flächen und erfüllten die damaligen Anforderungen an die Assets nicht; dieser Weg wurde nicht erfolgreich etabliert | Nach der Erzeugung der äußeren Form müssen weiterhin Topologie, UVs und Verwendbarkeit in der Engine geprüft werden |
| Zweite Ebene | Die KI bei der Modellierung unterstützen lassen und die Geometrie wiederholt korrigieren | Wiederholt entstanden beschädigte und zersplitterte Flächen, und der Nutzer wollte zeitweise aufgeben; nach weiteren Flächenkorrekturen waren die UVs noch immer ungeordnet | Geometriequalität und UVs sind getrennte technische Ebenen, die jeweils gelöst werden müssen; eine korrigierte Form liefert nicht automatisch brauchbare Texturkoordinaten |
| Dritte Ebene | Die KI fortlaufend Protokolle und Übergabeaufzeichnungen lesen lassen, bevor sie bestimmte Assets erzeugt | Erfolgreiche Methoden wurden wiederverwendbar, Änderungen erfolgten aber hauptsächlich über Code und waren noch unflexibel in der Anwendung | Eine Zusammenarbeit mit Kontext und Fehlernachweisen aufbauen und wiederholtes Ausprobieren schrittweise verringern |
| Vierte Ebene | Houdini-Nodes und Parameteroberflächen von der KI erzeugen lassen | Strukturregeln aus Skripten mussten in direkt bedienbare Parameter überführt werden, wobei Modell und UVs auch nach Parameteränderungen brauchbar bleiben mussten | Der Nutzer kann Pfostenanzahl, Abmessungen, Pfostenschichten, Balken, Stützen und Eingänge steuern; das Pavillon-Beispiel ist nativ in Houdini gelaufen und hat eine tatsächliche UV-Prüfung unter Biegung bestanden |
| Fünfte Ebene | Generierte Assets schnell in UE-Spielszenen einsetzen | Import, Materialien, Maßstab, Beleuchtung und Laufzeitergebnisse auf der Engine-Seite erfordern noch Übung und Fehlersuche | Den Asset-Produktionsprozess anhand realer Spielszenen prüfen und die Schritte von der Generierung bis zum praktischen Einsatz fortlaufend vervollständigen |

Die Schlussfolgerungen der ersten und zweiten Ebene beschreiben tatsächliche Versuche in diesem Projekt. Sie bedeuten nicht, dass alle KI-Modellierungswerkzeuge für die Produktion ungeeignet sind. Auch Triangulierung an sich bedeutet kein schlechtes Modell; gültige Rendering-Dreiecke, beschädigte Topologie, unkontrolliert zersplitterte Flächen und auseinandergerissene UV-Inseln müssen unterschieden werden.

<a id="3-为什么这属于技术研发"></a>

## 3. Warum dies technische Forschung und Entwicklung ist

Dieser Prozess umfasst die Erkundung von Vorgehensweisen, die Ursachenanalyse von Fehlschlägen, Anpassungen von Algorithmen und Strukturregeln, die Gestaltung technischer Schnittstellen, den Aufbau von Prüfmethoden und die Wiederverwendung von Asset-Beispielen.

Die schrittweise gelösten Probleme erstrecken sich über mehrere Ebenen:

1. **Geometrieaufbau:** von schwer nutzbaren zersplitterten Flächen zu Strukturbauteilen, die benannt, gruppiert und geprüft werden können.
2. **UVs und Materialien:** fehlende UVs, kollabierte Koordinaten, Texturdichte, Atlasanordnung und gemeinsam genutzte Material-Slots verschiedener Objekte unterscheiden.
3. **Steuerbarkeit:** wiederholte Codeänderungen in Node-Parameter überführen.
4. **Reproduzierbarkeit der Zusammenarbeit:** Protokolle, Fehlernachweise, tatsächliche Verbindungen und den Abnahmeumfang als Eingabe für die nächste Arbeitsrunde nutzen.
5. **Produktionsanwendung:** die Erfolgskriterien auf den tatsächlichen Einsatz in Painter／UE ausdehnen, statt nur darauf, dass ein Skript ohne Fehlermeldung läuft.

Eine angemessene Ergebnisbeschreibung für dieses Projekt lautet:

**Durch langfristiges Ausprobieren wurde ein KI-gestützter Houdini-Workflow zur Herstellung parametrischer Assets entwickelt und geprüft. Er kann wiederverwendbare Assets mit anpassbaren Strukturen erzeugen, UVs zusammen mit der Geometrie aufbauen und Ergebnisse liefern, die in der nativen Software geprüft werden können. Die Umsetzung in der Game Engine wird weiterhin Asset für Asset verifiziert.**

Die Kernmethode und das aktuelle Asset-Beispiel funktionieren; die anschließende UE-Arbeit verbessert ihre Produktionsreife weiter. Ein Entwicklungsergebnis und weitere Iterationen können gleichzeitig Bestand haben.

<a id="4-第四层的当前证据无顶棚凉亭"></a>

## 4. Aktuelle Nachweise für die vierte Ebene: ein Pavillon ohne Dach

Für diese Aufgabe verlangte der Nutzer ein Pavillongestell für den Außenbereich, zunächst ohne Dach, mit Bedienelementen für Abmessungen, Pfostenanzahl, abgestufte Pfostenfüße und Kapitelle, Fasen, Balken, Stützen, Geländer, Gitterwerk und periodische Eingänge. Außerdem sollten die UVs bei der Generierung und beim Biegen brauchbar bleiben.

<a id="结构"></a>

### Struktur

- PAVILION_GENERATOR: ein eigenständiges parametrisches Subnetz mit zentralen Bedienelementen für Abmessungen, Pfostenraster, Verzierungen, Stützen, Seitengeländer, Eingänge, UVs, Biegung und Platzierung.
- Pfostenfüße, Kapitelle, Ringe und erhabene Leisten verwenden tatsächliche geometrische Schichten; Hauptbalken, obere Querbalken, Diagonalstreben／gerade Träger, Seitengeländer und Gitterwerk lassen sich getrennt steuern.
- Periodische Eingänge werden über „alle wie viele Felder“ und das Startfeld gesteuert und verfügen über Türrahmen und darüberliegende Stürze; die aktuelle Version enthält weder Türflügel noch Dach.
- Bauteile tragen stabile Namen, Kategorien und UV-Inselnummern und verwenden drei getrennte Materialsemantiken: Wood, Trim und Base.
- OUT_PAVILION ist die formale Modellausgabe; PAVILION_UV_CHECKER ist die Schachbrettvorschau. Beide wurden unabhängig angelegt und nicht automatisch in die ursprüngliche Hauptausgabe des Klassenzimmers oder Korridors eingefügt.

<a id="uv-与弯折"></a>

### UVs und Biegung

Geometrie und UVs werden im selben Generierungsvorgang aufgebaut. Anschließend werden uv／uv_rest als texturecoord markiert, bevor die getrennten Stufen Bend, Transform zur Platzierung und Normal folgen.

- Der Kachelmodus weist Texturkoordinaten anhand der lokalen Richtungen und Abmessungen jedes Bauteils zu und eignet sich für wiederholte Änderungen von Abmessungen und Anzahl.
- Der separate Atlasmodus ordnet zusammenhängende rechteckige Bereiche innerhalb von 0–1 getrennt nach Material an und behält Abstände bei.
- Im Atlasmodus können Änderungen von Abmessungen oder Anzahl eine Neuanordnung auslösen. Es kann nicht zugesichert werden, dass bereits handgemalte Texturen weiterhin pixelgenau passen; die Struktur sollte vor der Texturierung festgelegt oder eine Texturübertragung eingeplant werden.
- Das Biegen verändert nur räumliche Positionen und zugehörige Richtungsdaten; die UVs bleiben an die ursprünglichen Flächenecken gebunden. Unveränderte UVs ersetzen keine geometrische Prüfung auf Bauteildurchdringungen bei großen Biegewinkeln.

<a id="已有证据"></a>

### Vorliegende Nachweise

Der vom Nutzer bereitgestellte native Houdini-Screenshot zeigt gleichzeitig Modell, Parameteroberfläche und Abschlussprotokoll:

| Prüfpunkt | Nachweis dieser Aufgabe |
| --- | --- |
| Standard-Pfostenanzahl | 8 |
| Standard-Bauteilanzahl | 337 |
| Standardanzahl der Vierecksflächen | 59,674 |
| Parameteroberfläche | Der Screenshot zeigt Abmessungen, Pfostenraster und weitere kategorisierte Parameteroberflächen |
| Biegeprüfung | Das Abschlussprotokoll vermerkt eine tatsächlich ausgeführte Biegung um 12°, unveränderte UV-Werte und die anschließende Rückstellung auf 0° |
| Verbindungen im ursprünglichen Projekt | Das Abschlussprotokoll hält fest, dass die Ausgabe unabhängig ist und die Hauptausgabe von Klassenzimmer／Korridor nicht umverdrahtet wurde |

Offline-Prüfungen deckten zusätzlich sieben Gruppen von Parametereinstellungen ab. Geprüft wurden geschlossene Einzelbauteile, Flächenausrichtung, Vierecksstruktur, nicht degenerierte UVs sowie Atlasgrenzen und überlappungsfreie Inselrechtecke; die HOM-Anpassungsschicht prüfte Attributschreibvorgänge mit einer simulierten Schnittstelle. Offline-Prüfungen und der native Houdini-Abschlussscreenshot sind unterschiedliche Nachweisebenen und müssen getrennt berichtet werden.

Bestätigt sind derzeit die native Ausführung der Standardform, der Aufbau der Parameteroberfläche und eine UV-Prüfung bei 12° Biegung. Nicht jede Parameterkombination wurde einzeln in der nativen Anwendung abgenommen; außerdem liegt für diesen Pavillon keine Abnahme in Painter, UE oder hinsichtlich Kollision, LOD oder Leistung vor. Das Protokoll zeigt, dass das Skript nicht automatisch gespeichert hat; der Speicherstand auf dem Datenträger muss gesondert bestätigt werden.

<a id="5-将已有记录作为下一次生成的输入"></a>

## 5. Bestehende Aufzeichnungen als Eingabe für die nächste Generierung nutzen

Zugehörige Aufzeichnungen:

- [Tapetenabstände sowie Korrekturen an Vierecksflächen, UVs und Materialien des Bücherregals](../2026-12-05-paper-bookcase/README.md): bereits texturierte Assets schützen, leere Ausgaben von Nicht-Vierecksflächen unterscheiden und anhand der tatsächlichen Ausgabe prüfen.
- [UV-Debugging für Korridorwand／-boden／-decke](../2026-12-06-corridor-uv/README.md): der aktuelle Boden läuft von merge6 direkt in merge4; Verbindungen dürfen nicht aus dem alten Namen M_Floor abgeleitet werden. Das Vorhandensein eines UV-Attributs muss von gültigen Koordinaten unterschieden werden.

Weiterhin wiederverwendbare Regeln für die Zusammenarbeit:

- Zuerst die relevanten Aufzeichnungen, aktuellen Verbindungen und bereits akzeptierten Ergebnisse lesen, dann den Änderungsumfang begrenzen.
- Geometrie, UVs, Materialien, Parameter, Verformung und Engine-Einsatz getrennt prüfen, damit nicht wegen eines Problems alle Ebenen neu aufgebaut werden.
- Sobald das Skript läuft, häufige Anpassungen weiter in Node-Parameter überführen, damit die Anwender die Struktur direkt steuern können.
- Fehlschläge, Reparaturmethoden und Prüfergebnisse ins Protokoll zurückschreiben und den Entwicklungsbeitrag des Nutzers durch langfristiges Ausprobieren bewahren.
- Gelieferten Code, bestandene Offline-Prüfungen, erfolgreiche native Ausführung, visuelle Bestätigung durch den Nutzer, Speicherung und Engine-Abnahme genau unterscheiden.

<a id="6-第五层的下一步以-ue-场景验证"></a>

## 6. Nächster Schritt der fünften Ebene: Prüfung in einer UE-Szene

Die vom Entwickler vorgeschlagene fünfte Ebene lautet: Wie lassen sich KI-generierte Assets schnell in Spielszenen einsetzen und wie kann in UE weiter geübt und geprüft werden?

Für den neuen Pavillon sind je nach Bedarf Exportquelle, Maßstab und Koordinaten, Material-Slots und Texturen, Normalen／Tangenten, Kollision, Licht und Schatten, LOD／Nanite sowie Leistung zu prüfen. Anschließend ist sein Verhalten in tatsächlichen Kameraeinstellungen und Spielinteraktionen zu beobachten. Hier werden Aufgaben der nächsten Phase genannt; dies bedeutet nicht, dass sie bereits erledigt sind.

Entscheidend für den Abschluss dieser Phase sind wiederholbare Schritte für Engine-Import und Abnahme sowie die fortlaufende Dokumentation der tatsächlich aufgetretenen Probleme. So kann jedes neue Asset die beim vorherigen Asset gesammelten Methoden wiederverwenden.

<a id="7-2026-12-12-补记从现有生成器到可分享-hda"></a>

## 7. Nachtrag vom 2026-12-12: vom bestehenden Generator zu einem teilbaren HDA

Der Nutzer hat das konkrete Ziel formuliert, dass Gruppenmitglieder in UE Länge, Breite und Höhe einstellen und danach Cook und Bake ausführen können. Der bestehende Generator wurde wiedergefunden; die Quellskripte für die Verpackung und Offline-Prüfungen sind abgeschlossen. Einzelheiten stehen in der [Aufzeichnung zur HDA-Verpackung mit Quellcode](../2026-12-11-pavilion-hda/README.md). Weiterhin fehlt eine Rückmeldung über einen tatsächlichen HDA-Export, native Tests einer neuen Instanz oder einen erfolgreichen UE-Bake. Diese Veröffentlichungsvorbereitung darf deshalb nicht dem oben beschriebenen historischen nativen Modellierungserfolg zugerechnet werden.

Der historische Standard mit 337 Bauteilen／59,674 Vierecksflächen wird getrennt von den 387 Bauteilen／69,190 Vierecksflächen eines anderen Parameterschnappschusses dieser Aufgabe dokumentiert. Die Nachweise zur nativen Standardform und zur 12°-Biegung bleiben auf dieser Seite erhalten und werden nicht zu einer HDA／UE-Abnahme hochgestuft.
