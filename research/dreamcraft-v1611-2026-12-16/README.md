# Dreamcraft V1.6.11 (16.12.2026): Crafting-Fixes und erster Pflicht-Release-Check

**Anlass (Prio 1 vom Nutzer):** Ein Spieler legte Holz ins Crafting-Feld im Inventar, und die Bretter erschienen nicht.
Der Nutzer schrieb dazu: „wenn Problem, dann fixen und hochladen und große Testliste bauen vor neuen Versionsreleasen ab
in Zukunft.“

- **Nachgestellt:** Normales Holz funktionierte schon in V1.6.10, im Einzelspieler und auf dem Server-Pack.
- **Gefunden und behoben:**
  - Die verkohlten und versengten Stämme und Hölzer von The Graveyard hatten kein Bretter-Rezept. Behoben mit Beach
    Craft 3.4.13.
  - Die Knochenstäbe von The Graveyard ließen sich nie craften. Behoben mit `config/nerb-server.json5`.
- **Details:** `../../dokumentation/01_dreamcraft.md`, Abschnitt V1.6.11.

## Release-Check (`tools/dctest/release_check.py` im Modpack-Repo)

Der Check lief auf den Zips des Probelaufs. Diese unterschieden sich vom Upload nur in einer Zeile des Manifests:
- Beach Craft hatte noch die Platzhalter-ID 10350877 statt 10356216.
- Der Testclient lief trotzdem schon mit der Jar 3.4.13, denn eigene Mods nimmt der Check aus dem Jar-Ordner.
- Der Server-Pack war Eintrag für Eintrag gleich (gleiche CRCs).

| Lauf | Ergebnis | Datei |
| --- | --- | --- |
| 1: Einzelspieler-Crafting, Kochtisch, Kisten, Server | 21 + 1 + 2 Prüfungen PASS; Server-Start FAIL, weil das Skript Java 21 aus `JAVA_HOME` nahm (behoben: `java()` nimmt nur ein Java 25). Der Bericht zeigt die Client-Zeilen doppelt (behoben: `scene()` liest nur noch das `latest.log`). | `release_check_lauf1_client.md` |
| 2: nur Server (`--only server`) | 22/22 PASS: Start mit neuer Welt, Neustart, Datenpaket des Packs aktiv, Beitritt, 18 Crafting-Prüfungen auf dem Server | `release_check_lauf2_server.md` |

Zusammen sind es 46 Prüfungen, alle PASS. Im Einzelspieler wurden zusätzlich durchlaufen:
- alle 10.116 Crafting-Rezepte, 0 nicht gefunden;
- alle 159 Stämme; nur zwei Übergangsstämme von BetterNether sind ohne Ergebnis, und das ist so gewollt;
- alle 54 Bretter.

Bilder: `01`–`04_*.jpg`. Zu sehen sind ein Stamm und ein verkohlter Stamm im 2×2-Feld, im Einzelspieler und auf dem
Server, und der weiße Knochenstab im 3×3-Feld auf dem Server.

Im Server-Log steht einmal „Couldn't load structure nova_structures:tavern/tavern_event_farm_jungle“. Die Meldung kam
schon in früheren Testläufen vor (V1.6.10 und davor). Sie ist also nicht neu; die Ursache ist noch nicht untersucht.

## Dateien auf CurseForge

- Beach Craft 3.4.13: 10356216 (hochgeladen 14:21 UTC, freigegeben 14:27 UTC).
- Dreamcraft V1.6.11: Client 10356649 (hochgeladen 14:48 UTC, freigegeben 14:58 UTC) und Server-Pack 10356652
  (hochgeladen 14:48 UTC, freigegeben 15:03 UTC).
