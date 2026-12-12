<!-- language-switch:start -->
<p align="right">
  <a href="../../../../../records/project/2026-12-12-classroom-dream-retrospective/01-scene-and-workflow.md"><kbd>中文</kbd></a> ·
  <a href="../../../../en/records/project/2026-12-12-classroom-dream-retrospective/01-scene-and-workflow.md"><kbd>English</kbd></a> ·
  <a href="01-scene-and-workflow.md"><kbd>Deutsch ✓</kbd></a>
</p>
<!-- language-switch:end -->

<a id="01场景与创作过程"></a>

# 01 | Szene und kreativer Prozess

[Zurück zur Übersicht](README.md)

<a id="1-从熟悉的教室到失去秩序的梦境"></a>

## 1. Vom vertrauten Klassenraum zum Traum ohne Ordnung

Die beiden neuesten Bilder zeigen zwei Zustände desselben Raums. Im normalen Klassenraum stehen geordnete Tische und Stühle, Fensterrahmen, Vorhänge, Tafel, Lehrerpult, Bücherregal und Alltagsgegenstände auf den Tischen. Gelbgrün vor den Fenstern und warme Innenraumfarben schaffen eine relativ ruhige Atmosphäre; alte Holzoberflächen, Metall und Schulranzen vermitteln Gebrauchsspuren.

Im Traum bleiben Stuhllehnen, Leuchtstoffröhren, Schulranzen und Bücher als Erkennungsmerkmale erhalten, schweben und kippen jedoch in einem verbogenen oder unterbrochenen Raum. Ein violettblauer Hintergrund und starkes goldenes Licht im Vordergrund erzeugen eine andere visuelle Stimmung. Die Verbindung der beiden Zustände entsteht durch die fortbestehende Identität der Gegenstände, nicht allein durch eine andere Lichtfarbe.

Diese Beschreibungen beruhen auf Bildern des Nutzers. Standbilder erlauben Aussagen zu Komposition, Objektbeziehungen und Farbe; für den Rhythmus der vollständigen räumlichen Verwandlung ist weiterhin ein Video nötig.

<!-- 图 01 与图 02：完成画面对照，见 images/README.md -->
> Noch zu ergänzen: normaler Klassenraum und Traumklassenraum nebeneinander, jeweils mit vollständiger Komposition.

<a id="2-作者与工具分别做了什么"></a>

## 2. Was Autor und Werkzeuge jeweils geleistet haben

| Bereich | Kontinuierliche Arbeit des Autors | Rolle von KI/Software |
| --- | --- | --- |
| Visuelle Richtung | Kontrast zwischen Klassenraum und Traum, Licht- und Farbgebung sowie Raumstimmung festlegen und finale Bilder auswählen | KI half bei der Diskussion von Ausdruck und Kameravorschlägen |
| Assets und Szene | Modelle auswählen und anpassen; Tische, Stühle, Bücher, Papier, Schulranzen und Umgebungsdetails anordnen | Blender/Houdini konstruierten, überarbeiteten oder generierten Geometrie; manche Objekte stammen aus externen Assets |
| Materialien und Licht | In Painter und UE tatsächlich abstimmen sowie Texturabdeckung, Farbe, Maßstab und räumliche Lesbarkeit beurteilen | KI unterstützte Skripte und Parameterorganisation; die Engine übernahm Rendering und Blueprint-Steuerung |
| Technische Probleme | Reale Projekte bereitstellen, Skripte ausführen, Screenshots und Fehler liefern sowie wirkungslose oder über den Auftrag hinausgehende Änderungen benennen | KI analysierte Archive, schrieb Patches und ordnete Belege; auch ihre Fehler mussten korrigiert werden |
| Qualität und Umfang | Erfolgreiche Ergebnisse schützen, Änderungen auf das Ziel beschränken und gescheiterte Ansätze beenden | Dokumentation und Prüfungen erleichtern die nächste Übergabe, ersetzen aber keine Beurteilung vor Ort |
| Öffentliche Darstellung | Gezeigte Ergebnisse auswählen, Referenzautoren und Community danken und Codex-Beteiligung offenlegen | KI half bei Vergleichstabellen, deutschen Texten und Hinweisen zum Teilen |

Die Arbeit des Autors lässt sich nicht auf „nur Farben angepasst“ verkürzen; ebenso wenig dürfen deshalb sämtliche technischen Details als eigenständig handgeschriebener Code des Autors dargestellt werden. Eine genaue Aufzeichnung muss Szenengestaltung, Werkzeuganforderungen, Integration und Fehlersuche, KI-Implementierung und externe Referenzen gemeinsam berücksichtigen.

<a id="3-项目工作流"></a>

## 3. Projektworkflow

```text
场景意图／参考
  → Blender／Houdini 资产与动画
  → 静止 UV、材质语义与导出准备
  → Substance 3D Painter 绘画
  → UE 导入、材质绑定、灯光与镜头
  → 正常／梦境状态和转场
  → 实机观察、修订、记录
```

Dies ist keine für jedes Asset identische Produktionslinie. Externe FBX-Dateien besitzen beispielsweise eigene UVs und Materialien; Cache-Animation, prozedural umblätternde Bücher und statische Bücherregale benötigen unterschiedliche Verfahren. Früher brauchbare Methoden zum Kopieren nach Index verlieren ihre Voraussetzung, wenn ein neuer Boolean die Topologie verändert.

In Houdini wurde außerdem die parametrische Asset-Erzeugung untersucht: von direkt erzeugten, schwer nutzbaren Modellen über wiederholte Geometrie- und UV-Korrekturen bis zu Node-Parameteroberflächen und der Übernahme nach UE. Das geprüfte Pavillonbeispiel und seine Grenzen bleiben im [KI-Workflow-Bericht](../../houdini/2026-12-06-ai-workflow/README.md) dokumentiert; es wird hier nicht nachträglich als bereits im finalen Klassenraum verwendetes Asset eingetragen.

<a id="4-为什么制作中有很多看起来只加一点的返工"></a>

## 4. Warum „nur eine kleine Ergänzung“ so viel Nacharbeit verursachte

In einer bereits texturierten Szene können zwei zusätzliche Schrauben, ein Loch oder ein ausgetauschtes Buch gleichzeitig Geometrietopologie, Gruppenreihenfolge, Materialpfade und die Zuordnung zur UV-Referenz verändern. Der Autor sieht eine lokale Detailänderung, die alte Pipeline kann jedoch von der Punkt-/Flächenreihenfolge der ganzen Kette abhängen.

Diese Entwicklung umfasste daher sowohl visuelle Iteration als auch das Erlernen von Produktionsbedingungen: Welche Parameter lassen sich am Ende ändern, welche beeinflussen eine vorgelagerte Reduktion und welche müssen vor dem Texturieren feststehen? Fehlschläge dürfen nicht als Aufbau eines bei beliebigen Änderungen stabilen prozeduralen Systems dargestellt werden.

<a id="5-展示与镜头讨论"></a>

## 5. Diskussion über Präsentation und Kameraeinstellungen

Der Nutzer schlug vor, ein YouTube-Video und die ursprünglichen Kameraaufnahmen als Hauptpräsentation zu verwenden und danach über zusätzliche Standbilder zu entscheiden. Ein diskutierter Einstellungsentwurf lautete: Schulranzen- oder Tischdetail erzeugt Vertrautheit → Totale des normalen Klassenraums → Übergang mit erhaltenen Erkennungsobjekten → Bewegung aus niedriger Kameraposition durch den Traum → Details schwebender Gegenstände.

Dies war ein Diskussionsvorschlag; es gibt keinen Beleg, dass diese fünf Einstellungen in dieser Form fertig aufgenommen wurden. Vorhandene Community-Screenshots bestätigen, dass der Autor Normal-/Traumbilder und eine etwa 10 Sekunden lange Videovorschau geteilt hat; das Video wurde in dieser Sitzung nicht Bild für Bild ausgewertet.

Bilder und Video erfüllen verschiedene Aufgaben: Standbilder zeigen Materialien, Komposition und beide Zustände deutlich; Video zeigt Verwandlung, räumliche Bewegung und Lichtabläufe. Ein Portfolio kann wenige Vergleichsbilder behalten und einen Videozugang anbieten, ohne zahlreiche ähnliche Blickwinkel hochzuladen.

<!-- 图 03：材质与物件细节；图 04：社区展示或视频缩略图 -->
> Noch zu ergänzen: Nahaufnahmen von Tischen/Stühlen und Schulranzen, öffentliche Videolinks und ein Screenshot der Community-Präsentation. Links werden nach Bestätigung durch den Autor ergänzt.

<a id="6-当前作品表达与工具表达分开"></a>

## 6. Werkpräsentation und Werkzeugpräsentation getrennt halten

Die Eigenart des Werks entsteht aus der Beziehung zwischen vertrautem Klassenraum und verzerrtem Traum sowie der konkreten Anordnung von Licht, Farbe, Raum und Gegenständen. SceneCue unterscheidet sich durch Kanal-Timing, begrenzte Vorschauwiederherstellung und ein mitgeliefertes Rig. Ersteres betrifft Bild und Erzählung, Letzteres ein Workflow-Werkzeug. Ein fertiges Bild belegt nicht die vollständige Plugin-Implementierung, und der Umfang des Codes allein bewertet nicht das Ergebnis der Szene.

Eine spätere Werkzeugdemonstration sollte unmittelbar den Zustand vor und nach Preview, die zeitlichen Abläufe verschiedener Kanalkurven sowie die tatsächlich von Restore zurückgesetzten Werte zeigen. Bei der Werkpräsentation sollten Kamera, Licht und räumliche Veränderungen die wesentliche Erklärung tragen.

<a id="本会话视觉评审与强光方案补记"></a>

## Nachtrag zur visuellen Beurteilung und zum Vorschlag für starkes Licht in dieser Sitzung

Die [Normal-/Traum-Videobeurteilung](../../unreal/2026-12-11-classroom-visual/README.md) bewahrt zwei Fassungen von Bildreferenzen und die Rückmeldung des Nutzers, „der Unterschied ist nicht deutlich“; [Hard Light an der Decke](../../unreal/2026-12-11-ceiling-hardlight/README.md) dokumentiert Formeln, Nodes und Farbraumgrenzen. Bei beiden Punkten wurde das UE-Projekt in dieser Runde nicht verändert; sie ändern auch die bisherigen Bild-/Präsentationsbelege dieser Seite nicht.

