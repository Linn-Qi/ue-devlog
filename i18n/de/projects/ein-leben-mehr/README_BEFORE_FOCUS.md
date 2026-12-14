<!-- language-switch:start -->
<p align="right">
  <a href="../../../en/projects/ein-leben-mehr/README.md"><kbd>English</kbd></a> ·
  <a href="README.md"><kbd>Deutsch ✓</kbd></a> ·
  <a href="../../../../projects/ein-leben-mehr/README.md"><kbd>中文</kbd></a>
</p>
<!-- language-switch:end -->

# Ein Leben Mehr

**Narrative Umgebungen, Interaktion und Technical Art · Hauptprojekt**

[← Zurück zum Portfolio](../../README.md) · [Kompetenzen](../../CAPABILITIES.md)

[![Ein Leben Mehr — Demo](../../../../records/project/2026-12-14-selected-covers/images/01-preview.webp)](../../../../records/project/2026-12-14-selected-covers/images/01-original.png)

Ich entwickle einen normalen Klassenraum und seinen veränderten Zustand in UE5 und verbinde Environment Art, Licht, Materialien, prozedurale Houdini-Assets und Blueprint-Interaktion. Zuerst die beiden Bildzustände, danach Produktion und Technik nach Interesse.

| Normaler Klassenraum | Veränderter Raum |
| --- | --- |
| [![Normaler Klassenraum](../../../../records/project/2026-12-14-selected-covers/images/03-preview.webp)](../../../../records/project/2026-12-14-selected-covers/images/03-original.png) | [![Veränderter Klassenraum](../../../../records/project/2026-12-14-selected-covers/images/02-preview.webp)](../../../../records/project/2026-12-14-selected-covers/images/02-original.png) |

### Environment-Art-Präsentation

[![Ruinenraum](../../../../records/project/2026-12-14-selected-covers/images/05-preview.webp)](../../Environment.md)

[Zur Umgebungsproduktion →](../../Environment.md)

## Mein Beitrag

Raumkomposition, Licht und Oberflächenfarbe; Assetproduktion und softwareübergreifende Integration; prozedurale Erzeugung, UV-Fehlersuche und Blueprint-Entwicklung. KI/Codex unterstützt spätere Code-/Node-Aufgaben; Ziele, gestalterisches Urteil, Prüfungen und Ablaufentscheidungen liegen bei mir.

## Ausgewählte technische Ergebnisse

### 1. Parametrisches Klassenraum-Asset-System

**Ziel** — Möbel und Raumhülle an Änderungen von Abmessungen, Stückzahlen und Raumaufteilung anpassen.

**Methode** — Tischplatten, Stützen und Raumteile trennen, Position und Höhe über Kontrollpunkte organisieren und Maße sowie Öffnungen als HDA-Parameter zugänglich machen. Die Regeln der Raumhülle für einen Flur wiederverwenden.

**Ergebnis und Prüfung** — Verstellbare Möbel und Raumhüllen wurden erstellt; Parameteroperationen mit Houdini Engine sind dokumentiert. Die Abbildung zeigt das Raum-Parameterpanel in UE.

[![Parametrisches Klassenraum-Asset-System](../../../../records/project/2026-12-14-word-process-images/images/img017-a851ea47f401.png)](../../../../records/project/2026-12-14-word-process-images/images/img017-a851ea47f401.png)

[Methode und Produktionsnachweise](../../records/houdini/modeling-and-initial-motion/README.md)

### 2. Animierte UVs: Referenzabbildung und dynamische Geometrie trennen

**Ziel** — Texturzuordnung bei Verformung erhalten und die Folgen von Topologieänderungen für vorhandene Materialien kontrollieren.

**Methode** — UVs auf einem statischen Referenzzweig abwickeln und aktuelle Positionen im animierten Zweig erhalten. Vor der UV-Übertragung die Zuordnung je Fläche und lokaler Flächenecke prüfen; Ausrichtung, Dichte und Verzerrung mit einem Schachbrettmuster kontrollieren.

**Ergebnis und Prüfung** — Eine historische Raumversion verband korrekte UVs wieder mit der Animation und exportierte 40 Frames. Eine spätere Reparatur der Lampenreferenz wurde lokal bei Frame 1 mit 0 UV-Ecken außerhalb des Bereichs ausgewertet. Eine erneute Änderung der vorgelagerten Lampenposition führte zu einem Rückfall; beliebige Topologieänderungen werden damit nicht abgedeckt.

[![Animierte UVs: Referenzabbildung und dynamische Geometrie trennen](../../../../records/project/2026-12-14-word-process-images/images/img025-e470871bcb81.png)](../../../../records/project/2026-12-14-word-process-images/images/img025-e470871bcb81.png)

[Methode und Produktionsnachweise](../../records/houdini/uv-and-material-workflow/README.md) · [Messwerte der Referenzreparatur und späterer Rückfall](../../records/houdini/2026-12-06-classroom-lights-uv/README.md)

### 3. Geometry Cache und UE-Szenenintegration

**Ziel** — Houdini-Bewegungen für Kamerainszenierung und normalen beziehungsweise veränderten Klassenraum in UE übernehmen.

**Methode** — Alembic exportieren, als Geometry Cache importieren und über Sequencer abspielen. Bildrate und Abtastbereich abstimmen und die Szene mit Licht, Materialien und Dream System zusammenführen.

**Ergebnis und Prüfung** — Engine-Import und Sequencer-Wiedergabe sind dokumentiert und wurden für den Klassenraum verwendet. Historische Stuhl- und Raum-Caches lagen bei etwa 2 GB und 4 GB und machten die Produktionskosten globaler Unterteilung und großer Caches sichtbar. Gameplay-Kollision für Cache-Animation muss separat behandelt werden.

[![Geometry Cache und UE-Szenenintegration](../../../../records/project/2026-12-14-word-process-images/images/img024-daf247766cf7.png)](../../../../records/project/2026-12-14-word-process-images/images/img024-daf247766cf7.png)

[Methode und Produktionsnachweise](../../Houdini_SOURCE_NOTES.md#word-20261214-engine)

## Produktion und technische Details

| Bereich | Detaillierte Berichte |
| --- | --- |
| Environment-Art-Prozess | [Illustrierte Prozessübersicht](../../records/project/classroom-process-guide/README.md) |
| Prozedurale Assets und UVs | [Houdini](../../Houdini.md) |
| Blueprint-Interaktion und UI | [Ursprünglicher vollständiger Entwicklungsbericht](../../UI_System.md) |
| Traumtransformation | [Dream System](../../Dream_System.md) |
| Texturen und Materialien | [Materialbericht](../../Material.md) · [Painter Python](../../Substance_Painter_AI_Codec.md) |
| Paketierung und Bereitstellung | [Vollständiger Bericht](../../Packaging.md) |
| Aktueller technischer Stand | [Ergebnisse, Fehler und offene Prüfungen](../../RECENT_WORK.md) |

Mit dem interessanten Bereich beginnen: Die Fälle enthalten Prozessbilder, Methoden und aufgetretene Probleme.

[← Zurück zum Portfolio](../../README.md)
