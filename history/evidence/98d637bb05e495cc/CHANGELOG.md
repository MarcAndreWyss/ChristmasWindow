# V1.48.14.7

- Übergeordnete Entwicklerkommentare nach Architekturentscheidungen, technischen Schulden, Regeln, Einschränkungen und Validierungsstatus gegliedert.
- Veraltete Funktionsreferenz und Beschreibung der UI korrigiert.
- Externe Dokumentation abgeglichen; Regressionstest ignoriert nur die beiden führenden Dokumentationsblöcke und die Versionsnummer. Referenz unverändert.
- Keine Änderung an ausführbarer Logik ausser Versionsnummer. Langzeittests noch offen.

# V1.48.14.6

- HTML: ausschliesslich APP_VERSION von 1.48.14.5 auf 1.48.14.6 geändert.
- Unveränderte V1.48.14.5 als Referenz beigelegt.
- Sechs neue Testmodule, gemeinsame Browser-Hilfsfunktionen und Test-Runner.
- Installationsanleitung, Entwicklungsrichtlinien, Architekturübersicht und Testbericht.
- Offen: historischer Animationsvergleich, Compiler-API-Audit, visuelle Regression, Langzeitmessung.

## V1.48.14.8
- Engelsanimation: fünf UI-Werte als typisierter Snapshot am Aufrufort; Bewegungsformeln unverändert.
- Gezielter Quellvergleich gegen V1.48.14.7 ergänzt.

## V1.48.14.9

- Wind-Einstellungen als typisierter Frame-Snapshot; Wolken und Meteore mit expliziten Sichtbarkeitsparametern.
- Neue gezielte Wettertests, Referenz V1.48.14.8 zusätzlich archiviert.
- Keine beabsichtigte Änderung an Bewegungsformeln, Farben oder Zufallsreihenfolge.


V1.48.14.10: Lokale Beleuchtung erhält einen typisierten Snapshot pro updateActors-Aufruf. Route, Umgebungslicht, Heiligenscheine und Lichtstaub werden explizit übergeben. SVG-Rendering und Simulationszustand bleiben unverändert gekoppelt.


V1.48.14.11: Decouple interaction scheduling and Mary, Joseph and infant pose functions from direct control reads. Preserve reaction formulas and manual feedback.


V1.48.14.12: Performanceprofil und Dashboard-Schalter werden explizit übergeben. Bitmap-Cache erhält Aktivierung und Fehler-Callback. Diagnostik bleibt an Live-Messwerte gekoppelt; SVG- und Feedback-DOM bleiben bewusst bestehen.

## V1.48.14.13
- Nur Versionsnummer im HTML geändert. Experimenteller verhaltensbasierter Regressionstest; Reproduzierbarkeit noch offen. Tatsächliche Ergebnisse im Testbericht.
