<!-- language-switch:start -->
<p align="right">
  <a href="../../../../../i18n/en/records/environment/texturing-and-look-development/README.md"><kbd>English</kbd></a> ·
  <a href="README.md"><kbd>Deutsch ✓</kbd></a> ·
  <a href="../../../../../records/environment/texturing-and-look-development/README.md"><kbd>中文</kbd></a>
</p>
<!-- language-switch:end -->

# Texturen und Materialien: einen passenden Ablauf wählen

Mit den vollständiger werdenden Assets rückte ihr Zusammenspiel in den Vordergrund. Zuerst ordnete ich UVs, Materialzuweisung und Texturmaßstab, danach iterierte ich zwischen Painter und UE.

[← Portfolio](../../../README.md) · [Prozessübersicht](../../project/classroom-process-guide/README.md)

[Oberflächen zuerst bemalbar machen](#read-1) · [Grundlagen automatisieren, Zeit für Entscheidungen nutzen](#read-2) · [Materialien unter dem tatsächlichen UE-Licht prüfen](#read-3) · [Das Bodenflimmern ist noch offen](#read-4)

<a id="read-1"></a>

## Oberflächen zuerst bemalbar machen

Verwechselte Materialzuweisungen, winzige Inseln und verrutschte Texturen verursachten Nacharbeit. Vor der Detailbemalung prüfte ich Material, UV-Fläche, Richtung und Verzerrung. Große Wände und kleine Requisiten brauchten bewusste Maßstäbe; Atlaspackung und Texturwiederholung hatten verschiedene Aufgaben.

[![Oberflächen zuerst bemalbar machen](../../../../../records/project/2026-12-14-environment-lookdev/images/05-preview.webp)](../../../../../records/project/2026-12-14-environment-lookdev/images/05-original.png)

<a id="read-2"></a>

## Grundlagen automatisieren, Zeit für Entscheidungen nutzen

Ich testete Painter Python und Samplers Bild-zu-Material-Ablauf. Sie halfen bei Grundfarben und Wiederholungen, doch Erklärung, Import und Anpassung waren oft aufwendiger als direkte Collage. Deshalb nutzte ich vor allem Projektion, Skalierung, Ebenen und Verfeinerung in Painter und beurteilte Farben am tatsächlichen Modell.

[![Grundlagen automatisieren, Zeit für Entscheidungen nutzen](../../../../../records/project/2026-12-14-environment-lookdev/images/06-preview.webp)](../../../../../records/project/2026-12-14-environment-lookdev/images/06-original.png)

<a id="read-3"></a>

## Materialien unter dem tatsächlichen UE-Licht prüfen

UE-Master-Materialien organisierten Texturen und nötige Parameter. Gemeinsame Logik richtete Muster auf unterschiedlichen UVs nicht automatisch aus. Glas, Reflexion und Transparenz mussten ebenfalls in UE angepasst werden, statt identische Vorschauen aller Programme zu erwarten.

[![Materialien unter dem tatsächlichen UE-Licht prüfen](../../../../../records/project/2026-12-14-environment-lookdev/images/12-preview.webp)](../../../../../records/project/2026-12-14-environment-lookdev/images/12-original.png)

<a id="read-4"></a>

## Das Bodenflimmern ist noch offen

Der Boden funkelte in der Szene. Ich vermutete die grün wirkende Normal Map, fand aber keine verlässliche Ursache. Texturkanäle, Normaleneinstellungen, Rauheit und überlagerte Flächen müssen getrennt getestet werden. Das Problem bleibt offen statt als vermeintliche Reparatur weitergegeben zu werden.



---

<a id="layout-section-1"></a>
<a id="layout-section-2"></a>
<a id="layout-section-3"></a>
<a id="layout-section-4"></a>
<a id="layout-section-5"></a>
<a id="layout-section-6"></a>
<a id="layout-section-7"></a>

[Alle Prozessbilder und ursprünglichen Produktionsnotizen](SOURCE_NOTES.md)
