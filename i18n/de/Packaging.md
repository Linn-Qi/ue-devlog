<!-- language-switch:start -->
<p align="right">
  <a href="../../Packaging.md"><kbd>中文</kbd></a> ·
  <a href="../en/Packaging.md"><kbd>English</kbd></a> ·
  <a href="Packaging.md"><kbd>Deutsch ✓</kbd></a>
</p>
<!-- language-switch:end -->

<a id="packaging--delivery-pipeline"></a>

# Paketierungs- und Bereitstellungsablauf

<a id="goal"></a>

## Ziel

Das Projekt für die öffentliche Veröffentlichung vorbereiten und sicherstellen, dass externe Nutzer es herunterladen, entpacken, starten und vollständig erleben können.

<img width="2558" height="1595" alt="image" src="https://github.com/user-attachments/assets/2089cb77-5cbf-4c9e-bb65-1ea8bf2151f5" />


---

<a id="asset-cleanup"></a>

## Asset-Bereinigung

<a id="challenge"></a>

### Herausforderung

Mehrere heruntergeladene Assets führten zu instabiler Paketierung:

* Fehlerhafte Referenzen
* Fehlende Materialien
* Ungenutzte Abhängigkeiten
* Ungültige Mesh-Einstellungen

<a id="solution"></a>

### Lösung

Zur Stabilisierung des Projekts:

* Ungenutzte Assets entfernt
* Problematische heruntergeladene Inhalte ersetzt
* Wichtige Szenen-Assets neu aufgebaut
* Komplexität der Abhängigkeiten reduziert

<a id="result"></a>

### Ergebnis

* Übersichtlichere Projektstruktur
* Weniger Paketierungswarnungen
* Höhere Projektstabilität

<img width="3766" height="1297" alt="屏幕截图 2026-06-01 130634" src="https://github.com/user-attachments/assets/f4732c2a-cc58-4e9f-a400-b12ee22a1264" />


---

<a id="collision--environment-validation"></a>

## Kollisions- und Umgebungsprüfung

<a id="challenge-1"></a>

### Herausforderung

Einige importierte Objekte enthielten unerwartete Kollisionseinstellungen.

Spieler konnten an Dekorationsobjekten hängen bleiben, die das Gameplay nicht beeinflussen sollten.

<a id="solution-1"></a>

### Lösung

* Importierte Assets überprüft
* Unnötige Kollision deaktiviert
* Begehbarkeit der Szene geprüft
* Collision View zur Fehlersuche verwendet

<a id="result-1"></a>

### Ergebnis

* Zuverlässige Bewegungsführung
* Keine unbeabsichtigten Gameplay-Blockaden
* Aufgeräumtere Umgebungseinstellungen

<img width="3046" height="2005" alt="屏幕截图 2026-05-03 203755" src="https://github.com/user-attachments/assets/3a3f706d-665a-4fe3-ad83-a94f46744b90" />
<img width="2998" height="1765" alt="屏幕截图 2026-05-03 204146" src="https://github.com/user-attachments/assets/0eaaa092-7eb1-455c-a51b-0d24f555692a" />

---

<a id="naming-convention-standardization"></a>

## Vereinheitlichung der Namenskonventionen

<a id="challenge-2"></a>

### Herausforderung

Einige Assets und Ordner verwendeten uneinheitliche Namenskonventionen.

Nichtenglische Namen und unklare Ordnerstrukturen erhöhten das Paketierungsrisiko.

<a id="solution-2"></a>

### Lösung

* Asset-Namen vereinheitlicht
* Ordnerstruktur neu geordnet
* Auf englische Namenskonventionen umgestellt

<a id="result-2"></a>

### Ergebnis

* Übersichtlichere Projektorganisation
* Einfachere Fehlersuche
* Weniger Paketierungsprobleme

---

<a id="map-packaging-configuration"></a>

## Map-Konfiguration für die Paketierung

<a id="project-structure"></a>

### Projektstruktur

* Hauptmenü-Level
* Gameplay-Level

Das Menü-Level dient als Einstiegspunkt des Projekts.

Gameplay-Inhalte werden nach der Spielerinteraktion separat geladen.

<a id="configuration"></a>

### Konfiguration

* Start-Map konfiguriert
* Benötigte Maps in die Paketierungseinstellungen aufgenommen
* Level-Übergänge geprüft

<a id="result-3"></a>

### Ergebnis

Der fertige Build startet im Menü und wechselt korrekt ins Gameplay.

<img width="1356" height="283" alt="屏幕截图 2026-05-23 152107" src="https://github.com/user-attachments/assets/fe0c23ce-4759-480f-8d1c-f678be49b9e6" />
<img width="1525" height="774" alt="屏幕截图 2026-05-23 153230" src="https://github.com/user-attachments/assets/705d7655-9c52-41a2-a125-1c434549ab20" />


---

<a id="visual-studio-toolchain-debugging"></a>

## Fehlersuche in der Visual-Studio-Toolchain

<a id="challenge-3"></a>

### Herausforderung

Obwohl das Projekt auf Blueprints basierte, scheiterte die Paketierung wiederholt.

Build-Logs meldeten Kompatibilitätswarnungen zum Visual-Studio-Compiler.

Zunächst schien das Problem mit Unreal-Engine-Diensten oder der Editor-Konfiguration zusammenzuhängen.

<a id="investigation"></a>

### Untersuchung

Mehrere Versuche zur Fehlersuche umfassten:

* Änderungen an der UE-Editor-Konfiguration
* Neuinstallation von Visual Studio
* Tests verschiedener Compilerversionen
* Analyse der Build-Logs

Nach Auswertung der Paketierungslogs wurde ein Kompatibilitätsproblem der MSVC-Toolchain als tatsächliche Ursache identifiziert.

<a id="solution-3"></a>

### Lösung

Installiert wurde:

**MSVC v143 - VS2022 C++ x64/x86 Build Tools (v14.38)**

über den Visual Studio Installer.

<a id="result-4"></a>

### Ergebnis

Die Paketierung wurde erfolgreich abgeschlossen.

---

<a id="technical-highlight"></a>

## Technischer Schwerpunkt

**Auch ein Blueprint-basiertes UE-Projekt kann bei der Paketierung eine C++-Toolchain erfordern.**

Das Verständnis der Build-Umgebung ist entscheidend für eine erfolgreiche Unreal-Engine-Bereitstellung.

<img width="3753" height="876" alt="屏幕截图 2026-05-22 235754" src="https://github.com/user-attachments/assets/a50f7716-e452-42c7-869b-03995991748c" />
<img width="3794" height="885" alt="屏幕截图 2026-05-22 235807" src="https://github.com/user-attachments/assets/558b97c5-97c7-41d7-bd54-fa7014253099" />


---

<a id="package-size-optimization"></a>

## Optimierung der Paketgröße

<a id="challenge-4"></a>

### Herausforderung

Der erste Build überschritt die Upload-Grenzen.

<a id="optimization-steps"></a>

### Optimierungsschritte

* Ungenutzte Assets entfernt
* Unnötige Texturen gelöscht
* Texturauflösung auf 1024 reduziert
* Projektverzeichnisse bereinigt
* Mit 7-Zip komprimiert

<a id="result-5"></a>

### Ergebnis

**Endgültiges komprimiertes Paket: ca. 845 MB**

Erfolgreich hochgeladen.

<img width="845" height="997" alt="屏幕截图 2026-06-01 131051" src="https://github.com/user-attachments/assets/ff827f99-e5d6-4dab-a3a4-be46b2a146ca" />
<img width="822" height="1083" alt="屏幕截图 2026-06-01 131017" src="https://github.com/user-attachments/assets/2e144db4-35c8-4100-88b5-2c4b8f778344" />


---

<a id="external-validation-test"></a>

## Externer Prüfungstest

<a id="test-procedure"></a>

### Testablauf

* Paket herunterladen
* Archiv entpacken
* Spiel starten
* Menü testen
* Videowiedergabe testen
* Audio testen
* Spielablauf testen
* Abschlusssequenz testen

<a id="result-6"></a>

### Ergebnis

Aus Spielersicht funktionierten alle Systeme korrekt.

Keine:

* Fehlenden Videos
* Fehlenden Audiodaten
* Startfehler
* Paketierungsfehler

<img width="528" height="332" alt="屏幕截图 2026-06-01 131428" src="https://github.com/user-attachments/assets/dcc05f15-fcc0-4493-9702-f64a3b3f58c9" />




---

<a id="key-takeaway"></a>

## Zentrale Erkenntnis

Paketierung besteht nicht nur aus einem Exportknopf.

Eine erfolgreiche Bereitstellung erfordert:

* Asset-Verwaltung
* Kollisionsprüfung
* Namenskonventionen
* Level-Konfiguration
* Toolchain-Kompatibilität
* Größenoptimierung
* Externe Tests

Dieser Prozess vermittelte praktische Erfahrung mit dem gesamten Unreal-Engine-Bereitstellungsablauf von der Projektentwicklung bis zur öffentlichen Veröffentlichung.




<a id="2026-12-12-中文补充scenecue-插件分享包"></a>

## Nachtrag vom 2026-12-12: SceneCue-Paket zur Weitergabe

[Hinweise zur Plugin-Zuordnung, zum Kandidatenpaket und zur Weitergabe](records/project/2026-12-12-classroom-dream-retrospective/05-sharing-and-attribution.md). Diese Plugin-Weitergabe wird getrennt von der oben beschriebenen Windows-Spielpaketierung abgenommen: Das Kandidatenpaket behält Quellcode und vorhandene Editor-DLLs, entfernt Build-Caches und Debug-Symbole und wurde auf Archiv- sowie Dateiintegrität geprüft. Es wurde weder neu kompiliert noch auf einem anderen Rechner installiert. Der Autor möchte es selbst auf Google Drive hochladen; ein öffentlicher Downloadlink ist noch nicht bestätigt.

<a id="2026-12-12-技术补记凉亭-hda-是另一种交付"></a>

## Technischer Nachtrag vom 2026-12-12: Das Pavillon-HDA ist eine eigene Lieferung

Für die [HDA-Verpackung des Pavillons](records/houdini/2026-12-11-pavilion-hda/README.md) liegen derzeit Quellskripte und Offline-Prüfungen vor, aber keine Erfolgsnachweise für den nativen Asset-Export, eine neue Instanz oder UE Cook/Bake. Bake verwendet die eingebaute Funktion von Houdini Engine; ein ZIP mit Verpackungsquellcode ist kein exportiertes HDA.

Die oben dokumentierte historische Windows-Spielveröffentlichung, das SceneCue-Kandidatenpaket desselben Tages und dessen Community-Präsentation werden getrennt von diesem HDA abgenommen. Der aktuelle GitHub-Nachtrag veröffentlicht nur Dokumentation, keine Skriptquellen, Plugin-Binärdateien oder Modelldateien.

