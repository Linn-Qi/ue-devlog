<!-- language-switch:start -->
<p align="right">
  <a href="../../../../../records/houdini/uv-and-material-workflow/README.md"><kbd>中文</kbd></a> ·
  <a href="../../../../en/records/houdini/uv-and-material-workflow/README.md"><kbd>English</kbd></a> ·
  <a href="README.md"><kbd>Deutsch ✓</kbd></a>
</p>
<!-- language-switch:end -->

# UVs und Materialien: Vom ersten Unwrap zur animierten Zuordnung

Stand: 2026-12-14. Grundlage sind meine Schilderung und acht historische Screenshots. Dateinamen ergeben eine Zeitleiste von 2026-10-30 bis 11-08, keine exakten Arbeitszeiträume. Zunächst wird vollständig archiviert, später kuratiert. Modelle oder Reparaturen werden hier nicht neu ausgeführt.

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

## 7. Spätere Einträge und Prüfablauf

Der spätere [Eintrag zur UV-Ruhereferenz und Animation](../../../Houdini.md#room-uv-animation-20261125) bewahrt den Erfolg für eine konkrete Version. Er bestätigt nicht jede Kombination aus Time Shift und Attribute Copy und löst weder die spätere unvollständige/gestoppte [Boolean-Möbelreparatur](../2026-12-10-desk-boolean-uv/README.md) noch die [UV-Arbeit an Requisiten im Projekt 120](../2026-12-10-new-props-uv/README.md). Diese Aufgaben werden hier nicht wieder aufgenommen.

| Phase | Prüffrage |
| --- | --- |
| Modell/Klassifikation | Sind Verformungsstruktur, Bauteilidentität und Materialkategorien klar? |
| Statische UVs | Passen Nähte, Verzerrung, Dichte, Ausrichtung und Abstände? Ist Überlappung beabsichtigt? |
| Materialprobe | Wurden Checker und einfache Materialien vor Detailarbeit geprüft? |
| Animation | Bleibt die Ausgabe live und die Referenzzuordnung gültig? |
| Export/Nutzung | Wurde dieselbe Version in Export, Painter und UE getrennt geprüft? |

Die Fehlversuche helfen, sichtbare Geometrie, Farbgruppen oder geordnete UV-Ansichten nicht mit einer korrekten Material-/Animationspipeline zu verwechseln. Die Mehrarbeit zeigt fehlende Prüfungen; Selbstabwertung ersetzt keine Analyse. Weitere Materialien ergänzen dieses Thema.
