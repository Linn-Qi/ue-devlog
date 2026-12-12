<!-- language-switch:start -->
<p align="right">
  <a href="../../../../../records/houdini/2026-12-11-pavilion-hda/README.md"><kbd>中文</kbd></a> ·
  <a href="../../../../en/records/houdini/2026-12-11-pavilion-hda/README.md"><kbd>English</kbd></a> ·
  <a href="README.md"><kbd>Deutsch ✓</kbd></a>
</p>
<!-- language-switch:end -->

<a id="参数化凉亭houdini-engine-hda-封装进展与状态更正"></a>

# Parametrischer Pavillon: Fortschritt der Houdini-Engine-HDA-Paketierung und Statuskorrekturen

Zusammengestellt am: **2026-12-12**. Dieser Eintrag unterscheidet zwischen dem ursprünglichen Generator, Offline-Prüfungen, dem vorgesehenen Ablauf des Paketierungsskripts und den noch nicht abgeschlossenen nativen Abnahmen in Houdini / UE. Das Zusammenstellungsdatum bedeutet nicht, dass ein HDA exportiert wurde oder die UE-Abnahme bestanden hat.

<a id="本次目标与目前结论"></a>

## Ziel und aktuelles Fazit

Ziel ist, den bereits vorhandenen parametrischen Pavillongenerator `PAVILION_GENERATOR` als weitergebbares Houdini Digital Asset zu paketieren. Nach Installation einer passenden Houdini-Engine-Plugin-Version im UE-Editor und mit einer geeigneten Lizenz sollen Gruppenmitglieder das Asset importieren, Länge, Breite, Höhe sowie bestehende Strukturparameter anpassen, den Cook abwarten und anschließend mit der Bake-Funktion von Houdini Engine eigene statische Meshes erzeugen können.

**Abgeschlossen sind das Paketierungs-Quellskript, eine in die Houdini Python Shell kopierbare Fassung und Offline-Prüfungen. Es gibt weder eine nachweislich erzeugte HDA-Binärdatei noch tatsächliche Abnahmeergebnisse für UE Cook / Bake.** Das ausgelieferte `Pavilion_HDA_Packager_Source.zip` ist ein Quellcodearchiv, kein HDA-Paket, das Gruppenmitglieder direkt in UE importieren können. Es darf nicht als „Das Plugin ist fertig und hat die UE-Tests bestanden“ beschrieben werden.

Diese Arbeit betrifft den Pavillongenerator. Sie ist weder das zuvor besprochene Wetter-Blueprint noch ein UE-Blueprint-`.uasset` oder ein eigenständiges Plugin, das ohne Houdini Engine in UE läuft.

<a id="已有生成器的真实结构"></a>

## Tatsächliche Struktur des vorhandenen Generators

Das aus dem hochgeladenen Projekt ausgelesene ursprüngliche eigenständige SOP-Subnetz enthält **6 interne Knoten**. Die tatsächliche Hauptkette lautet:

```text
PAV_BUILD
  → UV_TYPE
  → PAV_BEND
  → PAV_PLACE
  → PAV_NORMAL
  → output0
```

Die Aufgaben der einzelnen Abschnitte sind:

| Knoten | Aus Code oder Knotenparametern bestätigte Aufgabe |
| --- | --- |
| `PAV_BUILD` | Eingebetteter Python-Code zur Geometrieerzeugung liest die `pv_*`-Parameter des übergeordneten Subnetzes und erzeugt Bauteile, UVs an Flächenecken sowie Attribute zur Bauteil- und Materialidentität. |
| `UV_TYPE` | Kennzeichnet vertex `uv` und `uv_rest` als `texturecoord`, damit nachfolgende Verformungsknoten sie als Texturkoordinaten behandeln. |
| `PAV_BEND` | Bestehender Biegeabschnitt. |
| `PAV_PLACE` | Bestehende Gesamtplatzierung; der aktuelle Knoten transformiert den Attributbereich `P N`. |
| `PAV_NORMAL` | Gibt Vertex-Normalen `N` aus. |
| `output0` | Formale Geometrieausgabe des Subnetzes. |

Die externe formale Ausgabe `OUT_PAVILION` erhält `PAVILION_GENERATOR` direkt. Der im Screenshot zusätzlich sichtbare `PAVILION_UV_CHECKER` ist ein UV-Vorschauzweig; `reverse2` ist danach angeschlossen. Beide sind nicht Teil der oben genannten formalen Ausgabehauptkette. Dieser Paketierungsentwurf folgt der formalen Hauptkette und nimmt weder die Schachbrettvorschau noch diesen Reverse-Knoten automatisch in das ausgelieferte Asset auf.

Der Geometriecode von `PAV_BUILD` ist im Knoten gespeichert, liest die Steuerparameter dieses Subnetzes und benötigt kein separates externes Python-Modul. Der Code schreibt außerdem Primitive-Attribute wie `name`, `part`, `material_name`, `shop_materialpath`, `piece_id` und `uv_island` und erzeugt nach Bauteilen benannte Gruppen. Die drei Materialidentitäten lauten:

- `PAVILION_Wood`
- `PAVILION_Trim`
- `PAVILION_Base`

Materialidentitäten und Gruppenmitglieder lassen sich anhand ihrer Namen prüfen. Ein Teil der Gruppen entsteht im Generatorcode durch Iteration über ein Python-`set`. Die Aufzählungsreihenfolge der Gruppen darf deshalb nicht als prozessübergreifend stabile Materialidentität verwendet werden.

<a id="当前读取快照与历史默认状态必须分开"></a>

## Aktuellen ausgelesenen Stand und historische Standardwerte getrennt halten

Der Pavillon-Arbeitseintrag vom 2026-12-06 hielt einen historischen Stand fest: standardmäßig 8 Pfosten, 337 Bauteile und 59,674 Vierecksflächen. Er dokumentierte außerdem native Screenshots und eine UV-Prüfung nach einer Biegung um 12° mit anschließender Rückstellung auf 0°. Diese Belege gehören zum damaligen Generatorstand, nicht zu Tests dieses HDA-Exports.

Das diesmal hochgeladene und ausgelesene Projekt enthält einen anderen aktuellen Parameterschnappschuss. Die wichtigsten Werte sind:

| Parameter oder Ergebnis | Diesmal ausgelesener / offline reproduzierter Wert |
| --- | --- |
| `pv_length` | 7.33 |
| `pv_width` | 3.6 |
| `pv_height` | 2.8 |
| Pfostenrasterparameter | `posts_x = 5`, `posts_z = 3` |
| Plattform | Aktiviert; Sockelhöhe 0.22 |
| Biegewinkel | 0 |
| Gesamtplatzierung / Ausrichtung | Im aktuellen Schnappschuss 0 |
| UV-Modus | `uv_mode = 0`, maßabhängige Kachelung |
| UV-Kachelmaßstab / Abstand | `tile_size = 0.38`, `uv_padding = 0.002` |
| Offline-Geometrie des aktuellen Quellalgorithmus | 69,964 Punkte, 69,190 Vierecksflächen, 387 Bauteile |

**69,964 / 69,190 / 387 sind Offline-Ergebnisse des aktuellen Quellalgorithmus, keine Statistik einer bereits in Houdini exportierten neuen HDA-Instanz.** Sie dürfen die historischen Standardwerte 337 / 59,674 nicht überschreiben; beide Zahlensätze dürfen auch nicht als dieselbe Standardkonfiguration bezeichnet werden.

Das Paketierungsskript speichert die zur Laufzeit „aktuellen Parameterwerte“. Führt der Nutzer es in seinem eigenen Houdini-Projekt aus, wird die zu diesem Zeitpunkt bestätigte Form zum Anfangszustand des neuen Assets, statt erzwungen auf andere historische Standardwerte zurückzufallen. Beim Erfassen der Parameter werden GUI-Zustände wie Folder, Button, Label und Separator ausgeschlossen.

<a id="封装脚本已经实现的流程"></a>

## Bereits im Paketierungsskript implementierter Ablauf

Die folgende Logik wurde im Paketierungsskript (`build_share_hda.py`, in der Sitzung ausgelieferte Datei) implementiert. **Dies ist kein Ablaufprotokoll einer erfolgreichen nativen Ausführung in Houdini.**

<a id="1-在独立副本上准备资产"></a>

### 1. Asset in einer unabhängigen Kopie vorbereiten

Das Skript sucht den vorhandenen `PAVILION_GENERATOR`, prüft, dass es sich um ein eigenständiges SOP-Subnetz ohne externe Geometrieeingänge handelt, und kontrolliert das Vorhandensein von `PAV_BUILD`, `output0`, Länge / Breite / Höhe sowie der drei Materialparameter. Danach erfasst es die aktuellen Parameter und ursprüngliche Geometrie und kopiert den Generator in einen versteckten temporären Geometry-Container. Paketierung, Materialersetzung und Tests neuer Instanzen erfolgen sämtlich an dieser Kopie.

Das Skript speichert die ursprüngliche HIP-Datei nicht. Der Ausnahmezweig ist dafür ausgelegt, die bei diesem Lauf erzeugte temporäre Kopie und unvollständige Exportdateien zu entfernen und den vorherigen Aktualisierungsmodus / die Frameposition wiederherzustellen. Vor erfolgreichem Abschluss wird außerdem geprüft, ob die Parameterwerte des ursprünglichen Generators unverändert sind. „Das ursprüngliche Projekt bleibt unberührt“ beschreibt hier den Entwurf und Prüfumfang des Skripts; dies muss weiterhin durch die tatsächliche Ausführung bestätigt werden.

<a id="2-保留生成器参数面板并增加-ue-输出控制"></a>

### 2. Generatoroberfläche beibehalten und UE-Ausgabesteuerung ergänzen

Die bestehende `pv_*`-Oberfläche und der Geometriecode bleiben erhalten, einschließlich der vorhandenen Einstellungen für Länge / Breite / Höhe, Pfostenraster, Balken, Zierelemente, Geländer, Eingänge, UVs, Biegung und Platzierung. Eine neue Oberfläche „UE-Ausgabe und Materialien“ bietet:

- Bake-Modellname, standardmäßig `Pavilion`.
- UE-Bake-Inhaltsverzeichnis, standardmäßig `/Game/PavilionGenerated`.
- Drei optionale UE-Materialreferenzen für Holzwerk, Zierelemente und Sockel.

Die drei UE-Materialstrings verwenden die Tags `unreal_ref` / `unreal_ref_class = MaterialInterface`, damit Houdini Engine sie als entsprechende Referenzauswahl anzeigen kann; die Referenzen dürfen leer bleiben.

An der Ausgabe werden die Primitive-Attribute `unreal_output_name` und `unreal_bake_folder` ergänzt. Gibt der Nutzer UE-Materialien an, schreibt das Skript `unreal_material` anhand von `material_name`. Dies sind an Houdini Engine übergebene Ausgabeattribute. Ihre endgültigen Ausgabenamen, Materialslots und Bake-Orte müssen weiterhin in UE praktisch geprüft werden.

<a id="3-将三种简单材质放进发布副本"></a>

### 3. Drei einfache Materialien in die Veröffentlichungskopie einbetten

Der ursprüngliche Generator verwendet drei Materialpfade auf Projektebene. Damit Gruppenmitglieder kein Asset erhalten, dem das Materialnetzwerk des ursprünglichen Projekts fehlt, erstellt das Skript innerhalb der **Veröffentlichungskopie** ein Materialnetzwerk mit drei einfachen Principled-Shader-2.0-Materialien und weist sie anhand von `material_name` Holzwerk, Zierelementen und Sockel zu.

Die drei alten Materialpfade in der Veröffentlichungskopie werden geleert und ausgeblendet; ihre Vorlagenstandardwerte werden ebenfalls geleert, damit neue Instanzen keine Abhängigkeiten auf Projektebene erneut einführen. Damit werden die Materialreferenzen der ausgelieferten Kopie bewusst ersetzt. Dies darf nicht als „Alle Materialwerte bleiben unverändert erhalten“ beschrieben werden. Die bestehenden Materialparameter des ursprünglichen Projekts liegen außerhalb dieser Änderung.

Die drei eingebetteten Materialien sind einfarbige Platzhalter zur Vorschau und Unterscheidung der Bauteile, nicht das vollständige realistische Texturpaket des ursprünglichen Projekts. UE-Nutzer können über die drei neuen Referenzen eigene Materialien oder Materialinstanzen wählen. Ob Houdini Engine diese Materialien wie vorgesehen übersetzt / ersetzt, bleibt Teil der UE-Abnahme.

<a id="4-在导出前后核对造型与-uv"></a>

### 4. Form und UVs vor und nach dem Export prüfen

Das Skript erstellt Geometrie-Fingerabdrücke für den ursprünglichen Generator, die vorbereitete Kopie und die neu geladene Instanz und prüft:

- Punktpositionen `P`.
- Die Reihenfolge der Punktindizes von Flächen und Flächenecken.
- Vorhandene Werte von vertex `uv`, `uv_rest` und `N`.
- Semantische Attribute wie `name`, `part` und `material_name`.
- `piece_id` und `uv_island`.
- Nach Gruppennamen sortierte Primitive-Gruppen und ihre Mitglieder.

Zusätzlich wird geprüft, dass die Ausgabe nicht leer ist, Vertex-UVs / Normalen vorhanden sind und endliche Werte enthalten und die Materialpfade tatsächlich in das Asset zeigen. Da die Materialpfade in der Veröffentlichungskopie bewusst ersetzt werden, gehören die ursprünglichen Strings von `shop_materialpath` nicht zu den Fingerabdruckelementen, die identische Form / UVs verlangen.

Diese Prüfungen sollen nachweisen, dass die Paketierung die bestehende Geometrie und UVs nicht verändert hat. Sie beweisen nicht, dass jede Parameterkombination dieselbe Atlasanordnung beibehält.

<a id="5-显式审计外部依赖"></a>

### 5. Externe Abhängigkeiten ausdrücklich prüfen

Das Skript prüft Knotenreferenzen, Dateireferenzen und Projektpfade in String-Parametern. Verbliebene Pfade des ursprünglichen Generators, Verweise auf das Projektverzeichnis oder persönliche Datenträgerpfade werden abgewiesen; Houdinis eigene Ressourcen und Referenzen auf interne Asset-Definitionen sind erlaubt.

Hier besteht eine Implementierungsgrenze: `createDigitalAsset(ignore_external_references=False)` ersetzt allein keine vollständige Abhängigkeitsprüfung. Das Skript enthält deshalb zusätzliche ausdrückliche Prüfungen. Ob sie sämtliche bei nativer Ausführung auftretenden Abhängigkeiten abdecken, muss weiterhin durch tatsächliche Ausführung und Abnahme geklärt werden. Allein das Kopieren des Subnetzes reicht nicht, um vollständige Portabilität zu behaupten.

<a id="6-保存定义并计划用重新加载的新实例验收"></a>

### 6. Definition speichern und Abnahme mit einer neu geladenen Instanz vorsehen

Das Skript ruft Houdinis natives `createDigitalAsset` auf und speichert Parametervorlagen sowie Asset-Inhalte. Die Speicheroptionen umfassen das Beibehalten von Parametern / Anfangsinhalten, aktuelle Werte als Anfangswerte und das Sperren der Definitionsinhalte für neue Instanzen. Der Sperrzustand beim Speichern der Definition, die Wiederherstellung aktueller Parameterwerte und die Filterung von GUI-Parametern wurden im Code geprüft.

Die vorgesehene Abnahme betrachtet nicht nur die temporäre Kopie. Sie zerstört die temporäre Asset-Instanz, deinstalliert und installiert die gerade geschriebene Asset-Datei erneut und erstellt dann eine `TEST_INSTANCE`, um Folgendes zu prüfen:

1. Ob die aktuellen Parameter zu den Anfangswerten der neuen Instanz geworden sind.
2. Ob Standardgeometrie / UVs der neuen Instanz mit dem ursprünglichen Generator übereinstimmen.
3. Ob einzelne Änderungen von Länge, Breite und Höhe die Geometrie verändern und UVs / Normalen / interne Materialien dabei gültig bleiben.
4. Ob der Geometrie-Fingerabdruck nach dem Zurücksetzen der Parameter wieder dem ursprünglichen Wert entspricht.
5. Ob bei der neuen Instanz weiterhin keine externen Abhängigkeiten gefunden werden.

Der aktuelle Code verändert die drei Abmessungen mit Länge ×1.12, Breite ×1.10 und Höhe ×1.08. Dies ist noch auszuführender nativer Testcode. Das Vorliegen der Quelldatei genügt nicht, um diese Tests als bestanden zu dokumentieren; daraus darf auch nicht „Alle Strukturparameter und Extrembereiche wurden getestet“ werden.

Der Erfolgszweig schreibt die tatsächliche Houdini-Version, Lizenzkategorie, den Quellcode-Hash, gespeicherte Parameter und den Prüfstatus in `PackageManifest.json` im Asset. Danach erzeugt er ein ZIP zur Weitergabe mit HDA, README und Manifest. Erst nach erfolgreicher Ausführung und Erhalt dieser tatsächlichen Dateien kann dieser Schritt als abgeschlossen gelten.

<a id="已经完成的离线检查"></a>

## Abgeschlossene Offline-Prüfungen

Der Offline-Prüfbericht (`offline_validation.json`, in der Sitzung ausgelieferte Datei) unterscheidet ausdrücklich folgende Zustände:

| Prüfung | Durch aktuelle Belege gestützte Schlussfolgerung |
| --- | --- |
| Python-Syntax | Bestanden. |
| Rekonstruktion des einzeiligen Python-Shell-Texts | Bestanden; der rekonstruierte Code entspricht der ausgelieferten `.py`-Datei. |
| Offline-Prüfung der Steuerung von Länge / Breite / Höhe im aktuellen Quellalgorithmus | Bestanden; dies sind Prüfungen des Quellalgorithmus unter Offline-Bedingungen / mit simuliertem HOM, kein nativer HDA-Cook. |
| Geometriestatistik des aktuellen Quellalgorithmus | 69,964 Punkte, 69,190 Vierecksflächen, 387 Bauteile. |
| Nativer HDA-Export in Houdini | `pending user execution`. |
| UE Cook / Bake | `not tested`. |

Mitglieder und ZIP-CRC des Quellcodearchivs wurden geprüft. Es enthält die Paketierungs-`.py`, den kopierbaren Python-Shell-Text (`PASTE_HDA_PACKAGER.txt`, in der Sitzung ausgelieferte Datei) und `offline_validation.json`. Die ZIP-Integrität belegt nur, dass das Quellarchiv lesbar ist, nicht, dass die HDA-Funktionalität die Abnahme bestanden hat.

Zum Zeitpunkt dieser Zusammenstellung enthalten die sichtbaren Auslieferungen keine `.hda`-, `.hdalc`- oder `.hdanc`-Binärdatei, kein Erfolgsprotokoll dieses nativen Tests mit neuer Instanz und kein UE-Bake-Ergebnis. Der `SUCCESS`-Ausgabetext im Skript und die README-Vorlage mit der Aussage, neue Instanzen seien getestet, sind vorgesehene Texte des Erfolgszweigs und keine tatsächlichen Ausführungsbelege.

<a id="许可与-ue-使用边界"></a>

## Lizenzierung und Grenzen der UE-Nutzung

Die HDA-Dateierweiterung hängt von der Houdini-Lizenzkategorie bei der Erstellung ab:

| Erstellungslizenz | Vom Skript gewählte Ausgabe | Grenze der Dokumentation |
| --- | --- | --- |
| Commercial | `.hda` | Muss zusammen mit dem Houdini-Engine-Plugin, der Laufzeitumgebung und einer geeigneten Lizenz des Empfängers verwendet werden. |
| Indie | `.hdalc` | Limited-Commercial-Asset; darf nicht als in jeder Pipeline bedingungslos mit Commercial-Assets austauschbar beschrieben werden. |
| Apprentice / nicht kommerziell / Bildungskategorie | Dieses Skript für gewöhnliche UE-Gruppenweitergabe beendet die Paketierung | Dies ist eine Einschränkung dieses Skripts für sein gewöhnliches Weitergabeziel; sie bedeutet nicht, dass es in jeder Bildungsumgebung keinen speziellen Engine-Nutzungsweg gibt. |

Das Ändern der Dateierweiterung verwandelt `.hdalc` / `.hdanc` nicht in ein kommerzielles `.hda`. Die Houdini-Softwarelizenz ist außerdem nicht gleichbedeutend mit einer Weiterverteilungslizenz für den Code / das Asset des Autors. Bedingungen für Wiederverwendung, Änderung und Weitergabe muss der Herausgeber weiterhin festlegen. Ohne entsprechende Berechtigungsgrundlage darf weder „MIT-lizenziert“ noch „uneingeschränkt kommerziell nutzbar“ behauptet werden.

Der UE-Ablauf besteht aus dem Cook des Houdini-Engine-Assets im Editor und anschließendem Erzeugen statischer Meshes über die Bake-Funktion der Komponente. Der Bake-Einstieg kommt von Houdini Engine; hier wurde kein separates Bake-Plugin implementiert. Abhängigkeiten und Verwendungszwecke des noch nicht gebackenen prozeduralen Assets und der gebackenen statischen Meshes müssen getrennt erklärt werden.

<a id="目前未完成不能外推的内容"></a>

## Noch nicht abgeschlossene Punkte und unzulässige Verallgemeinerungen

- Eine tatsächlich durch Ausführen dieses Skripts erzeugte HDA-Binärdatei und ein erfolgreiches Manifest liegen noch nicht vor.
- Die tatsächliche Houdini-Abnahme für erneutes Laden der Definition, eine neue Instanz, die drei Maßänderungen und ihre Rücksetzung ist noch nicht abgeschlossen.
- Die tatsächliche UE-Abnahme für Import, Cook, Maßanpassung, Materialreferenzen, Materialslots, Ausgabenamen, Bake-Verzeichnis und gebackene statische Meshes ist noch nicht abgeschlossen.
- Eine Installation auf einem anderen Rechner eines Gruppenmitglieds wurde nicht getestet. „Nach dem Download in jeder UE-Umgebung direkt nutzbar“ kann nicht behauptet werden.
- Das Asset ist derzeit ein Pavillongestell ohne Dach; es enthält keine realistischen Texturen, automatische Kollision oder LOD. Entsprechende Ergebnisse zu Nanite, Kollision, LOD oder Leistungstests liegen nicht vor.
- UVs bieten maßabhängige Kachelung und einen unabhängigen Atlasansatz. Nach Änderungen an Strukturmaßen oder Bauteilzahlen kann der Atlasmodus neu packen; unveränderte Pixelpositionen eines bemalten Atlas können nach beliebigen Änderungen nicht zugesichert werden. Individuell handbemalte Texturen sollten erst nach Bestätigung der Struktur erstellt werden.
- Es wurden keine nativen Tests sämtlicher Strukturparameter, extremer Maße und aller Kombinationen durchgeführt. Das Maßgerüst kann Überstände oder Zierelemente enthalten; eine Prüfung der Parameterreaktion darf deshalb nicht auf „Die endgültige Bounding Box muss genau einem Schiebereglerwert entsprechen“ reduziert werden.
- Das Gesamtmodell wurde nicht zwangsweise gepackt. Aus den historischen 337 Bauteilen wurden auch nicht zusätzlich 337 UE-Ausgaben erzeugt; die tatsächliche endgültige Aufteilung und das Materialverhalten bleiben durch UE-Tests zu bestimmen.
- Es gibt keinen Beleg, dass in dieser Arbeit ein direkt nutzbares HDA-Release erfolgreich veröffentlicht wurde. Hochladen des Quellskripts, Herunterladen des Quellarchivs und Veröffentlichung des HDA-Assets sind getrennt zu dokumentieren.

<a id="需要纠正的表述"></a>

## Zu korrigierende Aussagen

| Leicht falsch dokumentierte Aussage | Zu verwendende genaue Formulierung |
| --- | --- |
| „Das Pavillon-HDA ist fertig und kann direkt an die Gruppe gehen.“ | „Das Quellskript zur Pavillon-HDA-Paketierung wurde ausgeliefert; nativer Export und UE-Abnahme stehen noch aus.“ |
| „Ein HDA-Downloadpaket wurde bereits verschickt.“ | „Die aktuelle Auslieferung ist ein Quellskriptarchiv; das tatsächliche HDA-ZIP zur Weitergabe muss durch einen erfolgreichen Skriptlauf in Houdini erzeugt werden.“ |
| „Das ursprüngliche Subnetz enthält 7 interne Knoten.“ | „Das ursprüngliche Subnetz enthält 6 interne Knoten; die Hauptkette führt von `PAV_BUILD` zu `output0`.“ |
| „Reverse ist für die formale Ausgabe erforderlich.“ | „Im aktuellen Projekt folgt `reverse2` auf den UV-Schachbrettvorschauzweig und gehört nicht zur formalen Hauptkette von `OUT_PAVILION`.“ |
| „337 Bauteile und 69,190 Flächen sind dieselbe Standardkonfiguration.“ | „337 / 59,674 ist der historische Stand der Standardkonfiguration; 387 / 69,190 ist das Offline-Ergebnis des diesmal anderen Parameterschnappschusses.“ |
| „Tests neuer Instanzen sowie von Länge / Breite / Höhe haben bestanden.“ | „Die entsprechende Abnahmelogik steht im Skript; ein natives Erfolgsprotokoll dieses Laufs liegt noch nicht vor. Die Offline-Maßprüfungen des Quellalgorithmus haben bestanden.“ |
| „Alle Materialien und Pfade werden unverändert paketiert.“ | „Das ursprüngliche Projekt bleibt unverändert; die Veröffentlichungskopie verwendet drei interne Platzhaltermaterialien und bietet optionale UE-Materialreferenzen.“ |
| „Ein HDA ist ein UE-Blueprint / eigenständiges Laufzeit-Plugin.“ | „Es ist ein Houdini Digital Asset, das Houdini Engine im UE-Editor cookt und das anschließend in statische Meshes gebacken werden kann.“ |
| „Das Ändern der Endung macht Indie- / nicht kommerzielle Assets universell einsetzbar.“ | „Die Erweiterung spiegelt die Lizenzkategorie wider; Umbenennen kann die Lizenz nicht umwandeln.“ |
| „UVs bewegen sich nach keinerlei Parameteränderung.“ | „Für die standardmäßig paketierte Form ist ein wertweiser Abgleich mit den ursprünglichen UVs vorgesehen; bei Strukturänderungen kann der Atlas weiterhin neu gepackt werden.“ |

<a id="下一次更新应补入的实际证据"></a>

## Tatsächliche Belege für die nächste Aktualisierung

Nach Ausführung des Skripts in Houdini sind native Version / Lizenz, der tatsächlich erzeugte HDA-Dateiname, das erfolgreiche Manifest sowie Protokolle der Tests neuer Instanzen und der Maße zu dokumentieren. Bei einem Fehler sind die konkrete Phase und Fehlermeldung festzuhalten und der unvollständige Status beizubehalten. Anschließend folgen UE- und Houdini-Engine-Plugin-Versionen, Screenshots von Import / Cook, Parameterreaktionen, Materialergebnisse und Prüfungen der gebackenen statischen Meshes. Bis diese Ergebnisse vorliegen, bleibt das Fazit: „Quellskript fertig; native und UE-Abnahme ausstehend.“

<a id="参考"></a>

## Referenzen

Diese GitHub-Ergänzung veröffentlicht ausschließlich Textaufzeichnungen. Die nachfolgenden in der Sitzung ausgelieferten Dateinamen dienen als Index; Skriptquellcode, Modelle und Asset-Binärdateien werden in diesem Commit nicht hochgeladen.

- Paketierungs-Quellskript (`build_share_hda.py`, in der Sitzung ausgelieferte Datei)
- Kopierbarer Python-Shell-Text (`PASTE_HDA_PACKAGER.txt`, in der Sitzung ausgelieferte Datei)
- Offline-Prüfstatus (`offline_validation.json`, in der Sitzung ausgelieferte Datei)
- [SideFX: SopNode / createDigitalAsset](https://www.sidefx.com/docs/houdini/hom/hou/SopNode.html)
- [SideFX: HDADefinition](https://www.sidefx.com/docs/houdini/hom/hou/HDADefinition.html)
- [SideFX: HDAOptions](https://www.sidefx.com/docs/houdini/hom/hou/HDAOptions.html)
- [SideFX: Houdini Engine for Unreal – Materialien](https://www.sidefx.com/docs/houdini/unreal/materials.html)
- [SideFX: Houdini Engine for Unreal – Parameter](https://www.sidefx.com/docs/houdini/unreal/parameters.html)
- [SideFX: Häufige Fragen und Lizenzierung zu Houdini Engine](https://www.sidefx.com/faq/houdini-engine-faq/)
