# Bildertour für den Besitzer

`build_page.py <manifest.json> <outdir> [ct_base]` baut eine Seite (HTML plus Bilder als JPEG, höchstens 1600 px breit)
aus echten Spielbildern der crawltest-Skripte. Im Manifest steht je Abschnitt ein Titel, ein Satz Einleitung und die
Bilder mit deutscher Bildunterschrift und Quelle (`skript · shot`); `{ct}` im Pfad wird durch `ct_base` ersetzt (ein Ordner
mit einer Ausgabe je Skript). Fehlende Bilder meldet das Skript auf stderr. Die letzte Zeile der Ausgabe ist die
`files`-Zuordnung für die Veröffentlichung als Artifact.

Seite: dunkle Studio-Optik (Glühbirnen-Leiste, Bebas Neue für Titel, Inter für Text), Abschnitte als Navigation oben,
Raster mit einer Spalte auf dem Handy, Bildansicht mit Wischen und Pfeiltasten.
