# Weihnachtsfenster V1.48.14.12

Die HTML-Datei ist eigenständig lauffähig. Python, Node.js und Chromium sind nur für die Entwicklung erforderlich.

## Tests unter Windows (PowerShell)

```powershell
py -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe -m playwright install chromium
npm install -g typescript@5.8.3
.\.venv\Scripts\python.exe run_all_tests.py
```

Node.js und Python müssen installiert sein. Unter Linux/macOS entsprechend `python3` und `.venv/bin/python` verwenden. Optional `CHROMIUM_PATH` für einen vorhandenen Chromium setzen. `CW_APP` und `CW_REF` erlauben alternative Dateipfade. `CW_PERF_SECONDS` bestimmt die Messdauer (Standard 10 Sekunden; für Langzeittests z.B. 7200). Keine Ausführung mit Python `-O`, da Assertions verwendet werden.

## Testumfang

- TypeScript: Syntax und strenge Compilerdiagnostik, keine Compiler-API-any-Prüfung.
- Farben: exakter Vergleich der zentralen Palette und Hex-Literale, kein Pixelvergleich.
- Animationslabor: konservativer Vergleich des gesamten Scripts ausser Versionsnummer und den beiden führenden Entwicklungs-/Architekturkommentarblöcken; beobachtete Bewegung und Prüfung auf ungültige SVG-Transformationen. Kein eigenständiges historisches Animationslabor, keine Prüfung jeder Figur. Bei beabsichtigten Codeänderungen schlägt der Quellvergleich fehl; Änderungen müssen geprüft werden, bevor die Referenz ersetzt oder der Test verfeinert wird.
- Interaktionen: Routen, manuelle Ereignisse und Stop-Feedback, Wetterauslöser; keine vollständige semantische Zustandsprüfung.
- Browser: Initialisierung, eindeutige IDs, Pause, Sprache, Profile, Schalter. HTML wird als Inhalt geladen, da die Testumgebung file:// blockiert. Kein Test lokaler Datei-Navigation oder persistenter Einstellungen.
- Performance: Chromium-CDP-Messwerte für Heap, DOM-Knoten, Task- und Scriptzeit. Keine Grenzwerte, keine Aussage über Speicherlecks.

## Ergebnis

Siehe test-report.txt für den aktuellen Lauf. Langzeit- und visuelle Prüfungen bleiben separat erforderlich.

V1.48.14.12: WindSettings ist ein privater, vor jedem Frame und bei UI-Invalidierung sowie Wetterbefehlen aktualisierter Snapshot. Windberechnung und Wind-Rendering lesen diesen Zustand; Wolken- und Meteorupdates erhalten Sichtbarkeitsparameter. Die Windberechnung bleibt vom Simulationszustand abhängig. Die neuen Tests vergleichen die vier Funktionskörper nach Rückübersetzung der Einstellungszugriffe und prüfen Wetterbedienelemente im Browser.


V1.48.14.12: Performanceprofil und Dashboard-Schalter werden explizit übergeben. Bitmap-Cache erhält Aktivierung und Fehler-Callback. Diagnostik bleibt an Live-Messwerte gekoppelt; SVG- und Feedback-DOM bleiben bewusst bestehen.
