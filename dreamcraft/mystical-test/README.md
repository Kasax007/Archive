# Prüfstand für Mystical Agriculture (Server-Tests ohne Client)

Der Autor der Fabric-Ports lädt nur noch für Minecraft 26.4 hoch. Zieht das Pack um, muss dieselbe Prüfung noch einmal laufen. Dafür liegt
hier der Prüfstand vom 23./24.12.2026.

| Datei | Was |
| --- | --- |
| `bench/` | Kleine Test-Mod (nur auf dem Testserver): Befehl `/ma KLASSE [args]` lädt eine Testklasse und führt sie aus. `T.java` ist die Grundlage aller Tests (Blöcke setzen, klicken, Tick abwarten, `check(…)`), `Bot.java` ein echter Spieler ohne Client |
| `tests/M.java` | Hilfen für Mystical Agriculture (Energie, Upgrades, Menüs) |
| `tests/Walk.java` | Die ganze Quest-Reihe wie ein Spieler: Erze abbauen, jedes Item mit Klicks bauen, Altar, Pflanzen. `main`, `side`, `tables` oder `all` |
| `tests/Recipes.java`, `Facts.java`, `PackFiles.java` | Alle Rezepte; Zahlen für die Quest-Texte; stimmen die Dateien des Packs? |
| `tests/Ores.java` | Erze je neuem Chunk in allen Dimensionen |
| `tests/Crops.java`, `Farmland.java`, `Gaps.java` | Ernte, Ertrag, Wachstum auf jedem Boden (auch dem gedüngten von Farming for Blockheads), Erntemaschine |
| `tests/Load.java` | Rechenzeit und Speicher: 800 Pflanzen, 1.000 Beschleuniger, 50 Maschinen, ein ganzer Spieltag |
| `tests/Canary.java` | Welt vor und nach dem Einbau der Mods vergleichen |
| `tools/run.py` | Startet den Testserver und spielt eine Liste ab: Konsolenbefehle, `@test KLASSE`, `@restart`, `@mods on` oder `off`, `@wait`, `@mem` |

- **Aufbau:** Ein Ordner mit `srv/` (entpacktes Server-Pack, `eula=true`), `jars/` (die neuen Mods), `tools/classes/` (kompilierte Tests),
  `tools/matest.jar` (kompilierte Test-Mod mit `fabric.mod.json`). Umgebungsvariable `MA_BENCH` zeigt auf den Ordner.
- **Kompilieren:** `javac` mit Minecraft, Fabric API und den geprüften Mods im Klassenpfad (die entpackten Jars aus
  `srv/.fabric/processedMods` genügen). Erst `bench/`, dann `tests/`.
- **Reihenfolge, die sich bewährt hat:** Recipes, Ores, Facts, Walk, Crops, Load, Canary. Zu jeder Korrektur gehört ein Lauf mit
  ausgeschaltetem Schalter (`config/questsicons/pack_options.json`): Er muss rot sein, sonst prüft der Test nichts.
- **Die Korrekturen selbst** prüfen die Unit-Tests von Quest Icons (`MysticalAgricultureTest`).
- **Fallen:** Fast Item Frames setzt einen Rahmen erst als Wesen und macht einen Tick später einen Block daraus: vor dem Zugriff einige
  Ticks warten. Der Bot steht ohne Client da, deshalb kommen Meldungen wie „should be loaded“ von Client-Klassen; sie sind harmlos.
