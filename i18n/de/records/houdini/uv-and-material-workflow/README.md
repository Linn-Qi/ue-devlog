<!-- language-switch:start -->
<p align="right">
  <a href="../../../../../records/houdini/uv-and-material-workflow/README.md"><kbd>中文</kbd></a> ·
  <a href="../../../../en/records/houdini/uv-and-material-workflow/README.md"><kbd>English</kbd></a> ·
  <a href="README.md"><kbd>Deutsch ✓</kbd></a>
</p>
<!-- language-switch:end -->

# UVs und Materialien: Vom ersten Unwrap zur animierten Zuordnung

Stand: 2026-12-14. Grundlage sind meine Schilderung und siebzehn historische Screenshots. Dateinamen ergeben eine Zeitleiste von 2026-10-30 bis 11-09, keine exakten Arbeitszeiträume. Zunächst wird vollständig archiviert, später kuratiert. Modelle oder Reparaturen werden hier nicht neu ausgeführt.

[Zurück zu Houdini](../../../Houdini.md) · [Kapitel 1: Modellierung und erste Bewegung](../modeling-and-initial-motion/README.md)

## 1. Vorarbeiten: kleine Animationen und Möbel

Nach den Tischbewegungen untersuchte ich Stühle, kleine Objektanimationen, Modelle und Materialien. Obwohl in meiner Schilderung kurz „UI“ vorkommt, geht es hier um UV-/Materialvorbereitung, noch nicht um UI-Interaktion.

Ein Umblättern wollte ich zunächst manuell in Blender animieren. Danach entschied ich mich für KI-unterstützten Animationscode und fand das Ergebnis akzeptabel. Dieser Stapel enthält dazu keine Bilder, Codes oder Testprotokolle; Umsetzung und Prüfumfang bleiben zu ergänzen.

### 210940: Ausgangsprototyp der Möbel

Das Bild vom 30. Oktober zeigt einen wichtigen Ausgangspunkt späterer Systeme: Tische/Stühle konnten auseinanderfliegen und separat verwendet werden. Den Prototyp modellierte ich überwiegend von Hand. Ein verlässlicher KI-Modellierablauf fehlte damals; generierte Geometrie hatte oft ungeeignete Fragmentierung oder Topologie.

[![UV01 | 210940: manuell modellierter Möbelprototyp und Flugszene als Ausgangspunkt späterer Systeme.](../../../../../records/houdini/uv-and-material-workflow/images/01-preview.webp)](../../../../../records/houdini/uv-and-material-workflow/images/01-original.png)

**UV01｜210940: manuell modellierter Möbelprototyp und Flugszene als Ausgangspunkt späterer Systeme.**

### 160722 und 193146: Weiterentwicklung und Raumintegration

Die Bilder vom 2. November zeigen verfeinerte Möbel und deren Integration in Raum-/Gebäudestrukturen. Sie dokumentieren Modellierungs- und Bewegungsversuche, keine bestätigten UVs, vollständige Animation oder UE-Leistung.

[![UV02 | 160722: weiterentwickelte Möbel und Node-Struktur.](../../../../../records/houdini/uv-and-material-workflow/images/02-preview.webp)](../../../../../records/houdini/uv-and-material-workflow/images/02-original.png)

**UV02｜160722: weiterentwickelte Möbel und Node-Struktur.**
[![UV03 | 193146: frühe Integration von Raumstruktur und Möbeln.](../../../../../records/houdini/uv-and-material-workflow/images/03-preview.webp)](../../../../../records/houdini/uv-and-material-workflow/images/03-original.png)

**UV03｜193146: frühe Integration von Raumstruktur und Möbeln.**

### Wartungsaufwand von Pack, Subnet und Transform

Viele Pack- und Transform-Schritte sollten zunächst Ordnung ähnlich Photoshop-Gruppen schaffen. Bei der Bearbeitung interner Bauteile fehlte mir jedoch häufig die Umgebung als Bezug; angesammelte Transformationen erschwerten Änderungen. Künftig wollte ich unnötige Kapselung reduzieren und wiederholte Arbeit durch Code unterstützen.

**Pack bündelt Geometrie, Subnet organisiert Netzwerke, Transform verändert Transformationen.** Fehlender Umgebungskontext kann auch durch Display-Flags, Kontext oder Sichtbarkeit anderer Objekte entstehen, nicht nur durch Pack. Python löst Hierarchie- und Identitätsfragen nicht automatisch. Unklare Verschachtelungen und überlappende Korrekturen reduzieren, sinnvolle Instanzierung und Verpackung beibehalten.

## 2. 210415: Farbklassifikation ist kein korrektes UV-Layout

Am 4. November unterschied ich Bauteile oder Materialkategorien farblich und hielt die Vorbereitung für weit fortgeschritten. Rückblickend waren Nähte, Unwrap und Inselorganisation schon bei der Modellierung unzureichend geplant.

[![UV04 | 210415: Farbkategorien in UE; Farbe bestätigt kein korrektes Unwrap.](../../../../../records/houdini/uv-and-material-workflow/images/04-preview.webp)](../../../../../records/houdini/uv-and-material-workflow/images/04-original.png)

**UV04｜210415: Farbkategorien in UE; Farbe bestätigt kein korrektes Unwrap.**

**Farbe, Klassifikations-ID, Materialzuweisung und UV-Koordinaten sind unterschiedliche Daten.** Farben helfen der Sichtkontrolle, IDs einer stabilen Klassifikation; beides ersetzt kein Unwrap. Die farbige Szene belegt weder korrekte UV-Inseln noch einen bestimmten UV-Algorithmus.

## 3. 225637 und 104548: Materialien vor der UV-Diagnose

Die Möbelvorschau in Painter vom 5. November erschien ausreichend brauchbar; das Layoutproblem erkannte ich noch nicht vollständig.

[![UV05 | 225637: Möbelmaterial-Vorschau in Painter, keine UV-Abnahme.](../../../../../records/houdini/uv-and-material-workflow/images/05-preview.webp)](../../../../../records/houdini/uv-and-material-workflow/images/05-original.png)

**UV05｜225637: Möbelmaterial-Vorschau in Painter, keine UV-Abnahme.**

Anschließend versuchte ich anhand eines Tutorials ein universelles Master Material aufzubauen. Mündlich nannte ich es „SSR-Universal-Material“. Welche Bedeutung SSR hier hatte, lässt sich aus dem Bild nicht bestimmen; eine Screen-Space-Reflection-Implementierung wird daraus nicht abgeleitet.

[![UV06 | 104548: Graph und Vorschau des universellen Master Materials.](../../../../../records/houdini/uv-and-material-workflow/images/06-preview.webp)](../../../../../records/houdini/uv-and-material-workflow/images/06-original.png)

**UV06｜104548: Graph und Vorschau des universellen Master Materials.**

In meiner Umsetzung häuften sich Parameter und Abhängigkeiten. Das Übertragen zwischen Verzeichnissen/Projekten und einzelne Änderungen wurden aufwendig, ohne die Darstellung entsprechend realistischer zu machen. Master Material und Materialinstanzen sind von Mesh-Material-Slots zu unterscheiden. Ein komplexer Graph ist kein Qualitätsnachweis.

Ich bevorzugte zunehmend **die wesentliche Textur- und Oberflächenerstellung in Substance Painter mit der notwendigen Materialumsetzung in UE**, statt zuerst einen universellen Shader zu bauen. UE benötigt weiterhin korrekte Texturverbindungen, Abtastung, Parameter und dynamische Effekte. Das ist meine Produktionsentscheidung, kein allgemeiner Beleg gegen UE-Shader oder für grundsätzlich teure Ordnerwechsel. Das konkrete Migrationsproblem wurde hier nicht nachgestellt.

## 4. 081224: In Painter wird die Fragmentierung sichtbar

Das Morgenbild vom 8. November zeigt dicht fragmentierte UV-Inseln und Texturversuche an Möbeln. Laut meiner Schilderung wurde nun deutlich: Sichtbar brauchbare Geometrie kann eine UV-Struktur haben, die Materialarbeit stark behindert.

[![UV07 | 081224: dicht fragmentierte Inseln und Texturtests in Painter.](../../../../../records/houdini/uv-and-material-workflow/images/07-preview.webp)](../../../../../records/houdini/uv-and-material-workflow/images/07-original.png)

**UV07｜081224: dicht fragmentierte Inseln und Texturtests in Painter.**

Mit kleinen Pinseln besserte ich lange einzelne Stellen aus. Es entstand ein Kreislauf aus Texturkorrekturen, weiteren UV-Problemen und erneutem Nacharbeiten. Für diese Phase und nachfolgende falsche Ansätze berichte ich von insgesamt über zwei Wochen Mehrarbeit und hoher Belastung. Das ist meine Zeitangabe, keine Berechnung aus zwei Bildern; wiederholte Erwähnungen von „zwei Wochen“ werden nicht addiert.

**Malen ersetzt keine Korrektur der Quell-UVs.** Viele kleine Inseln sind nicht automatisch falsch. Maßstab, Nähte, Dichte, Verzerrung und Zuordnung müssen aber zum Ziel passen. Vor detailliertem Malen UVs prüfen. Ein ausgereifter, wiederverwendbarer allgemeiner Unwrap-Ablauf fehlte mir weiterhin.

## 5. Übergang zu Code und überprüfbaren Arbeitsschritten

Nach einem Hinweis aus einer Community begann ich, KI Projektinformationen prüfen und Operationscode erzeugen oder ändern zu lassen. Der mündlich genannte Werkzeugname war „Quixel“; seine Identität ist nicht geklärt. Daraus folgt weder, dass Quixel UVs reparierte, noch wird stillschweigend ein anderer Produktname eingesetzt.

Die Zusammenarbeit änderte sich: Eingaben, Nodes, Attribute und Prüfungen konkretisieren statt nur ein Aussehen verlangen. Spätere abgegrenzte Verbesserungen sind dokumentiert, bestätigen aber nicht rückwirkend den frühen Versuch vom 8. November.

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

## 7. Mittag des 8. November: wiederholtes Unwrap, beschädigte Darstellung und Importfehler

Weitere Versuche mit KI und Tutorials folgten. Ich lernte, deren Zielbereich zu prüfen: Statische prozedurale Modellierung, visuelle Effekte und Echtzeit-Spielassets stellen unterschiedliche Anforderungen an Topologie, Animation und Leistung. Ein Tutorial, das meine Aufgabe nicht löst, ist deshalb nicht zwingend in seinem ursprünglichen Kontext falsch.

### 124510, 124821, 125941: Unwrap sichtbar, Ausgabe dennoch problematisch

124510 zeigt einen weiteren Unwrap-/Exportversuch; 124821 weiterhin eine Ruhereferenz mit Unwrap, Layout und Attributkopie. In 125941 erscheinen Bauteile in Painter getrennt, fehlend oder beschädigt. Ich erinnere mich außerdem an verschwundene UVs und nicht importierbare Dateien. Deshalb wagte ich kaum, die von KI bestimmt empfohlene Einstellung auf Frame eins zu ändern.

[![UVB01 | 124510: weiterer UV-Unwrap-/Exportaufbau.](../../../../../records/houdini/uv-and-material-workflow/images/nov08-09/01-preview.webp)](../../../../../records/houdini/uv-and-material-workflow/images/nov08-09/01-original.png)

**UVB01｜124510: weiterer UV-Unwrap-/Exportaufbau.**
[![UVB02 | 124821: UV-Ruhereferenzkopie vor PolyReduce; Warnungsdetails fehlen.](../../../../../records/houdini/uv-and-material-workflow/images/nov08-09/02-preview.webp)](../../../../../records/houdini/uv-and-material-workflow/images/nov08-09/02-original.png)

**UVB02｜124821: UV-Ruhereferenzkopie vor PolyReduce; Warnungsdetails fehlen.**
[![UVB03 | 125941: getrennte, fehlende oder beschädigt wirkende Teile in Painter.](../../../../../records/houdini/uv-and-material-workflow/images/nov08-09/03-preview.webp)](../../../../../records/houdini/uv-and-material-workflow/images/nov08-09/03-original.png)

**UVB03｜125941: getrennte, fehlende oder beschädigt wirkende Teile in Painter.**

**Getrennte Geometrie, Normalen-/Darstellungsprobleme, fehlende UV-Attribute und Importfehler** sind verschiedene Symptome. Die Bilder belegen weder eine gemeinsame Ursache noch, dass Unwrap selbst zwangsläufig Geometrie zerstört.

124821 zeigt den Live-Weg `divide1 → attribcopy1 → polyreduce1 → rop_alembic1` und den Referenzzweig `timeshift1 → uvunwrap1 → uvlayout1` ab Divide. PolyReduce zeigt etwa 44.50% verbleibende Geometrie; Merge und Export tragen Warnmarkierungen. Parameter und Warntexte fehlen. Folgendes sind Prüfrichtungen, keine gesicherten Ursachen:

| Symptom | Zu prüfen |
| --- | --- |
| Fehlende/beschädigt wirkende Teile | Gruppen, Löschungen, tatsächliche Exportobjekte, Geometrieoperationen und Reduktion kleiner Teile, Normalen, Transformationen, Animation |
| Fehlende UVs | Existenz und Attributklasse von `uv`, Kopier-/Bereinigungsoperationen, Exportinhalt und Importauswertung |
| Painter verweigert Import | Exakte Meldung, Format, gültige Geometrie, abgeschlossener Export und lesbare Datei; fehlende UVs sind nicht die einzige Möglichkeit |
| Texturfehler in Bewegung | Live-Geometrie, Referenz-/Live-Eckzuordnung, frameweise Topologieänderung durch Reduktion und tatsächlich kopierte Attribute |

Eine Ursachendiagnose benötigt die passende HIP-Version, die exportierte Datei und Logs. Alte Installer werden hier nicht wieder aufgenommen.

## 8. 191548, 192735, 120908: statische Verbesserung ist keine Animationsabnahme

191548 vom Abend des 8. November zeigt ein geordneteres UV-Layout. Laut meiner Erinnerung ergaben wiederholte Importprüfungen schließlich eine gleichmäßigere Holztextur im statischen Zustand. 120908 vom 9. November dokumentiert die Möbel-/Materialvorschau in UE.

[![UVB04 | 191548: geordneteres statisches UV-Layout, keine Animationsabnahme.](../../../../../records/houdini/uv-and-material-workflow/images/nov08-09/04-preview.webp)](../../../../../records/houdini/uv-and-material-workflow/images/nov08-09/04-original.png)

**UVB04｜191548: geordneteres statisches UV-Layout, keine Animationsabnahme.**
[![UVB06 | 120908: UE-Möbel-/Holzmaterialvorschau vom 9. November, kein Nachweis anderer Frames.](../../../../../records/houdini/uv-and-material-workflow/images/nov08-09/06-preview.webp)](../../../../../records/houdini/uv-and-material-workflow/images/nov08-09/06-original.png)

**UVB06｜120908: UE-Möbel-/Holzmaterialvorschau vom 9. November, kein Nachweis anderer Frames.**

Die Holzmaserung blieb unterschiedlich ausgerichtet: auf manchen Teilen horizontal, auf anderen vertikal. Das erschwerte weitere Arbeit. **Texturdichte, Inselausrichtung, Nähte und animierte Zuordnung sind getrennte Prüfpunkte.** Gleichmäßige Maserung bestätigt weder die Richtung noch spätere Frames.

Die 2D-Ansicht von 192735 enthält auffällige dreieckige beziehungsweise diagonale Flächenmuster:

[![UVB05 | 192735: dreieckige/diagonale Muster in der 2D-Ansicht; Ursache unbestätigt.](../../../../../records/houdini/uv-and-material-workflow/images/nov08-09/05-preview.webp)](../../../../../records/houdini/uv-and-material-workflow/images/nov08-09/05-original.png)

**UVB05｜192735: dreieckige/diagonale Muster in der 2D-Ansicht; Ursache unbestätigt.**

Das passt zur geschilderten Bildstörung, unterscheidet aber nicht sicher zwischen Triangulierung, UV-Verzerrung, Materialrichtung und Normalen. Dreiecke sind nicht grundsätzlich fehlerhaft; ein bestimmter neu hinzugefügter Node ist ebenfalls nicht belegt.

Für diese Phase am 9. November hielt ich Frame eins beziehungsweise die statische Darstellung für brauchbar, während **weitere Animationsframes weiterhin Texturfehler zeigten**. Das ist keine Abnahme aller Frames, Assets oder Exporte. Die bestimmte KI-Anweisung zu Frame eins hatte ich als unveränderliche Regel behandelt und einen Einzelframe mit einer funktionierenden Pipeline verwechselt. Diese Kommunikationslektion bleibt erhalten. Eine Time-Shift-Referenz kann dennoch richtig sein; welcher Zuordnungs-/Ausgabefehler konkret vorlag, bleibt hier ungeklärt.

Die zuvor genannten über zwei Wochen und diese Versuche beschreiben dieselbe fortlaufende Belastung, keine zusätzlich zu addierenden Zeiträume. Spätere UV-Änderungen betrafen auch Modelle, Stückzahlen, Topologie, Maserungsdichte und -richtung. Sie sind nicht sämtlich einem Time Shift zuzuordnen. Weitere Materialien ergänzen den jeweiligen Versionsstand.

## 9. 9. November: Versuch und Ablehnung eines direkt generierten Klimagerät-Meshs

Die Möbelarbeit dauerte bereits über einen Monat, bei fortgesetzter UV-Nacharbeit. Ich fragte mich, ob derselbe Aufwand für ein Klimagerät und weitere Assets tragbar wäre, und testete eine Online-Bild-/KI-zu-3D-Route.

[![UVB07 | 121917: Prüfung des generierten Klimagerät-Samples in UE.](../../../../../records/houdini/uv-and-material-workflow/images/nov08-09/07-preview.webp)](../../../../../records/houdini/uv-and-material-workflow/images/nov08-09/07-original.png)

**UVB07｜121917: Prüfung des generierten Klimagerät-Samples in UE.**
[![UVB08 | 122051: Generierungsseite mit Trellis 3D und angezeigten Statistiken.](../../../../../records/houdini/uv-and-material-workflow/images/nov08-09/08-preview.webp)](../../../../../records/houdini/uv-and-material-workflow/images/nov08-09/08-original.png)

**UVB08｜122051: Generierungsseite mit Trellis 3D und angezeigten Statistiken.**
[![UVB09 | 122651: Dreiecks-Drahtgitterprüfung des Klimagerät-Samples.](../../../../../records/houdini/uv-and-material-workflow/images/nov08-09/09-preview.webp)](../../../../../records/houdini/uv-and-material-workflow/images/nov08-09/09-original.png)

**UVB09｜122651: Dreiecks-Drahtgitterprüfung des Klimagerät-Samples.**

Zu sehen sind ein UE-Sample, die Generierungsseite und eine Drahtgitterprüfung. Die Seite nennt **Model: Trellis 3D**, 13.639 Vertices und 22.040 Dreiecke. Das sind angezeigte Angaben, kein unabhängiges Mesh-Audit. Domain des Dienstes, Gratislimits und Modellversion sind nicht belegt. Das UE-Drahtgitter zeigt unregelmäßige Triangulierung, aber nicht, dass jedes Dreieck abgetrennt ist. Die Form erreichte mein Hard-Surface-Ziel nicht.

Mit meiner damaligen Zeit, Erfahrung und Werkzeugauswahl fand ich das Sample nicht praktikabel nach Bauteilen bearbeitbar, abwickelbar und texturierbar und übernahm es nicht. Diese praktische Einschätzung beweist keine technische Unmöglichkeit einer Reparatur.

Ich verglich dies mit einer unbefriedigenden RealityCapture-Erfahrung ungefähr zwei Jahre zuvor. Photogrammetrie und generative Modellierung sind verschiedene Methoden; persönliche Samples beweisen kein identisches Verhalten aller kostenlosen Produkte. Entscheidend war **fehlende bequeme Strukturkontrolle, ohne Garantie, durch weiteren Credit-Verbrauch ein wartbares Asset zu erhalten**.

## 10. Richtungswechsel: codegesteuerte Generierung statt einmaligem Mesh

Ich entschied mich für die Untersuchung von Codex-/KI-unterstützter prozeduraler Modellentwicklung anstelle direkter Fertigmesh-Generierung als Hauptablauf. Beim Klimagerät wollte ich Maße, Bauteilstruktur und Bevels ausdrücklich steuern und Topologie, UVs und Materialbeziehungen weiter prüfen können.

Das war eine neue Produktions- und Forschungsrichtung, **kein damals bereits fertiger parametrischer Klimagerät-Generator**. Code allein garantiert keine Korrektheit. Parameter, Bauteilaufgaben, stabile Identität, UV-Planung und Prüfungen müssen entworfen werden. Die weitere Forschung wird gesondert dokumentiert.

## 11. Spätere Einträge und Prüfablauf

Der spätere [Eintrag zur UV-Ruhereferenz und Animation](../../../Houdini.md#room-uv-animation-20261125) bewahrt den Erfolg für eine konkrete Version. Er bestätigt nicht jede Kombination aus Time Shift und Attribute Copy und löst weder die spätere unvollständige/gestoppte [Boolean-Möbelreparatur](../2026-12-10-desk-boolean-uv/README.md) noch die [UV-Arbeit an Requisiten im Projekt 120](../2026-12-10-new-props-uv/README.md). Diese Aufgaben werden hier nicht wieder aufgenommen.

| Phase | Prüffrage |
| --- | --- |
| Modell/Klassifikation | Sind Verformungsstruktur, Bauteilidentität und Materialkategorien klar? |
| Statische UVs | Passen Nähte, Verzerrung, Dichte, Ausrichtung und Abstände? Ist Überlappung beabsichtigt? |
| Materialprobe | Wurden Checker und einfache Materialien vor Detailarbeit geprüft? |
| Animation | Bleibt die Ausgabe live und die Referenzzuordnung gültig? |
| Export/Nutzung | Wurde dieselbe Version in Export, Painter und UE getrennt geprüft? |

Die Fehlversuche helfen, sichtbare Geometrie, Farbgruppen oder geordnete UV-Ansichten nicht mit einer korrekten Material-/Animationspipeline zu verwechseln. Die Mehrarbeit zeigt fehlende Prüfungen; Selbstabwertung ersetzt keine Analyse. Weitere Materialien ergänzen dieses Thema.
