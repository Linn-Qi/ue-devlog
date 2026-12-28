<!-- language-switch:start -->
<p align="right">
  <a href="../en/Dream_System.md"><kbd>English</kbd></a> ·
  <a href="Dream_System.md"><kbd>Deutsch ✓</kbd></a> ·
  <a href="../../Dream_System.md"><kbd>中文</kbd></a>
</p>
<!-- language-switch:end -->

<a id="focal-detail-dec09-11"></a>

## Fokus-Assets, Warm-Kalt-Gestaltung und finale Bilder

[Ablauf und 22 Screenshots](records/environment/focal-detail-and-color-finishing/README.md) — Tür-/Stuhldetails nach Kamera und Licht, UE-Farbmischung, angegebene kommerzielle Erlaubnis wiederverwendeter Modelle, Buchlogik, gescheiterte UV-Änderungen, Resolve-Lächeln, rote Tasche und impressionistische Texturrichtung. Finale Bildauswahl überschreibt keine offenen technischen Probleme.

[![FIN14 | 2026-12-10 212843 — Lächeln-Motiv im veränderten Raum](../../records/project/2026-12-14-focal-detail-finishing/images/14-preview.webp)](../../records/project/2026-12-14-focal-detail-finishing/images/14-original.png)

**FIN14 | 2026-12-10 212843 — Lächeln-Motiv im veränderten Raum**

[![FIN22 | 2026-12-11 220359 — Veränderter Klassenraum und Nachbearbeitung in DaVinci Resolve](../../records/project/2026-12-14-focal-detail-finishing/images/22-preview.webp)](../../records/project/2026-12-14-focal-detail-finishing/images/22-original.png)

**FIN22 | 2026-12-11 220359 — Veränderter Klassenraum und Nachbearbeitung in DaVinci Resolve**


<a id="lookdev-nov23-28"></a>

## Umgebungsgestaltung im November: Texturen und Materialien

[Ablauf und 15 historische Screenshots](records/environment/texturing-and-look-development/README.md) — Painter-Collage, UV-/Materialprüfung, Sampler-Abwägung und UE-Lichtintegration. Das Bodenflimmern bleibt offen; spätere begrenzte Abnahmen und Stoppentscheidungen bleiben gültig.

[![LOOK13 | Gestaltungsstand des verformten Traumraums](../../records/project/2026-12-14-environment-lookdev/images/13-preview.webp)](../../records/project/2026-12-14-environment-lookdev/images/13-original.png)

Wiederverwendetes Klassenzimmerbild vom 26. November: visueller Stand, keine Laufzeitabnahme von Blueprint oder Plugin.


<a id="overview"></a>

## Überblick

Das Traumwandlungssystem wurde entwickelt, um großflächige Umgebungsübergänge während narrativer Sequenzen zu steuern.

Ziel war es, die gesamte Szene von einer normalen Umgebung in einen Traumzustand zu verwandeln und dabei alle visuellen Änderungen zu synchronisieren.

Das System steuert:

* Materialübergänge
* Lichtübergänge
* Sequencer-Ereignisse
* Umgebungseffekte
* Handlungsfortschritt

über eine zentralisierte Manager-Architektur.

<a href="https://github.com/user-attachments/assets/0be5eef6-9744-44ad-bed0-6d2f0fd630f6"><img width="960" alt="屏幕截图 2026-05-31 163612" src="../../assets/previews/site/7a6816dd0a07b67c.webp" /></a>


---

<a id="word-20261214-dream"></a>

## Word-Prozessbilder: Geometrie und Bildgestaltung des Traumraums

Diese Bilder wurden am 2026-12-14 direkt aus meinem hochgeladenen Word-Dokument extrahiert und zeigen zugehörige Produktionsphasen. Das Dokument enthält keine einzelnen Bildunterschriften; die Zuordnung folgt dem sichtbaren Inhalt. Produktionsdatum und Version sind unbestätigt, daher belegen die Bilder keine bestimmte Abnahme der unten beschriebenen Versionen. Originalpixel und Dateibytes bleiben erhalten; die Lesbarkeit kleiner Schrift ist durch die eingebetteten Originale begrenzt.

[Alle 29 Bilder und Quellenverzeichnis](records/project/2026-12-14-word-process-images/README.md)

[![IMG024 | Verformungsvorschau von Tischen/Stühlen und Raum in Houdini](../../assets/previews/site/7f33685e516607c8.webp)](https://github.com/Linn-Qi/ue-devlog/blob/main/records/project/2026-12-14-word-process-images/images/img024-daf247766cf7.png?raw=true)

**IMG024｜Verformungsvorschau von Tischen/Stühlen und Raum in Houdini** · 559 × 421 px

[![IMG025 | Biegevorschau der Raumstruktur in Houdini](../../assets/previews/site/eec3d62f126c2a22.webp)](https://github.com/Linn-Qi/ue-devlog/blob/main/records/project/2026-12-14-word-process-images/images/img025-e470871bcb81.png?raw=true)

**IMG025｜Biegevorschau der Raumstruktur in Houdini** · 927 × 475 px

[![IMG026 | Bildkomposition des dekonstruierten Raums in der UE-Kamera](../../assets/previews/site/e65a79a32952fa4d.webp)](https://github.com/Linn-Qi/ue-devlog/blob/main/records/project/2026-12-14-word-process-images/images/img026-838e20c902e5.png?raw=true)

**IMG026｜Bildkomposition des dekonstruierten Raums in der UE-Kamera** · 780 × 452 px

[![IMG023 | Dekonstruierter Klassenraum bei warmem Licht](../../assets/previews/site/ea9557d0fc2ad025.webp)](https://github.com/Linn-Qi/ue-devlog/blob/main/records/project/2026-12-14-word-process-images/images/img023-08437cd11245.png?raw=true)

**IMG023｜Dekonstruierter Klassenraum bei warmem Licht** · 512 × 281 px

[![IMG027 | Schwebende Bauteile und Klassenraum bei warmem Licht](../../assets/previews/site/b895e7a1d2505c13.webp)](https://github.com/Linn-Qi/ue-devlog/blob/main/records/project/2026-12-14-word-process-images/images/img027-3bda865cbdc7.png?raw=true)

**IMG027｜Schwebende Bauteile und Klassenraum bei warmem Licht** · 602 × 277 px

Die Bilder zeigen Geometrie und visuelle Zustände, nicht die tatsächliche Verschaltung von BP_DreamTransformManager, SceneCue oder anderen Steuerungen.

---

<a id="design-goal"></a>

## Entwurfsziel

Die Verwandlung sollte wie ein Ereignis wirken, das die gesamte Welt betrifft, und nicht wie die Animation eines einzelnen Objekts.

Zu den Anforderungen gehörten:

* Gleichzeitige Änderungen mehrerer Materialien
* Synchronisierte Lichtänderungen
* Automatisch ausgelöste Handlungsereignisse
* Erweiterbarkeit für zusätzliche Effekte

---

<a id="dream-transformation-manager"></a>

## Manager für die Traumwandlung

<a id="solution"></a>

### Lösung

Ein eigener Blueprint-Manager wurde erstellt:

**BP_DreamTransformManager**

Dieser Blueprint dient als globale Steuerung des Verwandlungsprozesses.

Aufgaben:

* Das Traumereignis starten
* Das Timing steuern
* Materialübergänge auslösen
* Lichtübergänge auslösen
* Mit Sequencer kommunizieren
* Globale Zustandsänderungen koordinieren

<a id="result"></a>

### Ergebnis

Die gesamte Verwandlungslogik wurde zentralisiert und dadurch leichter verwaltbar.

<a href="https://github.com/user-attachments/assets/57e31d72-7a50-481d-bd85-732930c5087e"><img width="960" alt="屏幕截图 2026-06-01 102503" src="../../assets/previews/site/dab43cc1992d9a07.webp" /></a>
<a href="https://github.com/user-attachments/assets/f2102a11-ba11-420e-bdfa-72bfdfb7981e"><img width="960" alt="屏幕截图 2026-06-01 102517" src="../../assets/previews/site/80b28c0afcafe429.webp" /></a>
<a href="https://github.com/user-attachments/assets/3ef622c9-f196-47f7-a605-9bcbc936cad1"><img width="960" alt="屏幕截图 2026-06-01 102848" src="../../assets/previews/site/f55434971d725a54.webp" /></a>


---

<a id="material-transition-workflow"></a>

## Workflow für Materialübergänge

<a id="challenge"></a>

### Herausforderung

Dutzende Szenenmaterialien mussten sich gleichzeitig ändern.

Eine manuelle Verwaltung jedes einzelnen Materials wäre schwer zu warten gewesen.

<a id="solution-1"></a>

### Lösung

Ein gemeinsamer Materialworkflow wurde eingerichtet.

Die Materialien stellen Verwandlungsparameter bereit und mischen zwischen zwei visuellen Zuständen.

Der Übergang wird über einen einzigen globalen Wert gesteuert.

<a id="result-1"></a>

### Ergebnis

Ganze Umgebungen können über eine zentrale Steuerungsquelle übergehen.

<a href="https://github.com/user-attachments/assets/edc05500-d05c-48df-bd9c-34e27c3dfd60"><img width="960" alt="屏幕截图 2026-06-01 103121" src="../../assets/previews/site/7037f812e369a77a.webp" /></a>


<a href="https://github.com/user-attachments/assets/862a8458-2cec-4b42-991d-6fac0e728f61"><img width="960" alt="屏幕截图 2026-05-28 215445" src="../../assets/previews/site/170c61946cc7ae95.webp" /></a>


---

<a id="sequencer-integration"></a>

## Sequencer-Integration

<a id="goal"></a>

### Ziel

Die visuelle Verwandlung mit narrativen Ereignissen synchronisieren.

<a id="workflow"></a>

### Workflow

Sequencer wurde in das Traumsystem integriert.

Dadurch konnten:

* Videowiedergabe
* Kameraereignisse
* Lichtänderungen
* Materialübergänge

zum selben Zeitpunkt stattfinden.

<a id="result-2"></a>

### Ergebnis

Die Verwandlung wirkt wie ein einheitliches filmisches Ereignis statt wie voneinander getrennte Effekte.

<a href="https://github.com/user-attachments/assets/81b09ac9-2aa0-4cf1-856d-272db88eb4f9"><img width="960" alt="屏幕截图 2026-06-01 135239" src="../../assets/previews/site/5d016c7d4e0db990.webp" /></a>


---

<a id="editor-preview-workflow"></a>

## Vorschauworkflow im Editor

<a id="challenge-1"></a>

### Herausforderung

Zum Testen der Verwandlung musste das Level wiederholt gestartet und die Sequenz erneut abgespielt werden.

Das verlangsamte die Iteration erheblich.

<a id="solution-2"></a>

### Lösung

Eine eigene Vorschaufunktion wurde direkt in das Traumsystem eingebaut.

Mit der Vorschau-Schaltfläche lässt sich der endgültige Traumzustand sofort im Editor anzeigen.

<a id="benefits"></a>

### Vorteile

* Schnellere Iteration
* Schnellere Fehlersuche
* Einfachere künstlerische Abstimmung
* Sofortige visuelle Rückmeldung

<a id="key-takeaway"></a>

### Zentrale Erkenntnis

Vorschauwerkzeuge im Editor verbessern die Produktionseffizienz während der visuellen Entwicklung erheblich.

<a href="https://github.com/user-attachments/assets/4eaf0749-cab7-4931-ae25-82b7fd555815"><img width="960" alt="屏幕截图 2026-06-01 140213" src="../../assets/previews/site/c6c0bcf5d4d49161.webp" /></a>


---

<a id="mirror-trigger-system"></a>

## Spiegel-Triggersystem

<a id="goal-1"></a>

### Ziel

Die Interaktion mit dem Spiegel als narrativen Auslöser für den Eintritt in den Traumzustand verwenden.

<a id="workflow-1"></a>

### Workflow

Das Spiegelereignis löst Folgendes aus:

* Verzögerte Ereignisse
* Objektanimationen
* Sichtbarkeitsänderungen
* Den Manager für die Traumwandlung

Das System verkettet Blueprint-Ereignisse zu einer mehrstufigen Verwandlungssequenz.

<a id="result-3"></a>

### Ergebnis

Der Übergang in den Traum wird Teil der narrativen Erfahrung statt eines bloßen visuellen Effekts.

<a href="https://github.com/user-attachments/assets/137d6404-e614-49f6-8cdd-f0723ee383d9"><img width="960" alt="屏幕截图 2026-06-01 135516" src="../../assets/previews/site/72d5a9ca35635ab1.webp" /></a>


---

<a id="state-persistence"></a>

## Zustandserhaltung

<a id="challenge-2"></a>

### Herausforderung

Nach dem Ende der Sequenz kehrten verwandelte Objekte in ihren ursprünglichen Zustand zurück.

<a id="solution-3"></a>

### Lösung

Die Sequencer-Einstellungen wurden so geändert, dass die verwandelten Zustände nach der Wiedergabe erhalten bleiben.

Dadurch konnte die Umgebung dauerhaft im Traumzustand bleiben.

<a id="result-4"></a>

### Ergebnis

Die verwandelte Welt bleibt nach Abschluss der Sequenz bestehen.

<a href="https://github.com/user-attachments/assets/63df3911-a9c9-44fd-b3ba-f5b3eaa3365f"><img width="960" alt="屏幕截图 2026-06-01 135807" src="../../assets/previews/site/3afb2d38ecfdb7ad.webp" /></a>


---

<a id="technical-highlights"></a>

## Technische Schwerpunkte

* Globaler Blueprint-Manager
* Zentralisierte Übergangssteuerung
* Workflow mit Materialparametern
* Sequencer-Integration
* Vorschauwerkzeug im Editor
* Spiegel-Triggerereignisse
* System zur Zustandserhaltung

---

<a id="key-takeaway-1"></a>

## Zentrale Erkenntnis

Das Traumwandlungssystem entwickelte sich über einen einfachen visuellen Effekt hinaus.

Es wurde zu einem zentralen Framework, das Umgebungsübergänge, Handlungsfortschritt, Materialänderungen und filmische Ereignisse über ein einziges skalierbares System steuert.


<a id="2026-12-12-中文补充scenecue-与现有梦境蓝图的区别"></a>

## 2026-12-12 Chinesische Ergänzung: Unterschied zwischen SceneCue und den vorhandenen Traum-Blueprints

[Den vollständigen Produktions- und Plugin-Rückblick lesen](records/project/2026-12-12-classroom-dream-retrospective/README.md). Der obige Abschnitt beschreibt die bereits im Repository vorhandenen Arbeiten an Blueprint-Manager, Materialien und Sequencer. Er ist kein unmittelbarer Beleg für eine Implementierung des SceneCue-C++-Plugins oder für die Elternklasse von BP_Lighting_Dream. Der neue Rückblick dokumentiert das Timing der Cue-Kanäle, die eingeschränkten Preview-/Restore-Funktionen, das mitgelieferte SkyRig und den Vergleich mit WorldLook getrennt. Die beiden hochgeladenen Plugin-Pakete enthalten keine persönlichen uasset-/umap-Dateien. Die konkreten Blueprints, Cues und Bindungen des derzeit zufriedenstellenden Ergebnisses müssen noch separat archiviert werden.

<a id="2026-12-12-技术补记原蓝图scenecue-与凉亭-hda-分开"></a>

## 2026-12-12 Technischer Nachtrag: ursprüngliche Blueprints, SceneCue und Pavillon-HDA getrennt halten

Der vollständige Rückblick vom selben Tag enthält den Vergleich der tatsächlich hochgeladenen SceneCue-/WorldLook-Pakete sowie die Vorbereitungen zum Teilen; siehe [Einordnung und Herkunft der Plugins](records/project/2026-12-12-classroom-dream-retrospective/05-sharing-and-attribution.md). Die frühe mündliche Bezeichnung „Dream-Wetter-Blueprint“ in dieser Sitzung ersetzt nicht die konkrete Identifikation dieser Assets und führt sie auch nicht automatisch mit dem ursprünglichen `BP_DreamTransformManager` dieser Seite zusammen.

Eine weitere Aufgabe betrifft die [Paketierung der Pavillon-HDA](records/houdini/2026-12-11-pavilion-hda/README.md): Nur Quellskripte und Offline-Prüfungen sind vorbereitet; eine tatsächliche HDA und eine UE-Bake-Abnahme liegen noch nicht vor. Das Laden von SceneCue-Klassen, ein ZIP zum Teilen oder eine Präsentation in der Community belegen nicht den Abschluss dieser HDA.


<a id="photoshop-to-dream-art"></a>

## Raumplanung und nächste Verfeinerung des veränderten Klassenraums

[Photoshop-Collage, Flurwiederverwendung, Blender-Vorhang und Prüfung bei hellerem Licht](records/environment/exterior-depth-and-detail/README.md#photoshop-reuse-and-lighting)。Mein Bericht beschreibt die Wiederverwendung des früheren Dream System für normale und veränderte Ansichten; als Nächstes folgt die feine Oberflächenarbeit. Das Archiv ist nun vollständig. 211003 und 230903 zeigen am 8. Dezember den normalen und veränderten Bildzustand, keine Abnahme des gesamten Übergangs, Blueprints oder Plugins.

[![PS10 | Weitere Licht- und Farbintegration des normalen Klassenraums](../../records/project/2026-12-14-photoshop-reuse-lighting/images/10-preview.webp)](../../records/project/2026-12-14-photoshop-reuse-lighting/images/10-original.png)

**2026-12-08 211003 — Weitere Licht- und Farbintegration des normalen Klassenraums**

[![PS11 | Visueller Gesamtstand des veränderten Klassenraums](../../records/project/2026-12-14-photoshop-reuse-lighting/images/11-preview.webp)](../../records/project/2026-12-14-photoshop-reuse-lighting/images/11-original.png)

**2026-12-08 230903 — Visueller Gesamtstand des veränderten Klassenraums**
