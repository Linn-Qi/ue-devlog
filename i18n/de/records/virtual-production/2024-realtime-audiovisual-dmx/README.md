<!-- language-switch:start -->
<p align="right">
  <a href="../../../../en/records/virtual-production/2024-realtime-audiovisual-dmx/README.md"><kbd>English</kbd></a> ·
  <a href="README.md"><kbd>Deutsch ✓</kbd></a> ·
  <a href="../../../../../records/virtual-production/2024-realtime-audiovisual-dmx/README.md"><kbd>中文</kbd></a>
</p>
<!-- language-switch:end -->

# 2024 | Audiovisueller Lichtverbund: TouchDesigner × Rhino × UE × MagicQ

> Historische Abschlussarbeit · optionale Vertiefung

[![AV12 | 2024-05-03 142213 — Goldenes Licht, Rampe und Figurensilhouette](../../../../../records/project/2026-12-14-graduation-audiovisual/images/12-preview.webp)](../../../../../records/project/2026-12-14-graduation-audiovisual/images/12-original.png)

**AV12 | 2024-05-03 142213 — Goldenes Licht, Rampe und Figurensilhouette**


[Kompetenzen](../../../CAPABILITIES.md)


**Zeitraum:** April–Mai 2024 (datierte Projektscreenshots). **Einordnung:** eigenständiges historisches Projekt für virtuelle Inszenierung und räumliche Lichtgestaltung; **nicht** das Projekt *Ein Leben Mehr* von 2026 und **keine** als KI-generiert ausgewiesene Arbeit.

**Werkzeuge:** TouchDesigner, Rhino 7, Unreal Engine, Datasmith, Unreal DMX; MagicQ laut Beschreibung der Autorin.

**Auf dieser Seite**

- [Zielsetzung](#case-section-1)
- [Produktionsablauf und Nachweise](#case-section-2)
- [Gestaltung und Technik](#case-section-3)
- [Frühere Bildgruppierung](#case-section-4)
- [Bedeutung für Technical Art](#case-section-5)
- [Noch zu verifizieren](#case-section-6)
- [Ergänzung: Architekturform, Visuals und Lichtverbund](#case-section-7)

- [Abschlussarbeit: Rückblick](#graduation-retrospective)
- [Originalbildarchiv](#original-image-archive)

<a id="case-section-1"></a>

## Zielsetzung

Entwicklung eines immersiven Licht- und Bildraums, in dem generative Partikel- und Linienformen, räumliche Geometrie, projektionsartige Bildintegration und virtuelle Bühnenbeleuchtung zusammenspielen. Bewegte Bilder und Licht werden als Teil der Architektur und der räumlichen Komposition betrachtet.

<a id="case-section-2"></a>

## Produktionsablauf und Nachweise

| Bereich | Werkzeug | Durch Screenshots bzw. Beschreibung gestützt |
| --- | --- | --- |
| Generative Visuals | TouchDesigner | Node-Netzwerke mit Noise, Threshold, Math und Point Transform; verzweigte Partikelbilder. |
| Raumgeometrie | Rhino 7 | Gebogene bandartige Formen und Datasmith-Kontext für Rhino → Unreal. |
| Virtuelle Inszenierung | Unreal Engine | Traversen, schwebende Drahtstrukturen, rote und blaue Lichtszenen, warmfarbige Bildflächen. |
| Medien | UE Media Player | MP4-/Media-Source-Vorschau sichtbar; kein Beleg für einen Live-Videostream aus TouchDesigner. |
| Virtuelles Bühnenlicht | Unreal DMX | Fixture Patch mit Universes und WashLED-/Pyro-Einträgen. |
| Lichtsteuerung | MagicQ | Von der Autorin als Teil des Workflows genannt; Protokoll, Signalrichtung und Synchronisation bislang nicht belegt. |
| Zeitsteuerung | UE Sequencer | Sequencer-Bezug sichtbar, synchroner Timecode mit MagicQ nicht bestätigt. |

```text
TouchDesigner → Visuals / Medien → Unreal Engine / Raumdarstellung
Rhino 7 ──Datasmith──────────→ Unreal Engine / Geometrie
MagicQ ⇄ [Verbindung noch offen] ⇄ UE DMX / Fixture-Konfiguration
```

Die Darstellung ist ein **Konzeptüberblick, kein geprüfter Signalplan**. Insbesondere werden weder Art-Net/sACN noch reale Lampentests, Audio-Reaktivität oder Frametiming behauptet.

<a id="case-section-3"></a>

## Gestaltung und Technik

- **Generative Bildsprache:** dichte, verzweigte Partikel- und Linienstrukturen aus TouchDesigner.
- **Räumliche Form:** Rhino-Geometrie, Traversen und schwebende Strukturen im UE-Bühnenraum.
- **Licht und Projektion:** kühle neblige, violette und warme rot-orange Zustände, Bildwirkung auf Raumoberflächen.
- **Virtuelle DMX-Konfiguration:** nachweisbare Fixture-Adressierung im UE-Editor.

<a id="case-section-4"></a>

## Frühere Bildgruppierung

1. **Hero / 2024-05-02:** großräumige bernsteinfarbene Installation mit Person als Maßstab.
2. **Kalt-/Warmzustände / 2024-04:** violette Drahtstruktur und rote Kugelform.
3. **TouchDesigner / 2024-04-04 und 04-14:** Node-Netzwerke und Partikeldarstellung.
4. **Rhino / Datasmith / 2024-04-11:** Raumgeometrie und Importkontext.
5. **UE Media / 2024-04-16:** MP4 und Media Player.
6. **UE DMX / 2024-04-25 und 04-29:** Fixture Patches und virtuelle Lichtkonfiguration.
7. **Raumprojektion / 2024-04-29:** generative Bildmotive auf Raumflächen.

Das vollständige Archiv liegt nun vor: 27 Originale mit gemeinsamen Vorschauen stehen in Abschnitt 9. Die sieben Einträge oben bewahren frühere Gruppen, keine Einzelbildanzahl. Es werden keine Ersatzbilder verwendet.

<a id="case-section-5"></a>

## Bedeutung für Technical Art

Das Projekt dokumentiert bereits 2024 die Verbindung von generativer visueller Gestaltung, räumlichem Entwurf und virtuellen Lichtsystemen. Es ist ein eigenständiger Arbeitsnachweis und eine methodische Vorstufe späterer Environment-Art-Projekte, keine identische Produktionspipeline.

<a id="case-section-6"></a>

## Noch zu verifizieren

MagicQ-Verbindung und Protokoll, Live- vs. vorgerenderte TD-Medien, Trigger/Timecode, reale vs. virtuelle Projektionsumgebung, finales Video, Leistungsmessungen und genaue Aufgabenverteilung. Diese Angaben werden bewusst nicht als geprüft ausgegeben.

<a id="author-retrospective-update"></a>

<a id="case-section-7"></a>

## Ergänzung: Architekturform, Visuals und Lichtverbund

Dieses frühe Experiment verwendete kein Houdini. Laut meinem aktuellen Rückblick verband es **Unreal Engine, TouchDesigner und MagicQ mit in Rhino gestalteten Raumformen**. Ich wollte parametrische Erzeugung in Rhino untersuchen, war damals aber noch unerfahren. Es war eine Erkundung, kein ausgereiftes Produktionswerkzeug.

Mit „Thiessen-Polygonen“ meine ich Voronoi-Formen. Die entsprechende Geometrie entstand in Rhino und wurde nach UE gebracht. Sie gehört wie die früher beschriebenen Bandstudien zur Formsuche. Die früheren sechs Bilder zeigten keine Rhino-Generierungsnodes. Das neue Bild 162832 zeigt ausdrücklich Grasshopper; Abschnitt 8 aktualisiert den Nachweis ohne eine wiederhergestellte ausführbare Definition zu behaupten.

TouchDesigner erzeugte Partikel-/Linienvisuals. Nach meiner Erinnerung brachte ich diese Inhalte nach UE und projizierte sie mit Projektionslichtern auf Raumoberflächen. Sichtbar sind warme Muster auf Wänden, Stützen und Boden sowie ähnliche Inhalte im UE Media Player. Das belegt Medienintegration und eine räumliche Projektionswirkung, aber keine bestimmte Licht-/Materialverschaltung und keinen durchgehenden Livestream. Medien, Lichtsteuerung und Geometrie bilden nicht automatisch ein permanent synchrones Gesamtsystem.

MagicQ beteiligte sich an Leuchtennummerierung und Steuerungsorganisation. **Fixture IDs und DMX-Adressen/Universes/Kanalbereiche sind miteinander verbunden, aber verschieden.** MagicQ ist mehr als ein Nummerierungswerkzeug. Im UE-Bild sind DMX Library, Fixture Patch, Local Universe, Starting Channel, washlight-Einträge und BP_WashLED-Actors erkennbar. Protokoll, Richtung, Konsoleneinstellungen und Synchronisation wurden nicht vollständig dokumentiert.

### Die sechs Bilder dieser Nachricht

| Bild | Sichtbarer Inhalt | Umfang |
| --- | --- | --- |
| 1 | Goldorange Partikel-/Linienvisual und TouchDesigner-Netzwerk | Generativer Prozess; kein Nachweis von Timing oder Audioreaktivität |
| 2 | Point Transform, Noise, Threshold, Math und weiße Punktformen | Node-/Parametererkundung; TouchDesigner 2023.11600 und Systemdatum 2024-04-04 sichtbar |
| 3 | Roter Raum, Traversen, Polygonstruktur und schwebende Drahtkugeln | Raum-/Lichtkomposition, keine Zuordnung jedes Meshes zu Rhino |
| 4 | Warmes Bild auf großer Wand, Stützen und Bodenreflexionen | Verhältnis von Medien und Architekturoberflächen |
| 5 | UE-Szene und Media Player mit goldenem Visual | Medienintegration, kein Nachweis eines TD-Livestreams |
| 6 | UE DMX Fixture Patch, Einträge und BP_WashLED | Virtuelle Leuchten-/Adressorganisation, kein realer Lampentest |

Die sieben Bildplätze im früheren Verzeichnis gruppieren ältere Materialien; sie bedeuten nicht sieben einzelne Originale in dieser Nachricht. Die sechs früheren Chatbilder sind nun archiviert: Tabellenzeilen 1–6 entsprechen AV05, AV06, AV01, AV02, AV03 und AV04.

Der Fall gehört zu meiner Forschung an **Licht- und audiovisuellen Systemverbünden**, getrennt von späteren Spielumgebungen und Houdini-Arbeiten. Er zeigt die frühe Verbindung von Architekturform, generativen Medien, Projektion und Leuchtensteuerung.


<a id="graduation-retrospective"></a>

## 8. Abschlussarbeit: frühe prozedurale Arbeit und erhaltene Nachweise

Dies war meine Hochschulabschlussarbeit, die als optionaler historischer Fall erhalten bleibt. Laut meinem Rückblick lernte und kombinierte ich Modellierung, nodebasierte Visuals, erste Blueprints, Licht und Materialien selbstständig ohne KI-Hilfe. Es ist keine frühe Version des späteren Houdini-Klassenraumprojekts.

Die wiedergefundene Aufnahme **2024-05-02 162832** zeigt ein Grasshopper-Netzwerk mit Parametern, Verbindungen und Geometrieoperationen. Mein frühes prozedurales Interesse war damit bereits praktische Rhino-/Grasshopper-Erkundung. Koordinaten, Radien, Anzahlen sowie Kurven-/Extrusions- und Pipe-Komponenten sind erkennbar. Ohne Definitionsdatei ist kein ausführbares oder wiederverwendbares Werkzeug abgenommen. Meine spätere Vorliebe für Houdinis Organisation ändert diese frühere Arbeit nicht.

**2024-05-05 094250** ist eine räumliche Weißmodell-/Polygonstudie, keine Rhino-Bearbeitungsansicht. **2024-05-03 161409** zeigt goldenes Licht, Traversen-/Drahtstrukturen und reflektierende Flächen. Weitere Bilder untersuchen Warm-Kalt-Zustände, fragmentierte oder mosaikartige Visuals, Spots, lineare Strahlen und von mir als „holografische Projektion“ bezeichnete Effekte. Dokumentiert sind virtuelle Bildexperimente, keine geprüfte physische Holografieanlage.

142006 zeigt den Event Graph von BP_MovingMirror mit einem DMX-Component-Update-Node und damit frühe Blueprint-/Leuchtenlogik. Erhalten sind außerdem ein fog-Material und ein weiterer transluzenter/emissiver Materialgraph. Das ist nicht das heutige Dream System; vollständiges Blueprint-Verhalten lässt sich aus Einzelbildern nicht rekonstruieren.

Wegen damaliger Hardwaregrenzen bewahrte ich die Wirkung hauptsächlich als Bildschirmaufnahme statt als beabsichtigtes hochwertiges Offline-Rendering. Das Originalprojekt kann ich nicht mehr finden. Die Screenshots dienen dem Rückblick, nicht Zusagen zu Wiederbetrieb, neuem Rendering oder Leistungstests. Stärkere heutige Hardware ersetzt fehlende Projektdateien und Abhängigkeiten nicht.

<a id="original-image-archive"></a>

## 9. Originalbilder und Lesegruppen

Alle 27 Originale bleiben mit gemeinsamen leichten Vorschauen erhalten; Anklicken öffnet das ursprüngliche PNG. Die Gruppierung erfolgt nach Inhalt vor späterer Auswahl. Die sechs früheren Chatbilder sind nun tatsächlichen Dateien zugeordnet, auch wenn die Namen geändert wurden.

### A. Rhino/Grasshopper, Weißmodell und erste Blueprints

[![AV09 | 2024-05-02 162832 — Parametrisches Geometrienetzwerk in Grasshopper](../../../../../records/project/2026-12-14-graduation-audiovisual/images/09-preview.webp)](../../../../../records/project/2026-12-14-graduation-audiovisual/images/09-original.png)

**AV09 | 2024-05-02 162832 — Parametrisches Geometrienetzwerk in Grasshopper**

<details>
<summary>Weitere Prozessbilder · 3</summary>

[![AV19 | 2024-05-05 094250 — 094250: räumliches Weißmodell und Polygonform](../../../../../records/project/2026-12-14-graduation-audiovisual/images/19-preview.webp)](../../../../../records/project/2026-12-14-graduation-audiovisual/images/19-original.png)

**AV19 | 2024-05-05 094250 — 094250: räumliches Weißmodell und Polygonform**

[![AV07 | 2024-05-02 140851 — Farbblock-Prüfansicht der Raumflächen](../../../../../records/project/2026-12-14-graduation-audiovisual/images/07-preview.webp)](../../../../../records/project/2026-12-14-graduation-audiovisual/images/07-original.png)

**AV07 | 2024-05-02 140851 — Farbblock-Prüfansicht der Raumflächen**

[![AV08 | 2024-05-02 142006 — BP_MovingMirror-Blueprint und DMX Component](../../../../../records/project/2026-12-14-graduation-audiovisual/images/08-preview.webp)](../../../../../records/project/2026-12-14-graduation-audiovisual/images/08-original.png)

**AV08 | 2024-05-02 142006 — BP_MovingMirror-Blueprint und DMX Component**

</details>

### B. Visuelle Erzeugung in TouchDesigner

[![AV05 | 下载 (5) — Goldoranges TouchDesigner-Visual und Netzwerk](../../../../../records/project/2026-12-14-graduation-audiovisual/images/05-preview.webp)](../../../../../records/project/2026-12-14-graduation-audiovisual/images/05-original.png)

**AV05 | 下载 (5) — Goldoranges TouchDesigner-Visual und Netzwerk**

<details>
<summary>Weitere Prozessbilder · 2</summary>

[![AV06 | 下载 — Punktform und Nodes in TouchDesigner](../../../../../records/project/2026-12-14-graduation-audiovisual/images/06-preview.webp)](../../../../../records/project/2026-12-14-graduation-audiovisual/images/06-original.png)

**AV06 | 下载 — Punktform und Nodes in TouchDesigner**

[![AV10 | 2024-05-02 163049 — Partikelvisual-Netzwerk in TouchDesigner](../../../../../records/project/2026-12-14-graduation-audiovisual/images/10-preview.webp)](../../../../../records/project/2026-12-14-graduation-audiovisual/images/10-original.png)

**AV10 | 2024-05-02 163049 — Partikelvisual-Netzwerk in TouchDesigner**

</details>

### C. Medien und räumliches Licht/Farbe

[![AV02 | 下载 (2) — Warmes generatives Visual auf Architekturflächen](../../../../../records/project/2026-12-14-graduation-audiovisual/images/02-preview.webp)](../../../../../records/project/2026-12-14-graduation-audiovisual/images/02-original.png)

**AV02 | 下载 (2) — Warmes generatives Visual auf Architekturflächen**

<details>
<summary>Weitere Prozessbilder · 6</summary>

[![AV03 | 下载 (3) — UE Media Player und räumliche Medienintegration](../../../../../records/project/2026-12-14-graduation-audiovisual/images/03-preview.webp)](../../../../../records/project/2026-12-14-graduation-audiovisual/images/03-original.png)

**AV03 | 下载 (3) — UE Media Player und räumliche Medienintegration**

[![AV11 | 2024-05-03 114918 — Warm-kalte Bildflächen und Figur als Maßstab](../../../../../records/project/2026-12-14-graduation-audiovisual/images/11-preview.webp)](../../../../../records/project/2026-12-14-graduation-audiovisual/images/11-original.png)

**AV11 | 2024-05-03 114918 — Warm-kalte Bildflächen und Figur als Maßstab**

[![AV12 | 2024-05-03 142213 — Goldenes Licht, Rampe und Figurensilhouette](../../../../../records/project/2026-12-14-graduation-audiovisual/images/12-preview.webp)](../../../../../records/project/2026-12-14-graduation-audiovisual/images/12-original.png)

**AV12 | 2024-05-03 142213 — Goldenes Licht, Rampe und Figurensilhouette**

[![AV13 | 2024-05-03 153948 — Rotwarmer Raum und Bodenbild](../../../../../records/project/2026-12-14-graduation-audiovisual/images/13-preview.webp)](../../../../../records/project/2026-12-14-graduation-audiovisual/images/13-original.png)

**AV13 | 2024-05-03 153948 — Rotwarmer Raum und Bodenbild**

[![AV14 | 2024-05-03 161409 — 161409: goldener Raum und Drahtstruktur](../../../../../records/project/2026-12-14-graduation-audiovisual/images/14-preview.webp)](../../../../../records/project/2026-12-14-graduation-audiovisual/images/14-original.png)

**AV14 | 2024-05-03 161409 — 161409: goldener Raum und Drahtstruktur**

[![AV15 | 2024-05-03 182842 — Blauviolettes fragmentiertes/mosaikartiges Raumvisual](../../../../../records/project/2026-12-14-graduation-audiovisual/images/15-preview.webp)](../../../../../records/project/2026-12-14-graduation-audiovisual/images/15-original.png)

**AV15 | 2024-05-03 182842 — Blauviolettes fragmentiertes/mosaikartiges Raumvisual**

</details>

### D. Leuchten, Strahlen und Patch

[![AV01 | 下载 (1) — Roter Raum mit schwebenden Drahtkugeln](../../../../../records/project/2026-12-14-graduation-audiovisual/images/01-preview.webp)](../../../../../records/project/2026-12-14-graduation-audiovisual/images/01-original.png)

**AV01 | 下载 (1) — Roter Raum mit schwebenden Drahtkugeln**

<details>
<summary>Weitere Prozessbilder · 6</summary>

[![AV04 | 下载 (4) — UE DMX Fixture Patch und WashLED](../../../../../records/project/2026-12-14-graduation-audiovisual/images/04-preview.webp)](../../../../../records/project/2026-12-14-graduation-audiovisual/images/04-original.png)

**AV04 | 下载 (4) — UE DMX Fixture Patch und WashLED**

[![AV16 | 2024-05-04 014026 — Gekreuzte lineare Strahlen im Raum](../../../../../records/project/2026-12-14-graduation-audiovisual/images/16-preview.webp)](../../../../../records/project/2026-12-14-graduation-audiovisual/images/16-original.png)

**AV16 | 2024-05-04 014026 — Gekreuzte lineare Strahlen im Raum**

[![AV17 | 2024-05-04 095534 — Radiale Strahlen und Raumhintergrund](../../../../../records/project/2026-12-14-graduation-audiovisual/images/17-preview.webp)](../../../../../records/project/2026-12-14-graduation-audiovisual/images/17-original.png)

**AV17 | 2024-05-04 095534 — Radiale Strahlen und Raumhintergrund**

[![AV18 | 2024-05-04 160703 — Strahlenkreuzung und reflektierende Flächen](../../../../../records/project/2026-12-14-graduation-audiovisual/images/18-preview.webp)](../../../../../records/project/2026-12-14-graduation-audiovisual/images/18-original.png)

**AV18 | 2024-05-04 160703 — Strahlenkreuzung und reflektierende Flächen**

[![AV20 | 2024-05-10 213158 — Grüner und warmweißer Linienlichtversuch](../../../../../records/project/2026-12-14-graduation-audiovisual/images/20-preview.webp)](../../../../../records/project/2026-12-14-graduation-audiovisual/images/20-original.png)

**AV20 | 2024-05-10 213158 — Grüner und warmweißer Linienlichtversuch**

[![AV26 | 2024-05-13 020232 — Cyanfarbene Spots und sichtbare Strahlen](../../../../../records/project/2026-12-14-graduation-audiovisual/images/26-preview.webp)](../../../../../records/project/2026-12-14-graduation-audiovisual/images/26-original.png)

**AV26 | 2024-05-13 020232 — Cyanfarbene Spots und sichtbare Strahlen**

</details>

### E. UE-Materialversuche

[![AV22 | 2024-05-11 113918 — fog-Materialgraph und Transluzenzeinstellungen](../../../../../records/project/2026-12-14-graduation-audiovisual/images/22-preview.webp)](../../../../../records/project/2026-12-14-graduation-audiovisual/images/22-original.png)

**AV22 | 2024-05-11 113918 — fog-Materialgraph und Transluzenzeinstellungen**

<details>
<summary>Weitere Prozessbilder · 1</summary>

[![AV24 | 2024-05-11 200004 — Transluzenter/emissiver UE-Materialversuch](../../../../../records/project/2026-12-14-graduation-audiovisual/images/24-preview.webp)](../../../../../records/project/2026-12-14-graduation-audiovisual/images/24-original.png)

**AV24 | 2024-05-11 200004 — Transluzenter/emissiver UE-Materialversuch**

</details>

### F. Aufnahme und weitere Bildzustände

[![AV21 | 2024-05-11 095442 — Farblichtzustand in einer Aufnahme-/Videooberfläche](../../../../../records/project/2026-12-14-graduation-audiovisual/images/21-preview.webp)](../../../../../records/project/2026-12-14-graduation-audiovisual/images/21-original.png)

**AV21 | 2024-05-11 095442 — Farblichtzustand in einer Aufnahme-/Videooberfläche**

<details>
<summary>Weitere Prozessbilder · 3</summary>

[![AV23 | 2024-05-11 140411 — Goldene Raumtiefe und Figur als Maßstab](../../../../../records/project/2026-12-14-graduation-audiovisual/images/23-preview.webp)](../../../../../records/project/2026-12-14-graduation-audiovisual/images/23-original.png)

**AV23 | 2024-05-11 140411 — Goldene Raumtiefe und Figur als Maßstab**

[![AV25 | 2024-05-12 233533 — Blauviolette räumliche Fragmentstudie](../../../../../records/project/2026-12-14-graduation-audiovisual/images/25-preview.webp)](../../../../../records/project/2026-12-14-graduation-audiovisual/images/25-original.png)

**AV25 | 2024-05-12 233533 — Blauviolette räumliche Fragmentstudie**

[![AV27 | 2024-05-13 101527 — Rosa Projektion, Stützen und Bodenreflexionen](../../../../../records/project/2026-12-14-graduation-audiovisual/images/27-preview.webp)](../../../../../records/project/2026-12-14-graduation-audiovisual/images/27-original.png)

**AV27 | 2024-05-13 101527 — Rosa Projektion, Stützen und Bodenreflexionen**

</details>

[Originalbildverzeichnis und Prüfsummen](../../../../../records/project/2026-12-14-graduation-audiovisual/manifest.json)
