<!-- language-switch:start -->
<p align="right">
  <a href="../../../../../records/houdini/2026-12-09-rigid-follow-stash/README.md"><kbd>中文</kbd></a> ·
  <a href="../../../../en/records/houdini/2026-12-09-rigid-follow-stash/README.md"><kbd>English</kbd></a> ·
  <a href="README.md"><kbd>Deutsch ✓</kbd></a>
</p>
<!-- language-switch:end -->

<a id="2026-12-09用双-stash-与稳定-id-实现刚体跟随"></a>

# 2026-12-09: Starres Folgen mit zwei Stash-Snapshots und stabilen IDs

Der Nutzer hat das korrekte Ergebnis nach nativer Ausführung in Houdini bestätigt. Dieser Artikel dokumentiert eine allgemein wiederverwendbare Methode; er enthält keine konkrete Projektstruktur, Knotenpfade, Instanz-Zuordnungstabellen, Modelldateien oder projektspezifischen Installer.

<a id="要解决的问题"></a>

## Das zu lösende Problem

Ein Kindobjekt ist im ersten Frame bereits innerhalb seines Elternobjekts platziert. Bei späterer Verschiebung oder Drehung des Elternobjekts soll das Kind seine anfängliche relative Position und Ausrichtung behalten, während vorhandene UVs und Materialien erhalten bleiben.

Das Kopieren des Zufallsanimationscodes des Elternobjekts garantiert kein Folgen: Löscht oder nummeriert der Kindzweig Punkte neu, verwendet er eine andere Anfangsposition oder Zufallsverteilung, liefert selbst identischer Code unterschiedliche Zufallsergebnisse. Die tatsächliche finale Transformation des Elternobjekts sollte die einzige Bewegungsquelle sein.

<a id="stash-的作用"></a>

## Aufgabe von Stash

Stash ist Houdinis Knoten für Geometrie-Snapshots. Er speichert Geometrie und Attribute zu einem bestimmten Zeitpunkt; die Daten können mit der HIP-Datei gespeichert werden.

Diese Methode verwendet zwei Snapshots des ersten Frames:

- Anfängliche Vorlagenpunkte und Posen des Kindobjekts.
- Anfängliche Vorlagenpunkte, Posen und stabile Identitäten des Elternobjekts.

Der Live-Eingang des Elternobjekts verändert sich weiterhin in jedem Frame. Die beiden Stash-Knoten liefern lediglich eine feste Bindungsbasis: Sie frieren die Elternanimation nicht ein und erfordern keinen Cache der gesamten Animation oder aller Szenenmeshes. Nach bestätigter Installation die HIP-Datei speichern, damit die neuen Knoten und Snapshots in der Projektdatei erhalten bleiben.

<a id="跟随的计算"></a>

## Berechnung des Folgens

1. Die tatsächlich verwendeten Treiberketten von Eltern- und Kindobjekt prüfen und die Vorlagenpunkte des Elternobjekts nach dessen finaler Verschiebung, Drehung und weiteren Korrekturen ermitteln.
2. Mit stabilen IDs eine eindeutige Eltern-Kind-Zuordnung herstellen. Temporäre Punktnummern nach dem Löschen dürfen nicht direkt als ursprüngliche Elternidentität verwendet werden; am besten vor dem Löschen ein Identitätsattribut erhalten.
3. In einem ausdrücklich festgelegten Anfangsframe beide Stash-Snapshots für Eltern- und Kindobjekt speichern und die ursprüngliche Platzierung des Nutzers erhalten.
4. In jedem Frame die Live-Pose desselben Elternobjekts lesen und aus der Änderung zwischen aktueller und anfänglicher Elternpose das Kindobjekt antreiben.
5. Nur den Treibereingang des betreffenden Kindobjekts ersetzen; ursprüngliche Elternanimation und andere Objektzweige erhalten.

Bei Verwendung einer Rotationskonvention mit Spaltenvektoren:

```text
父级初始位置／旋转：d0、qd0
父级当前位置／旋转：dt、qdt
子级初始位置／旋转：b0、qb0

q_delta = qdt * inverse(qd0)
b(t)    = dt + R(q_delta) * (b0 - d0)
qb(t)   = q_delta * qb0
```

So werden Positionsversatz und Ausrichtung gemeinsam gedreht. Nur Verschiebung oder nur Ausrichtung zu kopieren reicht nicht aus, um die vollständige relative Pose zu erhalten. Bei der Umsetzung die Quaternion- und Matrixkonventionen von Houdini und der verwendeten Mathematikbibliothek prüfen und gegen native Transformationsergebnisse validieren.

<a id="保护与验证"></a>

## Schutz und Validierung

- Position und Ausrichtung im Anfangsframe unverändert erhalten. Elternobjekte über stabile IDs suchen, nicht über die aktuelle Punktreihenfolge.
- Gegen den Anfangsframe prüfen, dass die Position des Kindobjekts in lokalen Elternkoordinaten konstant bleibt.
- UVs anhand tatsächlicher Flächen und lokaler Eckpunkte vergleichen. Keine identische interne Vertex-Speicherreihenfolge verschiedener Geometriedaten voraussetzen.
- UV-Koordinaten bleiben unverändert; Normalen und Tangenten sind geometrische Richtungen und müssen gegen die erwarteten starr gedrehten Werte geprüft werden.
- Insbesondere tangentu/tangentv nicht als unbewegte UV-Koordinaten behandeln und ihre Prüfung auch nicht einfach auslassen.
- Materialflächenzuordnung sowie Aufzählungsreihenfolge und Mitglieder materialbezogener Flächengruppen erhalten. Ein Vergleich nur der Namensmengen oder eine alphabetische Neuordnung reicht nicht aus.
- Ursprüngliche Parameter und Verbindungen prüfen, damit nur der betreffende Treiber geändert wird und die tatsächliche Ausgabekette das neue Ergebnis verwendet.
- Bei einem Fehler ursprüngliche Verbindungen wiederherstellen und in diesem Versuch ergänzte Knoten entfernen. Nach Erfolg eine erneute Installation vermeiden.

Eine frühere Prüfung bestand im Anfangsframe, behandelte später jedoch Tangenten, die sich mit dem Objekt drehen, fälschlich als unveränderliche Attribute und löste einen Rollback aus. Die schließlich erfolgreiche Version prüft Tangenten gegen das korrekt gedrehte Ergebnis und erhält zugleich den tatsächlichen UV-, Material- und Topologieschutz.

<a id="本次确认的验证范围"></a>

## In diesem Lauf bestätigter Prüfbereich

Natives Protokoll und Viewport des Nutzers bestätigen den Erfolg: Die treibenden Vorlagenpunkte bestanden die Prüfung für jeden ganzzahligen Frame von 1–240; tatsächliche Meshes wurden in den Frames 1, 25, 48 und 240 stichprobenartig geprüft. Der lokale Positionsfehler im Anfangsframe betrug 0, der maximale lokale Positionsfehler ungefähr 1.41e-6 in Szenenkoordinateneinheiten.

Die Prüfung der Vorlagenpunkte in jedem Frame darf nicht als Prüfung sämtlicher Mesh-Eckpunkte in jedem Frame dargestellt werden. Diese Aufzeichnung bedeutet keine erneute Abnahme exportierter Dateien oder von Importen in die Spielengine.

<a id="以后复用"></a>

## Künftige Wiederverwendung

Vorrangig das Prinzip „stabile Identitätszuordnung + zwei Snapshots des ersten Frames + tatsächliche vollständige Elterntransformation“ wiederverwenden. Bei einem Projektwechsel Treiber und Zuordnungen erneut prüfen; keine alten Nummern übernehmen oder Prüfungen entfernen.

Die Methode ist für starres Folgen geeignet. Zusätzliche Skalierung des Elternobjekts, nicht standardmäßige Pivots, weitere Transformationsmatrizen oder Verformungen des Prototyps selbst erfordern ein erweitertes Transformationsmodell. Bei neuer Anfangsplatzierung die Bindungsbasis bewusst aktualisieren; Stash nicht beliebig mitten in der Animation überschreiben. Bereits in der Anfangsgeometrie vorhandene Durchdringungen werden durch diese Bindung ebenfalls nicht automatisch behoben.

