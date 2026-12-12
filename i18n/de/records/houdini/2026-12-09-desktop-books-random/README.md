<!-- language-switch:start -->
<p align="right">
  <a href="../../../../../records/houdini/2026-12-09-desktop-books-random/README.md"><kbd>中文</kbd></a> ·
  <a href="../../../../en/records/houdini/2026-12-09-desktop-books-random/README.md"><kbd>English</kbd></a> ·
  <a href="README.md"><kbd>Deutsch ✓</kbd></a>
</p>
<!-- language-switch:end -->

<a id="桌面叠书随机摆放接触约束稳定随机与原动画保留"></a>

# Zufällige Platzierung von Bücherstapeln auf Tischen: Kontaktbedingungen, stabile Zufallswerte und Erhalt der ursprünglichen Animation

Zusammengestellt am 2026-12-12. Dokumentiert werden die Anforderungen, Skriptiterationen und Rückmeldungen vom lokalen Rechner des Nutzers aus dem jüngsten Gespräch. Diese Aufgabe ist von der bereits bestätigten Aufgabe „Bücherstapel im Tischfach folgen ihrem Tisch“ zu unterscheiden.

<a id="用户要解决的问题"></a>

## Das Problem des Nutzers

Der Nutzer duplizierte einen blauen Stapel aus drei Büchern für Nahaufnahmen des Klassenzimmers. Die Platzierung auf jedem Tisch war zu gleichmäßig. Position und horizontale Ausrichtung sollten sich zwischen den Stapeln unterscheiden, wobei die Bücher auf der Tischplatte bleiben müssen, ohne über die Kanten zu ragen, in die Platte einzusinken oder darüber zu schweben. Die ursprüngliche Tisch-/Stuhlanimation, die erfolgreiche Bindung der Bücher im Tischfach, Modellabmessungen sowie bestehende UVs und Materialien sollten erhalten bleiben.

Die Zufallseinheit ist hier „ein vollständiger Stapel aus drei Büchern“. Die drei Bücher wurden in dieser Arbeit weder für eine individuelle Zufallsplatzierung getrennt noch mit einer Gleitsimulation oder physischer Kollisionsvermeidung gegenüber anderem Schreibzeug versehen.

<a id="已核对的分支与控制"></a>

## Geprüfter Zweig und Steuerung

Die neuen Bücherstapel auf den Tischen verwenden `booookl1 → transform14 → merge12 → copytopoints11`. Die Vorlagenpunkte stammen aus `grid9`, zufälliger Position/Höhe, `group6`, `blast9`, `pointwrangle9` und nachfolgenden Wrangles. Im späteren Projekt läuft die Ausgabe weiter über `MAT_BOOK5 → BOOK4`.

Folgende Knoten wurden ergänzt oder verwendet:

| Knoten | Zweck |
| --- | --- |
| `BOOK_DESKTOP_REST` | Speichert die Vorlagenpunkte und Posen dieses Büchersatzes im ersten Frame |
| `BOOK_DESKTOP_TABLE_REST` | Speichert die Posen der zugehörigen Tische im ersten Frame |
| `BOOK_DESKTOP_RANDOM` | Erzeugt eine feste zufällige Anfangsplatzierung und führt sie anschließend mit der ursprünglichen Buchanimation mit |

Die Bedienparameter umfassen den Zufallsseed `layout_seed`, die Stärke des Versatzes in der Ebene `layout_spread` und den horizontalen Winkelbereich `layout_angle`. Die Zufallswerte werden aus Seed und stabiler Identität des zugehörigen Tisches gemeinsam erzeugt, statt ausschließlich temporäre Punktnummern nach dem Löschen zu verwenden. Derselbe Seed ist dadurch reproduzierbar; eine Umordnung der Vorlagenpunkte führt nicht willkürlich zu einem anderen Ergebnis.

<a id="摆放算法"></a>

## Platzierungsalgorithmus

1. Stützhöhe und lokalen Umriss der Tischplatte aus dem tatsächlichen Tischprototyp ermitteln und in die anfänglichen lokalen Koordinaten jedes Tisches überführen.
2. Die Bounding Box des gesamten Stapels als konservative Grundfläche verwenden. Ursprüngliche Modellgröße und Stapelverhältnis der Bücher bleiben erhalten.
3. Zufälligen Versatz nur in der Tischplattenebene und Drehung nur um die vertikale Achse anwenden; keine Nick- oder Rollwinkel ergänzen.
4. Aus der gedrehten Grundfläche den nutzbaren Platzierungsbereich neu berechnen und jede Ecke der Bounding Box gegen den nach innen versetzten Tischplattenumriss prüfen. Der Rand beträgt ungefähr 2.5 % der kleineren Tischplattenabmessung.
5. Den tiefsten Punkt des gedrehten Stapels mit einem sehr kleinen Abstand an der Stützhöhe der Tischplatte ausrichten. Es wird nicht einfach Y des Vorlagenpunktes auf einen festen Wert gesetzt; Prototypmittelpunkt und Modellunterkante sind in der Regel verschieden.
6. Bei ungültigen Zufallskandidaten erneut versuchen. Passt das Modell tatsächlich nicht, einen Fehler melden, statt es automatisch zu verkleinern oder zu beschneiden.
7. Die neue Anfangsplatzierung als festen lokalen Versatz durch die Posenänderungen der bestehenden Buchanimationskette mitführen. Diese Aufgabe erhält die ursprüngliche Bewegung der Bücher auf dem Tisch; sie bindet sie nicht wie die Bücher im Tischfach dauerhaft an den Tisch.

„Im ersten Frame innerhalb der Tischplatte“ beschreibt eine Stütz- und Grundflächenbedingung, keinen Nachweis für Kollisionsfreiheit während der gesamten Animation. Die Prüfung mit rechteckigen Bounding Boxes ist außerdem konservativ und kann komplexe konkave Requisiten ablehnen, deren tatsächliche Form passen würde.

<a id="实际迭代与失败"></a>

## Tatsächliche Iterationen und Fehlschläge

- Frühe Installationen stoppten bei Prüfungen geschützter Attribute oder Verbindungen und stellten gemäß Skript die ursprünglichen Verbindungen wieder her. Das bloße Auftauchen neuer Knoten beweist nicht, dass die Platzierung wirksam wurde.
- Ein Anpassungsskript verweigerte das Überschreiben, weil der Code des vorhandenen Knotens von der zu installierenden Version abwich. Dies war ein Fehlschlag des Versionsschutzes, keine abgeschlossene Zufallsplatzierung; der Schutz sollte nicht einfach für ein erzwungenes Überschreiben entfernt werden.
- Später wurden der vorhandene `BOOK_DESKTOP_RANDOM`, beide Snapshots, der ursprüngliche Vorlageneingang und die Zuordnung zu den Tischen gelesen und geprüft. Anschließend wurde der Parametersatz im ursprünglichen Knoten geändert, statt eine weitere unabhängige Animation darüberzulegen.
- Bei der Anpassung wurde nur der anfängliche Snapshot dieses Satzes von Tischstapeln aktualisiert. Die bereits erfolgreiche Stash-Bindung der Bücher im Tischfach wurde nicht geändert.

<a id="用户本机截图确认的结果"></a>

## Durch Screenshots vom Nutzerrechner bestätigtes Ergebnis

Das letzte relevante native Abschlussprotokoll zeigt Seed **83308**, Versatzstärke **0.24** und horizontalen Winkelbereich **22°**. In Frame 1 bestanden **8 Stapel** die Prüfungen auf Tischkanten und Kontakt der Unterseite. Das Protokoll meldet außerdem den Erhalt von UVs, Materialzuordnung, Gruppen und Topologie: kein geänderter Knotencode, keine geänderte Tischanimation, keine neuen Knoten und kein automatisches Speichern oder Exportieren.

Dies sind Belege aus nativen Skriptprüfungen und der Darstellung im ersten Frame. Damit sind weder die tatsächlichen Buchmeshes über alle 240 Frames noch der Kontakt jedes einzelnen Buches in Nahaufnahme, die Kollisionsvermeidung gegenüber anderen Tischobjekten oder ein neuer Alembic-/SP-/UE-Import bestätigt.

Der Nutzer meldete danach durcheinandergeratene UVs und lokalisierte das Hauptproblem später bei einer ungültigen Zuordnung der alten UVs nach Boolean-/Merge-Ergänzungen an Tischen und Stühlen. Diese Rückmeldung muss erhalten bleiben. Ein Schutzprotokoll des ersten Frames zertifiziert nicht die späteren UVs der gesamten Szene; ohne tatsächliche Differenzdaten darf umgekehrt auch nicht behauptet werden, dass die Zufallsplatzierung zwangsläufig alle UVs beschädigt habe.

<a id="离线证据与复用边界"></a>

## Offline-Belege und Grenzen der Wiederverwendung

Reine mathematische Tests umfassen 120 Zufallsseeds mit jeweils 8 Stapeln. Geprüft werden Reproduzierbarkeit, Umordnung bei stabiler Identität, Einhaltung der Grundflächengrenzen, Bodenkontakt, Formtreue des gesamten Stapels, die Formel zum Mitführen unter zufälligen Freiflugposen und die Ablehnung zu großer Modelle. Diese Tests sind eine andere Belegart als die native Abnahme der tatsächlichen Knoten im ersten Frame.

Vor einer Wiederverwendung Tischplattenumriss, Prototypabmessungen, Ausrichtung im ersten Frame, Identitäten vor und nach dem Löschen von Punkten sowie Copy-to-Points-Einstellungen prüfen und anschließend die Bindungsbasis dieses Satzes aktualisieren. Zusätzliche von 1 abweichende Skalierungen, Pivots oder Verformungen des Prototyps erfordern eine neue Prüfung; die Starrkörperannahme darf nicht einfach übernommen werden.

Verwandte Aufzeichnungen: [die bestätigte Starrkörper-Folgemethode für Tischfächer](../2026-12-09-rigid-follow-stash/README.md), [spätere Untersuchung der Tisch-/Stuhl-UVs nach Boolean](../2026-12-10-desk-boolean-uv/README.md).

