<!-- language-switch:start -->
<p align="right">
  <a href="../../../../en/records/houdini/code-assisted-prop-production/README.md"><kbd>English</kbd></a> ·
  <a href="README.md"><kbd>Deutsch ✓</kbd></a> ·
  <a href="../../../../../records/houdini/code-assisted-prop-production/README.md"><kbd>中文</kbd></a>
</p>
<!-- language-switch:end -->

# Codegestützte prozedurale Assets: Regeln, Regler und Qualitätsprüfung

Für schnellere Requisiteniteration übersetzte ich Regale, Bücher, Wandtafeln und Vorhänge in Houdini-Nodes und Python-Erzeugungsregeln. Nach der ersten Generierung sollten Maße, Anzahl, Materialien und Bewegung weiter bearbeitbar bleiben.

[← Projektüberblick](../../../projects/ein-leben-mehr/README.md) · [Houdini](../../../Houdini.md)

[Module und Assetregeln](#pro-1) · [Regal und Bücher: identitätsbasierte Bewegung](#pro-2) · [Wandtafeln und Vorhänge: parametrisierte Änderungen](#pro-3) · [Qualitäts- und Performanceprobleme](#pro-4) · [Wiederverwendbare Methode](#pro-5)

<a id="pro-1"></a>

## Module und Assetregeln

| Modul | Inhalt |
| --- | --- |
| Geometrie | Maße, Hierarchie, Wiederholung und Anordnung |
| Semantische Gruppen | Regalkorpus, Buchumschläge/-seiten, Papier und Anbauteile |
| Oberflächen | UVs, Materialsätze und Texturmaßstab |
| Animation | Objektidentität, Startzeit, Versatz und Variation |
| Ausgabe | Vorschau, Export und UE-Integration |

Anforderungen, Struktur, Parameter, Bildbeurteilung und Änderungsabnahme lagen bei mir. Codex unterstützte Python, Node-Verbindungen und wiederkehrende Operationen.

<a id="pro-2"></a>

## Regal und Bücher: identitätsbasierte Bewegung

Das Regal bestand aus Korpus, Böden und Büchern. Alle Teile eines Buchs mussten gemeinsam bewegt werden. Die Steuerung orientierte sich deshalb an der Buchidentität statt an unabhängiger Punktzufälligkeit.

Der Prototyp leitete Zufalls-Seeds aus Objekt-IDs ab und bestimmte beteiligte Bücher, Startverzögerung und Bewegungsdistanz. `hou.frame()` lieferte die Zeit für die aktuelle Positionsberechnung. So entstanden Varianten innerhalb gemeinsamer Regeln und mit anpassbarem Timing.

Die Bindung an einen bereits animierten Elternkörper ist eine eigene Transformationsaufgabe. Spätere Arbeit nutzte dafür Dual-Stash-/Ruheposenreferenzen statt kopiertem Bewegungscode.

[![Regal und Bücher: identitätsbasierte Bewegung](../../../../../records/project/2026-12-14-art-and-code-props/images/07-preview.webp)](../../../../../records/project/2026-12-14-art-and-code-props/images/07-original.png)

<a id="pro-3"></a>

## Wandtafeln und Vorhänge: parametrisierte Änderungen

Wandtafeln wurden in Rahmen, Papier und Anbauteile mit Maßen, Anzahl, Abständen und Zufallsverteilung gegliedert. Vorhänge konzentrierten sich auf Gesamtmaße, Bindung und Falten.

Sichtbare Standardregler reduzierten wiederholte Codeänderungen. Gleichzeitig mussten Verantwortlichkeiten getrennt bleiben, damit nicht alle Einstellungen in einem schwer wartbaren Node landeten.

[![Wandtafeln und Vorhänge: parametrisierte Änderungen](../../../../../records/project/2026-12-14-art-and-code-props/images/08-preview.webp)](../../../../../records/project/2026-12-14-art-and-code-props/images/08-original.png)

<a id="pro-4"></a>

## Qualitäts- und Performanceprobleme

- **Geometrieumfang:** Unterteilung und Wiederholung vergrößerten Assets.
- **Überlagerungen:** Koplanare oder überlappende Bauteile konnten in UE flimmern.
- **Oberflächenorganisation:** Sichtbare Geometrie brauchte weiterhin brauchbare Materialslots, Texture Sets und UVs.
- **Wartung:** Langer Code ohne klare Parameter blieb aufwendig zu verstehen und zu ändern.

Ein codegenerierter Baum wurde wegen unpassender Silhouette verworfen. Maßstab wurde damit Bearbeitbarkeit, Texturierung, Ausgabe und dauerhafte Nutzung statt bloßer Generierung.

[![Qualitäts- und Performanceprobleme](../../../../../records/project/2026-12-14-art-and-code-props/images/06-preview.webp)](../../../../../records/project/2026-12-14-art-and-code-props/images/06-original.png)

<a id="pro-5"></a>

## Wiederverwendbare Methode

Geometrieregeln definieren → Objekt-/Materialgruppen festlegen → UVs vorbereiten → Regler ergänzen → softwareübergreifend prüfen. Regal-, Buch- und Tafelversuche bildeten die Grundlage späterer Assetentwicklung. Versionen, Parameter und Bilder stehen in den Produktionsnotizen.

---

<a id="read-1"></a>
<a id="read-2"></a>
<a id="read-3"></a>
<a id="read-4"></a>
<a id="layout-section-1"></a>
<a id="layout-section-2"></a>
<a id="layout-section-3"></a>
<a id="layout-section-4"></a>
<a id="layout-section-5"></a>
<a id="layout-section-6"></a>

[Vollständige Node-Notizen und Prozessbilder](SOURCE_NOTES.md)
