<!-- language-switch:start -->
<p align="right">
  <a href="../../../../../records/project/2026-12-12-classroom-dream-retrospective/04-worldlook-scenecue.md"><kbd>中文</kbd></a> ·
  <a href="../../../../en/records/project/2026-12-12-classroom-dream-retrospective/04-worldlook-scenecue.md"><kbd>English</kbd></a> ·
  <a href="04-worldlook-scenecue.md"><kbd>Deutsch ✓</kbd></a>
</p>
<!-- language-switch:end -->

<a id="04worldlook-与-scenecue两份上传包的实际差异"></a>

# 04 | WorldLook und SceneCue: Tatsächliche Unterschiede zweier hochgeladener Pakete

[Zurück zur Übersicht](README.md)

<a id="1-这次到底比较了什么"></a>

## 1. Was tatsächlich verglichen wurde

Verglichen wurden die vom Autor hochgeladenen Archive `WorldLook.7z` und `SceneCue.7z`. Dazu wurden sie entpackt, C++-/Python-Code, Plugin-Beschreibungen und Anleitungen gelesen sowie Binärdateien und Modulmanifeste geprüft. In dieser Ausführungsumgebung wurde UE nicht gestartet, keines der Plugins neu kompiliert und weder der gesamte ursprüngliche Chatverlauf noch das unveränderte Veröffentlichungspaket des ursprünglichen Autors beschafft.

| Paket | Version in der Beschreibungsdatei | Tatsächlicher Inhalt |
| --- | --- | --- |
| WorldLook | `0.3-standalone-source` | C++, Python-Erzeugungswerkzeuge, Anleitungen, Win64-Editor-DLL, Build-Caches usw. |
| SceneCue | `0.1-source` | C++, Python-Erzeugungswerkzeuge, Anleitungen, Win64-Editor-DLL, Build-Caches usw. |

Die WorldLook-Installationsanleitung bezeichnet sich als standalone source preview und enthält `No LightingManager installation required`. Neben dem Quellcode liegen außerdem Sicherungen mit Kompatibilitätsänderungen. Dieses WorldLook-Paket lässt sich daher nicht unmittelbar als ursprünglich unverändertes Original der anderen Person einordnen. „Neu hinzugefügt“ bedeutet im Folgenden stets **gegenüber dieser hochgeladenen WorldLook-Version 0.3**, nicht gegenüber allen historischen Versionen oder ähnlichen Werkzeugen.

Die zweimal erhaltenen SceneCue-Archive waren bytegleich. Beide Pakete enthalten weder `.uasset` noch `.umap`; Content enthält nur Hinweise. Daraus lassen sich also weder die vollständigen Licht-Presets, mit denen der Autor aktuell zufrieden ist, noch Blueprint-Vererbung oder Level-Bindungen wiederherstellen.

<a id="2-先用一句话说明侧重点"></a>

## 2. Die Schwerpunkte in einem Satz

**WorldLook konzentriert sich eher auf das Mischen zweier vollständiger Umgebungs-Presets mit breiterer Parameterabdeckung; SceneCue eher auf kanalweise geplante Übergangsabläufe mit einer begrenzt wiederherstellbaren Vorschau und einem optionalen Licht-Rig.**

Beide koordinieren Licht/Postprocessing mit dem Fortschritt eines Geometry Cache. SceneCue enthält substanzielle strukturelle Änderungen, verzichtet aber auch auf Funktionen. Es ist weder eine umfassend erweiterte WorldLook-Version noch eine vollständige Wettersimulation.

<a id="3-三个-scenecue-类与资产的职责"></a>

## 3. Aufgaben der drei SceneCue-Klassen und Assets

| Element | Aufgabe | Was in UE tatsächlich anzusehen ist |
| --- | --- | --- |
| `SceneCueDirector` | Wiedergabe, Bindungen, Vorschauwiederherstellung, Erfassen von Endpunkten und Statusrückmeldung | Cue, Targets, Motion und Aktionsschaltflächen des Directors im Level |
| `SceneCueSheet` | Speichert das Kanal-Array sowie Start-/Endwerte, Kurven und Dauer pro Kanal | `DA_ClassroomCue` oder ein selbst angelegtes Cue-Datenasset |
| `SceneCueSkyRig` | Erstellt native UE-Komponenten für Sonne, Himmelslicht, Atmosphäre und Nebel | Komponenten und Lichteinstellungen des SkyRig |

Im Screenshot des Autors war SkyRig ausgewählt. Deshalb waren hauptsächlich Lichtfarbe, Intensität, Nebel und weitere Komponentenparameter sichtbar, was zum Eindruck „nur Farben einstellen“ passt. Dieser Screenshot belegt jedoch weder eine korrekte Director-Bindung noch die Nutzung des kanalweisen Timings. Zur Darstellung des Plugin-Kerns müssen Director und Cue zusätzlich gezeigt werden.

Ein weiterer Screenshot des Nutzers zeigt die drei C++-Klassen sowie Director/SkyRig im Level. Das belegt, dass das Plugin auf seinem Rechner geladen, die Klassen registriert und die Objekte im Level platziert wurden. Dieser Beleg ist aktueller als der alte Status in der Anleitung, bedeutet aber nicht, dass sämtliche Wiedergabe-, Wiederherstellungs-, PIE-, MRQ- und Paketierungsfunktionen bestanden haben.

<!-- 图 11：C++ 三类；图 12：Director；图 13：Cue；图 14：SkyRig -->
> Noch zu ergänzen: vier getrennte, gut lesbare Ansichten, damit ein einzelner SkyRig-Screenshot nicht für den gesamten Funktionsumfang gehalten wird.

<a id="4-完整功能对照表"></a>

## 4. Vollständiger Funktionsvergleich

| Punkt | Hochgeladenes WorldLook 0.3 | Hochgeladenes SceneCue 0.1 | Einordnung des Unterschieds |
| --- | --- | --- | --- |
| Parameterorganisation | Zwei vollständige Zustandsassets `DayPreset` und `DreamPreset` | Ein Cue mit Enabled, Start und Finish je Kanal | Neu gegliedertes Datenmodell |
| Umgebungskurven | Licht und Postprocessing teilen `LookCurve` | Jede Lane kann eigenes `Timing` wählen | Kanalweises Timing ist ein klarer Unterschied |
| Globaler Fortschritt | Fortschritt 0–1, Dauer, Vorwärts- und Rückwärtswiedergabe | Ebenfalls `Playhead` 0–1 und Dauer | Gemeinsame Grundfunktion |
| Animationskurve | Separate `CacheCurve` | Separates `MotionTiming` | In beiden vorhanden, nicht vollständig neu |
| Vorschau und Wiederherstellung | `ResetToNormal` wendet DayPreset an | Preview speichert unterstützte Eigenschaften; Restore kehrt zu Werten vor der Vorschau zurück | Neuer begrenzter Wiederherstellungsablauf |
| Sitzungsdaten | Liest aktuelle Bindungen und Presets | Kopiert Targets, Lanes und Dauer dieser Sitzung; sperrt Endpunkterfassung während der Vorschau | Geänderte Sitzungssteuerung; Kurven bleiben Referenzen |
| Szenenbindung | Stark typisierte Actor-Referenzen für Sonne, Himmelslicht, Atmosphäre, Nebel usw. | Allgemeine Actor-Bindung/Override mit Komponentensuche | Geänderte Bindungsimplementierung |
| Mitgelieferte Umgebungskomponenten | Bindet hauptsächlich vorhandene Umgebungs-Actors im Level | Optionales SkyRig erzeugt vier Arten nativer Komponenten | Neue Rig-Implementierung |
| Aktuelle Parameter speichern | SaveSceneToDayPreset/DreamPreset bereits vorhanden | CaptureStart/Finish schreibt Cue-Endpunkte | Erfassung gab es bereits, Organisation ist anders |
| Wiedergabesteuerung | Wiedergabe, Rückwärtswiedergabe, Pause, interpolierbarer Fortschritt | Ebenfalls vorhanden | Gemeinsame Funktion |
| Cache-Zuschnitt | CacheStartSeconds/EndSeconds | Entsprechender Bereichszuschnitt nicht implementiert | In SceneCue nicht beibehalten |
| Endpunktaustausch | Statische Actors können Cache-Anfangs-/Endzustände ersetzen | Dieser statische Endpunktaustausch ist nicht implementiert | Reduzierter Funktionsumfang |
| Cache-Schutz bei Vorschau | Ursprünglicher Ansatz koordiniert den Cache direkt | Prüft fehlendes Cache-Asset/eigene Wiedergabe; speichert Zeit und Tick und stellt sie wieder her | Neue Schutzlogik |
| Postprocessing-Abdeckung | Belichtung, RGBA-Sättigung, Kontrast, Gain, Bloom, Vignette | Belichtung, Bloom und W-Gesamtwert der Sättigung | Engerer Umfang bei SceneCue |
| Nebel und Atmosphäre | Mehr Parameter für volumetrischen Nebel, Rayleigh/Mie, Anisotropie usw. | Nebelmenge, Nebelfarbe, atmosphärische Mie-Konzentration | Engerer Umfang bei SceneCue |
| Sonnenlicht | Intensität, Richtung, Farbtemperatur sowie zusätzliche Streuungs-/Lichtquellenwinkelparameter | Intensität, Richtung, Farbtemperatur | Nur die von den Kanälen unterstützte Teilmenge |
| Himmelslichterfassung | Zu Beginn/Ende, optional in Laufzeitintervallen | Erfassung bei RefreshSky/Restore; mitgeliefertes Rig erfasst in Echtzeit | Anderer Ablauf, keine umfassende Erweiterung |
| Bedienungsrückmeldung | Hauptsächlich UE-Protokoll | Status, Prüfung doppelter Kanäle und Cache-Zustandsvalidierung | Eindeutig neue sichtbare Rückmeldung |
| Python-Asset-Erzeugung | Erstellt zwei Presets und BP_WorldLookDirector | Erstellt Cue, BP_SceneCueDirector und BP_SceneCueSkyRig | Beide besitzen Factory-Skripte |
| Modulabhängigkeiten | Core, CoreUObject, Engine, GeometryCache | Dieselbe grundlegende Modulkombination | Keine gegenseitige Laufzeitabhängigkeit gefunden |

<a id="5-每通道曲线实际意味着什么"></a>

## 5. Was kanalweise Kurven tatsächlich bedeuten

SceneCue besitzt nicht für jeden Kanal eine unabhängige, unverbundene Uhr. Alle Kanäle lesen denselben Playhead; jeder bildet den globalen Fortschritt mit seiner eigenen Kurve auf 0–1 ab und interpoliert dann zwischen Start und Finish.

Beispielsweise könnte sich die Sonne in der ersten Hälfte verändern, Nebel später erscheinen und die Belichtung anschließend folgen, während der Cache eine eigene Bewegungskurve hat. Dies ist nur ein von der Funktion unterstütztes Beispiel; es gibt keinen Beleg, dass der aktuelle Cue des Autors genau dieses Timing verwendet.

Der Richtungskanal verwendet Quaternioneninterpolation für Rotationen. Kurvenergebnisse werden auf 0–1 begrenzt. Die Implementierung darf daher nicht als Editor für beliebiges Überschwingen oder unbegrenzte Zeitabläufe beschrieben werden.

<a id="6-11-个通道具体控制什么"></a>

## 6. Was die 11 Kanäle konkret steuern

| Kanal | Tatsächliche Eigenschaft |
| --- | --- |
| SunEnergy | Intensität des Directional Light |
| SunAim | Sonnenrichtung Pitch/Yaw/Roll |
| SunWarmth | Farbtemperatur der Sonne und Aktivierung von UseTemperature; keine beliebige RGB Light Color |
| AmbientEnergy | Intensität des Sky Light |
| AmbientTint | Farbe des Sky Light |
| MistAmount | FogDensity des Exponential Height Fog |
| MistTint | Nebelstreufarbe |
| AirHaze | MieScatteringScale der SkyAtmosphere |
| Exposure | AutoExposureBias des eigenen CameraLook im Director |
| Bloom | BloomIntensity des CameraLook |
| Saturation | ColorSaturation.W-Gesamtwert des CameraLook |

Dieses Paket enthält weder Regen/Schnee, Wolkenassets, HDRI-Bibliothek, vollständige astronomische Tag-/Nachtberechnung, Außendemonstrationsszene noch synchronisiertes Mehrspielerwetter. Die umgangssprachliche Bezeichnung „Wettersystem“ fügt solche Funktionen nicht hinzu.

<a id="7-previewrestore-的准确范围"></a>

## 7. Genauer Umfang von Preview/Restore

Preview prüft doppelt aktivierte Kanäle, ein vorhandenes Cache-Asset und selbstständige Cache-Wiedergabe. Sind weder brauchbare Kanäle noch ein Cache vorhanden, wird ein Status ausgegeben. Nach erfolgreichem Einstieg werden lesbare ursprüngliche Kanalwerte, Bindungen und Dauer dieser Sitzung, eigene Postprocess-Einstellungen samt Aktivierungsstatus, Nutzung der Sonnenfarbtemperatur sowie Cache-Zeit und Komponenten-Tick-Zustand gespeichert.

Restore schreibt diese unterstützten Werte zurück und bereinigt den Sitzungszustand; auch EndPlay ruft die Wiederherstellung auf. Es ist **kein Rückgängig-System für das ganze Level** und erfasst weder beliebige Eigenschaften externer Actors noch sämtliche Postprocess-Volumes oder das endgültig zusammengesetzte Kamerabild. Das gespeicherte Timing ist eine Referenz auf das Kurvenasset, keine tiefe Kopie der gesamten Kurve.

CaptureStart/Finish liest unterstützte Eigenschaften der tatsächlich gebundenen Komponenten; Postprocessing wird aus dem eigenen CameraLook des Directors gelesen. Auch WorldLook liest beim Speichern der Nachbearbeitung seine eigene Postprocess-Komponente. Beide Erfassungen dürfen daher nicht pauschal als „finalen Bildeindruck mit einem Klick kopieren“ bezeichnet werden.

<a id="8-自带-rig-与已有天空系统的关系"></a>

## 8. Verhältnis zwischen mitgeliefertem Rig und vorhandenen Himmelssystemen

SkyRig erzeugt Movable-Komponenten für DirectionalLight, SkyLight, SkyAtmosphere und ExponentialHeightFog und erleichtert damit Tests in Levels ohne Umgebungskomponenten. Alternativ kann nur der Director vorhandene Actors binden.

Im Screenshot des Nutzers erscheint eine Warnung zu konkurrierenden Directional Lights; zugleich ist das Bild relativ hell. Bleibt nach dem Hinzufügen der mitgelieferten Sonne die alte Sonne bestehen, können mehrere Steuerungs-/Beleuchtungssysteme kollidieren. Ein einzelner Screenshot belegt nicht, dass sämtliche Überbelichtung allein daher kommt; Belichtung, Nebel und Bindungen müssen ebenfalls geprüft werden. Die Plugin-Installation sollte das alte System nicht direkt löschen; zuerst in einer Projektkopie klären, welches System welche Objekte steuert.

<a id="9-相似部分与来源边界"></a>

## 9. Gemeinsamkeiten und Herkunftsgrenzen

Beide verwenden Actor, Tick, von Sequencer interpolierbaren Fortschritt, UE-Kurven und Geometry Cache; beide erzeugen unbegrenzte Postprocess-Komponenten. Build.cs ist abgesehen von Modul-/Klassennamen identisch. Das ist eine übliche Konfiguration solcher UE-Module und reicht allein nicht zur Herkunftsbestimmung.

Einige Standardwerte stimmen überein: Sonnenstart 15000, Belichtung -10, Himmelslicht 1→0.45, Nebeldichte 0.0008→0.0015 und Bloom 0.25→0.4. Winkel, Farbtemperatur und Endwert der Traumsonne unterscheiden sich ebenfalls. Das spricht für fortgeführte Szenenziele und Parameterentscheidungen, nicht für „überhaupt keinen Zusammenhang“.

SceneCues INSTALL beschreibt das Paket als newly authored channel/director model, erklärt aber ausdrücklich, dass KI Code Dritter gesehen hatte, und garantiert weder Clean-Room-Entwicklung noch rechtliche Originalität. Dies ist eine Selbstaussage im Paket und ersetzt keine unabhängige Herkunftsprüfung.

Die Unterschiede der zwei Sicherungen neben WorldLooks Quellcode umfassen das Entfernen von `Engine/SkyAtmosphere.h` sowie das Ändern des Lesens von `FogInscatteringColor` auf `FogInscatteringLuminance`. Dies sind Spuren von Kompatibilitätskorrekturen, keine vollständigen Nachweise von Urheberschaft oder Versionsentwicklung.

Öffentlich angemessen ist daher: **Nach dem Studium/der Nutzung eines bestehenden Ansatzes als Referenz wurde mit Codex-Unterstützung ein Werkzeug für die eigenen Klassenraum-/Traumübergänge entwickelt und angepasst; die Änderungen gegenüber der hochgeladenen Version werden konkret aufgeführt.** Aus diesem Vergleich lassen sich weder „niemals Code wiederverwendet“, „alle Funktionen erstmals erfunden“ noch „dem anderen Werkzeug umfassend überlegen“ zusichern.

<a id="10-编译产物与时间线"></a>

## 10. Build-Artefakte und Zeitlinie

Beide Pakete enthalten gültige Windows-x64-Editor-DLLs; beide Modulmanifeste haben BuildId `43139311`. Importiert werden unter anderem UE-Module Core, CoreUObject, Engine und GeometryCache. Es wurde weder ein Import einer WorldLook-DLL durch SceneCue noch die umgekehrte Abhängigkeit gefunden.

| DLL | UTC-Zeit im COFF-Header | Falls der ursprüngliche Rechner UTC+8 verwendete |
| --- | --- | --- |
| WorldLook | 2026-11-18 10:38:40 | 18:38:40 |
| SceneCue | 2026-11-18 11:24:01 | 19:24:01 |

Der Nutzer erinnert sich, am 18. November zunächst den ursprünglichen Ansatz heruntergeladen/studiert und SceneCue danach gegen 19 Uhr fertiggestellt zu haben. Die Build-Aufzeichnungen passen ungefähr zu dieser Reihenfolge; Zeitstempel sind jedoch weder Downloadzeiten noch vollständige Entstehungsbelege. „Noch nicht kompiliert“ in der ursprünglichen Installationsanleitung ist gegenüber der vorhandenen DLL im Paket veraltet. Hier wurden die Originaldateien beibehalten und der Sachverhalt in den Hinweisen zum Teilen erläutert, statt Quellcode oder DLL stillschweigend umzuschreiben.

<a id="11-可回到上传包核对的位置"></a>

## 11. Prüfstellen in den hochgeladenen Paketen

Die folgenden Angaben sind relative Paketpfade; dieses Protokoll veröffentlicht die beiden Quellcodebestände nicht erneut:

- `WorldLook/Source/WorldLook/Public/WorldLookController.h`: zwei Presets, gemeinsame Kurven, Cache-Bereich und statische Endpunkt-Actors.
- `WorldLook/Source/WorldLook/Public/WorldLookPreset.h`: Parameterstrukturen für Umgebung und Postprocessing.
- `WorldLook/Source/WorldLook/Private/WorldLookController.cpp`: ApplyState, UpdateCache, CaptureScene.
- `SceneCue/Source/SceneCue/Public/SceneCueSheet.h`: 11 Kanäle, Lane, Timing, MotionTiming.
- `SceneCue/Source/SceneCue/Private/SceneCueDirector.cpp`: Preview, Restore, Capture, ApplyPosition, Read/Write.
- `SceneCue/Source/SceneCue/Private/SceneCueSkyRig.cpp`: Erzeugung der Rig-Komponenten.
- Python in `Tools/` beider Pakete: erzeugt Editor-Assets, erhält vorhandene gleichnamige Assets und platziert nicht direkt Level-Actors.

Der statische Vergleich ist abgeschlossen. Rechnerübergreifende Installation, PIE, MRQ, eine vollständige Wiederherstellungsdemonstration und Spielpaketierung bleiben gesonderte Prüfaufgaben.

