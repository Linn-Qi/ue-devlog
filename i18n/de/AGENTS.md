<!-- language-switch:start -->
<p align="right">
  <a href="../../AGENTS.md"><kbd>中文</kbd></a> ·
  <a href="../en/AGENTS.md"><kbd>English</kbd></a> ·
  <a href="AGENTS.md"><kbd>Deutsch ✓</kbd></a>
</p>
<!-- language-switch:end -->

<a id="project-handoff-rules"></a>

# Regeln für die Projektübergabe

<a id="supplemental-evidence--2026-12-12"></a>

## Ergänzende Belege — 2026-12-12

- Lesen Sie [die Ergänzung zum technischen Status](RECENT_WORK.md) zusammen mit dem vollständigen Rückblick unten. Bewahren Sie die darin enthaltenen späteren Belege zur SceneCue-Paketierung/-Anzeige sowie beide gestoppten UV-Arbeitsumfänge; ersetzen Sie diese nicht durch ältere Unsicherheiten und nehmen Sie keine Installer wieder auf.
- Für die zufällige Anordnung auf den Tischplatten liegen native Prüfungen von acht Bücherstapeln in Frame 1 vor: Seed 83308 / Streuung 0.24 / Gierwinkelbereich 22 Grad. Die ursprüngliche Animation der untergeordneten Objekte bleibt erhalten. Dies ist von der dauerhaften Bindung der Bücher im Tischfach an die Tische zu unterscheiden und bestätigt keine Kollisionsfreiheit über die gesamte Animation.
- Die Statistiken zur Boolean-UV-Zuordnung sind ausschließlich Offline-Belege. Für das Unwrap nach der Polygonreduktion der drei importierten Assets und die API-Patches liegt kein akzeptiertes natives/SP-Ergebnis vor; auch der spätere Eintrag zur leeren Ausgabe bleibt unvollendet.
- `hou.Attrib.typeInfo()` / `setTypeInfo()` werden im geprüften Workflow nicht unterstützt. Das alte Klassenzimmer-Skript `audit_export_shell.py` verwendet diese API weiterhin und wurde nicht nativ abgenommen; fügen Sie es nicht unverändert ein und entfernen Sie keine Schutzprüfungen, um den Fehler zu verdecken.
- Der Pavillon-Packager liegt nur als Quellcode vor und wurde offline geprüft. Es liegen weder eine empfangene HDA-Binärdatei noch ein nativer Test einer neuen Instanz oder ein erfolgreicher UE-Cook/Bake vor. Der ursprüngliche reguläre Generator enthält sechs SOPs; sein Checker-/Reverse-Vorschauzweig ist davon getrennt.
- Hard-Light-Mischung ist ein Vorschlag, keine bereits umgesetzte UE-Änderung. Die beiden Bildreferenzen und die subjektive Diskussion über eine 3A-ähnliche Wirkung bestätigen weder Projektänderungen noch die Produktionsqualität eines vollständigen Spiels.
- Diese Dokumentationsveröffentlichung enthält keine neuen Quellskripte oder Binärdateien. Dateinamen in den Belegverzeichnissen kennzeichnen frühere Lieferungen aus den Sitzungen, nicht Dateien, die in diesem Commit enthalten sind.


<a id="latest-documented-scope--2026-12-12"></a>

## Zuletzt dokumentierter Umfang — 2026-12-12

- Lesen Sie [den chinesischen Rückblick zum Klassenzimmer-/Traumprojekt](records/project/2026-12-12-classroom-dream-retrospective/README.md) zu den späteren Arbeiten. Frühere erfolgreiche Aufzeichnungen mit begrenztem Umfang bleiben für ihre dokumentierten Versionen und Abnahmebereiche gültig.
- Die spätere UV-Reparatur der Stühle nach dem Hinzufügen von Schrauben/Boolean-Löchern bestand die Abnahme durch den Benutzer nicht und wurde ausdrücklich gestoppt. Auch die anschließenden Arbeiten an importierten Büchern/Materialien/UVs im Projekt 120 blieben nach nativen Fehlern mit leerer Ausgabe unvollendet. Nehmen Sie keinen der beiden Installer stillschweigend wieder auf und bezeichnen Sie diese Arbeiten nicht als behoben.
- Für den eingegrenzten Umfang von 120 waren die geprüften Importzweige `booookl`, `post`, `booookl1`. Die externen FBX-Dateien waren nicht in der hochgeladenen HIP eingebettet. Prüfen Sie vor Änderungen die aktuelle native Geometrie erneut; bewahren Sie die freigegebenen Tische, den Raum, die Animation und die Materialien.
- Der Vergleich SceneCue/WorldLook ist eine statische Analyse der beiden hochgeladenen Versionen, kein Nachweis einer zweifelsfrei ursprünglichen Urheberschaft, einer Clean-Room-Implementierung oder einer Laufzeitabnahme aller Funktionen. Beide Pakete enthalten Editor-DLLs, aber keine visuellen uasset/umap-Presets. Screenshots bestätigen SceneCue-Klassen/Actors im Editor des Benutzers, nicht jeden Wiedergabe-/Wiederherstellungs-/Exportpfad.
- Es wurde keine Modulabhängigkeit zwischen den beiden Plugins gefunden. Das beweist nicht, dass das aktuelle Level oder die Blueprints des Benutzers keine Referenzen auf eines der Plugins enthalten. Entfernen Sie niemals eines davon, nur um Unabhängigkeit zu demonstrieren.
- Der Benutzer entschied sich, das Archiv manuell auf Google Drive hochzuladen; ein öffentlicher Download-Link oder eine erfolgreiche Installation auf einem anderen Rechner wurde nicht bestätigt. Der Dokumentations-Commit ist kein Plugin-Release und verändert keines der beiden Plugins.
- Führen Sie getrennte Belege für Quellcode-Lektüre, Offline-Mathematik/Mocks, native Ausführung, visuelle Abnahme, Nutzung in Painter, vollständigen Export, UE-Import und Installation durch Dritte. Bewahren Sie fehlgeschlagene Ergebnisse und ausdrückliche Stoppentscheidungen.
- Der neue chinesische Entwurf enthält nummerierte Bildplatzhalter und einen Bildleitfaden. Später bereitgestellte Bilder müssen ihrem tatsächlichen Zustand/ihrer tatsächlichen Version zugeordnet werden; ein nachträglich hinzugefügtes fertiges Rendering validiert keine alte fehlgeschlagene Reparatur rückwirkend.


<a id="rigid-child-follow-handoff--2026-12-09"></a>

## Übergabe zur starren Mitführung untergeordneter Objekte — 2026-12-09

- Lesen Sie für starre untergeordnete Objekte, die an einem animierten Elternobjekt befestigt bleiben sollen, [die vom Benutzer bestätigte Stash-/Ruhepose-Methode](records/houdini/2026-12-09-rigid-follow-stash/README.md).
- Binden Sie anhand einer stabilen Identität des Elternobjekts und erhalten Sie die anfängliche relative Pose mit zwei Ruhe-Snapshots. Lesen Sie die tatsächliche finale Live-Transformation des Elternobjekts aus; duplizierter Code für Zufallsanimation garantiert nach dem Löschen oder Umnummerieren von Punkten keine übereinstimmende Bewegung.
- Bewahren Sie UV-Koordinaten sowie Materialzuweisungen/Gruppenreihenfolge. Normalen und Tangentenrichtungen müssen gegen die erwartete starre Rotation geprüft werden, statt numerisch unverändert bleiben zu müssen.
- Die native Abnahme umfasste Treiberpunkte in jedem ganzzahligen Frame 1–240 und Stichproben der tatsächlichen Geometrie in den Frames 1, 25, 48, 240. Behaupten Sie nicht, dass alle Geometrieecken, neue Exporte oder Engine-Importe unabhängig geprüft wurden.
- Prüfen Sie beim Wiederverwenden der Methode Identitäten und Transformationsannahmen erneut; verwenden Sie weder eine alte Zuordnung blind wieder noch schichten Sie einen weiteren Installer auf eine erfolgreiche Bindung.

<a id="current-classroom-lightsuv-handoff--2026-12-06"></a>

## Aktuelle Übergabe zu Klassenzimmerleuchten/UVs — 2026-12-06

- Lesen Sie bei upstream verschobenen Klassenzimmerleuchten und einer Topologieabweichung in `ROOM_UV_ANIM_INPUT` zuerst [die erfolgreiche Reparatur vom 6. Dezember](records/houdini/2026-12-06-classroom-lights-uv/README.md). Der Benutzer bestätigte den nativen Erfolg der aktualisierten UV-Referenz in Frame 1; dies ist die neueste UV-Übergabe mit abgegrenztem Umfang.
- Belassen Sie die aktuelle Live-Geometrie an Eingang 0. Der erfolgreiche V2-Vorgang ersetzte nur Eingang 1 durch eine verifizierte, topologisch passende Referenz und verglich UVs anhand von Primitiv/lokaler Ecke. Vergleichen Sie nicht pauschal Vertex-Arrays aus verschiedenen Geometriedetails, als sei deren Speicherreihenfolge garantiert.
- Bewahren Sie die ursprüngliche UV-Referenz, Python-Schutzprüfungen, die Logik für Papierabstände, das freigegebene Bücherregal-/Materiallayout, die ursprüngliche Animation sowie Unterteilungs- und Exporteinstellungen. Entfernen Sie keine Topologieprüfungen, raten Sie Zuordnungen nicht über den nächsten Punkt, wickeln Sie nicht den gesamten Raum neu ab und installieren Sie den archivierten Connector nicht erneut in einer bereits reparierten Szene.
- Das Wiederherstellen des upstream Leuchtenversatzes mit anschließendem finalen Transform bestand den nativen Lauf des Benutzers nicht und wurde zurückgerollt; beschreiben Sie dies nicht als erfolgreiche Methode dieser Reparatur. Künftige reine Translationen am Ende der Kette setzen zunächst eine aktuell gültige UV-Pipeline voraus.
- Der archivierte Connector gilt nur für einen geprüften Cache; seine Identitätsprüfungen müssen erhalten bleiben. Eine neu bearbeitete Geometrie benötigt eine neue verifizierte Zuordnung/einen neuen Cache statt einer erzwungenen Wiederverwendung dieser Identitäten. Bestätigen Sie die tatsächlich aktive HIP und die geschützten Ausgangsverbindungen, einschließlich eines eventuell später hinzugefügten Bücherregalzweigs.
- Die Anzahlen von Quelle/Referenz sind nicht die Anzahlen des final unterteilten/exportierten Meshs. Der native V2-Erfolg bestätigt weder das nachfolgende Audit-Skript noch alle Animationsframes, neue Alembic-/UE-Importe oder eine Ursache der Exportgeschwindigkeit.


- Nach diesem Erfolg änderte der Benutzer den upstream Z-Wert der Leuchten auf 0.35 und meldete einen erneuten Fehler sowie veränderte UE-Material-Slot-Indizes. Diese neuen Probleme sind ungelöst. Die Enumeration der ROOM-Gruppen im Cache weicht von der ursprünglichen Referenz ab; daraus allein lässt sich die UE-Slot-Reihenfolge nicht ableiten. Bewahren Sie alte Slot-Namen und -Indizes anhand der tatsächlichen UE-/bekannt korrekten Exportbasis; sortieren Sie Slots nicht alphabetisch, versehen Sie sie nicht mit Präfixen und erraten Sie sie nicht. Bewahren Sie beim Hinzufügen begrenzter Leuchtensteuerungen die Zuweisungen pro Fläche und die aktuelle Gruppenreihenfolge.

- Der Benutzer hat inzwischen die ursprünglichen 18 UE-Material-Slots diktiert; verwenden Sie [das exakte Index-/Namensmanifest](../../records/houdini/2026-12-06-classroom-lights-uv/material_slots.json). Bewahren Sie diese Indizes und die bereits gebundenen Material-Assets; der aktuelle UE-Asset-Typ und die neue Importzuordnung müssen noch bestätigt werden. Eine vorbereitete Leuchten-Z-Steuerung nach der UV-Verarbeitung ist nur offline geprüft, nicht nativ abgenommen.

<a id="current-scoped-handoff--2026-12-05"></a>

## Aktuelle Übergabe mit abgegrenztem Umfang — 2026-12-05

- Lesen Sie vor weiteren Arbeiten an Wandpapier oder Bücherregal [die technische Zusammenfassung vom 5. Dezember](records/houdini/2026-12-05-paper-bookcase/README.md). Die Wandpapierabstände, das neu aufgebaute UV-/Materiallayout des Bücherregals und der neue finale Ausgang sind freigegebene Arbeiten mit begrenztem Umfang; schützen Sie sie vor sachfremdem Repacking oder Rollback.
- Das Bücherregal besitzt drei getrennte Materialsätze: `BOOKCASE_Wood`, `BOOKCASE_Covers` und `BOOKCASE_Pages`. Verwenden Sie die tatsächlichen Verbindungen von `OUT_ROOM_BOOKCASE_FIXED` und `EXPORT_ROOM_BOOKCASE_FBX`, nicht eine alte Vorschau/einen alten Export, nur weil der Name passend erscheint.
- Native Bücherregalprüfungen in Frame 1 und das anschließende Painter-Ergebnis sind bestätigt. Der Algorithmus läuft pro Frame, aber die vollständige neue Animation/der vollständige Export und das aktualisierte UE-Ergebnis sind nicht bestätigt.
- Leere Ausgaben und Geometrie ohne ausschließlich viereckige Flächen benötigen getrennte Diagnosen. AutoUpdate mit geordneten Cooks war für diesen isolierten Zweig erfolgreich; folgern Sie daraus weder, dass Manual-Modus niemals cooken kann, noch, dass frühere globale Probleme mit Knotendefinitionen behoben wurden.

<a id="houdini-classroom-work"></a>

## Houdini-Klassenzimmerarbeiten

- Lesen Sie vor Diagnose oder Änderung dieses Projekts den neuesten erfolgreichen, für das Asset relevanten Eintrag. Die [kombinierte 1126-Basis](Houdini.md#baseline-1126-merged-20261126) dokumentiert die vollständige Zusammenführung von Tischen/Stühlen und Klassenzimmer; für spätere abgegrenzte Änderungen hat die [Zusammenfassung zu Papier/Bücherregal vom 5. Dezember](records/houdini/2026-12-05-paper-bookcase/README.md) Vorrang. Ersetzen Sie neuere freigegebene Arbeiten nicht stillschweigend durch eine ältere Quelle.
- Die am 26. November vom Benutzer bestätigte, zusammengeführte funktionsfähige Datei war `E:/1126/1126.hip`; dies ist die historische Referenz für die vollständige Zusammenführung, keine Anweisung zum Überschreiben später freigegebener Papier-/Bücherregalarbeiten. `E:/1126/tableright.hip` und `E:/1126/wallright.hip` sind geschützte korrekte Quellen. `E:/1126/_merge_rollback/1126.hip` ist das Rollback vor der Zusammenführung, nicht das erfolgreiche Ergebnis.
- Bestätigen Sie den tatsächlich geöffneten vollständigen Pfad, wenn möglich mit `hou.hipFile.path()`. Ein Dateiname allein oder eine veraltete gespeicherte Variable `HIPFILE` identifiziert die aktive Version nicht.
- Beschränken Sie die Arbeit auf den aktuellen Auftrag des Benutzers. Bewahren Sie bereits freigegebene Assets, ursprüngliche Animation, Knotenparameter, UV-Caches, Materialabhängigkeiten und Quelldateien, sofern die Aufgabe keine Änderung autorisiert.
- Der erfolgreiche 1126-Vorgang übernahm das vollständige Asset `/obj/other` aus tableright und bewahrte alle anderen Datensätze des Ziels. Er erzeugte keine neuen Stuhl-UVs und baute keine Animation neu auf. Wiederholen Sie nicht standardmäßig UV-Bearbeitung oder Polygonreduktion für die gesamte Szene als Reparatur.
- Das archivierte Zusammenführungsskript und die Bytebereiche gelten ausschließlich für zwei anhand ihrer SHA-256 geprüfte Eingaben. Entfernen Sie niemals dessen Identitätsprüfungen und verwenden Sie keine Offsets für eine veränderte/neu gespeicherte HIP wieder.
- Ein Schreibvorgang auf die Festplatte aktualisiert eine geöffnete Houdini-Szene nicht. Unterscheiden Sie Archivvalidierung, natives Laden, visuelle Bestätigung durch den Benutzer und vollständige Animations-/Exporttests; berichten Sie nur über tatsächlich abgeschlossene Prüfungen.
- Bevorzugte Lieferung des Benutzers: eigenständiger, kopierbarer Houdini-Python-Shell-Code mit einem klaren Ergebnispfad und einem eindeutig gekennzeichneten Rollback. Vermeiden Sie Abhängigkeiten von früheren Shell-Variablen sowie unnötige Cooks/Exporte über alle Frames oder Anwendungsneustarts.
- Bewahren Sie erfolgreiche und fehlgeschlagene Belege korrekt. Am 26. November wurde die zusammengeführte Form in Frame 20 bestätigt; am 5. Dezember wurden zusätzlich abgegrenzte native Bücherregalprüfungen in Frame 1 und die Nutzung in Painter bestätigt. Keines davon ist eine neue Bestätigung der vollständigen Animation oder eines aktualisierten UE-/Alembic-Exports.



