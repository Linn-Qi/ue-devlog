<!-- language-switch:start -->
<p align="right">
  <a href="../../../../../records/environment/exterior-depth-and-detail/README.md"><kbd>中文</kbd></a> ·
  <a href="../../../../../i18n/en/records/environment/exterior-depth-and-detail/README.md"><kbd>English</kbd></a> ·
  <a href="README.md"><kbd>Deutsch ✓</kbd></a>
</p>
<!-- language-switch:end -->

# Hintergrundtiefe, Vordergrundrahmung und Detailarbeit

<!-- layout:v1:start -->
[Prozessübersicht](../../project/classroom-process-guide/README.md) · [← Texturen, Materialien und Szenenintegration](../texturing-and-look-development/README.md) · [Gezielte Verfeinerung und finale Bilder →](../focal-detail-and-color-finishing/README.md)
<!-- layout:v1:end -->



Aktualisiert: 2026-12-14

[Umgebung](../../../Environment.md) · [Vorherige Phase: Texturen und Materialien](../texturing-and-look-development/README.md) · [Kompositionsentwicklung](../composition-and-value-development/README.md) · [Früherer Technikbericht zu Stadt und Hintergrundvegetation](../../../Houdini.md#city-forest-20261129)



<!-- layout:v1:start -->
**Auf dieser Seite**

- [1. Vom Innenraum zur räumlichen Tiefe](#layout-section-1)
- [2. Houdini-Gebäude: steuerbare Module beschreiben](#layout-section-2)
- [3. Räumliche Absicht mit Knetmasse vermitteln](#layout-section-3)
- [4. Baumkulisse und nahe Bäume getrennt lösen](#layout-section-4)
- [5. Sportplatztextur: Aufwand nach Kamerabedarf](#layout-section-5)
- [6. Vordergrundrahmung, Oberflächendetails und Lichtiteration](#layout-section-6)
- [7. Räumliche Photoshop-Collage: erst entscheiden, dann umsetzen](#layout-section-7)
- [8. Erste praktische Wiederverwendung: vom Klassenraum zum Flur](#layout-section-8)
- [9. Kleine Requisiten, Blender-Vorhang und Prüfung bei hellerem Licht](#layout-section-9)
- [10. Zurück zu Dream System: normaler und veränderter Klassenraum](#layout-section-10)
- [Danach: Fokusoberflächen und finale Bilder](#layout-section-11)
<!-- layout:v1:end -->



<!-- layout:v1:start -->
<a id="layout-section-1"></a>
<!-- layout:v1:end -->

## 1. Vom Innenraum zur räumlichen Tiefe

Tische bilden den Vordergrund, der Klassenraum den Mittelgrund; Fenster und Licht schaffen bereits Raum. Es fehlte ein überzeugender Hintergrund. Statt nur weitere Innenraumobjekte hinzuzufügen, ergänzte ich Gebäude, Vegetation und Boden, um Innen und Außen aus dem vorgesehenen Kamerablick zu verbinden. Die ersten 14 Screenshots stammen vom 29. November und 3. Dezember 2026; elf Ergänzungen umfassen den 5.–8. Dezember. Alle 25 historischen Originale bleiben erhalten, zusätzlich zu einer ausdrücklich gekennzeichneten KI-Methodenillustration. Der AAA-Titel des Archivs ist ein Quelldateiname, keine Qualitätszertifizierung.




<!-- layout:v1:start -->
<a id="layout-section-2"></a>
<!-- layout:v1:end -->

## 2. Houdini-Gebäude: steuerbare Module beschreiben

105307 zeigt ein Einzelgebäude, 113236 die Gebäudeanordnung mit Nodes, 115306 die Gebäude in UE und 134647 ihre Einbindung durch die Klassenraumfenster. Houdini erzeugt die prozeduralen Gebäude; UE integriert sie. Damit wird meine mündliche Korrektur zur Zuständigkeit der Programme berücksichtigt.

Mein Vergleich ist ein Roboter, der Lego zusammensetzt: Volumen, Abmessungen, Öffnungen, wiederholte Module und unabhängige Regler müssen beschrieben werden. KI erzeugt leicht unnötige Funktionen. Deshalb zuerst die für die aktuelle Kamera nötigen Regler festlegen und gezielt erweitern. Sichtbare Regler und Nodes belegen eine Oberfläche, keine Prüfung aller Funktionen, des gesamten Netzwerks oder eines HDA-Pakets. Hier werden weder neue HDA-Dateien noch Quellskripte geliefert; ältere Belege zum Stadtgenerator behalten ihren eigenen Umfang.

[![DEPTH01 | 2026-11-29 105307 — Prozedurale Studie eines Einzelgebäudes](../../../../../records/project/2026-12-14-exterior-depth/images/01-preview.webp)](../../../../../records/project/2026-12-14-exterior-depth/images/01-original.png)

**DEPTH01 | 2026-11-29 105307 — Prozedurale Studie eines Einzelgebäudes**



<!-- layout:v1:start -->
<details>
<summary>Weitere Prozessbilder · 3 Bilder · aufklappen</summary>
<!-- layout:v1:end -->

[![DEPTH02 | 2026-11-29 113236 — Gebäudeanordnung und Nodes in Houdini](../../../../../records/project/2026-12-14-exterior-depth/images/02-preview.webp)](../../../../../records/project/2026-12-14-exterior-depth/images/02-original.png)

**DEPTH02 | 2026-11-29 113236 — Gebäudeanordnung und Nodes in Houdini**

[![DEPTH03 | 2026-11-29 115306 — Außengebäude in UE](../../../../../records/project/2026-12-14-exterior-depth/images/03-preview.webp)](../../../../../records/project/2026-12-14-exterior-depth/images/03-original.png)

**DEPTH03 | 2026-11-29 115306 — Außengebäude in UE**

[![DEPTH04 | 2026-11-29 134647 — Innenraumkamera und Gebäude vor den Fenstern](../../../../../records/project/2026-12-14-exterior-depth/images/04-preview.webp)](../../../../../records/project/2026-12-14-exterior-depth/images/04-original.png)

**DEPTH04 | 2026-11-29 134647 — Innenraumkamera und Gebäude vor den Fenstern**

<!-- layout:v1:start -->
</details>
<!-- layout:v1:end -->





<!-- layout:v1:start -->
<a id="layout-section-3"></a>
<!-- layout:v1:end -->

## 3. Räumliche Absicht mit Knetmasse vermitteln

Mein vorgeschlagenes Hilfsmittel: ein Volumen aus Knetmasse formen oder skizzieren, Vorder- und Seitenansicht aufnehmen und Abmessungen, Öffnungen sowie wichtige Beziehungen markieren. Die KI soll die Referenz analysieren und Modellierungsanforderungen formulieren. Zuerst einen einfachen Blockout manuell vergleichen, dann Nodes und Parameter erweitern.

Die folgende Abbildung ist eine neu erzeugte **KI-Methodenillustration**, kein Foto meines realen Modells, kein Software-Screenshot und kein geprüfter automatischer Rekonstruktionsablauf. Bilder verringern Mehrdeutigkeit, bestimmen aber weder exakte Maße noch verdeckte Geometrie oder Produktionstopologie. Textliche Vorgaben und menschliche Kontrolle bleiben nötig.

[![DEPTH15 | Für diesen Eintrag erzeugt — KI-Methodenbild: Knetmasse, markierte Ansichten, parametrischer Blockout, menschlicher Vergleich](../../../../../records/project/2026-12-14-exterior-depth/images/15-preview.webp)](../../../../../records/project/2026-12-14-exterior-depth/images/15-original.png)

**DEPTH15 | Für diesen Eintrag erzeugt — KI-Methodenbild: Knetmasse, markierte Ansichten, parametrischer Blockout, menschlicher Vergleich**



<!-- layout:v1:start -->
<a id="layout-section-4"></a>
<!-- layout:v1:end -->

## 4. Baumkulisse und nahe Bäume getrennt lösen

135800 dokumentiert die Suche nach Baumbildreferenzen auf Pinterest. Nach dem Vorbild der Architekturdarstellung brachte ich Baumbilder beziehungsweise transparente Karten nach Houdini und ordnete eine entfernte Baumkulisse an. 145357 zeigt die Anordnung, 154518 den Blick von innen. Die Referenzen belegen keinen Download vollständiger 3D-Baummodelle. Anfangs wirkten die Farben zu dunkel; Vegetation und Gebäude mussten aus der Kamera verglichen werden.

Ein näherer Baum benötigte einen anderen Detailgrad. In 200921 ist **SpeedTree Modeler 10.0.0** lesbar; damit lässt sich der mündliche Name „spring tree“ zuordnen. Ich brauchte ein verwendbares Baummodell und untersuchte nicht den gesamten Generierungs-, Wind- oder Optimierungsablauf. Das Bild zeigt eine Vorschau in der Anwendung, keine spätere UE-, LOD-, Wind- oder Performanceabnahme. Zu 2200748 gibt es keine separate Datei; verwendet wird das eindeutig vorhandene 200921.

[![DEPTH05 | 2026-11-29 135800 — Baumbildreferenzen auf Pinterest](../../../../../records/project/2026-12-14-exterior-depth/images/05-preview.webp)](../../../../../records/project/2026-12-14-exterior-depth/images/05-original.png)

**DEPTH05 | 2026-11-29 135800 — Baumbildreferenzen auf Pinterest**



<!-- layout:v1:start -->
<details>
<summary>Weitere Prozessbilder · 3 Bilder · aufklappen</summary>
<!-- layout:v1:end -->

[![DEPTH06 | 2026-11-29 145357 — Entfernte Baumkulisse in Houdini](../../../../../records/project/2026-12-14-exterior-depth/images/06-preview.webp)](../../../../../records/project/2026-12-14-exterior-depth/images/06-original.png)

**DEPTH06 | 2026-11-29 145357 — Entfernte Baumkulisse in Houdini**

[![DEPTH07 | 2026-11-29 154518 — Klassenzimmer mit ergänztem Außenhintergrund](../../../../../records/project/2026-12-14-exterior-depth/images/07-preview.webp)](../../../../../records/project/2026-12-14-exterior-depth/images/07-original.png)

**DEPTH07 | 2026-11-29 154518 — Klassenzimmer mit ergänztem Außenhintergrund**

[![DEPTH12 | 2026-12-03 200921 — Baummodellvorschau in SpeedTree](../../../../../records/project/2026-12-14-exterior-depth/images/12-preview.webp)](../../../../../records/project/2026-12-14-exterior-depth/images/12-original.png)

**DEPTH12 | 2026-12-03 200921 — Baummodellvorschau in SpeedTree**

<!-- layout:v1:start -->
</details>
<!-- layout:v1:end -->





<!-- layout:v1:start -->
<a id="layout-section-5"></a>
<!-- layout:v1:end -->

## 5. Sportplatztextur: Aufwand nach Kamerabedarf

213730 zeigt den Sportplatz zwischen den Gebäuden und seinen UE-Materialgraphen. Ich nutzte den Collageansatz aus Architekturbildern: Ein Sportplatzbild trägt die Bodeninformation, ergänzt durch Farb- und Materialanpassungen, statt jedes Bahnendetail zu modellieren. Das dient diesem Hintergrundblick, nicht einem vollständig bespielbaren Sportplatz; ein Performancegewinn wurde nicht gemessen. Nähere Kameras, stärkere Parallaxe oder Interaktion erfordern eine neue Entscheidung über echte Geometrie.

[![DEPTH13 | 2026-12-03 213730 — Sportplatzbild und UE-Materialintegration](../../../../../records/project/2026-12-14-exterior-depth/images/13-preview.webp)](../../../../../records/project/2026-12-14-exterior-depth/images/13-original.png)

**DEPTH13 | 2026-12-03 213730 — Sportplatzbild und UE-Materialintegration**



<!-- layout:v1:start -->
<a id="layout-section-6"></a>
<!-- layout:v1:end -->

## 6. Vordergrundrahmung, Oberflächendetails und Lichtiteration

In 173111 erzeugen die nahe Tür und ihr Rahmen eine Vordergrundüberlagerung. Helle Fenster, wiederholte Tische und die entfernte Tafel schaffen Tiefe. 173411 wechselt die Seite und rahmt den helleren Raum mit den Wandtafeln durch eine Öffnung. Das näherte sich meiner gewünschten Komposition. Mehr Details sind nicht automatisch besser: Vordergrundobjekte sollen den Blick führen, ohne das Motiv unbeabsichtigt zu verdecken. Dies ist eine Bildanalyse, kein Nachweis dokumentierter Parameter jeder Kameraänderung.

Danach verfeinerte ich Stuhl- und andere Oberflächen und ergänzte Wandanschläge. 185541 zeigt Möbeloberflächen in Painter, 224141 Papierbilder und das 2D-Layout. 230818 ist die texturierte Nahansicht der Wandtafeln vom 3. Dezember und folgt wie gewünscht auf die Papierherstellung.

Ich begann, mit Height die wahrgenommene Tiefe von Oberflächendetails zu steuern. Height sind Höhendaten für mögliche Bump-/Normalenerzeugung oder Displacement, keine automatische zusätzliche Geometrie. Das Ergebnis hängt von Anwendung, Kanälen und Materialeinstellungen ab; die Bilder belegen keine vollständige Konvertierungsimplementierung.

Die Beleuchtung blieb ein iterativer Prozess: Nach Gebäuden, Baumkulisse oder Oberflächendetails mussten Helligkeitswerte, Farben und Motiv aus der finalen Kamera neu beurteilt werden. Bildschirmhelligkeit, Farbeinstellungen und Betrachtungsumgebung können die Wirkung verändern; ohne Kalibrierungsmessung ist die Ursache hier nicht bestimmt. Damit endet diese Gestaltungsphase vor dem nächsten Technikbericht. Die historischen Bilder erklären nicht sämtliche UV-, Glas- oder Flimmerprobleme für gelöst.

[![DEPTH08 | 2026-11-29 173111 — Tür und Rahmen schaffen Vordergrundtiefe](../../../../../records/project/2026-12-14-exterior-depth/images/08-preview.webp)](../../../../../records/project/2026-12-14-exterior-depth/images/08-original.png)

**DEPTH08 | 2026-11-29 173111 — Tür und Rahmen schaffen Vordergrundtiefe**



<!-- layout:v1:start -->
<details>
<summary>Weitere Prozessbilder · 4 Bilder · aufklappen</summary>
<!-- layout:v1:end -->

[![DEPTH09 | 2026-11-29 173411 — Innenraumkomposition von der anderen Seite](../../../../../records/project/2026-12-14-exterior-depth/images/09-preview.webp)](../../../../../records/project/2026-12-14-exterior-depth/images/09-original.png)

**DEPTH09 | 2026-11-29 173411 — Innenraumkomposition von der anderen Seite**

[![DEPTH10 | 2026-11-29 185541 — Möbeloberflächen und Texturdetails in Painter](../../../../../records/project/2026-12-14-exterior-depth/images/10-preview.webp)](../../../../../records/project/2026-12-14-exterior-depth/images/10-original.png)

**DEPTH10 | 2026-11-29 185541 — Möbeloberflächen und Texturdetails in Painter**

[![DEPTH11 | 2026-11-29 224141 — Wandanschläge und 2D-Layout in Painter](../../../../../records/project/2026-12-14-exterior-depth/images/11-preview.webp)](../../../../../records/project/2026-12-14-exterior-depth/images/11-original.png)

**DEPTH11 | 2026-11-29 224141 — Wandanschläge und 2D-Layout in Painter**

[![DEPTH14 | 2026-12-03 230818 — Innenraumnahansicht der texturierten Wandtafeln](../../../../../records/project/2026-12-14-exterior-depth/images/14-preview.webp)](../../../../../records/project/2026-12-14-exterior-depth/images/14-original.png)

**DEPTH14 | 2026-12-03 230818 — Innenraumnahansicht der texturierten Wandtafeln**

<!-- layout:v1:start -->
</details>
<!-- layout:v1:end -->



[Originalbildverzeichnis](../../../../../records/project/2026-12-14-exterior-depth/manifest.json)


<a id="photoshop-reuse-and-lighting"></a>

Hier wurden elf Screenshots vom 5.–8. Dezember 2026 ergänzt. Original-PNGs bleiben mit verlinkten leichten Vorschaubildern erhalten. Dateidaten ordnen den Ablauf, ersetzen aber keine Projektabnahme.



<!-- layout:v1:start -->
<a id="layout-section-7"></a>
<!-- layout:v1:end -->

## 7. Räumliche Photoshop-Collage: erst entscheiden, dann umsetzen

Nach Gebäuden, Baumkulisse und Sportplatz zeichnete ich in Photoshop Architektur- und Perspektivhilfslinien und ordnete kleine Bilder an. Der Außenhintergrund half mir zu entscheiden, wo Objekte hingehören, welche Volumen bleiben und wo Freiraum nötig ist. Das umfasst Texturerstellung und Bildplanung; nicht jeder Photoshop-Schritt ist bereits eine am Mesh angewandte UV-Textur.

Der Ansatz setzt meine Erfahrung mit Architekturpräsentationen fort: das Gesamtbild in 2D vergleichen, die Richtung festlegen und anschließend Assets, Positionen und Materialien in 3D umsetzen. Das reduziert planloses Hinzufügen einzelner Objekte, ersetzt aber keine räumliche Prüfung. Die Photoshop-Ansichten 121210 und 130921 zeigen Hilfslinien/Collage beziehungsweise den weiter integrierten Bildentwurf.


[![PS01 | 2026-12-05 121210 — Architekturhilfslinien und Innen-/Außencollage in Photoshop](../../../../../records/project/2026-12-14-photoshop-reuse-lighting/images/01-preview.webp)](../../../../../records/project/2026-12-14-photoshop-reuse-lighting/images/01-original.png)

**PS01 | 2026-12-05 121210 — Architekturhilfslinien und Innen-/Außencollage in Photoshop**



<!-- layout:v1:start -->
<details>
<summary>Weitere Prozessbilder · 1 Bilder · aufklappen</summary>
<!-- layout:v1:end -->

[![PS02 | 2026-12-05 130921 — Weiter ausgearbeiteter Bildentwurf in Photoshop](../../../../../records/project/2026-12-14-photoshop-reuse-lighting/images/02-preview.webp)](../../../../../records/project/2026-12-14-photoshop-reuse-lighting/images/02-original.png)

**PS02 | 2026-12-05 130921 — Weiter ausgearbeiteter Bildentwurf in Photoshop**

<!-- layout:v1:start -->
</details>
<!-- layout:v1:end -->





<!-- layout:v1:start -->
<a id="layout-section-8"></a>
<!-- layout:v1:end -->

## 8. Erste praktische Wiederverwendung: vom Klassenraum zum Flur

Für einen Flur verwendete ich die Klassenraumhülle erneut und änderte Länge, Breite, Höhe und Proportionen. Damit wurde der frühere parametrische Quader-/Hüllenansatz erstmals für eine neue räumliche Aufgabe praktisch genutzt.

Der modulare Nutzen liegt in wiederverwendbarer, editierbarer Logik statt nur im Kopieren eines fertigen Meshes. Mein Bericht bestätigt die Wiederverwendung der Flurform; UVs, Öffnungen, Kollision und Engine-Ergebnis bei neuen Maßen benötigen weiterhin versionsbezogene Prüfungen.

Links setzte ich außerdem einen KI-unterstützt erzeugten Pavillon ein. Zusammen mit dem gegenüberliegenden Hintergrund organisierte er Tiefe und Abschattung. Laut Rückblick war sein Größen-/Assetumfang noch zu groß, er befand sich aber bereits in der Szene. Diese historische Integrationsmeldung bestätigt weder die separat dokumentierte spätere HDA-Paketierung noch Performanceprüfungen.


[![PS03 | 2026-12-05 174924 — Flurhülle und Node-Struktur in Houdini](../../../../../records/project/2026-12-14-photoshop-reuse-lighting/images/03-preview.webp)](../../../../../records/project/2026-12-14-photoshop-reuse-lighting/images/03-original.png)

**PS03 | 2026-12-05 174924 — Flurhülle und Node-Struktur in Houdini**



<!-- layout:v1:start -->
<details>
<summary>Weitere Prozessbilder · 2 Bilder · aufklappen</summary>
<!-- layout:v1:end -->

[![PS04 | 2026-12-06 132519 — Pavillonmodell und Regler in Houdini](../../../../../records/project/2026-12-14-photoshop-reuse-lighting/images/04-preview.webp)](../../../../../records/project/2026-12-14-photoshop-reuse-lighting/images/04-original.png)

**PS04 | 2026-12-06 132519 — Pavillonmodell und Regler in Houdini**

[![PS05 | 2026-12-06 205114 — Zwischenstand von Außenszenerie und Innenraumabschattung](../../../../../records/project/2026-12-14-photoshop-reuse-lighting/images/05-preview.webp)](../../../../../records/project/2026-12-14-photoshop-reuse-lighting/images/05-original.png)

**PS05 | 2026-12-06 205114 — Zwischenstand von Außenszenerie und Innenraumabschattung**

<!-- layout:v1:start -->
</details>
<!-- layout:v1:end -->





<!-- layout:v1:start -->
<a id="layout-section-9"></a>
<!-- layout:v1:end -->

## 9. Kleine Requisiten, Blender-Vorhang und Prüfung bei hellerem Licht

Ich ergänzte kleine Requisiten wie Taschen. Der getestete KI-Ansatz hatte weiterhin Probleme mit deren gekrümmter Struktur und erforderte Beurteilung und Überarbeitung. Daraus folgt keine generelle Unfähigkeit der KI, gekrümmte Flächen zu erzeugen.

Für den Vorhang verwendete ich ein früher in Blender erstelltes Modell wieder und arbeitete dort weiter. Vorhandenes Asset und Animationsziel bestimmten die Werkzeugwahl; eine Anwendung wurde nicht grundsätzlich ausgeschlossen. 152856 ist eine UE-Ansicht vom 8. Dezember zur Vorhang-/Klassenraumintegration, kein Blender-Bearbeitungsbild. Der Blender-Herstellungsweg stammt aus meinem Diktat; das Einzelbild bestätigt keine vollständige Vorhanganimation.

Ich bemerkte die Tendenz, die Szene immer dunkler zu machen: Dunkelheit stärkt Atmosphäre, kann aber Schwächen von Assets und Oberflächen verdecken. Deshalb prüfte ich zuerst bei hellerem Tageslicht, ob Modelle, Materialien, Tiefe und Motiv bestehen, und verfeinerte danach die Stimmung. **Heller heißt weder maximale Leistung aller Lichter noch Verzicht auf Helligkeitskontraste.** Belichtung, indirektes Licht, Materialreaktion und finale Kamera müssen zusammen beurteilt werden.

Es folgten Modelländerungen, Texturen, wiederverwendete Assets anderer Szenen und weitere Bildvergleiche. Die Dateinamen ordnen 20514 dem 6. Dezember 205114, 193/32/5 dem 8. Dezember 193325 und 21103 demselben Tag 211003 zu. Sie dokumentieren Außenintegration und weitere Verfeinerung des normalen Klassenraums.


[![PS06 | 2026-12-07 155907 — Rucksackmodellversuch in Houdini](../../../../../records/project/2026-12-14-photoshop-reuse-lighting/images/06-preview.webp)](../../../../../records/project/2026-12-14-photoshop-reuse-lighting/images/06-original.png)

**PS06 | 2026-12-07 155907 — Rucksackmodellversuch in Houdini**



<!-- layout:v1:start -->
<details>
<summary>Weitere Prozessbilder · 4 Bilder · aufklappen</summary>
<!-- layout:v1:end -->

[![PS07 | 2026-12-07 162557 — Rucksackoberfläche und 2D-Layout in Painter](../../../../../records/project/2026-12-14-photoshop-reuse-lighting/images/07-preview.webp)](../../../../../records/project/2026-12-14-photoshop-reuse-lighting/images/07-original.png)

**PS07 | 2026-12-07 162557 — Rucksackoberfläche und 2D-Layout in Painter**

[![PS08 | 2026-12-08 152856 — Vorhang und Klassenraumintegration in UE](../../../../../records/project/2026-12-14-photoshop-reuse-lighting/images/08-preview.webp)](../../../../../records/project/2026-12-14-photoshop-reuse-lighting/images/08-original.png)

**PS08 | 2026-12-08 152856 — Vorhang und Klassenraumintegration in UE**

[![PS09 | 2026-12-08 193325 — Verfeinerung von Oberflächen, Farbe und Licht im Klassenraum](../../../../../records/project/2026-12-14-photoshop-reuse-lighting/images/09-preview.webp)](../../../../../records/project/2026-12-14-photoshop-reuse-lighting/images/09-original.png)

**PS09 | 2026-12-08 193325 — Verfeinerung von Oberflächen, Farbe und Licht im Klassenraum**

[![PS10 | 2026-12-08 211003 — Weitere Licht- und Farbintegration des normalen Klassenraums](../../../../../records/project/2026-12-14-photoshop-reuse-lighting/images/10-preview.webp)](../../../../../records/project/2026-12-14-photoshop-reuse-lighting/images/10-original.png)

**PS10 | 2026-12-08 211003 — Weitere Licht- und Farbintegration des normalen Klassenraums**

<!-- layout:v1:start -->
</details>
<!-- layout:v1:end -->





<!-- layout:v1:start -->
<a id="layout-section-10"></a>
<!-- layout:v1:end -->

## 10. Zurück zu Dream System: normaler und veränderter Klassenraum

Nach dem Aufbau der Grundlage verwendete ich das frühere Dream System für den veränderten Klassenraum wieder und betrachtete normale und veränderte Bildzustände parallel. Das als 23093 bezeichnete Bild empfand ich als sauber und ansprechend, aber noch nicht fertig verfeinert. Der Verweis entspricht nun 2026-12-08 230903: sichtbar sind fliegende Möbel, gebogener Raum, lokale helle Bereiche und eine blauviolette Umgebung. Das bildet einen visuellen Kontrast zu 211003, bestätigt aber weder Blueprint, Auslösung, Übergänge noch Pluginimplementierung des Dream System.

Die nächste Frage betrifft **feine Oberflächenspuren und lokale Ausarbeitung** auf Basis der bestehenden Komposition und Beleuchtung. Mehr Schmutz, Dunkelheit oder Polygone bedeutet nicht automatisch höhere Qualität. Die konkrete Methode folgt im nächsten Bericht mit Bildern. Dieser Eintrag endet bei der Aufgabenstellung und erfindet keine fertige Bildhauerei, Abnutzungsebenen oder Laufzeittests.


[![PS11 | 2026-12-08 230903 — Visueller Gesamtstand des veränderten Klassenraums](../../../../../records/project/2026-12-14-photoshop-reuse-lighting/images/11-preview.webp)](../../../../../records/project/2026-12-14-photoshop-reuse-lighting/images/11-original.png)

**PS11 | 2026-12-08 230903 — Visueller Gesamtstand des veränderten Klassenraums**

[Originalbilder und Prüfsummen dieser Serie](../../../../../records/project/2026-12-14-photoshop-reuse-lighting/manifest.json)




<!-- layout:v1:start -->
<a id="layout-section-11"></a>
<!-- layout:v1:end -->

## Danach: Fokusoberflächen und finale Bilder

[Fokus-Assets, Warm-Kalt-Gestaltung und finale Bilder](../focal-detail-and-color-finishing/README.md) — Fortsetzung vom 9.–11. Dezember zu Tür-/Stuhldetails, Lächeln, Warm-Kalt-Beziehungen und Resolve-Nachbearbeitung.
