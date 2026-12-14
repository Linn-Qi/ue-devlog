<!-- language-switch:start -->
<p align="right">
  <a href="../../../../en/records/virtual-production/2024-realtime-audiovisual-dmx/README.md"><kbd>English</kbd></a> ·
  <a href="README.md"><kbd>Deutsch ✓</kbd></a> ·
  <a href="../../../../../records/virtual-production/2024-realtime-audiovisual-dmx/README.md"><kbd>中文</kbd></a>
</p>
<!-- language-switch:end -->

# 2024 | Audiovisueller Lichtverbund: TouchDesigner × Rhino × UE × MagicQ

[Kompetenzen](../../../CAPABILITIES.md)


**Zeitraum:** April–Mai 2024 (datierte Projektscreenshots). **Einordnung:** eigenständiges historisches Projekt für virtuelle Inszenierung und räumliche Lichtgestaltung; **nicht** das Projekt *Ein Leben Mehr* von 2026 und **keine** als KI-generiert ausgewiesene Arbeit.

**Werkzeuge:** TouchDesigner, Rhino 7, Unreal Engine, Datasmith, Unreal DMX; MagicQ laut Beschreibung der Autorin.

**Auf dieser Seite**

- [Zielsetzung](#case-section-1)
- [Produktionsablauf und Nachweise](#case-section-2)
- [Gestaltung und Technik](#case-section-3)
- [Bildfolge der Originalnachweise (Upload ausstehend)](#case-section-4)
- [Bedeutung für Technical Art](#case-section-5)
- [Noch zu verifizieren](#case-section-6)
- [Ergänzung: Architekturform, Visuals und Lichtverbund](#case-section-7)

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

## Bildfolge der Originalnachweise (Upload ausstehend)

1. **Hero / 2024-05-02:** großräumige bernsteinfarbene Installation mit Person als Maßstab.
2. **Kalt-/Warmzustände / 2024-04:** violette Drahtstruktur und rote Kugelform.
3. **TouchDesigner / 2024-04-04 und 04-14:** Node-Netzwerke und Partikeldarstellung.
4. **Rhino / Datasmith / 2024-04-11:** Raumgeometrie und Importkontext.
5. **UE Media / 2024-04-16:** MP4 und Media Player.
6. **UE DMX / 2024-04-25 und 04-29:** Fixture Patches und virtuelle Lichtkonfiguration.
7. **Raumprojektion / 2024-04-29:** generative Bildmotive auf Raumflächen.

Die Originalscreenshots liegen in dieser Unterhaltung vor, wurden aber **noch nicht ins GitHub-Repository hochgeladen**. Es werden keine fremden Bilder als Ersatz verwendet.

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

Mit „Thiessen-Polygonen“ meine ich Voronoi-Formen. Die entsprechende Geometrie entstand in Rhino und wurde nach UE gebracht. Sie gehört wie die früher beschriebenen Bandstudien zur Formsuche. Die sechs Bilder dieser Nachricht zeigen keine Rhino-Generierungsnodes oder Parameter. Grasshopper, ein bestimmter Algorithmus oder eine automatisierte Geometriepipeline werden daher nicht vorausgesetzt.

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

Die sieben Bildplätze im früheren Verzeichnis gruppieren ältere Materialien; sie bedeuten nicht sieben einzelne Originale in dieser Nachricht. Die sechs Chatbilder wurden hier visuell geprüft. Für den Repository-Upload fehlen weiterhin lesbare Originaldateien. Chatdarstellungen, Platzhalter und generierte Illustrationen werden nicht als hochgeladene Originale ausgegeben.

Der Fall gehört zu meiner Forschung an **Licht- und audiovisuellen Systemverbünden**, getrennt von späteren Spielumgebungen und Houdini-Arbeiten. Er zeigt die frühe Verbindung von Architekturform, generativen Medien, Projektion und Leuchtensteuerung.
