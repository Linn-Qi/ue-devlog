<!-- language-switch:start -->
<p align="right">
  <a href="../../../../../records/project/2026-12-12-classroom-dream-retrospective/02-uv-debugging.md"><kbd>中文</kbd></a> ·
  <a href="../../../../en/records/project/2026-12-12-classroom-dream-retrospective/02-uv-debugging.md"><kbd>English</kbd></a> ·
  <a href="02-uv-debugging.md"><kbd>Deutsch ✓</kbd></a>
</p>
<!-- language-switch:end -->

<a id="02桌椅书本与-uv-排错成功基线失败尝试与停止"></a>

# 02 | Tische, Stühle, Bücher und UV-Fehlersuche: Erfolgreiche Baselines, gescheiterte Versuche und Abbruch

[Zurück zur Übersicht](README.md)

**Ergebnis dieser Runde: Die Reparatur der Tisch-/Stuhl-UVs nach zusätzlichen Beschlägen/Boolean-Änderungen hat die Nutzerabnahme nicht bestanden. Der Nutzer hat diese Runde ausdrücklich beendet und ein anderes, stabileres Projekt gewählt. Der folgende Text ist keine erfolgreiche Anleitung zum direkten Wiederholen.**

<a id="1-先保护已经成功的历史结果"></a>

## 1. Zuerst die historisch erfolgreichen Ergebnisse schützen

Das [Houdini-Hauptprotokoll](../../../Houdini.md) des Repositorys dokumentiert, dass die vollständige 1126-Kombination aus den korrekten Tisch-/Stuhl- und Klassenraumquellen entstand. Damals wurden vollständige Asset-Datensätze übernommen und andere Projektinhalte geschützt; es wurden nicht sämtliche UVs neu erzeugt. Der Nutzer bestätigte die kombinierte Form bei Frame 20.

Später gab es weitere, getrennt begrenzte Erfolge: Tapetenabstand und Bücherregal, zugehörige Leuchtenreferenz, Türblatt-UVs und starres Folgen. Jeder Erfolg betrifft eine Version und einen klaren Umfang; spätere Modellwechsel oder Boolean-Änderungen übernehmen nicht automatisch die gesamte frühere Abnahme.

In einem frühen Gespräch wurde auch gewünscht, „den Stuhl wie den Tisch etwas abzusenken“. Dies war eine Maßstabs-/Positionsanpassung und vom späteren UV-Fehler getrennt. Die hier sichtbaren Belege reichen nicht aus, um Endwert und Abnahme dieser Anpassung zu bestätigen; sie wird daher nicht als eigenständig abgeschlossener Erfolg erfasst.

<a id="2-书本闪烁从-uv-怀疑回到生成代码"></a>

## 2. Flackernde Bücher: Vom UV-Verdacht zurück zum Generatorcode

In der 1126-Phase meldete der Nutzer flackernde Tischbücher in UE und vermutete zwei ineinanderliegende Hüllen aus Buchdeckel und Buchunterseite. Das vorübergehende Ausblenden von `chair`, wobei nur `chairuv` erhalten blieb, beseitigte das Flackern nicht. Damit ist nur belegt, dass dieses Ausblenden das Phänomen nicht beseitigte; doppelte Flächen oder andere Überlagerungen innerhalb eines einzelnen Assets sind damit nicht ausgeschlossen.

Zunächst wurde versucht, den abschließenden Austauschzweig zu ändern; die Shell meldete mehrfach:

```text
hou.InvalidInput: Invalid input.
```

Eine spätere Diagnose zeigte einen Fehler bei `setInput` in `install_book_fix`: Der versuchte Eingangsport war 1, die Quelle `attribwrangle6`; der empfangende Node war gelöscht oder nicht abrufbar. Die reguläre Kette lautete damals weiterhin:

```text
BOOK_FIRST_FRAME_REPLACEMENT → pack3 → rop_alembic1
```

Dies belegt nur einen Fehler beim Verbinden und Installieren, keine reparierten Buch-UVs. Ein neu benannter Node am Kettenende ersetzt keine Prüfung des Quellcodes.

Der Nutzer korrigierte danach ausdrücklich den Umfang: Das größte Buch wirkte in UE relativ normal; betroffen waren vor allem die mittleren und kleineren Bücher. Geprüft werden sollten `python2` und `BF2_python2`, mit Erhalt von Abmessungen, Originalanimation und Gesamterscheinung sowie einzeln korrigierter Erzeugungslogik. Danach bat der Nutzer um ein neu aufgebautes, einfaches, biegbares Buch ohne überlappende Oberflächen. Für diese Phase fehlen abschließende native und UE-Erfolgsbestätigungen; sie darf nicht als „Flackern vollständig behoben“ dokumentiert werden.

Grundsätzlich gilt: Bei koplanaren oder nahezu koplanaren Hüllen bewegt ein Verschieben der UV-Inseln keine 3D-Flächen. Zur Beseitigung geometrischer Überlappung müssen Deckel, Seitenblock, Kanten und Dicke des Generators geprüft werden. Screenshots belegen nicht eindeutig, dass jedes Flackern aus Koplanarität entsteht; isolierte Asset-Prüfungen bleiben erforderlich.

<!-- 图 05：书本原始闪烁或重叠；图 06：源 Python 节点及报错 -->
> Noch zu ergänzende Bilder: ursprüngliches Buchproblem, beide Python-Zweige und Protokolle der Verbindungsfehler.

<a id="3-新螺丝和开孔后的桌椅问题"></a>

## 3. Tisch-/Stuhlprobleme nach neuen Schrauben und Bohrungen

Der Nutzer ergänzte kleine Bauteile und Löcher an vorhandenen Tischen und Stühlen; genannt wurden Beinkonstruktion, Schrauben/Muttern, Beschlagnuten und Boolean-Operationen. Im betreffenden Netzwerk erschienen Zweige wie `STABLE`, `SETTEL`, `MOVEABLE`, `MOVEABLE1` und `subnet1`; einige Screenshots zeigten `LEG_DOWN`, `BOLT_NUT`, `CUTTERS_6`, `boolean1`, `mirror1` und mehrere Merges.

Zunächst stellte der Nutzer ein mehrteiliges `outside`-Archiv bereit, später ein mehrteiliges `uv_fix`-Archiv, und erklärte, Inhalte von `other` nach `UVFix` kopiert zu haben. Objektnamen, gespeicherte Dateinamen oder alte Shell-Variablen dürfen deshalb nicht als Identität des aktuellen Projekts gelten.

Die Vorgaben waren durchgehend eindeutig: vorhandene Materialien, Animation und das Hauptmodell erhalten und nur die durch neue Schritte entstandenen Probleme beheben. Zuletzt begrenzte der Nutzer den Auftrag weiter auf die zwei neuen Schrauben am Stuhl und die zugehörigen Löcher. Ohne Verbesserung sollte abgebrochen werden, statt weitere Produktionszeit in diese Details zu investieren.

<a id="4-为什么旧参考容易失效"></a>

## 4. Warum die alte Referenz leicht ungültig wird

Die Übertragung von UVs einer ruhenden Referenz auf animierte Geometrie setzt eine Zuordnung tatsächlicher Flächen und lokaler Flächenecken voraus. Gleiche Punkt- oder Flächenzahlen allein belegen diese Zuordnung nicht; Booleans können neue Flächen erzeugen, alte aufteilen, Reihenfolgen verändern oder die Reduktion beeinflussen.

In einer Offline-/Protokollaufzeichnung wurden aktuelle Geometrie und alte Referenz so gezählt:

| Daten | Punkte | Flächen | Flächenecken |
| --- | ---: | ---: | ---: |
| Aktuelle Geometrie | 887,516 | 778,701 | 3,180,850 |
| Alte Referenz | 800,880 | 752,180 | 3,034,720 |

Diese Zahlen beschreiben nur die damals geprüfte Version; sie sind keine festen Werte für alle `uv_fix`-Projekte. Sie zeigen, dass UVs damals nicht direkt nach alten globalen Indizes überschrieben werden konnten.

Geprüfte alte Flächen können alte UVs wiederverwenden; neue Schnitte und Bauteile benötigen ein eigenes Layout und eine Materialzuordnung. „Die nächste Oberfläche finden“ garantiert jedoch nicht automatisch dieselbe Stuhllehne, Instanz oder Flächenecke, insbesondere bei wiederholten Tischen/Stühlen, dünnen Hüllen, Ober-/Unterseiten und animierten Posen.

<a id="5-真实失败记录"></a>

## 5. Tatsächliche Fehlschläge

| Beobachtung/Fehlermeldung | Was sich bestätigen lässt | Was daraus nicht behauptet werden darf |
| --- | --- | --- |
| `'NoneType' object has no attribute 'destroy'` | Die Bereinigung rief Löschen über eine leere Node-Referenz auf; das Skript scheiterte | Der UV-Algorithmus sei bereits ausgeführt oder die Ansicht aktualisiert worden |
| `DESK_UV_TEMP_INPUT 输出为空` | Der temporäre Eingang erhielt in diesem Lauf keine brauchbare Geometrie; das Skript stoppte | Das Originalmodell existiere nicht oder sämtliche Zweige seien defekt |
| `有1254个面找不到可靠旧表面，未接入` | Die Zuordnungsprüfung scheiterte; die reguläre Verbindung wurde nicht hergestellt | Es sei nur ein vernachlässigbarer Hinweis oder das übrige finale Bild bereits repariert |
| `hou.OperationFailed: Error while cooking` | Eine Node-Berechnung scheiterte; für die Ursache ist der konkrete Node-Fehler nötig | UV-Typ, Manual-Modus oder ein bestimmter Node seien zwingend die einzige Ursache |
| Fortlaufende `...` in der Shell | Python befand sich in einer mehrzeiligen Eingabe/Fortsetzung | Allein die Punkte belegten laufende Reparatur oder einen Absturz |
| Wiederholungen hingen von `repair()` im Speicher ab | Der Code benötigte alten Shell-Zustand und konnte eine alte oder gar keine Funktion ausführen | Es liege ein nach Neustart eigenständig ausführbares, vollständiges Reparaturwerkzeug vor |

Protokollbeispiele der 1254 nicht zugeordneten Flächen hatten leere Materialpfade, während die nächste alte Fläche `/mat/IRON` verwendete; der Abstand betrug etwa 0.12 Szeneneinheiten. Das belegt Abstands- und Materialunterschiede dieser Beispiele. Es rechtfertigt weder, alle Flächen mit leerem Material auf IRON zu setzen, noch alte UVs allein wegen ihrer „Nähe“ als sicher wiederverwendbar anzusehen.

<a id="6-一次关键的连接审计"></a>

## 6. Eine entscheidende Prüfung der Verbindungen

Der aktuelle Verbindungsbericht des Nutzers zeigte:

```text
edit5 + edit2 → merge4
merge4 + UV_VERIFIED_REFERENCE_1124
  → DESK_FINAL_UV_ON_ANIMATED_DESKS
  → DESK_FINAL_divide2 → 后续桌椅处理

保留书纸笔分支 + 桌椅减面结果
  → DESK_FINAL_REPLACE_DESKS_ONLY
  → uvquickshade1（显示）
  → divide1 → 后续导出链
```

Im Bericht existierten `UVF_FIXED_REFERENCE`, `UVF_UV_ON_CURRENT_ANIMATION` und `UVF_CLEAN_BIND_METADATA` nicht. Der ursprüngliche UV-Node war weiterhin mit der alten Referenz verbunden. Eine konkrete Erklärung für „viel Code ausgeführt, aber nichts passiert“ lautet deshalb: Zumindest zum Zeitpunkt dieses Berichts war die vorgeschlagene Reparatur nicht erfolgreich in die aktive Kette eingebaut.

Die Texturskalierung von `uvquickshade1` betrug `(1, 240, 1)`. Dieser Wert ist bereits in einer früher bestätigten Baseline dokumentiert. Er darf nicht allein wegen seines ungewöhnlichen Aussehens zur neuen Fehlerursache erklärt oder bei der Stuhlreparatur eigenmächtig geändert werden.

<!-- 图 07：桌椅棋盘破碎；图 08：实际活动链与日志 -->
> Noch zu ergänzende Bilder: beschädigtes Schachbrettmuster an Lehne/Sitz nach zusätzlichen Beschlägen, aktueller Display-Node und Verbindung zur alten Referenz.

<a id="7-最后一次有限尝试与停止"></a>

## 7. Letzter begrenzter Versuch und Abbruch

Der Nutzer verlangte, zunächst die GitHub-Historie und danach das aktuelle Archiv erneut zu lesen und nur einen weiteren Versuch zu unternehmen. Offline ließen sich gespeicherte HIP-Node-Datensätze und Teile gesperrter Geometrie lesen sowie historische Zuordnungsmethoden, Metadaten und Verbindungen prüfen; Houdini/hython fehlte in der Ausführungsumgebung, sodass kein nativer Cook möglich war.

Am Ende ging weiterhin keine Erfolgsbestätigung ein. Der Nutzer erklärte ausdrücklich, der Versuch sei gescheitert, und wechselte zu einer Datei mit stabileren UVs. **Dies war eine Abbruchentscheidung, keine Einladung zu einer verlängerten Fehlersuche.** Der alte Reparaturcode dieser Runde darf in späteren Projekten nicht automatisch erneut ausgeführt werden. Ebenso wenig dürfen Fehlschläge gelöscht und als „letztlich gelöst“ umgeschrieben werden.

<a id="8-本轮暴露出的脚本问题"></a>

## 8. In dieser Runde sichtbar gewordene Skriptprobleme

- `hou.Attrib.typeInfo()` und `setTypeInfo()` waren nicht verfügbar; eine frühere simulierte Umgebung hatte nicht vorhandene APIs fälschlich zugelassen. Der Türblattbericht im Repository hatte dies bereits benannt; derselbe Fehler darf sich hier nicht wiederholen. Simulierte Prüfungen ersetzen kein echtes HOM.
- Die Reihenfolge von Bulk-Vertex-Arrays verschiedener Geometry Details darf nicht mit der Traversierung nach Primitive/lokaler Ecke gleichgesetzt werden. UV-Schutz und Zuordnung müssen tatsächliche Flächenecken verwenden.
- Bei gescheiterter Zuordnung klar „nicht verbunden“ ausgeben, statt durch DONE oder erfolgreiche Node-Erzeugung eine aktive Wirkung anzudeuten.
- Leere Ausgabe, fehlende Nodes, fehlgeschlagene Geometrieberechnung, Zuordnungsfehler und Materialprobleme getrennt melden, statt sie in einem allgemeinen Fehler zu vermischen.
- Skripte müssen eigenständig sein und ausdrücklich in der Houdini Python Shell laufen; keine Abhängigkeit von altem `repair()`, vorherigen Variablen oder fortlaufendem Nachpatchen.
- Bei Fehlschlägen Verbindungen, Anzeige und Aktualisierungsmodus wiederherstellen; die Originalreferenz zu löschen ist keine Bereinigung.
- Umfassender Geometrieschutz ist nötig. Wenn die Lieferung aber ohne sichtbare Verbesserung immer wieder zu langen Skripten und Diagnoseschleifen wird, rechtzeitig anhalten und Zieleingang sowie technische Richtung erneut prüfen.

<a id="9-未来若重新授权才采用的路径"></a>

## 9. Künftiger Weg nur nach neuem Auftrag

Zuerst an einem einzelnen, nicht vervielfältigten und nicht reduzierten Stuhlprototyp prüfen: Boolean-Zustände präzise vergleichen, erhaltene alte Flächen und neue Schnitte identifizieren, alte UVs auf alten Flächen bewahren und neue Bauteile/Schnitte getrennt behandeln. Einzelobjekt, repräsentative Animationsframes und Export stufenweise abnehmen. Dies sind nur Übergabegrundsätze; derzeit wurde keine Reparatur neu gestartet, und es gibt kein erfolgreich geprüftes neues automatisches Reparaturwerkzeug.

<a id="10-本会话实测细节补充"></a>

## 10. Ergänzende Messdetails dieser Sitzung

Siehe außerdem [Gemessene alte UV-Zuordnung und Cache-Fehlschläge nach Boolean-Änderungen](../../houdini/2026-12-10-desk-boolean-uv/README.md) und [Zufällige Anordnung von Bücherstapeln auf Tischflächen](../../houdini/2026-12-09-desktop-books-random/README.md). Die zahlreichen exakten Flächeneckenzuordnungen darin sind Offline-Daten und ändern das abschließende Scheitern und den Abbruch dieser Seite nicht.

