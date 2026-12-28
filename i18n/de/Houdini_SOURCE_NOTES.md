<!-- language-switch:start -->
<p align="right">
  <a href="../en/Houdini.md"><kbd>English</kbd></a> ·
  <a href="Houdini.md"><kbd>Deutsch ✓</kbd></a> ·
  <a href="../../Houdini.md"><kbd>中文</kbd></a>
</p>
<!-- language-switch:end -->

<a id="exterior-depth-nov29-dec03"></a>

## Hintergrundtiefe und Detailarbeit

[Hintergrundtiefe und Detailarbeit](records/environment/exterior-depth-and-detail/README.md) — 29. Nov.–3. Dez. 2026: Gebäude, Baumkulisse, näherer SpeedTree, Sportplatzbild, Vordergrundrahmung und Wandanschläge; 14 historische Screenshots und eine neu erzeugte Knetmassen-Methodenillustration.


<a id="lookdev-nov23-28"></a>

## Umgebungsgestaltung im November: Texturen und Materialien

[Ablauf und 15 historische Screenshots](records/environment/texturing-and-look-development/README.md) — Painter-Collage, UV-/Materialprüfung, Sampler-Abwägung und UE-Lichtintegration. Das Bodenflimmern bleibt offen; spätere begrenzte Abnahmen und Stoppentscheidungen bleiben gültig.


<a id="houdini-development-log"></a>

# Houdini: Entwicklung und Produktion

Nach Produktionsthemen lesen; datierte Einträge bleiben als historische Belege erhalten. Zunächst werden Modellierung und erste Bewegung geordnet. Weitere Schilderungen ergänzen die passenden Bereiche.

## Kapitel 1 | Modellierung und erste Bewegungsabläufe

[Bebilderte Übersicht öffnen](records/houdini/modeling-and-initial-motion/README.md)

HDA-Namen und Sessions, prozedurale Möbel, Boolean-Öffnungen, Flächenausrichtung, Zufallsbewegung, Geometry Cache sowie die Kosten von Subdivision und UV-Verarbeitung. Grundlage ist die Schilderung vom 2026-12-14 mit 21 vorhandenen Originalbildern. Geometriedarstellung, UV-Prüfung, Animationswiedergabe und Gameplay-Anbindung werden getrennt behandelt.

## Kapitel 2 | UV- und Materialabläufe

[Bebilderten Produktions- und Fehlerbericht öffnen](records/houdini/uv-and-material-workflow/README.md)

Manuell modellierte Möbel, Farbkategorien, ein Master-Material-Versuch, fragmentierte Inseln in Painter und über zwei Wochen Mehrarbeit. Siebenundzwanzig historische Screenshots ergänzen die statischen Verbesserungen, verbleibenden Animationsfehler und den Wechsel zur codegesteuerten Modellierung am 8.–9. November. Beobachtungen, technische Einordnung und später bestätigte Ergebnisse bleiben getrennt.

[Weiter: Wand-UVs, Fensterausrichtung und Werkzeug-Zeitleiste](records/houdini/uv-and-material-workflow/README.md#wall-uv-and-window-integration) · [Environment Art: Komposition und Tonwerte](records/environment/composition-and-value-development/README.md)

## Kapitel 3 | Codegestützte Kleinasset-Produktion

[Regale, Bäume, Tafeln und Python-Shell-Methode](records/houdini/code-assisted-prop-production/README.md): Prototypen vom 21.–22. November, Auswahl, Änderungsaufwand, Geometrieumfang und überlappende Flächen mit Verweis auf den Fünf-Stufen-Bericht.

## Nach Themen weiterlesen

| Thema | Einstieg |
| --- | --- |
| Grundlagen von Modellierung und Bewegung | [Vollständiges erstes Kapitel](records/houdini/modeling-and-initial-motion/README.md) |
| UV- und Materialabläufe | [Vollständiges zweites Kapitel](records/houdini/uv-and-material-workflow/README.md) · [Papier- und Bücherregalablauf](records/houdini/2026-12-05-paper-bookcase/README.md), [abgegrenzte Lampen-UV-Reparatur](records/houdini/2026-12-06-classroom-lights-uv/README.md) |
| Requisitengenerierung und Mitführung | [Starre Mitführung mit zwei Stash-Referenzen](records/houdini/2026-12-09-rigid-follow-stash/README.md), [zufällige Bücherstapelanordnung](records/houdini/2026-12-09-desktop-books-random/README.md) |
| HDA- und UE-Ablauf | [Parameter und Sessions](records/houdini/modeling-and-initial-motion/README.md#asset-packaging), [Stand der Pavillon-Verpackung](records/houdini/2026-12-11-pavilion-hda/README.md) |

[Aktueller technischer Status](RECENT_WORK.md) · [29 Word-Originalbilder](records/project/2026-12-14-word-process-images/README.md)

Die späteren Boolean-UV-Reparaturen der Möbel und Requisiten im Projekt 120 bleiben unvollständig beziehungsweise gestoppt. Dieses Update dokumentiert die Arbeit; Installer werden nicht wieder aufgenommen und das Projekt wird nicht geändert.

<details>
<summary>Historische Entwicklungseinträge (aufklappen; Originaltexte und Bilder bleiben erhalten)</summary>


<a id="2026-12-12近期补记与当前任务边界"></a>

## 2026-12-12: Jüngste Ergänzungen und Grenzen des aktuellen Auftrags

Den vollständigen themenübergreifenden Status enthält [RECENT_WORK.md](RECENT_WORK.md). In dieser Runde werden zunächst die tatsächlich ausgeführten Arbeiten und fehlgeschlagenen Versuche archiviert; die vom Benutzer pausierten Änderungen an Tischen und Stühlen wurden nicht wieder aufgenommen.

| Thema | Aktueller Befund |
| --- | --- |
| [Starre Mitführung mit zwei Stash-Snapshots vom 9. Dezember](records/houdini/2026-12-09-rigid-follow-stash/README.md) | Vom Benutzer als erfolgreich bestätigt; vollständiger Bereich der Template-Punkte und repräsentative Mesh-Frames werden getrennt abgenommen |
| [Zufällige Anordnung von Bücherstapeln auf Tischplatten](records/houdini/2026-12-09-desktop-books-random/README.md) | Anordnung von 8 Bücherstapeln in Frame 1, Kontakt zu Tischkante/Unterseite und Schutz der Attribute erfolgreich geprüft |
| [Wiederherstellung alter UVs nach Boolean an Tischen und Stühlen](records/houdini/2026-12-10-desk-boolean-uv/README.md) | Offline-Zuordnung liegt vor, native Installation fehlgeschlagen; vom Benutzer pausiert |
| [UVs der drei neuen Requisitenkategorien in 120](records/houdini/2026-12-10-new-props-uv/README.md) | Nur die drei neuen Objektzweige werden bearbeitet; kein Erfolgsfeedback zum ergänzenden Unwrap nach der Polygonreduktion und den API-Korrekturen; spätere leere Ausgabe weiterhin unvollendet, kein automatischer Neustart |
| [Nachtrag zu den UVs der Klassenzimmerleuchten](records/houdini/2026-12-09-lamp-uv-followup/README.md) | Frühere begrenzte Erfolge bleiben erhalten; spätere Datenerfassung und Offline-Ansätze bedeuten nicht, dass die Regression behoben wurde |
| [Paketierung des Pavillons als HDA](records/houdini/2026-12-11-pavilion-hda/README.md) | Paketierungsquellcode und einzeiliger Shell-Aufruf geliefert; tatsächlicher HDA-Export und UE-Cook/Bake noch nicht abgenommen |

Erfolge in älteren Aufzeichnungen gelten nur für die jeweilige Version. Wenn neue Modelle die Topologie verändern, dürfen alte Flächenecken-Arrays oder Instanznummern nicht unverändert übernommen werden; UV-Nähte können zudem die gemeinsame Polygonreduktion beeinflussen. Die alte Audit-Verwendung von `hou.Attrib.typeInfo()` wurde durch einen Fehler auf dem Rechner widerlegt; nicht abgenommene Skripte nicht unverändert erneut ausführen. Die historischen Protokolle unten bleiben erhalten, gelten aber nicht automatisch als vollständige Abnahme der aktuell neuesten Szene.

<a id="classroom-lights-uv-20261206"></a>

<a id="2026-12-06灯下移后-uv-拓扑失配按面角接入更新参考成功"></a>

## 2026-12-06: UV-Topologieabweichung nach Absenken der Leuchten; aktualisierte Referenz erfolgreich nach Flächenecken angeschlossen

**Screenshots vom Rechner des Benutzers bestätigen: `ROOM_UV_LIGHTS_REFERENCE_V2` wurde erfolgreich angeschlossen, `ROOM_UV_ANIM_INPUT` und `ROOM_UV_ANIM_OUT` wurden beide erfolgreich ausgewertet; in Frame 1 lagen 0 finale UV-Ecken außerhalb des Bereichs, und die ursprüngliche Logik für Papierabstände läuft weiter.** Die aktuelle Leuchtenposition und der ursprüngliche UV-Python-Code bleiben unverändert; nur der zweite Eingang der UV-Eingabe wird durch eine geprüfte Referenz mit passender aktueller Topologie ersetzt. Der ursprüngliche Modelleingang und die alte Referenz bleiben erhalten.

[Vollständiges Debugging, Wiederverwendungsregeln, fehlgeschlagene Ansätze und Belegverzeichnis](records/houdini/2026-12-06-classroom-lights-uv/README.md). Bei ähnlichen Problemen zuerst diesen Eintrag lesen und das tatsächlich aktive Projekt sowie die Verkabelung bestätigen. Den erfolgreichen Patch nicht erneut installieren und nicht die UVs des gesamten Raums neu abwickeln. Numerisch nach **Fläche + tatsächlicher lokaler Ecke** prüfen; bei Bulk-Vertex-Arrays verschiedener Geometry-Details darf keine gleiche Reihenfolge vorausgesetzt werden.

Die UVs von 19,707 Nicht-Leuchtenflächen und 70,089 Nicht-Leuchtenecken im aktualisierten Cache wurden unabhängig geprüft und stimmen mit den entsprechenden Werten der ursprünglichen Referenz überein. Die UVs der Leuchten selbst wurden zuvor beim Erzeugen des Caches separat aktualisiert; dies darf nicht als Erhalt des alten Leuchtentexturlayouts bezeichnet werden. 14,813 Punkte / 20,444 Flächen / 72,679 Ecken sind die Anzahlen **in der Phase des Low-Poly-Modells und der aktualisierten Referenz**, nicht der Umfang der final unterteilten Animation bzw. Exportdatei.

Später wurde ein [Prüfskript vor dem Export](../../records/houdini/2026-12-06-classroom-lights-uv/audit_export_shell.py) bereitgestellt; sein nativer Prüfbericht liegt noch nicht vor. Der Benutzer berichtete außerdem, dass diesmal etwa 30 Frames in weniger als fünf Minuten exportiert wurden. Dateigröße, vollständiger Frame-Bereich, UE-Import und Ursache dieser Beschleunigung sind weiterhin ungeprüft. Historisch wurden 40 Frames, über 4 GB und mehr als zehn Minuten dokumentiert; die aktuelle Beschleunigung darf nicht erneut dem schon lange entfernten UV-Unwrap pro Frame zugeschrieben werden.


**Neues Folgeproblem noch zu beheben: Nachdem der Benutzer den upstream Z-Wert der Leuchten erneut auf 0.35 änderte, trat der Fehler wieder auf; außerdem meldete er veränderte Material-Slot-Indizes.** Es ist bestätigt, dass sich die Enumerationsreihenfolge der ROOM-Gruppen zwischen alter und neuer Referenz unterscheidet; die ursprüngliche UE-Slot-Basis liegt noch nicht vor. Der oben beschriebene begrenzte UV-Erfolg darf nicht als Abnahme des aktuellen Modells oder der Slot-Reihenfolge gelten.

---


<a id="ai-workflow-rd-20261206"></a>

<a id="2026-12-06ai-辅助资产工作流的五层研发与凉亭原生验证"></a>

## 2026-12-06: Fünfstufige Entwicklung des KI-gestützten Asset-Workflows und native Prüfung des Pavillons

> Ein KI-Workflow lässt sich nicht auf einen Schlag fertigstellen.

Auf ausdrücklichen Wunsch des Benutzers festzuhalten: Die aktuellen Ergebnisse stammen aus seinem langfristigen Entwicklungsprozess mit der Erkundung verschiedener Wege, wiederholtem Ausprobieren, Korrekturen der KI, Dokumentation und Vorantreiben der Parametrisierung. „KI trainieren“ bezeichnet hier laufendes Feedback und die Ansammlung von Regeln in der technischen Zusammenarbeit, kein Fine-Tuning der zugrunde liegenden Modellgewichte.

[Vollständiger Entwicklungsrückblick: von direkter Generierung, unterstützter Modellierung und dem Lesen von Aufzeichnungen zu steuerbaren Knoten und UE-Anwendung](records/houdini/2026-12-06-ai-workflow/README.md).

Die fünf Entwicklungsstufen: direkte KI-Modellgenerierung mit zerstückelten Flächen → unterstützte Modellierung mit wiederholten Flächenreparaturen, aber weiterhin ungeordneten UVs → dokumentationsgestützte Codegenerierung → Houdini-Knoten und parametrische Steuerung → praktische Anwendung und Debugging in UE-Spielszenen. Dieser Prozess umfasst die Entwicklung von Topologie, UVs, Materialien, Steuerschnittstellen sowie Prüf- und Wiederverwendungsmethoden. Der Beitrag muss in Portfolio und Übergabe erhalten bleiben.

**Native Houdini-Screenshots bestätigen für diesen Pavillon: 8 Säulen, 337 Bauteile, 59,674 viereckige Flächen; nach einer Biegung um 12° blieben die UV-Werte gleich, anschließend wurde auf 0° zurückgestellt; Parameterpanel und Standardmodell wurden beide angezeigt.** UE-Import, Kollisionen, LOD/Leistung und der vollständige Verformungsbereich des neuen Pavillons müssen noch einzeln geprüft werden. Für das ursprüngliche Klassenzimmer und den Korridor gelten jeweils die bisherigen Abnahmegrenzen.

---


<a id="corridor-uv-20261206"></a>

<a id="2026-12-06走廊墙地顶无棋盘格的-uv-debug"></a>

## 2026-12-06: UV-Debugging für Korridorwände/-boden/-decke ohne Schachbrettmuster

**Die erste Rückmeldung des Benutzers nach der Änderung lautete „sieht aus, als wäre es erfolgreich“; vollständiges Ausführungsprotokoll, Speicherung und Painter-/UE-Export wurden noch nicht unabhängig nachgeprüft.** Aktuell werden zuerst die UVs repariert; die Verformungsarbeiten sind pausiert.

[UV-Debugging des Korridors: tatsächliche Änderungen, Prinzipien, Fehlschläge und Rollback](records/houdini/2026-12-06-corridor-uv/README.md).

- Die tatsächlichen aktuellen Eingänge sind M_Wall (Wände), merge6 (Boden) und UP1 (oberer Zweig), nicht die alte M_Floor-Bodenleitung. Die vorherige falsche Identifikation des Eingangs erfolgte vor den Änderungen.
- Vor merge4 wurden CR_UV_Walls, CR_UV_Floor und CR_UV_Ceiling ergänzt, um fehlende/kollabierte Vertex-UVs zu erzeugen. CORRIDOR_UV_CTRL steuert den Kachelmaßstab; CORRIDOR_UV_CHECKER zeigt das Schachbrett unabhängig als Vorschau. Der ursprüngliche Papierzweig bleibt erhalten; Modellposition und Flächenanzahl sind kein Ziel der UV-Reparatur.
- UV Quick Shade kann bei fehlenden UVs eine Standardprojektion erzeugen, repariert aber vorhandene degenerierte UVs nicht zuverlässig. Diese Architektur-UVs sind kachelbar und dürfen über 0–1 hinausgehen; sie bilden keinen überlappungsfreien Atlas. Die zuvor freigegebenen Ergebnisse für Wandpapier und Bücherregal bleiben geschützt.

---


<a id="paper-bookcase-20261205"></a>

<a id="2026-12-05墙纸间距书柜方块拓扑与独立-uv材质"></a>

## 2026-12-05: Wandpapierabstände, Blocktopologie des Bücherregals und separate UVs/Materialien

**Bestätigt: Die Wandpapierabstände wurden in Houdini in Frame 47/1 ausgeführt. In Frame 1 bestanden die 462 viereckigen Flächen des Bücherregals, separate quadratische UVs und drei Materialsätze die native Prüfung; anschließend wurden sie in Painter importiert und tatsächlich eingefärbt und vom Benutzer freigegeben.** Die UE-Flimmerprüfung der neuen Version und die vollständige Animation/der vollständige Export sind noch nicht abgenommen.

Vollständiger technischer Rückblick: [Reparaturprotokoll zu Wandpapier und Bücherregal](records/houdini/2026-12-05-paper-bookcase/README.md). Es dokumentiert die Strategie für Verschiebung am Ende der Kette und lokalen Austausch, den Schutz der Wandpapier-UVs, die Unterscheidung von leerer Ausgabe und Dreiecksflächen, die erfolgreiche Prüfung geordneter Berechnungen mit AutoUpdate sowie Grenzen der weiteren Prüfungen. Dieser Eintrag enthält keine lokalen Projektpfade, Dateiidentitätsmetadaten oder vollständigen Installationsskripte.

Weitere Arbeiten an Wandpapier/Bücherregal müssen sich auf das aktuell freigegebene Ergebnis und diesen Eintrag stützen. Neuere begrenzte Ergebnisse nicht wegen der Formulierung „neueste Basis“ in älteren Abschnitten unten zurücksetzen. Die historischen Belege zur vollständigen Zusammenführung vom 26. November und zu Stadt/Vegetation vom 29. November bleiben erhalten und gelten jeweils für ihren Asset-Umfang.

---


<a id="city-forest-20261129"></a>

<a id="2026-11-29chapter-2-窗外城市生成器与远景植被卡片ai-交接"></a>

## 2026-11-29: Chapter 2 – Stadtgenerator vor dem Fenster und Vegetationskarten für den Hintergrund (KI-Übergabe)

**Status: Gebäudegenerierung, zufällige zweireihige Anordnung, Materialklassifizierung und FBX → UE Static Mesh wurden durch Screenshots des Benutzers bestätigt; Baumkartengenerierung, fortlaufende mehrreihige Anordnung und finale Transparenzreparatur wurden vom Benutzer bestätigt.** Für die Vegetation fehlen noch Abnahmebelege zu UE-Import, Windbewegung, finalem Rendering und Leistung. Dieser Abschnitt betrifft eigenständige Assets außerhalb des Fensters und ersetzt nicht die kombinierte Basis von Klassenzimmer/Tischen/Stühlen vom 26. November.

<a id="1-目标和工作分工"></a>

### 1. Ziel und Aufgabenteilung

- Ziel ist eine glaubwürdige Stadtumgebung vom Inneren des Klassenzimmers aus, keine vollständig erkundbare Stadt. Benötigt werden echte Tiefe der Fensteröffnungen, vordere und hintere Gebäudegruppen, durchgehende grüne Baumkronen und Parallaxe. Unsichtbare Bereiche nicht übermäßig ausarbeiten.
- Photoshop: Freistellen und Zusammensetzen transparenter RGBA-Bäume/Baumstreifen. Houdini: prozedurale Gebäude, UVs, Materialklassifizierung, Anordnung von Instanzen/aufrechten Karten. Substance Sampler / Painter: bei Bedarf Materialien erstellen oder verfeinern. UE: finales PBR, Beleuchtung, Transparenz-Cutout und optional WPO.
- Zuerst wenige Prototypen prüfen, dann Varianten erzeugen. Bereits korrekte UVs und Assets erhalten; wegen Anordnung, Farbe oder Transparenz nicht neu modellieren/abwickeln.
- Laufzeitumgebung: Houdini FX 21.0.440, Python 3.11, Y nach oben; in UE Z nach oben. Skripte sollen vollständige, direkt kopierbare Python-Shell-Blöcke sein; VEX wird im angegebenen Wrangle ausgeführt. Die beiden Ausführungsorte nicht verwechseln.

<a id="2-工程与版本防返工"></a>

### 2. Projekte und Versionen gegen Nacharbeit absichern

| Pfad/Objekt | Zweck |
| --- | --- |
| `E:/building_gen.hip` | Screenshots bestätigen Bearbeitung von Stadt und Materialklassifizierung; der letzte Speicherstand lässt sich nicht allein am Titel erkennen |
| `E:/1126/building_gen.hip` | Andere gleichnamige Version; Gleichheit mit der vorigen nicht voraussetzen |
| `E:/1126/building_tree.hip` | Aktive HIP beim erfolgreichen Vegetationslauf (Screenshot-Titel); vor weiteren Vegetationsarbeiten zuerst diesen Pfad und die Knoten prüfen |
| `E:/1126/building1.fbx` | Quelldatei des bereits in UE importierten Gebäudegruppen-Static-Meshs |
| `/obj/geo1` | Bestehendes Gebäudenetzwerk; bei Vegetationsarbeiten nicht ändern |
| `/obj/geo2` | Aktuelles Netzwerk zur Vegetationsgenerierung |
| `/img/comp1` | File-COP-Knoten der importierten Baumbilder; referenziert Bilder auf der Festplatte, kein 3D-Mesh |
| `/mat/M_Forest_Tree_00` bis `04` | Fünf vorhandene Baummaterialien |

Durch Verwechslung gleichnamiger HIPs auf Laufwerk C, im Stammverzeichnis von E und unter E:/1126 entstand fälschlich der Eindruck, Materialknoten seien verschwunden. Den tatsächlichen Pfad mit `print(hou.hipFile.path())` bestätigen; nach Prüfung von Knoten und finalem Bild mit Save As an einen eindeutigen Pfad speichern. Keine unbekannten Versionen überschreiben und einen nicht gespeicherten oder nicht erneut geladenen Viewport nicht als Beleg für den Festplattenstand behandeln. Die ursprünglichen PNGs bleiben externe Abhängigkeiten; eine HIP zu speichern bettet keine Texturen ein. Beim Umzug Ressourcenpfade erhalten. Der letzte Speicherstatus wurde noch nicht unabhängig geprüft.

<a id="3-楼体生成几何与-uv-一起设计"></a>

### 3. Gebäudegenerierung: Geometrie und UVs gemeinsam entwerfen

Vier Prototypen stammen aus derselben Art der Python-SOP-Generierung: `building_random_A`, `building_random_B`, `building_random_C`, `building_test`. Die ursprünglichen `building` / `building1` bleiben als Referenz erhalten. Wenn der Benutzer Änderungen an Baukörpern und Fensterbeziehungen verlangt, die bereits brauchbaren UV-Regeln, Materialklassen und Texturmaßstäbe beibehalten.

- Die Hauptkörper bestehen aus rechteckigen Volumen (Breite, Tiefe, Geschosszahl, Geschosshöhe, Rücksprünge oben, Dachüberstände, Vordächer); kleinere Körper bilden Fensterrahmen, Balkone und Fassadendetails.
- Fenster müssen gegenüber der Außenwand tatsächlich zurückgesetzt sein und Balkone mäßig hervorragen, damit echte Geometrie mit Lichtabschattung und Parallaxe entsteht, statt alles flach auf die Wand zu legen. Im Prototyp ist Glass Wall Inset sichtbar; bei einigen Varianten ist noch nicht nachgewiesen, dass alle Parameter zur Vertiefung greifen. Nicht behaupten, jeder Schieberegler sei geprüft.
- Die UV-Generierungsregeln des ursprünglichen Python-Codes (einschließlich UV Meters Per Tile) und Materialsemantik wie GLASS, METAL_FRAME, STONE_WALL, METAL_PANEL erhalten. Bei Größenänderungen müssen die bestehenden Regeln die UVs der neuen Geometrie berechnen; UVs alter Topologie nicht anhand von Indizes in die neue Topologie zwingen.
- Korrekte Gebäude oder gepackte Prototypen benötigen beim Kopieren, Drehen und Verschieben kein neues Unwrap. Einzigartiges Baking oder individuelles Bemalen pro Gebäude gegebenenfalls separat bearbeiten.
- Korrekte UVs nicht unbegründet mit Normalize UV / globalem UV Flatten überschreiben. Wenn Außenflächen in UE verschwinden und Innenflächen sichtbar sind, zuerst Polygon-Winding prüfen. Normal SOP bearbeitet nur Normalen und ersetzt Reverse SOP zur Umkehr der Flächenorientierung nicht. Hier wies der Benutzer auf umgedrehte Gebäude hin; nach dem Umdrehen wurde ein in UE nutzbares Erscheinungsbild gezeigt. Bei Modellen mit gemischten Orientierungen nicht blind global Reverse anwenden.

<a id="4-城市排列与建筑原型生成解耦"></a>

### 4. Stadtanordnung: von der Erzeugung der Gebäudeprototypen entkoppeln

Geprüfte Kernstruktur (konkrete Knotennummern richten sich nach der tatsächlichen HIP):

```text
building_random_A → pack1 → primitivewrangle1 ┐
building_random_B → pack2 → primitivewrangle2 ├→ merge1 → attribwrangle2
building_random_C → pack3 → primitivewrangle3 ┤       ├→ Copy to Points input 0
building_test     → pack4 → primitivewrangle4 ┘       └→ 点排列 Wrangle 的参考输入
grid1 → attribwrangle1 (Detail only once) → Copy to Points input 1
Copy to Points → CITY_COLOR_ID → CITY_UNPACK → CITY_MATERIAL_ASSIGN
               → OUT_CITY_MATERIAL → 法线／必要的朝向修正 → null → ROP FBX
```

- Jedes Gebäude zuerst als ein Piece packen; quellseitig erhält jedes Piece den Integer `city_piece` (0, 1, 2, 3). Zielpunkte verwenden ein gleichnamiges Point-Attribut desselben Typs. Wenn jedes separate Packed Primitive einem einzelnen repräsentativen Punkt entspricht, kann am Quellpunkt `i@city_piece = @ptnum;` oder am Primitive `i@city_piece = @primnum;` verwendet werden. Im Point Wrangle nicht blind unklare Primitive-Nummern verwenden. Zuerst im Geometry Spreadsheet vier unterschiedliche IDs bestätigen.
- **In Copy to Points muss Piece Attribute aktiviert und `city_piece` eingetragen werden.** Dass wiederholt vier Gebäude auf demselben Punkt lagen und jeder Ort dieselbe zusammengesetzte Gebäudegruppe zeigte, lag vor allem an diesem deaktivierten Schalter. Nach Aktivierung bestätigen Screenshots die korrekte Verteilung verschiedener Gebäudetypen. Die Prototypen müssen nicht jeweils manuell per Transform vom Ursprung entfernt werden.
- Punkte mit Detail (only once) erzeugen, statt pro Punkt die ganze Anordnung erneut anzulegen. IDs per zufälligem Seed wählen; tatsächliche Breite (aus der Quellgeometrie oder geprüfte Breite) mit Instanzskalierung multiplizieren, halbe Breiten und Abstände kumulieren und daraus die Mittelpunkte ermitteln. Die ursprünglich manuell eingetragenen W0–W3 waren versehentlich kleine Werte von 0–1 und repräsentierten die tatsächliche Gebäudebreite nicht. Wahrscheinlichkeitsgewichte nicht als metrische Abmessungen verwenden.
- Gesteuert werden Seed, Max Buildings, Gap Min/Max, Empty Probability, Empty Min/Max, Z Jitter, Scale Min/Max. Beide Reihen werden unabhängig randomisiert, entlang X angeordnet und entlang Z gegeneinander versetzt; Y bleibt auf Bodenhöhe. Geordnete Wertebereiche, nichtnegative Abstände oder ausdrücklich erlaubte Überlappung und positive scale sicherstellen. Das zweireihige Ergebnis wurde durch die Viewport-Beobachtung des Benutzers bestätigt.
- Durchdringende Körper nur zulassen, wenn zusammengesetzte Gebäude das Ziel sind. In der normalen Stadtanordnung dürfen nicht unbeabsichtigt alle Prototypen an jedem Punkt übereinanderliegen.

<a id="5-城市材质与-ue-输出"></a>

### 5. Stadtmaterialien und UE-Ausgabe

Ziel: gemeinsame weiße Kalk-/Putzanmutung mit leichten Farbunterschieden zwischen Gebäuden. Materialien nach dem Kopieren stabil nach Gebäude-ID zuweisen, statt Flächen zufällig einzufärben. Ein gemeinsames Wand-Mastermaterial und wenige Instanzfarben sind möglich. Glas und Metall separat klassifizieren.

`CITY_COLOR_ID` erzeugt die Farbidentität des Gebäudes im gepackten Zustand. Nach `CITY_UNPACK` prüfen, dass diese Identität auf die tatsächlichen Polygone übertragen wurde; anschließend weist `CITY_MATERIAL_ASSIGN` nach Wand-/Glas-/Metallsemantik zu. `shop_materialpath` und ursprüngliche Vertex-UVs erhalten. Attributübertragung und Material-Slots an der tatsächlichen Ausgabe prüfen; nicht allein anhand von Viewport-Cd behaupten, die UE-Materialien seien korrekt.

Der Import von `building1` in UE ist bestätigt, mit sechs Slots:
`City_Wall_Cool`, `City_Glass`, `City_Metal`, `City_Wall_Green`, `City_Wall_Aged`, `City_Wall_Beige`.
Zum Screenshot-Zeitpunkt nutzten einige Slots noch WorldGridMaterial; korrekte Slots bedeuten keine fertigen finalen Materialien. FBX ist nur eine statische Ausgabe; für parametrischen HDA-Import/Bake fehlen hier Abnahmebelege.

Der UE-Tooltip zeigte damals Disk Size 1.187 MiB, 98,578 Dreiecke, 213,656 Vertices, 6 Materialien, 1 UV-Kanal, Nanite aktiviert; außerdem Nanite triangles 264,948, geschätzte Gesamtkompression 7.489 MiB und Physics Size 5.026 MiB. Die Statistiken beruhen auf unterschiedlichen Bezugsgrößen; 1.187 MiB dürfen nicht als Laufzeit-VRAM gelten. Dasselbe Static-Mesh-Asset wird mehrfach um das Klassenzimmer herum verwendet; Screenshots bestätigen sichtbare echte Geometrie vor dem Fenster. Eine VRAM-Warnung trat auf, ihre Ursache wurde aber nicht gemessen. Für weitere Optimierung zuerst tatsächlichen VRAM-Verbrauch sowie Textur-, Schatten-, Nanite- und Kollisionskosten prüfen, statt blind Polygone zu reduzieren. Für unerreichbare Hintergründe kann das Abschalten unnötiger Kollisionen erwogen werden.

<a id="6-植被透明贴图不是几何"></a>

### 6. Vegetation: Transparente Texturen sind keine Geometrie

In Photoshop wurden lange Baumgruppen-Texturen sowie mehrere unterschiedliche RGBA-PNGs einzelner Bäume vorbereitet. Nach dem Hineinziehen in Houdini liegen sie als File COP unter `/img/comp1` vor und können nicht direkt an Copy to Points im SOP-Netz angeschlossen werden. Richtig ist, den Bilddateiparameter des COP-Dateiknotens auszulesen ($HIP und andere Variablen auflösen und Existenz prüfen), unter /mat Materialien zu erstellen, tatsächliche aufrechte Karten zu erzeugen und Materialien zuzuweisen. COP-Bilder nicht als SOP-Eingang behandeln.

Erfolgreich ausgeführte V1-Python-Shell:
- Vorhandene PNG-Pfade des File COP lesen und deduplizieren; Breite/Höhe aus PNG IHDR (oder QImageReader) lesen und das tatsächliche Seitenverhältnis der Texturen erhalten.
- Fünf Principled-Materialien `M_Forest_Tree_*` erstellen, deren Farbtexturen auf die jeweiligen ursprünglichen PNGs verweisen.
- Das vorhandene `/obj/geo2/grid1` (ZX-Boden, im Screenshot etwa 100×20, 5 rows, 13 columns) als Pflanzbereich verwenden, um das Anlegen eines beschädigten Geometry-Containers zu vermeiden.
- Python SOP `FOREST_GENERATOR` liest die Positionen der Eingangspunkte, leert anschließend die eigene Ausgabe und erzeugt aufrechte XY-Karten: Unterkante Y=Bodenhöhe, 5 Unterteilungen entlang Y, Vertex-UVs 0–1, Primitive-Attribute `shop_materialpath`, `tree_id`, Point-Attribut `wind_weight=v*v`. Kartenbreite = Höhe × ursprüngliches Bildseitenverhältnis × Width Factor. Die fünf Segmente stellen Vertices für spätere Windbewegung bereit; Windbewegung ist damit noch nicht implementiert.
- Ausgabekette `grid1 → FOREST_GENERATOR → FOREST_NORMAL → OUT_FOREST`; die spätere Transparenzreparatur verwendete `FOREST_ALPHA_FIX` erneut. Das alte grid1→uvtexture1→uvquickshade1 ist ein Vorschauzweig und darf nicht versehentlich als finale Pflanzausgabe angeschlossen werden.
- V1 wählt Texturen, Positionen und Größen zufällig nach Bodenpunkten und kann gekreuzte Doppelkarten erzeugen. Für den Nahbereich ist das erwägenswert; im Hintergrund zeigten sich aber deutlich offene Seitenansichten, zu wenige Bäume und überlappende Flächen.

<a id="7-植被-v2按实际宽度连续种树不做十字"></a>

### 7. Vegetation V2: Bäume fortlaufend nach tatsächlicher Breite setzen, ohne Kreuzkarten

Die in V1 geprüften MATERIALS, RATIOS, make_card() und UV-Regeln erhalten; nur die abschließende Anordnungsschleife ersetzen und keine Materialien neu erstellen. Grundlage sind die X/Z bounds von grid1 und die Bodenhöhe Y; jede Reihe hat einen unabhängigen Seed.

```python
# 核心排列伪代码；依赖已有 make_card / MATERIALS / RATIOS
# 在 Python SOP 内运行，不是独立 Shell 脚本
cursor = xmin
previous_width = 0.0
while cursor < xmax and counter < 500:
    idx = rng.choice(available_ids)
    h = max(0.1, height * rng.uniform(1-variation, 1+variation))
    w = max(0.1, h * RATIOS[idx] * width_factor)
    left = cursor if counter == 0 else cursor - min(previous_width, w) * overlap
    x = left + w * 0.5
    # z 由排号、row_gap 与小幅 jitter 决定
    make_card(x, ground_y + offset, z, w, h, angle, idx)
    cursor = left + w
    previous_width = w
    counter += 1
```

Der obige Abschnitt ist ein Algorithmusauszug. Anfangswert von counter, Zufallszahlengenerator, Reihennummer, z/angle usw. müssen vom ursprünglichen SOP kommen; nicht direkt als vollständiges Programm einfügen. Verwendet werden `line_rows`, `line_gap`, `line_overlap`, `strip_only` sowie die vorhandenen `tree_seed`, `tree_height`, `tree_width`, `tree_random`, `tree_jitter`, `tree_rotation`, `tree_offset`. V2 verwendet die alten Density / Cross Cards-Regler nicht mehr. Zum Filtern breiter Bilder wurde RATIOS>=2 verwendet; fehlen breite Bilder, werden wieder alle Bilder genutzt. Deshalb prüfen, ob die tatsächliche lange Streifentextur importiert ist; ein aktiviertes Kontrollkästchen beweist nicht, dass ein Bild für eine ganze Reihe verwendet wird.

Endgültige Absicht des Benutzers: durchgehende Baumkronen, seitliche Überlappung und 1–3 nach vorn/hinten versetzte Reihen; im Hintergrund keine Kreuzkarten nötig. Letzte Testeinstellung: 3 Reihen, Abstand 4, Überlappung 0.45, Höhe 12, Größenvariation 0.25, Positions-jitter 0.8, Rotation 0, Mischung aus fünf Bildern. Dies sind Ausgangswerte, kein fester künstlerischer Maßstab. Wenn nach erfolgreicher Anordnung Transparenzprobleme auftreten, nur das Material ändern.

<a id="8-关键-debug透明背景必须真正不遮挡最终用户确认成功"></a>

### 8. Zentrales Debugging: Transparente Hintergründe dürfen tatsächlich nichts verdecken (abschließend vom Benutzer als erfolgreich bestätigt)

Symptom: Einzelne Bäume hatten rechteckige halbtransparente Hintergründe; vordere und hintere Karten verdeckten sich gegenseitig. Ein falscher Reparaturversuch erzeugte dunkelblaue undurchsichtige Rechtecke; ein weiterer schnitt fast sämtliche Blätter weg. Ziel ist nicht ein halbtransparentes Gesamtbild: Stämme/Blätter sollen erhalten bleiben, leere Hintergründe vollständig entfallen und mehrere Reihen natürlich ineinandergreifen.

**Tatsächliche Belege:** Bei QImage-Stichproben mit 96×96 lagen die Alpha-Bereiche der fünf PNGs bei 0–255, 0–254, 0–253, 0–253, 0–253. Transparente und hochgradig deckende Pixel sind damit bestätigt; erneutes Freistellen ist nicht nötig. Die Stichprobenbereiche sind keine pixelweise Abnahme.

| Fehlgeschlagener Versuch | Erkenntnis |
| --- | --- |
| Aufruf von `GeometryViewportSettings.setTransparencyCutoff(0.4)` | Warf im Houdini 21.0.440 des Benutzers einen AttributeError; keine nicht existierende HOM-API verwenden und ein abgebrochenes Skript nicht als erfolgreich bezeichnen |
| `ogl_alpha_shader` deaktivieren, gl_alphablend und cutoff erzwingen | Erzeugte dunkelblaue undurchsichtige Hintergründe; diese Kombination nicht mehr verwenden |
| Nur High transparency / blend wiederherstellen | Bäume erschienen, Rechtecke blieben sichtbar; Transparenzmischung allein bedeutet keinen korrekten Hintergrund-Cutout |
| Ursprüngliche PNG zusätzlich als Opacity Map zuweisen und `basecolor_useTextureAlpha` deaktivieren | Baumkronen wurden fast vollständig weggeschnitten; RGB-Grauwerte können als Maske gelesen werden, Farbhelligkeit darf echtes Alpha nicht ersetzen |
| Beliebige ähnlich benannte OpenGL spare parameters erstellen | Eine Erfolgsmeldung beweist nicht, dass der Renderer die Parameter erkennt; vorhandene reale Parameter und bestätigte Kombinationen bevorzugen |

**Letzte erfolgreiche Kombination (ausdrückliche Benutzerrückmeldung: „Hat geklappt“):**

An den fünf vorhandenen Baummaterialien nur tatsächlich existierende Parameter setzen; Alpha des ursprünglichen RGBA wiederherstellen, zusätzliche opacity-Textur deaktivieren und Deckkraftfaktor zurücksetzen. Die Einstellungen des zuletzt erfolgreichen Patches stehen unten zur Reproduktion (nicht alle Parameter sind nachweislich vorhanden oder jeweils notwendige Bedingungen):

```python
values = {
    "basecolor_useTexture": 1,
    "basecolor_useTextureAlpha": 1,
    "opaccolor_useTexture": 0,
    "ogl_use_opacitymap": 0,
    "ogl_alpha": 1.0,
    "ogl_alpha_para": 1.0,
    "ogl_transparency": 0.0,
    "ogl_alpha_shader": 1,
    "ogl_use_alpha_transparency": 1,
    "ogl_use_diffuse_map_alpha": 1,
    "opac": 1.0,
    "ogl_alpha_cutoff": 0.15,
}
for m in hou.node("/mat").children():
    if not m.name().startswith("M_Forest_Tree_"):
        continue
    for name, value in values.items():
        p = m.parm(name)
        if p is not None:
            p.set(value)
    p = m.parmTuple("opaccolor")
    if p is not None and len(p) == 3:
        p.set((1.0, 1.0, 1.0))
    # 原成功脚本还尝试对实际存在的 alpha mode 设 mask；
    # 不支持时捕获 hou.Error，不创建新参数。
```

Das vorhandene `FOREST_ALPHA_FIX` verwendet einen Detail Wrangle, dessen Inhalt nur `f@gl_alphacutoff = 0.15;` enthält; `gl_alphablend` wird nicht mehr geschrieben. Verkabelung `FOREST_NORMAL → FOREST_ALPHA_FIX → OUT_FOREST`, Bypass deaktivieren; im Viewport `useTransparency(True)` und `setTransparencyQuality(hou.viewportTransparency.Cutout)` aufrufen. Zum Schluss OUT_FOREST anzeigen und cooken. **setTransparencyCutoff nicht aufrufen und die zusätzliche opaccolor_useTexture nicht erneut aktivieren.** Der Benutzer bestätigte den Erfolg dieses tatsächlichen Ergebnisses. Es gab keine unabhängigen A/B-Tests für jeden Parameter; ein einzelner spare parameter darf daher nicht als alleinige Ursache oder universelle Reparatur gelten.

Bei der nächsten Übernahme zuerst die bestehenden erfolgreichen Materialien prüfen; alte Patches nicht automatisch erneut ausführen. Das finale UE-Material separat einstellen: Masked, Two Sided, RGB→Base Color, Alpha→Opacity Mask, bei Bedarf Clip Value, Roughness und Two Sided Foliage anpassen. Gültiges Alpha der ursprünglichen PNGs erhalten. FBX garantiert keine Übertragung der Houdini-Viewport-Materialien. Bei Bedarf fünf Texturmaterialien manuell in UE binden oder den unreal_material-Pfad der HDA separat prüfen. WPO kann über UV-Höhe oder explizite Windgewichte die Basis fixieren und Kronen leicht bewegen; das vorhandene wind_weight wird nicht garantiert automatisch per FBX an UE übertragen und muss geprüft werden. Im Hintergrund möglichst wenige Karten verwenden und viel Masked overdraw vermeiden; „wenig Geometrie“ bedeutet nicht automatisch keine Renderkosten.

<a id="9-houdini-节点定义污染不要再破坏全局-geometry"></a>

### 9. Verunreinigung von Houdini-Knotendefinitionen: Globales Geometry nicht weiter beschädigen

An diesem Tag enthielt ein neu angelegtes Object/geo automatisch classroom_generator und output0 und meldete Cannot delete a node inside a locked asset. Selbst `createNode("geo", ..., run_init_scripts=False, exact_type_name=True)` erzeugte Klassenzimmer-Unterknoten, also war dies kein gewöhnliches Initialisierungsskriptproblem. Die Diagnose zeigte, dass die aktuelle geo-Definition aus `otls/OPcustom.hda` im Benutzerkonfigurationsverzeichnis stammt, EDITABLE False.

OPcustom.hda wurde gesichert und die Object/geo-Definition anschließend gelöscht. Danach bestanden weiterhin eine Embedded-Definition von Object geo, EDITABLE False und Unable to find dialog script for geo; in einer anderen HIP zeigte geo1 Blend. **Die globale Definition wurde nicht vollständig repariert; dies war kein erfolgreicher Ansatz.** Nicht weiter blind eingebettete Definitionen oder ganze Asset-Bibliotheken per destroy / uninstall entfernen und nicht das Klassenzimmer löschen, um Bäume zu erzeugen. Backups aufbewahren. Falls eine Reparatur künftig zwingend nötig ist, zuerst betroffene HIPs und HDA-Bibliotheken separat sichern, alle gleichnamigen Definitionen, vorhandenen Instanzen und Abhängigkeiten prüfen und natives geo in einer isolierten Testsitzung verifizieren, bevor migriert wird. Eigene Typen benötigen einen separaten namespace/name (z. B. classroom_generator::1.0); Object/geo nicht überschreiben.

Tatsächlich verwendete Umgehung an diesem Tag: SOPs direkt im vorhandenen editierbaren `/obj/geo2` erstellen, kein neues Geometry Object anlegen und /obj/geo1 samt Klassenzimmernetz erhalten. Der Benutzer erzeugte erfolgreich Baumkarten; das bestätigt den begrenzten aktuellen Ablauf, keine Wiederherstellung der globalen HDA-Umgebung.

<a id="10-后续-ai-工作协议与验收顺序"></a>

### 10. Arbeitsregeln für nachfolgende KI und Reihenfolge der Abnahme

1. Zuerst diesen Abschnitt lesen, vollständigen Pfad der aktuellen HIP und Existenz der Knoten bestätigen. Den aktuellen Zustand zuerst erfragen oder auslesen, statt ihn anhand alter Dateinamen zu erraten. Bereits erfolgreiche Teile unverändert lassen.
2. Nach Fehlerebene prüfen: Form/Flächenorientierung → UVs → Materialklassifizierung/Alpha → Anordnung → FBX/HDA → tatsächliches UE-Bild. Nur die fehlerhafte Ebene reparieren; wegen Transparenz nicht die Geometrie neu schreiben.
3. Skripte müssen eigenständig, kopierbar und auf bestimmte Pfade begrenzt sein; Parametertypen und Version vorab prüfen. Möglichst bestehende Knoten wiederverwenden, alten Code und Verbindungen sichern; keine Abhängigkeit von Speicher-Variablen eines vorherigen Shell-Blocks. Tatsächlich gesetzte Parameter und fehlende Elemente melden, statt nur DONE auszugeben.
4. Bei der Asset-Abnahme Materialien, gegenseitige Verdeckung, bewegte Perspektive und Silhouette im Zielausschnitt prüfen. Gebäude sind bereits in UE; Baumkarten wurden in Houdini vom Benutzer bestätigt. Finale UE-Vegetationsmaterialien/Windbewegung, HDA-Paketierung und Gesamtleistung müssen separat abgenommen werden. Ohne unabhängiges Auslesen der aktuellen HIP, Quell-PNGs oder des UE-Projekts auf dem realen System stützt sich dieser Text auf Benutzerscreenshots, Shell-Ausgaben und Benutzerbestätigung.
5. Beide Hintergrundwerkzeuge sollen wiederverwendbar sein, zunächst aber die sichtbare Szene von Chapter 2 bedienen. Einen vorübergehenden Hintergrundbedarf nicht zur vollständigen Stadt-/Waldsimulation ausweiten. Technik dient der Gestaltung.

---


<a id="word-20261214-walls"></a>

## Word-Prozessbilder: Wände, Öffnungen und Parameteroberflächen

Diese Bilder wurden am 2026-12-14 direkt aus meinem hochgeladenen Word-Dokument extrahiert und zeigen zugehörige Produktionsphasen. Das Dokument enthält keine einzelnen Bildunterschriften; die Zuordnung folgt dem sichtbaren Inhalt. Produktionsdatum und Version sind unbestätigt, daher belegen die Bilder keine bestimmte Abnahme der unten beschriebenen Versionen. Originalpixel und Dateibytes bleiben erhalten; die Lesbarkeit kleiner Schrift ist durch die eingebetteten Originale begrenzt.

[Alle 29 Bilder und Quellenverzeichnis](records/project/2026-12-14-word-process-images/README.md)

![IMG001 | Dialog zur HDA-Erstellung und Asset-Node](../../records/project/2026-12-14-word-process-images/images/img001-3fa0a2d7d7e8.png)

**IMG001｜Dialog zur HDA-Erstellung und Asset-Node** · 564 × 495 px

![IMG010 | Farbcodierte Wandsegmente](../../records/project/2026-12-14-word-process-images/images/img010-f4d12a073dde.png)

**IMG010｜Farbcodierte Wandsegmente** · 665 × 339 px

![IMG011 | Raumhülle und Türöffnung](../../records/project/2026-12-14-word-process-images/images/img011-de1660787a8a.png)

**IMG011｜Raumhülle und Türöffnung** · 586 × 310 px

![IMG012 | Türelement und getrennte Wandsegmente](../../records/project/2026-12-14-word-process-images/images/img012-b8dfb64bd1e0.png)

**IMG012｜Türelement und getrennte Wandsegmente** · 468 × 260 px

![IMG013 | Türwand und Node-Netzwerk](../../records/project/2026-12-14-word-process-images/images/img013-27cad6f93ba1.png)

**IMG013｜Türwand und Node-Netzwerk** · 655 × 329 px

[![IMG015 | Fensteröffnungen und Parameterbearbeitung](../../assets/previews/site/8ed64082be66ea62.webp)](https://github.com/Linn-Qi/ue-devlog/blob/main/records/project/2026-12-14-word-process-images/images/img015-555e6f960da4.png?raw=true)

**IMG015｜Fensteröffnungen und Parameterbearbeitung** · 677 × 386 px

![IMG016 | Code-Editor und Geometrievorschau der Fensterwand](../../records/project/2026-12-14-word-process-images/images/img016-514ab6b9eabd.png)

**IMG016｜Code-Editor und Geometrievorschau der Fensterwand** · 541 × 382 px

![IMG018 | Vorschau der Fensterwände und Raumstruktur](../../records/project/2026-12-14-word-process-images/images/img018-5850b59089aa.png)

**IMG018｜Vorschau der Fensterwände und Raumstruktur** · 458 × 237 px

![IMG008 | Oberflächenbearbeitung für Houdini-Türparameter](../../records/project/2026-12-14-word-process-images/images/img008-afd872934cfb.png)

**IMG008｜Oberflächenbearbeitung für Houdini-Türparameter** · 520 × 436 px

![IMG009 | Modellierungsvorschau der Raumwand und Türöffnung in Houdini](../../records/project/2026-12-14-word-process-images/images/img009-897215cb40e8.png)

**IMG009｜Modellierungsvorschau der Raumwand und Türöffnung in Houdini** · 578 × 414 px

---

<a id="project-overview"></a>

## Projektübersicht

<a id="教室真实世界--异化世界"></a>

### Klassenzimmer: reale Welt → verfremdete Welt

Aktualisiert: 2026-11-26 (Pekinger Zeit; Aufzeichnung dieser Sitzung). Dieses Dokument dient zugleich als technische Übergabe für nachfolgende Codex-Sitzungen.

**Neueste kombinierte Basis: `E:/1126/1126.hip`.** Am 2026-11-26 wurde das vom Benutzer bestimmte `tableright`-Asset für Tische/Stühle vollständig integriert; das korrekte Klassenzimmer blieb erhalten. Nachdem der Benutzer das Ergebnis tatsächlich geöffnet hatte, bestätigte er, dass die Form von Tischen/Stühlen und Klassenzimmer dem gewünschten Ergebnis sehr nahekommt. Quellen, Knotenarchiv, ausgeführte Skripte und Vorgaben gegen Nacharbeit stehen im [Erfolgsprotokoll der 1126-Zusammenführung](#baseline-1126-merged-20261126). Der frühere erfolgreiche Export des Klassenzimmers über 40 Frames und die SP-/UE-Nutzung bleiben als eigenständiger [historischer Eintrag vom 25. November](#room-uv-animation-20261125) erhalten und sind keine neuen Belege für einen vollständigen Export der kombinierten Datei.

Ziel ist eine kontinuierliche Einstellung in Unreal Engine, in der ein reales Klassenzimmer in ein verfremdetes Klassenzimmer übergeht. Der Benutzer hat zwei visuelle Referenzen festgelegt: das normale Klassenzimmer und denselben Raum im verfremdeten Zustand. Alle weiteren Modelle, Materialien, Animationen, Beleuchtung, HDRI und Programme dienen diesen beiden Zielbildern.

- Festgelegte Hauptkamera, Komposition und wesentliche Verfremdungsbewegung erhalten; das Layout nicht wegen UV-Reparaturen beliebig neu erstellen.
- Der Benutzer plante eine **Einreichung am 2026-11-27**; sichtbare Bereiche der Einstellung und ein prüfbares fertiges Video haben Vorrang.
- Der Benutzer bestätigte, dass die Produktionskette Houdini → Substance 3D Painter (SP) → UE durchlaufen wurde; HDRI ist vorbereitet.
- Ein brauchbarer Ablauf für KI+Python-generierte Modelle und die Reparatur beschädigter Flächen liegt vor. Diese Angaben zum Fertigstellungsstand stammen aus Benutzerfeedback, nicht aus erneuten UE-Prüfungen durch den Autor dieses Dokuments.

<a id="当前决策两套独立资产"></a>

### Aktuelle Entscheidung: zwei separate Assets

| Version | Anzahl und Zweck | Aktuelle Anforderung |
| --- | --- | --- |
| Statische Version der normalen Welt | 5×5 Tische + 5×5 Stühle, also 25 Tische und 25 Stühle | Zuerst Static Mesh und Materialien prüfen; Alembic ist nicht nötig |
| Animierte Version der verfremdeten Welt | Festgelegte Komposition und Bewegung erhalten; historische Version mit 25 Tischen und 20 Stühlen, Stühle für die Komposition auf 4×5 geändert | Separat halten, repräsentative Frames bestätigen und danach alle 40 Frames prüfen |

Dies ist eine Produktionsentscheidung und **bedeutet nicht, dass beide finalen Assets bereits erstellt, exportiert und abgenommen wurden**.

Die Modelle dürfen unterschiedliche Topologie haben; am Übergang müssen jedoch Position, Pose, Anzahl, Materialien und Beleuchtung auf Kontinuität geprüft werden. Kamerabewegung oder Verdeckung können den Übergang unterstützen, garantieren aber nicht, dass unterschiedliche Anzahlen unbemerkt bleiben. Blueprint-Auslöser bzw. Umschalten der Sichtbarkeit erst nach Prüfung von Assets und Animation behandeln.

Beim Erstellen der statischen Version den Quellzweig isolieren und absolute Pfadreferenzen in Parametern prüfen. Kopierte Knoten garantieren keine unabhängigen Ausdrucksreferenzen. Das Grid der Animationsversion nicht direkt verändern, um die statische Version zu erstellen.

<a id="baseline-1126-merged-20261126"></a>

<a id="2026-11-261126-桌椅与教室完整合并用户确认接近理想效果"></a>

## 2026-11-26: Vollständige Zusammenführung von 1126-Tischen/-Stühlen und Klassenzimmer; vom Benutzer als nahezu ideal bestätigt

> **Neueste kombinierte Basis für weitere Produktion: `E:/1126/1126.hip`.** Der Benutzer öffnete diesen Pfad tatsächlich und zeigte in Houdini Frame 20 mit gleichzeitig vorhandenen Tischen/Stühlen und Klassenzimmer. Er bezeichnete es ausdrücklich als „zum ersten Mal eine Tisch-/Stuhlform und Klassenzimmerform, die der Perfektion sehr nahekommen“ und verlangte, die erfolgreiche Methode vollständig festzuhalten, um Rückschritte und Nacharbeit zu vermeiden.
>
> **Dieser Abschnitt hat Vorrang vor älteren Aussagen zu „aktueller Basis/nächsten Schritten“ weiter unten.** Das alte `1124`, `ROOM_DIRECT_UV_*` und fehlgeschlagene Patches dienen nur als historische, algorithmische und diagnostische Referenz. Sie dürfen diese Basis ohne Grundlage im aktuellen Auftrag nicht erneut überschreiben.

<a id="1-唯一工作文件与两个受保护的正确源"></a>

### 1. Einzige Arbeitsdatei und zwei geschützte korrekte Quellen

| Pfad | Identität in dieser Sitzung | Vorgaben für die weitere Arbeit |
| --- | --- | --- |
| `E:/1126/tableright.hip` | Vom Benutzer bestimmte korrekte Quelle für Tische/Stühle; tatsächlich wurde das gesamte `/obj/other` übernommen, einschließlich Tischen/Stühlen, Büchern/Papier/Stiften, UV-Caches und Originalanimation | Quelldatei unverändert lassen; nicht zum Aufräumen oder Reparieren eines anderen Bereichs überschreiben |
| `E:/1126/wallright.hip` | Vom Benutzer bestimmte korrekte Quelle für Klassenzimmer/Wände | Quelldatei unverändert lassen; diese wurde hier nicht separat hochgeladen, daher nicht behaupten, die eigenständige Datei gelesen zu haben |
| `E:/1126/1126.hip`, vor der Zusammenführung | Laut ausdrücklicher Benutzerangabe eine direkte Kopie von `wallright.hip`; tatsächlich hochgeladen, gelesen und als Klassenzimmerbasis verwendet | Einzige reguläre Arbeitsdatei, die in dieser Sitzung ersetzt werden durfte |
| **`E:/1126/1126.hip`, nach der Zusammenführung** | **Klassenzimmer und sämtliche übrigen Inhalte dieser Basis bleiben erhalten; `/obj/other` wird vollständig durch das aus `tableright` ersetzt** | **Auf dieser kombinierten Basis weiterarbeiten und den Änderungsumfang durch die jeweilige Autorisierung begrenzen** |
| `E:/1126/_merge_rollback/1126.hip` | Vom Skript erhaltene Rollback-Datei vor der Zusammenführung | **Kein Zusammenführungsergebnis; nicht zur Ansicht des erfolgreichen Zustands oder zum Weiterarbeiten verwenden** |

Hochgeladen wurden `1126.7z.001`–`.004` und `tableright.7z.001`–`.005`. Die Teile müssen in numerischer Reihenfolge verbunden und danach entpackt werden. Der Benutzer legte `E:/1126` an, um die vorherige Versionsverwirrung zu beenden; nicht erneut automatisch eine alte Nummer unter `E:/1120` als Wiederherstellungsquelle verwenden.

<a id="2-本次真正做了什么"></a>

### 2. Was tatsächlich durchgeführt wurde

Dies war eine **Dateizusammenführung unter Erhalt des vollständigen Tisch-/Stuhl-Assets**. Es wurde kein neuer UV-Algorithmus entwickelt, die Stühle wurden nicht nach dem Wandalgorithmus neu berechnet und Modell, Animation, Polygonreduktion, Unterteilung oder UV-Skalierung wurden nicht verändert, nur um Prüfungen zu bestehen.

Beide HIPs sind lesbare `070707`-odc-CPIO-Archive. Als Austauschbereich wurden Datensätze definiert, deren Namen mit `obj/other.` oder `obj/other/` beginnen. Erstere enthalten Parameter und Netzwerkinformationen des Objekts selbst, letztere sämtliche Nachfahren, Verbindungen, Keyframes, Caches und Anzeige-/Renderflags. Andere Objekte wie `other2` dürfen nicht versehentlich erfasst werden.

1. Vollständige SHA-256-Werte der hochgeladenen Dateien berechnen, um Version und Ergebnis des Entpackens der Teilarchive zu bestätigen.
2. Assetübergreifende Abhängigkeiten prüfen: Alle Materialdatensätze von `tableright` sind in der Basis vorhanden und bytegleich; der Inhalt des referenzierten `/obj/cam1` ist identisch; eingebettete Knotendefinitionen sind inhaltlich kompatibel, Abweichungen betreffen Containerdatum-/Indexmetadaten. Es wurden keine neuen externen Ressourcenabhängigkeiten hinzugefügt.
3. Archivdatensätze von `/obj/other` vollständig übertragen, einschließlich der tatsächlichen Stash-Geometrie von `UV_VERIFIED_REFERENCE_1124`. Die Positionen der beiden Abhängigkeitsladeblöcke im ursprünglichen Archiv erhalten; nicht beliebig alle Unterknoten an den Dateianfang schieben.
4. Alle Datensätze außerhalb dieses Bereichs verwenden die ursprünglichen Bytes des `1126` vor der Zusammenführung; `classroom_generator`, `geo1`, Kameras, Materialien, Szeneneinstellungen und andere Objekte wurden nicht ersetzt.
5. In eine temporäre Datei schreiben, Hash des Gesamtergebnisses und Quelle jedes Datensatzes prüfen; die Hashes der Originaleingaben bleiben unverändert. Lesbarkeit des Archivs unabhängig mit libarchive prüfen, dann das fertige Archiv erzeugen und dessen Entpack-CRC prüfen.
6. Auch das eigenständige lokale Skript für den Benutzer wurde mit den tatsächlich hochgeladenen Dateien ausgeführt und erzeugte dasselbe Ergebnis. Ein erneuter Lauf erkennt den bereits zusammengeführten Hash und beendet sich direkt. Der Code liest/schreibt und prüft nur Dateien; er startet weder UV-Unwrap noch Cooks über alle Frames oder Exporte.

**Die festen Bytebereiche dieses Vorgangs sind keine allgemeine Houdini-Merge-API.** Archivlayout und Skript-Offsets gelten nur für die beiden Eingaben mit den unten genannten exakten Hashes. Andere HIPs, durch Houdini neu gespeicherte Dateien oder geänderte Knotendefinitionen müssen erneut analysiert und hinsichtlich Grenzen und Abhängigkeiten geprüft werden. Hash-Prüfungen nicht entfernen, um „trotzdem fortzufahren“. Sind native Knotenoperationen nötig, eine für die Datei geeignete Houdini-API verwenden und den geschützten Bereich erneut prüfen.

<a id="3-文件身份和实际验证结果"></a>

### 3. Dateiidentität und tatsächliche Prüfergebnisse

| Dateiidentität | Bytes | SHA-256 |
| --- | ---: | --- |
| Hochgeladene `1126.hip`, Basis mit korrektem Klassenzimmer | 417,487,984 | `aa3c8d64c79c8e3e45dd095e6dc4b6215cfb30912df50c05a55cd0d5c5f7efa5` |
| Hochgeladene `tableright.hip`, Quelle mit korrekten Tischen/Stühlen | 540,938,171 | `fba1ccd9ab7e334ccca2c632ccd3613a3a20274893aa8aaa405b56be4af81835` |
| Offline erzeugte kombinierte `1126.hip` | 549,322,663 | `714d5ba42c2732807220de570ec520f671a30ca7b35837656d47c830ff491c80` |

- Die **1,966 Originaldatensätze** von `/obj/other` stimmen mit `tableright` überein; die übrigen **1,715 Datensätze (einschließlich Archiv-Endmarkierung)** mit der Basis.
- Nach der Zusammenführung gibt es **3,680 Inhaltsdatensätze** und eine Endmarkierung. Die Offline-Zählung ergab **762 Knoten**: Der Tisch-/Stuhlbereich umfasst einschließlich Wurzelobjekt **429**, der Klassenzimmerbereich einschließlich Wurzelobjekt **274**; der Rest sind Materialien, Kameras und andere Netzwerke.
- Bei der lokalen Analyse wurde Houdini nicht ausgeführt. Natives Öffnen und das finale Bild in Frame 20 wurden durch Screenshots und ausdrückliche Rückmeldung vom Rechner des Benutzers bestätigt. Das frühere `3/3 完成` bedeutete nur erfolgreiche Dateischreib- und Prüfvorgänge.
- Diese Hashes kennzeichnen die exakten Eingaben und die offline erzeugte Datei. Reguläres Speichern durch Houdini kann Zeitstempel, Oberflächenzustand und Archivbytes verändern; ein veränderter Hash beweist für sich keine beschädigten UVs.

Das nachprüfbare Archiv liegt unter [`records/houdini/2026-11-26-1126-merge/`](../../records/houdini/2026-11-26-1126-merge/): `manifest.json` enthält Belege und Umfang, `node_snapshot.json` Typen, Verbindungen, Flags und Fingerabdrücke der Parameter-/Keyframe-Datensätze pro Knoten; `combine_local.py` enthält das in dieser Sitzung tatsächlich ausgeführte eigenständige Skript. Das Archiv enthält keine großen HIPs oder externen FBXs und ist kein vollständiges Asset-Backup. Ohne die exakten Quelldateien kann es nicht als Eingabe zum Wiederaufbau sämtlicher Geometrie dienen.

<a id="4-桌椅成功版本的关键实接线"></a>

### 4. Entscheidende tatsächliche Verbindungen der erfolgreichen Tisch-/Stuhlversion

Die folgenden Verbindungen wurden direkt aus der zusammengeführten HIP gelesen, nicht anhand der Knotennamen vermutet:

```text
/obj/other/merge4（原动态桌椅模型）
  ↓ input 0
DESK_FINAL_UV_ON_ANIMATED_DESKS（Attribute Copy）
  ↑ input 1 = UV_VERIFIED_REFERENCE_1124（已保存几何的 Stash）
  ↓
DESK_FINAL_divide2 → DESK_FINAL_edit4
  ├─ DESK_FINAL_REDUCE_REST（Timeshift）
  ↓ input 0                     ↓ input 1
DESK_FINAL_polyreduce3
  ↓
DESK_FINAL_REPLACE_DESKS_ONLY ← DESK_FINAL_KEEP_ORIGINAL_BOOKS_AND_PENS
                               ↑ input 0 = merge1
  ├─ uvquickshade1（检查预览）
  └─ divide1 → polyreduce1 → clean1 → pack3 → rop_alembic1
```

Der erhaltene Bücher-/Papier-/Stiftzweig kommt direkt aus `merge1` und durchläuft nicht erneut das alte szenenweite `attribcopy1`, das UVs falsch überschrieb. Diese Verbindung muss dauerhaft geschützt bleiben. Input 0 von `DESK_FINAL_REPLACE_DESKS_ONLY` ist das Ergebnis mit erhaltenen Büchern/Papier/Stiften; input 1 ist das reduzierte Ergebnis der reparierten Tische/Stühle.

`UV_VERIFIED_REFERENCE_1124` ist ein echter Stash, dessen Geometrie als `geometry:`-Kodierung in `.parm` gespeichert ist; sein Parameterdatensatz ist etwa 131.8 MB groß. Eine fehlende gleichnamige `.data` bedeutet nicht, dass kein Cache vorhanden ist. Auch die alten `DESK_FINAL_ORIGINAL_UV_LOCKED`, `DESK_FINAL_UV_LOCKED`, `WOOD_DENSITY_FIXED_UV`, `IRON_DENSITY_FIXED_UV`, `IRON_TINY_AREA_FIXED_UV` bleiben mit dem vollständigen Netzwerk erhalten. Alte Rollback-Referenzen wurden hier nicht zur Verkleinerung des Projekts gelöscht.

Dass das Archiv weiterhin alte `uvautoseam`-, `uvflatten`- und `uvlayout`-Knoten enthält, bedeutet nicht, dass die aktuelle reguläre Kette pro Frame ein neues Unwrap durchführt. Zuerst tatsächliche Abhängigkeiten, Hard Locks/Caches sowie Anzeige- und Exportflags prüfen. Nicht anhand der Namen massenhaft löschen oder allein wegen ihrer Existenz die erfolgreiche Hauptkette ändern.

<a id="5-教室成功链继续保持原样"></a>

### 5. Erfolgreiche Klassenzimmerkette bleibt unverändert

```text
/obj/classroom_generator/geo1/merge4
  ↓ input 0
ROOM_UV_ANIM_INPUT
  ↑ input 1 = ROOM_ALL_UV_20261124_234637_284042（Stash）
  ↓
ROOM_UV_TAG_AS_TEXTURE
  ↓ 原翻面检查／修正、transform6
subdivide1 → DETAIL_SUBDIVIDE_2 → normal1 → bend3
  ↓
merge14 → divide1 → divide2
                       ↑ input 1 = timeshift1
  ↓
polyreduce1 → clean4 → ROOM_UV_ANIM_MATERIALS → ROOM_UV_ANIM_OUT
  ├─ ROOM_UV_ANIM_CHECK
  └─ pack1 → rop_alembic1
```

Diese Hauptkette und alle Klassenzimmerparameter stammen aus dem hochgeladenen `1126` vor der Zusammenführung; das Klassenzimmer wurde weder neu verkabelt noch neu berechnet. Das Prinzip „korrekte statische UVs auf der Low-Poly-Quelle erstellen, speichern und durch ursprüngliche Unterteilung und Animation weiterreichen“ steht im Eintrag vom 25. November unten. Der Dateiname dieses historischen Eintrags darf nicht erneut als Anweisung gelten, das aktuelle Klassenzimmer zu überschreiben.

<a id="6-仍需保留的外部资源与查看设置"></a>

### 6. Weiterhin benötigte externe Ressourcen und Anzeigeeinstellungen

Im Tisch-/Stuhlnetzwerk gespeicherte Ressourcenpfade umfassen:

- `E:/small/Book_3_Books_Set1_0.FBX`
- `E:/small/stationery_supplies_pencil_new_b.FBX`
- `E:/uv_checker_dense.png`
- Das Kameraausweichskript referenziert `/obj/cam1` und `/obj/other`.

Diese Referenzen sind in beiden Eingaben identisch; Ressourcen wurden hier weder umgeschrieben noch verschoben. Beim Umzug des gesamten Assets weiterhin prüfen, ob die Ressourcen vorhanden sind; nicht behaupten, die HIP enthalte alle FBXs und Texturen eingebettet.

Der ursprüngliche Parameter `texture_s = (1, 240, 1)` von `uvquickshade1` wurde mitsamt sämtlichen anderen Parametern übernommen und ist keine hier neu eingeführte Texturskalierung. Historische ROPs enthalten außerdem `E:/1120/animation2` und einen sehr kurzen Exportbereich; **hier wurde kein neuer Export ausgeführt und es wurden deshalb weder Pfade noch Frame-Bereiche geändert**. Künftige Exporte müssen entsprechend den aktuellen Einstellungsanforderungen des Benutzers separat geprüft werden.

<a id="7-文件已合并不等于窗口已加载本次实际发生的误会"></a>

### 7. Zusammengeführte Datei bedeutet nicht geladenes Fenster: tatsächliches Missverständnis in dieser Sitzung

Nachdem das Dateiskript auf die Festplatte geschrieben hatte, enthielt die geöffnete Houdini-Szene weiterhin den alten Speicherzustand. Der erste Benutzerscreenshot zeigte bereits `3/3 完成`, bewies aber kein erneutes Laden der Ergebnisdatei. Auf Basis des alten Viewports durfte kein weiterer Reparaturpatch ausgeführt werden.

Anschließend öffnete der Benutzer tatsächlich `E:/1126/_merge_rollback/1126.hip`. Die Titelleiste zeigte eindeutig das Rollback-Verzeichnis; im Viewport waren weiterhin alte Probleme sichtbar. Gleiche Namen für Backup und reguläre Datei können verwirren; hier sollten Lieferbenennung und Erläuterung verbessert werden. Dies ist nicht dem Benutzer anzulasten, und das Bild der Rollback-Datei ist kein Beleg für eine fehlgeschlagene neue Zusammenführung.

Zum Schluss wurde der eindeutige Pfad geöffnet:

```python
import hou
hou.hipFile.load(r"E:/1126/1126.hip")
```

Bei einer Speicherabfrage den ungespeicherten Zustand der alten Szene verwerfen, damit alte Speicherinhalte die reguläre Datei nicht überschreiben. Danach zeigte der Benutzer die korrekte Titelleiste und bestätigte ausdrücklich die kombinierte Form. Künftig den vollständigen Pfad über `hou.hipFile.path()` bestätigen; bei gleichnamigen Dateien genügt basename nicht zur Versionsbestimmung. Die intern in der hochgeladenen Basis gespeicherten `HIPFILE`/`HIPNAME` können weiterhin `wallright` lauten; der tatsächlich geöffnete Pfad darf nicht anhand dieser historisch gespeicherten Variablen erraten werden.

Künftige Backups in einem separaten Rollback-Verzeichnis mit eindeutigen `BEFORE_...`-Namen anlegen und dem Benutzer einen klaren regulären Arbeitspfad geben; keine Dutzenden Varianten mit Zeitstempeln auf oberster Ebene erzeugen. **Der vorhandene Rollback-Pfad dieser Sitzung steht in der Tabelle; Benutzerdateien nicht eigenmächtig zum Aufräumen verschieben oder löschen.**

<a id="8-后续操作约束与证据边界"></a>

### 8. Vorgaben für weitere Schritte und Grenzen der Belege

1. Zuerst diesen Abschnitt lesen, dann das tatsächlich aktuelle Projekt prüfen. Die aktuell vom Benutzer ausdrücklich freigegebene kombinierte Basis als Ausgangspunkt behandeln; nicht durch eine ältere Version oder ein fehlgeschlagenes Backup ersetzen.
2. Bereits als korrekt bestätigte Teile bleiben unverändert. Änderungsbereiche für Tische, Stühle, Bücher und Wände separat begrenzen. Wer zur Reparatur eines Teils andere Teile berührt, benötigt dafür eine ausdrückliche Grundlage im aktuellen Auftrag.
3. Beim Zusammenführen korrekter Assets die tatsächlichen Knoten, Parameter, Keyframes, UV-Caches, Originalanimation, Materialien und externen Referenzen direkt erhalten. Keine sachfremde szenenweite Neuprojektion, kein neues Unwrap, keine Polygonreduktion oder Animationsrekonstruktion.
4. Ist eine Geometriezuordnung wirklich nötig, zuerst Bauteile und Flächenecken pro Fläche prüfen. Nicht allein aufgrund gleicher Punkt-/Flächenanzahl blind nach internen Vertex-Arrays kopieren und nicht per nächstem Punkt auf Glück setzen.
5. Wiederholte UV-Berechnungen durch Caches und statische Referenzen reduzieren. Zuerst Prüfungen durchführen, die das konkrete Problem klären. Nicht standardmäßig wiederholte Houdini-Starts, erzwungene Cooks aller Frames oder große ABC-Exporte verlangen, um eine Dateizusammenführung zu belegen.
6. Bei Fehlern die ursprüngliche Arbeitsdatei schützen. Vor Lieferung Skript, Schutzbereich, Abhängigkeiten und Verhalten bei wiederholter Ausführung mit den tatsächlichen Eingaben prüfen. Eigenständigen, direkt kopierbaren Shell-Code liefern, der keine temporären Variablen alter Shell-Sitzungen benötigt.
7. `DONE`, `3/3`, Hashes, Archivlesbarkeit und ein einzelner Vorschau-Screenshot sind Belege unterschiedlicher Stufen. Bis zum tatsächlichen Öffnen und zur Benutzerbestätigung darf eine Festplattenprüfung nicht als visuelle Abnahme gelten.
8. Die aktuelle Abnahme ist das ausdrückliche positive Feedback des Benutzers zur kombinierten Form in Frame 20. **Es gibt keine neue automatische Abnahme aller 240 Frames/des vollständigen Abschnitts oder der UV-Qualität jeder Buchfläche und jedes Tisch-/Stuhlbeins; ebenso keine SP-, UE- oder ABC-Exportabnahme nach dieser Zusammenführung.** Der historische Erfolg des Klassenzimmers über 40 Frames unten bleibt eine historische Tatsache, darf aber nicht als neuer Exportbeleg der vollständigen zusammengeführten Version dienen.
9. Im aktuellen Screenshot hat `other` weiterhin ein gelbes Warnsymbol. Der genaue Warntext wurde nicht gelesen; weder Ursachen vermuten noch das bereits vom Benutzer freigegebene Netzwerk eigenmächtig umbauen, um das Symbol zu entfernen.

Hier wurden nur technische Erinnerungen und Prüfunterlagen ergänzt; HIP, Knoten, UVs oder Animation des Benutzers wurden nicht weiter verändert. Falls der Benutzer künftig konkrete Fehler nennt, auf dieser Basis lokal reparieren und alle übrigen freigegebenen Teile erhalten.


<a id="room-uv-animation-20261125"></a>

<a id="2026-11-25教室本体的正确-uv-接回原动画完整导出成功"></a>

## 2026-11-25: Korrekte Klassenzimmer-UVs wieder an die Originalanimation angeschlossen; vollständiger Export erfolgreich

> **Damals erfolgreiche Basis des Klassenzimmers vom 2026-11-25: `E:/1120/ROOM_DIRECT_UV_20261125_004415_787159.hip`.** Die aktuelle kombinierte Arbeitsdatei richtet sich nach dem [1126-Erfolgsprotokoll](#baseline-1126-merged-20261126).
>
> Bearbeitet wurde `/obj/classroom_generator/geo1`, nicht die Tisch-/Stuhlreparatur unter `/obj/other`. Korrekte statische UVs lagen bereits vor. Abschließend wurden diese über die korrekte Zuordnung in das ursprüngliche Animationsmesh geschrieben und alte UV-Verarbeitung entfernt, die sie überschrieb. Originalunterteilung, Verformung und Animationssteuerung bleiben erhalten; nicht auf einer kopierten zweiten Animation weiterarbeiten.

<a id="1-已经确认的结果以及证据范围"></a>

### 1. Bestätigte Ergebnisse und Umfang der Belege

| Punkt | Ergebnis/Beleg dieser Sitzung |
| --- | --- |
| Korrekte Quell-UVs | Tatsächliche Geometrie zweier Stashes aus der vom Benutzer hochgeladenen HIP dekodiert; die Wände zeigen erkennbare große Flächen, Streifen sowie Tür-/Fensteröffnungen |
| Anbindung an die Animation in Houdini | Der Benutzer zeigte den Ruhezustand und den verdrehten Zustand in Frame 46; das Schachbrett folgte der ursprünglichen Klassenzimmeranimation, und der Benutzer bestätigte die Korrektheit |
| Export des ganzen Abschnitts | Gemessene Benutzerrückmeldung: **insgesamt 40 Frames, Datei über 4 GB, Export in mehr als zehn Minuten abgeschlossen** |
| SP | Der Benutzer öffnete das exportierte Klassenzimmer; die Texture-Set-Liste zeigt `ROOM_*`-Kategorien und die Eingabe-UVs sind sichtbar |
| UE | Neueste Benutzerscreenshots zeigen materialisierte Wände, Boden, Vorhänge, Leuchten usw. in verfremdet gebogenem Zustand; der Benutzer bestätigt ausdrücklich die Korrektheit |
| Automatisches Materialskript | Später wurde zusätzlich Versuchscode für grundlegende Materialgrundierung in Painter bereitgestellt; noch kein Erfolgsfeedback zur Ausführung, daher kein Beleg für diesen UV-Erfolg |

Hier wurde tatsächlich ein Export abgeschlossen und Bildfeedback aus SP/UE erhalten. Es wurden nicht nur Vorschauknoten erstellt oder DONE ausgegeben. Zugleich gab es **keine automatische Prüfung jeder Fläche aller 40 Frames auf null Überlappung, null Bereichsüberschreitung und null Verzerrung**. Der abschließende Code meldet nur die Anzahl der Ecken außerhalb des Bereichs; eine Anzahl ungleich null blockiert den Export nicht automatisch.

40 ist die vom Benutzer gemeldete Gesamtzahl der Frames; daraus folgt kein bestätigter Exportbereich von `1–40`. Finale Start-/Endframes, Bildrate und genauer ABC-Dateiname wurden nicht zurückgemeldet. Frame 46 ist ein Vorschaubeleg und berechtigt nicht dazu, das Animationsende eigenmächtig auf 46, 48 oder den Timeline-Standard 240 zu setzen.

Auf Analyseseite wurden HIP, Knotenparameter, Keyframes und gespeicherte Geometrie gelesen und entpackt sowie die Zuordnungslogik geprüft; Houdini 21 wurde auf dem Analyserechner nicht gestartet. Tatsächliche Cooks, Export sowie SP- und UE-Bilder sind durch Ausführung und Feedback auf dem Rechner des Benutzers bestätigt.

<a id="2-文件档案哪些能作为基线哪些已经废弃"></a>

### 2. Dateiarchiv: brauchbare Basen und verworfene Versionen

| Datei/Daten | Zweck und Status |
| --- | --- |
| `E:/1120/1124.hip` | Eines der ursprünglichen Projekte; das einzige Originalprojekt nicht mit neuen Ergebnissen überschreiben |
| `1124_BEFORE_EXPORT_CHECK_20261124_170931_622594.hip` | Frühes Archiv dieser Klassenzimmerexport-/UV-Diagnose |
| `E:/1120/ROOM_UV_SOURCE_20261124_225735.json` | Aus `merge4` exportierte Diagnosedaten der Low-Poly-Quelle: Punkte, Punktreihenfolge pro Fläche, UVs, Gruppen und einige Attribute |
| `ROOM_UV_PREVIEW_20261124_233142_413254.hip` | Erste gespeicherte Low-Poly-UV-/Materialvorschau |
| `ROOM_ALL_UV_PREVIEW_20261124_234637_284042.hip` | Statische UV-Vorschau, auf alle Klassenzimmer-Materialklassen erweitert; kein Animationsexportergebnis |
| `ROOM_UV_ANIMATION_20261125_000554_929626.hip` | Zweig mit kopierter Animation und `uv_room_saved` wurde angelegt; Ansatz verworfen |
| `ROOM_UV_INSET_20261125_001817_905972.hip` | UVs wurden einheitlich verkleinert, um die Bereichsprüfung zu bestehen; separat angezeigte Wände blieben falsch zugeordnet, **keine erfolgreiche Version** |
| `ROOM_UV_INSET_20261125_001817_905972.7z.001`–`.004` | Vier vom Benutzer erneut hochgeladene Teile; die darin enthaltene HIP wurde tatsächlich erneut gelesen, statt nur anhand von Screenshots zu raten |
| `ROOM_BEFORE_DIRECT_UV_20261125_004415_787159.hip` | Automatisches Backup vor dem erfolgreichen Neuanschluss |
| **`ROOM_DIRECT_UV_20261125_004415_787159.hip`** | **Erfolgreich unter neuem Namen gespeicherte Datei; ursprüngliche Animationskette nutzt direkt die korrekten UVs** |

Die vier Teile in Dateinamensreihenfolge `.001 → .004` verbinden und danach entpacken. Die so erhaltene HIP des fehlgeschlagenen Zustands war 417,649,920 Bytes groß. Teile nicht anhand der UUIDs ihrer Upload-Verzeichnisse sortieren. Offline wurden 3,783 HIP-Archivdatensätze gelesen. Die Geometrie beider Stashes liegt als `geometry:`-Wert in `.parm`; eine fehlende gleichnamige `.data`-Datei bedeutet nicht, dass keine Geometrie gespeichert wurde.

Im erfolgreichen Projekt sind der Stash mit korrekten UVs und die tatsächlich verwendeten Knotenskripte gespeichert. **Reguläres Öffnen, Abspielen und Exportieren hängen weder von temporären Variablen einer alten Python Shell noch von der genannten Quell-JSON ab.** Quell-JSON und alte Projekte zur Diagnose und Rekonstruktion aufbewahren; sie müssen nicht bei jedem Öffnen des erfolgreichen Projekts erneut eingelesen werden.

<a id="3-工程实际长什么样"></a>

### 3. Tatsächlicher Projektaufbau

```text
/obj
├─ other
│  └─ 桌椅、书本、纸笔与此前 DESK_FINAL_* UV 修复
└─ classroom_generator
   └─ geo1
      ├─ 墙／地／顶、门窗、百叶、窗帘、灯具、空调、暖气
      ├─ 黑板、公告板、书架、书本纸张、管线等生成分支
      ├─ merge4                         # 教室本体源合并，含多类物体
      ├─ 原翻面修正、细分、法线、bend3 动画与后处理
      ├─ ROOM_UV_SOURCE_PREVIEW         # 已保存的第一份正确静态 UV
      └─ ROOM_ALL_UV_20261124_234637_284042
                                         # 最终采用的整套正确 UV 源 Stash
```

Beide Netzwerke besitzen häufige Namen wie `merge4` und `polyreduce1`. Skripte müssen vollständige Pfade verwenden, damit die Klassenzimmerreparatur nicht versehentlich an das Tisch-/Stuhlnetz angeschlossen wird.

Aus der erneut hochgeladenen HIP gelesene korrekte Referenzgeometrie:

| Punkte | Flächen | Flächenecken/Vertices | UVs |
| ---: | ---: | ---: | --- |
| 14,780 | 20,443 | 72,611 | Vertex-Attribut `uv`, 3 float-Komponenten pro Flächenecke |

`ROOM_Walls` umfasst davon 245 Quellflächen. Diese Anzahl gilt nur für die Low-Poly-Referenz. Nach Unterteilung, Triangulierung und Polygonreduktion besitzt das finale Modell mehr Flächen; finale Wände mit mehr als 245 Flächen beweisen keine doppelte Modellgenerierung.

<a id="两级细分是原造型动画的一部分"></a>

#### Zwei Unterteilungsstufen sind Teil der ursprünglichen Form/Animation

Die tatsächlich gelesene Version enthält:

```text
subdivide1
  algorithm = osdbilinear
  iterations = 3
  group = * ^WIRE_FITTING ^TIED_CURTAIN_CLOTH ^TIED_CURTAIN_BAND
          ^MAT_PAPER ^MAT_BOOK_COVER ^Ceiling ^Heater

DETAIL_SUBDIVIDE_2
  algorithm = osdbilinear
  iterations = 2
  group = WIRE_FITTING TIED_CURTAIN_CLOTH TIED_CURTAIN_BAND
          MAT_PAPER MAT_BOOK_COVER Ceiling Heater
```

Die Wände benötigen diese Unterteilungen für die Verdrehung. Die erfolgreiche Reparatur reduzierte keine der beiden Stufen und stellte auch nicht alle Objekte auf dieselbe Stufe. Ein historischer Screenshot zeigte etwa 1,275,536 Vierecke, nach Divide etwa 2,551,072 Dreiecke. Das sind Screenshot-Zählungen dieser damaligen Version, keine einheitlichen Flächenzahlen aller Frames der erfolgreichen Version.

<a id="4-先得到正确的静态展开"></a>

### 4. Zuerst ein korrektes statisches Unwrap erzeugen

Ziel des korrekten Unwraps: Große Ebenen lassen ihre Struktur erkennen, Tür-/Fensteröffnungen in Wänden bleiben erhalten, lange Streifen sind durchgehend, innerhalb jedes Materialsatzes liegen die Inseln sinnvoll mit Rand in 0–1, unbeabsichtigte Überlappung wird vermieden. Gekrümmte Flächen und Kleinteile nicht zwanghaft rechteckig machen.

Die folgenden Arbeiten wurden an der Low-Poly-Quelle `merge4` ausgeführt; kein UV Layout wurde pro Frame auf der millionenflächigen Animation ausgeführt:

1. Anhand vorhandener semantischer Gruppen Wände, Boden, Decke, Holz, Metall, Papier, Bücher, Stoff usw. unterscheiden.
2. Harte Oberflächen ohne gültige UVs wie Wände, Boden und Decke anhand einheitlicher Ebenenbasen projizieren; koplanare, sich nicht überdeckende Flächen zu lesbaren Inseln zusammenfassen und Wandöffnungen erhalten.
3. Bestehende durchgehende UVs von Papier, Büchern, Vorhängen usw. möglichst übernehmen; andere harte Oberflächen in der vollständigen statischen Vorschau nach Ebenen ordnen. Bereits fertiges Wand-Unwrap erhalten.
4. Dichte nach Oberflächenfläche anpassen und Inseln anordnen. Das statische Skript verwendet deterministisches Packing mit fester Ausrichtung; jeder Materialsatz wird unabhängig in 0–1 gepackt, mit etwa 4 Pixeln einseitigem Rand bei Auflösung 2048.
5. Endliche Werte, gültige UV-Fläche und Bereich prüfen; außerdem identische Bytes der Quellpunktpositionen vor/nach dem Schreiben der UVs prüfen. Berechnungen kleiner Flächen nutzen float64, um Fehlurteile durch Auslöschung bei float32-Differenzen zu vermeiden.
6. Tatsächliche Geometrie und UVs per Stash speichern, statt nur Arrays in der Shell zu behalten. Wände und andere Kategorien separat betrachten und anschließend die Vorschau-HIP speichern.

Der anfängliche statische Packing-Algorithmus prüfte offline die Gültigkeit und Überlappung aller 20,443 Flächen. Später wurden sämtliche harten Oberflächen nochmals geordnet; das erste Prüfergebnis darf nicht automatisch als Beweis für das finale reduzierte Animationsmesh gelten. Der korrekte Wand-Stash nach erneutem Upload wurde tatsächlich dekodiert und grafisch geprüft; das zuvor erfolgreiche Layout mit großen Flächen ist weiterhin vorhanden.

<a id="15-个材质集与-uv-空间"></a>

#### 15 Materialsätze und UV-Raum

| Finale Kategorie | Wesentliche ursprüngliche Gruppen/Zweck |
| --- | --- |
| `ROOM_Walls` | `Wall__` |
| `ROOM_Floor` | `FLOOR` |
| `ROOM_Ceiling` | Strukturteile von `Ceiling`; Leuchten separat |
| `ROOM_Windows` | `Window`, `BLINDS` sowie 18 geprüfte, zuvor nicht klassifizierte Fensterbankflächen |
| `ROOM_Wood` | `MAT_WOOD`, `BLACKBOARD_WOOD`, `DOOR_WOOD` |
| `ROOM_Metal` | Heizkörper, Türmetall, Rahmen, Leitungen und Klemmen, Reißzwecken, Rohrzubehör, Lautsprechermetall usw. |
| `ROOM_Fixtures` | `AC`, Lautsprechergehäuse und -gitter |
| `ROOM_Glass` | `DOOR_GLASS` |
| `ROOM_Blackboard` | Gruppen für Tafelrückseite, Oberfläche, Kreide und Filz |
| `ROOM_DisplayBoard` | `MAT_BOARD` |
| `ROOM_Paper` | `MAT_PAPER`, `MAT_POSTER` |
| `ROOM_Books` | `MAT_BOOK_COVER` |
| `ROOM_Tape` | `MAT_TAPE` |
| `ROOM_Curtain` | `TIED_CURTAIN_CLOTH`, `TIED_CURTAIN_BAND` |
| `ROOM_Lights` | `light`, `zhao`; ursprünglich teilweise in Ceiling enthalten, bei der Klassifizierung ausdrücklich getrennt |

Jeder Materialsatz nutzt unabhängig seinen eigenen 0–1-Bereich. Deshalb liegen verschiedene Materialsätze auf derselben Zeichenfläche übereinander, wenn die UVs des gesamten Raums gemeinsam angezeigt werden. Das bedeutet keine fehlerhafte Überlappung innerhalb eines Materialsatzes. **Hier traten jedoch auch bei separat angezeigten Wänden große Dreiecke zwischen Inseln und stark verzerrte Schachbretter auf. Das war ein tatsächlicher Fehler und darf nicht als „nur Überlagerung“ erklärt werden.**

Ebenso bedeutet dreieckige Geometrie keine zerstückelten UV-Inseln pro Dreieck. Dreieckslinien innerhalb zusammenhängender Inseln sind normal. Inselgrenzen, Kontinuität, Öffnungen und Schachbrettmuster am Modell beurteilen, statt nur innere Linien zu zählen.

<a id="5-原始错误链与真正的覆盖点"></a>

### 5. Ursprüngliche fehlerhafte Kette und tatsächlicher Überschreibpunkt

```text
merge4
→ BOARD_WIRE_FACE_CHECK
→ BOARD_WIRE_FACE_FIX
→ SPEAKER_FACE_FIX
→ transform6
→ subdivide1 → DETAIL_SUBDIVIDE_2
→ normal1 → bend3 → merge14
→ divide1
→ uv_SP_FIX                 # 在动画后重新写 uv
→ divide2
→ polyreduce1 → clean4 → pack1 → rop_alembic1

divide1
→ timeshift1（frame = $F，并未冻结第 1 帧）
→ uvautoseam1 → uvflatten1 → uvlayout2
→ attribcopy1 的 input 1

uv_SP_FIX → attribcopy1 的 input 0
attribcopy1 → divide2 的 input 1（参考几何）
```

Der zweite Eingang von `divide2` ist keine beliebig löschbare nutzlose Leitung. SideFX Divide unterstützt Referenzgeometrie zur Beurteilung der Konvexifizierung und nutzt deren Punktpositionen. In dieser Datei erhält `timeshift1` die `$F`-Zeitsemantik; alte Naht-, Flatten- und Layout-Operationen bearbeiten ausschließlich `uv`. Abschließend wurde diese Positionsreferenz direkt an `timeshift1` angeschlossen; die Abhängigkeit vom dazwischenliegenden alten UV-Layout entfiel, die Referenzfunktion blieb erhalten.

Im Archiv steht `copydata` von `attribcopy1` auf off und `copyp` auf on. Nicht allein aus dem Namen schließen, dass UVs bereits korrekt kopiert werden. Auch den hier vorgenommenen Anschluss der Referenzeingabe nicht auf andere Projekte übertragen; zuerst prüfen, ob deren zweiter Eingang Position oder Topologie verändert.

<a id="6-最终成功接线正确-uv-直接进入原动画"></a>

### 6. Finale erfolgreiche Verkabelung: Korrekte UVs direkt in die Originalanimation

```text
merge4（原来的、可随时间更新的模型输入）
  ↓ input 0
ROOM_UV_ANIM_INPUT
  ↑ input 1 = ROOM_ALL_UV_20261124_234637_284042（正确 UV Stash）
  │ 只按对应面角写正式 vertex uv，不从 Stash 复制 P
  ↓
ROOM_UV_TAG_AS_TEXTURE
  │ setattribtypeinfo(0, "vertex", "uv", "texturecoord")
  ↓
BOARD_WIRE_FACE_CHECK → BOARD_WIRE_FACE_FIX → SPEAKER_FACE_FIX
  ↓
transform6 → subdivide1 → DETAIL_SUBDIVIDE_2 → normal1
  ↓
bend3（原节点、原关键帧、原控制器）→ merge14 → divide1
  ↓
divide2（input 0 = divide1；input 1 = 原 timeshift1）
  ↓
polyreduce1（原参数，seamattribs = * ^N）→ clean4
  ↓
ROOM_UV_ANIM_MATERIALS（按传下来的 15 类分配材质）
  ↓
ROOM_UV_ANIM_OUT（校验正式 UV、清理最终属性和分组；不重排、不缩放）
  ├─ ROOM_UV_ANIM_CHECK（仅棋盘格预览）
  └─ pack1 → rop_alembic1（原正式导出）
```

Die Namen `ROOM_UV_ANIM_*` wurden historisch beibehalten. Diese erhaltenen Knoten dienen jetzt nur UVs, Materialien und Prüfungen und **bedeuten nicht, dass weiterhin ein kopiertes Animationssystem verwendet wird**. Das ursprüngliche `bend3` bleibt aktiv; spätere Änderungen an Originalcontrollern und Keyframes können durch dieselbe Hauptkette weiterlaufen.

Bei der erfolgreichen Installation wurden die Rohwerte der Originalparameter und die serialisierten Keyframes vor/nach der Änderung verglichen. So wurde geprüft, dass Transform, beide Unterteilungsstufen, Normalen, Bend, beide Divide, PolyReduce und Clean nicht umgeschrieben wurden. Beim UV-Kopieren wurden zusätzlich unveränderte Bytes des Quell-`P` geprüft.

**Erhalten bleiben hier Originalknoten, Parameter und Animationssteuerung; dies ist kein Versprechen bytegleicher finaler Mesh-Punkte und -Flächen.** PolyReduce berücksichtigt UV-Nähte. Nach dem Wechsel auf korrekte UVs kann sich die Auswahl zusammengeführter Dreiecke ändern, auch wenn die Reduktion weiterhin 76.7% beträgt. Polygonreduktion pro Frame kann zudem Topologieänderungen erzeugen und muss zusammen mit Animation und finalem Export geprüft werden.

<a id="正确的-uv-复制单位是面局部面角"></a>

#### Die korrekte UV-Kopiereinheit ist „Fläche + lokale Flächenecke“

```python
target = g.findVertexAttrib("uv")
reference = r.findVertexAttrib("uv")
for dst_prim, ref_prim in zip(g.prims(), r.prims()):
    dst_vertices = dst_prim.vertices()
    ref_vertices = ref_prim.vertices()
    # 实际脚本在写入前检查每面点数、逐面点序和零件顺序。
    for dst_vertex, ref_vertex in zip(dst_vertices, ref_vertices):
        dst_vertex.setAttribValue(target, ref_vertex.attribValue(reference))
```

Gleiche Punkt-/Flächenzahlen und sogar gleiche Punktreihenfolgen pro Fläche garantieren für sich keine identische interne lineare Vertex-Speicherreihenfolge zweier Geometry-Details. Das frühere direkte Kopieren ganzer UV-Bytearrays zwischen Details prüfte nur die Topologie und bot diese Garantie nicht. Hier wurde auf explizite Flächeneckenzuordnung umgestellt und mit den gespeicherten 72,611 Referenzecken getestet, dass korrektes Kopieren auch bei umsortierter interner linearer Speicherung funktioniert.

Dadurch entfällt eine unsichere Annahme; **es ist nicht bewiesen, dass sie die einzige Ursache aller Schäden vor Ort war**. Die erfolgreiche Version korrigierte zugleich den Nahtschutz der regulären UVs, das Überschreiben durch altes Unwrap und die Abhängigkeit vom alten Layout.

Werden künftig Quellmodell, Kopienzahl, Flächenreihenfolge oder Boolean geändert oder neue Flächen dynamisch erzeugt, muss die Zuordnung erneut geprüft werden. Bei abweichender Topologie oder Bauteilreihenfolge stoppt das Skript. Keine blinde Zuordnung zum nächsten Punkt und erst recht keine Ersetzung der Animationspositionen durch Positionen aus dem statischen Stash.

<a id="分组与材质的保留顺序"></a>

#### Reihenfolge für den Erhalt von Gruppen und Materialien

Im Knoten zum Kopieren der Quell-UVs bleiben die ursprünglichen Gruppen erhalten; zusätzlich werden die `ROOM_*`-Kategorien der korrekten Referenz übertragen. Die Originalgruppen werden weiterhin für Unterteilung, Umkehren der Flächen und Animation verwendet und dürfen nicht vorzeitig gelöscht werden. Erst nach Abschluss sämtlicher Geometrieverarbeitung werden alte Gruppen am finalen Ausgang bereinigt, 15 Kategorien erhalten und `material_name`, `shop_materialpath` vereinheitlicht.

Die alten `unreal_material` und `material_id` werden am finalen Ausgang entfernt, damit alte Materialkennungen nicht mit neuen Kategorien kollidieren; ursprüngliche Materialknoten bleiben bestehen. Geometriegruppen, Materialpfade, Alembic Face Sets und SP Texture Sets hängen zusammen, sind aber unterschiedliche Mechanismen und müssen separat bestätigt werden.

<a id="本次实际移除的旧处理"></a>

#### Tatsächlich entfernte alte Verarbeitung in dieser Sitzung

- Fünf alte UV-Knoten: `uv_SP_FIX`, `attribcopy1`, `uvautoseam1`, `uvflatten1`, `uvlayout2`.
- Vorschau-Eingang von `uvquickshade2` auf `divide1` umgestellt, damit nach dem Löschen der Knoten keine alte Abhängigkeit verbleibt.
- Fehlerhafte kopierte Hauptkette `ROOM_ANIM_*` sowie kopierte `ROOM_UV_ANIM_PACK`, `ROOM_UV_ANIM_EXPORT_TEST`.
- Temporäre Wandansichtsknoten des fehlerhaften Zweigs.
- Korrekter statischer Stash, Originalmodellzweig und Originalanimationssystem bleiben erhalten. `uv_room_saved` wird nicht mehr mitgeführt; die Bereichsprüfung wird nicht mehr durch globale Skalierung bestanden.

<a id="7-本次排雷表不要重复采用的做法"></a>

### 7. Fehlervermeidung: Ansätze, die nicht wiederholt werden sollen

| Aufgetretenes Problem/Fehlurteil | Beleg vor Ort und korrekte Behandlung |
| --- | --- |
| Wegen langsamen Exports die Wand-Subdivide-Stufe senken | Der Benutzer bewies bereits, dass die reduzierte Verformung den Anforderungen nicht genügt. Originalunterteilung erhalten und zuerst Abhängigkeiten wiederholter UV-Berechnungen prüfen |
| Annehmen, ein Hängen bei Divide bedeute alleinige Laufzeitkosten von Divide | Die erzwungene Prüfung von Frame 39 reagierte nach Anforderung von Divide nicht mehr; abhängige Berechnungen und Speicherdruck waren beteiligt, daher keine isolierte Ursachenzuschreibung |
| UV-Nebenzweige des Exports ignorieren | Ein späteres Absturzbild zeigte ausdrücklich **Frame 23/40, Cooking Op = uvlayout2**; direkter Beleg, dass das alte UVLayout tatsächlich angefordert wurde |
| 0 Sekunden/0 Flächen unter Manual als echte Leistung werten | Teilweise wurde nur alter Cache gelesen oder kein gültiges Ergebnis erhalten. Cachezustand und tatsächlichen Cook unterscheiden |
| Auf Millionen Flächen pro Frame AutoSeam/Flatten/Layout wiederholen | Verursacht wiederholte Arbeit und instabiles Unwrap. Statische Low-Poly-Referenz einmal berechnen, in Stash speichern und anhand der Zuordnung übertragen |
| Gesamte Animation als dauerhafte Reparatur kopieren | Kopierte Parameter und Keyframes bedeuten keine laufende Verknüpfung mit Originalknoten. Abschließend wurde direkt die originale `bend3`-Hauptkette genutzt |
| Neue UVs als `uv_room_saved`, Reduktionsfeld mit `^uv_room_saved` | Die tatsächlich fehlgeschlagene Datei verwendete `* ^N ^uv_room_saved` und schloss so den Schutz der neuen UV-Nähte aus. Final werden reguläres `uv` und die ursprüngliche Regel `* ^N` verwendet |
| Erfolg nur anhand korrekter UV-Wertebereiche erklären | Falsche Reihenfolge oder Verbindungen zwischen Inseln können vollständig in 0–1 liegen. Zusätzlich einzelne Materialinseln, Schachbrett und Animation prüfen |
| Globale UV-Verkleinerung als Formreparatur | Die fehlgeschlagene Version multiplizierte UVs zur Bereichskorrektur mit festem Faktor etwa 0.92357. Das repariert weder falsche Verbindungen noch Faltungen oder Zuordnungsfehler. Separat angezeigte Wände blieben deutlich fehlerhaft; abschließend rückgängig gemacht |
| Alle fehlerhaften UVs als Überlagerung verschiedener Materialien erklären | Überlagerung des gesamten Raums kann normal sein. Ungeordnete einzelne Wände sind jedoch ein echter Fehler; die Übertragungskette muss repariert werden |
| Nur Punkt-/Flächenzahlen prüfen und UVs detailübergreifend als ganze Byteblöcke kopieren | Keine Garantie übereinstimmender Flächenecken-/interner linearer Reihenfolge. Final explizit nach Fläche und lokalem Vertex schreiben |
| Animationseingang durch statische Geometrie ersetzen | Stash liefert nur UVs; aktuelle Geometrie kommt stets aus dem ursprünglichen `merge4`. Unverändertes P vor/nach dem UV-Schreiben prüfen |
| Alle alten Gruppen vorzeitig löschen | Ursprüngliche Unterteilungsfilter, Flächenumkehr und Controller verwenden diese Gruppen weiterhin. Finalen Ausgang erst nach Geometrieverarbeitung bereinigen |
| Nicht existierende Aufrufe wie `Geometry.deletePrimAttrib` | Tatsächlich aufgetretener AttributeError. `hou.Attrib` ermitteln und `.destroy()` aufrufen; Gruppen mit `group.destroy()` löschen |
| `setDisplayFlag` an allen Knoten aufrufen | Beim Erstellen der Exportkopie meldete `RopNode` tatsächlich die fehlende Methode. SOP-Anzeige-/Render-/Template-Flags nur an `hou.SopNode` setzen |
| `needsToCook(time=...)` lokal inkompatibel | Houdini 21.0.440 akzeptierte das Schlüsselwort tatsächlich nicht. Parameterlosen Aufruf `.needsToCook()` verwenden |
| Irrtum, `geometry()` lese garantiert nur Cache | `geometry()` und `geometryNoDep()` cooken bei Bedarf; auch `infoTree(force_cook=False)` garantiert kein Überspringen verschmutzter Knoten. Bei Cacheprüfungen zuerst cookCount, needsToCook, errors prüfen |
| Beschädigung langer Base64-Skripte beim Einfügen | Fehler bei Kodierungslänge und SyntaxError traten auf. Lesbares Python als vollständiges `exec` verwenden, ohne `>>>`-/`...`-Prompts |
| Nach Absturz von Variablen der vorherigen Shell abhängen | Temporäre Wiederherstellungsskripte galten nur für die damalige Sitzung. Erfolgreiches Projekt speichert Stash und Knotencode; nach Neustart keine Abhängigkeit vom alten Speicher |
| Nur Skriptende/erfolgreiches Speichern unter neuem Namen betrachten | Installation ist keine bestandene Animations-/Exportprüfung. Abschließend repräsentative Frames, vollständigen Export sowie SP- und UE-Ergebnisse gemeinsam bestätigen |

<a id="44-个越界面角的实测记录"></a>

#### Messprotokoll der 44 Flächenecken außerhalb des Bereichs

Die Cacheprüfung in Frame 1 ergab:

```text
直到 ROOM_ANIM_divide2：
  UV min ≈ (0.001953125, 0.001953125)
  UV max ≈ (0.997962475, 0.997410178)
  非有限值 0，越界 0

旧副本 ROOM_ANIM_polyreduce1：
  UV min ≈ (-0.002175637, -0.019204516)
  UV max ≈ (0.997962475, 1.016657948)
  非有限值 0，越界面角 44
```

Damit ist für diese Kopie die **erste Bereichsabweichung** bei PolyReduce bestimmt. Es ist weder bewiesen, dass bis dahin alle Inseln qualitativ korrekt waren, noch dass eine einfache Korrektur dieser 44 Werte die UVs repariert. Die spätere separate Wandansicht zeigte weiterhin ungeordnete UVs; der Ansatz mit einheitlicher Skalierung wurde verworfen.

<a id="8-以后制作正确-uv带动画模型的顺序"></a>

### 8. Künftige Reihenfolge für „korrekte UVs + animiertes Modell“

1. **Finale Quellstruktur und Anzahl festlegen.** Genügend Unterteilungen für die gewünschte Verformung lassen; Form, Boolean oder Animation nicht vorübergehend für UVs beschädigen.
2. **Auf stabiler ruhender/unverformter Quelle abwickeln.** Inseln nach Material, Struktur und harten Kanten planen, bereits korrekte Teile erhalten; Dichte, Bereich, Rand und Überlappung je Materialsatz prüfen.
3. **Referenz und Zuordnung speichern.** Stash oder expliziter Geometriecache; Projekte mit variabler Anzahl benötigen stabile Bauteil-IDs und lokale Flächenecken-IDs. Nur Arrays in der Shell zu speichern ist kein wiederherstellbares Asset.
4. **Nur Vertex-UVs in die ursprüngliche dynamische Quelle zurückschreiben.** Flächeneckenzuordnung explizit machen und unveränderte Punktpositionen prüfen. Ruhendes P der Referenz nicht kopieren; UVs vor nachgelagerten topologieändernden Operationen einspeisen.
5. **UVs durch die weitere Verarbeitung natürlich interpolieren lassen.** Als texturecoord markieren, Originalunterteilung, Flächenumkehr, Normalen und Animation beibehalten. Späteres altes Unwrap, das neue UVs überschreibt, entfernen oder umgehen.
6. **Beziehung zwischen UVs und Polygonreduktion prüfen.** Reguläre UVs müssen an den bestehenden Nahtregeln teilnehmen. Nicht die Reduktion neue Nähte ignorieren lassen und zugleich vollständigen UV-Erhalt versprechen. Für streng fixierte Geometrie oder Animationstopologie separat eine geprüfte statische Reduktionsreferenz/einen Cache entwerfen; nicht blind anschließen.
7. **Materialien und Gruppen am Ausgang zuletzt ordnen.** Für die Produktion nötige Gruppen bis zum Abschluss der Geometrieverarbeitung erhalten, dann Materialpfade, Namen und Face Sets vereinheitlichen.
8. **Statische und animierte Ausgabe aus derselben Quelle exportieren.** SP nutzt das Referenzframe-Modell der finalen Kette, UE die Animation derselben finalen Kette. Nicht auf dem ursprünglichen Low-Poly-Stash malen und anschließend eine finale Animation mit abweichenden UVs in UE verwenden.
9. **Repräsentative Frames prüfen, dann vollständig exportieren.** Normalzustand, maximale Verdrehung und Bewegungswechsel betrachten; UVs einzelner Materialien und Schachbrett prüfen, danach gesamten Bereich exportieren und UE prüfen.
10. **Brauchbare Basis einfrieren.** Erfolgreiche HIP, zugehöriges Einzelbildmodell, Animations-ABC, Texturen und tatsächliche Exporteinstellungen speichern. Vor späteren Änderungen an Anzahl, Quelltopologie oder UVs unter neuem Namen speichern und Synchronität erneut prüfen.

<a id="9-导出给-spue使用原正式节点"></a>

### 9. Export an SP/UE: ursprüngliche reguläre Knoten verwenden

Der reguläre Animationspfad ist `/obj/classroom_generator/geo1/rop_alembic1`. Er liest die reparierte finale Ausgabe jetzt über das ursprüngliche `pack1`. `ROOM_UV_ANIM_CHECK` ist eine Schachbrettvorschau, der statische Stash eine Referenz; keiner ersetzt die reguläre Ausgabe als anderes eigenständiges Animationsasset.

| Zweck | Einstellungsbeispiel (kein zurückgemeldeter tatsächlicher finaler Dateiname) |
| --- | --- |
| SP-Referenzmodell | Alembic-Einzelframe `1 / 1 / 1`, z. B. `E:/1120/ROOM_UV_SP_F1.abc` |
| UE-Animation | Tatsächlicher Startframe/Endframe/Schrittweite 1, z. B. `E:/1120/ROOM_UV_ANIM.abc` |

- Zuerst die reparierte HIP speichern. Der ursprüngliche archivierte ROP hatte den Bereich `1–2`; vor Export des ganzen Abschnitts den tatsächlichen Bereich aktiv eintragen, statt nur den Dateinamen zu ändern.
- `Save Attributes` erhalten; das Vertex-Attributmuster `*` schließt `uv`, `N` ein. Für Face Sets **Save Non-Empty Groups as Face Sets** verwenden und die 15 Materialkategorien nach dem Import prüfen.
- Mit `Save to Disk` ausführen; das Reparaturskript exportiert nicht automatisch. Ein zusätzlicher Hintergrundprozess kann mehr Speicher verbrauchen und hängt von der gespeicherten HIP ab; kein Standard für die erste Prüfung.
- Painter unterstützt Alembic-Eingaben. Ein Projekt mit der finalen Frame-1-Datei erstellen, vorhandene UVs nutzen und erneutes automatisches Unwrap vermeiden. Texturen für das UE-Asset müssen aus diesen finalen UVs stammen.
- Diese Art Verformungsanimation in UE als **Geometry Cache** importieren; Material-Slots, Normalen, Abtastzeiten und Texturanbindung prüfen. Keine konstante Topologie pro Frame ungeprüft erzwingen oder voraussetzen.
- Alembic speichert Geometrie, UVs, Animation, Face Sets usw.; Painter-Ebenen oder UE-Materialgraphen werden nicht mit übertragen. Auch das Schachbrett ist nur ein Prüfmaterial.

<a id="10-为什么这次更快以及哪些原因还不能断言"></a>

### 10. Warum es diesmal schneller war und welche Ursachen noch nicht feststehen

Der Benutzer meldete eine Verbesserung von zuvor etwa einer Stunde mit Fehlschlag auf 40 Frames, über 4 GB und erfolgreichen Abschluss in mehr als zehn Minuten. Die zugehörigen eindeutigen Strukturänderungen:

- Korrekte UVs werden auf der Low-Poly-Quelle berechnet und gespeichert; die Animation kopiert sie über explizite Zuordnung, ohne neues Unwrap.
- Altes UV Unwrap/AutoSeam/Flatten/Layout wurde aus den regulären Exportabhängigkeiten entfernt.
- Originalanimationskette erhalten; fehlgeschlagene kopierte Animation und Rückschreibzweig für Schatten-UVs entfernt.
- Final klare 15 Material-/Face-Set-Kategorien verwendet, damit keine alten Restkategorien in die Ausgabe gelangen.

Es wurden weder neue Alembic-Kompressionseinstellungen eingeführt noch freigegebene Unterteilungsstufen zur Beschleunigung gesenkt. **Ein Profiler-Vergleich mit kontrollierten Variablen bzw. Dateistrukturvergleich fehlt. Beschleunigungsanteile lassen sich daher nicht exakt einzelnen Änderungen zuordnen; auch die Volumenänderung auf 4 GB darf nicht vollständig UVs, Material-Slots oder einer bestimmten Kompression zugeschrieben werden.** Das Ergebnis über 40 Frames ist eine Messung dieses Projekts in dieser Sitzung, keine Laufzeitgarantie für andere Rechner/Modelle.

<a id="11-留档本次成功的专用改接脚本"></a>

### 11. Archiv: spezielles erfolgreiches Neuanschlussskript dieser Sitzung

<details>
<summary>Vollständigen Code anzeigen: Migration des ROOM_UV_INSET-Diagnoseprojekts dieser Sitzung zur direkten Nutzung korrekter UVs in der Originalanimation</summary>

**Nur für das oben genannte hochgeladene Diagnoseprojekt geeignet. Im bereits erfolgreichen `ROOM_DIRECT_UV`-Projekt nicht erneut installieren.** Das Skript prüft erwartete Knoten und alte Verbindungen, erstellt zuerst ein Backup, speichert eine neue Datei und entfernt ungültiges altes Unwrap sowie kopierte Zweige. Kein allgemeiner UV-Reparaturmechanismus für beliebige Houdini-Projekte.

Als vollständigen Block in der Houdini Python Shell ausführen; Quell-Stash und spezielle Knoten müssen aus diesem Projekt stammen. Der für die Ausführung benötigte Code für UV-Kopie, Materialzuweisung und Endprüfung ist in den jeweiligen Knoten der erfolgreichen HIP gespeichert. Der vollständige Installer hier dient nur dem Archiv der einmaligen Migration und muss im Alltag nicht erneut ausgeführt werden.

```python
exec(r"""
import hou
import json
from datetime import datetime

net = hou.node('/obj/classroom_generator/geo1')
names = ['merge4', 'BOARD_WIRE_FACE_CHECK', 'subdivide1',
         'DETAIL_SUBDIVIDE_2', 'bend3', 'divide1', 'divide2',
         'timeshift1', 'polyreduce1', 'clean4', 'pack1', 'rop_alembic1',
         'ROOM_UV_ANIM_INPUT', 'ROOM_UV_TAG_AS_TEXTURE',
         'ROOM_UV_ANIM_MATERIALS', 'ROOM_UV_ANIM_OUT', 'ROOM_UV_ANIM_CHECK']
if net is None or any(net.node(s) is None for s in names):
    raise RuntimeError('请打开刚上传的 ROOM_UV_INSET 工程，节点不匹配，停止。')
if abs(hou.frame() - 1) > 0.001:
    raise RuntimeError('请先停在第 1 帧。')
nodes = {s: net.node(s) for s in names}
if nodes['BOARD_WIRE_FACE_CHECK'].input(0) != nodes['merge4']:
    raise RuntimeError('原链已经改变或已安装，不重复修改。')
bind = nodes['ROOM_UV_ANIM_INPUT']
ref = bind.input(1)
if ref is None or ref.name() != 'ROOM_ALL_UV_20261124_234637_284042':
    raise RuntimeError('正确 UV 的来源不匹配，停止。')
old_uv_names = ['uv_SP_FIX', 'attribcopy1', 'uvlayout2', 'uvflatten1', 'uvautoseam1']
if any(net.node(s) is None for s in old_uv_names):
    raise RuntimeError('旧 UV 分支与上传文件不同，停止。')
allowed_consumers = set(old_uv_names + ['divide2', 'uvquickshade2'])
for name in old_uv_names:
    if any(n.name() not in allowed_consumers for n in net.node(name).outputs()):
        raise RuntimeError('旧 UV 节点还有其他用途，停止：' + name)

hou.setUpdateMode(hou.updateMode.Manual)
rg = ref.geometry()
labels = sorted(g.name() for g in rg.primGroups() if g.name().startswith('ROOM_'))
if len(labels) != 15 or rg.findVertexAttrib('uv') is None:
    raise RuntimeError('正确 UV 的材质分组或顶点属性不匹配。')
paths = []
for label in labels:
    values = {p.attribValue('shop_materialpath') for p in rg.findPrimGroup(label).prims()}
    if len(values) != 1 or not next(iter(values)):
        raise RuntimeError('参考材质分配不一致：' + label)
    paths.append(next(iter(values)))

# Verify that the original deformation and geometry parameters are untouched.
watch_names = ['transform6', 'subdivide1', 'DETAIL_SUBDIVIDE_2', 'normal1',
               'bend3', 'divide1', 'divide2', 'polyreduce1', 'clean4']
watched = [p for s in watch_names for p in net.node(s).parms()]
before = [(p.rawValue(), tuple(k.asCode() for k in p.keyframes())) for p in watched]

bind_code = '''import hou
n = hou.pwd()
g = n.geometry()
g.clear()
g.merge(n.input(0).geometry())
r = n.input(1).geometry()
gp, rp = g.prims(), r.prims()
if len(gp) != len(rp) or g.intrinsicValue('pointcount') != r.intrinsicValue('pointcount'):
    raise hou.NodeError('源模型拓扑改变，停止复制 UV。')
for name in ('name', 'part'):
    if g.findPrimAttrib(name) is not None and r.findPrimAttrib(name) is not None:
        if g.primStringAttribValues(name) != r.primStringAttribValues(name):
            raise hou.NodeError('零件顺序改变：' + name)
before_p = g.pointFloatAttribValuesAsString('P')
point_uv = g.findPointAttrib('uv')
if point_uv is not None:
    point_uv.destroy()
target = g.findVertexAttrib('uv')
if target is None:
    target = g.addAttrib(hou.attribType.Vertex, 'uv', (0.0, 0.0, 0.0))
reference = r.findVertexAttrib('uv')
if reference is None or target.size() != reference.size():
    raise hou.NodeError('UV 属性格式不匹配。')
for dst, src in zip(gp, rp):
    dv, sv = dst.vertices(), src.vertices()
    if tuple(v.point().number() for v in dv) != tuple(v.point().number() for v in sv):
        raise hou.NodeError('面顶点顺序改变，停止：' + str(dst.number()))
    for a, b in zip(dv, sv):
        a.setAttribValue(target, b.attribValue(reference))
for source_group in r.primGroups():
    if source_group.name().startswith('ROOM_'):
        old_group = g.findPrimGroup(source_group.name())
        if old_group is not None:
            old_group.destroy()
        group = g.createPrimGroup(source_group.name())
        group.add([gp[p.number()] for p in source_group.prims()])
if g.pointFloatAttribValuesAsString('P') != before_p:
    raise hou.NodeError('位置校验失败。')
'''

material_code = 'int slot = -1;\n'
for j, label in enumerate(labels):
    material_code += 'if (inprimgroup(0, ' + json.dumps(label) + ', @primnum)) slot = ' + str(j) + ';\n'
material_code += 'if (slot < 0) { error("Missing UV material group"); return; }\n'
material_code += 'string labels[] = array(' + ','.join(json.dumps(s) for s in labels) + ');\n'
material_code += 'string paths[] = array(' + ','.join(json.dumps(s) for s in paths) + ');\n'
material_code += 's@material_name = labels[slot];\ns@shop_materialpath = paths[slot];\n'

final_code = '''import hou, numpy as np
n = hou.pwd()
g = n.geometry()
g.clear()
g.merge(n.input(0).geometry())
if g.findVertexAttrib('uv') is None:
    raise hou.NodeError('正式 UV 缺失，停止。')
uv = np.frombuffer(g.vertexFloatAttribValuesAsString('uv'), dtype=np.float32).reshape(-1, 3)
if not uv.size or not np.isfinite(uv).all():
    raise hou.NodeError('正式 UV 数据无效，停止。')
outside = int(np.sum(((uv[:, :2] < -1e-5) | (uv[:, :2] > 1.00001)).any(axis=1)))
print('最终 UV 检查，第', hou.frame(), '帧；越界角点：', outside)
for name in ('unreal_material', 'material_id'):
    a = g.findPrimAttrib(name)
    if a is not None:
        a.destroy()
for group in list(g.primGroups()):
    if group.name() not in LABELS:
        group.destroy()
'''.replace('LABELS', repr(labels))
compile(bind_code, 'bind_uv', 'exec')
compile(final_code, 'final_uv', 'exec')

stamp = datetime.now().strftime('%Y%m%d_%H%M%S_%f')
backup = 'E:/1120/ROOM_BEFORE_DIRECT_UV_' + stamp + '.hip'
target = 'E:/1120/ROOM_DIRECT_UV_' + stamp + '.hip'
hou.hipFile.save(file_name=backup)
print('备份已保存：' + backup)
ref.setDisplayFlag(True)

bind.parm('python').set(bind_code)
bind.setInput(0, nodes['merge4'])
info = nodes['ROOM_UV_TAG_AS_TEXTURE']
info.setInput(0, bind)
info.parm('class').set('detail')
info.parm('snippet').set('setattribtypeinfo(0, "vertex", "uv", "texturecoord");')
nodes['BOARD_WIRE_FACE_CHECK'].setInput(0, info)
nodes['divide2'].setInput(0, nodes['divide1'])
nodes['divide2'].setInput(1, nodes['timeshift1'])
old_checker = net.node('uvquickshade2')
if old_checker is not None:
    old_checker.setInput(0, nodes['divide1'])

materials = nodes['ROOM_UV_ANIM_MATERIALS']
materials.setInput(0, nodes['clean4'])
materials.parm('class').set('primitive')
materials.parm('snippet').set(material_code)
out = nodes['ROOM_UV_ANIM_OUT']
out.setInput(0, materials)
out.parm('python').set(final_code)
nodes['pack1'].setInput(0, out)
nodes['ROOM_UV_ANIM_CHECK'].setInput(0, out)

if [(p.rawValue(), tuple(k.asCode() for k in p.keyframes())) for p in watched] != before:
    raise RuntimeError('原参数校验不一致，请恢复备份：' + backup)

# Save the working connections before removing obsolete nodes.
hou.hipFile.save(file_name=target)
obsolete = old_uv_names + [n.name() for n in net.children() if n.name().startswith('ROOM_ANIM_')]
obsolete += ['ROOM_UV_ANIM_PACK', 'ROOM_UV_ANIM_EXPORT_TEST',
             'ROOM_FINAL_WALLS_CHECK', 'ROOM_FINAL_WALLS_VIEW']
for name in obsolete:
    node = net.node(name)
    if node is not None:
        node.destroy()

bind.setComment('按对应面角复制正确 UV；原位置和动画输入保持。')
out.setComment('原动画链的正式 UV 输出；没有重新展开或缩放。')
check = nodes['ROOM_UV_ANIM_CHECK']
check.setRenderFlag(False)
check.setDisplayFlag(True)
check.setSelected(True, clear_all_selected=True)
hou.hipFile.save(file_name=target)
print('已另存：' + target)
print('原细分、变形、减面参数及关键帧校验一致。')
print('原动画仍使用原 bend3；正式导出仍是原 rop_alembic1。')
print('旧 UV 展开和失败副本已删除；没有执行导出。')
print('现在只更新第 1 帧的模型和 UV；未执行导出。')
hou.setUpdateMode(hou.updateMode.AutoUpdate)

""")
```

</details>

<a id="12-后续接手时的优先级"></a>

### 12. Prioritäten bei späterer Übernahme

1. Spricht der Benutzer vom „Klassenzimmerkörper/den Wänden“, zuerst `ROOM_DIRECT_UV_20261125_004415_787159.hip` öffnen und prüfen sowie Originalhauptkette und diesen Abschnitt lesen. Skripte für kopierte Animation, Schatten-UVs, INSET-Skalierung oder altes szenenweites Unwrap nicht erneut ausführen.
2. Korrekten Stash erhalten; „alte Referenzen“ nicht pauschal als Müll löschen. Das erfolgreiche aktuelle Projekt kann nach Neustart direkt weiterverwendet werden und benötigt keine alten Shell-Daten.
3. Materialien, Licht und Kameras auf dieser funktionierenden UV-/Animationsbasis bearbeiten. Den Abnahmestatus von Tischen/Stühlen unter `/obj/other` separat nach dem nächsten Abschnitt beurteilen; ein erfolgreicher Klassenzimmerexport über 40 Frames bedeutet nicht, dass alle Tisch-/Stuhlprobleme erledigt sind.
4. Bei neuen Prüfungen zuerst tatsächliche Caches und Abhängigkeiten lesen. Nicht standardmäßig erneut die gesamte Kette in Frame 39 zum Cook zwingen; Tests nur bei neuen Fehlern oder ausdrücklichem Prüfbedarf ausweiten.

Referenzen: [Referenzgeometrie-Eingang von SideFX Divide](https://www.sidefx.com/docs/houdini/nodes/sop/divide.html), [Vertex-Attributnähte von PolyReduce](https://www.sidefx.com/docs/houdini/nodes/sop/polyreduce.html), [VEX-Typ texturecoord](https://www.sidefx.com/docs/houdini/vex/functions/setattribtypeinfo.html), [HOM Vertex](https://www.sidefx.com/docs/houdini/hom/hou/Vertex.html), [Painter-Importformate](https://experienceleague.adobe.com/en/docs/substance-3d/general-knowledge/ecosystem/import-and-export-formats).

---


<a id="2026-11-24改变椅子数量替换书本后的-uv-修复"></a>

## 2026-11-24: UV-Reparatur nach Änderung der Stuhlanzahl und Austausch von Büchern

Dieser Abschnitt dokumentiert die Tisch-/Stuhlreparatur unter `/obj/other` vom 24. November; der neueste Erfolg am Klassenzimmerkörper steht darüber. Nachfolgend bleiben frühe Abläufe und historische Probleme erhalten. Alte „Ausführung ausstehend“-Einträge bedeuten nicht, dass dieser Tisch-/Stuhlpatch nicht ausgeführt wurde.

<a id="已保存版本与验收证据"></a>

### Gespeicherte Versionen und Abnahmebelege

- Originalprojekt: `E:/1120/1124.hip`, wurde vom erfolgreichen Skript dieser Sitzung nicht überschrieben.
- Backup vor dem Eingriff: `E:/1120/1124_BEFORE_UV_20261124_151657_073664.hip`.
- Erfolgreich unter neuem Namen gespeicherte Version: `E:/1120/1124_UV_CHECK_20261124_151657_073664.hip`.
- Lokale Diagnosedaten: `E:/1120/1124_UV_remaining_two.json`.
- Benutzerscreenshots zeigen die Skriptausgaben `UV_APPLIED`, `BOOK_UV_CONNECTED` und erfolgreiches Speichern der neuen Version; der Benutzer bestätigte die Brauchbarkeit des Ergebnisses.
- Screenshots enthalten Schachbrettvorschauen der statischen Anordnung in Frame 1 und der Verfremdungsbewegung in Frame 48. Das Skript prüfte außerdem übereinstimmende Vertex-Anzahl und Punktreihenfolge pro Fläche der Quelltische/-stühle in Frame 1 und 40.
- Dies sind Belege aus Skriptprüfungen, Benutzerfeedback und repräsentativen Frames; **keine Abnahme sämtlicher Animationsframes, aller Bauteile in Nahansicht, erneuten Bemalens in SP und des vollständigen Alembic-Imports in UE.**

<a id="成因旧的全场景编号不能直接用于新数量"></a>

### Ursache: Alte szenenweite Nummern gelten nicht direkt für eine neue Anzahl

Die fünf hochgeladenen Teile `1124.7z.001`–`.005` wurden verbunden und zu `1124.hip` entpackt. Verbindungen, Parameter und gesperrte Geometrie der HIP wurden offline analysiert; der Benutzer führte den Patch danach lokal in Houdini aus. In der Analyseumgebung wurde Houdini nicht gestartet.

| Daten | Punkte | Flächen | Flächenecken/Vertices |
| --- | ---: | ---: | ---: |
| Aktuelle Tische/Stühle in `merge4` | 800,880 | 752,180 | 3,034,720 |
| Altes `IRON_TINY_AREA_FIXED_UV` | 679,710 | 632,040 | 2,554,240 |

`DESK_FINAL_UV_ON_ANIMATED_DESKS` ordnete zuvor das aktuelle `merge4` und die alte gesperrte Referenz anhand von Vertex-Nummern zu. Nach Änderungen an Anzahl und Anordnung war diese szenenweite Zuordnung ungültig. Ein lediglich neu erzeugtes gewöhnliches UV Layout mit passender Anzahl verlöre die bisherigen Unwrap-/Reparaturergebnisse für Holz und Metall und eignet sich nicht zur Reparatur unter Erhalt der bestehenden Arbeit.

<a id="成功方法按独立连通零件复用已有-uv"></a>

### Erfolgreiche Methode: Vorhandene UVs pro zusammenhängendem Einzelteil wiederverwenden

1. Aktuelle Quellgeometrie der Tische/Stühle in Frame 1 holen und Punkte, Flächen, Materialien und Gruppen erhalten; nur den Austausch von Vertex-`uv` vorbereiten.
2. Teile anhand gemeinsamer Punktverbindungen trennen. In der alten gesperrten Referenz wurden **5,179 zusammenhängende Teile** erkannt.
3. Topologiesignatur aus Punktzahl, Flächenzahl, Eckenzahl je Fläche und lokaler Punktverbindungsfolge bilden. Zuerst um Translation bereinigte Koordinaten vergleichen, dann Rotation, Skalierung usw. durch affine Kleinste-Quadrate-Anpassung prüfen. Maximales Residuum und Rang der Punktmenge prüfen, um degenerierte Zuordnungen nicht zu akzeptieren.
4. Nach erfolgreichem Matching alte UVs anhand expliziter lokaler Flächeneckenzuordnung kopieren; **kein UV AutoSeam/Flatten/Layout für die ganze Klasse ausführen**. So bleiben bisherige UV-Ergebnisse für Tischplatten und Metallteile erhalten; wiederholte Stuhlteile können UVs alter Teile wiederverwenden.
5. Für zwei lokale Teile mit unterschiedlicher Gesamttopologie die unten beschriebene offline geprüfte Teilflächenzuordnung verwenden. Keine nächstgelegenen Flächen erraten und Fehlertoleranzen nicht blind erhöhen.
6. UVs für sämtliche Flächenecken und endliche Werte prüfen; Quelltopologie repräsentativer Frames prüfen; bytegleiche Quellpunktpositionen vor/nach dem UV-Schreiben bestätigen.
7. Mit Stash-Knoten `UV_VERIFIED_REFERENCE_1124` die Referenz für die aktuelle Anzahl speichern und an input 1 von `DESK_FINAL_UV_ON_ANIMATED_DESKS` anschließen. Input 0 bleibt die ursprüngliche Animationsquelle; Originalkette Divide/Edit/PolyReduce und Animationsparameter bleiben erhalten.
8. Zuerst Backup vor dem Eingriff speichern, dann Patch anschließen und abschließend unter `1124_UV_CHECK_时间戳.hip` speichern. Bei Ausnahme geänderte Eingangsverbindungen wiederherstellen und die neu erstellte Referenz entfernen.

Hier wird für die aktuelle Version **einmal eine korrekte Zuordnung neu aufgebaut**. Dies ist kein bereits realisiertes System, das bei beliebigen Anzahlen und Topologieänderungen automatisch stabil bleibt. Der Stash ist ein ruhender Snapshot der aktuellen Anzahl. Bei weiteren Änderungen an Quellmodell, Kopienzahl oder Reihenfolge muss die Zuordnung erneut geprüft und aufgebaut werden. Gleiche Teile mit alten UVs können sich UV-Bereiche teilen; individuelles Bemalen jedes Stuhls benötigt eine separate Planung für Instanzunterschiede oder Atlas.

Geschützte Quellpunktpositionen beweisen keine punktweise unveränderten nachgelagerten Ergebnisse: UV-Nähte können die Neuberechnung des vorhandenen PolyReduce beeinflussen. Die finale reduzierte Form muss weiterhin anhand von Vorschau und Export geprüft werden.

<a id="两个特殊零件完整拓扑不同但剩余面仍有对应"></a>

### Zwei Sonderteile: unterschiedliche Gesamttopologie, aber Zuordnung der erhaltenen Flächen vorhanden

Bei der frühen Version mit ausschließlich erlaubter Translation blieben 86 Teile ohne Match; nach zusätzlicher affiner Zuordnung blieben 2. Frühere Skriptläufe stoppten wegen fehlgeschlagener Gesamtprüfung vor dem Anschließen und **wendeten Änderungen an Tischen/Stühlen oder Büchern tatsächlich nicht an**. Diese Stoppmeldungen dürfen nicht als abgeschlossene Reparatur gelten.

Nachdem der Benutzer Punkte, Flächen, ursprüngliche Flächennummern und Flächeneckennummern der beiden lokalen Teile als JSON exportiert hatte, wurden offline konkrete Zuordnungen ermittelt:

| Teil | Aktuelle Punkte | Aktuelle Vierecke | Aktuelle Flächenecken | Flächeneckenbereich in alter Referenz (nullbasiert, rechtes Ende exklusiv) | Maximaler Koordinaten-Anpassungsfehler |
| --- | ---: | ---: | ---: | --- | ---: |
| Lokales Teil A | 124 | 100 | 400 | `[640, 1040)` | etwa `1.03e-6` |
| Lokales Teil B | 252 | 240 | 960 | `[55856, 56816)` | etwa `1.12e-6` |

A bestimmt anhand von Kantenadjazenz und gerichteten Flächeneckenbeziehungen einen Teil der Flächen des alten Bauteils und prüft anschließend die Koordinatenanpassung. Bei B gilt die Punktzuordnung zum alten Teil mit 252 Punkten und 250 Flächen; davon blieben 240 Flächen erhalten. Die Reparatur stellt nur UVs der erhaltenen Flächenecken wieder her; **fehlende Flächen wurden nicht ergänzt und das aktuelle Modell nicht verändert**.

Die mit float64 berechneten UV-Flächen aller 340 Flächen dieser beiden Teile sind gültig und ungleich null. Direkte Flächendifferenzen kleiner UV-Polygone mit float32 können Auslöschungsfehler erzeugen und dürfen nicht fälschlich als UV-Kollaps gelten.

Die fest kodierten Flächeneckenbereiche gelten nur für die geprüfte `1124.hip`-Referenz. Das Skript muss den SHA-256 der ursprünglichen Vertex-UV-Daten prüfen:

```text
d1bf7481a83f134fe66f17e0bf25197b48e66a027cc7cb08509930191cfbcfd3
```

Zugleich aktuelle Positionen und Reihenfolge der in der JSON angegebenen Flächenecken prüfen. **Diese beiden Bereiche nicht auf andere Versionen übertragen.** Auch die Rückzuordnung der alten Referenz zu sich selbst bestand den Test: Nach Rückzuordnung aller 5,179 Teile war das UV-Array vollständig identisch. Dieser Test prüft nur die Rückzuordnung und ersetzt keine Ausführung und Bildprüfung der aktuellen Szene.

<a id="书本保留源-uv绕过错误的旧全场景复制"></a>

### Bücher: Quell-UVs erhalten und fehlerhafte alte szenenweite Kopie umgehen

Die tatsächliche alte Kette war:

```text
merge1（当前书本／纸笔＋被标记的原桌椅）
→ attribcopy1（从 DESK_FINAL_ORIGINAL_UV_LOCKED 按旧编号覆盖 UV）
→ DESK_FINAL_KEEP_ORIGINAL_BOOKS_AND_PENS（删除标记桌椅）
```

Nach Austausch des Buchmodells zerstört ein Überschreiben mit alten UVs vor dem Abtrennen der Bücher deren eigene korrekte UVs. Der erfolgreiche Patch schloss input 0 des Erhaltungsknotens direkt an `merge1` an und entfernte weiterhin die Tisch-/Stuhlgruppe `desk_uv_replace_exact`. Damit bleiben die aktuellen Quell-UVs von Büchern/Papier/Stiften erhalten, bevor sie mit den reparierten Tischen/Stühlen in `DESK_FINAL_REPLACE_DESKS_ONLY` zusammengeführt werden.

Der Patch prüft, dass der Quellzweig Vertex-UVs besitzt und die Filtergruppe vorhanden ist; Buchmodell und dessen Animation wurden nicht geändert. Ein vorhandenes UV-Attribut allein bedeutet keine bestandene Qualitätsprüfung aller Flächen; die abschließende Bestätigung erfolgt weiterhin zusammen mit der Benutzervorschau. Wegen Büchern nicht die Tische neu abwickeln.

<a id="可恢复脚本要求"></a>

### Anforderungen an wiederherstellbare Skripte

- Der Benutzer kann Skripte nicht direkt herunterladen. Kopierbaren Houdini-Python-Shell-Code liefern oder per PowerShell ein lokales Skript schreiben und anschließend ausführen.
- **Das finale Skript muss eigenständig laufen**, Daten erneut aus der HIP lesen und darf nicht von Variablen wie `current`, `buckets`, `assigned` aus vorherigen Shell-Blöcken abhängen. Absturz oder Neustart löschen diese Variablen.
- Der Stash der finalen Version dieser Sitzung wurde mit der neuen HIP gespeichert; nach Neustart keine Abhängigkeit vom alten Shell-Speicher.
- Prüf-JSON aufbewahren: Sie ist ein externer Eingang für die erneute Ausführung dieses speziellen Patches. Nicht fälschlich behaupten, die HIP enthalte sämtliche externen Ressourcen.
- Nur die angeforderte HIP sichern/unter neuem Namen speichern, nicht das gesamte Ressourcenverzeichnis kopieren. Vor Änderungen bestehendes Projekt, Referenzhash und Verbindungen prüfen.
- Zur UV-Reparatur weder Anzahl, Layout, Animation oder Boolean ändern noch alte Rollback-Referenzen löschen. Erneutes vollständiges Unwrap der ganzen Klasse vermeiden.

<a id="教室本体导出耗时11-月-24-日历史诊断已由新成功记录更新"></a>

### Laufzeit des Klassenzimmerexports: historische Diagnose vom 24. November, durch neuen Erfolgseintrag aktualisiert

Dies ist ein separates Problem von `/obj/classroom_generator/geo1`. Früh berichtete der Benutzer von etwa einer Stunde Exportdauer und Fehlschlag um Frame 39. Damals waren die konkret zeitaufwendigen Knoten noch unbekannt; ein Bildschirmklick durfte nicht als Fehlerursache gelten.

Frühe Prüfungen ergaben `uv_SP_FIX` nach `bend3`, `polyreduce1` mit 76.7% Erhalt, `timeshift1` mit `$F` statt eingefrorenem Frame, sämtliche vier Export-Attributmuster auf `*` sowie Ausgabe aller nichtleeren Gruppen als Face Sets. Der frühe hochgeladene ROP hatte Bereich `1–2` und Pfad `E:/1120/space4.abc`; dies entspricht nicht den vollständigen Einstellungen des fehlgeschlagenen langen Exports des Benutzers.

Anschließend wurde ein erzwungener Cook von Frame 39 versucht: Nach Anforderung von Divide keine Reaktion und steigender Speicherverbrauch; der Benutzer beendete den Prozess. Es entstand keine verlässliche vollständige Laufzeitaufteilung eines Einzelbilds. Ein weiterer Export stürzte später in Frame 23/40 ab; die Oberfläche zeigte ausdrücklich eine laufende Berechnung von `uvlayout2`. Deshalb darf „hängt bei Divide“ nicht weiter als alleinige Ursache gelten und ein erneuter Cook der gesamten Kette in Frame 39 ist kein standardmäßiger nächster Schritt.

Die erneut gelesene Version enthält zwei nach Gruppen aufgeteilte Subdivide-Knoten (Stufe 3 und 2), keine bedingungslose Stufe 3 für alle Klassenzimmerobjekte. Tatsächliche Filterregeln stehen im [Erfolgsprotokoll vom 25. November](#room-uv-animation-20261125). Final wurden Originalunterteilung und Animation erhalten, alte UV-Unwrap-Abhängigkeiten entfernt und korrekte UVs direkt in die ursprüngliche Hauptkette eingespeist. Der Benutzer schloss den Export mit **40 Frames, über 4 GB und mehr als zehn Minuten** ab und zeigte SP-/UE-Ergebnisse. Alte Zustände wie „noch nicht beschleunigt, noch kein vollständiger Export“ beschreiben nur den damaligen Stand und sind durch dieses Ergebnis aktualisiert.

---

<a id="word-20261214-desks"></a>

## Word-Prozessbilder: Tisch/Stuhl-Generierung, Streuung und Nodes

Diese Bilder wurden am 2026-12-14 direkt aus meinem hochgeladenen Word-Dokument extrahiert und zeigen zugehörige Produktionsphasen. Das Dokument enthält keine einzelnen Bildunterschriften; die Zuordnung folgt dem sichtbaren Inhalt. Produktionsdatum und Version sind unbestätigt, daher belegen die Bilder keine bestimmte Abnahme der unten beschriebenen Versionen. Originalpixel und Dateibytes bleiben erhalten; die Lesbarkeit kleiner Schrift ist durch die eingebetteten Originale begrenzt.

[Alle 29 Bilder und Quellenverzeichnis](records/project/2026-12-14-word-process-images/README.md)

[![IMG019 | Tisch/Stuhl-Verteilung und Generierungsnetzwerk in Houdini](../../assets/previews/site/885eea21e7c5826a.webp)](https://github.com/Linn-Qi/ue-devlog/blob/main/records/project/2026-12-14-word-process-images/images/img019-bac0e5877f92.png?raw=true)

**IMG019｜Tisch/Stuhl-Verteilung und Generierungsnetzwerk in Houdini** · 626 × 342 px

[![IMG022 | Tisch/Stuhl-Streuung mit Parametern und Nodes](../../assets/previews/site/b3f7b1cf7981a403.webp)](https://github.com/Linn-Qi/ue-devlog/blob/main/records/project/2026-12-14-word-process-images/images/img022-a13485d2e858.png?raw=true)

**IMG022｜Tisch/Stuhl-Streuung mit Parametern und Nodes** · 569 × 273 px

[![IMG028 | Tischobjekte, Tisch/Stuhl-Anordnung und Node-Struktur](../../assets/previews/site/8a56f9d04cd204c5.webp)](https://github.com/Linn-Qi/ue-devlog/blob/main/records/project/2026-12-14-word-process-images/images/img028-0fd89ffece63.png?raw=true)

**IMG028｜Tischobjekte, Tisch/Stuhl-Anordnung und Node-Struktur** · 1268 × 808 px

[![IMG029 | Klassenraum-Assets und gegliedertes Node-Netzwerk](../../assets/previews/site/329b4e9d0da07885.webp)](https://github.com/Linn-Qi/ue-devlog/blob/main/records/project/2026-12-14-word-process-images/images/img029-60c3849a49d3.png?raw=true)

**IMG029｜Klassenraum-Assets und gegliedertes Node-Netzwerk** · 1267 × 817 px

[![IMG005 | Tisch/Stuhl-Anordnung und Attributtabelle in Houdini](../../assets/previews/site/02220f54fe6225ab.webp)](https://github.com/Linn-Qi/ue-devlog/blob/main/records/project/2026-12-14-word-process-images/images/img005-63b63d50dc67.png?raw=true)

**IMG005｜Tisch/Stuhl-Anordnung und Attributtabelle in Houdini** · 706 × 363 px

---

<a id="procedural-workflow"></a>

## Prozeduraler Workflow

<a id="1-静止参考-uv--动画几何"></a>

### 1. Ruhende UV-Referenz → animierte Geometrie

Bereits verwendeter Ablauf:

1. Aus der zusammengeführten Tisch-/Stuhlgeometrie eine ruhende Referenz in Frame 1 holen.
2. Nähte erstellen, Vertex-UVs abwickeln und anordnen.
3. Referenzergebnis sperren.
4. Vertex-`uv` in die animierte Geometrie mit gleicher Topologie und entsprechender Vertex-Zuordnung kopieren.
5. UVs mit vorhandener Positionsanimation und weiterer Geometrieverarbeitung übertragen, statt pro Animationsframe neu abzuwickeln.

Tische/Stühle: Der Benutzer beobachtete, dass Holz und einige Metallteile in SP bemalbar sind und Texturen über mehrere Bewegungsframes im Wesentlichen haften. Bücher hatten ursprünglich korrekte UVs und müssen geschützt werden. **Der Export des vollständigen Abschnitts dieses Tisch-/Stuhlpatches wird weiterhin anhand eigener Belege abgenommen.** Für den Klassenzimmerkörper wurde am 25. November der Export über 40 Frames abgeschlossen; siehe Erfolgseintrag oben.

<a id="重要边界这是按顺序复制不是稳定-id-匹配"></a>

#### Wichtige Grenze: Kopieren nach Reihenfolge, kein Matching anhand stabiler IDs

Diese Methode hängt von übereinstimmenden Punkt-, Flächen- und Vertex-Zahlen sowie Punktreihenfolge pro Fläche und Vertex-Zuordnung ab.

- Sie repariert nicht nur ein einzelnes Animationsframe.
- „UVs jedes Tischs/Stuhls automatisch nach unabhängiger ID zuordnen“ ist aber ebenfalls noch nicht realisiert.
- Gleiche Anzahlen beweisen keine gleiche Reihenfolge.
- Änderungen an Kopienzahl, Reihenfolge, Quellmodellstruktur oder Boolean-Topologie können die alte Referenz ungültig machen.
- Beim Wechsel von 20 auf 25 Stühle muss die zugehörige ruhende UV-Referenz neu aufgebaut werden; topologieabhängige Edit- und Reduktionsreferenzen prüfen. Am 2026-11-24 wurde die aktuelle Referenz durch bauteilweise Wiederverwendung alter UVs neu aufgebaut, siehe neuesten Eintrag. Es war kein neues Unwrap der ganzen Klasse.
- Für künftig variable Anzahlen vor Kopieren und Verformen stabile `piece_id` und lokale Vertex-IDs anlegen und anschließend explizit zuordnen.

<a id="2-统一纹理密度"></a>

### 2. Einheitliche Texturdichte

Nach der gesperrten ruhenden Referenz UV Layout hinzufügen, nur die angegebenen Materialgruppen bearbeiten und **Scale Islands to Match Their Surface Areas** aktivieren (interner Parameter der aktuellen Version: `correctareas`). Nach der Berechnung erneut sperren und wieder an den UV-Referenzeingang der Animation anschließen.

| Gruppe | Aktueller Zweck |
| --- | --- |
| `MAT_WOOD` | Holz |
| `MAT_IRON` | Metallteile |
| `MAT_DOWN` | Fußpolster/untere Bauteilgruppen; tatsächliches Material prüfen |

Für die Dichteanpassung von Holz und Metall liegen abgeschlossene Ausführungen durch den Benutzer vor; Holz-Schachbrettmuster und SP-Materialdarstellung wurden deutlich verbessert.

**Grenze:** Eine einheitliche durchschnittliche Inseldichte repariert nicht automatisch innere Verzerrung, Kollaps oder falsche Nähte und richtet Holzmaserung nicht automatisch aus. Kleine Inseln durch kleine Fasen, Schrauben und Haken sind normal und bedeuten keine zusätzliche Modellgenerierung.

Referenz: [SideFX UV Layout](https://www.sidefx.com/docs/houdini/nodes/sop/uvlayout.html).

<a id="3-在进入减面前携带正确-uv"></a>

### 3. Korrekte UVs vor der Polygonreduktion mitführen

Dies ist der historische Tisch-/Stuhlansatz unter `/obj/other`: Früher wurde beobachtet, dass die Anzahlen in `merge4`, `divide2`, `edit4` zwischen den geprüften Frames gleich blieben, während sich die Ausgabeanzahl des ursprünglichen `polyreduce3` änderte. Der Tisch-/Stuhlreparaturzweig überträgt UVs vor der Reduktion und stellt dem geklonten Reduktionsknoten eine ruhende Referenz bereit. Der Klassenzimmerkörper verwendet final die ursprüngliche Animationshauptkette; diesen Tisch-/Stuhlansatz nicht mechanisch auf das Klassenzimmer übertragen.

Eine veränderte Anzahl beweist für sich keinen UV-Fehler. Ohne bestätigte Zuordnung dürfen UVs einer statisch reduzierten Ausgabe jedoch nicht anhand von Indizes in eine andere animiert reduzierte Ausgabe gezwungen werden.

Referenz: [SideFX PolyReduce](https://www.sidefx.com/docs/houdini/nodes/sop/polyreduce.html).

<a id="node-breakdown"></a>

## Knotenübersicht

Die folgende Tabelle enthält die wichtigsten Namen der analysierten Tisch-/Stuhlversion unter `/obj/other`; die erfolgreiche Hauptkette des Klassenzimmerkörpers steht oben. **Bei neuer Übernahme tatsächliche Verbindungen lesen und die Version nicht anhand des Projektdateinamens erraten.**

| Knoten/Pfad | Funktion |
| --- | --- |
| `/obj/other` | Hauptobjektnetzwerk |
| `merge4` | Zusammenführung der Quelltische/-stühle |
| `MOVEABLE` | Bewegliche Tischstruktur; enthält `METAL_CUBBY`, `LEG_UP`, `WOOD`, Löcher, Schrauben und Boolean |
| `STABLE`, `SETTEL`, `MOVEABLE1`, `subnet1` | Weitere feste/bewegliche Quellstrukturen; konkrete Aufgaben richten sich nach den Verbindungen |
| `DESK_FINAL_REST_1` | Ruhende Referenz |
| `DESK_FINAL_SEAMS` | Nähte |
| `DESK_FINAL_FLATTEN` | Unwrap |
| `DESK_FINAL_UV_LOCKED` | Gesperrte Tisch-/Stuhl-UVs |
| `WOOD_DENSITY_FIXED_UV` | Referenz nach Anpassung der Holzdichte |
| `IRON_DENSITY_FIXED_UV` | Referenz nach Anpassung der Metalldichte |
| `IRON_SIDES_FIXED_UV` | Referenz zur Seitenflächenreparatur in einigen späteren Projekten; kein Nachweis, dass sämtliche Außenhüllen repariert sind |
| `DESK_FINAL_UV_ON_ANIMATED_DESKS` | Vertex-UV-Übertragung; input 0 ist animierte Geometrie, input 1 die aktuelle gesperrte Referenz |
| `DESK_FINAL_divide2`, `DESK_FINAL_edit4`, `DESK_FINAL_polyreduce3` | Nachgelagerte Verarbeitung der reparierten Tische/Stühle |
| `DESK_FINAL_REDUCE_REST` | Ruhende Referenz für geklonte Reduktion |
| `DESK_FINAL_MARK_OLD_DESKS` | Markiert ursprünglichen Tisch-/Stuhlzweig mit `desk_uv_replace_exact` |
| `DESK_FINAL_KEEP_ORIGINAL_BOOKS_AND_PENS` | Erhält Geometrie des Originalablaufs außerhalb von Tischen/Stühlen |
| `DESK_FINAL_REPLACE_DESKS_ONLY` | Führt erhaltene Inhalte und reparierte Tische/Stühle zusammen |
| `uvquickshade1` | Meist finale Vorschau |
| `IRON_SIDES_REFERENCE_PREVIEW` | Temporäre Vorschau der ruhenden Referenz; kein Animationsexportknoten |

Das ursprüngliche `edit4` des Benutzers enthält Formkorrekturen/Entfernen überzähliger Stühle. Nach Änderung der Kopienzahl können auch diese Selektionen ungültig sein; weder blind löschen noch ungeprüft weiterverwenden.

Die historische Exportkette umfasst:

```text
最终修复结果
→ divide1
→ polyreduce1
→ clean1
→ pack3
→ rop_alembic1
```

Vor dem Export tatsächliche Verbindungen prüfen. Das upstream liegende `uvquickshade3` ohne tatsächliche UVs zeigte früher eine automatische Projektion; dies beweist keine stabilen finalen UVs.

<a id="troubleshooting"></a>

## Fehlerbehebung

<a id="金属外壳上段杆uv-没消失而是过小"></a>

### Metallaußenhülle/obere Stangen: UVs fehlen nicht, sie sind zu klein

Symptom: Innenflächen des Tischfachs, obere/untere Flächen und einige Querstreben zeigen Kästchen, linke/rechte Außenplatten und einige obere Stangen dagegen kein normales Schachbrett und sind in SP schwer zu bemalen.

<a id="文件与证据来源"></a>

#### Dateien und Belegquellen

Vier `UV.7z`-Teile wurden erfolgreich verbunden und entpackt. Die tatsächliche Datei im Archiv heißt:

```text
final_R_IRON_UNIFORM_20261120_004535.hip
```

Dies ist die Version mit vereinheitlichter Metalldichte und **älter als das spätere `IRON_SIDES_FIXED`**.

In der Ausführungsumgebung wurde Houdini nicht gestartet; stattdessen wurden die in der HIP gespeicherten gesperrten Geometriedaten analysiert. Die ruhende Tisch-/Stuhlreferenz enthält:

- 679,710 Punkte;
- 632,040 Flächen;
- 2,554,240 Vertices.

Beispiel-Flächennummern gelten nur für die Topologie dieses Archivs:

| Flächennummer | Tatsächliche Fläche | UV-Fläche | UV-Fläche/tatsächliche Fläche |
| --- | ---: | ---: | ---: |
| 115036 | etwa 0.698602 | etwa 3.76048e-10 | etwa 5.38286e-10 |
| 115039 | etwa 0.698602 | etwa 3.73846e-10 | etwa 5.35134e-10 |
| 115054 | etwa 0.358679 | etwa 4.75220e-12 | etwa 1.32492e-11 |

Bei normalen großen Metallteilen beträgt das Flächenverhältnis etwa `0.00114`. Das Verhältnis der Beispielseitenplatten ist etwa zwei Millionen Mal kleiner.

**Die alte Prüfung testete nur auf UV-Fläche kleiner als `1e-12` und übersah diese Flächen mit großer tatsächlicher Fläche und winziger, aber von null verschiedener UV-Fläche.**

Prüfprinzip des neuen Patches:

```text
实际面积有效，并且：
UV 绝对面积极小，或 UV 面积／实际面积极小
→ 在静止参考中重新投影异常铁面
→ 重排铁件 UV
→ 锁定并沿用原动画传递
```

Der aktuelle relative Dichteschwellwert des Patches ist `1e-7`. Dies ist ein Reparaturparameter dieses Projekts, kein allgemeiner Standard. Winzige Fasen, nahezu degenerierte Flächen und Gleitkommafehler müssen berücksichtigt werden.

<a id="验证状态"></a>

#### Prüfstatus

- Numerische Prüfungen der Archivdaten belegen, dass die neue Bedingung die genannten Seitenplatten und Stangen erfasst.
- Das alte `IRON SIDES DONE` beweist nur das Ende des alten Skripts, keine vollständige Reparatur der Außenhüllen.
- **Für den neuesten Tiny-UV-Patch fehlt weiterhin die Benutzerbestätigung erfolgreicher Ausführung und eines bestandenen vollständigen Animationsexports.**
- Das aktuelle Metallproblem darf nicht als „vollständig behoben“ beschrieben werden.
- Boolean kann Topologie und Attribute beeinflussen, ist derzeit aber nicht als alleinige Ursache bewiesen. Außenbox oder Boolean-Knoten nicht direkt löschen.

<a id="木头密度与朝向是两件事"></a>

### Holz: Dichte und Ausrichtung sind unterschiedliche Fragen

Die Dichte wurde verbessert; einige wesentliche Tischplatten-UV-Inseln liegen weiterhin schräg.

Gedrehte UV-Inseln bedeuten weder ein schiefes Modell noch zwangsläufig Verzerrung, beeinflussen aber zweidimensionales Malen und eine einheitliche Holzmaserungsrichtung. Künftig Hauptinseln anhand der lokalen Tischplattenrichtung ausrichten und unter Erhalt dieser Ausrichtung packen. Nicht sämtliche kleinen Faseninseln zwanghaft quadratisch machen.

<a id="defaultmaterial-与材质归属"></a>

### DefaultMaterial und Materialzugehörigkeit

Materialgruppen, `shop_materialpath`, Export-Material-Slots und Painter Texture Sets sind unterschiedliche Begriffe und müssen separat geprüft werden.

Im Archiv sind tatsächlich einige `/shop`-Materialpfade vorhanden. Nicht alle DefaultMaterial-Flächen pauschal Metall zuweisen und Bauteile nicht nur anhand ihrer Namen erraten. Zur Lokalisierung in SP vorübergehend mit einer auffälligen Vollfarbe füllen und die Testebene danach entfernen.

Bei jeder UV-Aktualisierung müssen das Painter-Eingabemesh und die zugehörigen statischen/animierten UE-Assets synchronisiert werden. Bestehende Pinselstriche müssen eventuell reprojiziert werden; keinen automatischen Erhalt versprechen. Nicht nur in Painter die UVs ändern und in UE weiterhin die Animation mit alten UVs verwenden.

<a id="脚本与操作经验"></a>

### Erfahrungen mit Skripten und Bedienung

- Lieferform: **Direkt kopierbaren Houdini-Python-Shell-Code bereitstellen oder per PowerShell ein lokales Skript schreiben und ausführen**. Der Benutzer kann Skriptdateien nicht direkt herunterladen; Skripte müssen eigenständig wiederherstellbar ausführbar sein.
- Der PowerShell-Prompt lautet `PS C:\...>`, der Houdini-Python-Shell-Prompt `>>>`. Den Ausführungsort jedes Blocks eindeutig angeben.
- Wenn keine Datei erzeugt wurde, nicht wiederholt `open` ausführen; zuerst den Erzeugungsschritt prüfen.
- Mehrere PowerShell-Befehle in einen gemeinsamen Block `& { ... }` setzen und `$ErrorActionPreference='Stop'` verwenden, damit nach Fehlern keine unvollständigen Skripte weitergeschrieben werden.
- Patches müssen die Anzahl der Treffer prüfen; fragile ungeprüfte Textersetzung vermeiden.
- Bei Eingangsverbindungen von Subnetzen kann `inputNode()` `None` sein.
- Unterknoten umfassen auch `RopNode`; keine SOP-spezifischen Methoden auf sämtliche Knoten anwenden.
- Ramp-Parameter sind nicht direkt JSON-serialisierbar. Für Berichte explizit umwandeln oder `default=str` verwenden.
- `hou.Node` vor dem Löschen zuerst aus Listen entfernen; Gleichheitsvergleiche mit bereits gelöschten Knoten können `ObjectWasDeleted` auslösen.
- Zuerst sichern und unter kurzem Dateinamen speichern; bei fehlgeschlagenen Prüfungen Originalverbindungen wiederherstellen.
- „Skript beendet“ bedeutet nicht „finales Bild und vollständiger Animationsabschnitt abgenommen“.

<a id="word-20261214-engine"></a>

## Word-Prozessbilder: Houdini–UE-Integration und Prüfung

Diese Bilder wurden am 2026-12-14 direkt aus meinem hochgeladenen Word-Dokument extrahiert und zeigen zugehörige Produktionsphasen. Das Dokument enthält keine einzelnen Bildunterschriften; die Zuordnung folgt dem sichtbaren Inhalt. Produktionsdatum und Version sind unbestätigt, daher belegen die Bilder keine bestimmte Abnahme der unten beschriebenen Versionen. Originalpixel und Dateibytes bleiben erhalten; die Lesbarkeit kleiner Schrift ist durch die eingebetteten Originale begrenzt.

[Alle 29 Bilder und Quellenverzeichnis](records/project/2026-12-14-word-process-images/README.md)

[![IMG002 | Houdini-Asset und Grundgeometrie in UE](../../assets/previews/site/ea23b5285e71fd58.webp)](https://github.com/Linn-Qi/ue-devlog/blob/main/records/project/2026-12-14-word-process-images/images/img002-6143351455d8.png?raw=true)

**IMG002｜Houdini-Asset und Grundgeometrie in UE** · 583 × 344 px

[![IMG020 | Tisch/Stuhl-Anordnung und Anzeigefarben in UE](../../assets/previews/site/5f4b6ff5b96abaea.webp)](https://github.com/Linn-Qi/ue-devlog/blob/main/records/project/2026-12-14-word-process-images/images/img020-a4e23a6121e6.png?raw=true)

**IMG020｜Tisch/Stuhl-Anordnung und Anzeigefarben in UE** · 577 × 310 px

[![IMG004 | UE-Szene neben dem Houdini-Fenster für Tische/Stühle](../../assets/previews/site/5166a20b657281de.webp)](https://github.com/Linn-Qi/ue-devlog/blob/main/records/project/2026-12-14-word-process-images/images/img004-804682c2252b.png?raw=true)

**IMG004｜UE-Szene neben dem Houdini-Fenster für Tische/Stühle** · 645 × 327 px

[![IMG006 | Prüfung von Stuhl und Tischbeinen aus niedriger Perspektive in UE](../../assets/previews/site/384d8e56b4637e19.webp)](https://github.com/Linn-Qi/ue-devlog/blob/main/records/project/2026-12-14-word-process-images/images/img006-925643f653b3.png?raw=true)

**IMG006｜Prüfung von Stuhl und Tischbeinen aus niedriger Perspektive in UE** · 427 × 410 px

![IMG017 | Raum-Asset und Parameteransicht in UE](../../records/project/2026-12-14-word-process-images/images/img017-a851ea47f401.png)

**IMG017｜Raum-Asset und Parameteransicht in UE** · 469 × 212 px

![IMG007 | Houdini-Einträge in der UE-Plugin-Liste](../../records/project/2026-12-14-word-process-images/images/img007-94f58b8570a1.png)

**IMG007｜Houdini-Einträge in der UE-Plugin-Liste** · 611 × 365 px

[![IMG021 | UE Message Log: Diagnoseansicht](../../assets/previews/site/d4fbeb8ba3670f74.webp)](https://github.com/Linn-Qi/ue-devlog/blob/main/records/project/2026-12-14-word-process-images/images/img021-0c3d95b593e4.png?raw=true)

**IMG021｜UE Message Log: Diagnoseansicht** · 594 × 346 px

Plugin-Liste und Message Log dokumentieren nur Konfigurations- und Diagnoseansichten; sie bestätigen nicht sämtliche Plugin-Funktionen oder den Paketierungsablauf.

---

<a id="unreal-engine-integration"></a>

## Unreal-Engine-Integration

<a id="桌椅与静态动画切换的后续验收顺序"></a>

### Weitere Abnahmereihenfolge für Tische/Stühle und statisch/animiert-Umschaltung

Für den Klassenzimmerkörper sind der vollständige Export dieser Sitzung und die Bildbestätigung in SP/UE abgeschlossen. Folgende Aufgaben betreffen vor allem Tische/Stühle und den Übergang der vollständigen Einstellung; der bestätigte Erfolg des Klassenzimmerkörpers wird nicht zurückgesetzt.

1. **Metallreparatur**: Linke/rechte Außenplatten des Tischfachs, Innenflächen, Ober-/Unterseiten, obere Stangen, Querstreben und Haken in Nahansicht prüfen. Abdeckung, Dichte und Verzerrung beurteilen, nicht nur DONE.
2. **Statische Version**: 25 Tische + 25 Stühle mit eigenen gültigen UVs bestätigen. Einen Frame in SP importieren und Material-Slots, Bemalungsabdeckung, UV-Flächen und Holzmaserungsrichtung prüfen.
3. **Animierte Version**: Kamera und Bewegung erhalten, zuerst repräsentative Frames testen und anschließend alle 40 Frames nach UE exportieren.
4. **UE-Prüfung**: UV-Rutschen, Topologiesprünge, Durchdringungen, fehlende Materialien und sichtbare Fehler beim Wechsel zwischen statisch/animiert.
5. **Umschaltlogik**: Blueprint-Auslöser erst nach Abnahme von Assets und Kamera anschließen.

Start-/Endbereich der 40 Frames, Bildrate und Einbeziehung der Endpunkte richten sich nach der tatsächlichen Sequencer-Anordnung. Ein bestandener SP-Einzelframe bedeutet keine bestandene Gesamtanimation.

<a id="性能现状"></a>

### Aktueller Leistungsstand

**Neueste Messung am Klassenzimmerkörper: 40 Frames, über 4 GB, Abschluss in mehr als zehn Minuten; keine andere Animation und keine reduzierte Originalunterteilung.** Strukturänderungen und Grenzen der Ursachenzuschreibung stehen im Erfolgseintrag oben.

Nachfolgend bleiben frühere historische Einträge zu Tischen/Stühlen bzw. alter Kette erhalten: Der Benutzer meldete einst etwa doppelte Exportzeit pro Frame; damals gab es noch keine Bestätigung durch Profiling.

Möglicherweise werden alte Tisch-/Stuhlkette und geklonte Reparaturkette doppelt berechnet; ohne Messung nicht behaupten. Das Archiv enthält vier große gesperrte Geometrie-Snapshots, die zu den Gründen für die große HIP gehören. Die einzige Rollback-Referenz nicht zum Platzsparen löschen.

Gesperrte UVs sollen erneutes Unwrap pro Frame vermeiden. Zuerst Cook- und Schreibzeiten messen, dann die Cachestrategie festlegen. Erstmaliges Erzeugen eines Caches plus Export ist nicht unbedingt schneller; der Vorteil liegt vor allem in späterer Wiederverwendung.

<a id="results--next-steps"></a>

## Ergebnisse und nächste Schritte

<a id="状态总表"></a>

### Statusübersicht

> Die folgende Tabelle erhält historische Zustände früher Phasen. Für aktuellen Umfang und Abnahmestatus sind die Ergänzung vom 2026-12-12 am Seitenanfang und die jeweils neuesten Themeneinträge maßgeblich. Daraus keine Wiederaufnahme bereits pausierter Aufgaben ableiten.

| Punkt | Aktueller Status |
| --- | --- |
| Neueste Kombination aus Tischen/Stühlen + Klassenzimmer | `E:/1126/1126.hip` vom 2026-11-26; Benutzer öffnete die korrekte Datei und bestätigte die kombinierte Form in Frame 20 als nahezu ideal, siehe neuesten Eintrag |
| Vollständige Asset-Zusammenführung dieser Sitzung | Alle 1,966 Datensätze von `/obj/other` stammen aus tableright; die übrigen 1,715 Datensätze einschließlich Endmarkierung bleiben aus der Basis erhalten; Einzel- und Gesamtdateiprüfung bestanden |
| Vollständiger Abschnitt/Export dieser kombinierten Version | Keine neue Abnahme des vollständigen Abschnitts, sämtlicher UVs, von SP/UE oder ABC-Export; historischer erfolgreicher Klassenzimmerexport ersetzt diese Abnahme nicht |
| Houdini → SP → UE und HDRI | Vom Benutzer als durchlaufen/vorbereitet bestätigt |
| Korrekte UVs des Klassenzimmerkörpers | Am 2026-11-25 direkt in die ursprüngliche dynamische Quelle geschrieben; Originalunterteilung, Bend, Geometrieverarbeitungsparameter und Keyframes erhalten, erfolgreiche Basis ROOM_DIRECT_UV |
| Materialklassifizierung des Klassenzimmerkörpers | Final 15 ROOM_*-Kategorien; durch SP-Liste und materialisierte UE-Bilder des Benutzers bestätigt |
| Vollständige 40 Frames des Klassenzimmerkörpers | Benutzer bestätigt über 4 GB/mehr als zehn Minuten bis Exportabschluss und zeigte den gebogenen Zustand in UE; keine automatische Prüfung jeder Fläche jedes Frames |
| Quell-UVs der Bücher | Am 2026-11-24 alte szenenweite UV-Überschreibung umgangen; Vorschau vom Benutzer als brauchbar bestätigt, neue SP-/UE-Version noch zu prüfen |
| Tisch-/Stuhl-UVs nach Anzahländerung | Am 2026-11-24 alte UVs bauteilweise wiederverwendet, zwei Teilflächenzuordnungen ergänzt und erfolgreich unter neuem Namen gespeichert; Screenshots von Frame 1/48 und Benutzerfeedback bestätigen brauchbare aktuelle Vorschau |
| Übertragung ruhender Tisch-/Stuhl-Referenz-UVs auf Animation | Benutzer beobachtete bereits Anbindung über mehrere Frames; vollständiger Tisch-/Stuhlabschnitt ist unabhängig vom Klassenzimmerkörper zu beurteilen |
| Holztexturdichte | Ausgeführt und deutlich verbessert |
| Einige Metallteile und Querstreben | Verbessert |
| Außenplatten des Tischfachs, einige obere Stangen | Ursache winziger UVs durch Archivdaten bestätigt; neuester Patch wartet auf Ausführung und visuelle Abnahme |
| Ausrichtung wesentlicher Holz-UV-Inseln | Ausstehend |
| Statische Version mit 25 Tischen + 25 Stühlen | Produktionsentscheidung getroffen; finaler Export und Materialien noch abzunehmen |
| Vollständige 40 Frames der Tisch-/Stuhlanimation | Zugehöriger Export und Probleme in Nahansichten weiterhin separat zu bestätigen; Erfolg des Klassenzimmerkörpers ist kein Ersatz |
| Blueprint-Umschaltung | Spätere Arbeit |

<a id="后续-codex-接手顺序"></a>

### Reihenfolge für die Übernahme durch nachfolgende Codex-Sitzungen

1. Zuerst das [Erfolgsprotokoll der 1126-Zusammenführung](#baseline-1126-merged-20261126) lesen. `E:/1126/1126.hip` als neueste vom Benutzer freigegebene kombinierte Basis verwenden und den vollständigen geöffneten Pfad sowie den aktuell autorisierten Änderungsumfang prüfen.
2. Quellenverzeichnis, Knotensnapshots und ausgeführtes Skript unter `records/houdini/2026-11-26-1126-merge/` lesen. Beide korrekten Quellen `tableright.hip`, `wallright.hip` unverändert lassen; `_merge_rollback/1126.hip` nicht versehentlich verwenden.
3. Gemäß aktuellem Auftrag lokale Verbesserungen oder Material-, Licht- und Kameraarbeiten fortsetzen. Die alten 1124-Tisch-/Stuhleinträge und der Klassenzimmereintrag vom 25. November dienen dem technischen Verständnis; sie ersetzen nicht automatisch die aktuelle Basis und beweisen keinen bestandenen Gesamtexport dieser Sitzung.
4. Erst bei vom Benutzer tatsächlich genannten neuen Fehlern den betreffenden Bereich diagnostizieren. Nicht die ganze Klasse neu abwickeln, die Animation neu erstellen, einen anderen freigegebenen Bereich verändern oder alte fehlgeschlagene Patches erneut ausführen.

<a id="墙体沿用的原则"></a>

### Weiterhin gültiges Prinzip für Wände

Dieses Prinzip wurde in der oben beschriebenen erfolgreichen Klassenzimmerreparatur angewandt: UVs auf der ausgewählten Low-Poly-Quelle erzeugen, vor ursprünglicher Unterteilung und Verformung anhand der Zuordnung in reguläres UV zurückschreiben und zwischen Animationsframes nicht erneut abwickeln. Bei künftigen Änderungen an der Quelltopologie die Zuordnung erneut prüfen.

Wenn Wände pro Frame Boolean, Schnitte oder neue Flächen erhalten, zuerst stabile Teilbereiche, vorgeschnittene Modelle oder eine prüfbare Zuordnung entwerfen. **UVs eines eingefrorenen Frames dürfen nicht einfach in Vertex-Reihenfolge auf wechselnde Topologie kopiert werden.**


</details>
