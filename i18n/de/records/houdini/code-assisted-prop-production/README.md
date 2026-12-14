<!-- language-switch:start -->
<p align="right">
  <a href="../../../../en/records/houdini/code-assisted-prop-production/README.md"><kbd>English</kbd></a> ·
  <a href="README.md"><kbd>Deutsch ✓</kbd></a> ·
  <a href="../../../../../records/houdini/code-assisted-prop-production/README.md"><kbd>中文</kbd></a>
</p>
<!-- language-switch:end -->

# Codegestützte Kleinasset-Produktion: vom einmaligen Mesh zur veränderbaren Methode

<!-- layout:v1:start -->
[Prozessübersicht](../../project/classroom-process-guide/README.md) · [← UV- und Materialfehlersuche](../uv-and-material-workflow/README.md)
<!-- layout:v1:end -->



Dokumentiert: 2026-12-14; die Bilder stammen überwiegend vom 21.–22. November. Versuche und Rückmeldungen erhalten nicht automatisch den Prüfumfang späterer Versionen.

[Zurück zu Houdini](../../../Houdini.md) · [Vorhandener Fünf-Stufen-Rückblick](../2026-12-06-ai-workflow/README.md) · [Parallele Collage-/Kunstentwicklung](../../environment/composition-and-value-development/README.md#collage-and-ai-direction)



<!-- layout:v1:start -->
**Auf dieser Seite**

- [1. Warum Codeunterstützung](#layout-section-1)
- [2. Bücherregal und Buchbewegung: brauchbare Versuche mit Wartungsaufwand](#layout-section-2)
- [3. 005733: Ablehnung des Baumresultats](#layout-section-3)
- [4. Tafeln und kleine Bauteile: Regeln übernehmen Wiederholung](#layout-section-4)
- [5. Zwei verbleibende Probleme](#layout-section-5)
- [6. Wiederverwendbarer Python-Shell-Ablauf](#layout-section-6)
<!-- layout:v1:end -->



<!-- layout:v1:start -->
<a id="layout-section-1"></a>
<!-- layout:v1:end -->

## 1. Warum Codeunterstützung

Eine generierte Form ließ sich oft strukturell schwer ändern. Bessere Geometrie garantierte noch keine brauchbaren UVs, Texturen oder Engine-Integration. Meine Anforderungen wurden **verständliche Struktur, veränderbare Parameter, prüfbare UVs und wiederverwendbare Ergebnisse**.

Der bestehende Fünf-Stufen-Bericht beschreibt direkte Generierung, unterstützte Geometriekorrektur, protokollgestützte Generierung, Node-/Parametersteuerung und Engine-Prüfung. Das sind Projektphasen, keine allgemeine Werkzeugrangliste oder Abnahme jedes hier gezeigten Assets.

Ich wählte Methoden, definierte Ziele und prüfte Gestaltung und Nutzbarkeit. KI/Codex unterstützte Python und Generierungsoperationen. Strukturverständnis, Prüfung und Überarbeitung blieben notwendig; laufender Code bedeutete keine Asset-Abnahme.



<!-- layout:v1:start -->
<a id="layout-section-2"></a>
<!-- layout:v1:end -->

## 2. Bücherregal und Buchbewegung: brauchbare Versuche mit Wartungsaufwand

Ich versuchte ein Regal anhand visueller Referenz und codegesteuerte Buchbewegungen. Das Animationsexperiment fand ich akzeptabel. Code zu verstehen und wiederholt Änderungen anzufordern blieb jedoch aufwendig, nicht automatisch einfacher als direkte Änderungen über klare Node-Parameter.

[![ART4-07 | 165744: Regalprototyp/Python-Oberfläche, keine vollständige Animationsabnahme.](../../../../../records/project/2026-12-14-art-and-code-props/images/07-preview.webp)](../../../../../records/project/2026-12-14-art-and-code-props/images/07-original.png)

**ART4-07｜165744: Regalprototyp/Python-Oberfläche, keine vollständige Animationsabnahme.**

Mündlich nannte ich eine KI-Regalreferenz um 003839 und einen Animationsversuch um 004502. Entsprechend benannte Einzeldateien fehlen im Archiv. Das überprüfbare Regal-/Python-Bild 165744 dokumentiert einen Versuch, nicht den vollständigen Animationsbereich oder korrekten Gesamtcode. Die spätere [Regal-UV-/Materialüberarbeitung](../2026-12-05-paper-bookcase/README.md) hat ihren eigenen Umfang.



<!-- layout:v1:start -->
<a id="layout-section-3"></a>
<!-- layout:v1:end -->

## 3. 005733: Ablehnung des Baumresultats

[![ART4-06 | 005733: codegenerierter Baumversuch; diese Version wurde verworfen.](../../../../../records/project/2026-12-14-art-and-code-props/images/06-preview.webp)](../../../../../records/project/2026-12-14-art-and-code-props/images/06-original.png)

**ART4-06｜005733: codegenerierter Baumversuch; diese Version wurde verworfen.**

Code erzeugte Äste und Blätter, doch Form und Erscheinung dieser Version entsprachen nicht meinem Ziel. Erfolgreiche Skriptausführung ersetzt kein gestalterisches Urteil. Andere Vegetationsansätze werden dadurch nicht widerlegt; die [spätere Stadt-/Baumkartenarbeit](../../../Houdini.md#city-forest-20261129) behält ihre eigenen Belege.



<!-- layout:v1:start -->
<a id="layout-section-4"></a>
<!-- layout:v1:end -->

## 4. Tafeln und kleine Bauteile: Regeln übernehmen Wiederholung

Weitere Versuche betrafen Tafeln/Ablagen, Wanddisplays, Papier und Kleinteile. Die Bilder zeigen Python-Zweige, Bedienelemente und Kombinationen von Papier und Befestigungen/Klebeband. Regeln sollten Wiederholung reduzieren; Proportionen, Dichte, Farben und Übernahme entschied ich weiterhin selbst.

[![ART4-08 | 173653: Versuch mit Wanddisplay, Papier und Generierungscode.](../../../../../records/project/2026-12-14-art-and-code-props/images/08-preview.webp)](../../../../../records/project/2026-12-14-art-and-code-props/images/08-original.png)

**ART4-08｜173653: Versuch mit Wanddisplay, Papier und Generierungscode.**


<!-- layout:v1:start -->
<details>
<summary>Weitere Prozessbilder · 2 Bilder · aufklappen</summary>
<!-- layout:v1:end -->

[![ART4-09 | 174020: Wanddisplay-Bauteile, Parameter und Node-Struktur.](../../../../../records/project/2026-12-14-art-and-code-props/images/09-preview.webp)](../../../../../records/project/2026-12-14-art-and-code-props/images/09-original.png)

**ART4-09｜174020: Wanddisplay-Bauteile, Parameter und Node-Struktur.**
[![ART4-10 | 235647: Tafelprototyp und Geometrieinformationen.](../../../../../records/project/2026-12-14-art-and-code-props/images/10-preview.webp)](../../../../../records/project/2026-12-14-art-and-code-props/images/10-original.png)

**ART4-10｜235647: Tafelprototyp und Geometrieinformationen.**

<!-- layout:v1:start -->
</details>
<!-- layout:v1:end -->



Auch Vorhänge über Python Shell und Parameter wurden beschrieben. Ein Chatbild zeigt Bedienelemente, das Archiv enthält aber kein Vorhangoriginal. Die Untersuchung bleibt bis zu eigenen Materialien und Prüfungen getrennt; andere erfolgreiche Kleinteile bestätigen sie nicht.



<!-- layout:v1:start -->
<a id="layout-section-5"></a>
<!-- layout:v1:end -->

## 5. Zwei verbleibende Probleme

### Nutzbare Geometrie kann zu umfangreich sein

Ich erinnere mich an eine Pavillonausgabe von mehreren hundert MB, nach Reduktion/Kompression weiter über 100 MB. Ohne Originalmessung bleibt offen, ob HIP, Mesh, Cache oder Paket gemeint war. Andere Pavillonversionen dürfen damit nicht vermischt werden.

Dateigröße, Dreiecke, Materialien/Texturen und Laufzeitleistung sind getrennte Größen. Es gibt keine allgemeine Spielasset-Grenze von „wenigen hundert KB“. Trotzdem braucht Generierung ein zweckbezogenes Budget. Zu viel Subdivision, wiederholte Geometrie und Animationsabtastung erhöhen Kosten. Meine praktische Priorität waren kleine Assets oder konkrete Kamerabedarfe, keine grundsätzliche Beschränkung prozeduraler Modellierung auf Kleinteile.

[Vorhandene Pavillonbelege](../2026-12-06-ai-workflow/README.md) bestätigen das konkrete native Ergebnis und einen Biegetest. Die [spätere HDA-Verpackung](../2026-12-11-pavilion-hda/README.md) behält ihre offene UE-/Bake-Abnahme.

### Überlappende Flächen benötigen eine genaue Diagnose

Ich berichtete Engine-Artefakte an überlappenden Wanddisplayflächen und verstand sie als zusammengeklebte Geometrie. Screenshots beweisen kein automatisches Verschweißen aller Überlappungen durch KI. Koplanare Tiefenkonflikte, doppelte Flächen, falsches Fuse/Verschweißen, Boolean, Normalen und tatsächliche Risse sind verschiedene Möglichkeiten.

Quell-Nodes, Abstände, doppelte Topologie, Normalen und Ergebnisse vor/nach Export prüfen. Nicht pauschal alles mergen/fusen oder neu bauen. Hier wird der Befund dokumentiert, nicht am Originalprojekt reproduziert oder repariert.



<!-- layout:v1:start -->
<a id="layout-section-6"></a>
<!-- layout:v1:end -->

## 6. Wiederverwendbarer Python-Shell-Ablauf

1. Maße, Einsatz, Kameradistanz, Qualitätsziel, Budget und Referenzen definieren.
2. Bestehende Einträge und geschützte Assets lesen; Änderungsumfang begrenzen.
3. Bauteile mit Namen, Maßen, Materialklassen und stabiler Identität planen.
4. UVs, Normalen, Überlappungsabstände und Parameter bei der Generierung berücksichtigen.
5. Kleine Muster und repräsentative Parameter vor größerer Komplexität prüfen.
6. Häufige Änderungen als Node-Parameter zugänglich machen und Version speichern.
7. Houdini, Texturierung, Export und UE getrennt prüfen; Ergebnisse und Fehler festhalten.

Das ist eine Arbeitsmethode, kein universeller Ein-Klick-Generator. Hintergrundnutzung, Nahaufnahme und „Spitzenqualität“ brauchen jeweils Kamera-, Material-, Topologie- und Leistungsnachweise. Weitere Abnahmen bleiben assetbezogen.
