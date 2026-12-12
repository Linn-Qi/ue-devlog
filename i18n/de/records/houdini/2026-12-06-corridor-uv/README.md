<!-- language-switch:start -->
<p align="right">
  <a href="../../../../../records/houdini/2026-12-06-corridor-uv/README.md"><kbd>中文</kbd></a> ·
  <a href="../../../../en/records/houdini/2026-12-06-corridor-uv/README.md"><kbd>English</kbd></a> ·
  <a href="README.md"><kbd>Deutsch ✓</kbd></a>
</p>
<!-- language-switch:end -->

<a id="2026-12-06走廊墙地顶无棋盘格的-uv-debug"></a>

# 2026-12-06: UV-Debugging für Flurwände, Boden und Decke ohne Schachbrettmuster

**Status: Nach Ausführung des auf die tatsächlichen Eingänge angepassten Patches meldete der Nutzer vorläufig: „Es sieht so aus, als wäre es gelungen.“** Die Screenshots zur Eingangsidentifikation und die Fehlermeldung sind bestätigt. Das vollständige Erfolgsprotokoll des finalen Patches, die Anzahl reparierter Flächen je Kategorie und eine unabhängige Exportprüfung liegen noch nicht vor. Dies wird als vorläufiger Erfolg im Viewport dokumentiert, nicht als Abnahme in Painter, UE oder für die gesamte Animation.

Diese Aufzeichnung enthält nur die technische Methode, Knotenpositionen, Lehren aus Fehlschlägen und Prüfgrenzen. Sie enthält keine Projektdateien, Datenträgerpfade, Dateiidentitätsdaten oder vollständigen Installationsskripte. Aktuelle Aufgabe sind die Flur-UVs; der Nutzer hat die Verformungsarbeit pausiert. Bereits freigegebene Papierabstände und Bücherregal-UVs/-Materialien bleiben gemäß [Bericht vom 5. Dezember](../2026-12-05-paper-bookcase/README.md) geschützt.

<a id="1-现象与判断"></a>

## 1. Symptome und Einschätzung

Die Präsentationstafel im Flur zeigt ein Schachbrettmuster, während Wände, Boden und Decke größtenteils einfarbig erscheinen. Das zeigt, dass zumindest ein Teil der Geometrie die Schachbretttextur anzeigen kann. Daraus darf nicht unmittelbar geschlossen werden, dass die Texturdatei überhaupt nicht geladen wurde.

Vorrangig behandelt wurde ein Merge, bei dem einige Zweige gültige UVs besitzen und andere keine nutzbaren Koordinaten haben. Das zusammengeführte Ergebnis kann weiterhin ein uv-Attribut besitzen, obwohl die UVs einzelner Flächen Standardwerte enthalten oder auf einen Punkt/eine Linie kollabiert sind. Solche Flächen können kein vollständiges Schachbrettmuster abtasten und wirken deshalb einfarbig.

Dies ist eine Arbeitseinschätzung aus Symptomen und Patch-Ergebnis. Es gab keine isolierten A/B-Tests aller Einflussgrößen; sie darf daher nicht als einzig unabhängig bewiesene Ursache dargestellt werden. Group-Einschränkungen, Materialüberschreibungen und Viewport-Zustand sollten ebenfalls getrennt geprüft werden. In dieser Arbeit wurde zusätzlich eine unabhängige Schachbrettvorschau mit leerem Group-Feld angelegt.

**Korrektur: UV Quick Shade kann durchaus UVs erzeugen.** Laut [offizieller SideFX-Dokumentation](https://www.sidefx.com/docs/houdini/nodes/sop/uvquickshade.html) verwendet der Knoten orthografische Projektion, wenn die Eingabe keine UVs besitzt. Er sollte aber nicht als verlässliche Reparatur vorhandener, degenerierter UVs pro Fläche angesehen werden. Auch das Standardprojektionsverhalten von Projection Axis/Texture Scale ist kein erneutes Unwrap bestehender UVs.

<a id="2-关键失败沿用旧地面入口"></a>

## 2. Entscheidender Fehlschlag: den alten Bodeneingang verwenden

Ein frühes Skript suchte anhand eines älteren Projekts nach dem Bodenzweig M_Floor und stoppte vor jeder Änderung:

```text
尚未找到建筑分支：['Floor']；尚未修改。
```

Der Screenshot des Nutzers zeigte diese tatsächliche Eingangsreihenfolge des aktuellen merge4:

```text
polyreduce2
merge6
M_Wall
fuse1
OUT_CONDUIT_GUIDES
polyreduce9
transform17
WIRE_COMBINED_OUT
UP1
```

Der aktuelle Boden gelangt **direkt von merge6 in merge4**, ohne den alten Materialzweig M_Floor zu durchlaufen. Der Name eines Materialknotens oder eine Quelle aus alten Aufzeichnungen ersetzt keine aktuellen Verbindungen.

Die finale Überarbeitung ordnete die aktuellen Eingangsnamen einzeln zu und ermittelte den echten inputIndex, statt alte Slotnummern als dauerhafte Regel zu behandeln. Zusätzlich wurde geprüft, dass merge6 positive X-/Z-Ausdehnungen und eine nahezu null große Y-Ausdehnung hat, passend zum hier erwarteten horizontalen Boden. Bei fehlgeschlagener Vorprüfung werden weder Reparaturknoten erstellt noch Verbindungen geändert.

<a id="3-实际加在哪里五个节点"></a>

## 3. Tatsächliche Einbauposition: fünf Knoten

Geändert werden die drei architektonischen Eingangsleitungen von merge4 innerhalb von geo1 des Objekts out_R sowie ein neuer Vorschauzweig:

```text
M_Wall ──→ CR_UV_Walls ──────┐
merge6 ──→ CR_UV_Floor ──────┼──→ merge4 ──→ CORRIDOR_UV_CHECKER
UP1    ──→ CR_UV_Ceiling ────┘
其他原输入 ──────────────────┘

CORRIDOR_UV_CTRL.tile_size
  └──→ 三个修复节点的平铺尺寸
```

| Neuer Knoten | Aufgabe |
| --- | --- |
| CR_UV_Walls | Repariert fehlende/degenerierte UVs im Eingang M_Wall |
| CR_UV_Floor | Repariert UVs im Bodeneingang merge6 |
| CR_UV_Ceiling | Repariert fehlende/degenerierte UVs im Eingang UP1 |
| CORRIDOR_UV_CTRL | Liefert ein gemeinsames tile_size, anfangs 1.0 Szeneneinheit; kleinere Werte erzeugen dichtere Schachbrettmuster auf reparierten Flächen |
| CORRIDOR_UV_CHECKER | Liest das Ergebnis von merge4 und zeigt uvgrid_grey.pic; Group bleibt leer, als unabhängige Viewport-Vorschau |

UP1 bezeichnet die Identität eines Eingangszweigs. Aus dem Namen allein lässt sich nicht schließen, dass er nur Deckenplatten enthält. In der älteren Struktur konnte er auch Balken und Leuchten enthalten. Der Algorithmus projiziert darin nur Flächen mit physischer Fläche, aber fehlenden/degenerierten UVs; gültige UV-Flächen bleiben erhalten.

Ursprüngliche Zweige wie polyreduce9 mit den Papieren behalten ihre Verbindungen. Die gesamte Szene wurde nicht erneut abgewickelt. Die Reparaturknoten schreiben kein P und erstellen oder löschen keine Modellpunkte oder -flächen; die Modellform verändert sich durch diesen Eingriff daher nicht sichtbar. Geändert werden Texturkoordinaten an Flächeneckpunkten.

Prüfposition: out_R → geo1 öffnen, merge4 suchen und die drei Eingangsleitungen nach oben zu CR_UV_* verfolgen. Vertex uv an Ein- und Ausgang der Reparaturknoten vergleichen oder in UV View ansehen.

<a id="4-修复算法"></a>

## 4. Reparaturalgorithmus

Die drei Knoten verwenden Detail Attribute Wrangles auf Kopien ihrer jeweiligen ursprünglichen Geometrie:

1. Vorrangig vorhandene vertex uv lesen. Fehlen sie, ein Attribut mit drei Komponenten anlegen und zuerst Koordinaten aus point uv kopieren, falls vorhanden. Vor der Installation wird geprüft, dass vorhandene uv ein dreikomponentiges Gleitkommaattribut sind; inkompatible Typen werden nicht stillschweigend überschrieben.
2. Für jedes Primitive mit mindestens drei Flächeneckpunkten ursprüngliche Positionen und UVs lesen und den Normalen-Flächenvektor sowie die absolute Fläche seines UV-Dreiecksfächers berechnen.
3. Flächen mit degenerierter physischer Fläche überspringen. Bei deutlich von null verschiedener UV-Fläche ursprüngliche UVs erhalten; nur fehlende, kollabierte oder unter dem Schwellwert liegende sehr kleine Koordinaten behandeln.
4. Anhand der Hauptachse der Flächennormale YZ-, XZ- oder XY-Projektion wählen und die Ausrichtung entsprechend dem Vorzeichen anpassen. Wände, horizontaler Boden und Decke verwenden jeweils geeignete Projektionsrichtungen.
5. Ursprüngliche Positionen durch tile_size teilen, um kachelbare Koordinaten zu erhalten, vertex uv schreiben und als texturecoord kennzeichnen. Jeder Zweig schreibt das Detail-Attribut cr_uv_repaired, damit die Installation die tatsächliche Zahl reparierter Flächen ausgeben kann.

Die Schwellwerte sind Implementierungsentscheidungen: Flächen unter 1e-16 physischer Fläche überspringen; UVs erhalten, wenn ihre Fläche größer als max(1e-14, physische Fläche × 1e-10) ist. Das sind keine universellen Degenerationskriterien für beliebige Modelle oder Einheitensysteme; bei einem anderen Maßstab müssen sie erneut geprüft werden.

**Erzeugt werden kachelbare UVs für architektonische Oberflächen. Werte außerhalb von 0–1 und wiederverwendete Koordinaten für Kacheltexturen sind zulässig.** Es wird kein exklusiver, überlappungsfreier 0–1-Atlas aufgebaut; das Ergebnis darf nicht als eindeutige Baking-UVs, Lightmap-UVs oder als eigener quadratischer Regal-Atlas behandelt werden.

tile_size verändert nur die von diesem Patch projizierten Flächen. Zuvor gültige UV-Flächen behalten ihre Koordinaten; eine vollständig einheitliche Texturdichte der gesamten Szene wurde somit nicht bestätigt.

<a id="5-为什么棋盘会出现材质如何保留"></a>

## 5. Warum das Schachbrett erscheint und wie Materialien erhalten bleiben

Ein Schachbrett ist ein zweidimensionales Bild. Bei kollabierten UVs tastet eine ganze Fläche immer denselben kleinen Farbausschnitt ab. Nach der Projektion besitzen verschiedene Eckpunkte unterschiedliche U-/V-Werte, sodass sich das Bild als Raster über die Oberfläche verteilen kann.

CORRIDOR_UV_CHECKER zeigt das Schachbrett mit einem Vorschau-Shader. Er ist ein Anzeigezweig und wird nicht zurück in die vorgelagerten architektonischen Eingaben geführt. Tatsächliche Geometrie und ursprüngliche Materialattribute liefert weiterhin merge4. Das Erscheinungsbild des Vorschau-Shaders ist kein direkter Nachweis einer korrekten Materialbindung in UE oder Painter.

In dieser Arbeit wurden weder Materialien für Papier, Bücherregal oder Tafelrahmen neu zugewiesen noch Papierabstände geändert oder Verformungen hinzugefügt. Um „es sieht nicht verformt aus“ zu erklären, nicht erneut das Modell verschieben oder bereits texturierte Papier-UVs umordnen.

<a id="6-安装检查回退与后续验证"></a>

## 6. Installationsprüfungen, Rollback und weitere Validierung

Das Skript enthält die folgenden Installationsprüfungen. Vollständige Erfolgsausgaben wurden in diesem Lauf nicht unabhängig erhalten; angeblich ausgegebene Reparaturzahlen dürfen deshalb nicht erfunden werden:

- Prüfen, dass M_Wall, merge6 und UP1 jeweils eindeutig an das aktuelle merge4 angeschlossen sind; horizontale Bodenausdehnung und vorhandene UV-Typen prüfen.
- Neue Knoten zuerst berechnen und erst dann die drei Leitungen mit merge4 verbinden; bei einem Cook-Fehler den konkreten Knotenfehler melden.
- Alle P-Werte und Primitive-Anzahlen jedes Reparaturknotens mit seiner Quelle vergleichen; bei Abweichung stoppen.
- Prüfen, dass U-/V-Ausdehnungen der ausgegebenen vertex UVs nicht mehr insgesamt kollabiert sind. Das ist keine vollständige Abnahme sämtlicher Flächen, UV-Inseln oder Überlappungen.
- Die Vorschau erst nach erfolgreichem Cook anzeigen. Bei Fehlern ursprüngliche Eingangsslots in umgekehrter Reihenfolge wiederherstellen, die in diesem Versuch erstellten Knoten löschen sowie Anzeigeflags und Aktualisierungsmodus zurücksetzen.
- Das Skript speichert die HIP-Datei nicht automatisch. Eine verbesserte Viewport-Anzeige bedeutet weder, dass das Projekt auf dem Datenträger gespeichert wurde, noch, dass vollständige Animation oder Export bestanden wurden.

Für einen manuellen Rollback die ursprünglichen M_Wall, merge6 und UP1 an ihre jeweiligen ursprünglichen merge4-Slots anschließen und die alte Vorschauanzeige wiederherstellen. Die fünf Knoten dieses Versuchs erst löschen, nachdem geprüft wurde, dass sie keine anderen Verbraucher haben. Den ursprünglichen Papierzweig erhalten. Keinen alten UV-Cache der gesamten Szene per Index auf einen Flur kopieren, dessen Umrisse oder Anzahlen bereits verändert wurden.

Priorität weiterer Prüfungen: finale Reparaturzahlen in der Konsole → Raster und Richtung von Wand/Boden/Decke in der neuen Vorschau → Papier-UVs und Materialien weiterhin korrekt → aktuelle Arbeitsversion speichern → notwendige Painter-/UE-Exporttests. Die Verformungsaufgabe wird derzeit nicht fortgesetzt. Bei späterer Wiederaufnahme prüfen, dass tatsächlich die reparierte Geometrieausgabe verwendet wird.

<a id="7-可复用的-debug-规则"></a>

## 7. Wiederverwendbare Debugging-Regeln

- Sowohl „existiert ein uv-Attribut?“ als auch „besitzt jede Fläche eine gültige zweidimensionale Fläche?“ prüfen. Ein vorhandenes Attribut garantiert keine nutzbaren Koordinaten.
- Quellen anhand tatsächlich aktueller Eingänge identifizieren, nicht aus alten Namen wie M_Floor oder transform4 auf Verbindungen schließen.
- Texturierte Assets schützen, UVs bevorzugt lokal in den betroffenen Zweigen ergänzen und unabhängig vorschauen; nicht standardmäßig die gesamte Szene flatten/packen.
- Arbeitshypothese, Skriptprüfungen, vorläufige Beobachtung des Nutzers sowie Speicher- und Exportbelege unterscheiden. Hier meldete der Nutzer einen vorläufigen sichtbaren Erfolg, keine vollständige Abnahme.

