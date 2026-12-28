<!-- language-switch:start -->
<p align="right">
  <a href="../en/Packaging.md"><kbd>English</kbd></a> ·
  <a href="Packaging.md"><kbd>Deutsch ✓</kbd></a> ·
  <a href="../../Packaging.md"><kbd>中文</kbd></a>
</p>
<!-- language-switch:end -->

# Paketierung und Bereitstellung | Windows-Build

[← Portfolio](README.md) · [Hauptprojekt](projects/ein-leben-mehr/README.md)

Die Auslieferung umfasste Asset-Bereinigung, Toolchain-Fehlersuche, Paketgröße und Prüfung nach dem Download. Das historische Release-Archiv war etwa **845 MB** groß; Upload und Startprüfung sind dokumentiert.

## Ablauf

| Bereich | Durchführung |
| --- | --- |
| Assets und Abhängigkeiten | Ungenutzte Inhalte und defekte Referenzen entfernt; problematische Assets ersetzt oder neu aufgebaut |
| Laufwege | Importe mit Collision View geprüft und unnötige Kollision dekorativer Objekte deaktiviert |
| Namen und Ordner | Benennung und Verzeichnisse vereinheitlicht, um Pfad- und Abhängigkeitsfehler leichter zu prüfen |
| Karten | Menü als Startkarte festgelegt, benötigte Levels aufgenommen und Übergänge geprüft |
| Toolchain | Nach Log-Auswertung kompatibles MSVC-v143-Toolset (14.38) installiert |
| Größe | Redundante Ressourcen entfernt, ausgewählte Texturen auf 1024 reduziert und mit 7-Zip komprimiert |

[![Dokumentation von Build und Veröffentlichung](../../assets/previews/site/b0496f76205c4ae0.webp)](https://github.com/user-attachments/assets/2089cb77-5cbf-4c9e-bb65-1ea8bf2151f5)

## Prüfung und Geltungsbereich

Der historische Test begann mit Download, Entpacken und Start. Danach wurden Menü, Video, Audio, Spielablauf und Ende geprüft. Dabei wurden weder Startfehler noch fehlende Medien protokolliert. Das Ergebnis gilt für diesen Build und diese Testumgebung, nicht für jede spätere Version oder jeden Rechner.

Auch ein Blueprint-Projekt kann je nach Plugins und Build-Konfiguration eine C++-Toolchain benötigen. Version 14.38 wurde in diesem Fall eingesetzt; sie ist keine allgemeine Voraussetzung für alle UE-Versionen.

## Getrennte Liefergegenstände

- **Windows-Spielbuild:** die hier dokumentierte historische Veröffentlichung und Ablaufprüfung.
- **SceneCue-Kandidatenpaket:** Quellcode und vorhandene Editor-DLLs wurden erhalten, die Archivintegrität geprüft. Neukompilierung und Installation auf einem anderen Rechner wurden nicht bestätigt. Siehe [Freigabeumfang](records/project/2026-12-12-classroom-dream-retrospective/05-sharing-and-attribution.md).
- **Pavillon-HDA:** Quellskripte und Offline-Prüfungen liegen vor. Erfolgreiche Abnahme von nativem HDA-Export, neuer Instanz und UE Cook/Bake fehlt noch. Siehe [HDA-Status](records/houdini/2026-12-11-pavilion-hda/README.md).

---

<a id="packaging--delivery-pipeline"></a>
<a id="goal"></a>
<a id="asset-cleanup"></a>
<a id="challenge"></a>
<a id="solution"></a>
<a id="result"></a>
<a id="collision--environment-validation"></a>
<a id="challenge-1"></a>
<a id="solution-1"></a>
<a id="result-1"></a>
<a id="naming-convention-standardization"></a>
<a id="challenge-2"></a>
<a id="solution-2"></a>
<a id="result-2"></a>
<a id="map-packaging-configuration"></a>
<a id="project-structure"></a>
<a id="configuration"></a>
<a id="result-3"></a>
<a id="visual-studio-toolchain-debugging"></a>
<a id="challenge-3"></a>
<a id="investigation"></a>
<a id="solution-3"></a>
<a id="result-4"></a>
<a id="technical-highlight"></a>
<a id="package-size-optimization"></a>
<a id="challenge-4"></a>
<a id="optimization-steps"></a>
<a id="result-5"></a>
<a id="external-validation-test"></a>
<a id="test-procedure"></a>
<a id="result-6"></a>
<a id="key-takeaway"></a>
<a id="2026-12-12-中文补充scenecue-插件分享包"></a>
<a id="2026-12-12-技术补记凉亭-hda-是另一种交付"></a>

[Ausführliche Produktionsnotizen und historische Screenshots](https://github.com/Linn-Qi/ue-devlog/blob/15c03396245ffd1eebace86025a138dc3fa625df/i18n/de/Packaging.md)
