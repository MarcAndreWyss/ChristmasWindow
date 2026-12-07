# Entwicklungsrichtlinien

Verbindlich bleiben die eingebetteten DEVELOPMENT RULES und der DEVELOPER GUIDE in der HTML-Datei. Diese nicht durch die Kurzfassung ersetzen.

Standalone-HTML ohne Laufzeitabhängigkeiten; Tests ausserhalb der Anwendung. Englische Bezeichner und Kommentare, UI-Texte im Sprachkatalog. JSDoc, zentrale Farbpalette, SVG-Zeichenreihenfolge und sparsame DOM-Zugriffe beibehalten. TypeScript 5.8.3 mit strict, noUnusedLocals und noUnusedParameters. Die zusätzlich geforderte Compiler-API-Prüfung und die ursprünglichen externen Release-Audits fehlen noch.

Vor Freigabe Tests ausführen, Ergebnisse dokumentieren, visuell prüfen. Referenzen nur nach bewusstem Review aktualisieren. Historische V1.26 ist nicht verfügbar; V1.48.14.5 dient als neue technische Vergleichsbasis, nicht als Nachweis korrekter Bewegungen.

Aktuelle Prüfergebnisse stehen ausschliesslich im Testbericht; historische Änderungen im CHANGELOG. Fehlende Prüfungen explizit als offen ausweisen.

V1.48.14.10: WindSettings ist ein privater, vor jedem Frame und bei UI-Invalidierung sowie Wetterbefehlen aktualisierter Snapshot. Windberechnung und Wind-Rendering lesen diesen Zustand; Wolken- und Meteorupdates erhalten Sichtbarkeitsparameter. Die Windberechnung bleibt vom Simulationszustand abhängig. Die neuen Tests vergleichen die vier Funktionskörper nach Rückübersetzung der Einstellungszugriffe und prüfen Wetterbedienelemente im Browser.

V1.48.14.10: Neue Tests test_lighting_settings.py und test_lighting_browser.py; Ergebnisse und Grenzen siehe test-report.txt.


Run test_interaction_settings.py to verify the four interaction functions have no direct control reads.


V1.48.14.12: Performanceprofil und Dashboard-Schalter werden explizit übergeben. Bitmap-Cache erhält Aktivierung und Fehler-Callback. Diagnostik bleibt an Live-Messwerte gekoppelt; SVG- und Feedback-DOM bleiben bewusst bestehen.

V1.48.14.13: Der neue SVG-Vergleich ist experimentell; fehlgeschlagene Vergleiche nicht durch Aktualisierung der Referenz unterdrücken.
