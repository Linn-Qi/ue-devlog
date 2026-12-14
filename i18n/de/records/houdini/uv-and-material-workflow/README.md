<!-- language-switch:start -->
<p align="right">
  <a href="../../../../../records/houdini/uv-and-material-workflow/README.md"><kbd>中文</kbd></a> ·
  <a href="../../../../en/records/houdini/uv-and-material-workflow/README.md"><kbd>English</kbd></a> ·
  <a href="README.md"><kbd>Deutsch ✓</kbd></a>
</p>
<!-- language-switch:end -->

# UVs und Materialien: Vom ersten Unwrap zur animierten Zuordnung

<!-- layout:v1:start -->
[Prozessübersicht](../../project/classroom-process-guide/README.md) · [← Modellierung und erste Bewegung](../modeling-and-initial-motion/README.md) · [Codegestützte Assetproduktion →](../code-assisted-prop-production/README.md)
<!-- layout:v1:end -->



Stand: 2026-12-14. Grundlage sind meine Schilderung und siebenundzwanzig historische Screenshots. Dateinamen ergeben eine Zeitleiste von 2026-10-30 bis 11-20, keine exakten Arbeitszeiträume. Zunächst wird vollständig archiviert, später kuratiert. Modelle oder Reparaturen werden hier nicht neu ausgeführt.

[Zurück zu Houdini](../../../Houdini.md) · [Kapitel 1: Modellierung und erste Bewegung](../modeling-and-initial-motion/README.md)



<!-- layout:v1:start -->
**Auf dieser Seite**

- [1. Vorarbeiten: kleine Animationen und Möbel](#layout-section-1)
- [2. 210415: Farbklassifikation ist kein korrektes UV-Layout](#layout-section-2)
- [3. 225637 und 104548: Materialien vor der UV-Diagnose](#layout-section-3)
- [4. 081224: In Painter wird die Fragmentierung sichtbar](#layout-section-4)
- [5. Übergang zu Code und überprüfbaren Arbeitsschritten](#layout-section-5)
- [6. 115219: Geordnete Inseln beweisen keine korrekte Animationszuordnung](#layout-section-6)
- [7. Mittag des 8. November: wiederholtes Unwrap, beschädigte Darstellung und Importfehler](#layout-section-7)
- [8. 191548, 192735, 120908: statische Verbesserung ist keine Animationsabnahme](#layout-section-8)
- [9. 9. November: Versuch und Ablehnung eines direkt generierten Klimagerät-Meshs](#layout-section-9)
- [10. Richtungswechsel: codegesteuerte Generierung statt einmaligem Mesh](#layout-section-10)
- [11. 9.–11. November: Wand-UVs werden lokal bemalbar](#layout-section-11)
- [12. Fensterplatzierung benötigt auch räumliche Ausrichtung](#layout-section-12)
- [13. Zeitliche Korrektur: In dieser Phase noch kein Codex](#layout-section-13)
- [14. 19.–20. November: statische Checker brauchbar, Animation weiter problematisch](#layout-section-14)
- [15. Spätere Einträge und Prüfablauf](#layout-section-15)
<!-- layout:v1:end -->



<!-- layout:v1:start -->
<a id="layout-section-1"></a>
<!-- layout:v1:end -->

## 1. Vorarbeiten: kleine Animationen und Möbel

Nach den Tischbewegungen untersuchte ich Stühle, kleine Objektanimationen, Modelle und Materialien. Obwohl in meiner Schilderung kurz „UI“ vorkommt, geht es hier um UV-/Materialvorbereitung, noch nicht um UI-Interaktion.

Ein Umblättern wollte ich zunächst manuell in Blender animieren. Danach entschied ich mich für KI-unterstützten Animationscode und fand das Ergebnis akzeptabel. Dieser Stapel enthält dazu keine Bilder, Codes oder Testprotokolle; Umsetzung und Prüfumfang bleiben zu ergänzen.

### 210940: Ausgangsprototyp der Möbel

Das Bild vom 30. Oktober zeigt einen wichtigen Ausgangspunkt späterer Systeme: Tische/Stühle konnten auseinanderfliegen und separat verwendet werden. Den Prototyp modellierte ich überwiegend von Hand. Ein verlässlicher KI-Modellierablauf fehlte damals; generierte Geometrie hatte oft ungeeignete Fragmentierung oder Topologie.

[![UV01 | 210940: manuell modellierter Möbelprototyp und Flugszene als Ausgangspunkt späterer Systeme.](../../../../../records/houdini/uv-and-material-workflow/images/01-preview.webp)](../../../../../records/houdini/uv-and-material-workflow/images/01-original.png)

**UV01｜210940: manuell modellierter Möbelprototyp und Flugszene als Ausgangspunkt späterer Systeme.**

### 160722 und 193146: Weiterentwicklung und Raumintegration

Die Bilder vom 2. November zeigen verfeinerte Möbel und deren Integration in Raum-/Gebäudestrukturen. Sie dokumentieren Modellierungs- und Bewegungsversuche, keine bestätigten UVs, vollständige Animation oder UE-Leistung.



<!-- layout:v1:start -->
<details>
<summary>Weitere Prozessbilder · 2 Bilder · aufklappen</summary>
<!-- layout:v1:end -->

[![UV02 | 160722: weiterentwickelte Möbel und Node-Struktur.](../../../../../records/houdini/uv-and-material-workflow/images/02-preview.webp)](../../../../../records/houdini/uv-and-material-workflow/images/02-original.png)

**UV02｜160722: weiterentwickelte Möbel und Node-Struktur.**
[![UV03 | 193146: frühe Integration von Raumstruktur und Möbeln.](../../../../../records/houdini/uv-and-material-workflow/images/03-preview.webp)](../../../../../records/houdini/uv-and-material-workflow/images/03-original.png)

**UV03｜193146: frühe Integration von Raumstruktur und Möbeln.**

<!-- layout:v1:start -->
</details>
<!-- layout:v1:end -->



### Wartungsaufwand von Pack, Subnet und Transform

Viele Pack- und Transform-Schritte sollten zunächst Ordnung ähnlich Photoshop-Gruppen schaffen. Bei der Bearbeitung interner Bauteile fehlte mir jedoch häufig die Umgebung als Bezug; angesammelte Transformationen erschwerten Änderungen. Künftig wollte ich unnötige Kapselung reduzieren und wiederholte Arbeit durch Code unterstützen.

**Pack bündelt Geometrie, Subnet organisiert Netzwerke, Transform verändert Transformationen.** Fehlender Umgebungskontext kann auch durch Display-Flags, Kontext oder Sichtbarkeit anderer Objekte entstehen, nicht nur durch Pack. Python löst Hierarchie- und Identitätsfragen nicht automatisch. Unklare Verschachtelungen und überlappende Korrekturen reduzieren, sinnvolle Instanzierung und Verpackung beibehalten.



<!-- layout:v1:start -->
<a id="layout-section-2"></a>
<!-- layout:v1:end -->

## 2. 210415: Farbklassifikation ist kein korrektes UV-Layout

Am 4. November unterschied ich Bauteile oder Materialkategorien farblich und hielt die Vorbereitung für weit fortgeschritten. Rückblickend waren Nähte, Unwrap und Inselorganisation schon bei der Modellierung unzureichend geplant.

[![UV04 | 210415: Farbkategorien in UE; Farbe bestätigt kein korrektes Unwrap.](../../../../../records/houdini/uv-and-material-workflow/images/04-preview.webp)](../../../../../records/houdini/uv-and-material-workflow/images/04-original.png)

**UV04｜210415: Farbkategorien in UE; Farbe bestätigt kein korrektes Unwrap.**

**Farbe, Klassifikations-ID, Materialzuweisung und UV-Koordinaten sind unterschiedliche Daten.** Farben helfen der Sichtkontrolle, IDs einer stabilen Klassifikation; beides ersetzt kein Unwrap. Die farbige Szene belegt weder korrekte UV-Inseln noch einen bestimmten UV-Algorithmus.



<!-- layout:v1:start -->
<a id="layout-section-3"></a>
<!-- layout:v1:end -->

## 3. 225637 und 104548: Materialien vor der UV-Diagnose

Die Möbelvorschau in Painter vom 5. November erschien ausreichend brauchbar; das Layoutproblem erkannte ich noch nicht vollständig.

[![UV05 | 225637: Möbelmaterial-Vorschau in Painter, keine UV-Abnahme.](../../../../../records/houdini/uv-and-material-workflow/images/05-preview.webp)](../../../../../records/houdini/uv-and-material-workflow/images/05-original.png)

**UV05｜225637: Möbelmaterial-Vorschau in Painter, keine UV-Abnahme.**

Anschließend versuchte ich anhand eines Tutorials ein universelles Master Material aufzubauen. Mündlich nannte ich es „SSR-Universal-Material“. Welche Bedeutung SSR hier hatte, lässt sich aus dem Bild nicht bestimmen; eine Screen-Space-Reflection-Implementierung wird daraus nicht abgeleitet.



<!-- layout:v1:start -->
<details>
<summary>Weitere Prozessbilder · 1 Bilder · aufklappen</summary>
<!-- layout:v1:end -->

[![UV06 | 104548: Graph und Vorschau des universellen Master Materials.](../../../../../records/houdini/uv-and-material-workflow/images/06-preview.webp)](../../../../../records/houdini/uv-and-material-workflow/images/06-original.png)

**UV06｜104548: Graph und Vorschau des universellen Master Materials.**

<!-- layout:v1:start -->
</details>
<!-- layout:v1:end -->



In meiner Umsetzung häuften sich Parameter und Abhängigkeiten. Das Übertragen zwischen Verzeichnissen/Projekten und einzelne Änderungen wurden aufwendig, ohne die Darstellung entsprechend realistischer zu machen. Master Material und Materialinstanzen sind von Mesh-Material-Slots zu unterscheiden. Ein komplexer Graph ist kein Qualitätsnachweis.

Ich bevorzugte zunehmend **die wesentliche Textur- und Oberflächenerstellung in Substance Painter mit der notwendigen Materialumsetzung in UE**, statt zuerst einen universellen Shader zu bauen. UE benötigt weiterhin korrekte Texturverbindungen, Abtastung, Parameter und dynamische Effekte. Das ist meine Produktionsentscheidung, kein allgemeiner Beleg gegen UE-Shader oder für grundsätzlich teure Ordnerwechsel. Das konkrete Migrationsproblem wurde hier nicht nachgestellt.



<!-- layout:v1:start -->
<a id="layout-section-4"></a>
<!-- layout:v1:end -->

## 4. 081224: In Painter wird die Fragmentierung sichtbar

Das Morgenbild vom 8. November zeigt dicht fragmentierte UV-Inseln und Texturversuche an Möbeln. Laut meiner Schilderung wurde nun deutlich: Sichtbar brauchbare Geometrie kann eine UV-Struktur haben, die Materialarbeit stark behindert.

[![UV07 | 081224: dicht fragmentierte Inseln und Texturtests in Painter.](../../../../../records/houdini/uv-and-material-workflow/images/07-preview.webp)](../../../../../records/houdini/uv-and-material-workflow/images/07-original.png)

**UV07｜081224: dicht fragmentierte Inseln und Texturtests in Painter.**

Mit kleinen Pinseln besserte ich lange einzelne Stellen aus. Es entstand ein Kreislauf aus Texturkorrekturen, weiteren UV-Problemen und erneutem Nacharbeiten. Für diese Phase und nachfolgende falsche Ansätze berichte ich von insgesamt über zwei Wochen Mehrarbeit und hoher Belastung. Das ist meine Zeitangabe, keine Berechnung aus zwei Bildern; wiederholte Erwähnungen von „zwei Wochen“ werden nicht addiert.

**Malen ersetzt keine Korrektur der Quell-UVs.** Viele kleine Inseln sind nicht automatisch falsch. Maßstab, Nähte, Dichte, Verzerrung und Zuordnung müssen aber zum Ziel passen. Vor detailliertem Malen UVs prüfen. Ein ausgereifter, wiederverwendbarer allgemeiner Unwrap-Ablauf fehlte mir weiterhin.



<!-- layout:v1:start -->
<a id="layout-section-5"></a>
<!-- layout:v1:end -->

## 5. Übergang zu Code und überprüfbaren Arbeitsschritten

Nach einem Hinweis aus einer Community begann ich, KI Projektinformationen prüfen und Operationscode erzeugen oder ändern zu lassen. Der mündlich genannte Werkzeugname war „Quixel“; seine Identität ist nicht geklärt. Daraus folgt weder, dass Quixel UVs reparierte, noch wird stillschweigend ein anderer Produktname eingesetzt.

Die Zusammenarbeit änderte sich: Eingaben, Nodes, Attribute und Prüfungen konkretisieren statt nur ein Aussehen verlangen. Spätere abgegrenzte Verbesserungen sind dokumentiert, bestätigen aber nicht rückwirkend den frühen Versuch vom 8. November.



<!-- layout:v1:start -->
<a id="layout-section-6"></a>
<!-- layout:v1:end -->

## 6. 115219: Geordnete Inseln beweisen keine korrekte Animationszuordnung

Später am selben Tag wirkten die Inseln geordneter. Ich glaubte zunächst an eine Lösung; in der Animation zeigte sich jedoch unerwartetes Texturverhalten.

[![UV08 | 115219: früher Referenzaufbau mit Time Shift, Unwrap, Layout und Attribute Copy.](../../../../../records/houdini/uv-and-material-workflow/images/08-preview.webp)](../../../../../records/houdini/uv-and-material-workflow/images/08-original.png)

**UV08｜115219: früher Referenzaufbau mit Time Shift, Unwrap, Layout und Attribute Copy.**

Erkennbar sind der Alembic-Node `uv_test`, die Kette `timeshift1 → uvunwrap1 → uvlayout1` und `attribcopy1` mit Live- und Referenzzweigen. Frame-Wert, vollständige Kopiereinstellungen und frameweise Zuordnung sind nicht sichtbar. Der fehlerhafte Schritt lässt sich aus dem Standbild allein nicht bestimmen.

Damals verstand ich das Problem als „UVs bleiben im ersten Frame statt der Animation zu folgen“. Diese Erfahrung bleibt erhalten, mit folgenden Klarstellungen:

- **UVs sind Punkt-/Eckattribute, kein räumliches Objekt, das der Geometrie nachlaufen muss.** Bei üblicher Verformung mit stabiler Topologie können unveränderte UV-Werte die Textur auf der Oberfläche halten.
- **Eine mit Time Shift eingefrorene Ruhereferenz kann richtig sein.** Die Ausgabegeometrie muss live bleiben, UVs müssen den richtigen Ecken zugeordnet werden. Nicht die finale Bewegung einfrieren oder falsche Attribute überschreiben.
- Ein Würfel kann durch gleichbleibende Topologie zur Kugel verformt oder neu vernetzt werden. Im ersten Fall ist Texturverzerrung möglich, ohne die Zuordnung zu verlieren. Bei neuer Topologie darf alte Punkt-/Eckreihenfolge nicht vorausgesetzt werden.
- Live-Eingang, Attributklasse, Kopierinhalt, Punkt-/Flächen-/Eckzuordnung und Topologieänderungen prüfen. Animierte Vorschau, Export, Painter und UE sind getrennt zu kontrollieren.

Die historische Aussage lautet: **Das animierte UV-Ergebnis dieses frühen Ansatzes wurde nicht als korrekt bestätigt; die genaue Ursache ist aus dem Standbild nicht unabhängig belegt.** Dies ist kein neuer Reparaturerfolg.

<a id="nov08-09-continuation"></a>



<!-- layout:v1:start -->
<a id="layout-section-7"></a>
<!-- layout:v1:end -->

## 7. Mittag des 8. November: wiederholtes Unwrap, beschädigte Darstellung und Importfehler

Weitere Versuche mit KI und Tutorials folgten. Ich lernte, deren Zielbereich zu prüfen: Statische prozedurale Modellierung, visuelle Effekte und Echtzeit-Spielassets stellen unterschiedliche Anforderungen an Topologie, Animation und Leistung. Ein Tutorial, das meine Aufgabe nicht löst, ist deshalb nicht zwingend in seinem ursprünglichen Kontext falsch.

### 124510, 124821, 125941: Unwrap sichtbar, Ausgabe dennoch problematisch

124510 zeigt einen weiteren Unwrap-/Exportversuch; 124821 weiterhin eine Ruhereferenz mit Unwrap, Layout und Attributkopie. In 125941 erscheinen Bauteile in Painter getrennt, fehlend oder beschädigt. Ich erinnere mich außerdem an verschwundene UVs und nicht importierbare Dateien. Deshalb wagte ich kaum, die von KI bestimmt empfohlene Einstellung auf Frame eins zu ändern.

[![UVB01 | 124510: weiterer UV-Unwrap-/Exportaufbau.](../../../../../records/houdini/uv-and-material-workflow/images/nov08-09/01-preview.webp)](../../../../../records/houdini/uv-and-material-workflow/images/nov08-09/01-original.png)

**UVB01｜124510: weiterer UV-Unwrap-/Exportaufbau.**


<!-- layout:v1:start -->
<details>
<summary>Weitere Prozessbilder · 2 Bilder · aufklappen</summary>
<!-- layout:v1:end -->

[![UVB02 | 124821: UV-Ruhereferenzkopie vor PolyReduce; Warnungsdetails fehlen.](../../../../../records/houdini/uv-and-material-workflow/images/nov08-09/02-preview.webp)](../../../../../records/houdini/uv-and-material-workflow/images/nov08-09/02-original.png)

**UVB02｜124821: UV-Ruhereferenzkopie vor PolyReduce; Warnungsdetails fehlen.**
[![UVB03 | 125941: getrennte, fehlende oder beschädigt wirkende Teile in Painter.](../../../../../records/houdini/uv-and-material-workflow/images/nov08-09/03-preview.webp)](../../../../../records/houdini/uv-and-material-workflow/images/nov08-09/03-original.png)

**UVB03｜125941: getrennte, fehlende oder beschädigt wirkende Teile in Painter.**

<!-- layout:v1:start -->
</details>
<!-- layout:v1:end -->



**Getrennte Geometrie, Normalen-/Darstellungsprobleme, fehlende UV-Attribute und Importfehler** sind verschiedene Symptome. Die Bilder belegen weder eine gemeinsame Ursache noch, dass Unwrap selbst zwangsläufig Geometrie zerstört.

124821 zeigt den Live-Weg `divide1 → attribcopy1 → polyreduce1 → rop_alembic1` und den Referenzzweig `timeshift1 → uvunwrap1 → uvlayout1` ab Divide. PolyReduce zeigt etwa 44.50% verbleibende Geometrie; Merge und Export tragen Warnmarkierungen. Parameter und Warntexte fehlen. Folgendes sind Prüfrichtungen, keine gesicherten Ursachen:

| Symptom | Zu prüfen |
| --- | --- |
| Fehlende/beschädigt wirkende Teile | Gruppen, Löschungen, tatsächliche Exportobjekte, Geometrieoperationen und Reduktion kleiner Teile, Normalen, Transformationen, Animation |
| Fehlende UVs | Existenz und Attributklasse von `uv`, Kopier-/Bereinigungsoperationen, Exportinhalt und Importauswertung |
| Painter verweigert Import | Exakte Meldung, Format, gültige Geometrie, abgeschlossener Export und lesbare Datei; fehlende UVs sind nicht die einzige Möglichkeit |
| Texturfehler in Bewegung | Live-Geometrie, Referenz-/Live-Eckzuordnung, frameweise Topologieänderung durch Reduktion und tatsächlich kopierte Attribute |

Eine Ursachendiagnose benötigt die passende HIP-Version, die exportierte Datei und Logs. Alte Installer werden hier nicht wieder aufgenommen.



<!-- layout:v1:start -->
<a id="layout-section-8"></a>
<!-- layout:v1:end -->

## 8. 191548, 192735, 120908: statische Verbesserung ist keine Animationsabnahme

191548 vom Abend des 8. November zeigt ein geordneteres UV-Layout. Laut meiner Erinnerung ergaben wiederholte Importprüfungen schließlich eine gleichmäßigere Holztextur im statischen Zustand. 120908 vom 9. November dokumentiert die Möbel-/Materialvorschau in UE.

[![UVB04 | 191548: geordneteres statisches UV-Layout, keine Animationsabnahme.](../../../../../records/houdini/uv-and-material-workflow/images/nov08-09/04-preview.webp)](../../../../../records/houdini/uv-and-material-workflow/images/nov08-09/04-original.png)

**UVB04｜191548: geordneteres statisches UV-Layout, keine Animationsabnahme.**


<!-- layout:v1:start -->
<details>
<summary>Weitere Prozessbilder · 1 Bilder · aufklappen</summary>
<!-- layout:v1:end -->

[![UVB06 | 120908: UE-Möbel-/Holzmaterialvorschau vom 9. November, kein Nachweis anderer Frames.](../../../../../records/houdini/uv-and-material-workflow/images/nov08-09/06-preview.webp)](../../../../../records/houdini/uv-and-material-workflow/images/nov08-09/06-original.png)

**UVB06｜120908: UE-Möbel-/Holzmaterialvorschau vom 9. November, kein Nachweis anderer Frames.**

<!-- layout:v1:start -->
</details>
<!-- layout:v1:end -->



Die Holzmaserung blieb unterschiedlich ausgerichtet: auf manchen Teilen horizontal, auf anderen vertikal. Das erschwerte weitere Arbeit. **Texturdichte, Inselausrichtung, Nähte und animierte Zuordnung sind getrennte Prüfpunkte.** Gleichmäßige Maserung bestätigt weder die Richtung noch spätere Frames.

Die 2D-Ansicht von 192735 enthält auffällige dreieckige beziehungsweise diagonale Flächenmuster:



<!-- layout:v1:start -->
<details>
<summary>Weitere Prozessbilder · 1 Bilder · aufklappen</summary>
<!-- layout:v1:end -->

[![UVB05 | 192735: dreieckige/diagonale Muster in der 2D-Ansicht; Ursache unbestätigt.](../../../../../records/houdini/uv-and-material-workflow/images/nov08-09/05-preview.webp)](../../../../../records/houdini/uv-and-material-workflow/images/nov08-09/05-original.png)

**UVB05｜192735: dreieckige/diagonale Muster in der 2D-Ansicht; Ursache unbestätigt.**

<!-- layout:v1:start -->
</details>
<!-- layout:v1:end -->



Das passt zur geschilderten Bildstörung, unterscheidet aber nicht sicher zwischen Triangulierung, UV-Verzerrung, Materialrichtung und Normalen. Dreiecke sind nicht grundsätzlich fehlerhaft; ein bestimmter neu hinzugefügter Node ist ebenfalls nicht belegt.

Für diese Phase am 9. November hielt ich Frame eins beziehungsweise die statische Darstellung für brauchbar, während **weitere Animationsframes weiterhin Texturfehler zeigten**. Das ist keine Abnahme aller Frames, Assets oder Exporte. Die bestimmte KI-Anweisung zu Frame eins hatte ich als unveränderliche Regel behandelt und einen Einzelframe mit einer funktionierenden Pipeline verwechselt. Diese Kommunikationslektion bleibt erhalten. Eine Time-Shift-Referenz kann dennoch richtig sein; welcher Zuordnungs-/Ausgabefehler konkret vorlag, bleibt hier ungeklärt.

Die zuvor genannten über zwei Wochen und diese Versuche beschreiben dieselbe fortlaufende Belastung, keine zusätzlich zu addierenden Zeiträume. Spätere UV-Änderungen betrafen auch Modelle, Stückzahlen, Topologie, Maserungsdichte und -richtung. Sie sind nicht sämtlich einem Time Shift zuzuordnen. Weitere Materialien ergänzen den jeweiligen Versionsstand.



<!-- layout:v1:start -->
<a id="layout-section-9"></a>
<!-- layout:v1:end -->

## 9. 9. November: Versuch und Ablehnung eines direkt generierten Klimagerät-Meshs

Die Möbelarbeit dauerte bereits über einen Monat, bei fortgesetzter UV-Nacharbeit. Ich fragte mich, ob derselbe Aufwand für ein Klimagerät und weitere Assets tragbar wäre, und testete eine Online-Bild-/KI-zu-3D-Route.

[![UVB07 | 121917: Prüfung des generierten Klimagerät-Samples in UE.](../../../../../records/houdini/uv-and-material-workflow/images/nov08-09/07-preview.webp)](../../../../../records/houdini/uv-and-material-workflow/images/nov08-09/07-original.png)

**UVB07｜121917: Prüfung des generierten Klimagerät-Samples in UE.**


<!-- layout:v1:start -->
<details>
<summary>Weitere Prozessbilder · 2 Bilder · aufklappen</summary>
<!-- layout:v1:end -->

[![UVB08 | 122051: Generierungsseite mit Trellis 3D und angezeigten Statistiken.](../../../../../records/houdini/uv-and-material-workflow/images/nov08-09/08-preview.webp)](../../../../../records/houdini/uv-and-material-workflow/images/nov08-09/08-original.png)

**UVB08｜122051: Generierungsseite mit Trellis 3D und angezeigten Statistiken.**
[![UVB09 | 122651: Dreiecks-Drahtgitterprüfung des Klimagerät-Samples.](../../../../../records/houdini/uv-and-material-workflow/images/nov08-09/09-preview.webp)](../../../../../records/houdini/uv-and-material-workflow/images/nov08-09/09-original.png)

**UVB09｜122651: Dreiecks-Drahtgitterprüfung des Klimagerät-Samples.**

<!-- layout:v1:start -->
</details>
<!-- layout:v1:end -->



Zu sehen sind ein UE-Sample, die Generierungsseite und eine Drahtgitterprüfung. Die Seite nennt **Model: Trellis 3D**, 13.639 Vertices und 22.040 Dreiecke. Das sind angezeigte Angaben, kein unabhängiges Mesh-Audit. Domain des Dienstes, Gratislimits und Modellversion sind nicht belegt. Das UE-Drahtgitter zeigt unregelmäßige Triangulierung, aber nicht, dass jedes Dreieck abgetrennt ist. Die Form erreichte mein Hard-Surface-Ziel nicht.

Mit meiner damaligen Zeit, Erfahrung und Werkzeugauswahl fand ich das Sample nicht praktikabel nach Bauteilen bearbeitbar, abwickelbar und texturierbar und übernahm es nicht. Diese praktische Einschätzung beweist keine technische Unmöglichkeit einer Reparatur.

Ich verglich dies mit einer unbefriedigenden RealityCapture-Erfahrung ungefähr zwei Jahre zuvor. Photogrammetrie und generative Modellierung sind verschiedene Methoden; persönliche Samples beweisen kein identisches Verhalten aller kostenlosen Produkte. Entscheidend war **fehlende bequeme Strukturkontrolle, ohne Garantie, durch weiteren Credit-Verbrauch ein wartbares Asset zu erhalten**.



<!-- layout:v1:start -->
<a id="layout-section-10"></a>
<!-- layout:v1:end -->

## 10. Richtungswechsel: codegesteuerte Generierung statt einmaligem Mesh

Ich entschied mich für die Untersuchung von Codex-/KI-unterstützter prozeduraler Modellentwicklung anstelle direkter Fertigmesh-Generierung als Hauptablauf. Beim Klimagerät wollte ich Maße, Bauteilstruktur und Bevels ausdrücklich steuern und Topologie, UVs und Materialbeziehungen weiter prüfen können.

Das war eine neue Produktions- und Forschungsrichtung, **kein damals bereits fertiger parametrischer Klimagerät-Generator**. Code allein garantiert keine Korrektheit. Parameter, Bauteilaufgaben, stabile Identität, UV-Planung und Prüfungen müssen entworfen werden. Die weitere Forschung wird gesondert dokumentiert.

<a id="wall-uv-and-window-integration"></a>



<!-- layout:v1:start -->
<a id="layout-section-11"></a>
<!-- layout:v1:end -->

## 11. 9.–11. November: Wand-UVs werden lokal bemalbar

Die Dateinamen nennen 2026-11-09. Eine mündliche Angabe „9. Januar“ wird hier entsprechend als 9. November eingeordnet. 144802 zeigt in Painter den Raum und wenige große 2D-Formen. 152616 zeigt Wände/Fenster im 3D-Raum; 152848 große und kreisförmige UV-Bereiche in Houdini.

[![UV3-06 | 144802: Raum und wenige große 2D-Formen in Painter.](../../../../../records/project/2026-12-14-uv3-composition/images/06-preview.webp)](../../../../../records/project/2026-12-14-uv3-composition/images/06-original.png)

**UV3-06｜144802: Raum und wenige große 2D-Formen in Painter.**


<!-- layout:v1:start -->
<details>
<summary>Weitere Prozessbilder · 2 Bilder · aufklappen</summary>
<!-- layout:v1:end -->

[![UV3-07 | 152616: 3D-Vorschau von Fenstern, Wänden und Bauteilen.](../../../../../records/project/2026-12-14-uv3-composition/images/07-preview.webp)](../../../../../records/project/2026-12-14-uv3-composition/images/07-original.png)

**UV3-07｜152616: 3D-Vorschau von Fenstern, Wänden und Bauteilen.**
[![UV3-08 | 152848: große und kreisförmige UV-Bereiche in Houdini.](../../../../../records/project/2026-12-14-uv3-composition/images/08-preview.webp)](../../../../../records/project/2026-12-14-uv3-composition/images/08-original.png)

**UV3-08｜152848: große und kreisförmige UV-Bereiche in Houdini.**

<!-- layout:v1:start -->
</details>
<!-- layout:v1:end -->



Diese „großen weißen Platten“ verstand ich damals nicht und konnte nicht wie gewünscht malen. **Große Inseln, weiße Darstellung oder Kreisformen sind nicht automatisch falsch.** Auswahl, Projektion, Maßstab, Verzerrung und Materialsätze müssen berücksichtigt werden. Die Zuordnung sämtlicher Inseln zu Bauteilen ist aus den Bildern nicht bestimmbar.

Mit KI-Unterstützung versuchte ich die Wand-UVs besser zu organisieren. Laut meiner Erinnerung war die statische Darstellung bei 170120 brauchbar; 183921 in Painter und die Aufnahme vom 10. November zeigen feiner gegliederte Layouts. Für mich war nun das Malen auf den Flächen möglich.



<!-- layout:v1:start -->
<details>
<summary>Weitere Prozessbilder · 3 Bilder · aufklappen</summary>
<!-- layout:v1:end -->

[![UV3-09 | 170120: statische Material-/Lichtprüfung, keine vollständige Animationsabnahme.](../../../../../records/project/2026-12-14-uv3-composition/images/09-preview.webp)](../../../../../records/project/2026-12-14-uv3-composition/images/09-original.png)

**UV3-09｜170120: statische Material-/Lichtprüfung, keine vollständige Animationsabnahme.**
[![UV3-10 | 183921: Raumgeometrie und feineres UV-Layout in Painter.](../../../../../records/project/2026-12-14-uv3-composition/images/10-preview.webp)](../../../../../records/project/2026-12-14-uv3-composition/images/10-original.png)

**UV3-10｜183921: Raumgeometrie und feineres UV-Layout in Painter.**
[![UV3-11 | 083546: UV-Layout und Prüfoberfläche vom 10. November.](../../../../../records/project/2026-12-14-uv3-composition/images/11-preview.webp)](../../../../../records/project/2026-12-14-uv3-composition/images/11-original.png)

**UV3-11｜083546: UV-Layout und Prüfoberfläche vom 10. November.**

<!-- layout:v1:start -->
</details>
<!-- layout:v1:end -->



Das ist **meine rückblickende Bewertung einer lokalen statischen Bemalbarkeit**, kein numerischer Texeldichtetest und keine Abnahme aller Wände, Frames oder Exporte. Die geschätzten drei Tage für diese Wandphase ersetzen nicht die zuvor genannten über zwei Wochen der gesamten UV-Arbeit.

### Time Shift anschaulich erklärt

Time Shift wertet die upstream Geometrie zu einer vorgegebenen Zeit aus. Ein konstanter Frame wie Frame eins liefert eine Ruhereferenz. Mit zeitabhängigem Parameter kann der Node auch Zeitabläufe verändern; Einfrieren ist nicht seine einzige Aufgabe.

Ein fehlendes weiteres Unwrap downstream ist nicht zwangsläufig problematisch. Bei gültiger Topologie und Zuordnung können Ruhe-UVs auf Live-Animationsgeometrie übertragen werden, ohne ihre Werte pro Frame zu ändern. Entscheidend ist, welcher Zweig die finale Geometrie liefert. Die konkrete historische Fehlerursache bleibt aus diesen Bildern allein unbestimmt.



<!-- layout:v1:start -->
<a id="layout-section-12"></a>
<!-- layout:v1:end -->

## 12. Fensterplatzierung benötigt auch räumliche Ausrichtung

Nach Fortschritten beim Bemalen der Wände untersuchte ich die automatische Platzierung von Fenstern an Öffnungen. Punkte und stabile Kennungen sollten die Zuordnung übernehmen. Einige Quellmodelle waren jedoch ungefähr um minus 90 Grad verdreht und mussten in Houdini korrigiert werden.

[![UV3-12 | 111919: Wand-/Fensterteile, Farbkategorien und Node-Netzwerk vom 11. November.](../../../../../records/project/2026-12-14-uv3-composition/images/12-preview.webp)](../../../../../records/project/2026-12-14-uv3-composition/images/12-original.png)

**UV3-12｜111919: Wand-/Fensterteile, Farbkategorien und Node-Netzwerk vom 11. November.**

**ID, Position, räumliche Ausrichtung und UVs erfüllen verschiedene Aufgaben:** Bauteil bestimmen, platzieren, ausrichten und 2D-Texturkoordinaten beschreiben. IDs oder UVs allein reichen nicht. Künftig können Template-Punkte etwa `orient` oder geeignete `N/up`-Daten erhalten. Quellachsen, Einheiten, Pivot und Maße müssen ebenfalls abgestimmt werden. Das ist ein Entwurfsvorschlag, keine damals vollständig umgesetzte Funktion.

Match Size und Transform führen definierte Skalierungen, Verschiebungen und Drehungen aus, nicht automatisch fehlerhafte Versätze. Referenzbegrenzung, Pivot, Reihenfolge und erwartete Koordinaten müssen zusammenpassen. Auch hochwertige oder teure Assets brauchen Achsen-, Einheiten- und Pivot-Prüfungen.

Wegen Rechnerlast und unsicherer Quellassets wollte ich Ausrichtung, Maße und Simulation möglichst in Houdini abschließen und danach die UE-Integration prüfen. Diese Entscheidung reduzierte Wechsel zwischen Anwendungen, ist aber keine allgemeine Produktionsregel.



<!-- layout:v1:start -->
<a id="layout-section-13"></a>
<!-- layout:v1:end -->

## 13. Zeitliche Korrektur: In dieser Phase noch kein Codex

Meine aktuelle Schilderung korrigiert die Zuordnung ausdrücklich: Um den 9.–11. November arbeitete ich noch manuell und mit anderen KI-Versuchen und **verwendete Codex noch nicht**. Frühere Schilderungen benutzten „KI“ und „Codex“ teilweise austauschbar. Für frühe Ratschläge gilt diese Korrektur; die konkreten Werkzeuge bleiben unbestätigt. Spätere Codex-Arbeit wird anhand ihrer eigenen Belege dokumentiert.

Danach rückten Farbe, Tonwerte und Komposition in den Vordergrund. Siehe [Environment Art: von Bewegung zu Komposition und Blickführung](../../environment/composition-and-value-development/README.md). Funktionierende Technik ersetzt keine Bildgestaltung.

<a id="checker-tests-nov19-20"></a>



<!-- layout:v1:start -->
<a id="layout-section-14"></a>
<!-- layout:v1:end -->

## 14. 19.–20. November: statische Checker brauchbar, Animation weiter problematisch

Die Arbeit endete nicht mit der statischen Verbesserung vom 9. November. Laut meiner Erinnerung bestanden Probleme vom 8. bis zum 19.–20. November weiter, parallel zu Kunst- und Modellversuchen. Überlappende Zeiträume werden nicht addiert und spätere Teilerfolge nicht vorverlegt.

### 220821: UV Quick Shade macht Probleme sichtbar

Mit UV Quick Shade lernte ich Checker-Vorschauen kennen. Die statischen Möbel in 220821 zeigen deren Verteilung und helfen bei Maßstab, Richtung und Verzerrung. Das Werkzeug prüft, repariert aber nicht automatisch. Ein plausibles Standbild bestätigt keine Animation.

[![ART4-03 | 220821: statische Möbel und UV-Quick-Shade-Checker-Vorschau.](../../../../../records/project/2026-12-14-art-and-code-props/images/03-preview.webp)](../../../../../records/project/2026-12-14-art-and-code-props/images/03-original.png)

**ART4-03｜220821: statische Möbel und UV-Quick-Shade-Checker-Vorschau.**

### 222708: Animationsprobleme und Topologieschutz

In Bewegung wirkten Checker weiter verzerrt oder ungeordnet. 222708 enthält außerdem das Protokoll eines fehlgeschlagenen Versuchs:

> RuntimeError: UV unwrap changed topology; stopped before installing UV copy.



<!-- layout:v1:start -->
<details>
<summary>Weitere Prozessbilder · 1 Bilder · aufklappen</summary>
<!-- layout:v1:end -->

[![ART4-04 | 222708: Bewegungs-Checker und Topologieschutzfehler; vor Kopierinstallation gestoppt.](../../../../../records/project/2026-12-14-art-and-code-props/images/04-preview.webp)](../../../../../records/project/2026-12-14-art-and-code-props/images/04-original.png)

**ART4-04｜222708: Bewegungs-Checker und Topologieschutzfehler; vor Kopierinstallation gestoppt.**

<!-- layout:v1:start -->
</details>
<!-- layout:v1:end -->



Belegt ist: **Dieses Unwrap veränderte die vom Skript geprüften Topologiebedingungen; die Installation stoppte vor der UV-Kopie.** Den Schutz nicht entfernen und die anschließende Ansicht nicht als wirksame neue Reparatur auslegen. Gleiche Anzahlen/Topologieangaben einiger Stichprobenframes bestätigen nicht sämtliche Frames und Eckzuordnungen.

Upstream Animationstopologie, Strukturänderungen beim Referenz-Unwrap, Geometriezuordnung und spätere Reduktion/Export sind getrennt zu prüfen. Eine Time-Shift-Ruhereferenz ist davon zu unterscheiden. Die Bilder bestimmen nicht alle historischen Fehlerursachen.

### 005447: Texturarbeit vor technischer Stabilität



<!-- layout:v1:start -->
<details>
<summary>Weitere Prozessbilder · 1 Bilder · aufklappen</summary>
<!-- layout:v1:end -->

[![ART4-05 | 005447: Material-, Textur- und UV-Versuche in Painter.](../../../../../records/project/2026-12-14-art-and-code-props/images/05-preview.webp)](../../../../../records/project/2026-12-14-art-and-code-props/images/05-original.png)

**ART4-05｜005447: Material-, Textur- und UV-Versuche in Painter.**

<!-- layout:v1:start -->
</details>
<!-- layout:v1:end -->



Ich untersuchte weiter Painter-Materialien und Collage, während die statische Bemalbarkeit von Bewegungsproblemen ablenkte. Meine aktuelle Schilderung beschreibt Fortschritte um den 20. November, keine vollständige Lösung. Danach verlagerte sich die Arbeit zur codegestützten Modellierung. Spätere Einträge behalten ihren eigenen Prüf- und Stoppumfang.



<!-- layout:v1:start -->
<a id="layout-section-15"></a>
<!-- layout:v1:end -->

## 15. Spätere Einträge und Prüfablauf

Der spätere [Eintrag zur UV-Ruhereferenz und Animation](../../../Houdini.md#room-uv-animation-20261125) bewahrt den Erfolg für eine konkrete Version. Er bestätigt nicht jede Kombination aus Time Shift und Attribute Copy und löst weder die spätere unvollständige/gestoppte [Boolean-Möbelreparatur](../2026-12-10-desk-boolean-uv/README.md) noch die [UV-Arbeit an Requisiten im Projekt 120](../2026-12-10-new-props-uv/README.md). Diese Aufgaben werden hier nicht wieder aufgenommen.

| Phase | Prüffrage |
| --- | --- |
| Modell/Klassifikation | Sind Verformungsstruktur, Bauteilidentität und Materialkategorien klar? |
| Statische UVs | Passen Nähte, Verzerrung, Dichte, Ausrichtung und Abstände? Ist Überlappung beabsichtigt? |
| Materialprobe | Wurden Checker und einfache Materialien vor Detailarbeit geprüft? |
| Animation | Bleibt die Ausgabe live und die Referenzzuordnung gültig? |
| Export/Nutzung | Wurde dieselbe Version in Export, Painter und UE getrennt geprüft? |

Die Fehlversuche helfen, sichtbare Geometrie, Farbgruppen oder geordnete UV-Ansichten nicht mit einer korrekten Material-/Animationspipeline zu verwechseln. Die Mehrarbeit zeigt fehlende Prüfungen; Selbstabwertung ersetzt keine Analyse. Weitere Materialien ergänzen dieses Thema.
