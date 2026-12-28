<!-- language-switch:start -->
<p align="right">
  <a href="../en/Material.md"><kbd>English</kbd></a> ·
  <a href="Material.md"><kbd>Deutsch ✓</kbd></a> ·
  <a href="../../Material.md"><kbd>中文</kbd></a>
</p>
<!-- language-switch:end -->

# Texturen und Materialien | Vom Asset zur Engine

[← Portfolio](README.md) · [Hauptprojekt](projects/ein-leben-mehr/README.md)

Der Workflow umfasst Klassenzimmer und Innenraumrequisiten: Geometrie und UVs prüfen, Texturen erstellen und Materialien unter UE-Beleuchtung beurteilen. Die Softwareauswahl richtet sich nach Aufgabe und Projekterfahrung.

| Software | Aufgaben |
| --- | --- |
| Blender | Modellierung, Topologiebereinigung, UVs und einfache Animation |
| Substance 3D Painter | Oberflächendetails, Projektion, PBR-Kanäle und Texturexport |
| Unreal Engine | Materialintegration, Glas, Farbe und Reflexionen im Szenenlicht |

## Geometrie und UVs

Importierte Assets wurden auf Texturabhängigkeiten, Pivot, Polygonzahl, Materialzuweisung und UV-Verzerrung geprüft. Fenster, Waschmaschine und einzelne Requisiten wurden bei Bedarf überarbeitet oder neu aufgebaut. Vor Painter prüfte ich Texeldichte, Inselabstände und bemalbare Flächen.

## Oberflächengestaltung

Für ausgewählte Nebenobjekte kamen KI-generierte Referenztexturen, vereinfachte Geometrie, UV-Vorbereitung und Painter-Projektion zum Einsatz. Die endgültigen Oberflächen und den Maßstab stimmte ich selbst ab. Dieser Ablauf gilt für bestimmte Requisiten und nicht pauschal für alle Szenenassets.

Painter lieferte Oberflächenvariation und Kanalexport; in UE wurden Lichtwirkung, Rauheit und Reflexionen geprüft. Das Glas kombiniert Regen-/Schmutzmasken, Normalen und Rauheitsvariation. Ergänzende Innenbeleuchtung verbessert die Durchsicht.

[![Dokumentation der Glasmaterialentwicklung](../../assets/previews/site/07ea1929885f4a74.webp)](https://github.com/user-attachments/assets/f21df2e0-ae03-4afa-ad63-f6642ff3a20c)

## Fachthemen und aktueller Stand

- [Painter-Texturierung und Szenenintegration](records/environment/texturing-and-look-development/README.md)
- [Animierte UVs: Referenzabbildung und Topologiezuordnung](records/houdini/uv-and-material-workflow/README.md)
- [Codegestütztes Putzmaterial und Wiederherstellung der Speicherfähigkeit](Substance_Painter_AI_Codec.md)
- [UVs und Materialslots neuer Requisiten](records/houdini/2026-12-10-new-props-uv/README.md): Der letzte Vorschlag benötigt noch lokale und Painter-Prüfung; die Wiederherstellung alter Möbel-UVs nach Boolean-Änderungen wurde beendet.
- [Hard-Light-Mischung für die Decke](records/unreal/2026-12-11-ceiling-hardlight/README.md): dokumentierter Vorschlag, ohne Umsetzung in UE/Painter oder bestätigtes Render-Ergebnis in dieser Sitzung.

---

<a id="overview"></a>
<a id="asset-validation--reconstruction"></a>
<a id="challenge"></a>
<a id="solution"></a>
<a id="result"></a>
<a id="blender-modeling-workflow"></a>
<a id="challenge-1"></a>
<a id="workflow"></a>
<a id="key-lesson"></a>
<a id="result-1"></a>
<a id="uv-preparation"></a>
<a id="challenge-2"></a>
<a id="solution-1"></a>
<a id="result-2"></a>
<a id="key-takeaway"></a>
<a id="rapid-asset-production-workflow"></a>
<a id="goal"></a>
<a id="workflow-1"></a>
<a id="advantages"></a>
<a id="example-assets"></a>
<a id="result-3"></a>
<a id="substance-painter-workflow"></a>
<a id="challenge-3"></a>
<a id="solution-2"></a>
<a id="benefits"></a>
<a id="result-4"></a>
<a id="glass-material-development"></a>
<a id="challenge-4"></a>
<a id="solution-3"></a>
<a id="result-5"></a>
<a id="technical-highlights"></a>
<a id="software-responsibility-separation"></a>
<a id="blender"></a>
<a id="substance-painter"></a>
<a id="unreal-engine-5"></a>
<a id="key-takeaway-1"></a>
<a id="technical-takeaways"></a>
<a id="2026-12-12新增道具-uv-与天花板强光混色补记"></a>

[Ausführliche Produktionsnotizen und historische Screenshots](https://github.com/Linn-Qi/ue-devlog/blob/15c03396245ffd1eebace86025a138dc3fa625df/i18n/de/Material.md) · [Ursprüngliche Aufzeichnungen](Material_SOURCE_NOTES.md)
