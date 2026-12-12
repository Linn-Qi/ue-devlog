<!-- language-switch:start -->
<p align="right">
  <a href="../../../../../records/project/2026-12-12-classroom-dream-retrospective/03-imported-books-and-materials.md"><kbd>中文</kbd></a> ·
  <a href="../../../../en/records/project/2026-12-12-classroom-dream-retrospective/03-imported-books-and-materials.md"><kbd>English</kbd></a> ·
  <a href="03-imported-books-and-materials.md"><kbd>Deutsch ✓</kbd></a>
</p>
<!-- language-switch:end -->

<a id="03120-工程新增书本纸笔与三条外部导入分支"></a>

# 03 | Projekt 120: Zusätzliche Bücher, Schreibwaren und drei externe Importzweige

[Zurück zur Übersicht](README.md)

**Status: unvollständig. Zweige und Probleme durch Materialüberschreibung wurden in den Projektdaten gefunden; die native Ausführung lieferte jedoch leere Ausgabe. Eine erfolgreiche UV- und Materialtrennung wurde nicht abgenommen.**

<a id="1-换工程后的目标"></a>

## 1. Ziel nach dem Projektwechsel

Nach Abbruch der vorigen Tisch-/Stuhl-UV-Runde wechselte der Autor zu `120.hip`. Die vorhandenen Tisch-/Stuhl- und Klassenraum-UVs waren relativ in Ordnung und mussten geschützt werden. Neu ging es um für die Animation ergänzte Bücher, Hefte und Schreibwaren: vermischte Materialien trennen, UVs texturierbar machen und insbesondere die Hauptbereiche der Bücher etwas vergrößern, um das Malen zu erleichtern.

Der Nutzer stellte klar, dass „Stiftehalter“ allgemein die ergänzten Stifte, Papierstücke und sonstigen Schreibwaren meinte; ein tatsächlich vorhandener Node namens Stiftehalter war damit nicht bestätigt. Später beschränkte er den Auftrag ausdrücklich auf die **drei Gruppen extern eingeführter Assets** in den Screenshots. Maßgeblich sind schließlich diese drei Zweige; andere Generatoren, Tische/Stühle oder der Klassenraum dürfen nicht weiter nebenbei verändert werden.

<a id="2-两种不同的书本来源"></a>

## 2. Zwei unterschiedliche Buchquellen

Das Projekt enthält sowohl Python-generierte animierte Bücher als auch externe FBX-Dateien. Beide dürfen nicht unter einer einzigen UV-Logik zusammengefasst werden:

| Quelle | Gelesene Strukturmerkmale | Risiko |
| --- | --- | --- |
| `python1` | Biegbares geschlossenes Buch; der statisch gelesene Algorithmus verwendet feste Topologie und ursprünglich einen 4×4-Atlas | Tatsächliche Ausgabe muss noch geprüft werden; bereits bemalte UVs nicht willkürlich neu anordnen |
| `python2` | Umblätterndes Buch mit ursprünglich 10×10-Atlas; erzeugte Flächenzahl ändert sich je Frame | UVs eines Frames können nicht nach globalem Vertex-Index auf alle Frames kopiert werden |
| Drei externe FBX-Zweige | Ursprünglich importierte Objekte sollten eigene Flächenmaterialien, UVs oder Hierarchien besitzen | Tatsächliche Dateiausgabe lesen; interne Materialien nicht allein aus nachgelagerten BOOK-Namen erraten |

Mathematische Offline-Prüfungen des umblätternden Buchs ergaben bei Frame 1/40/100 jeweils 1852/2094/2592 Flächen. Dies sind Offline-Ergebnisse des entsprechenden Generatorcodes, keine Houdini-Ausführung in der Cloud. Sie zeigen die Topologieänderung des Algorithmus und sind keine native Abnahme der gesamten Animation.

`PEN` und `PAPER` besaßen bereits die jeweilige Semantik `M_PEN` und `M_PAPER`. Es gab keinen Beleg dafür, wegen neuer Bücher sämtliche bestehenden Kategorien neu aufzubauen. `python3` war in der damals gelesenen Struktur nicht mit dem Zielausgang verbunden und darf nicht allein wegen eines ähnlichen Namens bearbeitet werden.

<a id="3-最终指定的三条导入链"></a>

## 3. Die drei zuletzt festgelegten Importketten

Die folgende Tabelle enthält die beim Lesen der hochgeladenen Projektdaten identifizierten konkreten Verbindungen. Bei Wiederverwendung muss das aktuell aktive Netzwerk erneut geprüft werden:

| Zweig | Externes Asset | Hauptkette | Merge-Eingang |
| --- | --- | --- | --- |
| `booookl` | `SM_BookStack_07.FBX` | `transform12 → merge8 → copytopoints9 → BOOK2` | `merge1` input 5 |
| `post` | `SM_PostItContainer_03.FBX` | `transform13 → merge11 → copytopoints10 → MAT_BOOK4 → BOOK3` | `merge1` input 6 |
| `booookl1` | `SM_BookStack_07.FBX` | `transform14 → merge12 → copytopoints11 → MAT_BOOK5 → BOOK4` | `merge1` input 7 |

Die Node-Schreibweisen bleiben wie im Projekt erhalten; `booookl` und `booookl1` sind keine Tippfehler. Die Quell-FBX-Dateien waren nicht in den hochgeladenen HIP-Daten eingebettet, weshalb ihre tatsächlichen Flächenmaterialien und UVs in der Cloud nicht geprüft werden konnten. Ein im Projekt gespeicherter Pfad bedeutet nicht, dass der Dateiinhalt gelesen wurde.

<!-- 图 09：三条 BOOK 网络；图 10：FBX 原始面材质与 UV -->
> Noch zu ergänzen: Screenshots mit allen drei Eingängen, End-Nodes und dem aktuellen Merge sowie UVs und Materialliste einer einzelnen ursprünglichen Asset-Gruppe.

<a id="4-全部变成一个材质的具体线索"></a>

## 4. Konkrete Hinweise auf „alles wird zu einem Material“

Die statische Auswertung zeigte, dass einige nachgelagerte Material-Nodes importierte Quellen zu `MAT_BOOK_OPEN` zusammenfassten. In `BOOK1`/`BOOK2`/`BOOK3`/`BOOK4` existierte außerdem eine Klassifizierungslogik, die einheitlich auf `MAT_BOOK1` zeigte. Dadurch können ursprünglich notwendige Unterscheidungen von Assets oder Flächenmaterialien verdeckt werden.

Zu unterscheiden sind jedoch:

- primitive group: Flächengruppenauswahl, möglicherweise für Face Sets verwendet.
- `shop_materialpath`: Materialpfad, auf den eine Fläche in Houdini verweist.
- UV-Insel: Anordnung der Texturkoordinaten.
- Painter Texture Set: entsteht üblicherweise aus den Materialzuweisungen des importierten Meshs.
- UE-Materialslot: hängt zusätzlich von Asset-Typ, Export und Importzuordnung ab.

Nur Flächengruppennamen zu ändern garantiert keine getrennten Materialien in Painter oder UE; nur Materialnamen zu ändern vergrößert keine UV-Inseln. Unterschiedliche sichtbare `Cd`-Farben im Viewport beweisen ebenfalls keine getrennten exportierten Flächenmaterialien.

<a id="5-尝试与失败"></a>

## 5. Versuche und Fehlschläge

Der erste Ansatz war zu breit: Er versuchte, einen gemeinsamen Endausgang zu lesen und anschließend sowohl animierte als auch importierte Bücher zu verändern. Das native Protokoll meldete schon früh:

```text
[120] 1/4 读取新增书堆、便签盒的源材质和 UV。
本次未完成，已恢复原接线、未保存。
RuntimeError: 输出为空: /obj/other/clean1
```

Der Nutzer wies ausdrücklich darauf hin, dass es sich um mühsam ausgeschnittene lokale Assets handelte. Nur deren UVs sollten repariert werden; ein sachfremder Gesamtausgang dürfe keine Voraussetzung sein. Danach wurde der Umfang auf die drei Importzweige beschränkt. Es gab jedoch weiterhin Rückmeldungen über leere Ausgabe und weder ein erfolgreiches Protokoll noch eine tatsächliche UV-Verbesserung.

**Leere Ausgabe bedeutet, dass der Ausführungseingang in diesem Lauf keine brauchbare Geometrie erhielt. Daraus lässt sich nicht direkt schließen, der Nutzer habe keine Assets importiert.** Die Screenshots zeigten weiterhin Modelle in der Szene. Für die tatsächliche Ursache werden aktuelle aktive Kette, Aktualisierungsmodus, Quelldateistatus und Fehler jeder Stufe benötigt; die vorhandenen Angaben erlauben keine eindeutige Zuordnung.

Die in dieser Runde erzeugten Skripte durchliefen Syntaxprüfungen, Prüfungen auf überlappungsfreie Atlasrechtecke sowie einige mathematische und simulierte Schutzprüfungen. Diese betreffen nur Skriptteile und Testdaten, nicht erfolgreich gelesene Quell-FBX-Dateien, Houdini-Node-Cooks, Materialtrennung in Painter oder den finalen Export.

<a id="6-uv放大一点需要明确到贴图用途"></a>

## 6. UVs „etwas vergrößern“ muss sich am Texturierzweck orientieren

Soll ein Buchdeckel ein eigenes Motiv erhalten, braucht der Hauptdeckel einen zusammenhängenden, klar ausgerichteten und ausreichend großen Bereich. Seitenkanten, Rücken und Deckel können nach Malbedarf organisiert werden; jedes Dreieck einzeln zu trennen ergibt noch keine guten UVs.

Innerhalb eines Texture Sets dürfen Zielinseln nicht unbeabsichtigt überlappen, wenn jedes Buch separat bemalt werden soll. Unterschiedliche Texture Sets können jeweils 0–1 verwenden. Gleichartige Bücher dürfen ein Motiv absichtlich teilen, doch muss dies als Wiederverwendung und nicht als eigenständige Bemalung dokumentiert werden.

Höhere Texturauflösung, Vergrößern der UV-Editoransicht oder eine andere Schachbrettskalierung erhöhen nicht den Flächenanteil des Buchs im Zielatlas. Umgekehrt beeinflussen Änderungen bereits bemalter UVs alte Pinselstriche und erfordern erneuten Export desselben Meshs sowie Aktualisierung/Neuprojektion in Painter; eine automatisch unveränderte Übernahme der alten Bemalung kann nicht zugesichert werden.

<a id="7-这一阶段留下的交接"></a>

## 7. Übergabe aus dieser Phase

Nur an den drei bestätigten Importzweigen arbeiten. Zuerst für jeden Zweig tatsächliche nichtleere Ausgabe und Quell-Flächenmaterialien erfassen, dann Erhaltungs-/Trennregeln festlegen und zuletzt UVs bearbeiten. Tische/Stühle, Klassenraum, ursprüngliche Platzierung und Animation schützen. Bei jeder Materialüberschreibung verfolgen, ob spätere BOOK-Nodes erneut überschreiben, und prüfen, ob der reguläre Ausgang tatsächlich durch die Reparatur läuft.

Dies ist lediglich ein begrenzter Plan für einen späteren neuen Auftrag. Der Nutzer ist inzwischen zu Plugin- und Präsentationsarbeiten übergegangen. Dieser Bericht führt keine weiteren Buchreparaturen aus und erklärt offene Aufgaben nicht zu implementierten Ergebnissen.

<a id="8-较早补展方案与-api-失败补充"></a>

## 8. Nachtrag zu früherem UV-Vorschlag und API-Fehlern

Der [technische UV-Nachtrag zu drei Requisiten](../../houdini/2026-12-10-new-props-uv/README.md) dokumentiert Prototyp-Layout, ergänzendes Unwrapping nach Reduktion, Grenzen fälschlicher Nullflächen-Erkennung und die `typeInfo()`-Korrektur. Er ergänzt den Implementierungsverlauf, ersetzt weder den späteren Status mit leerer Ausgabe und unvollständiger Arbeit dieser Seite noch startet er die Aufgabe neu.

