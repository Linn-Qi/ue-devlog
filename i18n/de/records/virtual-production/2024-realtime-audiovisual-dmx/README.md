# 2024 | Audiovisuelle Echtzeitinstallation, Raumprojektion und DMX-Lichtsteuerung

[中文原文](https://github.com/Linn-Qi/ue-devlog/blob/main/records/virtual-production/2024-realtime-audiovisual-dmx/README.md) · [English](https://github.com/Linn-Qi/ue-devlog/blob/main/i18n/en/records/virtual-production/2024-realtime-audiovisual-dmx/README.md)

**Zeitraum:** April–Mai 2024 (datierte Projektscreenshots). **Einordnung:** eigenständiges historisches Projekt für virtuelle Inszenierung und räumliche Lichtgestaltung; **nicht** das Projekt *Ein Leben Mehr* von 2026 und **keine** als KI-generiert ausgewiesene Arbeit.

**Werkzeuge:** TouchDesigner, Rhino 7, Unreal Engine, Datasmith, Unreal DMX; MagicQ laut Beschreibung der Autorin.

## Zielsetzung

Entwicklung eines immersiven Licht- und Bildraums, in dem generative Partikel- und Linienformen, räumliche Geometrie, projektionsartige Bildintegration und virtuelle Bühnenbeleuchtung zusammenspielen. Bewegte Bilder und Licht werden als Teil der Architektur und der räumlichen Komposition betrachtet.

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

## Gestaltung und Technik

- **Generative Bildsprache:** dichte, verzweigte Partikel- und Linienstrukturen aus TouchDesigner.
- **Räumliche Form:** Rhino-Geometrie, Traversen und schwebende Strukturen im UE-Bühnenraum.
- **Licht und Projektion:** kühle neblige, violette und warme rot-orange Zustände, Bildwirkung auf Raumoberflächen.
- **Virtuelle DMX-Konfiguration:** nachweisbare Fixture-Adressierung im UE-Editor.

## Bildfolge der Originalnachweise (Upload ausstehend)

1. **Hero / 2024-05-02:** großräumige bernsteinfarbene Installation mit Person als Maßstab.
2. **Kalt-/Warmzustände / 2024-04:** violette Drahtstruktur und rote Kugelform.
3. **TouchDesigner / 2024-04-04 und 04-14:** Node-Netzwerke und Partikeldarstellung.
4. **Rhino / Datasmith / 2024-04-11:** Raumgeometrie und Importkontext.
5. **UE Media / 2024-04-16:** MP4 und Media Player.
6. **UE DMX / 2024-04-25 und 04-29:** Fixture Patches und virtuelle Lichtkonfiguration.
7. **Raumprojektion / 2024-04-29:** generative Bildmotive auf Raumflächen.

Die Originalscreenshots liegen in dieser Unterhaltung vor, wurden aber **noch nicht ins GitHub-Repository hochgeladen**. Es werden keine fremden Bilder als Ersatz verwendet.

## Bedeutung für Technical Art

Das Projekt dokumentiert bereits 2024 die Verbindung von generativer visueller Gestaltung, räumlichem Entwurf und virtuellen Lichtsystemen. Es ist ein eigenständiger Arbeitsnachweis und eine methodische Vorstufe späterer Environment-Art-Projekte, keine identische Produktionspipeline.

## Noch zu verifizieren

MagicQ-Verbindung und Protokoll, Live- vs. vorgerenderte TD-Medien, Trigger/Timecode, reale vs. virtuelle Projektionsumgebung, finales Video, Leistungsmessungen und genaue Aufgabenverteilung. Diese Angaben werden bewusst nicht als geprüft ausgegeben.
