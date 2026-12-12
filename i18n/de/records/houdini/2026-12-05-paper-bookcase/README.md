<!-- language-switch:start -->
<p align="right">
  <a href="../../../../../records/houdini/2026-12-05-paper-bookcase/README.md"><kbd>中文</kbd></a> ·
  <a href="../../../../en/records/houdini/2026-12-05-paper-bookcase/README.md"><kbd>English</kbd></a> ·
  <a href="README.md"><kbd>Deutsch ✓</kbd></a>
</p>
<!-- language-switch:end -->

<a id="2026-12-05墙纸间距与书柜拓扑uv材质修复"></a>

# 2026-12-05: Papierabstände sowie Reparatur von Bücherregal-Topologie, UVs und Materialien

**Ergebnis: Der Patch für die Papierabstände wurde in Houdini in Frame 47 und Frame 1 berechnet. Die Bücherregal-Reparatur bestand in Frame 1 die nativen Prüfungen und wurde in Substance 3D Painter importiert. Drei getrennte Materialsets, klare quadratische UVs und die tatsächlichen Farbfüllungen wurden vom Nutzer akzeptiert.**

Diese Seite dokumentiert Methoden, Lehren aus Fehlschlägen und Abnahmegrenzen. Sie enthält keine lokalen Projektpfade, Projektdateien, Dateiidentitätsmetadaten oder vollständigen Installationsskripte. Es handelt sich um eine lokale Folgearbeit am bestehenden Klassenzimmerprojekt; die ältere vollständig zusammengeführte Basis wird dadurch nicht automatisch durch eine neue Zertifizierung der gesamten Animation ersetzt.

<a id="1-任务与保护范围"></a>

## 1. Aufgaben und geschützter Umfang

Zunächst wurde behandelt, dass die vordere Papierschicht auf den Wandtafeln zu nahe an den darunterliegenden Postern lag und nach der Texturierung flackerte. Anschließend folgten Geometrie, UVs und Materialzuordnung des Bücherregals.

- Papier: Die vordere Schicht etwas von der Tafel nach außen versetzen; Klebeband folgt seinem zugehörigen Papier. Ursprüngliche Anordnung, Krümmung, UVs, Materialien und bestehende Animationsverarbeitung erhalten.
- Bücherregal: Der Nutzer verlangte ausdrücklich Änderungen an Modell und UVs. Bücher und Regalbretter werden zu sauberen geschlossenen Quadern vereinfacht, mit einem eigenen quadratischen UV-Bereich für jede große Fläche.
- Materialien: Regalholz vom Tafelrahmen trennen, Buchseiten von Wandpapieren trennen und Buchdeckel/Buchrücken als eigene Kategorie führen.
- Bereits texturierte Papiere und andere Szenenassets bleiben geschützt. Wegen des Regals weder alle Raum-UVs neu anordnen noch den ursprünglichen statischen UV-Cache und die gesamte Animation ändern.

Nach diesem Erfolg gehören auch die neuen Regal-UVs und -Materialien zum freigegebenen Inhalt; sie dürfen bei Folgearbeiten nicht beliebig umgeordnet werden.

<a id="2-为什么不能直接改上游"></a>

## 2. Warum nicht direkt vorgelagert geändert werden sollte

Die Hauptkette des Klassenzimmers führt zunächst eine lokale Reduktion durch. Danach kopiert `ROOM_UV_ANIM_INPUT` die endgültigen vertex UVs aus einer statischen Referenz; es folgen ursprüngliche Unterteilung, Verformung, Divide, PolyReduce und Materialorganisation.

Diese UV-Zuordnung hängt von Punkt- und Flächenanzahl, Teilenamen, Punktreihenfolge je Fläche und lokalen Vertex-Beziehungen ab. Selbst bei unveränderter Generator-Ausgabeanzahl kann eine frühe Änderung von P spätere Reduktionsentscheidungen beeinflussen. Eine direkte Umstellung des Regalquellmodells von Dreiecken auf Quads verändert die Cache-Zuordnung noch deutlicher.

Ein früher Papier-Versuch führte zu Fehlern entlang der Kette/einem leeren Viewport. Der vollständige Text des frühesten vorgelagerten Fehlers wurde jedoch nicht erfasst. Deshalb wird dies als Risiko dokumentiert und nicht ein Cache-Mismatch als einzig bewiesene Ursache behauptet. Gewählt wurde schließlich: **ursprüngliche Eingaben und Caches erhalten, Daten an der richtigen Stelle ergänzen und tatsächliche Verschiebung oder Geometrieersatz erst am Ende anwenden.**

<a id="3-墙纸间距先计算计划末端应用"></a>

## 3. Papierabstand: zuerst einen Plan berechnen, am Ende anwenden

Die tatsächliche Vorlagenstruktur lautet:

```text
WALL_DISPLAY_GENERATOR
 → WALL_DISPLAY_POSTER_LAYER
 → WALL_FASTENERS_LOW_PREVIEW
 → WALL_DISPLAY_NORMAL → OUT_WALL_DISPLAY
 → BOARD_ATTACH_GENERATOR → OUT_BOARD_ATTACH_TEST → polyreduce9
 → 原房间 UV、细分与动画处理
 → ROOM_UV_ANIM_OUT
```

Methode von `PAPER_GAP_125_V2`:

1. Beim Erzeugen des Klebebands nur die Beziehung zwischen Klebebandnamen und zugehörigen Papiernamen in Detail-Daten speichern, ohne Ray-Test-Oberflächen, Zufallszahlen, Geometrie oder UVs zu ändern. Werden Papiere vor der Klebebanderzeugung verschoben, können sich Treffertests und Erzeugungsanzahlen ändern; das ist zu vermeiden.
2. Überschneidungen der Papierdreiecke in der lokalen XY-Ebene der Vorlage berechnen. Per baryzentrischer Interpolation die Tiefe der Rückseite des vorderen Papiers mit der Vorderseite der darunterliegenden Schicht vergleichen, um den notwendigen freien Abstand zu bestimmen. XY-Anordnung und ursprüngliche Krümmung bleiben erhalten; berechnet wird nur der zusätzliche Versatz nach außen.
3. Die Vorlagenvorderseite ist lokal +Z. Nach der Wandmontage muss der Versatz mithilfe von Wandnormale und Tiefenskalierung umgerechnet werden. Nicht sämtliche Papiere an allen Wänden entlang Welt-Z verschieben oder unter Vernachlässigung der Skalierung einen festen Millimeterwert behaupten.
4. Versatzplan und Klebebandzuordnung zunächst in Detail-Daten speichern. Das tatsächliche P bleibt während der lokalen Reduktion und bis zur ursprünglichen UV-Zuordnungsprüfung unverändert.
5. Den Punktverschiebungsvektor `wp_gap_delta` erst nach abgeschlossener ursprünglicher UV-Prüfung und -Kopie hinzufügen und ausdrücklich als vector markieren, damit ihn das ursprüngliche Transform/Bend als Richtungsattribut weiterführt. Das endgültige vertex `uv` bleibt als texturecoord markiert.
6. Den Versatz erst nach der vorhandenen Materialorganisation in `ROOM_UV_ANIM_OUT` zu P der Zielpunkte addieren und danach temporäre Attribute bereinigen. Die bestehende Trennung der Wandtafelmaterialien bleibt erhalten.

Die Projektvorlage verwendet freien Abstand 0.004, grundlegenden Außenversatz 0.003 und Schichtzuwachs 0.001. Das sind **lokale Vorlageneinheiten** und die Ausgangswerte dieses Falls. Bei tatsächlicher Überlappung oder stärkerer Krümmung erhöht die Berechnung den Versatz; ein fester Versatz nach Schichtnummer ist kein strenger Nachweis für Überschneidungsfreiheit in allen Fällen.

Das native Protokoll bestätigt die Papierbewegung in Frame 47 und Frame 1 sowie 0 außerhalb liegende UV-Eckpunkte in der Hauptausgabe. Die protokollierte Ausgabepunktzahl ist weder die Papieranzahl noch der reparierte Framebereich. Die Logik läuft pro Frame; der Abstand über den gesamten verformten Bereich und das Flackern bei bewegter UE-Kamera müssen gesondert abgenommen werden.

<a id="4-书柜问题的三个层次"></a>

## 4. Drei Ebenen des Regalproblems

<a id="几何"></a>

### Geometrie

Der ursprüngliche Generator erzeugt abgeschrägte Flächen und zerlegt sie anschließend in einer Fächerschleife in Dreiecke. Bücher bestehen aus einem Seitenblock, zwei Deckeln und einem Buchrücken. Danach folgen lokale Reduktion und Triangulierung des gesamten Raums.

Der Nutzer genehmigte hier eine lokale Modellvereinfachung. Die neue Lösung ist daher mehr als eine UV-Korrektur: Jedes Buch und jedes Regalelement wird als geschlossener Quader mit acht Punkten und sechs Flächen erzeugt. Alte Abschrägungen, Einzüge des Seitenblocks und geschichtete Buchdeckel werden vereinfacht; dies darf nicht als verlustfreie Umwandlung der ursprünglichen Topologie in Quads bezeichnet werden.

<a id="uv"></a>

### UVs

Ziel ist eine zusammenhängende, eigenständige quadratische UV-Insel pro großer Fläche, damit sie in Painter leicht auffindbar und bemalbar ist. Es geht nicht nur um ausgeblendete Drahtgitter oder ein globales UV Flatten für das gesamte Klassenzimmer.

<a id="材质"></a>

### Materialien

Eine gemeinsame Materialkategorie gehört nicht zwangsläufig exklusiv zu einem Asset. Die alte Kategorie Paper enthielt Wandpapiere und Buchseiten; Wood enthielt Regal und Tafelrahmen. Deshalb wurden mit einem Texture Set gleichzeitig zwei verschiedene Objekte ausgewählt. Ausgewählte Buchseiten bedeuten nicht, dass Papier-Geometrie tatsächlich auf das Regal gesetzt wurde.

Die endgültige Trennung lautet:

| Materialset | Zweck | Flächen in diesem Lauf |
| --- | --- | ---: |
| `BOOKCASE_Wood` | Regalholz, unabhängig vom Tafelrahmen | 54 |
| `BOOKCASE_Covers` | Buchdeckel und Buchrücken | 204 |
| `BOOKCASE_Pages` | Buchseiten, unabhängig von Wandpapieren | 204 |

<a id="5-书柜-v2-的结构"></a>

## 5. Struktur der Regalversion V2

```text
BOOKCASE_STATIC ───────────── input 0 ┐
BC2_RESTORE_NAMES ─────────── input 1 ┴→ BC_BOX_SOURCE
 → BC_BOX_UV_TYPE
 → BC_BOX_PLACE          （引用原 transform12 参数）
 → BC_BOX_ROOM_XFORM     （引用原 transform6 参数）
 → BC_BOX_DEFORM         （引用原 bend3 参数）
 → BC_BOX_NORMAL         （引用原 normal1 参数）
                            │ input 1
ROOM_UV_ANIM_OUT ────────────┼ input 0 → OUT_ROOM_BOOKCASE_FIXED
BOOKCASE_STATIC ─────────────┘ input 2          ├→ pack1 → 原 Alembic 输出
                                             └→ EXPORT_ROOM_BOOKCASE_FBX
```

<a id="保留原摆放和位姿"></a>

### Ursprüngliche Platzierung und Posen erhalten

Der neue Zweig liest `BOOKCASE_STATIC` und `BC2_RESTORE_NAMES`, ohne den ursprünglichen Generator oder die physikalische Simulation zu ändern.

- Aus ursprünglichem primitive name und vertex UV eine Zuordnung der statischen Positionen herstellen und daraus die Positionen in der ursprünglichen Physikausgabe erhalten.
- Seitenblock, Deckel und Rücken desselben Buches anhand seines Namens zu einem body gruppieren; Regalelemente behalten jeweils ihren eigenen body.
- Statische Positionen per kleinster Quadrate an die Physikpositionen anpassen und Rang, maximalen Fehler sowie Spiegelungen prüfen. Bei fehlender Zuordnung, Degeneration oder fehlgeschlagener Anpassung ausdrücklich stoppen, statt ein Ergebnis zu erzwingen.
- Aus min/max des ursprünglichen statischen Bereichs acht Eckpunkte und sechs Quads erzeugen und danach die angepasste Pose anwenden.
- Winding anhand des Skalarprodukts von Flächennormale und Außenrichtung prüfen; bei Bedarf mit umgekehrter Reihenfolge neu erzeugen. Ein Normal SOP allein darf Probleme der Flächenorientierung nicht verdecken.
- Die beiden Seiten stehender Bücher bzw. Ober-/Unterseite liegender Bücher als Deckel einordnen, den Buchrücken zu Covers hinzufügen und die übrigen drei Flächen Pages zuweisen.

Der neue Zweig referenziert weiterhin die ursprünglichen Transform-/Bend-Parameter des Raums und erzeugt keine Ersatzsimulation. Die neuen Quader laufen nicht erneut durch die alte Raumunterteilung, Triangulierung und Reduktion. Da sich Topologie und Abtastung geändert haben, kann keine punktweise Identität sämtlicher alter verformter Oberflächen versprochen werden.

<a id="一面一格的-uv"></a>

### Eine UV-Zelle pro Fläche

Jedes Materialset verwendet einen eigenen quadratischen 0–1-Rasteratlas; die Platzierung erfolgt über stabile Namenssortierung und Flächenanzahl. Zellen erhalten Ränder, Inseln desselben Materials überlappen sich nicht. **Eine Zelle pro Fläche bedeutet weder, dass alle Flächen in einen gemeinsamen UV-Fleck gedrängt werden, noch, dass jede Fläche den gesamten 0–1-Bereich besitzt.** Verschiedene Texture Sets können denselben UV-Raum konfliktfrei verwenden.

Wood verwendet hier ein 8×8-Raster, Covers und Pages jeweils 15×15. Insgesamt gibt es 68 Bücher und 9 Regalelemente, also 77 bodies und 462 Quads. Diese Lösung zielt auf klare unabhängige quadratische Bereiche, nicht auf einheitliche Texturdichte nach physischer Fläche. Werden nach dem Bemalen Anzahl oder Atlas-Anordnungsregeln geändert, muss die Texturübertragung gesondert behandelt werden.

<a id="6-只替换书柜验证其他内容不变"></a>

## 6. Nur das Regal ersetzen und den Erhalt aller anderen Inhalte prüfen

`OUT_ROOM_BOOKCASE_FIXED` kopiert zuerst das ursprüngliche Endergebnis des Raums, entfernt alte Regalflächen anhand der **exakten Namensmenge** der ursprünglichen Regalquelle und führt dann die neuen Quader zusammen. Keine ganze Kategorie anhand unscharfer paper-/wood-Suche löschen.

Vor und nach dem Austausch wird für Nicht-Regalflächen in relativer Reihenfolge ein Schutzfingerabdruck berechnet. Er umfasst vorhandene name, part, material_name, shop_materialpath, Flächeneckpunktanzahl sowie P und endgültige vertex UVs je Fläche/lokalem Vertex. Bei Abweichung die Ausgabe stoppen.

Dies belegt den Erhalt der geprüften Positionen, UVs und Materialien außerhalb des Regals, nicht die Byte-für-Byte-Identität sämtlicher Attribute, Knoten oder der gesamten Projektdatei. UV-Zuordnung und Prüfung müssen Beziehungen je Fläche/lokalem Vertex verwenden; nicht annehmen, dass alle Bulk-Vertex-Arrays in derselben Reihenfolge wie die Primitive-Iteration vorliegen.

Materialien werden gleichzeitig über Primitive-Materialnamen, tatsächliche Shaderpfade und Gruppen gesetzt, nicht lediglich durch geändertes Viewport-Cd. Der Export muss an der reparierten endgültigen Ausgabe hängen; ein alter Vorschau- oder FBX-Knoten darf nicht allein aufgrund seines Namens als repariert gelten.

<a id="7-失败教训空输出与三角面必须分开报错"></a>

## 7. Lehre aus dem Fehlschlag: leere Ausgabe und Dreiecke getrennt melden

Regal V1 baute den gesamten Zweig in Manual auf und erzwang nur den Cook des letzten Knotens. Die Abnahme fasste „überhaupt keine Flächen“ und „Nicht-Quads vorhanden“ zusammen und meldete einheitlich:

```text
Bookcase must contain only four-sided faces
```

Diese Fehlermeldung beweist nicht, dass Dreiecke erzeugt wurden. Beim Fehlschlag wurde kein Histogramm der Flächeneckpunktanzahl gesichert; das Skript stoppte und rollte zurück.

Anschließende temporäre native Tests bestätigten:

| Stufe | Punkte | Flächen | Histogramm der Vertices pro Fläche |
| --- | ---: | ---: | --- |
| Nativer Box-Knoten | 8 | 6 | `{4: 6}` |
| Einzelne Python-Fläche | 4 | 1 | `{4: 1}`, Python-Ausführung ebenfalls bestätigt |
| Beide Transforms, Bend und Normal | 4 | 1 | Auf jeder Stufe `{4: 1}` |

Die Tests verwendeten AutoUpdate und sequenzielle Cooks pro Knoten ohne Fehler/Warnungen. Danach wurden temporäre Knoten gelöscht, Modus und Flags wiederhergestellt und keine Datei gespeichert. Das belegt die Funktionsfähigkeit dieses lokalen SOP-Ablaufs, nicht die Reparatur einer alten Verunreinigung der Geometry-Object-Definition.

V2 verwendet die im Test erfolgreiche Ausführungsreihenfolge:

1. Den isolierten Zweig in Manual aufbauen, Anzeigeflags neuer Knoten deaktivieren und ursprüngliches Anzeigeziel wiederherstellen.
2. Auf AutoUpdate umschalten und Source, UV-Kennzeichnung, Transform, Transform, Bend und Normal nacheinander berechnen.
3. Bei jedem Schritt tatsächliche Flächenzahlen und Histogramme der Vertices pro Fläche ausgeben; leere Ausgabe, native Fehler und Nicht-Quads getrennt prüfen.
4. Erst nach bestandenen Prüfungen aller Stufen den finalen Ersatz anschließen, das Projekt unter neuem Namen speichern und das Ergebnis anzeigen.

Die neue Diagnose meldet `EMPTY OUTPUT at 节点` und `NON-QUAD OUTPUT at 节点: 直方图` getrennt, statt beides in einer Meldung zu vermischen. Das tatsächliche Regal bestand danach alle sechs Stufen. Es wurden nicht sämtliche Variablen durch unabhängige A/B-Tests isoliert; daher darf weder behauptet werden, dass Manual grundsätzlich nicht berechnen könne, noch, dass dies die einzige zugrunde liegende Ursache sei.

<a id="8-实际验收与边界"></a>

## 8. Tatsächliche Abnahme und Grenzen

Alle sechs Regalstufen in Houdini-Frame 1 zeigten:

```text
BC_BOX_SOURCE      faces=462  vertices_per_face={4: 462}
BC_BOX_UV_TYPE     faces=462  vertices_per_face={4: 462}
BC_BOX_PLACE       faces=462  vertices_per_face={4: 462}
BC_BOX_ROOM_XFORM  faces=462  vertices_per_face={4: 462}
BC_BOX_DEFORM      faces=462  vertices_per_face={4: 462}
BC_BOX_NORMAL      faces=462  vertices_per_face={4: 462}
BOOKCASE_BOXES_V2: all other room positions, UVs and materials unchanged.
```

Quadratische UVs, 0–1-Bereich und die Prüfung auf drei Materialien bestanden. Das Projekt wurde erfolgreich unter neuem Namen gespeichert, und der Papierabstandspatch lief weiter. Die Protokollformatierung wurde bereinigt; Werte und Bedeutung bleiben erhalten.

Der jüngste Painter-Screenshot zeigt:

- `BOOKCASE_Covers`, `BOOKCASE_Pages` und `BOOKCASE_Wood` sind gleichzeitig als drei Texture Sets vorhanden.
- Bei Auswahl von Wood zeigt die 2D-Ansicht getrennte quadratische UV-Inseln; verschiedene Bereiche des dreidimensionalen Regals und der Bücher lassen sich unabhängig mit Farbe füllen.
- Der Nutzer akzeptierte das aktuelle Ergebnis ausdrücklich. Damit liegt ein Nachweis für Painter-Import und nutzbares Bemalen vor, nicht nur ein Installationsprotokoll.

Die Reparaturlogik läuft in jedem Frame, nicht nur in Frame 1. **Die aktuelle native Regalabnahme und praktische Painter-Abnahme beziehen sich auf den statischen Frame 1.** Vollständiger Animationsbereich, kompletter Export, neuer UE-Import, Materialien und Flackern bei Kamerabewegung müssen gesondert geprüft werden. Ein erfolgreicher Export einer älteren Version ersetzt diese Abnahme nicht.

UE oder Painter können intern Dreiecke rendern; dadurch sollten zusammenhängende quadratische UV-Inseln nicht in voneinander getrennte Dreiecksfragmente zerfallen. Eine Quad-Quelle in Houdini bedeutet nicht, dass eine Engine intern niemals trianguliert.

<a id="9-后续工作规则"></a>

## 9. Regeln für Folgearbeiten

1. Zuerst vollständigen Pfad des aktiven Projekts und tatsächliche Verbindungen prüfen. Mit den jüngsten freigegebenen lokalen Ergebnissen fortfahren, nicht anhand eines alten Dateinamens zurücksetzen.
2. Papier- und neue Regal-UVs/-Materialien bleiben geschützt. Für andere Aufgaben weder den ganzen Raum neu abwickeln noch die Simulation neu aufbauen oder diese beiden Assets umordnen.
3. Beim Kopieren von Knoten automatische Verbindung mit ursprünglichen Mehrfacheingängen deaktivieren, damit Kopien nicht unbeabsichtigt in einen alten Merge gelangen. Vor dem Schreiben von Werten in Parameterreferenz-Kopien sicherstellen, dass die Referenz nicht die ursprüngliche Steuerung verändert.
4. SOP und ROP unterscheiden; nur für Ziel-SOPs Geometrie berechnen und prüfen. Beim Rollback Verbindungen in umgekehrter Reihenfolge wiederherstellen und Knoten vor dem Löschen aus der Nachverfolgungsliste entfernen.
5. Shell-Code muss eigenständig, vollständig und kopierbar sein, ohne Variablen früherer Läufe oder lange Base64-Daten. Erfolgreiches Speichern, Geometrieprüfung, tatsächliche Painter-Nutzung sowie UE- und vollständige Animationsabnahme getrennt melden.
6. Den Patch nicht erneut über ein bereits erfolgreiches Projekt installieren. Zuerst aktuelle Endausgabe, Versionsmarkierungen und Materialslots prüfen und danach den nächsten genehmigten Umfang eingrenzen.

