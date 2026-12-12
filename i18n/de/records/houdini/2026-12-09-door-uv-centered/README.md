<!-- language-switch:start -->
<p align="right">
  <a href="../../../../../records/houdini/2026-12-09-door-uv-centered/README.md"><kbd>中文</kbd></a> ·
  <a href="../../../../en/records/houdini/2026-12-09-door-uv-centered/README.md"><kbd>English</kbd></a> ·
  <a href="README.md"><kbd>Deutsch ✓</kbd></a>
</p>
<!-- language-switch:end -->

<a id="2026-12-09门板-uv-局部放大到图集中央"></a>

# 2026-12-09: Türblatt-UVs lokal in der Mitte des Atlas vergrößern

Der Nutzer bestätigte die Ergebnisse in Houdini und Substance 3D Painter und bat darum, diese Methode künftig wiederzuverwenden. Ziel war, die UV-Umrisse von vier vollständigen Türblättern im bestehenden Holzatlas deutlich zu vergrößern, damit Details leichter bemalt werden können, während alle anderen Teile erhalten bleiben.

<a id="已确认结果"></a>

## Bestätigte Ergebnisse

- Aktueller Frame 240 in Houdini: UV-Höhe jedes Türblatts 0.28; die Holzflächen der Türblätter belegen zusammen 14.53 % des gesamten Atlas; tatsächlich wurden 6,129 Flächeneckpunkte geändert.
- Das native Installationsprotokoll bestätigt bestandene Prüfungen für andere UVs, Modellpositionen, Normalen, Topologie, Materialattribute und Gruppenreihenfolge; der tatsächliche Hauptexport durchläuft den neuen UV-Knoten.
- In Painter sind vier deutlich vergrößerte, vertikale Türblattumrisse nebeneinander in der Mitte sichtbar, wobei die Glasöffnungen erhalten bleiben. Der Nutzer hat das Ergebnis akzeptiert.
- Die Abnahme umfasst den aktuellen nativen Frame und Painter. Der vollständige Animationsbereich, die Identität der endgültig gespeicherten Datei und die Materialslot-Indizes nach einem neuen UE-Import wurden nicht unabhängig bestätigt.

<a id="以后复用的步骤"></a>

## Schritte für die künftige Wiederverwendung

1. **Zuerst den tatsächlichen Exportpfad prüfen.** Vom verwendeten Exportknoten aus das aktuelle Endmodell zurückverfolgen und bestehende freigegebene Ergebnisse erhalten. Nicht allein aufgrund eines alten Knotennamens auf einen früheren Zweig zurückschalten.
2. **Die Hauptflächen der Türblätter genau identifizieren.** Bestehende Materialflächengruppen, Teileidentität und geprüfte UV-Bereiche kombinieren, um die Holzflächen des vollständigen Türblattumrisses auszuwählen. Rahmen, Seitenflächen und andere Holzobjekte bleiben erhalten.
3. **Das bestehende Unwrap weiterverwenden und nur die Ziel-UVs transformieren.** Alle Teile desselben Umrisses erhalten dieselbe einheitliche Skalierung, Drehung und Verschiebung, sodass ein vollständiges vertikales Türblatt entsteht. Glasöffnungen und Zuordnung erhalten; weder neu projizieren noch das Modell neu aufbauen.
4. **Die vier Umrisse im freien Zentrum anordnen.** Mit Bounding Boxes der nicht betroffenen UVs geschützte Bereiche markieren, Abstände reservieren und in einer gemeinsamen mittleren Reihe nach Platz suchen. Zuerst eine gemeinsame Höhe von 0.28 versuchen und bei Platzmangel schrittweise verringern. Reicht der Platz weiterhin nicht, stoppen, statt andere Inseln zu verdrängen.
5. **Den Python SOP am Ende der ursprünglichen Geometrieverarbeitung vor dem tatsächlichen Pack-/Export-Schritt platzieren.** In der übernommenen Eingangsgeometrie an jedem tatsächlichen Vertex-Eckpunkt nur die Ziel-UVs schreiben. Die Geometrie nicht leeren und neu aufbauen sowie keine Materialflächengruppen anlegen oder umordnen. So beeinflusst die UV-Änderung keine vorgelagerten Reduktionsentscheidungen.
6. **Erst nach bestandener Validierung an den Hauptexport anschließen.** Prüfen, dass der neue Knoten wirklich in der verwendeten Exportkette liegt. Die Datei dieser Kette erneut exportieren und danach das Projektmesh in Painter aktualisieren. Eine Änderung nur im Vorschauzweig ändert die tatsächlich exportierten UVs nicht.

Jeder Frame verwendet die bestehenden UVs und denselben Layoutplan. Es wird weder anhand verformter Positionen neu projiziert noch pro Frame erneut abgewickelt. Layout- und Verbindungssicherungen werden im Knoten gespeichert; vollständiger Python-Shell-Code sollte nicht von temporären Variablen eines früheren Laufs abhängen.

<a id="必须保留的检查"></a>

## Prüfungen, die erhalten bleiben müssen

- Anzahl und Verbindungsreihenfolge von Punkten, Flächen und Flächeneckpunkten bleiben identisch; Positionen, Normalen, andere Attribute und Materialflächenzuordnung bleiben unverändert.
- Alle nicht betroffenen UVs sowie die dritte UV-Komponente bleiben unverändert. Die Ziel-UVs entsprechen dem Plan, Eckpunkte ändern sich tatsächlich, und die Fläche wird gemessen.
- Aufzählungsreihenfolge und Mitglieder der Primitive-Gruppen erhalten, nicht nur die Menge der Materialnamen vergleichen. Nicht alphabetisch sortieren und keine alte Slottabelle über später freigegebene Materialien legen.
- Die UV-Zuordnung anhand der Fläche und ihres tatsächlichen lokalen Eckpunkts prüfen. Nicht annehmen, dass Bulk-Vertex-Arrays verschiedener Geometry Details dieselbe Speicherreihenfolge besitzen.
- Ursprüngliche UV-Referenz, Topologieschutz, Papierabstände, Lampen, Animation, Unterteilung, Reduktion und Exportparameter nicht ändern.
- Nach erfolgreicher Installation nicht erneut darüberinstallieren; zuerst das vorhandene Ergebnis prüfen. Bei Fehlern ursprüngliche Verbindungen wiederherstellen und die in diesem Versuch erzeugten Knoten löschen. Durch Bypass eines erfolgreichen Patches lassen sich die UVs vor der Installation wiederherstellen. Das Skript speichert und exportiert nicht automatisch.

Existiert bereits ein älterer lokaler UV-Patch, darf dessen Transformation zur Wiederherstellung der Identität nur dann invertiert werden, wenn Transformation und Verbindungen überprüfbar sind. Anschließend das neue Layout absolut positionieren. Alle anderen aktuellen UVs bleiben erhalten. Bei unbekannten Patches, uneindeutiger Identität, geänderter Referenz oder zu wenig Platz stoppen. Alte Konstanten für UV-Bereiche gelten nur für die geprüfte Version; bei einem Projektwechsel erneut prüfen.

<a id="这次踩过的坑"></a>

## Aufgetretene Fallstricke

- Die Fläche der gesamten Türholzgruppe um das Zehnfache zu vergrößern entspricht nicht dem Wunsch „vier Haupttürblätter in der Mitte vergrößern“. Rahmen und Seitenflächen einzubeziehen oder alles in einer Ecke anzuordnen ersetzt das Ziellayout nicht.
- Eine frühere Exportprüfung zeigte, dass der tatsächliche Hauptexport den Patch umging. Ein erzeugter Knoten oder eine Änderung im Viewport beweist deshalb keinen geänderten Export und rechtfertigt auch nicht die sofortige Annahme, Painter sei lediglich nicht aktualisiert worden.
- Ein älterer VEX-Ansatz meldete einen UV-Zuordnungsfehler und wurde zurückgerollt. Die zugrunde liegende Ursache wurde nicht eindeutig festgestellt; die schließlich akzeptierte Methode liest und schreibt tatsächliche lokale Eckpunkte in einem Python SOP.
- `hou.Attrib.typeInfo()` und `setTypeInfo()` sind nicht verfügbar. UV-Metadaten mit `dataType()`, `size()`, `qualifier()` und `options()` lesen. Schutzprüfungen erhalten; API-Fehler nicht durch entfernte Prüfungen oder globale Patches verdecken.
- Eine frühe Mock-Umgebung erfand eine nicht existierende API, weshalb der Fehler unentdeckt blieb. Der Mock wurde korrigiert und erneut getestet. Simulationstests und native Abnahme durch den Nutzer müssen getrennt dokumentiert werden.
- UV Transform auf Painter-Füllebenen, Ansichtszoom und eine höhere Texturauflösung ersetzen keine Änderung des UV-Flächenanteils am Mesh.
- Vorhandene Pinselstriche auf Türblättern mit geänderten UVs müssen gegebenenfalls neu projiziert werden. Der Erhalt anderer UVs garantiert keine automatische Übertragung der bisherigen Bemalung auf den betroffenen Türblättern.

**Prinzip der Wiederverwendung: tatsächlichen Export lokalisieren → Ziel präzise identifizieren → Eckpunkte am Kettenende transformieren → andere UVs, Modell, Materialien und Gruppenreihenfolge schützen → Fläche messen → Exportkette prüfen → Painter-Mesh aktualisieren.**

