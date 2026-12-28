<!-- language-switch:start -->
<p align="right">
  <a href="../en/UI_System.md"><kbd>English</kbd></a> ·
  <a href="UI_System.md"><kbd>Deutsch ✓</kbd></a> ·
  <a href="../../UI_System.md"><kbd>中文</kbd></a>
</p>
<!-- language-switch:end -->

# Blueprint-Interaktion und UI-Zustandsverwaltung

[← Portfolio](README.md) · [Hauptprojekt](projects/ein-leben-mehr/README.md)

Das UE5-Interaktionssystem koordiniert Eingaben, aktuelles Ziel, UI-Lebenszyklus und Erzählphasen. Der PlayerController verwaltet gemeinsame Zustände; interaktive Objekte behalten ihre eigenen Animationen, Oberflächen und Ereignisse.

## Zuständigkeiten

| Objekt | Aufgabe |
| --- | --- |
| PlayerController | Enhanced Input, aktuelles Ziel, UI-Zustand und Erzählphase |
| InteractObject | Objektspezifisches Verhalten, Animation, Oberfläche und Ereignisse |
| Blueprint Interface | Gemeinsamer Interaktionseinstieg mit geringerer Abhängigkeit von konkreten Objekttypen |

[![Blueprint-Dokumentation der Interaktionsarchitektur](../../assets/previews/site/be8c5ec6685c8f2a.webp)](https://github.com/user-attachments/assets/796a0005-78a8-4d1e-882f-e0d43a3ba403)

## Eingaben und UI-Lebenszyklus

`E` startet eine Interaktion, `ESC` schließt die Oberfläche. `CurrentInteractObject` verfolgt das Ziel; `CurrentUI` und `IsUIOpen` verwalten Widget-Instanz und Öffnungszustand. Eine Zustandsprüfung vor der Widget-Erstellung behebt die zuvor aufgetretenen Mehrfachinstanzen und Eingabekonflikte.

Interaktions- und UI-Zustand bleiben getrennt, damit das Schließen einer Oberfläche nicht unbeabsichtigt den Zielzustand verändert.

## Erzählphasen und Medien

Eine Interaktion ist möglich, wenn `RequiredStage` des Objekts mit `CurrentStoryStage` des Controllers übereinstimmt. So wird die Ereignisreihenfolge gesteuert.

Video verwendet **File Media Source → Media Player → Media Texture → UI Material → Widget**. Dieser Weg entstand nach der Untersuchung eines schwarzen Videobildes im UI; die Wiedergabe ist im historischen Stand dokumentiert.

## Geltungsbereich

Die Seite beschreibt Blueprint-Aufbau und Fehlerbehebung dieses Projekts. Weitere Spielmechaniken sind ein Entwicklungsziel und kein Nachweis projektübergreifender Framework-Tests. Start-, Medien- und Ablaufprüfungen stehen unter [Paketierung und Bereitstellung](Packaging.md).

---

<a id="gameplay-interaction-framework"></a>
<a id="overview"></a>
<a id="system-architecture"></a>
<a id="core-design"></a>
<a id="architecture-diagram"></a>
<a id="input-system"></a>
<a id="challenge"></a>
<a id="solution"></a>
<a id="result"></a>
<a id="ui-lifecycle-management"></a>
<a id="problem"></a>
<a id="solution-1"></a>
<a id="result-1"></a>
<a id="interaction-state-management"></a>
<a id="core-variables"></a>
<a id="key-design-decision"></a>
<a id="result-2"></a>
<a id="blueprint-interface-communication"></a>
<a id="goal"></a>
<a id="solution-2"></a>
<a id="benefits"></a>
<a id="stage-based-progression-system"></a>
<a id="goal-1"></a>
<a id="implementation"></a>
<a id="result-3"></a>
<a id="video-ui-integration"></a>
<a id="problem-1"></a>
<a id="investigation"></a>
<a id="final-pipeline"></a>
<a id="result-4"></a>
<a id="technical-highlights"></a>
<a id="key-takeaway"></a>

[Ausführliche Produktionsnotizen und historische Screenshots](https://github.com/Linn-Qi/ue-devlog/blob/15c03396245ffd1eebace86025a138dc3fa625df/i18n/de/UI_System.md)
