# Architekturübersicht

Die Anwendung besteht aus einem HTML-Dokument mit CSS, statischem SVG und einem JavaScript-Block. initializeChristmasWindow kapselt den Anwendungszustand; initializeApplication bindet Bedienelemente und startet requestAnimationFrame.

COLORS enthält die zentrale Palette. Figuren werden über spezialisierte create-Funktionen erzeugt (Mary, Joseph, Shepherd, Tiere). Pose-Funktionen aktualisieren die Figuren, etwa updateShepherdLegPose, updateShepherdStaffPose und updateActorSecondaryPose. Der interactionController koordiniert Interaktionen; updateInteractionPose verarbeitet Reaktionen. animationScheduler steuert Subsysteme; bitmapCache verwaltet gerasterte Ebenen. performanceMonitor erfasst Laufzeitmesswerte. Die detailliertere Quellnavigation steht im eingebetteten DEVELOPER GUIDE.

Tests und Referenz liegen ausserhalb der HTML-Datei und werden im Betrieb nicht benötigt.

## Architekturentscheidungen und technische Schulden

Bewusste Entscheidungen: Offline-Einzeldatei, SVG-Zeichenreihenfolge, Zufallsreihenfolge, positionsbasierte Hot-Path-Parameter und ausgewählte Geometrieliterale beibehalten. DOM-IDs, Ereignissemantik und CSV-Schema sind stabile Schnittstellen.

Offene technische Schulden: UI-Werte werden weiterhin an Orchestrierungsgrenzen gelesen. collectPerformanceRow liest live Simulationszustand und DOM-Ressourcen, erhält das Profil aber explizit. Eine Entkopplung ist optional und muss auf Verhaltens- und Performancefolgen geprüft werden.

V1.48.14.8: updateAngelPoses erhält fünf typisierte Einstellungen von updateAngelsAndDust. Der Interaktionszustand bleibt eine indirekte Abhängigkeit.

V1.48.14.9: WindSettings ist ein privater, vor jedem Frame und bei UI-Invalidierung sowie Wetterbefehlen aktualisierter Snapshot. Windberechnung und Wind-Rendering lesen diesen Zustand; Wolken- und Meteorupdates erhalten Sichtbarkeitsparameter. Die Windberechnung bleibt vom Simulationszustand abhängig. Die neuen Tests vergleichen die vier Funktionskörper nach Rückübersetzung der Einstellungszugriffe und prüfen Wetterbedienelemente im Browser.


V1.48.14.10: Lokale Beleuchtung erhält einen typisierten Snapshot pro updateActors-Aufruf. Route, Umgebungslicht, Heiligenscheine und Lichtstaub werden explizit übergeben. SVG-Rendering und Simulationszustand bleiben unverändert gekoppelt.


Interaction scheduling and family pose functions now receive explicit automatic-event, reaction and halo inputs. The dispatcher still reads UI controls; manual feedback remains coupled to the DOM.


V1.48.14.12: Performanceprofil und Dashboard-Schalter werden explizit übergeben. Bitmap-Cache erhält Aktivierung und Fehler-Callback. Diagnostik bleibt an Live-Messwerte gekoppelt; SVG- und Feedback-DOM bleiben bewusst bestehen.

V1.48.14.13: Keine Architekturänderung. Experimenteller SVG-Zustandsvergleich noch nicht als Freigabenachweis geeignet.
