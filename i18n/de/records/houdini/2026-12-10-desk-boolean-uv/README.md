<!-- language-switch:start -->
<p align="right">
  <a href="../../../../../records/houdini/2026-12-10-desk-boolean-uv/README.md"><kbd>中文</kbd></a> ·
  <a href="../../../../en/records/houdini/2026-12-10-desk-boolean-uv/README.md"><kbd>English</kbd></a> ·
  <a href="README.md"><kbd>Deutsch ✓</kbd></a>
</p>
<!-- language-switch:end -->

<a id="桌椅-boolean-后旧-uv-恢复实测分析失败回滚与暂停状态"></a>

# Wiederherstellung alter UVs nach Boolean-Änderungen an Tischen und Stühlen: Messanalyse, Fehlschläge mit Rollback und Pausenstatus

- Zusammengestellt am: 2026-12-12.
- Die Arbeiten fanden in jüngsten Sitzungen statt; dieser Eintrag erfindet keine genauen Daten für einzelne Versuche.
- Umgebung: Houdini FX 21.0.440 / Python 3.11 auf dem Rechner des Nutzers.
- Status: **Ein Teil der Messdatenanalyse und Skriptüberarbeitung ist abgeschlossen; für die native Installation liegt keine erfolgreiche Abnahme vor. Der Nutzer pausierte anschließend die Tisch-/Stuhl-UV-Arbeit und wechselte zur ausschließlichen Bearbeitung neuer Requisiten.**

<a id="问题与用户边界"></a>

## Problem und Grenzen des Nutzerauftrags

Der Nutzer hatte die Texturen der Tische und Stühle bereits in Substance 3D Painter (SP) fertiggestellt. Danach wurden in Bauteilzweigen Boolean-Ausschnitte und per Merge eingefügte Details wie Bolzen und Muttern ergänzt; die ursprüngliche Texturzuordnung der Tische und Stühle geriet durcheinander. Zum betreffenden Netzwerk gehören unter anderem die Zweige `STABLE`, `SETTEL`, `MOVEABLE` und `MOVEABLE1`.

Der Nutzer verlangte die Wiederherstellung der ursprünglichen Atlaskoordinaten und Abwicklungsbeziehungen, keine neue Abwicklung sämtlicher alter Flächen. Zu schützen sind:

- Aktuelle Modellform, Position, Animation und bestehendes Reduktionsergebnis.
- Bestehende Materialpfade, Materialslots, Gruppenmitglieder und die tatsächliche Exportkette.
- Die bestätigte Bindung der Bücherstapel im Tischfach, die Platzierung der Tischrequisiten und die UVs anderer Objekte.
- Positionen und Proportionen der alten UV-Inseln, von denen die fertigen SP-Materialien abhängen.

„Es wurden nur wenige kleine Teile hinzugefügt“ und „UVs sind großflächig verschoben“ widersprechen sich nicht. Boolean, Merge und nachfolgende Topologiebearbeitung können Anzahl oder Reihenfolge von Punkten, Flächen und Vertices ändern. Eine lokal begrenzte Modelländerung garantiert keine unveränderten Indizes im gesamten Mesh.

<a id="实测诊断"></a>

## Diagnose anhand erfasster Daten

Im ursprünglichen Netzwerk bezieht `DESK_FINAL_UV_ON_ANIMATED_DESKS` UVs aus der alten statischen Referenz `UV_VERIFIED_REFERENCE_1124`. Diese Referenz existiert weiterhin; die Referenzdaten gingen durch die Modelländerung nicht insgesamt verloren. Das Problem ist die geänderte aktuelle Geometrie: Weiteres Kopieren anhand alter Vertex-Indizes garantiert keine korrekte Flächeneckenzuordnung mehr.

Auf dem Nutzerrechner wurden tatsächlich gecookte Daten aus Frame 1 erfasst und anschließend offline analysiert. So wurden Rückschlüsse auf die aktuelle Ausgabe allein anhand alter, in der HIP gespeicherter Knotencaches vermieden. Bei der Erfassung war der tatsächliche Exportpfad weiterhin `clean1 → pack3 → rop_alembic1`.

| Datenstufe | Punkte | Flächen | Flächenecken |
|---|---:|---:|---:|
| Aktuelle rohe Tisch-/Stuhlgeometrie an `merge4` | 887,516 | 778,701 | 3,180,850 |
| Alte UV-Referenz | 800,880 | 752,180 | 3,034,720 |
| Aktuelle finale Ausgabe an `clean1` | 152,760 | 281,722 | 845,166 |

Diese Unterschiede zeigen, warum nicht einfach das gesamte Vertex-UV-Array der alten Referenz auf die aktuelle Geometrie geschrieben werden darf. Ebenso wenig dürfen alle nicht zugeordneten Metallflächen als „neue Flächen“ klassifiziert werden. Die Wiederherstellung gilt auch nicht als erfolgreich, nur weil das aktuelle finale Mesh in jedem Frame auf die nächstgelegene alte Oberfläche projiziert wird.

<a id="已获得的离线对应证据"></a>

## Gewonnene Offline-Belege für Zuordnungen

Die Analyse bestätigt Zuordnungen anhand von Objektidentität, Materialpfaden, vollständigen gerichteten Begrenzungen und lokaler Flächeneckenreihenfolge. Sie stützt sich nicht nur auf nahe Positionen oder gleiche Gesamtzahlen.

| Aktuelle Flächenkategorie | Flächenzahl | Bewiesener Bereich |
|---|---:|---|
| Ursprüngliche Flächen mit exakter Zuordnung zur alten Referenz | 741,575 | Zugehörige alte Flächenecken-UVs können wiederhergestellt werden; insgesamt 2,972,450 zugeordnete ursprüngliche Eckpunkte |
| Flächen, deren altes planares UV-Feld nach Ausschnitt / Neuaufbau noch überprüfbar ist | 3,901 | Verwendung geprüfter alter affiner UV-Felder |
| Neue oder neu aufgebaute Flächen ohne beweisbare Eins-zu-eins-Zuordnung zu einer alten Fläche | 33,225 | Der Ansatz verwendet interne Muster aus dem vorhandenen Metall-/Fußpolsteratlas wieder; er behauptet nicht, eine nicht existierende alte Flächeneckenzuordnung zu bewahren |

Für alle 467,250 Holzflächen wurde eine exakte Zuordnung gefunden. Die daraus konstruierten Wiederherstellungsdaten stimmen Ecke für Ecke mit den UV-Werten der alten Referenz überein. Dies bedeutet nicht, dass die Holzflächen-UVs in der Szene nach dem früheren fehlerhaften Kopieren bereits richtig waren. Die maximale UV-Abweichung zwischen float32-Berechnung der planaren Abbildung und Offline-Referenz beträgt ungefähr `5.96e-8`.

Der ursprüngliche Atlas ist selbst nicht streng auf 0–1 begrenzt: U reicht ungefähr von `-0.07885454` bis `1.14042735`; die obere V-Grenze liegt bei etwa `0.98948812`. Bei der Wiederherstellung darf nicht bloß zum Bestehen einer Prüfung auf 0–1 geklemmt werden, denn dies würde die Zuordnung der fertigen Materialien verändern.

**Dies sind Offline-Zuordnungsbeweise für tatsächlich erfasste Meshes. Sie bedeuten weder, dass die Reparatur erfolgreich im ursprünglichen Houdini-Netzwerk installiert wurde, noch dass SP oder das finale Engine-Bild abgenommen wurden.**

<a id="安装方案与保护思路"></a>

## Installationsansatz und Schutzkonzept

Der vorgesehene Ansatz behält den alten UV Copy und die alte Referenz bei, ohne die bewegte Tisch-/Stuhlgeometrie durch einen statischen Cache zu ersetzen:

1. Eine neue statische UV-Referenz erstellen, die zur aktuellen Quelltopologie passt.
2. Die ursprüngliche animierte Geometrie weiter über den bestehenden Eingang bewegen; reparierte UVs in einem temporären Vertex-Attribut mitführen.
3. Nur diesen temporären Träger aus den Seam-Attributfiltern der beiden PolyReduce-Knoten ausschließen; ursprüngliche Reduktionsverhältnisse und Semantik der Nahtauswahl beibehalten.
4. Nach `clean1` reparierte UVs nur auf Tisch-/Stuhlflächen zurückschreiben und danach temporäre Attribute entfernen.
5. In Frames 1, 25, 48 und 240 Positionen, geordnete Topologie, Nicht-UV-Attribute, Materialpfade, Gruppenreihenfolge und -mitglieder sowie sämtliche UVs außerhalb von Tischen / Stühlen vergleichen.
6. `pack3` erst nach Bestehen aller nativen Prüfungen an die Reparaturausgabe anschließen.

Zusätzliche UV-Nähte können die Entscheidungen der QEM-Reduktion beeinflussen. Aus „nur UVs ändern“ folgt deshalb nicht automatisch „die Geometrie bleibt garantiert unverändert“. Die genannten Vergleiche sind Installationsbedingungen und dürfen nicht entfallen. Im Arbeitsbereich gibt es keine native Houdini-Laufzeit; Offline-Selbsttests können diese lokalen Prüfungen nicht ersetzen.

<a id="实际失败与修订经过"></a>

## Tatsächliche Fehlschläge und Überarbeitungsverlauf

Die folgenden Fehlschläge müssen erhalten bleiben. Sie dürfen im Archiv nicht zu einer einzigen erfolgreichen Reparatur geglättet werden:

- Frühe Oberflächenvergleiche und lokale Anpassungen stießen auf nicht beweisbare Zuordnungen und mehrdeutige Anpassungen an mehrere unterschiedliche alte UVs. Das Skript stoppte und stellte Verbindungen wieder her. „Sieht wie eine neue Fläche aus“ ersetzt keinen Zuordnungsbeweis.
- Eine lange Code-Einfügung blieb an der `...`-Fortsetzungsaufforderung der Python Shell stehen. Nachdem der Nutzer unterbrochen hatte, meldete eine kurze einzeilige Diagnose, dass die Shell normal reagierte, `pack3` weiterhin an `clean1` hing und der erwartete Reparaturknoten fehlte. Dies belegt eine nicht vollständig abgeschickte Eingabe. Dieses „Es bewegt sich nicht mehr“ darf nicht unmittelbar als festhängender Modell-Cook oder bereits installierte Reparatur beschrieben werden.
- Eine Material-/Identitäts-/Gruppenprüfung wertete Unterschiede in der Aufzählungsreihenfolge von Gruppen zunächst als semantische Unterschiede. Später wurde nur für den Vergleich von Referenzdaten eine kanonische Darstellung aus Gruppennamen und Mitgliedermengen gebildet; die tatsächlichen Gruppen der Szene wurden weder sortiert noch umgeschrieben. Der Schutz der Gruppenreihenfolge der finalen Ausgabe blieb erhalten.
- Beim Aufbau einer Zwischenreferenz traten leere Geometrie und ein `.destroy()`-Fehler von `NoneType` auf. Eine korrekte Überarbeitung darf nicht nur ein fehlendes Attribut ignorieren; zuerst sind Zwischenausgabe, Zuordnungstabellen und Vollständigkeit der UVs zu prüfen.
- Temporäre Geometrie, die außerhalb eines Python SOP geändert und anschließend an einen Knoten übergeben wird, benötigt laut HOM-Dokumentation aktualisierte Daten-IDs. Später wurden Daten-ID-Aktualisierung und Prüfungen vollständiger Arrays ergänzt, ohne dies eigenmächtig zur alleinigen Ursache der leeren Ausgabe zu erklären.
- Die neueste sichtbare lokale Prüfung beweist, dass die in Cache-Parameter geschriebene Geometrie und Zuordnungstabelle existieren. Die tatsächliche Cook-Ausgabe des neu erstellten Stash SOP ist jedoch leer. Das Skript stoppte vor dem Anschließen an die ursprüngliche Kette; ursprüngliche Verkabelung und Reduktionseinstellungen wurden wiederhergestellt.
- Um diese Cache-Ausgabestufe zu umgehen, wurde außerdem ein neuer Python SOP geliefert. Er liest die statische Referenz aus seinem eigenen eingebetteten Geometry-Parameter und gibt sie aus; vorhandene Zuordnungstabellen, alte Flächen-UVs und Geometrieschutzprüfungen bleiben erhalten. Diese Alternative wurde offline kompiliert und mit Lesertests geprüft, hat aber **noch keine lokale Erfolgsmeldung**.

Stash speichert einen statischen Geometrieschnappschuss. Eine korrekt gespeicherte Referenz ist nicht automatisch der neuen Topologie zugeordnet. Animierte Geometrie durch einen statischen Schnappschuss zu ersetzen stellt UVs ebenfalls nicht korrekt wieder her. Die Referenz benötigt zunächst Identitäts- und Flächeneckenzuordnungen, bevor sie als UV-Datenquelle verwendet werden kann.

<a id="未解决的表达限制"></a>

## Ungelöste Darstellungsgrenzen

Überspannt eine einzelne durch Boolean neu aufgebaute Fläche mehrere alte UV-Inseln und können ihre aktuellen Eckpunkte die ursprünglichen inneren Nähte nicht darstellen, lässt sich ohne zusätzliche Topologie nicht die gesamte frühere interne Abbildung bewahren. Für solche neu aufgebauten Flächen interne Muster des bestehenden Atlas zu verwenden, ist nicht gleichbedeutend mit einer pixelgenauen Wiederherstellung alter Texturen an sämtlichen Ausschnittdetails.

Selbst wenn alle nativen Schutzprüfungen bestehen, müssen neue Schnittflächen, Muttern und neue Metallflächen weiterhin in einer tatsächlichen Texturvorschau geprüft werden. Erzwungenes Skalieren, Klemmen oder Neupacken des alten Atlas darf diese Grenze nicht verdecken.

<a id="当前完成状态与后续边界"></a>

## Aktueller Abschlussstand und weitere Grenzen

| Punkt | Status |
|---|---|
| Erfassen tatsächlicher Quell-/Endmeshes und Identitätsprüfung der alten Referenz | Daten erhalten, Offline-Prüfung abgeschlossen |
| Exakte alte Flächenzuordnungen und überprüfbare planare Abbildungen | Offline-Belege gewonnen |
| Schutzprüfungen des Installers, Rollback und einzeilige kopierbare Auslieferung | Geschrieben und mehrfach überarbeitet |
| Neueste Alternative zum Lesen des Caches | Ausgeliefert; lokale Prüfung ausstehend |
| Erfolg sämtlicher nativer Houdini-Stufen und Bestätigung eines reparierten finalen Exporteingangs | Keine Erfolgsbelege sichtbar |
| Bestätigung der Texturwirkung in SP / Engine | Keine Erfolgsbelege sichtbar |
| Tisch-/Stuhl-UV-Aufgabe | Vom Nutzer ausdrücklich pausiert, Wechsel zu UVs neuer Requisiten |

Der Nutzer verlangte anschließend sinngemäß „Jetzt Tische und Stühle nicht anfassen, sonst auch nichts ändern“. Das ist eine Umfangsänderung und keine erfolgreiche Abnahme dieser Tisch-/Stuhl-UV-Runde. Die frühere ausdrückliche Erfolgsbestätigung, dass „der Bücherstapel im Tischfach dem Tisch folgt“, gehört zu einer anderen Aufgabe der starren Bindung und beweist keinen Erfolg dieser UV-Reparatur.

Die Skriptfassungen dieser Arbeit sind so ausgelegt, dass sie die HIP-Datei nicht automatisch speichern und keinen Alembic-Export ausführen. Bei Fehlern werden in diesem Versuch neu erzeugte Knoten entfernt und Verkabelung sowie Einstellungen wiederhergestellt. Ein `SUCCESS`-Ausgabezweig im Quellcode bedeutet nur, dass Erfolgsbedingungen implementiert wurden; er ersetzt kein lokales Ausführungsprotokoll.

<a id="归档证据索引"></a>

## Index der archivierten Belege

Die folgenden Kurznamen von Analyse- und Auslieferungsdateien erleichtern die spätere Ordnung der Textbelege. Modellbinärdateien, vollständige Zuordnungsarrays und Tabellen der Bindungs-IDs werden nicht mit dem öffentlichen Eintrag veröffentlicht.

- `manifest.json`: Anzahlen, Warnungen und Verbindungen aus der tatsächlichen lokalen Erfassung.
- `semantic_cache_comparison.json`: semantischer Vergleich der neuen und alten eingebetteten Referenz.
- `offline_validation.json`: Offline-Zuordnungsstatistik, Grenzen und ausdrücklicher Status der ausstehenden nativen Prüfung.
- `exact_reference_certificate.json`: Anzahlen und Prüfbelege für exakte alte Flächeneckenzuordnungen.
- `reference_stage_validation.json`: Offline-Ergebnisse der Zwischenreferenzprüfung und Daten-ID-Überarbeitung.
- `embedded_provider_validation.json`: Offline-Tests des Lesers für eingebettete Parameter; der native Status bleibt ungeprüft.
- `continue_semantics_fix.py`, `continue_reference_stage_fix.py`, `continue_embedded_provider_fix.py`: überarbeiteter Quellcode der jeweiligen Phasen.
- `运行说明.md`: Erfolgsbedingungen der Installation, Schutzumfang und Darstellungsgrenzen neu aufgebauter Flächen.

Dieser Eintrag archiviert nur die aktuellen Belege und erklärt die Tisch-/Stuhl-UV-Wiederherstellung nicht für abgeschlossen.
