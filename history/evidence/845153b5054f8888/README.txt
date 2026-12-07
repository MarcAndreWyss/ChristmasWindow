Animationslabor – Entwicklertests V1.46.115
Voraussetzungen: Python 3 und Node.js (getestet mit 22). TypeScript für Freigabeprüfung und Komplexitätsanalyse (npm install typescript im Testordner oder NODE_PATH auf globale Installation setzen).
Aufruf aus dem entpackten Ordner:
python test_animationslabor.py ../animationslabor_v1_46_115.html ../animationslabor_v1_46_98.html
node analyze_complexity.cjs ../animationslabor_v1_46_115.html complexity.csv
Baseline und Kandidat sind explizite Pfade; bei beabsichtigten visuellen Änderungen muss die Baseline bewusst aktualisiert werden. Ohne Baseline ist die Freigabe nicht möglich.
Die Vergleichstests verwenden isolierte Funktionen und simulierte SVG-Operationen. Beleuchtung: vorbereitete Ressourcen, simulierte Lichtquellen und Cache-Zugriffe. Gelände: drei simulierte Weggeometrien. Farben: Identität, Wert und Häufigkeit, nicht textliche Reihenfolge. Extraktion ist an aktuelle Funktionsnamen und Formatierung gebunden. Kein vollständiger Vergleich der dynamischen Figuren- und Gebäudeerzeugung, keine Abdeckungsmessung. Kognitive Komplexität ist eine Näherung, keine SonarQube-Metrik.

V1.46.115: TypeScript ist jetzt auch für die Freigabeprüfung erforderlich (getestet mit 5.8.3). tsc muss im PATH oder lokal unter node_modules/typescript verfügbar sein. Aufruf:
python test_animationslabor.py ../animationslabor_v1_46_115.html ../animationslabor_v1_46_98.html
Die Baseline ist für die Freigabe obligatorisch. Compilerfehler, ungenutzte lokale Variablen/Parameter und @ts-ignore, @ts-nocheck, @ts-expect-error führen zu einem Fehlerstatus. Keine vollständige Prüfung auf any-Typen. strict-report.txt enthält die rein analytischen Diagnosen mit --strict; diese sind noch kein Freigabekriterium. Die Zeilen beziehen sich auf den extrahierten JavaScript-Block (inklusive führender Leerzeile).

V1.46.115: CSS-Kommentare werden beim Strukturvergleich ignoriert; SVG bleibt bytegenau geprüft. Der Konfigurations-Extraktor akzeptiert die neue SUBSECTION-Überschrift. strict-report.txt stammt aus V1.46.113 und dient nur als historische Referenz.
