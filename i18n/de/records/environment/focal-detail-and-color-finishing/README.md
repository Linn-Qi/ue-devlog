<!-- language-switch:start -->
<p align="right">
  <a href="../../../../../records/environment/focal-detail-and-color-finishing/README.md"><kbd>中文</kbd></a> ·
  <a href="../../../../../i18n/en/records/environment/focal-detail-and-color-finishing/README.md"><kbd>English</kbd></a> ·
  <a href="README.md"><kbd>Deutsch ✓</kbd></a>
</p>
<!-- language-switch:end -->

# Fokus-Assets, Warm-Kalt-Gestaltung und finale Bilder

<!-- layout:v1:start -->
[Prozessübersicht](../../project/classroom-process-guide/README.md) · [← Hintergrund, Raumwiederverwendung und Licht](../exterior-depth-and-detail/README.md)
<!-- layout:v1:end -->



Aktualisiert: 2026-12-14

Grundlage sind mein Rückblick und 22 historische Screenshots vom 9.–11. Dezember 2026. Alle Original-PNGs bleiben mit anklickbaren leichten Vorschauen erhalten, vor späterer Auswahl. AAA im Archivtitel drückt meinen Anspruch aus; der Bericht beschreibt konkrete Methoden und Bilder.

[Umgebung](../../../Environment.md) · [Materialien](../../../Material.md) · [Dream System](../../../Dream_System.md) · [Vorherige Phase: Raum und Licht](../exterior-depth-and-detail/README.md#photoshop-reuse-and-lighting) · [UV-Probleme und Technikbericht](../../../records/houdini/uv-and-material-workflow/README.md)



<!-- layout:v1:start -->
**Auf dieser Seite**

- [1. Detailaufwand nach Kamera und Licht verteilen](#layout-section-1)
- [2. UE als Farbpalette und autorisierte Asset-Wiederverwendung](#layout-section-2)
- [3. Animationslogik wiederverwenden, gescheiterte UV-Änderung bewahren](#layout-section-3)
- [4. Ein Lächeln aus Resolve und Wiederverwendung von BP Dream System](#layout-section-4)
- [5. Lokalfarbe durch malerische Warm-Kalt-Beziehungen korrigieren](#layout-section-5)
- [6. Impressionistische Richtung: vom Photoshop-Entwurf zu Painter-Texturen](#layout-section-6)
- [7. Ausgewählte Endbilder und Übergabe an die Nachbearbeitung](#layout-section-7)
<!-- layout:v1:end -->



<!-- layout:v1:start -->
<a id="layout-section-1"></a>
<!-- layout:v1:end -->

## 1. Detailaufwand nach Kamera und Licht verteilen

In dieser Phase verfeinerte ich nicht mehr alle Assets gleichermaßen. Vorrang hatten die nahe Tür, ein zentral beleuchteter bläulich wirkender Stuhl und einige Vordergrundstühle. Licht sowie Helligkeits- und Farbkontraste lenken Aufmerksamkeit. Beleuchtung war hier ein Kriterium neben Bildgröße, Schärfe, Silhouette und erzählerischer Funktion.

115842 zeigt Tür und Raum, 120943 die Türoberfläche und das 2D-Layout in Painter, 125050 erneut die UE-Szene und 151715 weitere Möbelbearbeitung. Laut meinem Rückblick konzentrierte sich die Detailarbeit vor allem auf vier Vordergrundstühle. Das genügte dieser Kamera, bedeutet aber keine Fertigstellung aller anderen Ansichten.

Mit „Sculpting“ meine ich hier vor allem die Verfeinerung von Oberflächentexturen, Gebrauchsspuren und Relief. Painter-Ansichten allein belegen keine neue geometrische Modellierung oder Verschiebung. 162719 zeigt den damaligen veränderten Raum zum Vergleich.

[![FIN01 | 2026-12-09 115842 — Tür und beleuchtete Möbel vor weiterer Verfeinerung](../../../../../records/project/2026-12-14-focal-detail-finishing/images/01-preview.webp)](../../../../../records/project/2026-12-14-focal-detail-finishing/images/01-original.png)

**FIN01 | 2026-12-09 115842 — Tür und beleuchtete Möbel vor weiterer Verfeinerung**



<!-- layout:v1:start -->
<details>
<summary>Weitere Prozessbilder · 4 Bilder · aufklappen</summary>
<!-- layout:v1:end -->

[![FIN02 | 2026-12-09 120943 — Türoberfläche und 2D-Layout in Painter](../../../../../records/project/2026-12-14-focal-detail-finishing/images/02-preview.webp)](../../../../../records/project/2026-12-14-focal-detail-finishing/images/02-original.png)

**FIN02 | 2026-12-09 120943 — Türoberfläche und 2D-Layout in Painter**

[![FIN04 | 2026-12-09 125050 — Tür und Klassenraum zurück in UE](../../../../../records/project/2026-12-14-focal-detail-finishing/images/04-preview.webp)](../../../../../records/project/2026-12-14-focal-detail-finishing/images/04-original.png)

**FIN04 | 2026-12-09 125050 — Tür und Klassenraum zurück in UE**

[![FIN05 | 2026-12-09 151715 — Verfeinerung wichtiger Möbelbereiche in Painter](../../../../../records/project/2026-12-14-focal-detail-finishing/images/05-preview.webp)](../../../../../records/project/2026-12-14-focal-detail-finishing/images/05-original.png)

**FIN05 | 2026-12-09 151715 — Verfeinerung wichtiger Möbelbereiche in Painter**

[![FIN06 | 2026-12-09 162719 — Zwischenstand des veränderten Klassenraums](../../../../../records/project/2026-12-14-focal-detail-finishing/images/06-preview.webp)](../../../../../records/project/2026-12-14-focal-detail-finishing/images/06-original.png)

**FIN06 | 2026-12-09 162719 — Zwischenstand des veränderten Klassenraums**

<!-- layout:v1:start -->
</details>
<!-- layout:v1:end -->





<!-- layout:v1:start -->
<a id="layout-section-2"></a>
<!-- layout:v1:end -->

## 2. UE als Farbpalette und autorisierte Asset-Wiederverwendung

123251 zeigt UE-Materialgraph und Szene. Ich nutzte UE als Farbpalette: Lerp und Farbmischung sollten lokale Materialien in das gesamte Licht- und Farbkonzept einbinden, statt jedes Objekt isoliert schön zu gestalten. Das beschreibt meinen künstlerischen Schwerpunkt, nicht den gesamten Funktionsumfang von UE oder die ausschließliche Nutzung eines Nodes.

Lerp interpoliert gemäß Alpha zwischen zwei Eingängen. Das ist ein Mischwerkzeug, keine automatische Farbharmonie. Helligkeit, Sättigung, Kanten und Warm-Kalt-Beziehungen müssen weiterhin beurteilt und gegebenenfalls mit Masken und Parametern gesteuert werden.

175449 dokumentiert die Szene nach der Wiederverwendung fremder Modelle. **Laut meiner Angabe wurden mir die betreffenden Modelle mit kommerzieller Nutzungserlaubnis überlassen.** Diese Herkunft bleibt genannt; nicht alle Modelle werden als Eigenentwurf dargestellt. Erlaubnisdokumente sind in dieser Bildserie nicht enthalten, und der Screenshot benennt keine vollständige Assetliste.

[![FIN03 | 2026-12-09 123251 — UE-Szene und Farbmischungs-Materialgraph](../../../../../records/project/2026-12-14-focal-detail-finishing/images/03-preview.webp)](../../../../../records/project/2026-12-14-focal-detail-finishing/images/03-original.png)

**FIN03 | 2026-12-09 123251 — UE-Szene und Farbmischungs-Materialgraph**



<!-- layout:v1:start -->
<details>
<summary>Weitere Prozessbilder · 1 Bilder · aufklappen</summary>
<!-- layout:v1:end -->

[![FIN07 | 2026-12-09 175449 — Szene nach Fremdasset-Nutzung; Erlaubnis laut Autor](../../../../../records/project/2026-12-14-focal-detail-finishing/images/07-preview.webp)](../../../../../records/project/2026-12-14-focal-detail-finishing/images/07-original.png)

**FIN07 | 2026-12-09 175449 — Szene nach Fremdasset-Nutzung; Erlaubnis laut Autor**

<!-- layout:v1:start -->
</details>
<!-- layout:v1:end -->





<!-- layout:v1:start -->
<a id="layout-section-3"></a>
<!-- layout:v1:end -->

## 3. Animationslogik wiederverwenden, gescheiterte UV-Änderung bewahren

Ich ergänzte Bücher über die bestehenden Nodes und die Flug-/Streulogik. 195848 zeigt Buch-Checker und Nodes, 112133 eine Prüfung von Tisch, Stuhl und Büchern; 174317 und 174428 zeigen normalen und veränderten Zustand. Funktionierende Logik ist eine Grundlage für Erweiterungen. Identitäten, Transformationen, UVs, Materialien und Elternbeziehungen bleiben jedoch getrennt zu prüfen; gemeinsames Fliegen ist keine vollständige Animationsabnahme.

Der spätere Versuch, vorhandene Möbel um Muttern/Öffnungen zu ergänzen, bewahrte alte UVs und bemalte Texturen nicht erfolgreich und wurde aufgegeben. Das entspricht dem bestehenden Bericht über die nach Schrauben/Booleans gescheiterte und gestoppte Stuhl-UV-Reparatur. Gute Zwischenbilder beheben diesen Fehler nicht rückwirkend.

Nicht jede UV-Änderung zerstört Bemalung. Änderungen an Topologie, Layout oder Materialzuweisung erlauben aber keine ungeprüfte Annahme unveränderter Texturzuordnung. Änderungsziel, spätere Verformung und Texturerhalt zuerst festlegen; Transfer oder Reprojektion gegebenenfalls separat prüfen. Gestoppte Reparaturen werden hier nicht wieder aufgenommen.

Auch KI-Zusammenarbeit muss nachvollziehbar sein: Entweder kennt sie aktuelle Nodes und Vorgaben, oder ich kann ihre Änderungen prüfen. Undurchsichtiger UV-Code, auf den ich nur warte, erschwert die Fehlersuche.

[![FIN08 | 2026-12-09 195848 — Buch-Checker und Nodes in Houdini](../../../../../records/project/2026-12-14-focal-detail-finishing/images/08-preview.webp)](../../../../../records/project/2026-12-14-focal-detail-finishing/images/08-original.png)

**FIN08 | 2026-12-09 195848 — Buch-Checker und Nodes in Houdini**



<!-- layout:v1:start -->
<details>
<summary>Weitere Prozessbilder · 3 Bilder · aufklappen</summary>
<!-- layout:v1:end -->

[![FIN09 | 2026-12-10 112133 — Checker-Prüfung an Möbeln und Büchern](../../../../../records/project/2026-12-14-focal-detail-finishing/images/09-preview.webp)](../../../../../records/project/2026-12-14-focal-detail-finishing/images/09-original.png)

**FIN09 | 2026-12-10 112133 — Checker-Prüfung an Möbeln und Büchern**

[![FIN10 | 2026-12-10 174317 — Normaler Klassenraum nach Ergänzung der Bücher](../../../../../records/project/2026-12-14-focal-detail-finishing/images/10-preview.webp)](../../../../../records/project/2026-12-14-focal-detail-finishing/images/10-original.png)

**FIN10 | 2026-12-10 174317 — Normaler Klassenraum nach Ergänzung der Bücher**

[![FIN11 | 2026-12-10 174428 — Veränderter Klassenraum nach Ergänzung der Bücher](../../../../../records/project/2026-12-14-focal-detail-finishing/images/11-preview.webp)](../../../../../records/project/2026-12-14-focal-detail-finishing/images/11-original.png)

**FIN11 | 2026-12-10 174428 — Veränderter Klassenraum nach Ergänzung der Bücher**

<!-- layout:v1:start -->
</details>
<!-- layout:v1:end -->





<!-- layout:v1:start -->
<a id="layout-section-4"></a>
<!-- layout:v1:end -->

## 4. Ein Lächeln aus Resolve und Wiederverwendung von BP Dream System

Als dem Bild ein zentrales Zeichen fehlte, griff ich die frühere Idee eines langsam erscheinenden Lächelns auf der Tafel auf. Statt alles in UE aufzubauen, gestaltete ich Bild und Leuchten mit vertrauten DaVinci-Resolve-Werkzeugen und importierte das Ergebnis nach UE. 195436 zeigt Resolve, 200854 Ressourcen/Vorschau in UE und 212843 das Motiv im veränderten Raum. Ein bestimmtes finales Bild-/Videoformat oder eine Materialverschaltung wird dadurch nicht belegt.

Danach verwendete ich das frühere BP Dream System für Überblendung und allmähliches Erscheinen ausgewählter Materialien erneut. Name und Wiederverwendungsbeschreibung stammen aus meinem Bericht. Screenshots zeigen Bild-/Editorstände, keine unabhängige Prüfung von Auslösung, kontinuierlichen Übergängen, allen Blueprint-Pfaden oder SceneCue-Funktionen.

Wenn mehrere Programme einen Effekt ermöglichen, wähle ich den vertrauten, effizienten und gut übertragbaren Weg. Entscheidend ist anschließend, ob das Motiv in der Szene einen Fokus schafft, nicht nur isoliert gut aussieht.

[![FIN12 | 2026-12-10 195436 — Erstellung des Lächelns in DaVinci Resolve](../../../../../records/project/2026-12-14-focal-detail-finishing/images/12-preview.webp)](../../../../../records/project/2026-12-14-focal-detail-finishing/images/12-original.png)

**FIN12 | 2026-12-10 195436 — Erstellung des Lächelns in DaVinci Resolve**



<!-- layout:v1:start -->
<details>
<summary>Weitere Prozessbilder · 2 Bilder · aufklappen</summary>
<!-- layout:v1:end -->

[![FIN13 | 2026-12-10 200854 — Lächeln-Ressourcen und Vorschau in UE](../../../../../records/project/2026-12-14-focal-detail-finishing/images/13-preview.webp)](../../../../../records/project/2026-12-14-focal-detail-finishing/images/13-original.png)

**FIN13 | 2026-12-10 200854 — Lächeln-Ressourcen und Vorschau in UE**

[![FIN14 | 2026-12-10 212843 — Lächeln-Motiv im veränderten Raum](../../../../../records/project/2026-12-14-focal-detail-finishing/images/14-preview.webp)](../../../../../records/project/2026-12-14-focal-detail-finishing/images/14-original.png)

**FIN14 | 2026-12-10 212843 — Lächeln-Motiv im veränderten Raum**

<!-- layout:v1:start -->
</details>
<!-- layout:v1:end -->





<!-- layout:v1:start -->
<a id="layout-section-5"></a>
<!-- layout:v1:end -->

## 5. Lokalfarbe durch malerische Warm-Kalt-Beziehungen korrigieren

Nach Festlegung der Gesamtrichtung prüfte ich lokale Warm-Kalt-Beziehungen. Vordergrundtische und Stühle können kühle Reflexe und warme Beleuchtung zugleich tragen. Farbton, Helligkeit und Sättigung lösen sie aus der Umgebung, statt alles einheitlich warm oder kalt einzufärben.

234543 zeigt die rote Umgestaltung der Tasche in Painter; 002152 das folgende normale Klassenraumbild; 011554 den veränderten Raum mit Material-/Timelinebearbeitung. Nach meiner Einschätzung war der Taschenbereich zu kühl geworden. Die rote Tasche lieferte einen passenden warmen Gegenpunkt. Das ist eine konkrete Kompositionsentscheidung, keine Regel für ein rotes Objekt in jeder kühlen Zone.

Mein Beitrag besteht darin, zu große Gleichförmigkeit zu erkennen, Kontraststellen festzulegen und Farbe, Stärke und Fläche zu wählen. Automatisierung führt die Farbänderung aus; Grund und Ausmaß bleiben künstlerische Entscheidungen.

[![FIN15 | 2026-12-10 234543 — Rote Taschenanpassung in Painter](../../../../../records/project/2026-12-14-focal-detail-finishing/images/15-preview.webp)](../../../../../records/project/2026-12-14-focal-detail-finishing/images/15-original.png)

**FIN15 | 2026-12-10 234543 — Rote Taschenanpassung in Painter**



<!-- layout:v1:start -->
<details>
<summary>Weitere Prozessbilder · 2 Bilder · aufklappen</summary>
<!-- layout:v1:end -->

[![FIN16 | 2026-12-11 002152 — Normales Bild mit roter Tasche](../../../../../records/project/2026-12-14-focal-detail-finishing/images/16-preview.webp)](../../../../../records/project/2026-12-14-focal-detail-finishing/images/16-original.png)

**FIN16 | 2026-12-11 002152 — Normales Bild mit roter Tasche**

[![FIN17 | 2026-12-11 011554 — Verändertes Bild, Materialgraph und Timeline](../../../../../records/project/2026-12-14-focal-detail-finishing/images/17-preview.webp)](../../../../../records/project/2026-12-14-focal-detail-finishing/images/17-original.png)

**FIN17 | 2026-12-11 011554 — Verändertes Bild, Materialgraph und Timeline**

<!-- layout:v1:start -->
</details>
<!-- layout:v1:end -->





<!-- layout:v1:start -->
<a id="layout-section-6"></a>
<!-- layout:v1:end -->

## 6. Impressionistische Richtung: vom Photoshop-Entwurf zu Painter-Texturen

100506 dokumentiert einen weiteren Photoshop-Farbentwurf. Inspiriert vom Impressionismus, insbesondere Monets Licht- und Farbbehandlung, untersuchte ich reichere Farbbeziehungen im veränderten Raum. Das beschreibt Einfluss und Richtung. Eine eindeutig erkennbare und quellengeprüfte Monet-Vorlage liegt hier nicht vor; es wird weder ein Werktitel erfunden noch Referenzkunst als Eigenwerk beansprucht.

111511 zeigt Painter-Oberflächen und ein streifen-/blockartiges 2D-Layout. Die vorhandene UV-Aufteilung von Geländern beziehungsweise zugehörigen Teilen erschwerte durchgehende Bilder und Pinselspuren. Das Bild zeigt das Layout, erklärt aber nicht jeden Schnitt. Die Arbeit wurde mit dem vorhandenen Layout fortgesetzt; eine gestoppte UV-Reparatur wird damit weder wieder aufgenommen noch abgenommen.

183854 zeigt reichere Warm-Kalt-Beziehungen und mehr Boden-/Oberflächenvariation. Ich empfand das Bild als reifer; das ist eine künstlerische Einschätzung, keine AAA-Zertifizierung. Entscheidend blieb der Vergleich von Ganzem und Detail statt bloß zusätzlichem Texturrauschen.

[![FIN18 | 2026-12-11 100506 — Photoshop-Bildstudie in impressionistischer Richtung](../../../../../records/project/2026-12-14-focal-detail-finishing/images/18-preview.webp)](../../../../../records/project/2026-12-14-focal-detail-finishing/images/18-original.png)

**FIN18 | 2026-12-11 100506 — Photoshop-Bildstudie in impressionistischer Richtung**



<!-- layout:v1:start -->
<details>
<summary>Weitere Prozessbilder · 2 Bilder · aufklappen</summary>
<!-- layout:v1:end -->

[![FIN19 | 2026-12-11 111511 — Painter-Oberfläche und streifen-/blockartiges 2D-Layout](../../../../../records/project/2026-12-14-focal-detail-finishing/images/19-preview.webp)](../../../../../records/project/2026-12-14-focal-detail-finishing/images/19-original.png)

**FIN19 | 2026-12-11 111511 — Painter-Oberfläche und streifen-/blockartiges 2D-Layout**

[![FIN20 | 2026-12-11 183854 — Stand mit reicherem Licht, Farbe und Oberflächen](../../../../../records/project/2026-12-14-focal-detail-finishing/images/20-preview.webp)](../../../../../records/project/2026-12-14-focal-detail-finishing/images/20-original.png)

**FIN20 | 2026-12-11 183854 — Stand mit reicherem Licht, Farbe und Oberflächen**

<!-- layout:v1:start -->
</details>
<!-- layout:v1:end -->





<!-- layout:v1:start -->
<a id="layout-section-7"></a>
<!-- layout:v1:end -->

## 7. Ausgewählte Endbilder und Übergabe an die Nachbearbeitung

Das in diesem Bericht ausgewählte normale Klassenraumbild trägt den Dateinamen **2026-12-11 214003**. Die mündlichen Angaben 213923 und später 214013 werden anhand dieses tatsächlichen Namens zugeordnet. 220359 zeigt den veränderten Klassenraum in der Resolve-Nachbearbeitung. Die Rückkehr zu vertrauten Resolve-Werkzeugen schließt diesen Gestaltungsablauf.

„Final“ bezeichnet meinen ausgewählten Bildstand dieser Iteration, keine Prüfung des gesamten Spiels, aller Kameras, Übergänge, Exportspezifikationen oder der Performance. Diese Veröffentlichung ordnet Dokumente und Bilder, ohne native Modelle, Materialien oder Blueprints zu ändern. Das Portfolio kann diese Auswahl zeigen; das Technikjournal bewahrt offene Probleme und gescheiterte Wege.

[![FIN21 | 2026-12-11 214003 — Vom Autor ausgewähltes finales normales Klassenraumbild](../../../../../records/project/2026-12-14-focal-detail-finishing/images/21-preview.webp)](../../../../../records/project/2026-12-14-focal-detail-finishing/images/21-original.png)

**FIN21 | 2026-12-11 214003 — Vom Autor ausgewähltes finales normales Klassenraumbild**



<!-- layout:v1:start -->
<details>
<summary>Weitere Prozessbilder · 1 Bilder · aufklappen</summary>
<!-- layout:v1:end -->

[![FIN22 | 2026-12-11 220359 — Veränderter Klassenraum und Nachbearbeitung in DaVinci Resolve](../../../../../records/project/2026-12-14-focal-detail-finishing/images/22-preview.webp)](../../../../../records/project/2026-12-14-focal-detail-finishing/images/22-original.png)

**FIN22 | 2026-12-11 220359 — Veränderter Klassenraum und Nachbearbeitung in DaVinci Resolve**

<!-- layout:v1:start -->
</details>
<!-- layout:v1:end -->



[Originalbildverzeichnis und Prüfsummen](../../../../../records/project/2026-12-14-focal-detail-finishing/manifest.json)
