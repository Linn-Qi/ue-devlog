<!-- language-switch:start -->
<p align="right">
  <a href="../../RECENT_WORK.md"><kbd>中文</kbd></a> ·
  <a href="../en/RECENT_WORK.md"><kbd>English</kbd></a> ·
  <a href="RECENT_WORK.md"><kbd>Deutsch ✓</kbd></a>
</p>
<!-- language-switch:end -->

<a id="近期研发补记与状态核对截至-2026-12-12"></a>

# Ergänzungen zur jüngsten Entwicklung und Statusabgleich (Stand 2026-12-12)

Diese Seite ergänzt die technischen Details dieser Sitzung und ist zusammen mit dem am selben Tag im Repository veröffentlichten [vollständigen Klassenzimmer-/Traumrückblick](records/project/2026-12-12-classroom-dream-retrospective/README.md) zu lesen. Dessen Belege zu SceneCue / WorldLook, spätere Fehlschläge und Stoppentscheidungen bleiben erhalten; neuere Belege werden nicht durch frühere Sitzungen überschrieben. Das Zusammenstellungsdatum ist 2026-12-12. Die Datumsangaben der Themenverzeichnisse dienen der Ordnung und geben nicht den genauen Zeitpunkt jedes einzelnen Versuchs an.

Grundlagen des Abgleichs sind Anforderungen und Rückmeldungen des Nutzers aus der Sitzung, lokale Erfolgs- und Fehlerscreenshots, Strukturen hochgeladener HIP-Dateien, vom Nutzer erfasste tatsächliche Geometrie, Offline-Analysen und Quellskripte. Aus nie eingesehenen Discord-Aufzeichnungen wurden keine Fakten ergänzt. Weder erzeugte Referenzbilder noch vorbereiteter Quellcode wurden als bereits durchgeführte Änderungen am UE-Projekt dargestellt.

<a id="当前状态总表"></a>

## Übersicht des aktuellen Stands

| Arbeit | Abgeschlossenes / belegbares Ergebnis | Offene Punkte oder Umfangsgrenzen | Detaileintrag |
| --- | --- | --- | --- |
| Bücherstapel im Tischfach folgt dem Tisch | Nutzer bestätigte den Erfolg von V3; Treiberpunkte über Frames 1–240 geprüft; tatsächliches Mesh in Frames 1, 25, 48, 240 stichprobenartig geprüft | Keine erneute Bestätigung sämtlicher Meshes in jedem Frame, des Alembic-Exports oder des UE-Imports | [Starres Folgen mit zwei Stashes](records/houdini/2026-12-09-rigid-follow-stash/README.md) |
| Zufällige Platzierung von Dreier-Bücherstapeln auf Tischplatten | Lokales Protokoll zeigt bestandene Prüfungen von Tischkante, Unterseitenkontakt und Attributschutz für 8 Stapel in Frame 1; Seed 83308, Streuung 0.24, Drehwinkel 22° | Keine physikalische Kollisionsvermeidung für die gesamte Animation; neuer Export nicht bestätigt | [Zufällige Tischplattenplatzierung](records/houdini/2026-12-09-desktop-books-random/README.md) |
| Wiederherstellen alter UVs nach neuen Ausschnitten / Muttern an Tischen und Stühlen | Tatsächliche Quell- und Endmeshes erfasst; viele exakte Zuordnungen alter Flächen und Offline-Wiederherstellungsdaten gewonnen | Native Installation nicht bestanden; Nutzer verlangte eine Pause der Tisch-/Stuhländerungen | [Boolean-UV-Untersuchung](records/houdini/2026-12-10-desk-boolean-uv/README.md) |
| UVs dreier neuer Requisitenkategorien in `120.hip` | Drei tatsächliche Quellen abgeglichen, drei Texture Sets vorgesehen, Ansatz zur Abwicklung nach der finalen Reduktion geändert | Keine Erfolgsmeldung zur API-Überarbeitung; Hauptrückblick desselben Tages dokumentiert außerdem spätere leere Ausgaben; insgesamt unvollständig und kein automatischer Neustart | [UVs neuer Requisiten](records/houdini/2026-12-10-new-props-uv/README.md) |
| Nachtrag zu Positionen / UVs der Klassenzimmerleuchten | Frühere V2 mit begrenztem Erfolg; außerdem erfasste Daten für Frame 240 und begrenzter Offline-Schutzansatz vorhanden | Keine neue Abnahme späterer Positionsänderungen oder Materialslot-Regressionen | [Leuchten-UV-Nachtrag](records/houdini/2026-12-09-lamp-uv-followup/README.md) |
| Normale und traumartige Klassenzimmerbilder | Bewertung extrahierter Videoframes, Diskussion der visuellen Richtung, zwei Referenzbildfassungen | Nutzer erkannte wenig Unterschied in den Bearbeitungen; in dieser Runde keine Änderungen am UE-Projekt | [Visuelle Bewertung](records/unreal/2026-12-11-classroom-visual/README.md) |
| Hard-Light-Mischung farbiger Wolken an der Decke | Hard-Light-Formel, UE-Knoten und Unterschiede zwischen PS und Oberflächenmaterialien erklärt | Kein tatsächliches UE-/Painter-Material erstellt oder abgenommen | [Hard-Light-Mischungsansatz](records/unreal/2026-12-11-ceiling-hardlight/README.md) |
| SceneCue / WorldLook und Community-Weitergabe | Hauptrückblick desselben Tages dokumentiert statischen Vergleich beider Pakete, Screenshots von UE-Klassen und Actors beim Nutzer, ein vorgesehenes Weitergabe-ZIP und einen veröffentlichten deutschen Community-Beitrag | Kein bestätigter Download-Link und keine Installation auf anderem Rechner; keine Bestätigung sämtlicher Funktionen daraus ableitbar | [Plugin- und Weitergabeeintrag](records/project/2026-12-12-classroom-dream-retrospective/05-sharing-and-attribution.md) |
| Weitergabe des parametrischen Pavillon-HDA | Bestehenden Generatorcode wiedergefunden, vollständiges lokales Paketierungsskript vorbereitet; Offline-Syntax- und Maßreaktionsprüfungen bestanden | **Keine native HDA-Binärdatei erzeugt, keine Abnahme von UE Cook / Bake** | [HDA-Paketierungseintrag](records/houdini/2026-12-11-pavilion-hda/README.md) |

<a id="1-本轮补齐的研发过程"></a>

## 1. In dieser Runde ergänzter Entwicklungsprozess

Die Arbeit begann mit nicht synchroner Bewegung eines neu hinzugefügten Bücherstapels im Tischfach. Der Nutzer stellte klar, dass die tatsächlichen Bewegungsketten von Büchern und Tischfach verglichen werden mussten; identischer Wrangle-Text allein genügte nicht. Der erfolgreiche Ansatz las stattdessen die finale Pose des Elternobjekts, speicherte die anfängliche Eltern-Kind-Beziehung und band über stabile Identitäten. Daraus entstand außerdem eine wiederverwendbare technische Zusammenfassung der Stash-Methode.

Danach kamen Bücherstapel auf den Tischplatten für Nahaufnahmen hinzu. Sie sollten zufällig verteilt sein, statt auf jedem Tisch gleich ordentlich zu stehen. Das Skript durchlief fehlgeschlagene Schutzprüfungen, die Verweigerung des Überschreibens abweichenden Codes und das Auslesen vorhandener Knoten vor Parameteranpassungen. Es lieferte lokale Belege für Platzierung und Kontakt in Frame 1. Dies ist eine andere Bewegungsbedingung als die dauerhafte Befestigung von Büchern im Tischfach.

Anschließend meldete der Nutzer fehlerhafte UVs und benannte Boolean-Ausschnitte sowie per Merge eingefügte Muttern innerhalb der Tisch- und Stuhlbauteilzweige. Der bereits in SP texturierte Atlas musste erhalten bleiben. Mehrere Zuordnungs- und Installationsfassungen stoppten an Mehrdeutigkeitsprüfungen, semantischen Prüfungen, Zwischenreferenzen oder Stash-Ausgaben. Später wurden tatsächlich gecookte Meshes für eine exakte Offline-Analyse erfasst, jedoch weiterhin kein vollständiger nativer Erfolg erreicht. Diese lange Folge von Versuchen und Korrekturen darf nicht auf eine „Ein-Klick-Reparatur“ verkürzt werden.

Schließlich änderte der Nutzer die Richtung: Tische und Stühle im aktuellen Zustand belassen und nur UVs und Materialsätze der drei neuen Requisitenzweige trennen. Die frühere Aufgabe wurde dadurch pausiert. Auch der Ansatz für neue Requisiten durchlief Nullflächenprüfungen am Prototyp, eine Entwurfsänderung wegen gemeinsamer Reduktion und neuer Nähte sowie die Korrektur einer falschen HOM-API. Der neueste Stand wartet weiterhin auf erneute Prüfung.

Die parallele visuelle Arbeit drehte sich darum, das normale / traumartige Klassenzimmer einer „3A-ähnlichen“ Wirkung anzunähern. Später wurde das Ziel auf PS Hard Light für farbige Deckenwolken eingegrenzt. Abgeschlossen wurden hier Bewertung, Bildreferenzen zur Richtung und technische Erläuterung, keine Änderungen am UE-Projekt.

Die Community-Weitergabe wurde zu Beginn dieser Sitzung pauschal als „Dream-Wetter-Blueprint“ bezeichnet. Der vollständige Repository-Rückblick desselben Tages dokumentiert darüber hinaus den Vergleich hochgeladener SceneCue-/WorldLook-Pakete, Klassen und Actors im Editor des Nutzers, ein vorgesehenes SceneCue-Weitergabe-ZIP und einen deutschen Community-Beitrag; der Autor wollte den Drive-Upload selbst übernehmen. Für konkrete Fakten gilt dieser Themeneintrag. Das Werkzeug soll nicht weiterhin pauschal als völlig unidentifiziert oder nie öffentlich gezeigt beschrieben werden. Ursprünglicher Referenzautor, aktuelle Blueprint-/Cue-/Level-Bindungen, gültiger Download-Link und Abnahme auf einem anderen Rechner müssen noch ergänzt werden. Das Pavillon-HDA ist eine andere Auslieferungsaufgabe: Paketierungsquellcode und Offline-Prüfungen liegen vor, aber keine Belege für nativen HDA-Export oder erfolgreichen UE-Bake. Diese Ergänzung veröffentlicht nur Text, keine Skripte oder Binärdateien.

<a id="2-纠正和防止误读的事项"></a>

## 2. Korrekturen und Schutz vor Fehlinterpretationen

| Leicht falsch dokumentierte Aussage | Genaue Dokumentation |
| --- | --- |
| „Alle UVs sind repariert.“ | Nach Objekt, Version und Umfang getrennt dokumentieren; weder die Boolean-Tische/-Stühle noch die drei neuen Requisitenkategorien erhielten in dieser Runde eine vollständige erfolgreiche Abnahme |
| „Derselbe Animationscode lässt alles gemeinsam bewegen.“ | Gelöschte / umnummerierte Punkte, Zufallseingaben, Anfangspositionen und Kettenreihenfolge können die Bewegung verändern; die erfolgreiche Bindung liest die tatsächliche finale Elternpose |
| „Alle Büchermeshes wurden Frame für Frame geprüft.“ | Die Prüfungen pro Frame betrafen Treiberpunkte; die tatsächlichen Meshes wurden an vier repräsentativen Frames geprüft |
| „Ein gespeicherter Stash hat automatisch korrekte UVs.“ | Stash speichert nur einen Schnappschuss; Identitäten und Flächeneckenzuordnungen müssen zunächst bewiesen sein, und die tatsächliche Cook-Ausgabe muss gültig sein |
| „Mit einem `uv`-Attribut kann texturiert werden.“ | Flächeneckenzuordnung, 2D-Fläche, Nähte, Dichte und mögliche falsche Materialset-Nutzung müssen ebenfalls geprüft werden |
| „UV-Änderungen verändern niemals die reduzierte Form.“ | UV-Nähte können QEM beeinflussen; die tatsächliche finale Geometrie muss verglichen werden, Schutzprüfungen dürfen nicht entfallen |
| „`hou.Attrib.typeInfo()` liest Typinformationen.“ | Lokal bereits fehlgeschlagen; je nach Zweck geprüfte Methoden wie `dataType/size/qualifier/options` verwenden; das alte Audit-Skript darf nicht unverändert wiederverwendet werden |
| „Drei Objekte jeweils in 0–1 sind ein Überlappungsfehler.“ | Verschiedene Texture Sets dürfen jeweils 0–1 nutzen; Inselüberlappungen innerhalb eines Sets und verschiedene Materialsätze sind zu unterscheiden |
| „Die gelbe Merge-Warnung bedeutet UV-Erfolg oder -Fehlschlag.“ | Die Warnung über abweichende Attribute zeigt nur Unterschiede der Eingangsattribute; sie bestätigt weder UV-Fläche noch Inselanordnung oder SP-Materialsätze |
| „Ein HDA-Paketierungsskript zu liefern heißt, ein HDA erzeugt zu haben.“ | Ein tatsächliches HDA liegt erst nach Export und Prüfung einer neuen Instanz auf dem Nutzerrechner vor; das entsprechende Abschlussprotokoll fehlt derzeit |
| „Ein SceneCue-Vorstellungsbeitrag bedeutet vollständige Veröffentlichung des Werkzeugs oder Versand des HDA.“ | Der Hauptrückblick enthält Screenshots einer veröffentlichten Community-Vorstellung, aber keinen bestätigten SceneCue-Download-Link / keine Abnahme auf anderem Rechner und keinen Beleg einer tatsächlichen HDA-Veröffentlichung |
| „Ein PS-Hard-Light-Knoten kann das fertige Bild pixelgenau reproduzieren.“ | Base Color durchläuft weiterhin Beleuchtung und Farbverarbeitung; Oberflächenmischung und Komposition des fertigen Bildes müssen unterschieden werden |
| „Ein 3A-ähnlicher Eindruck bedeutet ein vollständiges 3A-Spiel.“ | Dies ist nur eine Bewertung der visuellen Richtung der gesehenen Einstellungen; sie bestätigt weder Budget, Spielmechanik, Leistung noch Produktionsspezifikationen des Gesamtprojekts |

Diese Korrekturen bewahren die früher bestätigten tatsächlichen Ergebnisse. Sie schreiben spätere Regressionen weder so um, als hätte historischer Erfolg nie stattgefunden, noch übertragen sie früheren Erfolg auf die Abnahme späterer Patches.

<a id="3-历史基线仍然有效的范围"></a>

## 3. Gültigkeitsbereich historischer Ausgangsstände

- Die alte Tisch-/Stuhl-UV-Reparatur vom 24. November, das Wiederanschließen der ursprünglichen animierten Klassenzimmer-UVs und der Export von 40 Frames vom 25. November sowie die vollständige Zusammenführung vom 26. November bleiben anhand der konkreten Versionen und Belegbereiche in [Houdini.md](Houdini.md) zu verstehen.
- Der Painter-Erfolg vom 5. Dezember für Wandpapierabstände und drei Bücherregalmaterialkategorien bleibt geschützt.
- Der erste begrenzte Erfolg der Klassenzimmerleuchten-UVs vom 6. Dezember ist von den durch spätere Positionsänderungen ausgelösten Regressionen getrennt.
- Die bestätigten Ergebnisse vom 9. Dezember zur Vergrößerung der zentralen Türblatt-UVs und zum Folgen der Tischfachbücher werden nicht wegen Fehlschlägen anderer UV-Arbeiten zurückgesetzt.
- Die historischen Pavillon-Standardwerte sind 8 Pfosten, 337 Bauteile und 59,674 Vierecksflächen. Ein anderer für diese Paketierung ausgelesener Parameterschnappschuss hat 387 Bauteile und 69,190 Vierecksflächen. Die Parameter unterscheiden sich; die Zahlensätze überschreiben einander nicht.

<a id="4-可继续工作的入口"></a>

## 4. Einstiegspunkte für weitere Arbeiten

Diese Aktualisierung ergänzt ausschließlich Textaufzeichnungen. Die vom Nutzer gestoppten Tisch-/Stuhl- oder neuen Requisitenpatches wurden nicht erneut ausgeführt, keine teuren Cooks über alle Frames oder Alembic-Exporte gestartet und weder UE noch Plugin-Implementierungen geändert. Die ergänzten Unterlagen sind zusammen mit dem späteren Stoppstatus des Hauptrückblicks zu lesen.

Vor jeder Fortsetzung eines Einzelpunkts zuerst den zugehörigen Themeneintrag lesen, dann tatsächlich aktives Projekt, Quellmodell, Eingangsverbindungen und bestehende erfolgreiche Patches prüfen. Noch abzunehmende Skripte dürfen nicht auf eine bereits veränderte Szene geschichtet werden; eine abweichende Version verlangt eine neue Prüfung. Die Auslieferung bleibt vollständiger, direkt kopierbarer Houdini-Python-Shell-Code mit klaren Erfolgsprotokollen, Ausgabeorten und Rollback.

Der Nutzer übernimmt seit Langem Anforderungszerlegung, praktische Tests, Fehlersuche, visuelle Beurteilung und Prozesssteuerung. Die Dokumentation muss diesen Entwicklungsaufwand und die Gründe für Richtungswechsel nach Fehlschlägen bewahren. Der gesamte Prozess darf weder auf eine einmalig erfolgreiche KI-Generierung verkürzt noch die Sammlung von Rückmeldungen und Regeln in der Projektzusammenarbeit als Training der zugrunde liegenden Modellgewichte bezeichnet werden.
