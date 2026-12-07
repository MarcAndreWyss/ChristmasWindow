# Entwicklungsrichtlinien

Verbindlich bleiben die eingebetteten DEVELOPMENT RULES und der DEVELOPER GUIDE in der HTML-Datei. Diese nicht durch die Kurzfassung ersetzen.

Standalone-HTML ohne Laufzeitabhängigkeiten; Tests ausserhalb der Anwendung. Englische Bezeichner und Kommentare, UI-Texte im Sprachkatalog. JSDoc, zentrale Farbpalette, SVG-Zeichenreihenfolge und sparsame DOM-Zugriffe beibehalten. TypeScript 5.8.3 mit strict, noUnusedLocals und noUnusedParameters. Die zusätzlich geforderte Compiler-API-Prüfung und die ursprünglichen externen Release-Audits fehlen noch.

Vor Freigabe Tests ausführen, Ergebnisse dokumentieren, visuell prüfen. Referenzen nur nach bewusstem Review aktualisieren. Historische V1.26 ist nicht verfügbar; V1.48.14.5 dient als neue technische Vergleichsbasis, nicht als Nachweis korrekter Bewegungen.

Aktuelle Prüfergebnisse stehen ausschliesslich im Testbericht; historische Änderungen im CHANGELOG. Fehlende Prüfungen explizit als offen ausweisen.
