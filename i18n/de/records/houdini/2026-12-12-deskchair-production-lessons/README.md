<!-- language-switch:start -->
<p align="right">
  <a href="../../../../en/records/houdini/2026-12-12-deskchair-production-lessons/README.md"><kbd>English</kbd></a> ·
  <a href="README.md"><kbd>Deutsch ✓</kbd></a> ·
  <a href="../../../../../records/houdini/2026-12-12-deskchair-production-lessons/README.md"><kbd>中文</kbd></a>
</p>
<!-- language-switch:end -->

# Tisch- und Stuhlproduktion sowie UE-Asset-Updates: Flächenausrichtung, Transform und Dateinamen

Dokumentiert: 2026-12-12  
Produktionsdatum: rückblickender Bericht; genaues Datum nicht angegeben  
Kategorie: Houdini und prozedurale Assets  
Verwandte Themen: Environment Art, Export und Asset-Aktualisierung  
Quelle: meine Schilderung in diesem Gespräch und drei Prozess-Screenshots  
Status: Produktionserfahrungen dokumentiert; in dieser Runde kein neuer Modell-, Export-, Bake- oder Importtest

Beim Erstellen von Tischen und Stühlen in Houdini und ihrer Verwendung in UE begegneten mir drei Probleme, die weitere Änderungen erschwerten: Flächenausrichtung, Wartbarkeit der Transform-Kette und Dateinamen bei späteren Updates. Neben der Form musste ich berücksichtigen, wie leicht sich das Modell prüfen, bearbeiten und aktualisieren lässt.

## 1. Flächenausrichtung vor dem Export prüfen und Reverse gezielt einsetzen

Bei der Stuhlproduktion erschienen einige gekrümmte Flächen und Zwischenflächen nach dem Import in UE umgedreht. Die Fehlersuche kostete viel Zeit.

Mein praktischer Ansatz war, zu Houdini zurückzukehren, die Ausrichtung vor der Ausgabe zu prüfen und **Reverse** auf die tatsächlich betroffenen Bereiche anzuwenden. Anschließend prüfte ich die Darstellung erneut in UE. Verwendet der Ablauf gepackte Geometrie, sollte die Ausrichtung im geeigneten Geometrieschritt korrigiert werden.

Die Aufgaben unterscheiden sich: **Pack packt Geometrie; Reverse ändert die Eckpunktreihenfolge beziehungsweise Ausrichtung von Polygonflächen.** Die Flächen müssen im gewählten Arbeitsschritt zugänglich sein. Eine Operation nur am äußeren gepackten Primitive dreht nicht zwangsläufig das interne Mesh um. Normalen anhand der resultierenden Geometrie kontrollieren und bei Bedarf neu berechnen.

Die Erkenntnis lautet: **Ausrichtungsprobleme möglichst vor der Ausgabe am Quellmodell behandeln und in UE überprüfen.** Für die Diagnose sind weiterhin Eckpunktreihenfolge, Normalen und Transformationen relevant; nicht jede importierte gekrümmte Fläche braucht Reverse. Hier wird mein verwendeter Ansatz festgehalten, ohne die Ursache in dieser Runde unabhängig nachzustellen.

[![Tisch- und Stuhlgenerierung mit Node-Netzwerk in Houdini](../../../../../assets/previews/site/372fb03a6dae0700.webp)](https://github.com/Linn-Qi/ue-devlog/blob/main/records/houdini/2026-12-12-deskchair-production-lessons/images/01-houdini-deskchair.png?raw=true)

**Abbildung 01 | Tisch- und Stuhlgenerierung mit Node-Netzwerk in Houdini.** Zeigt Prototypen, Kopieranordnung und Node-Struktur als Kontext der Modellierungsphase. Die konkrete Reverse-Verbindung und ein Vorher-Nachher-Vergleich können später ergänzt werden.

## 2. Redundante, verstreute Transform-Nodes reduzieren und das Quellmodell bearbeitbar halten

Die Modelle waren zwar aufgebaut, doch wiederholte Transform-Anpassungen machten ursprüngliche Maße, Positionen und Transform-Beziehungen zunehmend schwer nachvollziehbar. Bei späteren Strukturänderungen war unklar, welcher Node angepasst werden sollte; lokale Korrekturen konnten nachfolgende Ergebnisse beeinflussen.

Meine Erfahrung ist: **Wiederholte Transformationen ohne klare Aufgabe reduzieren und Prototypmodellierung von der Gesamtplatzierung trennen.** Maße und Ausrichtung möglichst am Quellmodell oder über zentrale Parameter festlegen; Platzierung und Instanzkopien anschließend in klar erkennbaren Schritten behandeln.

Jede Transformation sollte einen eindeutigen Zweck haben. Transform ist ein normales Werkzeug der prozeduralen Modellierung; weniger Nodes bedeuten nicht automatisch ein saubereres Modell. Zu vermeiden sind angesammelte Anpassungen mit überlappenden Aufgaben und schwer nachvollziehbaren Beziehungen. Vor dem Umordnen vorhandene Animationen, Ausdrücke und Pivot-Abhängigkeiten prüfen.

Der Grundsatz lautet: **Prototypstruktur und Transform-Aufgaben klar halten, damit spätere Änderungen überschaubar bleiben.**

[![Tisch- und Stuhlanordnung sowie Houdini-Asset-Parameter in UE](../../../../../assets/previews/site/8e5c168a5d463859.webp)](https://github.com/Linn-Qi/ue-devlog/blob/main/records/houdini/2026-12-12-deskchair-production-lessons/images/02-ue-deskchair-layout.png?raw=true)

**Abbildung 02 | Tisch- und Stuhlanordnung sowie Houdini-Asset-Parameter in UE.** Dokumentiert Anpassungen in der Szene und verdeutlicht die Trennung zwischen Quellmodellsteuerung und Platzierung.

## 3. Ausgabenamen stabil halten und das bestehende Asset aktualisieren

Beim erneuten Exportieren, Importieren oder Aktualisieren stellte ich fest, dass der Ausgabename stabil bleiben sollte. Verwendet der ursprüngliche Ablauf den Basisnamen **`space4`**, sollte auch die für dieses Asset bestimmte Folgeausgabe `space4` heißen, damit sie dem bestehenden Aktualisierungsweg zugeordnet bleibt.

Ziel ist, die Beziehung zwischen Quelldatei und UE-Asset zu erhalten. Ein neuer Name kann einen zusätzlichen Import erzeugen und weitere Verknüpfungsarbeit verursachen.

Neben dem Namen sind **Ausgabeort, der im UE-Asset gespeicherte Quellpfad und die Aktualisierungsmethode** zu prüfen. Dateibasierte Assets werden üblicherweise über den Reimport des bestehenden Assets aktualisiert. Bei Houdini Engine Bake sind außerdem Zielasset und Überschreibeinstellungen zu kontrollieren. Gleiche Namen allein garantieren keine automatische Ersetzung.

Die Vereinbarung lautet: **Innerhalb desselben Aktualisierungsablaufs Ausgabename, Pfad und Asset-Zuordnung stabil halten und das vorhandene Asset aktualisieren.** `space4` bleibt als mündlich genannter Basisname erhalten; Erweiterung, Ausgabe-Node und konkrete Bedienoberfläche werden ergänzt, sobald entsprechende Unterlagen vorliegen.

[![Houdini-Assets und Kameravorschau im UE-Level](../../../../../assets/previews/site/b9a8e80997de95fc.webp)](https://github.com/Linn-Qi/ue-devlog/blob/main/records/houdini/2026-12-12-deskchair-production-lessons/images/03-ue-houdini-camera-preview.png?raw=true)

**Abbildung 03 | Houdini-Assets und Kameravorschau im UE-Level.** Zeigt die Integration in die Engine, jedoch nicht den Dateinamen `space4` oder den Reimport.

## Zusammenfassung

1. Flächenausrichtung am Quellmodell prüfen, betroffene Flächen mit Reverse korrigieren und in UE überprüfen.
2. Transform-Nodes klare Aufgaben geben und redundante Anhäufungen reduzieren.
3. Bei Updates Namen, Pfade und Asset-Zuordnung erhalten; Reimport und Bake unterscheiden.

Diese Punkte sind rückblickende Produktionserfahrungen. In dieser Runde wurde die Erfahrung dokumentiert; die Screenshots liefern Prozesskontext. Vergleiche der Flächenausrichtung und Transform-Kette sowie die Update-Oberfläche für `space4` können später ergänzt werden.

Bildstatus: Alle drei Prozess-Screenshots sind als unveränderte PNG-Originaldateien archiviert und in die zugehörigen Abschnitte eingebunden.
