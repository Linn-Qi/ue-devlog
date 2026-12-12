<!-- language-switch:start -->
<p align="right">
  <a href="../../UI_System.md"><kbd>中文</kbd></a> ·
  <a href="../en/UI_System.md"><kbd>English</kbd></a> ·
  <a href="UI_System.md"><kbd>Deutsch ✓</kbd></a>
</p>
<!-- language-switch:end -->

<a id="gameplay-interaction-framework"></a>

# Framework für Spielinteraktionen

<a id="overview"></a>

## Überblick

Dieses System wurde entwickelt, um in Unreal Engine 5 ein **skalierbares Framework für Spielinteraktionen** aufzubauen.

Ziel war nicht die Erstellung isolierter Interaktionsereignisse, sondern eine wiederverwendbare Architektur für UI-Interaktionen, Objektinteraktionen, Fortschrittssysteme, Videowiedergabe und künftige Gameplay-Erweiterungen.

Das Framework verbindet:

* **Eingabeverwaltung**
* **Zustandssteuerung**
* **Blueprint-Kommunikation**
* **Verwaltung des UI-Lebenszyklus**
* **Prüfung des Interaktionsfortschritts**

zu einer einheitlichen Architektur für Spielinteraktionen.

---

<a id="system-architecture"></a>

## Systemarchitektur

<a id="core-design"></a>

### Grundlegender Entwurf

**PlayerController** ist zuständig für:

* Eingabeverarbeitung
* Verwaltung des Interaktionszustands
* Verwaltung des UI-Zustands
* Nachverfolgung des aktiven Objekts

**InteractObject** ist zuständig für:

* UI-Erstellung
* Auslösen von Animationen
* Objektspezifische Logik
* Handlungsereignisse

Diese Trennung hält die Interaktionslogik skalierbar und leicht wartbar.

---

<a id="architecture-diagram"></a>

### Architekturdiagramm

<img width="2405" height="1352" alt="屏幕截图 2026-06-01 124543" src="https://github.com/user-attachments/assets/796a0005-78a8-4d1e-882f-e0d43a3ba403" />


---

<a id="input-system"></a>

## Eingabesystem

<a id="challenge"></a>

### Herausforderung

Das standardmäßige Eingabeverhalten von Unreal Engine stand im Konflikt mit dem eigenen Interaktionsworkflow.

Benötigte Steuerung:

* **E = Interagieren**
* **ESC = UI schließen**

<a id="solution"></a>

### Lösung

Mit Enhanced Input wurde ein zentraler **Eingabeworkflow im PlayerController** implementiert.

Alle Interaktionsanfragen durchlaufen dieselbe Steuerungsschicht, bevor die Gameplay-Logik ausgeführt wird.

<a id="result"></a>

### Ergebnis

* Stabile Interaktionsverarbeitung
* Vorhersehbares Eingabeverhalten
* Einfachere Fehlersuche

<img width="2301" height="1442" alt="屏幕截图 2026-05-01 163952" src="https://github.com/user-attachments/assets/ff6e620a-b867-48e7-b7e0-8bf8543409d3" />

---

<a id="ui-lifecycle-management"></a>

## Verwaltung des UI-Lebenszyklus

<a id="problem"></a>

### Problem

Jeder Druck auf die Interaktionstaste erzeugte eine neue Widget-Instanz.

Dies führte zu:

* Doppelter UI-Erstellung
* Eingabekonflikten
* Instabilem Verhalten

<a id="solution-1"></a>

### Lösung

Ein **zustandsgesteuertes UI-Verwaltungssystem** wurde eingeführt.

Zentrale Variablen:

* **IsUIOpen**
* **CurrentUI**

Vor der Erstellung eines Widgets prüft das System den aktuellen UI-Zustand.

<a id="result-1"></a>

### Ergebnis

* Keine doppelten Widgets
* Stabiler UI-Lebenszyklus
* Konsistente Benutzererfahrung

<img width="2866" height="1646" alt="屏幕截图 2026-06-01 102423" src="https://github.com/user-attachments/assets/1fb272b9-39a1-42b0-b2d4-70a81d75b82f" />


---

<a id="interaction-state-management"></a>

## Verwaltung des Interaktionszustands

<a id="core-variables"></a>

### Zentrale Variablen

* **CurrentInteractObject**
* **CurrentUI**
* **IsUIOpen**

Jede Variable erfüllt eine eigenständige Aufgabe.

<a id="key-design-decision"></a>

### Zentrale Entwurfsentscheidung

**Interaktionszustand und UI-Zustand müssen unabhängig bleiben.**

Die Trennung dieser Aufgaben beseitigte während der Entwicklung mehrere Interaktionsfehler.

<a id="result-2"></a>

### Ergebnis

* Klarere Architektur
* Einfachere Fehlersuche
* Bessere Skalierbarkeit

<img width="2734" height="1825" alt="image" src="https://github.com/user-attachments/assets/973033d4-dce7-4f0a-9063-050bc3209f25" />


---

<a id="blueprint-interface-communication"></a>

## Kommunikation über Blueprint-Interfaces

<a id="goal"></a>

### Ziel

Die Kopplung zwischen den Systemen reduzieren.

<a id="solution-2"></a>

### Lösung

**Kommunikation über Blueprint-Interfaces** wurde implementiert.

PlayerController löst Interaktionen aus, ohne die Implementierungsdetails einzelner Objekte kennen zu müssen.

Jedes interagierbare Objekt hält denselben Kommunikationsvertrag ein und behält zugleich sein eigenes Verhalten.

<a id="benefits"></a>

### Vorteile

* Skalierbare Architektur
* Einfachere Wartung
* Schnellere Funktionserweiterung

<img width="2686" height="1630" alt="屏幕截图 2026-05-22 222645" src="https://github.com/user-attachments/assets/f16d5b3a-66ab-4e50-87b1-f5fdf6584fa4" />


---

<a id="stage-based-progression-system"></a>

## Stufenbasiertes Fortschrittssystem

<a id="goal-1"></a>

### Ziel

Die Reihenfolge der Interaktionen im Spiel steuern.

<a id="implementation"></a>

### Implementierung

Jedes interagierbare Objekt enthält:

* **RequiredStage**

PlayerController verwaltet:

* **CurrentStoryStage**

Eine Interaktion wird nur verfügbar, wenn:

**RequiredStage == CurrentStoryStage**

<a id="result-3"></a>

### Ergebnis

* Kontrollierter Fortschritt
* Geordneter Handlungsablauf
* Verhinderung vorzeitigen Zugriffs

<img width="762" height="892" alt="屏幕截图 2026-05-01 162441" src="https://github.com/user-attachments/assets/82251822-6642-4cb9-b8e9-53e90b160804" />
<img width="742" height="370" alt="屏幕截图 2026-05-01 162701" src="https://github.com/user-attachments/assets/5759caee-a882-48fb-8839-b3530a0fef39" />


---

<a id="video-ui-integration"></a>

## Integration von Video in die UI

<a id="problem-1"></a>

### Problem

Die Videowiedergabe schlug anfangs fehl.

Die Medien-Assets schienen korrekt konfiguriert zu sein, erschienen in UI-Widgets jedoch als schwarzer Bildschirm.

<a id="investigation"></a>

### Untersuchung

Getestet wurden:

* Media Player
* Media Texture
* UI-Materialien
* Media Playlist

Die Media Playlist verursachte Konflikte im Wiedergabeworkflow.

<a id="final-pipeline"></a>

### Endgültige Pipeline

**File Media Source**

↓

**Media Player**

↓

**Media Texture**

↓

**UI-Material**

↓

**Widget**

<a id="result-4"></a>

### Ergebnis

Stabile Videowiedergabe innerhalb narrativer UI-Sequenzen.

<img width="3756" height="1629" alt="屏幕截图 2026-06-01 102658" src="https://github.com/user-attachments/assets/8f50d325-370a-4ab8-b3b1-feb346a1c1f3" />


<img width="3810" height="1810" alt="屏幕截图 2026-05-23 134524" src="https://github.com/user-attachments/assets/5abbb09e-404e-4717-8140-3402719a9c97" />


---

<a id="technical-highlights"></a>

## Technische Schwerpunkte

* **Workflow mit Enhanced Input**
* **Zustandsgesteuerte Verwaltung des UI-Lebenszyklus**
* **Interaktionsframework mit PlayerController als Zentrum**
* **Kommunikation über Blueprint-Interfaces**
* **Integration der Videowiedergabe**
* **Stufenbasierte Fortschrittssteuerung**
* **Wiederverwendbare Gameplay-Architektur**
* **Strukturierter Workflow für die Fehlersuche**

---

<a id="key-takeaway"></a>

## Zentrale Erkenntnis

Die wichtigste Erkenntnis aus diesem Projekt war, isolierte Gameplay-Funktionen in ein strukturiertes System zu überführen.

Der Schwerpunkt verlagerte sich allmählich vom Beheben einzelner Fehler hin zu:

* **Architekturentwurf**
* **Zustandsverwaltung**
* **Systemkommunikation**
* **Skalierbarkeit**

Das Endergebnis ist ein wiederverwendbares Framework für Spielinteraktionen, das künftige UI-Systeme, narrative Systeme, Animationssysteme und zusätzliche Spielmechaniken unterstützen kann.

<img width="1621" height="1006" alt="屏幕截图 2026-06-01 092031" src="https://github.com/user-attachments/assets/db7b6ab3-ecd4-4b43-a42b-f787caad939e" />

