<!-- language-switch:start -->
<p align="right">
  <a href="../../../../../records/project/2026-12-12-classroom-dream-retrospective/05-sharing-and-attribution.md"><kbd>中文</kbd></a> ·
  <a href="../../../../en/records/project/2026-12-12-classroom-dream-retrospective/05-sharing-and-attribution.md"><kbd>English</kbd></a> ·
  <a href="05-sharing-and-attribution.md"><kbd>Deutsch ✓</kbd></a>
</p>
<!-- language-switch:end -->

<a id="05找回插件打包与分享到底分享哪一部分"></a>

# 05 | Plugin wiederfinden, paketieren und teilen: Welcher Teil wird tatsächlich geteilt?

[Zurück zur Übersicht](README.md)

<a id="1-最初的混淆"></a>

## 1. Die anfängliche Verwechslung

Der Autor erinnerte sich, früher über PowerShell heruntergeladen/installiert und wiederholt Fehler behoben zu haben, bis ein zufriedenstellendes Ergebnis vorlag. Diese Version wollte er wiederfinden und mit Gruppenmitgliedern teilen. Datenträger-Screenshots zeigten sowohl mehrere `BP_Lighting_Dream*.uasset`-Dateien als auch Plugin-Verzeichnisse für `SceneCue` und `WorldLook`. Dies sind unterschiedliche Dateitypen; ein einzelnes ausgewähltes Blueprint belegt noch kein vollständig gefundenes installierbares Plugin.

| Name/Datei | Bedeutung | Repräsentiert dies allein das finale Ergebnis? |
| --- | --- | --- |
| `.uplugin` | Plugin-Beschreibungsdatei | Nein, Module und zugehörige Ressourcen sind ebenfalls nötig |
| `Source/` | C++-Implementierung und Build-Beschreibungen | Beschreibt die Implementierung; auf dem Zielrechner kann Neukompilierung nötig sein |
| `Binaries/Win64` | Für einen bestimmten Engine-Build erstellte Editormodule | Ersetzt weder Quellcode noch Konfiguration und Inhalte |
| `Tools/create_scene_cue.py` | Werkzeug zum Erzeugen von Cue- und Blueprint-Assets im UE-Editor | Weder das Rendering selbst noch ein Installationspaket für das gesamte Projekt |
| `SceneCueSheet`/Cue-Asset | Daten wie Kanalendpunkte, Kurven und Dauer | Benötigt auch den zugehörigen Director, Bindungen und Ressourcen |
| `BP_Lighting_Dream` und nummerierte Versionen | Blueprint-Assets im Nutzerprojekt | Elternklassen/Abhängigkeiten wurden durch die zwei Plugin-Pakete nicht bestätigt; Herkunft nicht nach Namen bestimmen |
| Level-Actors und geänderte Parameter | Tatsächlich verwendeter Zustand | Häufig im Level oder in Assets gespeichert, nicht automatisch in C++-Quellcode zurückgeschrieben |

Python, C++, Blueprint und Parameteranpassungen können gleichzeitig existieren: C++ definiert Funktionen, Python erzeugt Assets, Blueprint macht Klassen zugänglich oder erweitert sie, und der Autor stimmt das finale Ergebnis in Instanzen/Assets ab. Ein Python-Werkzeug bedeutet nicht, dass kein C++-Plugin vorliegt; Blueprint-Anpassungen werden auch nicht automatisch in das Archiv zum Teilen zurückgeschrieben.

<a id="2-查找历史记录的过程"></a>

## 2. Suche in den historischen Aufzeichnungen

Zunächst wurden Stichwortsuchen im PowerShell-Verlauf nach SceneCue, WorldLook, create_scene_cue und BuildPlugin bereitgestellt. Die Screenshots des Nutzers zeigten tatsächlich Installations-/Build-Fragmente, darunter SceneCue source installed, Plugin-Zielverzeichnis, Sicherungsverzeichnis und BuildPlugin.

Der Ausgabeort des vollständigen Veröffentlichungspakets wurde jedoch nicht verlässlich wiedergefunden. Die fortgesetzte Verlaufssuche erforderte wiederholte Nutzeraktionen, löste aber nicht die Frage „welche Fassung jetzt teilen?“. Daher wurden anschließend die aktuell hochgeladenen Plugin-Verzeichnisse und Archive geprüft.

Das alte Verzeichnis in den Screenshots gehörte zum Projekt vom 18. November, das Plugin-Verzeichnis der aktuellen Screenshots zum späteren Projekt 11.30. Ein historisches Installationsverzeichnis ist nicht zwingend der heute einzige Nutzungsort. Ebenso wenig kann behauptet werden, sämtliche ChatGPT-Verläufe des Nutzers direkt durchsuchen zu können. Verfügbar waren die aktuell sichtbare Unterhaltung, hochgeladene Dateien, Screenshots und das verbundene Repository.

<a id="3-当前实际找到了什么"></a>

## 3. Was tatsächlich gefunden wurde

- SceneCues Beschreibungsdatei, INSTALL, README und anschließend das vollständige Archiv.
- Das vollständige WorldLook-Archiv.
- Drei SceneCue-C++-Klassen und Director-/SkyRig-Levelobjekte, die bereits im UE des Nutzers erschienen.
- Der Quellcodevergleich zeigte keine gegenseitige Laufzeitmodul-Abhängigkeit. Deshalb ist die Aussage „WorldLook muss mitinstalliert werden, damit SceneCue lädt“ nicht zulässig.
- Ob das aktuelle Level weiterhin andere Leuchten, einen alten Controller oder persönliche Blueprints nutzt, lässt sich nur über tatsächliche Level-Bindungen bestimmen. Modulunabhängigkeit bedeutet keine vollständig unabhängige Szenenoptik.

Das alte Plugin darf nicht einfach gelöscht werden, um Unabhängigkeit zu beweisen. Verweisen Level, Blueprints oder andere Assets noch darauf, fehlen Klassen oder Referenzen. In dieser Sitzung wurde gelesen und verglichen; kein Plugin des Nutzers wurde gelöscht.

<a id="4-已准备的分享整理包"></a>

## 4. Vorbereitetes bereinigtes Paket zum Teilen

Aus dem SceneCue-Archiv des Nutzers wurde ein ZIP-Kandidat erstellt. Die ursprünglichen Bytes von Plugin-Quellcode, Python, Beschreibungsdatei, Anleitungen, DLL und Modulmanifest blieben erhalten. Intermediate-Build-Caches und PDB-Debugsymbole wurden entfernt; außerhalb des Plugin-Ordners wurden chinesische Installations-/Umfangshinweise und eine Prüfliste ergänzt.

| Punkt | Ergebnis |
| --- | --- |
| Archivname | `SceneCue_UE5.6.1_Win64_review.zip` |
| Größe | 88,293 Bytes |
| Erhaltene Plugin-Dateien | 15; unveränderte Inhalte einzeln geprüft |
| Ausgeschlossene generierte/Debug-Dateien | 41; Identität des erhaltenen Quellcodes bleibt unberührt |
| ZIP CRC | Prüfung bestanden |
| Neu kompiliert? | Nein |
| Finale persönliche Cue-/Blueprint-/Level-Assets enthalten? | Nein; das Originalarchiv enthielt diese uasset-/umap-Dateien nicht |
| Installation auf fremdem Rechner geprüft? | Nein |

SHA-256 des bereinigten Pakets:

```text
9da03cd2cb2d8f3c6ff42bd87c61fec772fb66ac64ddef59db2a390ea33884da
```

Dies kennzeichnet Dateiintegrität, keine Laufzeitqualitätszertifizierung. Das Paket wurde in diesem Arbeitsbereich vorbereitet. Der GitHub-Bericht veröffentlicht nur Dokumentation, hängt es keinem Release an und lädt weder Plugin-Quellcode noch Binärdateien hoch.

<a id="5-群友安装说明应包含的内容"></a>

## 5. Was die Installationshinweise für Gruppenmitglieder enthalten sollten

1. Vorschaupaket mit Quellcode/Editormodulen für Windows und UE 5.6.1. Die vorhandene DLL hängt weiterhin von Engine-BuildId und Build-Umgebung ab; gleiche Versionsnummern garantieren keine direkte Kompatibilität.
2. Editor schließen und den vollständigen Ordner `Plugins/SceneCue/` in eine Testprojektkopie legen. `SceneCue.uplugin` muss direkt darin liegen; nicht nur Beschreibungsdatei oder DLL kopieren.
3. SceneCue und das offizielle Geometry-Cache-Plugin aktivieren. Bei fehlenden/nicht passenden Modulen für die Ziel-Engine neu kompilieren; BuildId nicht ändern, um Kompatibilität vorzutäuschen.
4. Für Python-Asset-Erzeugung werden Python Editor Script Plugin und Editor Scripting Utilities benötigt. Nach Editoranforderung neu starten und dann `Tools/create_scene_cue.py` ausführen.
5. Das Erzeugungswerkzeug erstellt fehlende `BP_SceneCueDirector`, `BP_SceneCueSkyRig` und `DA_ClassroomCue`, erhält vorhandene gleichnamige Assets und richtet kein vollständiges Klassenraum-Level automatisch ein.
6. Director im Level platzieren, Cue zuweisen und bestehende Umgebungsobjekte binden oder das optionale SkyRig verwenden. Vor Zuweisung von Motion die eigene Cache-Wiedergabe stoppen, damit nicht zwei Systeme dasselbe Objekt schreiben.
7. Nach Capture den Cue speichern, damit die Daten dauerhaft erhalten bleiben; nach dem Test gemäß Originalanleitung Restore verwenden. Standardparameter müssen abgestimmt werden; die Installation garantiert nicht das gezeigte Bild des Autors.

Dieser Installationsweg wurde aus Paketdokumentation und Quellcode abgeleitet und nicht auf einem anderen Rechner vollständig geprüft. Zusätzliche finale Presets/Demo-Assets erfordern eine gesonderte Prüfung der Ressourcenabhängigkeiten und des zulässigen Freigabeumfangs.

<a id="6-google-drive-与-github-的分工"></a>

## 6. Aufgabenverteilung zwischen Google Drive und GitHub

GitHub Releases wurden besprochen; schließlich wählte der Autor jedoch Google Drive und erklärte ausdrücklich, das Archiv selbst hochzuladen.

Manueller Freigabeweg: vorbereitetes vollständiges Archiv hochladen → Rechtsklick auf „Freigeben“ → allgemeinen Zugriff auf „Jeder, der über den Link verfügt“ setzen → Rolle „Betrachter“ wählen → Link kopieren → in einem abgemeldeten Fenster prüfen, ob die vorgesehene Datei zugänglich ist.

Es gab keinen stellvertretenden KI-Upload, keine Änderung der Drive-Berechtigungen und keine Bestätigung eines gültigen öffentlichen Downloadlinks. Daher stehen unten nur Platzhalter und nicht „bereits online“. GitHub speichert hier Entwicklungsdokumentation; Drive ist für den Plugin-Download vorgesehen. Beide Aufgaben bleiben getrennt.

> Plugin-Downloadlink: vom Autor noch zu ergänzen.
>
> YouTube-Projektvideo: vom Autor noch zu ergänzen.
>
> Ursprüngliche Kameraaufnahmen/weitere Demovideos: vom Autor noch zu ergänzen.
>
> Ursprünglicher Referenzbeitrag/Autorenlink: vom Autor anhand der tatsächlichen Quelle zu ergänzen.

<a id="7-如何说明借鉴与自己的工作"></a>

## 7. Bezug auf Vorbilder und eigene Arbeit erklären

Ein verwendbarer chinesischer Erstentwurf, hier übersetzt:

> Dieses SceneCue-Werkzeug habe ich für meine eigene Klassenraum-/Traumszene erstellt. Ich habe einen in der Community geteilten C++-Ansatz zur Licht-/Animationssteuerung studiert und als Referenz genutzt und danke für die Anregung. Darauf aufbauend habe ich mit Codex entsprechend den tatsächlichen Produktionsanforderungen unter anderem kanalweise Start-/Endwerte und Kurven, wiederherstellbare Vorschau, ein optionales Himmels-Rig und Statusrückmeldungen entwickelt und angepasst. Ich verantworte Szenengestaltung, Anforderungen und Ergebnisbeurteilung, Integration sowie Licht-/Materialabstimmung; bei der Codeimplementierung wurde KI-Unterstützung eingesetzt. Dies ist ein projektgetriebenes Vorschau-Werkzeugpaket mit verbleibenden Kompatibilitäts- und Funktionsgrenzen.

Der Referenzautor muss mit tatsächlichem Nickname und Originalbeitrag angegeben werden; KI darf ihn nicht erraten. Ob das hochgeladene WorldLook die ursprüngliche Originalfassung ist, ließ sich nicht bestätigen. Unterschiede zweier Pakete ersetzen keinen vollständigen Herkunftsnachweis der Entwicklung. Vor öffentlichem Teilen müssen die Herkunftshinweise im Paket und die Berechtigungen für enthaltene Inhalte weiterhin geprüft werden.

<a id="8-德语说明与社区帖子"></a>

## 8. Deutsche Beschreibung und Community-Beitrag

Der Nutzer hatte eine deutsche Funktionstabelle entsprechend dem [Dokument zu Quellcodeunterschieden](04-worldlook-scenecue.md) verlangt. Die Formulierungen wurden später präzisiert: Gemeinsame Funktionen sollen mit `Beide Plugins bieten diese Funktionen.` beschrieben werden; bei in SceneCue nicht implementierten Funktionen passt `Diese Funktionen sind in SceneCue nicht implementiert.`. Ausdrücke wie „beibehalten“ vermeiden, wenn sie eine unbestätigte zeilenweise Codeübernahme nahelegen.

Ein geeigneter deutscher Text für die Werkzeugvorstellung:

> SceneCue ist ein mit Codex entwickeltes Werkzeug für meinen Classroom- und Traumübergang. Es entstand nach der Beschäftigung mit einem bereits vorhandenen C++-Ansatz. Der Schwerpunkt liegt auf kanalbezogenen Zeitkurven, einer Vorschau mit Wiederherstellung der unterstützten Eigenschaften und einem optionalen SkyRig. Szenengestaltung, Integration sowie Licht- und Materialabstimmung habe ich im eigenen Projekt vorgenommen. Der Download ist als Vorschau gedacht; die Kompatibilität mit anderen Engine-Builds muss geprüft werden.

Im vom Nutzer gelieferten Screenshot des veröffentlichten Discord-Beitrags zeigt der Beitrag den Klassenraum, erwähnt Ratschläge/Modelle anderer sowie C++-Inspiration und sagt ausdrücklich, dass Codex für ein zum eigenen Environment-Art-Workflow passendes Werkzeug genutzt wurde. Dokumentiert werden Beitragsinhalt und öffentliche Erläuterung, ohne aus wenigen Emoji-Reaktionen auf das Urteil der gesamten Community zu schließen.

<!-- 图 15：已发布社区帖；图 16：未来下载页面 -->
> Noch zu ergänzen: Screenshot des Community-Beitrags; falls später eine Downloadfreigabe erfolgt, außerdem Berechtigungen und tatsächliche Dateiversion.

<a id="9-仍缺少的发布内容"></a>

## 9. Noch fehlende Veröffentlichungsinhalte

- Ursprüngliches Referenzpaket/Originalbeitrag sowie klare Herkunftsangaben.
- Elternklasse, Cue, Kurven und Level-Bindungen des tatsächlich verwendeten `BP_Lighting_Dream*`.
- Kurze Demonstration der Plugin-Bedienung statt ausschließlich fertiger Bilder als Funktionsbeleg.
- Installations- und Wiederherstellungstest auf einem weiteren Zielrechner.
- Bestätigte Download- und Projektvideolinks.

Dies sind offene Punkte zur Veröffentlichungsreife, keine abgeschlossenen Arbeiten. In dieser Sitzung werden weder weitere Installationen noch Uploads oder Plugin-Änderungen vorgenommen.

