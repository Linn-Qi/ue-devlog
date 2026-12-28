<!-- language-switch:start -->
<p align="right">
  <a href="../en/Material.md"><kbd>English</kbd></a> ·
  <a href="Material.md"><kbd>Deutsch ✓</kbd></a> ·
  <a href="../../Material.md"><kbd>中文</kbd></a>
</p>
<!-- language-switch:end -->

<a id="focal-detail-dec09-11"></a>

## Fokus-Assets, Warm-Kalt-Gestaltung und finale Bilder

[Ablauf und 22 Screenshots](records/environment/focal-detail-and-color-finishing/README.md) — Tür-/Stuhldetails nach Kamera und Licht, UE-Farbmischung, angegebene kommerzielle Erlaubnis wiederverwendeter Modelle, Buchlogik, gescheiterte UV-Änderungen, Resolve-Lächeln, rote Tasche und impressionistische Texturrichtung. Finale Bildauswahl überschreibt keine offenen technischen Probleme.


<a id="lookdev-nov23-28"></a>

## Umgebungsgestaltung im November: Texturen und Materialien

[Ablauf und 15 historische Screenshots](records/environment/texturing-and-look-development/README.md) — Painter-Collage, UV-/Materialprüfung, Sampler-Abwägung und UE-Lichtintegration. Das Bodenflimmern bleibt offen; spätere begrenzte Abnahmen und Stoppentscheidungen bleiben gültig.


<a id="overview"></a>

## **Überblick**

Dieser Abschnitt behandelt den vollständigen Asset-Produktionsworkflow des Projekts, einschließlich Modellierung, UV-Vorbereitung, Texturierung, Materialentwicklung, Optimierung und Asset-Integration.

Der Workflow beruhte auf einem einfachen Grundsatz:

**Für jede Aufgabe die passende Software verwenden.**

* **Blender** → Modellierung, UVs, Asset-Bereinigung
* **Substance Painter** → Texturierung und Materialerstellung
* **Unreal Engine 5** → Materialintegration, Beleuchtung und abschließender Szenenaufbau

---

<a id="asset-validation--reconstruction"></a>

## **Asset-Prüfung und Rekonstruktion**

<a id="challenge"></a>

### **Herausforderung**

Viele heruntergeladene Assets wirkten visuell brauchbar, enthielten jedoch erhebliche Probleme für die Produktion.

Häufige Probleme waren:

* Beschädigte Geometrie
* Fehlende Texturen
* Ungültige Drehpunkte
* Schlechte UV-Layouts
* Übermäßig hohe Polygonzahlen
* Instabile importierte Materialien

<a id="solution"></a>

### **Lösung**

Statt sich vollständig auf heruntergeladene Inhalte zu verlassen, wurden wichtige Assets in Blender manuell neu aufgebaut oder repariert.

Dieser Prozess umfasste:

* Asset-Bereinigung
* Geometriekorrektur
* UV-Rekonstruktion
* Erneute Materialzuweisung
* Optimierung

<a id="result"></a>

### **Ergebnis**

Die Projekt-Assets ließen sich leichter warten, ändern und optimieren.


<a href="https://github.com/user-attachments/assets/faba5acc-3b49-4279-bf26-27cb3c909ffc"><img width="960" alt="屏幕截图 2026-05-22 172227" src="../../assets/previews/site/7a3e684af6eec152.webp" /></a>

---

<a id="blender-modeling-workflow"></a>

## **Modellierungsworkflow in Blender**

<a id="challenge-1"></a>

### **Herausforderung**

Mehrere wichtige Umgebungs-Assets konnten nicht direkt verwendet werden und mussten rekonstruiert werden.

Beispiele waren:

* Fenster
* Waschmaschine
* Kleine Requisiten
* Innendekorationen

<a id="workflow"></a>

### **Workflow**

Blender wurde hauptsächlich für Folgendes verwendet:

* Modellierung
* Topologiebereinigung
* UV-Vorbereitung
* Polygonreduktion
* Einrichtung einfacher Animationen

<a id="key-lesson"></a>

### **Wichtige Erkenntnis**

**Eine sorgfältige Vorbereitung der Geometrie ist entscheidend.**

Schon kleine Modellierungsfehler können später bei der Texturierung und Materialentwicklung große Probleme verursachen.

<a id="result-1"></a>

### **Ergebnis**

Saubere Geometrie verbesserte die nachfolgenden Workflows erheblich.

<a href="https://github.com/user-attachments/assets/ad647c60-a1e9-44b1-9e9b-876c126f617b"><img width="960" alt="屏幕截图 2026-06-01 142555" src="../../assets/previews/site/5d6c84cf7ef5c693.webp" /></a>

---

<a id="uv-preparation"></a>

## **UV-Vorbereitung**

<a id="challenge-2"></a>

### **Herausforderung**

Viele Texturierungsprobleme gingen letztlich auf schlechte UV-Layouts zurück.

Häufige Probleme waren:

* Gestreckte Texturen
* Uneinheitliche Texeldichte
* Übergroße UV-Inseln
* Falsch ausgerichtete Projektionen

<a id="solution-1"></a>

### **Lösung**

Die UVs wurden vor der Übergabe an Substance Painter manuell angepasst.

Wichtige Gesichtspunkte:

* Einheitlicher Maßstab
* Geeignete Platzierung der UV-Inseln
* Effiziente Texturausnutzung
* Vermeidung unnötiger Streckung

<a id="result-2"></a>

### **Ergebnis**

Die Materialien wurden leichter steuerbar und die Projektionsworkflows deutlich zuverlässiger.

<a id="key-takeaway"></a>

### **Zentrale Erkenntnis**

**Eine gute Textur beginnt mit einem guten UV-Layout.**

<a href="https://github.com/user-attachments/assets/bc03238a-6f92-4205-91d9-b25b34d8adb8"><img width="925" alt="屏幕截图 2026-05-15 165902" src="../../assets/previews/site/765979d1301f4c53.webp" /></a>


---

<a id="rapid-asset-production-workflow"></a>

## **Workflow für die schnelle Asset-Produktion**

<a id="goal"></a>

### **Ziel**

Kleine Umgebungs-Assets schnell erstellen, ohne die visuelle Qualität zu beeinträchtigen.

<a id="workflow-1"></a>

### **Workflow**

1. Referenztexturen mit KI-Werkzeugen erzeugen.
2. Vereinfachte Geometrie in Blender rekonstruieren.
3. UVs vorbereiten.
4. In Substance Painter importieren.
5. Details mithilfe des Projektionsworkflows übertragen.
6. Exportieren und in Unreal Engine integrieren.

<a id="advantages"></a>

### **Vorteile**

* Schnelle Produktion
* Gute visuelle Qualität
* Geringe Asset-Komplexität
* Effizient für kleine Requisiten

<a id="example-assets"></a>

### **Beispiel-Assets**

* Waschmaschine
* Kabel
* Kleine Umgebungsrequisiten

<a id="result-3"></a>

### **Ergebnis**

Ein wiederverwendbarer Workflow zur schnellen Herstellung ergänzender Umgebungs-Assets.


<a href="https://github.com/user-attachments/assets/b92a87f9-fd31-42ed-9615-59e18103ce39"><img width="960" alt="屏幕截图 2026-05-21 105336" src="../../assets/previews/site/e2fbc9b3812c959f.webp" /></a>

---

<a id="substance-painter-workflow"></a>

## **Workflow in Substance Painter**

<a id="challenge-3"></a>

### **Herausforderung**

Direkt in Blender erstellte Materialien lieferten nach dem Import in Unreal Engine häufig uneinheitliche Ergebnisse.

<a id="solution-2"></a>

### **Lösung**

Substance Painter wurde zum hauptsächlichen Texturierungswerkzeug.

Aufgaben:

* Texturerstellung
* Ausarbeitung von Materialdetails
* Projektionsworkflow
* Oberflächenvariation
* Exportvorbereitung

<a id="benefits"></a>

### **Vorteile**

Im Vergleich zu Blender-Materialien:

* Bessere Kontrolle über Texturen
* Vorhersehbarere UE-Integration
* Klarerer Exportworkflow
* Bessere visuelle Konsistenz

<a id="result-4"></a>

### **Ergebnis**

Substance Painter wurde zum zentralen Werkzeug für die Materialproduktion innerhalb der Pipeline.

<a href="https://github.com/user-attachments/assets/71eee27f-323f-44ca-b782-924f0103c3e4"><img width="960" alt="屏幕截图 2026-05-21 140327" src="../../assets/previews/site/28d0df3ec1a3f549.webp" /></a>
---

<a id="glass-material-development"></a>

## **Entwicklung von Glasmaterialien**

<a id="challenge-4"></a>

### **Herausforderung**

Glas gehörte zu den schwierigsten Materialien des Projekts.

Zu den Problemen gehörten:

* Schwache Reflexionen
* Fehlende Regendetails
* Schlechte Sichtbarkeit in Innenräumen
* Einschränkungen der Glasdarstellung in Unreal Engine

<a id="solution-3"></a>

### **Lösung**

Eigene Glasmaterialien wurden mit folgenden Mitteln neu aufgebaut und angepasst:

* Variation der Rauheit
* Normalenüberblendung
* Regenmasken
* Schmutzmasken

Zusätzliche Innenbeleuchtung wurde eingesetzt, um die Lesbarkeit zu verbessern.

<a id="result-5"></a>

### **Ergebnis**

Das endgültige Material brachte Realismus und visuelle Klarheit in Einklang.

<a id="technical-highlights"></a>

### **Technische Schwerpunkte**

* Shader für Regenspuren
* Rauheitsgesteuerte Details
* Abstimmung der Reflexionen
* Optimierung der Lesbarkeit im Innenraum

<a href="https://github.com/user-attachments/assets/f21df2e0-ae03-4afa-ad63-f6642ff3a20c"><img width="960" alt="屏幕截图 2026-05-18 132950" src="../../assets/previews/site/07ea1929885f4a74.webp" /></a>
<a href="https://github.com/user-attachments/assets/d30734fe-99f8-4023-8671-79073e462ff6"><img width="960" alt="屏幕截图 2026-05-17 153348" src="../../assets/previews/site/58dd4b0d70336029.webp" /></a>

---

<a id="software-responsibility-separation"></a>

## **Aufgabenteilung zwischen den Programmen**

<a id="blender"></a>

### **Blender**

Verwendet für:

* Modellierung
* UVs
* Topologiebereinigung
* Einfache Animationen

<a id="substance-painter"></a>

### **Substance Painter**

Verwendet für:

* Texturierung
* Materialerstellung
* Projektionsworkflow

<a id="unreal-engine-5"></a>

### **Unreal Engine 5**

Verwendet für:

* Materialintegration
* Beleuchtung
* Blueprint-Systeme
* Sequencer
* Abschließenden Umgebungsaufbau

<a id="key-takeaway-1"></a>

### **Zentrale Erkenntnis**

**Alle Aufgaben in einem einzigen Programm erledigen zu wollen, erzeugt häufig unnötige Komplexität.**

Eine klar aufgeteilte Pipeline liefert bessere Ergebnisse und ermöglicht schnellere Iteration.


---

<a id="technical-takeaways"></a>

## **Technische Erkenntnisse**

Während der Produktion ergaben sich mehrere wichtige Erkenntnisse:

* Heruntergeladene Assets sind selten unmittelbar produktionsreif.
* Die UV-Qualität beeinflusst die Materialqualität direkt.
* Für UE-Projekte bietet Substance Painter zuverlässigere Materialworkflows als Blender.
* Die Produktion kleiner Assets profitiert stark von strukturierten Workflows.
* Glasmaterialien benötigen zusätzliche künstlerische Anpassungen, um lesbar zu bleiben.
* Eine klare Softwarepipeline verbessert Effizienz und Stabilität erheblich.

---

<a id="2026-12-12新增道具-uv-与天花板强光混色补记"></a>

## 2026-12-12: Nachtrag zu UVs neuer Requisiten und zur Hard-Light-Mischung an der Decke

Zuletzt gab es zwei unterschiedliche Ziele: die alten UVs für bestehende SP-Texturen zu erhalten und für drei neue Requisiten eigene bemalbare UVs/Texture Sets einzurichten. Die Wiederherstellung der alten Boolean-UVs von Tischen und Stühlen bestand den nativen Installationslauf dieser Runde nicht und wurde pausiert. Der Ansatz für die neuen Requisiten erlaubt ergänzendes Unwrapping, doch die neueste Version muss weiterhin lokal und in SP erneut geprüft werden; siehe [UV-Aufzeichnung zu den neuen Requisiten](records/houdini/2026-12-10-new-props-uv/README.md). Eine Neuordnung der alten Materialsätze darf nicht als abgeschlossene Reparatur dargestellt werden.

Die farbigen Wolken an der Decke sollen dem Hard-Light-Effekt in PS nahekommen. Besprochen wurden `Blend_HardLight → Lerp → Base Color`, Masken, Stärke, stabile UVs und Unterschiede der Farbverarbeitung. **Dies ist nur eine Beschreibung des Ansatzes; in dieser Runde wurden keine tatsächlichen UE-/Painter-Materialänderungen umgesetzt und keine Renderings abgenommen**; siehe [vollständige Aufzeichnung zur Hard-Light-Mischung](records/unreal/2026-12-11-ceiling-hardlight/README.md).
