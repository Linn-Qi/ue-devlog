<!-- language-switch:start -->
<p align="right">
  <a href="../../../../en/records/houdini/modeling-and-initial-motion/README.md"><kbd>English</kbd></a> ·
  <a href="README.md"><kbd>Deutsch ✓</kbd></a> ·
  <a href="../../../../../records/houdini/modeling-and-initial-motion/README.md"><kbd>中文</kbd></a>
</p>
<!-- language-switch:end -->

# Modellierung und erste Bewegungsabläufe

<!-- layout:v1:start -->
[Prozessübersicht](../../project/classroom-process-guide/README.md) · [UV- und Materialfehlersuche →](../uv-and-material-workflow/README.md)
<!-- layout:v1:end -->


Aktualisiert: 2026-12-14. Quellen sind meine aktuelle Schilderung, frühere Produktionsaufzeichnungen und aus Word extrahierte Prozessbilder. Die Produktion umfasst mehrere Phasen; das Kapitel ist thematisch geordnet. Das Dokumentationsdatum ist kein Produktionsdatum.

Die Arbeit begann mit prozeduralen Tischen/Stühlen und Raum-Blockouts. Danach folgten Parameteroberflächen, Houdini Engine, Zufallsbewegung, Raumverformung und Cache-Import. Im Mittelpunkt steht, **wie Modellstruktur, Bauteilidentität, UVs und Bewegung spätere Änderungen beeinflussen**.

Ich legte Produktionsziele fest, erstellte frühe manuelle Node-Experimente, entschied über Parameter und Bildwirkung und prüfte Ergebnisse in Houdini und UE. Später unterstützte Codex beim Schreiben von Python-, Attribute-Wrangle- und Node-Verbindungscode; meine Rückmeldungen führten zu Korrekturen. Diese Unterstützung ersetzt die gestalterischen und technischen Entscheidungen nicht und bestätigt nicht automatisch jeden Versuch.

[Zurück zu den Houdini-Themen](../../../Houdini.md) · [Alle 29 Originalbilder](../../project/2026-12-14-word-process-images/README.md)


<!-- layout:v1:start -->
**Auf dieser Seite**

- [Kapitelübersicht](#layout-section-1)
- [1. HDA-Verpackung: Namen und Parameteroberfläche zuerst festlegen](#layout-section-2)
- [2. Houdini Engine und Sessions: Versionen vor dem Neuverbinden prüfen](#layout-section-3)
- [3. Erste prozedurale Tisch-/Stuhlversion: Zufallshöhe und getrennte Bauteile](#layout-section-4)
- [4. Gekrümmte Flächen und Ausrichtung: kein grundsätzliches UE-Kompatibilitätsproblem](#layout-section-5)
- [5. Wand-Blockout: Boolean-Öffnungen mit Türen und Fenstern zusammen planen](#layout-section-6)
- [6. Vorschauentscheidung: Bewegung hauptsächlich in Houdini einstellen](#layout-section-7)
- [7. Zufällige Flugbewegung: Zeitquelle und Steuerungsaufgaben festlegen](#layout-section-8)
- [8. Wandbiegung, Subdivision und UVs: Verformungsstruktur früh planen](#layout-section-9)
- [9. Erweiterungen: Licht, Bücher, Papier und Bewegungsbeziehungen](#layout-section-10)
- [Ergänzendes Experiment | Prozedurale Wolken- und Verbindungsformen: nach zwei Tagen gestoppt](#layout-section-11)
- [10. Ablauf für die nächste Produktion](#layout-section-12)
<!-- layout:v1:end -->


<!-- layout:v1:start -->
<a id="layout-section-1"></a>
<!-- layout:v1:end -->

## Kapitelübersicht

- [HDA-Namen, Parameter und Sessions](#asset-packaging)
- [Tisch-/Stuhlhöhe und stabile Identität](#desk-height)
- [Flächen, Ausrichtung und Boolean-Öffnungen](#curves)
- [Vorschau und Zufallsbewegung](#preview)
- [Geometry Cache, Zeit und Asset-Updates](#animation)
- [Subdivision, UVs und Datenumfang](#uv)
- [Erweiterungen mit Büchern und Papier](#props)
- [Frühes Effektexperiment und Stoppentscheidung](#early-effects-experiment)
- [Nächster Produktionsablauf und aktueller Umfang](#next-time)

<a id="asset-packaging"></a>


<!-- layout:v1:start -->
<a id="layout-section-2"></a>
<!-- layout:v1:end -->

## 1. HDA-Verpackung: Namen und Parameteroberfläche zuerst festlegen

Bei der Asset-Erstellung enthielten Internal Name beziehungsweise Namespace-Einstellungen einen Namen aus der lokalen Rechnerumgebung. In meiner damaligen Konfiguration musste ich die standardmäßig aktivierte Namespace-Option deaktivieren. Mündlich bezeichnete ich sie als **„Add Branch to Namespace“**; die genaue Bezeichnung ist in der jeweiligen Programmversion zu prüfen. Dies dokumentiert einen konkreten Konfigurationsfall und ist keine allgemeine Regel gegen Namespaces in HDAs.

Für die Bedienung in UE übernahm ich die benötigten Parameter in die Asset-Oberfläche und stellte Wertebereiche ein. Künftige Oberflächen sollten zwischen Slider-Bereichen und erzwungenen Grenzen unterscheiden. Darf eine Tür nicht breiter als ihre Wand sein, braucht diese Beziehung eine ausdrückliche Begrenzung; ein angepasster Anzeigebereich allein genügt nicht. Das ist ein Gestaltungsvorschlag, keine Behauptung über eine bereits vorhandene Funktion des alten Assets.

![IMG001 | Dialog zur HDA-Erstellung und Asset-Node](../../../../../records/project/2026-12-14-word-process-images/images/img001-3fa0a2d7d7e8.png)

**IMG001｜Dialog zur HDA-Erstellung und Asset-Node**


<!-- layout:v1:start -->
<details>
<summary>Weitere Prozessbilder · 1 Bilder · aufklappen</summary>
<!-- layout:v1:end -->

![IMG008 | Oberflächenbearbeitung für Houdini-Türparameter](../../../../../records/project/2026-12-14-word-process-images/images/img008-afd872934cfb.png)

**IMG008｜Oberflächenbearbeitung für Houdini-Türparameter**

<!-- layout:v1:start -->
</details>
<!-- layout:v1:end -->


<a id="session"></a>


<!-- layout:v1:start -->
<a id="layout-section-3"></a>
<!-- layout:v1:end -->

## 2. Houdini Engine und Sessions: Versionen vor dem Neuverbinden prüfen

Dieser Ablauf verwendete **Houdini Engine** in UE. Zusätzliche Plugins wie Houdini FX LiveLink aktivierte ich dafür nicht. Andere Projekte können diese durchaus verwenden.

Die Session-Verbindung benötigt eine kompatible Kombination aus Houdini, UE und Plugin. Bei Verbindungsproblemen half in einigen Fällen das erneute Erstellen beziehungsweise Starten einer Session. Nach einem Versionswechsel musste die Konfiguration erneut geprüft werden. In meiner Schilderung kommen grüne und orange Schaltflächen vor; ohne eindeutige Nahaufnahme werden deren Funktionen nicht anhand der Farbe festgelegt. Für die Fehlersuche sind Versionen, Verbindungsstatus und Logs zu dokumentieren und die passenden Session-Befehle zu verwenden.

![IMG007 | Houdini-Einträge in der UE-Plugin-Liste](../../../../../records/project/2026-12-14-word-process-images/images/img007-94f58b8570a1.png)

**IMG007｜Houdini-Einträge in der UE-Plugin-Liste**


<!-- layout:v1:start -->
<details>
<summary>Weitere Prozessbilder · 1 Bilder · aufklappen</summary>
<!-- layout:v1:end -->

[![IMG021 | UE Message Log: Diagnoseansicht](../../../../../assets/previews/site/d4fbeb8ba3670f74.webp)](https://github.com/Linn-Qi/ue-devlog/blob/main/records/project/2026-12-14-word-process-images/images/img021-0c3d95b593e4.png?raw=true)

**IMG021｜UE Message Log: Diagnoseansicht**

<!-- layout:v1:start -->
</details>
<!-- layout:v1:end -->


<a id="desk-height"></a>


<!-- layout:v1:start -->
<a id="layout-section-4"></a>
<!-- layout:v1:end -->

## 3. Erste prozedurale Tisch-/Stuhlversion: Zufallshöhe und getrennte Bauteile

Eine Kernfunktion war die zufällige Höhenverstellung. Verteilungspunkte steuerten Tisch-/Stuhlsätze; obere und untere Tischteile waren getrennt, damit sich der obere Teil relativ zum Unterbau verstellen ließ. Die Ergebnisse konnten in Houdini betrachtet werden. Dies beschreibt die damalige Struktur, nicht identische Höheneinstellungen in sämtlichen Bildern.

Ich erwähnte zwei Systeme. Ausgeführt wurden in dieser Schilderung die **zufällige Höhensteuerung** und die spätere **zufällige Flug-/Dekonstruktionsbewegung**; entsprechend sind sie hier eingeordnet.

[![IMG019 | Tisch/Stuhl-Verteilung und Generierungsnetzwerk in Houdini](../../../../../assets/previews/site/885eea21e7c5826a.webp)](https://github.com/Linn-Qi/ue-devlog/blob/main/records/project/2026-12-14-word-process-images/images/img019-bac0e5877f92.png?raw=true)

**IMG019｜Tisch/Stuhl-Verteilung und Generierungsnetzwerk in Houdini**


<!-- layout:v1:start -->
<details>
<summary>Weitere Prozessbilder · 1 Bilder · aufklappen</summary>
<!-- layout:v1:end -->

[![IMG022 | Tisch/Stuhl-Streuung mit Parametern und Nodes](../../../../../assets/previews/site/b3f7b1cf7981a403.webp)](https://github.com/Linn-Qi/ue-devlog/blob/main/records/project/2026-12-14-word-process-images/images/img022-a13485d2e858.png?raw=true)

**IMG022｜Tisch/Stuhl-Streuung mit Parametern und Nodes**

<!-- layout:v1:start -->
</details>
<!-- layout:v1:end -->


### Bauteilidentität vor lokalen Änderungen festlegen

Verteilungs-/Template-Punkte und die Tausenden Mesh-Punkte einzelner Möbel liegen auf unterschiedlichen Ebenen. Eine Änderung der Punktreihenfolge, Geometrie oder zusammengeführter Holz-/Metallzweige kann die Bedeutung früherer Punktnummern und Kennungen verändern. Ein lokaler Edit funktioniert zunächst, kann nach einer upstream Änderung jedoch andere Elemente auswählen.

Ich hatte Holz und Metall getrennt mit Kennungen versehen. Nach dem Zusammenführen gerieten Auswahlen oder Zuordnungen durcheinander; ich beobachtete beschädigte Geometrie. Die Ursache wurde hier nicht nachgestellt. Ein bestimmter Attributkonflikt ist daher nicht nachgewiesen.

Künftige Strukturen sollten **Instanzidentität, Bauteilidentität und Materialklassifikation** trennen und vor dem Zusammenführen auf Kollisionen prüfen. Stabile Kennungen, benannte Gruppen und upstream Parameter sind vorübergehenden Punktnummern vorzuziehen. Auch der frühere Rat zu weniger Transform-Nodes meint weniger überlappende, angesammelte Korrekturen, kein Verbot normaler Transform-Nodes.


<!-- layout:v1:start -->
<details>
<summary>Weitere Prozessbilder · 1 Bilder · aufklappen</summary>
<!-- layout:v1:end -->

[![IMG005 | Tisch/Stuhl-Anordnung und Attributtabelle in Houdini](../../../../../assets/previews/site/02220f54fe6225ab.webp)](https://github.com/Linn-Qi/ue-devlog/blob/main/records/project/2026-12-14-word-process-images/images/img005-63b63d50dc67.png?raw=true)

**IMG005｜Tisch/Stuhl-Anordnung und Attributtabelle in Houdini**

<!-- layout:v1:start -->
</details>
<!-- layout:v1:end -->


<a id="curves"></a>


<!-- layout:v1:start -->
<a id="layout-section-5"></a>
<!-- layout:v1:end -->

## 4. Gekrümmte Flächen und Ausrichtung: kein grundsätzliches UE-Kompatibilitätsproblem

Einige Stuhlflächen wurden in UE falsch dargestellt. Zunächst vermutete ich ein Programm- oder Flächenkompatibilitätsproblem; später erkannte ich die umgekehrte Ausrichtung der betroffenen Flächen. **In Houdini modellierte gekrümmte Flächen können in UE verwendet werden; hier musste die Quellgeometrie geprüft werden.**

Meine Erfahrung mit den Modelliermethoden war gemischt: Wiederholte Unterteilung eines quadratischen Meshs erschwerte die Kontrolle über Dichte und Struktur. In meinem damaligen Curve-Ablauf war die präzise Längensteuerung umständlich. Bevel erreichte nicht die gewünschte industrielle Formwirkung. Gegenüber Blender/Rhino empfand ich diese direkte Bearbeitung damals als weniger bequem; Houdinis Vorteil war die fortlaufende parametrische Anpassung. Das sind persönliche Produktionserfahrungen, keine allgemeingültigen Werkzeuggrenzen. Schließlich entstand eine akzeptable Fläche mit weiterem Verbesserungspotenzial.

**Reverse ändert die Polygon-Eckpunktreihenfolge; Pack bündelt Geometrie.** Die Flächen sind dort umzukehren, wo interne Polygone zugänglich sind; Normalen und Transformationen müssen geprüft werden. Pack repariert nicht automatisch Normalen und entfernt keine Dreiecke.

[![IMG006 | Prüfung von Stuhl und Tischbeinen aus niedriger Perspektive in UE](../../../../../assets/previews/site/384d8e56b4637e19.webp)](https://github.com/Linn-Qi/ue-devlog/blob/main/records/project/2026-12-14-word-process-images/images/img006-925643f653b3.png?raw=true)

**IMG006｜Prüfung von Stuhl und Tischbeinen aus niedriger Perspektive in UE**

<a id="boolean"></a>


<!-- layout:v1:start -->
<a id="layout-section-6"></a>
<!-- layout:v1:end -->

## 5. Wand-Blockout: Boolean-Öffnungen mit Türen und Fenstern zusammen planen

Mein Ablauf beginnt mit einem Blockout, um Licht- und Öffnungspositionen festzulegen. Zunächst verband ich Boolean-Nodes manuell. Danach ließ ich Codex anhand dieser Experimente Code und Node-Verbindungen erstellen. Rote und blaue Wandabschnitte dienten der visuellen Unterscheidung.

Nach dem Ausschneiden stellte sich eine weitere Frage: Tür/Fenster manuell platzieren oder über die Öffnung steuern? Ich würde den Blockout-Ansatz beibehalten, aber Öffnungsdaten und Schnittstellen für Anbauteile früher definieren. Türen, Rahmen und Platzhalter sollten dieselben Positionen und Maße nutzen, statt eine zweite Platzierungslogik zu benötigen.

![IMG010 | Farbcodierte Wandsegmente](../../../../../records/project/2026-12-14-word-process-images/images/img010-f4d12a073dde.png)

**IMG010｜Farbcodierte Wandsegmente**


<!-- layout:v1:start -->
<details>
<summary>Weitere Prozessbilder · 2 Bilder · aufklappen</summary>
<!-- layout:v1:end -->

![IMG012 | Türelement und getrennte Wandsegmente](../../../../../records/project/2026-12-14-word-process-images/images/img012-b8dfb64bd1e0.png)

**IMG012｜Türelement und getrennte Wandsegmente**
[![IMG015 | Fensteröffnungen und Parameterbearbeitung](../../../../../assets/previews/site/8ed64082be66ea62.webp)](https://github.com/Linn-Qi/ue-devlog/blob/main/records/project/2026-12-14-word-process-images/images/img015-555e6f960da4.png?raw=true)

**IMG015｜Fensteröffnungen und Parameterbearbeitung**

<!-- layout:v1:start -->
</details>
<!-- layout:v1:end -->


Laut meiner Schilderung wurden die dunkelblaue Wand und der weiße Platzhalter in UE geometrisch brauchbar dargestellt. Die Blöcke dienten Experimenten zur Tür-/Fensterplatzierung; einzelne Bilder bestimmen nicht die endgültige Funktion jedes Bauteils. **Die UVs nach Pack waren zu diesem Zeitpunkt noch nicht geprüft.**

Außerdem sah ich mehrere Teilungslinien beziehungsweise eine Triangulierung auf Wänden. Nach Reverse und Pack wirkte das rosa Raumbeispiel besser. Da mehrere Änderungen gemeinsam stattfanden, ist damit nicht bewiesen, dass Pack Dreiecke entfernte. Unsichtbare Teilungslinien belegen keine Quad-Topologie. Geometrie, Normalen, Import-Triangulierung und Viewport-Darstellung müssen getrennt untersucht werden.


<!-- layout:v1:start -->
<details>
<summary>Weitere Prozessbilder · 2 Bilder · aufklappen</summary>
<!-- layout:v1:end -->

[![IMG014 | Wand- und Tisch/Stuhl-Vorschau in UE](../../../../../assets/previews/site/ed650c6d19abb12e.webp)](https://github.com/Linn-Qi/ue-devlog/blob/main/records/project/2026-12-14-word-process-images/images/img014-acc6c828b42b.png?raw=true)

**IMG014｜Wand- und Tisch/Stuhl-Vorschau in UE**
![IMG017 | Raum-Asset und Parameteransicht in UE](../../../../../records/project/2026-12-14-word-process-images/images/img017-a851ea47f401.png)

**IMG017｜Raum-Asset und Parameteransicht in UE**

<!-- layout:v1:start -->
</details>
<!-- layout:v1:end -->


<a id="preview"></a>


<!-- layout:v1:start -->
<a id="layout-section-7"></a>
<!-- layout:v1:end -->

## 6. Vorschauentscheidung: Bewegung hauptsächlich in Houdini einstellen

Eine Echtzeitvorschau zwischen Houdini und UE wurde ausprobiert oder erwogen. Die gleichzeitige Berechnung war aufwendig und führte zu starken Verzögerungen. Für diesen auf Umgebungsanimation ausgerichteten Ablauf entschied ich mich, **Bewegungen vorwiegend in Houdini einzustellen und zu prüfen, dann zu exportieren und in UE zu kontrollieren**. Eine ständige Synchronisierung ist dafür nicht zwingend. Auch bei Anwendungen wie Painter bevorzuge ich bedarfsgerechte Aktualisierungen.

Für Bildvergleiche sollten Kameraposition, Ausrichtung, Brennweite, Seitenverhältnis und Maßstab möglichst übereinstimmen. Das unterstützt die Beurteilung der Bewegungskomposition, ersetzt aber keine Material-, Licht- oder Leistungsprüfung in der Engine. Bandbreite, CPU, GPU und Speicher wurden in dieser Runde nicht gemessen; ein bestimmter „versteckter Bug“ ist deshalb nicht als Ursache der Verzögerungen nachgewiesen.

[![IMG004 | UE-Szene neben dem Houdini-Fenster für Tische/Stühle](../../../../../assets/previews/site/5166a20b657281de.webp)](https://github.com/Linn-Qi/ue-devlog/blob/main/records/project/2026-12-14-word-process-images/images/img004-804682c2252b.png?raw=true)

**IMG004｜UE-Szene neben dem Houdini-Fenster für Tische/Stühle**

<a id="animation"></a>


<!-- layout:v1:start -->
<a id="layout-section-8"></a>
<!-- layout:v1:end -->

## 7. Zufällige Flugbewegung: Zeitquelle und Steuerungsaufgaben festlegen

Bei späteren Flug-/Dekonstruktionsexperimenten unterstützte Codex mit Attribute-Wrangle- und Bewegungscode; ich stellte die Wirkung ein und prüfte sie. Ich beschrieb dies als an physikalischen Regeln orientierte Bewegung. Ohne Solver-Aufzeichnungen ist das kein Nachweis eines validierten Starrkörper-Physiksystems.

Zusätzlich versuchte ich einstellbare Kontrollen, etwa höher fliegende Tische oder weiter entfernte Stühle. Bei gemischten manuellen und automatischen Anpassungen beobachtete ich eine Zeit-/Frameratenabweichung. Das beweist keine grundsätzliche Unvereinbarkeit. Künftig sind Szenen-FPS, Zeitschritt, Bewegungstreiber, Cache-Abtastung und Wiedergaberate festzulegen, damit dieselbe Bewegung nicht doppelt gesteuert wird.

Meine Priorität ist **prozedurale Steuerung großer Umgebungsbewegungen mit wenigen ausdrücklichen Kontrollen für wichtige Objekte**. Nach der Sichtprüfung Parameter und Version sichern und das Ergebnis cachen, statt wiederholt downstream einzelne Punkte zu bearbeiten. Daraus folgt weder, dass prozedurale Bewegung nie überarbeitet werden darf, noch, dass jedes Objekt vollständig automatisch sein muss.

[![IMG024 | Verformungsvorschau von Tischen/Stühlen und Raum in Houdini](../../../../../assets/previews/site/7f33685e516607c8.webp)](https://github.com/Linn-Qi/ue-devlog/blob/main/records/project/2026-12-14-word-process-images/images/img024-daf247766cf7.png?raw=true)

**IMG024｜Verformungsvorschau von Tischen/Stühlen und Raum in Houdini**


<!-- layout:v1:start -->
<details>
<summary>Weitere Prozessbilder · 2 Bilder · aufklappen</summary>
<!-- layout:v1:end -->

[![IMG023 | Dekonstruierter Klassenraum bei warmem Licht](../../../../../assets/previews/site/ea9557d0fc2ad025.webp)](https://github.com/Linn-Qi/ue-devlog/blob/main/records/project/2026-12-14-word-process-images/images/img023-08437cd11245.png?raw=true)

**IMG023｜Dekonstruierter Klassenraum bei warmem Licht**
[![IMG027 | Schwebende Bauteile und Klassenraum bei warmem Licht](../../../../../assets/previews/site/b895e7a1d2505c13.webp)](https://github.com/Linn-Qi/ue-devlog/blob/main/records/project/2026-12-14-word-process-images/images/img027-3bda865cbdc7.png?raw=true)

**IMG027｜Schwebende Bauteile und Klassenraum bei warmem Licht**

<!-- layout:v1:start -->
</details>
<!-- layout:v1:end -->


### Cache-Import bedeutet noch keine Gameplay-Integration

Ich importierte über den Geometry-Cache-Weg, prüfte feste Abtast-/Wiedergabezeiten und steuerte die Geometrieanimation über **Sequencer**. Importoptionen hängen von Format und Version ab; ein einzelnes Kontrollkästchen ist keine universelle Anforderung.

Für den hier beschriebenen Cache-Ablauf ist die **vollständige Anbindung von Gameplay-Blueprints, Kollision und Physikinteraktion noch nicht abgeschlossen**. Abspielbare Geometrie belegt diese Systeme nicht. Vorhandene UI- oder Traum-Manager-Arbeit beweist auch nicht automatisch die Verbindung zu diesem Cache.

### Dateiaktualisierung: stabile Namen und der richtige Aktualisierungsweg

Den Basisnamen `space4` behalte ich bei, um die Zuordnung zum bestehenden Asset zu erhalten, besonders in UE. Bei einem Ordnerwechsel muss der Quellpfad ausdrücklich aktualisiert oder eine neue Importquelle gewählt werden. Derselbe Name allein garantiert keine Ersetzung.

In Substance Painter lässt sich über die Mesh-Aktualisierung eine andere Datei auswählen. Materialsätze, UVs und vorhandene Malergebnisse sind dennoch zu prüfen. UE-Reimport, Geometry-Cache-Update und Houdini-Engine-Recook/Bake sind unterschiedliche Vorgänge. Vorher muss der tatsächliche Weg klar sein. Siehe [frühere Tisch-/Stuhlerfahrungen](../2026-12-12-deskchair-production-lessons/README.md).

<a id="uv"></a>


<!-- layout:v1:start -->
<a id="layout-section-9"></a>
<!-- layout:v1:end -->

## 8. Wandbiegung, Subdivision und UVs: Verformungsstruktur früh planen

Zum Biegen der Wände experimentierte ich mit Kurven-/Verformungssteuerungen. Bei zu wenigen Segmenten wirkte die Verformung unterbrochen oder gebrochen, weshalb ich Geometrie unterteilte. Eine großflächige Unterteilung erhöhte jedoch auch die Dichte unnötiger Bauteile und damit Berechnungs-, Cache- und Exportkosten.

Ich berichtete von etwa **2 GB** für Stuhlanimationen und **4 GB** für Raumanimationen. Das sind Erinnerungen an unterschiedliche historische Ausgaben, keine neuen Messungen und keine zu addierenden Angaben zur aktuellen Release-Größe. Starke Polygonreduktion beschädigte Silhouetten und Bauteile und ließ Stühle zerbrochen wirken. Eine zufriedenstellende Gesamtbalance von Datenumfang und Bildqualität ist noch nicht nachgewiesen.

[![IMG025 | Biegevorschau der Raumstruktur in Houdini](../../../../../assets/previews/site/eec3d62f126c2a22.webp)](https://github.com/Linn-Qi/ue-devlog/blob/main/records/project/2026-12-14-word-process-images/images/img025-e470871bcb81.png?raw=true)

**IMG025｜Biegevorschau der Raumstruktur in Houdini**

Eine frühe Kette wickelte UVs während der Animation wiederholt neu ab. Das verursachte zusätzliche Berechnungen und erschwerte Referenzbeziehungen. **Spätere Aufzeichnungen beschreiben bereits das verbesserte Verfahren mit UV-Ruhereferenz und animierter Geometrie**; siehe [historischer UV-/Animationseintrag](../../../Houdini.md#room-uv-animation-20261125). Wiederholtes Unwrap ist nicht als einziges weiterhin verwendetes Verfahren darzustellen. Ebenso bestätigt die Verbesserung nicht jede spätere Topologieänderung.

Meine zentrale Erkenntnis lautet: **Subdivide nicht wahllos an ein fertiges Gesamtasset anhängen, ohne Topologie, UVs und Datenbudget zu planen.** Für dieses visuelle Experiment akzeptierte ich zunächst die gewünschte Bildwirkung. Künftig möchte ich mich nicht auf hochdichte Ganzraum-Geometriecaches stützen. Geplante Verformungssegmente, gezielte Dichte, niedrig aufgelöste Referenzen und alternative Darstellungen wie Instanztransformationen, Skelett- oder Vertexanimation sind mögliche Vergleichsansätze, keine hier bereits umgesetzten Ersatzlösungen.

Ein Verfahren für einen kurzen Bildtest ist nicht automatisch für ein Echtzeitspiel oder VR geeignet. VR benötigt weiterhin Geräte-, Framezeit- und Interaktionsprüfungen.

<a id="props"></a>


<!-- layout:v1:start -->
<a id="layout-section-10"></a>
<!-- layout:v1:end -->

## 9. Erweiterungen: Licht, Bücher, Papier und Bewegungsbeziehungen

Nach dem Import von Raum und Tischen/Stühlen in UE richtete ich Licht ein und erweiterte über Code Buch-/Papiersysteme und Teile der Buchanimation. Spätere Node-Ansichten zeigen die Asset-Organisation in Zweigen und die Umgebungsbewegungsversuche.

[![IMG003 | Klassenraum bei Tageslicht und Tisch/Stuhl-Materialvorschau in UE](../../../../../assets/previews/site/af668f923387a46e.webp)](https://github.com/Linn-Qi/ue-devlog/blob/main/records/project/2026-12-14-word-process-images/images/img003-a917a2521207.png?raw=true)

**IMG003｜Klassenraum bei Tageslicht und Tisch/Stuhl-Materialvorschau in UE**


<!-- layout:v1:start -->
<details>
<summary>Weitere Prozessbilder · 2 Bilder · aufklappen</summary>
<!-- layout:v1:end -->

[![IMG028 | Tischobjekte, Tisch/Stuhl-Anordnung und Node-Struktur](../../../../../assets/previews/site/8a56f9d04cd204c5.webp)](https://github.com/Linn-Qi/ue-devlog/blob/main/records/project/2026-12-14-word-process-images/images/img028-0fd89ffece63.png?raw=true)

**IMG028｜Tischobjekte, Tisch/Stuhl-Anordnung und Node-Struktur**
[![IMG029 | Klassenraum-Assets und gegliedertes Node-Netzwerk](../../../../../assets/previews/site/329b4e9d0da07885.webp)](https://github.com/Linn-Qi/ue-devlog/blob/main/records/project/2026-12-14-word-process-images/images/img029-60c3849a49d3.png?raw=true)

**IMG029｜Klassenraum-Assets und gegliedertes Node-Netzwerk**

<!-- layout:v1:start -->
</details>
<!-- layout:v1:end -->


Details werden später unter Requisitengenerierung, Anbindung/Bewegung und UV/Materialien geführt. Die vorhandenen Einträge zur [starren Mitführung mit zwei Stash-Referenzen](../2026-12-09-rigid-follow-stash/README.md) und [zufälligen Tisch-Bücherstapelanordnung](../2026-12-09-desktop-books-random/README.md) enthalten abgegrenzte Ergebnisse. Sie bestätigen keine erfolgreiche spätere Boolean-UV-Reparatur der Möbel oder Reparatur der importierten Requisiten im Projekt 120. Deren unvollständiger beziehungsweise gestoppter Status bleibt erhalten.

<a id="early-effects-experiment"></a>


<!-- layout:v1:start -->
<a id="layout-section-11"></a>
<!-- layout:v1:end -->

## Ergänzendes Experiment | Prozedurale Wolken- und Verbindungsformen: nach zwei Tagen gestoppt

Dieser Stapel enthält 9 Quelldateien und 8 unterschiedliche Bilder. Alle Quellenzuordnungen bleiben ohne Qualitätsauswahl erhalten. Leichte Vorschaubilder verlinken die Originale in voller Auflösung.

In einer frühen Untersuchung versuchte ich, mit Houdini-Nodes prozedurale Effekte für die Traumumgebung zu gestalten: umgebende, fließende oder verflochtene Formen im Klassenraum. Nach etwa zwei Tagen lagen mehrere Formstudien und Szenentests vor. Der Ansatz wurde jedoch nicht in die endgültig gewählte Lösung übernommen.

### Ausgangspunkt ist mein eigener Entwurf, keine von KI festgelegte Richtung

Das erste bereitgestellte Bild ist meine erste formale gemalte Kompositionsstudie für diese Untersuchung. Geneigte Möbel, große warme und kühle Farbflächen sowie ein heller Bereich strukturieren den Traumklassenraum. Rechts oben ist zusätzlich eine externe Gemäldereferenz sichtbar. Deren Quelle ist noch anzugeben; sie gehört nicht zu meiner eigenen Urheberschaft.

[![FX05 | Meine erste formale gemalte Kompositionsstudie; rechts oben ist eine externe Gemäldereferenz sichtbar.](../../../../../records/houdini/modeling-and-initial-motion/images/effects/05-preview.webp)](../../../../../records/houdini/modeling-and-initial-motion/images/effects/05-original.png)

**FX05｜Meine erste formale gemalte Kompositionsstudie; rechts oben ist eine externe Gemäldereferenz sichtbar.**


Diese Komposition wollte ich mit partikel-/wolkenartigen Formen umsetzen. Ich wählte Niagara damals nicht, weil Partikelgröße, Verteilung und Bewegung der von mir betrachteten oder erprobten Ansätze nicht meinem Ziel entsprachen. Auch den damals erwogenen Blueprint-Ansatz hielt ich für meine Iteration nicht für passend. Das sind persönliche Projektentscheidungen, kein Nachweis, dass Niagara keine großen Wolkenformen erzeugen kann oder Blueprints grundsätzlich ineffizient sind.

Deshalb untersuchte ich unregelmäßige polygonale beziehungsweise organische Formen in Houdini. Einige statische oder nahe Ansichten funktionierten visuell, die Bewegung wirkte jedoch unnatürlich und erreichte das Ziel nicht. Lange Berechnungen und starke Verzögerungen verschärften das Problem. Der Ansatz blieb bei Formprototypen und Szenentests; etwa zwei Tage Forschung führten zu keinem endgültig übernommenen Effekt. Ich empfand den damaligen Rechner als praktisch ausgelastet. Die mündliche Hardwareangabe ist jedoch mehrdeutig; GPU-Modell, VRAM und RAM werden daraus nicht abgeleitet.

### KI-Referenzablauf: beschreiben, vergleichen, selbst anpassen

Zuerst bestimme ich meine Komposition und Absicht. Danach beschreibe ich die gewünschte Wirkung und nutze KI für Analyse und generierte Bildreferenzen. Durch Vergleich dieser Bilder passe ich meine gestalterische Richtung an, ähnlich der Sammlung von Referenzen etwa auf Pinterest. Auswahl, Überarbeitung und Szenenproduktion bleiben meine Verantwortung.

Der wiederverwendbare Ablauf lautet: **eigener Entwurf/Ziel → Beschreibung und Analyse → KI-Referenzen → eigene Bewertung und Auswahl → Houdini-/UE-Versuche → anhand visueller und praktischer Ergebnisse fortsetzen oder stoppen**.


<!-- layout:v1:start -->
<details>
<summary>Weitere Prozessbilder · 1 Bilder · aufklappen</summary>
<!-- layout:v1:end -->

[![FX04 | KI-generierte visuelle Referenzcollage, keine eigene Handmalerei oder UE-Umsetzung. 下载 (4).png und 下载 (8).png sind identisch.](../../../../../records/houdini/modeling-and-initial-motion/images/effects/04-preview.webp)](../../../../../records/houdini/modeling-and-initial-motion/images/effects/04-original.png)

**FX04｜KI-generierte visuelle Referenzcollage, keine eigene Handmalerei oder UE-Umsetzung. 下载 (4).png und 下载 (8).png sind identisch.**

<!-- layout:v1:start -->
</details>
<!-- layout:v1:end -->


Mit dieser Ergänzung ist bestätigt, dass die frühere Wolkencollage mit mehreren Ansichten KI-generiert war. Sie wird als KI-Referenz eingeordnet, nicht als meine Handmalerei, finales UE-Rendering oder implementierter Animationseffekt. Sie beschreibt gewünschte Raumverteilung, Farbe und Form. Die neuen UE-Bilder zeigen außerdem Materialtests und eine Verarbeitung von Proxy- zu Static-Meshes. Eine Fortschrittsanzeige von 100% allein bestätigt weder die anschließende Bedienbarkeit des Editors noch abgeschlossene Animations- oder Leistungstests.


<!-- layout:v1:start -->
<details>
<summary>Weitere Prozessbilder · 2 Bilder · aufklappen</summary>
<!-- layout:v1:end -->

[![FX06 | Material- und Szenentest organischer Formen in UE.](../../../../../records/houdini/modeling-and-initial-motion/images/effects/06-preview.webp)](../../../../../records/houdini/modeling-and-initial-motion/images/effects/06-original.png)

**FX06｜Material- und Szenentest organischer Formen in UE.**

[![FX07 | Houdini-Engine-Dialog zur Umwandlung von Proxy- zu Static-Meshes; 100% Fortschritt ist keine vollständige Abnahme.](../../../../../records/houdini/modeling-and-initial-motion/images/effects/07-preview.webp)](../../../../../records/houdini/modeling-and-initial-motion/images/effects/07-original.png)

**FX07｜Houdini-Engine-Dialog zur Umwandlung von Proxy- zu Static-Meshes; 100% Fortschritt ist keine vollständige Abnahme.**

<!-- layout:v1:start -->
</details>
<!-- layout:v1:end -->


### Methoden und sichtbare Ergebnisse

Die bereitgestellten Bilder zeigen mehrere Versuchszweige, keine vollständig geprüfte zusammenhängende Pipeline:

- Auf Punkte kopierte Kugeln wurden über VDB-Umwandlung, Formänderung, Glättung und Rückwandlung in Polygone zu Gruppenformen verarbeitet. Zufallsauswahl und Shortest-Path-Nodes sind ebenfalls sichtbar.


<!-- layout:v1:start -->
<details>
<summary>Weitere Prozessbilder · 1 Bilder · aufklappen</summary>
<!-- layout:v1:end -->

[![FX09 | Frühes Node-Experiment mit Kugelkopien, VDB-Gruppen und Zufallsauswahl.](../../../../../records/houdini/modeling-and-initial-motion/images/effects/09-preview.webp)](../../../../../records/houdini/modeling-and-initial-motion/images/effects/09-original.png)

**FX09｜Frühes Node-Experiment mit Kugelkopien, VDB-Gruppen und Zufallsauswahl.**

<!-- layout:v1:start -->
</details>
<!-- layout:v1:end -->


- Ein weiterer Zweig enthält Voronoi, Remesh, Noise und VDB und zeigt farbige organische Formen.


<!-- layout:v1:start -->
<details>
<summary>Weitere Prozessbilder · 1 Bilder · aufklappen</summary>
<!-- layout:v1:end -->

[![FX01 | Organische Wolkenform und VDB-Node-Experiment in Houdini.](../../../../../records/houdini/modeling-and-initial-motion/images/effects/01-preview.webp)](../../../../../records/houdini/modeling-and-initial-motion/images/effects/01-original.png)

**FX01｜Organische Wolkenform und VDB-Node-Experiment in Houdini.**

<!-- layout:v1:start -->
</details>
<!-- layout:v1:end -->


- Ein Verbindungsversuch nutzt Nachbarschaftsverbindungen, PolyWire und VDB für netzartige oder verzweigte Strukturen.


<!-- layout:v1:start -->
<details>
<summary>Weitere Prozessbilder · 1 Bilder · aufklappen</summary>
<!-- layout:v1:end -->

[![FX03 | Verbindungs-, PolyWire- und VDB-Formexperiment in Houdini.](../../../../../records/houdini/modeling-and-initial-motion/images/effects/03-preview.webp)](../../../../../records/houdini/modeling-and-initial-motion/images/effects/03-original.png)

**FX03｜Verbindungs-, PolyWire- und VDB-Formexperiment in Houdini.**

<!-- layout:v1:start -->
</details>
<!-- layout:v1:end -->


- UE-Bilder zeigen Tests mit dem Klassenraum. In einer Sequencer-Ansicht ist eine Geometry-Cache-Spur namens `air1` zu sehen. Das dokumentiert einen Test, nicht die Abnahme vollständiger Animation, Leistung oder Gameplay-Anbindung.


<!-- layout:v1:start -->
<details>
<summary>Weitere Prozessbilder · 1 Bilder · aufklappen</summary>
<!-- layout:v1:end -->

[![FX02 | Klassenraum-/Wolkenformtest in UE; kein finales Ergebnis.](../../../../../records/houdini/modeling-and-initial-motion/images/effects/02-preview.webp)](../../../../../records/houdini/modeling-and-initial-motion/images/effects/02-original.png)

**FX02｜Klassenraum-/Wolkenformtest in UE; kein finales Ergebnis.**

<!-- layout:v1:start -->
</details>
<!-- layout:v1:end -->


- Die letzte Wolkencollage ist eine KI-generierte Referenz für seitliche Formen, Mittelweg und Höhenstaffelung, keine eigene Handmalerei oder umgesetzte Wirkung.

### Warum ich aufhörte

Mit zunehmender Geometrie und Berechnung kam es auf meinem Rechner zu starken Verzögerungen. Normales Arbeiten und Iterieren war kaum möglich. Das Experiment **erreichte keinen praktikablen Produktionsablauf und keine endgültige Übernahme und wurde gestoppt**. Einige Formen blieben visuell interessant und werden als Untersuchung dokumentiert.

Ich vermutete unzureichende Hardware, erfasste jedoch keine CPU-/GPU-, Speicher-, Voxelgrößen-, Polygonzahl- oder Node-Laufzeitmessungen. Belegt ist somit, dass der Ansatz auf dem damaligen Rechner mit diesen Einstellungen nicht effizient bearbeitbar war. Ein Hardwarewechsel allein ist keine nachgewiesene Lösung; ebenso sind VDB oder die Anzahl der Nodes nicht grundsätzlich als Ursache bestätigt.

### Erkenntnisse für einen weiteren Versuch

Vor der Ausweitung auf den gesamten Raum sollten Bildwirkung und Rechenkosten an einem kleinen Beispiel geprüft werden. Künftig könnten Kopieren, Voxelisierung, Glättung, Remeshing und Caching einzeln gemessen, Voxel-/Geometriedichte begrenzt und Zwischenergebnisse gespeichert werden. Danach ließe sich über Optimierung oder eine andere Darstellungsform entscheiden. Das sind Vorschläge, keine bereits umgesetzten Verbesserungen.

Dieser Abschnitt dokumentiert **visuelle Forschung, einen technischen Versuch und eine Stoppentscheidung**, keinen fertigen Effekt und keine bestätigte Leistungsoptimierung.

<a id="next-time"></a>


<!-- layout:v1:start -->
<a id="layout-section-12"></a>
<!-- layout:v1:end -->

## 10. Ablauf für die nächste Produktion

| Phase | Zuerst festlegen | Wiederholtes Problem vermeiden |
| --- | --- | --- |
| Blockout | Wandform, Licht, Öffnungen, Anbauteilschnittstellen | Zweite manuelle Platzierungslogik nach dem Ausschneiden |
| Prototyp | Aufgaben oberer/unterer Teile, Einheiten, Maße, Flächen, Ausrichtung | Quellprobleme mit späteren Patches verdecken |
| Identität | Getrennte stabile Instanz-, Bauteil- und Materialkennungen | Kollisionen und verschobene Edit-Auswahlen nach dem Zusammenführen |
| Topologie/UV | Verformungssegmente, Unterteilungsbereich, UV-Referenz und Übertragung | Wahllose globale Unterteilung und Unwrap pro Frame |
| Bewegung | Zeitquelle, Parameter, wenige Kontrollen für wichtige Objekte | Überschreiben zwischen automatischer und manueller Steuerung |
| Engine-Anbindung | Versionen, Session, Ausgabetyp, Aktualisierungsweg | Verbindung, Wiedergabe, Bake und Gameplay gleichsetzen |
| Übergabe | Repräsentative Frames, Dateiumfang, Bild- und Interaktionsergebnisse | Ganze Python-Shell-Installer neu schreiben oder Abnahme vorzeitig behaupten |

**Aktueller Umfang:** Produktionsrückblick, Bildzuordnung und dreisprachige Dokumentation. Kein Modell wurde neu berechnet; Nodes, UVs, Animation und UE-Projekt wurden nicht verändert. Zuerst dieses Thema vervollständigen, danach weitere Houdini-Kapitel ausbauen.
