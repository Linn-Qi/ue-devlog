<!-- language-switch:start -->
<p align="right">
  <a href="../../../../../records/unreal/2026-12-11-ceiling-hardlight/README.md"><kbd>中文</kbd></a> ·
  <a href="../../../../en/records/unreal/2026-12-11-ceiling-hardlight/README.md"><kbd>English</kbd></a> ·
  <a href="README.md"><kbd>Deutsch ✓</kbd></a>
</p>
<!-- language-switch:end -->

<a id="ue5-教室天花板彩云与-ps-强光混合讨论整理"></a>

# Farbige Wolken an der UE5-Klassenzimmerdecke und Hard-Light-Mischung in PS: Diskussionsaufzeichnung

- Erstellungsdatum: 2026-12-12
- Art der Aufzeichnung: technische Recherche, Erläuterung des visuellen Ziels und noch umzusetzender Vorschlag
- Aktueller Status: nicht in einem UE-/Painter-Projekt umgesetzt; keine abgeschlossene Abnahme eines UE-Renderings
- Umfang: die Entwurfsgrundlagen und Prüfgrenzen der früheren Diskussion ergänzen; dies belegt keine bereits vorhandenen Material-Assets, Code-Commits oder endgültigen visuellen Ergebnisse.

<a id="1-用户参考图与视觉目标"></a>

## 1. Referenzbild des Benutzers und visuelles Ziel

Nach der Beschreibung im früheren Gespräch orientierte sich der Benutzer an einem Photoshop-Referenzeffekt. Er wollte farbige Wolken oder eine wolkenartige Farbtextur im Modus „Hartes Licht / Hard Light“ auf die verformte Decke eines UE5-Klassenzimmers legen, damit Farben, Hell-Dunkel-Verhältnisse und Kontrast der Decke dem in PS bearbeiteten Bild nahekommen.

Dieses Ziel umfasst zwei getrennt zu bewertende Anforderungen:

1. Hard-Light-Mischung zwischen den Wolken und der Oberflächenfarbe der Decke in der 3D-Szene umsetzen und dabei Beleuchtung und räumliche Beziehungen der Szene erhalten.
2. Dem endgültigen Erscheinungsbild der PS-Referenz möglichst nahekommen; falls strikte Übereinstimmung verlangt wird, müssen Materialphase und abschließendes Bild-Compositing weiter unterschieden werden.

In dieser Diskussionsrunde wurde die Quelldatei des Referenzbilds nicht erneut geöffnet. Es wurden weder Farben aus dem Bild abgenommen noch Auflösung oder Pixelübereinstimmung geprüft. Deshalb ergänzt dieses Dokument keine konkreten Farbwerte, Ebenendeckkraft, Wolkenanordnung, Kameraparameter oder bereits erreichte Ähnlichkeit.

<a id="2-已提供的解释与方案"></a>

## 2. Bereits gelieferte Erläuterungen und Vorschläge

Zuvor wurden die Bedeutung der Hard-Light-Eingänge, die Berechnungsregeln und die UE-Materialverbindungen erläutert sowie die zugehörigen offiziellen Dokumente geprüft. Der wesentliche Vorschlag lautet: Im normalen Oberflächenmaterial der Decke den ursprünglichen Base Color und die Wolkentextur mit Hard Light mischen und anschließend Bereich und Stärke mit einer Maske und einem Stärkewert steuern.

Dies ist ein Materialvorschlag. Es wurde kein tatsächliches UE-Material erzeugt oder geändert und der Ansatz wurde nicht auf die Klassenzimmerszene angewendet.

<a id="21-hard-light-的输入与公式"></a>

### 2.1 Hard-Light-Eingänge und Formel

Es seien:

- `A`: die darunterliegende Farbe, entsprechend dem Base Color des ursprünglichen Deckenmaterials.
- `B`: die obere Mischfarbe, entsprechend der Wolkentextur.
- `H`: die Hard-Light-Ausgabe.

Für jeden RGB-Kanal getrennt berechnen:

```text
如果 B <= 0.5：
    H = 2 * A * B
否则：
    H = 1 - 2 * (1 - A) * (1 - B)
```

Der Schwellenvergleich verwendet den oberen `Blend`-Eingang `B`, nicht den darunterliegenden `Base`-Eingang `A`. Das Vertauschen der Eingänge kann das Ergebnis ändern.

Die `0.5` in der Formel ist der Mittelpunkt im Raum der Farbwerte, mit denen gerechnet wird. Bei der Diskussion über Unterschiede zwischen PS und UE dürfen Texturabtastung und Farbraumumwandlung nicht außer Acht bleiben.

<a id="22-ue-材质节点建议"></a>

### 2.2 Vorschlag für UE-Materialknoten

Als Ausgangspunkt wird das normale `Surface / Default Lit`-Material der Decke mit den folgenden Knotenbeziehungen empfohlen:

```text
原天花板 Base Color ────────────────┐
                                  ├─ Blend_HardLight ────┐
彩云纹理 RGB ──────────────────────┘                      │
                                                        ├─ Lerp ── Base Color
原天花板 Base Color ──────────────────────────────────────┘

遮罩 * 强度 ── Saturate ── Lerp Alpha
```

Die zugehörigen Verbindungen und Parameter bedeuten:

| Knoten oder Eingang | Vorgeschlagener Inhalt |
| --- | --- |
| `Blend_HardLight.Base` | Ursprünglicher Base Color der Decke, aus der ursprünglichen Farbtextur oder einer vorhandenen Farbberechnung |
| `Blend_HardLight.Blend` | RGB der farbigen Wolkentextur |
| `Lerp.A` | Ursprünglicher Base Color der Decke |
| `Lerp.B` | Ausgabe von `Blend_HardLight` |
| `Lerp.Alpha` | `saturate(Mask * Strength)` |
| Material-`Base Color` | Ausgabe von `Lerp` |

```text
Alpha = saturate(Mask * Strength)
FinalBaseColor = lerp(A, HardLight(A, B), Alpha)
```

`Alpha = 0` erhält die ursprüngliche Farbe, `Alpha = 1` verwendet das vollständige Hard-Light-Ergebnis. Die Maske steuert den abgedeckten Bereich, die Stärke den Mischanteil. Bei einer späteren Umsetzung können Wolkentextur, Stärke, UV-Skalierung und Versatz als Materialinstanzparameter bereitgestellt werden, um sie anhand der Referenz abzustimmen.

`Blend_HardLight` ist hier eine Materialfunktion, weder der `Blend Mode` im Detailbereich des Materials noch eine Lichtart. `A` bezeichnet in diesem Ansatz Oberflächenfarbdaten, nicht das fertige Bild mit bereits enthaltenen Schatten, Reflexionen und Belichtung.

Wenn nur die Farbe geändert wird, können vorhandene Verbindungen für Normalen, Rauheit und weitere Eigenschaften erhalten bleiben. Ob andere Materialeigenschaften geändert werden müssen, hängt von der konkreten Referenz und dem Projektzustand ab. An diesen Eigenschaften wurden zuvor keine tatsächlichen Änderungen vorgenommen.

<a id="23-emissive-的处理建议"></a>

### 2.3 Empfehlung zum Umgang mit Emissive

`Emissive Color` sollte zunächst auf null bleiben. Zuerst ist zu beurteilen, ob Base-Color-Mischung, Szenenbeleuchtung und Belichtung das Ziel erreichen. Emissive wird erst gesondert angepasst, wenn die Wolken oder die Decke tatsächlich selbst leuchten sollen.

Emissive ist kein bloßer Farbaufhellungsregler ohne weitere Auswirkungen. Im Path Tracer können selbstleuchtende Materialien zur Szenenbeleuchtung beitragen und dadurch indirektes Licht sowie die Farben umliegender Oberflächen verändern. Die benötigte Leuchtstärke dieser Szene wurde nicht gemessen; Rauschen durch Emission, Lichtreflexionen zwischen Oberflächen und Renderkonvergenz wurden nicht geprüft. Deshalb liegen keine abgenommenen Werte zur Dokumentation vor.

<a id="3-ps-最终像素与-ue-表面颜色的区别"></a>

## 3. Endgültige PS-Pixel gegenüber UE-Oberflächenfarbe

Wenn in PS farbige Wolken über ein bereits gerendertes Bild gelegt werden, enthalten die darunterliegenden Pixel gewöhnlich schon Beleuchtung, Schatten, Reflexionen, Belichtung und frühere Bildbearbeitung. Die Hard-Light-Mischung wirkt direkt auf diese Bildwerte.

Base Color in einem UE-Material ist dagegen ein Eingang für die Oberflächenfarbe. Nach der Hard-Light-Mischung des Base Color muss das Ergebnis noch in die Materialschattierung eingehen und unter anderem Szenenbeleuchtung, Belichtung und Tonemapping durchlaufen, bevor die endgültig angezeigten Pixel entstehen.

Daher lässt sich aus einem gleichnamigen Mischmodus oder derselben mathematischen Formel nicht unmittelbar ableiten, dass das endgültige Rendering der PS-Referenz pixelgenau entspricht. Zwei Abnahmeziele müssen unterschieden werden:

- Soll in der 3D-Szene eine ähnliche farbige Wolkenoberfläche entstehen, ist zunächst der oben beschriebene Oberflächenmaterialansatz zu prüfen.
- Soll die in PS auf das fertige Bild angewendete Hard-Light-Überlagerung exakt reproduziert werden, muss ein Compositing-Workflow für das endgültige Rendering weiter bewertet werden. Ebenen, Masken und Farbverarbeitungsbedingungen sind dabei abzugleichen.

Auch der Farbraum verursacht Unterschiede. Farbraum, Bittiefe und Mischgamma des PS-Dokuments können von UE-Texturdekodierung, linearen Materialberechnungen und abschließender Ausgabeverarbeitung abweichen. Es darf weder pauschal angenommen werden, dass alle PS-Dokumente im selben Raum mischen, noch sollte sRGB bei einer Farbtextur allein für identische Zahlenwerte in der Formel deaktiviert werden.

Falls später eine genaue Übereinstimmung benötigt wird, sind die Einstellungen des PS-Referenzdokuments, Texturimporteinstellungen, Belichtung und Farbausgabeverarbeitung zu dokumentieren und anschließend unter kontrollierten Bedingungen zu vergleichen. Diese Prüfungen wurden hier nicht abgeschlossen; Farbraumumwandlungsknoten wurden ebenfalls nicht umgesetzt.

<a id="4-pt-的含义尚待对应到具体软件"></a>

## 4. PT muss noch einer konkreten Anwendung zugeordnet werden

In der für diese Runde vorliegenden Diskussion könnte `PT` den UE Path Tracer oder Substance 3D Painter meinen. Zuvor wurden zwei bedingte Wege beschrieben, ohne die Abkürzung eigenmächtig auf einen davon festzulegen.

<a id="41-如果-pt-指-ue-path-tracer"></a>

### 4.1 Falls PT den UE Path Tracer bezeichnet

Empfohlen wird der oben beschriebene Farbberechnungsweg im normalen Oberflächenmaterial. Die zuvor gelesene UE-Online-Dokumentation zum Path Tracer führt die Unterstützung für `Default Lit`, `Unlit` und Emissive Materials auf und liefert damit eine dokumentierte Grundlage für diese Richtung.

Diese Grundlage zeigt nur die grundsätzliche Machbarkeit des Ansatzes. Sie bedeutet nicht, dass die konkrete UE-Unterversion, der Modelltyp, die Material-Assets oder die Animationsrendereinstellungen des Benutzers geprüft wurden. Schattierung, Darstellung der Verformung und endgültige Ausgabe im tatsächlichen Projekt müssen weiterhin gesondert geprüft werden.

Veraltete Pauschalaussagen sind ebenfalls zu vermeiden: Die zuvor gelesene Online-Unterstützungstabelle führt Light Functions als unterstützt auf und nennt den zugehörigen Schalter für farbige Light Functions. Dieses Dokument empfiehlt deshalb keinen Wechsel zu Light Functions und hält auch nicht fest, dass „Path Tracer keine Light Functions unterstützt“ oder „Path Tracer kein Postprocessing unterstützt“. Konkrete Funktionen müssen einzeln anhand der Benutzerversion geprüft werden.

<a id="42-如果-pt-指-substance-3d-painter"></a>

### 4.2 Falls PT Substance 3D Painter bezeichnet

Der frühere bedingte Vorschlag lautet: Hard Light auf dem Base-Color-Kanal der Wolkenebene verwenden und den Effekt über dessen Deckkraft und eine Maske steuern. Andere Kanäle, die keine Änderungen benötigen, je nach Bedarf deaktivieren oder beibehalten. Anschließend die Base-Color-Textur exportieren und in UE verwenden.

Dies beschreibt einen alternativen Workflow. Es wurde kein Painter-Projekt geöffnet. Weder die Position der Funktion in einer konkreten Version noch Ebeneneinstellungen, Exportvorlage oder exportierte Texturen wurden geprüft. Auch wurden keine Texturen erneut in UE angeschlossen. Vor der Umsetzung müssen die gemeinte Anwendung und ihre Version noch bestätigt werden.

<a id="5-变形天花板与稳定-uv"></a>

## 5. Verformte Decke und stabile UVs

Die Wahl der Texturkoordinaten hängt davon ab, ob die Decke eine statisch verformte Form besitzt oder sich im Zeitverlauf bewegt und verformt.

Sollen die Wolken an einer bewegten oder verformten Decke haften bleiben, ist zuerst zu prüfen, ob das Modell brauchbare UVs besitzt, die korrekt mit der Geometrie mitgeführt werden. Verwendet das Projekt Alembic / Geometry Cache, müssen die UVs sowohl in der Quelldatei als auch im Importergebnis geprüft werden. Der Asset-Typ allein garantiert keine stabile Textur.

Die zuvor geprüfte offizielle UE-Dokumentation weist ausdrücklich darauf hin, dass `WorldAlignedTexture` Texturen im Weltkoordinatenraum projiziert. Animierte Objekte können sich unter der Textur bewegen, wodurch Textur-„Swimming“ entsteht. Das garantiert daher nicht unmittelbar, dass die Wolken bei einer Verformung an der Decke haften bleiben. Ist die Decke lediglich eine statisch verformte Form, kann Weltprojektion im Hinblick auf Nähte, Dehnung und visuelle Anforderungen bewertet werden.

Dies sind Empfehlungen zur Koordinatenwahl. Das tatsächliche Mesh, UV-Kanäle, Topologie, Alembic-Cache und Verformungsmethode wurden hier nicht untersucht. Es erfolgten weder eine UV-Reparatur noch ein Test auf Textur-Swimming.

<a id="6-实际完成状态与验证边界"></a>

## 6. Tatsächlicher Fertigstellungsstand und Prüfgrenzen

| Punkt | Status |
| --- | --- |
| Hard-Light-Eingangsbeziehungen und Formel je Kanal erläutern | Geliefert |
| Knotenansatz `Blend_HardLight + Lerp + Maske/Stärke` vorschlagen | Schriftlicher Vorschlag geliefert |
| Unterschied zwischen PS-Bildmischung und UE-Base-Color-Mischung erläutern | Geliefert |
| Zwei mögliche Bedeutungen von PT erläutern | Bedingte Erläuterung geliefert; Bedeutung in dieser Diskussionsrunde nicht bestätigt |
| UE-Online-Dokumentation zu Mischfunktionen, Weltprojektion und Path Tracer prüfen | Dokumentationsrecherche abgeschlossen |
| UE-/Painter-Projekt öffnen oder prüfen | Nicht durchgeführt |
| Materialien, Texturen, UVs, Blueprints oder Renderkonfiguration erstellen oder ändern | Nicht durchgeführt |
| Knoten an die Klassenzimmerdecke anschließen und Material-Assets speichern | Nicht durchgeführt |
| Texturhaftung bei Animation oder Verformung testen | Nicht durchgeführt |
| Path-Tracer-Rendering ausführen oder mit der Referenz vergleichen | Nicht durchgeführt |
| UE-Projektabnahme abschließen | Nicht abgeschlossen |
| Tatsächlichen Implementierungscode für das UE-Material einreichen | Nicht durchgeführt; dieses Dokument archiviert nur den Vorschlag |

Es liegen kein lokales UE-Projekt, Material-Asset, Testergebnis oder Rendervergleichsbild als Umsetzungsbeleg für diese Arbeit vor. Diese Datei ist eine Diskussionsaufzeichnung, kein Implementierungsergebnis des Projekts.

Im Entwicklungsprotokoll kann stehen: „Visuelle Ziele geklärt, Materialmischung entworfen und offizielle Dokumentation recherchiert; Umsetzung und Abnahme im tatsächlichen UE-Projekt stehen noch aus.“ Die vorhandenen Belege reichen nicht für „Hard-Light-Mischung an der Decke umgesetzt“, „PS-Referenzeffekt erreicht“ oder „mit Path Tracer validiert“ aus.

<a id="7-后续实施与验收建议"></a>

## 7. Empfehlungen für die weitere Umsetzung und Abnahme

Die folgenden Punkte sind vorgeschlagene, noch nicht ausgeführte Aufgaben:

1. Die konkrete Bedeutung von `PT`, die Softwareversion und das Referenzziel bestätigen: ähnlicher Oberflächeneindruck oder strikte Übereinstimmung des endgültigen Bilds.
2. Deckenmaterial, UVs, Geometrietyp und Verformungsmethode prüfen und Texturkoordinaten wählen, die die erforderliche Haftung ermöglichen.
3. Mischfunktion und Maskenparameter im tatsächlichen Material anschließen, zuerst Base Color prüfen und danach Emissive gemäß den visuellen Anforderungen bewerten.
4. Kamera, Beleuchtung, Belichtung und Ausgabebedingungen festlegen, denselben Blickwinkel wie die PS-Referenz rendern und Farbe, Kontrast sowie Abdeckung vergleichen.
5. Bei Animation oder Verformung Texturhaftung, Dehnung und Nähte zu mehreren Zeitpunkten prüfen und anschließend tatsächliche Asset-Pfade, Einstellungen und Abnahmeergebnisse dokumentieren.

<a id="8-参考文档"></a>

## 8. Referenzdokumentation

- [Epic: Blend Material Functions](https://dev.epicgames.com/documentation/en-us/unreal-engine/blend-material-functions-in-unreal-engine): Base-/Blend-Eingänge von `Blend_HardLight` und die auf der Blend-Farbe beruhende Entscheidungsregel.
- [Epic: Texturing Material Functions](https://dev.epicgames.com/documentation/en-us/unreal-engine/texturing-material-functions-in-unreal-engine): Weltprojektion mit `WorldAlignedTexture` und Erläuterung des möglichen Textur-Swimmings bei animierten Objekten.
- [Epic: Path Tracer](https://dev.epicgames.com/documentation/en-us/unreal-engine/path-tracer-in-unreal-engine): Unterstützungstabellen für Materialien und Funktionen, Beleuchtungsbeitrag selbstleuchtender Materialien und zugehörige Steuerung.
- [Adobe: Photoshop-Mischmodi](https://helpx.adobe.com/photoshop/using/blending-modes.html): Erläuterung, wie Hard Light je nach Mischfarbe oberhalb oder unterhalb von 50% Grau aufhellt oder abdunkelt.

Dies sind die Online-Dokumentationslinks aus der früheren Recherche. Die Online-Dokumentation kann mit Produktversionen aktualisiert werden und wurde noch nicht Punkt für Punkt mit der konkreten UE5-/Painter-Version des Benutzerprojekts abgeglichen. Auch die Painter-Alternative wird hier nicht als im Projekt verifiziertes Funktionsergebnis dokumentiert.

