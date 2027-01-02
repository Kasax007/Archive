# Dreamcraft 26.3 – Projektgedächtnis

Stand 2.11.2026. Auftrag: Modpack **Dreamcraft [FABRIC]** (CurseForge 545167, Slug `dreamcraft-new`) samt Server-Pack
von 1.20.1 V4 auf **Minecraft 26.3** bringen, eigenes Quest-System, Raft-Mod portieren und erweitern, Beschreibungen,
TikTok. Plan und Haken: `dreamcraft/PLAN.md`.

## Projekte und Repos

| Was | Wo | CurseForge |
| --- | --- | --- |
| Modpack-Quelle (Overrides, Quests, Menü, Tools, Beschreibung) | `Kasax007/Modpack-Development`, Branch `26.3` | Modpack 545167 |
| Quest Icons (Quest-System im FTB-Quests-Stil + Icons) | `Kasax007/Kasax_Quests_Items_Mod-1.19.2`, Branches `26.3` und `26.2` | 690531, Datei 9402494 (1.0.0+26.3), 9409345 (1.0.1+26.3), 9415031 (1.0.2+26.3), 9429010 (1.1.0+26.3, Dream Star); 1.2.0 (FTB-Import): 9499549 (26.3) / 9499550 (26.2); 1.3.0 (470 Icons, Editor ohne SNBT): 9501059 (26.3) / 9501060 (26.2); Ports 1.3.0 (8.11., je Branch `port/<v>`): 9506691 (Fabric 1.21.1), 9506692 (NeoForge 1.21.1), 9506693 (Fabric 1.21.11), 9506695 (Fabric 26.1.2), 9506696 (Forge 1.20.1), 9506697 (Fabric 1.20.1) |
| Raft-Mod, auf CurseForge **„Beach Craft“** | `Kasax007/Kasax_Raft_Mod`, Branch `26.3` | 1010922, Datei 9402661 (2.0.0+26.3), 9408472 (2.0.1+26.3), 9431301 (3.0.0+26.3), 9474711 (3.1.0+26.3), 9506698 (3.2.0+26.3), 9506700 (3.2.0+1.21.1, Branch `port/1.21.1`), 9507188 (3.3.0+26.3, Cozy/Küche/Ausrüstung), 9509049 (3.3.0+1.21.1, alles aus 3.3; Regal und Speer eigene Umsetzungen), 9512111 (3.4.0+26.3, Feedback-Update; Modrinth 6CXKC0qX), 9518456 (3.4.0+1.21.1; Modrinth uFzX7PJH; freigegeben 8.11.) |
| TikTok und Werkzeuge | `Archive/dreamcraft/tiktok` (v2 mit Shadern) | – |
| Beach-Craft-Review und Prüfbericht | `Archive/beachcraft/review` | – |
| Beach-Craft-3.0-Doku „Tides of the Deep“ (18:35, nur Fassung mit Untertiteln + Musik) | `Archive/beachcraft/documentary`, Rohmaterial `footage/bc3` | – |
| Modpack-Dateien | | V1: 9403038 (+ Server-Pack). V1.1: 9408516, Server-Pack 9408519 (Beach Craft 2.0.1, Quests korrigiert). V1.2: 9409459, Server-Pack 9409463 (Menü-Fixes, ohne JER). V1.2.1: 9415062, Server-Pack 9415063 (Quest-Buch-Klick-Hotfix). V1.3: 9431378, Server-Pack 9431379 (Beach Craft 3.0.0, Tamagotchi 1.2.0 = 9431312, Dream Star, 328 Quests)  V1.4: 9475197, Server-Pack 9475219 (Beach Craft 3.1.0 = 9474711, Upgraded Iron Chests, 348 Quests). V1.4.1: 9487507, Server-Pack 9487509 (Menü-Fix). V1.4.2: 9499392, Server-Pack 9499399 (Bisect-Config, Changelog nur „Bug fixes“). V1.4.3: 9500352, Server-Pack 9500367 (Inventar, WorldEdit-Hacke). V1.5: 9507488, Server-Pack 9507490 (Beach Craft 3.3.0, Tamacraft 1.3.0, Quest Icons 1.3.0, Island Life, 369 Quests). V1.5.1: 9508556, Server-Pack 9508559 (pack_edit_mode=false, „Bug fixes“, freigegeben 8.11. 12:02 UTC). V1.6: 9512605, Server-Pack 9512608 (Beach Craft 3.4.0, Quest „Tackle Box“; Modrinth ltyw0nwK; freigegeben 8.11. 17:02 UTC). |

- FTB Quests gibt es für 26.2 und 26.3 nicht (neueste Datei 26.1.2.10 vom 5.11., nur NeoForge). Seit Quest Icons 1.2.0
  holt `/quests import ftbquests` FTB-Bücher herüber. Das Quest-System steckt in Quest Icons: Buch mit Taste J,
  SNBT-Dateien in `config/questsicons/quests`, Befehle `/quests` (open, reload, complete, reset, team).
- Die Storyline wird erzeugt mit `tools/dc_quests.py` und `dc_quests_raft.py` im Modpack-Repo, mit 13 Kapiteln und
  über 160 Quests. Die IDs sind FNV-1a-Hashes, also stabil.
- Das Raft-Kapitel heißt „6. The Endless Sea“. Das Portal ist inzwischen machbar: Treibholz wächst an
  Overworld-Stränden, ein Craft ergibt 4 Rahmen, Ringe gibt es in Schiffswrack-, Schatz- und Ruinen-Loot.

## Pack-Technik

- **Basis:** Minecraft 26.3, Fabric Loader 0.20.1, Java 25. 250 CurseForge-Mods plus Quest Icons plus Beach Craft.
- **Build:** `tools/mkpack.py V1 <QuestIcons-Datei> [<BeachCraft-Datei>]` erzeugt das Client-Zip (`manifest.json`,
  `overrides`) und den Server-Pack. Der Server-Pack enthält `start.sh` / `start.bat` mit EULA-Prüfung, `server.properties`
  und `fabric-server-launch.jar`.
- **Entfernte Mods:** stehen mit Grund in `pack/removed.md`. Das waren vor allem Mixin-Konflikte beim frühen Laden
  (FrozenLib, ModernFix-mVUS, SpectreLib) und Registry-Fehler auf dem Server (MCPitanLib, Enhanced Quarries).
  REI wurde durch JEI ersetzt.
- **Menü:** FancyMenu-v3-Layouts `title_screen_dreamcraft_1..8` (zufälliger Hintergrund) und der Drippy-Ladebildschirm.
  Die Welcome-Screens von BetterX und Terralith sind ausgeschaltet.
- **Bekannte harmlose Logs:** In Dungeons and Taverns lassen sich zwei Vorlagen nicht laden (Tippfehler im Mod:
  `axys`, `chisled_polished_blackstone`). Die Teile fehlen dann einfach, das Spiel stürzt nicht ab.
- **Subtle Effects:** Partyhüte und kreisende Kopf-Kopien (unter Iris auch schwebend) sind das Easter Egg der Mod
  (`enableEasterEggs`). Für Spieler kommt es nur an Halloween (31.10.) und am Geburtstag der Mod (3.–5.10.,
  `HolidayHelper`). In einem Dev-Start (`ConfigApiJava.platform().isDev()`, also im Test-Harness) ist es immer an.
  Die frühere Notiz „2. November“ war dieser Harness-Effekt (geprüft 16.12.). Im Test-Client steht deshalb
  `enableEasterEggs = false` in `tools/dctest/build/run/client/config/subtle_effects/general.toml` (nicht im Repo,
  in einem neuen Container wieder setzen).

## Testen (Container)

- **Client-Gametest-Projekt:** `/home/user/dctest`, die Quelle liegt im Modpack-Repo unter `tools/dctest`. Szenen sind
  boot, smoke, quests und film. Die Pack-Mods und -Configs liegen in `build/run/client`.
- **`KeyFix`:** füllt fehlende Tastenbelegungen im Gametest auf.
- **Filmen:** `sh ./gradlew runPack -Pxmx=5G -Pscene=film -Pshots=a,b -Pout=$SP/film [-Prd=12] [-Pnostills=1]`.
  Mehr als 6 GB Heap führte einmal zum SIGKILL.
- **Speicherleck der Fabric-Gametest-API (6.0.11):** `takeScreenshot` gibt das `NativeImage` nie frei, also 8 MB pro
  Bild bei 1080×1920. Nach rund 600 Bildern hat der OOM-Killer den Client beendet (Grenze etwa 13 GB RSS, mit und
  ohne Shader). Behoben mit `mixin/ScreenshotLeakMixin` im Harness: Er schließt das Bild nach dem Speichern.
  Trotzdem filmt `$SP/bc_batches.sh` in Batches zu 5–7 Shots, eine JVM pro Batch.
- **26.3 nutzt SDL statt GLFW:** Maustaste 1 ist dort LINKS, rechts ist 3. Das gilt auch für `MouseButtonEvent.button()`
  in eigenen Screens: Quest Icons 1.0.1 prüfte noch `button == 0`, ein Linksklick verschob nur die Karte (Spieler im
  Discord konnten keine Quests öffnen/abhaken). Fix in 1.0.2 mit `InputConstants.MOUSE_BUTTON_LEFT/RIGHT/MIDDLE`.
  Eigene GUIs immer mit echten Klicks testen (`setCursorPos` + `pressMouse(InputConstants.MOUSE_BUTTON_LEFT)`), nicht
  nur per Methodenaufruf. `pressMouse(1)` hat deshalb Blöcke
  abgebaut (Truhe zerbrochen). Klicks immer über die Tastenbelegung auslösen: `pressKey(o -> o.keyUse)` bzw.
  `holdKey(o -> o.keyAttack)`.
- **Shader:** Iris + Complementary Reimagined r5.9.3 (`run/client/shaderpacks`, `config/iris.properties`
  `enableShaders`). Auf llvmpipe dauert ein Bild 5–7 s. Das End mit Shadern blieb hängen (Server verhungert).
- **Minikarte:** Für Aufnahmen mit HUD steht in `config/xaero/minimap/profiles/default.cfg` `display_minimap = false`.
- **Film-Takt:** Der integrierte Server tickt in Echtzeit weiter, während ein Bild 0,5–2 s braucht. Serverseitige
  Abläufe (Öfen, Wachstum, Treibgut, Portal) laufen pro Filmsekunde deshalb 3–5-mal schneller. Dinge, die man sehen
  soll, erst im Shot starten (z. B. Setzling bei Tick 1 setzen, Treibgut laufend nachspawnen).
- **Kamera hinter dem Spieler:** Mit `tp … facing <Ziel>` landet das Ziel genau hinter der Figur. Besser seitlich
  versetzt stellen und geradeaus schauen lassen.
- **Koordinaten:** Nie `"%d.5"` formatieren, das ergibt bei negativen Werten einen halben Block daneben. Stattdessen
  `%.1f` mit `+0.5`.
- **Raft-Dimension:** Sie nutzt die Geländeform der Oberwelt mit Meeresspiegel 100, deshalb stehen dort große
  Steinmassive. `BcShots.sea()` sucht über die Basishöhen offenes Meer für die Bühnen.
- **Review-Shots:** `BcShots.java` (`bc_*`). Die meisten spielen auf einer 13×13-Floß-Bühne in `raft:raftdim`, eine
  Bühne alle 200 Blöcke ab x=3000.
- **Shots im Meer:** Der Seed `dreamcraft-film` startet im Ozean. Für Szenen an Land deshalb `findLand()`
  verwenden; es sucht über die Basis-Höhen des Generators trockenes, flaches Land.
- **Luftaufnahmen:** Den Spieler auf einen Barriere-Block stellen. Fliegen per Abilities hat nicht gehalten.
- **Server:** `tools/srv.sh` startet einen Test-Server. Chunky lief in allen Dimensionen inklusive `raft:raftdim`
  ohne Fehler.

## Wie Spieler das Pack bekommen (Produktiv-Test)

- **Warum:** Der Loom-Gametest ist eine Entwicklungsumgebung. Nur ein echter Launcher-Start zeigt, was Spieler sehen.
  Werkzeuge in `Modpack-Development/tools/prodtest`:
  - `cf_install.py` lädt das Pack und jede Manifest-Datei von CurseForge.
  - `launch.py` startet Fabric produktiv.
  - `xin.py` sendet Klicks und Tasten, `xwin.py` ändert die Fenstergröße.
- **Vor jedem Pack-Upload:**
  - Installieren wie ein Launcher.
  - Hauptmenü bei 854×480, 1366×768 und 1920×1080 ansehen und jeden Button klicken.
  - Welt laden, Questbuch (J) öffnen.
  - Server-Pack aus der Zip starten.
- **Funde in V1.1, behoben in V1.2:**
  - Menü zu groß für kleine Fenster. Jetzt FancyMenu `autoscale` mit Basis 1920×1080 bei `setscale 2`.
  - Mods- und Rent-a-Server-Button ohne Aktion: `fresh_ids` vergab für dieselbe UUID verschiedene neue IDs.
  - Drippy-Balken weiß; der Vanilla-Balken ignoriert Farben, deshalb jetzt `drippy_vanilla_bar` mit `color`.
  - Shoulder Surfing startete in der Schulterkamera.
  - JER scheitert an BetterNether-Biomen und wurde entfernt.
  - In den Quests stand noch REI statt JEI.
- **Neue Datei auf CurseForge:** Sie ist erst nach rund 10 Minuten Prüfung herunterladbar. Erst dann ein Pack hochladen,
  das sie referenziert.
- **Beschreibungen:**
  - Als HTML in `docs/curseforge/description.html` jedes Repos, für die Quellcode-Ansicht des CurseForge-Editors.
  - Spoiler sind `<div class="spoiler">`.
  - Dreamcraft behält die BisectHosting-Grafiken (`bh_header`, `bh_promo`, `bh_1`…`bh_6`).
  - Quest Icons behält den Stil des Nutzers (Logo, „Made with love, sweat and tears“, Bisect-Banner, Abschnittsbilder).
  - Beach Craft hat ein eigenes Bisect-Banner `img/bisect.png`.
  - Für Beschreibungen gibt es keine API, der Nutzer fügt sie selbst ein.

## Beach Craft 3.0 (Nov 2026) – Aufbau und Lehren

- **Branch:** `Kasax_Raft_Mod` `3.0-dev` (Version 3.0.0+26.3), Spezifikation `docs/design/beachcraft3.md` (Abschnitt 14 =
  Abweichungen, gilt vor dem Plan). Inhalt: Inselwelt mit 12 Biomen, Story „Tides of the Deep“ (8 Kapitel, 4 Siegel,
  Tidewarden-Schlüssel, Boss Leviathan), 7 Story- und 12 Nebenstrukturen, 13 Kreaturen, Expeditionsfloß + 4 Boote,
  Tauchausrüstung, ~150 Bau-/Dekoblöcke, Guide Book „Seafarer's Almanac“, 95 überarbeitete 2.0-Texturen.
- **Module:** `net.kasax.raft.content.<modul>` (world, building, decor, shore, marine, voyage, diving, story, boss, guide)
  plus Strukturmodule (nur Daten). Jedes Modul hat eigene Ressourcen in `src/main/modules/<modul>/`, eigene Mixin-Config
  `raft-<modul>.mixins.json` und Python-Generatoren `tools/content/<modul>/gen.py`. Gradle `mergeResources` führt Lang,
  Tags und sounds.json zusammen; jede andere doppelte Datei bricht den Build ab.
- **Werkzeuge:** `tools/bclib` (assets.py 26.3-JSON, tex.py Pixel-Art, nbt.py Strukturvorlagen im 26.3-Format
  id/properties, preview.py isometrische Vorschau), `tools/bctest/run.sh <skript> <out>` = skriptbarer Client-Gametest
  (world/cmd/pcmd/settle/shot/count/sneakuse/esc/slot; `BC_JFR=` für Profiling), `$SP/ref/jc.sh` = schneller javac-Check
  unter dem gemeinsamen Lock `$SP/ref/build.lock`.
- **Gesamtdokumentation** (Deutsch, alle Projekte): `dokumentation/README.md` und Kapitel 01–08.
- **Lehren:**
  - 26.3/SDL: Maustasten links=1, Mitte=2, rechts=3 und Escape=41 – nie feste GLFW-Zahlen; GUIs mit echten Klicks testen.
  - Strukturvorlagen: Blöcke ohne `rotate()/mirror()`-Override (BaseEntityBlock mit FACING) drehen sich bei gedrehten
    Jigsaw-Starts nicht mit. Teppiche/Fackeln in überfluteten Strukturen werden weggespült (Items liegen herum).
  - Jigsaw-Start mit fester Höhe liegt 1 Block unter `start_height` (Ground-Level-Delta).
  - Dimension-Licht: `ambient_light` 0.0 + `ambient_light_color` #0a0a0a wie die Oberwelt, sonst ist alles immer hell.
    Vanilla hellt Wasser-Nebel nach ein paar Sekunden auf (Kanal-Skalierung) – Tiefsee-Nebel ohne Rotanteil wählen.
  - Spawns: Kreaturen-Dichte über Spawn-Kosten (Fabric `addMobCharge`), sonst füllen Korsaren/Wale/Mantas die Caps.
  - `/give` erzeugt zuerst ein Fake-Item: Despawn-Schutz im ENTITY_LOAD-Event muss Fake-Items (Alter 5999) auslassen.
  - Gametest-Rechner ist langsam (neues Gebiet 3–5 min bei rd 8, Oberwelt ähnlich): `rd 5`, Läufe bündeln.
  - Nutzungslimit: höchstens ein, wenn nötig zwei Subagenten (Wunsch des Nutzers, 4.11.); Arbeit vorher in WIP-Commits sichern.
  - Strukturen: Features eines Schritts laufen nach den Strukturen desselben Schritts, Features der Nachbar-Chunks
    auch noch später. Alles, was Blöcke setzt, braucht `raft:clear_of_structures` (ohne Höhe: `whole_column`).
    Strukturen überlappen ohne Schutz: Rang-Tags `raft:priority/*` (StructurePriority). Vor dem Release jede Struktur
    mit `bctest audit` prüfen (`scout`, `forceload add {x0:i} {z0:i} {x1:i} {z1:i}`, `audit`, `npcview`, `shotif`).
  - Wasser spült Spinnweben, Teppiche, Fackeln und Schädel weg: Items treiben dann herum (Fischerboot-Netze).
  - Doku-Filmen mit bctest (`rec`/`still`, Welt `saves/bcdoc`): nach `fill`/`setblock` und nach weiten Teleports ein
    `settle`, sonst zeigen Bilder alte Chunk-Meshes; `faceblock`+`use` nur innerhalb eines `rec`; in der dritten Person
    das Ziel seitlich legen (sonst hinter dem Kopf); die Raft-Dimension hat feste Tageszeit (Hängematte setzt nur den
    Spawn). Details und weitere Lehren: `beachcraft/documentary/README.md`.
- **Weitere Releases dieser Runde:** Quest Icons 1.0.2 (Klick-Hotfix, Datei 9415031) und 1.1.0 (Dream Star, Datei
  9429010); Dreamcraft V1.2.1 (9415062, Server 9415063). Am 4.11. mit Freigabe des Nutzers hochgeladen: Beach Craft 3.0.0
  (9431301), Tamagotchi 1.2.0 (9431312, direkt per CurseForge-API; Tag `v1.2.0` fehlt, Tag-Push geht aus der Sitzung
  nicht), Dreamcraft V1.3 (9431378, Server 9431379). Challenge Craft: Fixes nur auf
  Branch `bugcheck-2026-11` (Bericht `docs/BUGCHECK-2026-11.md`), keine Versionsänderung.

- **Testrunde (Aufgabe des Nutzers, Reminder Mo 9.11.2026 14:10 – am 9.11. abgearbeitet: alles Hochladbare ist online, V1.5/V1.6 getestet; Rest geht nur von Hand oder braucht Entscheidungen, siehe `dokumentation/08_offen_und_zu_testen.md` „Kurz“):** Werkzeuge im Repo
  Modpack-Development: `tools/qsource.py` (statisch: Quelle jedes Quest-Items; 292/298 gefunden, 6 per Mechanik/Code-Loot
  im Spiel prüfen), `tools/qrun_plan.py` + dctest-Szene `qrun` (alle 328 Quests im Spiel), Szene `bccheck` (Checkliste
  Beach Craft/Dreamcraft, BcCheck noch nicht kompiliert), `tools/prodtest/mk121.py` (Upgrade-Test V1.2.1 -> V1.3).
  Details: `tools/dctest/README.md`.

- **Stand 4.11. abends:** Challenge Craft Modpack v5 (Upgraded Iron Chests + Storage Drawers) gebaut – am 7.11. GESTRICHEN: Das Challenge-Craft-Pack bleibt Vanilla plus der Mod des Nutzers. Dreamcraft V1.4 in Arbeit: Upgraded Iron Chests + Kapitel „Quality of Life“ (344 Quests, 15 Kapitel). Beach Craft: Fixes + Doku v2 (Agent), Floß-Bau, Sounds/Musik, NPCs (je ein Agent, Worktrees /home/user/wt/*, Branches feature/*), danach Merge nach 26.3 und Release als 3.1.0.

- **Beach Craft 3.1.0+26.3 (5.11.):** Floß selbst bauen (Werft: Blöcke laufen beim Segeln weiter), Sounds und Musik (Kevin MacLeod, Credits im Jar und in der Beschreibung), 8 NPCs, dazu Tag/Nacht, Coral Temple, keine harten Kanten, neue Pflanzen und Deko. Gemergt nach 26.3 (cf5ceb8), Smoke-Test 15/15, nicht hochgeladen. Jar $SP/release_bc31/ ist von cf5ceb8 und muss vor dem Upload neu gebaut werden. Deck-Fix (Spieler landet nach Teleport, Login oder Dimensionswechsel auf dem Deck, nicht darunter) am 5.11. gemergt: 26.3 = e6b344b (darin auch 212c89e, Blumen auf jeder Palmen-/Dschungelinsel).
- **Testrunde 5.11.:** Quest-Prüflauf aller 344 Dreamcraft-Quests im Spiel bestanden (nach Harness-Fixes; Mutant-Zombie-Text ergänzt), Beach-Craft-Checks bestanden (Deck, Hängematte, Pets, Sounds, Dream Star, Strukturen). Offen: Boss-Heilung nach 30 s ohne Spieler nur im Code geprüft; echte Klicks im Quest-Buch, Server mit zwei Spielern. Ergebnisse stehen in `dokumentation/08_offen_und_zu_testen.md`.
- **Doku v2 (5.11.):** Agent filmt im Querformat mit 60 fps und Shadern (Material `footage/bc3v2`, Werkzeuge `beachcraft/documentary/v2`). Eine zweite Cloud-Sitzung (session_01Fk46dZfoCwmH5t6YA3jjnj) filmt NPC- und Floß-Szenen (n_*, r_*) und pusht sie ins Archiv. Nutzer will nur die Fassung mit Untertiteln und Musik, fürs Handy als Artefakt-Seite (720p, Teile unter 14 MB).

- **Doku v2 fertig (6.11.):** 21:27, 1080p60, in 13 Teilen im Archiv (`beachcraft/documentary/v2/`); Handy-Fassung
  (720p30, 202 MB, 15 Teile à 14 MB) auf der Artefakt-Seite https://claude.ai/artifact/K6LP4TwjmvqFpjuDqEiEoP.
- **Strukturprüfung 6.11.:** neues Werkzeug `bctest audit` (StructAudit: Block-für-Block-Vergleich mit den Vorlagen,
  Personen, Items). 95 Strukturen in 2 Welten: Ashen Forge voll Basalt (Voss in der Wand), Rig auf dem Sanctum,
  Bäume im Leuchtturm, Sand-Rechteck der Strandbar, u. a. Alles behoben im Branch `fix/structure-features`
  (Filter `raft:clear_of_structures`, `StructurePriority`, Ebenheit für Strandbar/Camp, Mindesttiefe Flugzeug,
  Netze, Heavy Core, Port Solace `max_distance_from_center` 104). Kontrolle: 0 Fremdblöcke, 36/36 Personen in
  Ordnung. Gemergt: 26.3 = 88ce4aa (gepusht). Release-Jar neu gebaut ($SP/release_bc31/, 6.11. 02:12), Server-Smoke-Test
  ok (0 Fehler, 256 Chunks Endless Sea). Bericht mit Bildern: Archiv `beachcraft/structure-check/`. 3.1.0 hochgeladen am 6.11.
  (Datei 9474711, mit Kai in allen drei Lagerarten), Dreamcraft V1.4 danach (9475197, Server-Pack 9475219). Alle drei
  Dateien am 6.11. nachmittags freigegeben (Download-Link antwortet mit 307).
- **Beschreibungen 6.11. (nachmittags):** Wunsch: die Doku in die Beach-Craft-Beschreibung, Text deutlich kürzer, mehr
  Grafiken. Neue Seite für 3.1 (26.3 = 2fa8947): 733 statt 8.256 Wörter, 25 Bilder aus `make_images31.py` (header_31,
  video.jpg, glance.png mit Zahlen aus dem Code, flow_start/flow_raft, Shader-Collagen `*_31.jpg`). Der Video-Block steht
  zwischen `<!-- VIDEO START -->` und `<!-- VIDEO END -->` mit dem Platzhalter `VIDEO_ID` (Player und Bild mit Link).
  Übergabeseite https://claude.ai/artifact/8ueVVjUpMDcYKjFBUNtdKL (`curseforge/delivery/build.py`): Kopier-Knöpfe für
  alle vier Beschreibungen; das Feld für den YouTube-Link setzt die ID ein, ohne Link fällt der Block weg; dazu Titel und
  Beschreibung für YouTube. Upload-Kit `beachcraft/documentary/v2/youtube.md`. Dateien im Chat: Limit erst 500, dann 400 MiB;
  die 1080p60-Doku (610 MiB) deshalb als HEVC neu kodiert (2 Pässe, 2250 kbit/s, 374 MiB, geliefert). Die alten 3.0-Bilder in `img/` erst
  löschen, wenn die neue Seite online ist. Offen beim Nutzer: Doku auf YouTube laden, Beschreibungen einfügen.
- **Großer Auftrag 7.11. abends (3 Agenten, Opus, high):** Nutzer: QI hochladen (erledigt: 26.3 = Datei 9499549,
  26.2 = 9499550), dann 1.21.1-Backports von Beach Craft, Tamagotchi und Quest Icons, designte Beschreibungen für
  Challenge Craft Mod + Modpack, Quest Icons für jede sinnvolle MC-Version, Outreach-Tool mit Gmail. Vorher QI 1.3.0
  mit sehr vielen Icons (ABC, Zahlen, Kommentar-Wünsche) und einem einfachen Ingame-Editor ohne SNBT („Not everyone
  can easily write SNBT“). Laufend: Agent A QI 1.3.0 (Icons + Picker + Editor, 26.3/26.2), Agent B Beach Craft
  `port/1.21.1`, Agent C Tamagotchi `port/1.21.1`. Danach: Challenge-Craft-Beschreibungen, QI-Backports (Versionen
  nach Modpack-Daten). Uploads erst nach Prüfung; öffentliche Uploads brauchen die Freigabe im Chat.
- **Outreach v2 (7.11.):** Seite 61GSVUCx8Z4BjonZtYFfpE Version 2: Freigeben → Senden über den Gmail-Connector des
  Nutzers (mcp Gmail send_message/create_draft; Argumente to[], subject, body, includeSignature, replyThreadId),
  „Alle senden“, Kopieren & Öffnen für Kommentare/Discord. E-Mail-Adressen nur in der privaten Datenbank (bei
  stop/no gelöscht). Challenge Craft (Mod 1508454, Modpack 1653698) wird jetzt bei Creatorn beworben (Vorlage E);
  Routine trig_01CCt95NzvUNE8aKqaNFs2oi entsprechend angepasst.
- **Outreach 9.11. (Montag):** `sync_page.py DB_DIR` holt Status/Sendedaten der Seite nach `targets.csv` (8.11.: 6
  gesendet, Gmail/Kopie/manuell). score.py: Creator mit Adresse nur hinter YouTubes Captcha-Knopf → `hold`; Quest Icons
  zählt jetzt auch für 26.2 (`config.json`); Modrinth-Packs bleiben `hold`, bis BC/QI/TG dort freigegeben sind
  (`modrinth_id` dann eintragen; am 9.11. nur Challenge Craft freigegeben); „raft“-Treffer in „Minecraft“ behoben.
  12 frei gewordene 26.2-Packs von Hand geprüft (WebFetch liest CurseForge-Seiten, Playwright/curl bekommen 403):
  alle `skip` mit Grund. Neue Entwürfe: Challenge Craft für eldor (~4.9K) und KIAN (~102K), Adressen nur in der DB.
- **Outreach-Großrunde 9.11.:** Nutzer: „2 reicht nicht … sooo viele creator … auch tiktok creator oder Instagram …
  Modpack Autoren mit packs >1k Downloads im letzten Monat“. 3 Agenten → 49 neue DB-Zeilen (Seite jetzt 76 Ziele):
  20 Challenge-/Dreamcraft-Creator, 20 Showcase-Creator (6 TikTok), 9 Packs (Better OneBlock, COBBLEVERSE, Dragon Mine Z,
  Slimes Adventure, Create And Space, Cobblemon Origins; 3 Modrinth-only auf hold). Instagram nicht lesbar (Login/429).
  Neu: `discover_wide.py` + `data/wide_cf_seeds.csv`, `tools/yt_*.py`, Vorlage F, tt-/ig-IDs. Routine trig_01CCt95…
  auf 10–20 Entwürfe/Tag umgestellt (≥4 CC/DC-Creator, ≥4 Showcase, ≥3 Packs). Empfehlung an den Nutzer: E-Mails in
  Portionen von 10–15 pro Tag senden. Brief für Agenten: `outreach/AGENT-BRIEF.md` (Fakten vor Wiederverwendung aktualisieren).
- **Dreamcraft V1.4.3 (in Arbeit, 7.11.):** Nutzer: WorldEdit-Wand Holzhacke statt Holzaxt; Inventar zu voll (lila
  Pfeile = IPN-Nachfüll-Symbole, NONE-Leiste = IPN-Profile), keine Wisch-Animation (Smooth Swapping), kein
  Slot-Highlight. Configs: `config/inventoryprofilesnext/inventoryprofiles.json` (Abschnitte ModSettings,
  GuiSettings, AutoRefillSettings), `config/smoothswapping.json` (toggle_mod false), `config/worldedit/
  worldedit.properties` (wand-item=minecraft\:wooden_hoe).
- **V1.4.2 Bisect-Config (7.11. abends):** Nutzer: „Bei meinem Modpack fehlt die bisectmod config … damit ich meine
  Provision erhalte!! Quick fix!! Nur ‚bug fixes‘ in den Changelog.“ Die Mod bhmenu war im Pack, die Config nie.
  Jetzt `pack/overrides/config/bhmenu/bhmenu.properties` mit partner_id 4395 und pack_id 19732 (aus Dreamcraft
  1.20.1). Challenge Craft hatte partner_id 4385 (falsch) – laut Nutzer (8.11.) ist die Partner-ID immer 4395, Challenge Craft hat bei Bisect die Pack-ID 27138; v4.1 (9507938, Server 9507939) trägt beides. **Jedes
  Pack braucht diese Config; bei neuen Packs immer mitliefern.** Upload: 9499392 / Server-Pack 9499399.
- **Quest Icons 1.2.0 (7.11.):** Wunsch „Quest-Icons machen wir 26.2 plus ein Import von Feedback Requests Feature“
  (als FTB-Quests-Import verstanden und so gemeldet). Agent baute `/quests import ftbquests [preview|run|merge]
  [Ordner]` (Bericht `config/questsicons/ftbquests-import-report.txt`, Backup in `config/questsicons/backups/`; liest
  1.20-SNBT, 1.21-SNBT mit lang und 26.1-JSON5) und portierte auf 26.2 (Branch `26.2`, Loader 0.18.4+). Tests: 16 JUnit,
  sechs echte Modpack-Bücher bis 4.978 Quests, Selbsttest 60/60 auf beiden Versionen, Produktiv-Server. Jars in
  `$SP/release_qi12/` (sha1 26.3 e8d50612…, 26.2 0f871056…), Metadaten `$SP/qi120_<v>_meta.json` (Spielversion 26.3 =
  17045, 26.2 = 16498). Beschreibung 1.2 (81919fa, `make_images_v3.py`) und neue Kurzbeschreibung auf der
  Übergabeseite (Version 7). **Upload offen:** Die Auto-Mode-Prüfung stoppte ihn zweimal („Create Public Surface“);
  der Nutzer muss ihn im Chat freigeben. Danach: Freigabe prüfen (307), Outreach-Holds für 26.2 lösen, Doku 02/08.
- **Outreach (7.11.):** Entscheidungen des Nutzers: Bisect-Banner bleiben oben, Name „Tamagotchi“ bleibt, Modrinth
  später, Quest Icons 26.2 + FTB-Quests-Import (Agent), Outreach ja. `Archive/outreach/` (discover.py, score.py,
  targets.csv, suppression.csv, drafts/, seed_page.py, page/). Freigabeseite mit Datenbank (nur Owner/Editor):
  https://claude.ai/artifact/61GSVUCx8Z4BjonZtYFfpE (25 Entwürfe: 19 bereit, 6 warten auf Modrinth/26.2).
  Werktags-Routine trig_01CCt95NzvUNE8aKqaNFs2oi (7:37 Uhr deutscher Zeit, in diese Sitzung): Status übernehmen,
  Mo/Do suchen, bis 5 neue Entwürfe, freitags KPIs. Nie selbst senden. E-Mails brauchen die Postanschrift des
  Nutzers (auf der Seite eintragen). Den Dreamcraft-Short gibt es schon auf YouTube (G-whF3xKTQ4, alte Fassung).
- **Wachstumsplan (7.11.):** Recherche zu CurseForge-Ranking, Optimierung, neuen Projekten und Outreach:
  `research/curseforge-wachstum-2026-11.md` (+ CSV), Seite https://claude.ai/artifact/PrjZuwcwu8HErjGgS6doef
  (`research/tools/build_growth.py`). Kern: Popularity ≈ Downloads der letzten 60–90 Tage; Suche nur Name +
  Summary; Modpack-Aufnahme ist der größte Hebel; Modrinth fehlt. Offene Entscheidungen beim Nutzer: Bisect-Banner
  nach unten (Regel vom 22.10.2026), Name „Tamagotchi“ (Bandai-Marke), neue Namen/Summaries in der Author Console.
- **V1.4.1 Menü-Fix (6.11. nachts):** Der Nutzer sah im Trailer, dass Singleplayer, Multiplayer, Options und Quit Game
  hinter dem lila Balken lagen (Vanilla-Knöpfe unter dem eigenen Bild-Element). Fix: `render_custom_elements_behind_vanilla
  = true` in allen 8 Titel-Layouts (Modpack-Development 20856ba), im Produktiv-Client geprüft. **mkpack.py baut aus
  `$SP/pack/overrides`, nicht aus dem Repo** – Änderungen dorthin kopieren. V1.4.1 hochgeladen am 7.11. um 7:31 Uhr
  deutscher Zeit: Client 9487507, Server-Pack 9487509. Trailer-Menü-Shot und Seitenbild erneuert.
- **Alle vier Seiten grafisch (6.11. abends):** Wunsch: Dreamcraft, Tamagotchi und Quest Icons „genauso super gestalten
  wie bei Beach Craft“. Zwei Agenten bauten sie, jede Seite mit eigener Optik und eigenem Bild-Generator, jede Zahl aus
  dem Code: Dreamcraft 21bf9e6 (`make_images_v14.py`, Traum-Stil der BisectHosting-Banner, 251 Mods, 348 Quests, 157
  neue Biome, Mod-Liste im Spoiler), Tamagotchi 9a3e063 und Quest Icons c0087b6 (je `make_images_v2.py`). Video-Blöcke:
  Dreamcraft-Trailer (0:44) und Tamagotchi-Showcase (2:03), beide Hochformat, iframe 405×720. Übergabeseite (gleicher
  Link) mit allen vier Vorschauen und einem YouTube-Feld je Video; Werkzeuge in `Archive/curseforge/delivery/`.
  Dreamcraft-Trailer v3: sagt „over three hundred quests“ (vorher 160), Endkarte aus den Shader-Clips, 44,2 s.
  x265 mit zwei Pässen: beide Pässe brauchen `-fps_mode passthrough`, sonst zählt der zweite mehr Bilder und der
  Encoder hängt am Ende (Datei ohne moov, unbrauchbar).
- **Film-Feedback 6.11. (vormittags):** Nutzer vermisste Anglerfisch, Containerschiff und das Crafting am Anfang
  (Ring/Energie aus Schiffswracks). Gewünscht waren neue Sounds für Mantarochen, Motor und Boss, sichtbares Eingraben der
  Krabbe, natürlichere Möwenschwärme und Aale sowie einen besseren Tauch-Clip. Mod (26.3 = 6097aca, gepusht):
  - Motor: Dauerschleife `block.raft_motor.run`, die mit der Geschwindigkeit lauter und höher wird, dazu
    `block.raft_motor.start`.
  - Manta: eigene Rufe.
  - Boss-Sounds mit mehr Präsenz (Mitten und Rauheit).
  - Möwen fliegen in einer V-Formation nach Rang, die sich weich dreht, in langen Bögen.
  - Muränen liegen waagerecht im Loch; Krabben graben sich 0,85 s lang mit Sand ein.
  - Neues bctest-Kommando `track` (Positionsdaten für Bewegungsmessung).
  Neuaufnahmen mit `v2/tools/runs3.py`: c_manta(2), c_moray (Ruinenwand mit Loch, Taucher), c_crab_dig,
  c_gulls(2-4, am besten c_gulls3 über offenem Meer), c_gull_peck, f_crops (Beete + Vogelscheuche auf eigenem Floß),
  r_motor, w_beach (Treibholz-Stumpf). Zweite Sitzung filmte Ring, Schmelzen, Crafting, Anglerfisch, Containerschiff
  und Tauchen. Film-Agent: doc.py-Fix (Vanilla-Dateien von raft-Events waren stumm), Motorschleife statt Basedrum,
  Flop-Ausdünnung. Release-Jar neu (6097aca), Server-Smoke ok.
- **Film-Werkzeug 6.11. abends (wichtig für jede künftige Aufnahme):**
  - `bctest rec` lief bis 26.3 c8da36f dreimal zu schnell. Ein Screenshot ließ das Spiel 2 Ticks laufen, während das
    Bild von der GPU kam. Seitdem hält `holdWorld` (TickRateManager + LocalPlayer) die Welt dabei an: ein Clip-Sekunde
    ist eine Spiel-Sekunde, und shot.json bekommt `"realtime": true`. doc.py liest den Faktor pro Clip (alt = 3).
  - Ein `cmd kill @e[...,distance=..]` des Servers läuft im Overworld-Spawn und erreichte die Floß-Dimension nie.
    Herbeigerufene Tiere häuften sich deshalb in bcdoc2 an. Immer `pcmd kill` (um den Spieler) nutzen;
    film2._kill tut das jetzt.
  - In Echtzeit neu gedreht: c_manta(2), c_moray, c_angler, c_crab_dig, c_gull_peck, c_gulls3/4.
  - Alle älteren Clips der Doku laufen noch dreifach schnell. Echtzeit-Neudreh nur auf Wunsch (großer Aufwand).

## Was der Nutzer will (hier gelernt)

- Ohne Rückfragen durcharbeiten; höchstens ein, wenn nötig zwei Subagenten (Wunsch vom 4.11.2026).
- Der CurseForge-Token ist seit 4.12.2026 ein Netzwerk-Secret der Default-Umgebung (Proxy setzt `X-Api-Token` für
  `minecraft.curseforge.com`); vorher lag er in `$SP/.cf_token`. Nie in Dateien, Commits oder Ausgaben.
- **Outreach-Ton (7.11.):** Nachrichten herzlich, freundlich, motivierend; Freude auf Antwort/Spielen zeigen; immer
  Hilfe anbieten. Nie „No pressure – I won't follow up more than once“, „One message only“, „This is a one-off
  message. Reply stop …“ (klingt nach KI/Mailverteiler). E-Mail-Adressen immer selbst eintragen (öffentliche
  Kanalbeschreibung, Website); nur in der privaten Datenbank der Seite, nie in Git.
  Das Archiv-Repo ist **öffentlich** (geprüft 13.11.2026). `outreach/page/warm_texts.py` enthielt seit Commit 7553d54
  zwei Creator-Adressen: am 13.11. aus der Datei entfernt, in der Git-Historie stehen sie noch (Historie umschreiben
  und Force-Push nur nach Freigabe des Nutzers). Vor jedem Outreach-Commit die getrackten Textdateien auf Adressen prüfen.
- **Tamacraft (7.11.):** Tamagotchi heißt jetzt Tamacraft (Mod-ID `tamacraft`, Herz `tamacraft:tamacraft_heart`,
  Tamacon bleibt). Alte Welten und alte IDs in Packs laufen über `LegacyIdMixin`. 1.3.0 (26.3) und 1.3.0+1.21.1 hochgeladen
  am 7.11.: Dateien 9501672 (26.3) und 9501673 (1.21.1). CurseForge-Projekt 1758309:
  Name „Tamacraft – Rare Pets“ und Kurzbeschreibung ändert der Nutzer; Slug bleibt evtl. `tamagotchi`.
- **Beschreibungen live (7.11.):** Der Nutzer zeigt Videos nur noch als verlinktes Vorschaubild (kein iframe, sonst
  doppelt). Video-IDs: Beach Craft NdFPSYZ32R4 (Doku), Dreamcraft G-whF3xKTQ4, Tamacraft UIE0waos-yo; Dreamcraft hat
  den RAM-Tutorial-Link UrYKsedRVKg. Live-Stand aller sechs Seiten in `curseforge/live-2026-11-07/` (über
  api.cfwidget.com/<id> abrufbar; die CurseForge-Website-API liefert die Beschreibung nicht). Neue Beschreibungen
  immer vom Live-Stand ausgehen.
- **Beach-Craft-Weltgenerierung (7.11.):** zu viele, überlappende Strukturen (drei Oil Rigs an einem Ort), schlechte
  Terrain-Anpassung (Leuchtturm auf Erdplattform, Hafen schneidet Hang), zu viel Land, Tamo fischt nicht am Wasser,
  Treibgut zu stark und zu viel, Item Catcher nur in Fahrt → Agent B (3.2.0). Cozy-Agent (4. Agent, erlaubt vom
  Nutzer): Deko + Funktionen, Foods, Crops, Waffen, Rüstung, Items, Almanac, am Ende CF-Beschreibung (3.3.0).
- **Freigabe vom 7.11. (spät):** „Wenn Beach Craft, Tamacraft und der Rest fertig ist, machen wir das Modpack und du
  darfst hochladen.“ Gilt für Beach Craft 3.2/3.3, Tamacraft 1.3.0, die Quest-Icons-Ports und das nächste
  Dreamcraft-Update – erst wenn alles fertig und getestet ist.
- **Beach-Craft-Wünsche 7.11.:** Textur-Kanten (Satellitenschüssel, Control Terminal), Z-Fighting, eigenes Floß
  (Shift-Rechtsklick zerlegt, Lenkrad-Animation, Segel + Mast, Segeln, Anker, Motor-Fuel-Fenster, schnelleres
  Umwandeln) → 3.2.0; dazu „viel mehr cozy dekorative Blöcke bzw. mehr Nutzen der Deko“ → eigenes Modul, 3.3.0.
- **Beach-Craft-Logo (8.11.):** neues CurseForge-Logo in `beachcraft/logo/` (Archiv): isometrischer Strand-Chunk aus den
  Mod-Texturen (Palmeninsel, Floß mit rot-weißem Segel), Titel in Luckiest Guy; Skript `make_logo.py`. Der Nutzer lädt
  `logo_1024.png` selbst als Projekt-Logo hoch. Auf Wunsch auch als Mod-Icon im Spiel: 128 px (Mod Menu zeichnet das Icon
  mit 32 GUI-Pixeln ohne Glättung, 1024 px flimmert), Commit `0ae7d9e` auf `26.3`. Agent B soll es nach `fix/3.1.1` mergen
  und in `port/1.21.1` cherry-picken, der Cozy-Agent nach `feature/cozy`. Vor dem Upload von 3.2.0/3.3.0 prüfen, ob das
  neue Icon im Jar ist.
- **Stand 8.11. mittags:** Alles aus der Liste vom 7.11. ist hochgeladen und freigegeben: Quest-Icons-Ports (6), Beach
  Craft 3.2.0 (26.3 + 1.21.1) und 3.3.0, Dreamcraft V1.5 (Island Life, Tamacraft). Seit 8.11. nachmittags auch 3.3.0+1.21.1 (9509049) mit allem aus 3.3. Offen: Beschreibungen einfügen (Übergabeseite Version 15), Server-Packs auf CurseForge von Hand markieren. GitHub-Repo heißt seit 8.11. `Kasax007/tamacraft` (lokal weiter `/home/user/tamagotchi`, Remote umgestellt).
- **BisectHosting-IDs (8.11.):** Partner-ID 4395 für alle Packs; Pack-IDs: Dreamcraft 19732, Challenge Craft 27138.
  Wirkt im Spiel über `config/bhmenu/bhmenu.properties` (Eintrag „Need a server?“ in Multiplayer bestellt einen Server mit
  vorinstalliertem Pack). Ein Beschreibungs-Link mit Pack-ID braucht einen Tarif:
  `modredirect.php?pid=<Tarif>&aid=4395&configoption[29]=<Pack-ID>&configoption[2553]=25893&source=mod` (ohne `pid`,
  `configoption[2553]` oder `source=mod` Startseite). Nutzerwunsch 8.11.: Tarif mit gutem ROI, „wahrscheinlich dass
  gekauft wird“ → Dreamcraft 6 GB (pid 597, Bisect-Empfehlung), Challenge-Craft-Modpack 4 GB (pid 595); beide
  Beschreibungen verlinken Banner und Text so. Seit Dreamcraft V1.5.1 (9508556/9508559) und Challenge Craft v4.2
  (9508554/9508555, beide freigegeben 8.11. um 12:02 UTC) steht `pack_edit_mode=false` in der Config. Mod-Seiten behalten `bisecthosting.com/kasax007`.
- **Modrinth (8.11. nachmittags):** Nutzer gab einen Modrinth-Token (nur `$SP/.mr_token`, streng vertraulich, nie
  committen). Alle sechs Projekte eingerichtet, Details und Werkzeuge in `curseforge/modrinth/README.md`: Beschreibungen
  als eigene Modrinth-Fassung (Überschriften ≤ 80 Zeichen, Prüfung per `GET /v3/project/<id>/validate`), Lizenz MIT
  (Mods), CC-BY-4.0 (Challenge Craft + Pack), Dreamcraft MIT; 15 Mod-Versionen byte-gleich mit CurseForge; Packs als
  .mrpack (Challenge Craft komplett; Dreamcraft ohne 7 Mods, die nicht auf Modrinth gebündelt werden dürfen – Vorlage
  für Autoren in `curseforge/modrinth/AUTOREN-ANFRAGE.md`, Nutzer fragt selbst). Offenlegung KI-Hilfe + Werbung (Packs).
  Status: Challenge Craft freigegeben, Rest in Prüfung. Regel des Nutzers: Steht auf der Mod-Seite, dass Modpacks
  erlaubt sind, nicht fragen; sonst ohne die Mod veröffentlichen mit Hinweis in der Beschreibung.
- **CurseForge leert Links mit eckigen Klammern** (`configoption%5B…%5D`): der Bisect-Bestell-Link führte zurück auf
  die Seite (cfwidget zeigt `href=""`). Seit 8.11. ohne Klammern:
  `https://www.bisecthosting.com/configure?id=<Tarif>&plan=minecraft&billing_cycle=monthly&game_version=java&modpack=<intern>&source=mod&aid=4395`
  (intern: Dreamcraft 2344, Challenge Craft 3747; im Browser geprüft: Pack und Tarif vorausgewählt). Bei Bisect selbst
  offen: Challenge Craft zeigt bei 4 GB „Insufficient RAM“ (Empfehlung 8 GB), Dreamcraft wird dort noch als
  „Dreamcraft 1.20.1“ installiert – beides in der Partnerkonsole des Nutzers zu ändern.
- **Beach Craft 3.4.2 (10.11., hochgeladen):** Design-Entscheidungen des Nutzers (2,3,4,7 umgesetzt; 5: Setzling raus; 1 abgelehnt; 6 bleibt). Name 3.4.2 statt 3.5 („keine Major-Version“). 26.3: CF 9536199, MR 76jxbxBe; 1.21.1: CF 9536202, MR A9k3TCkB (behebt auch unsichtbare Maschinen und Floß-Absturz von 1.21.1). Details `dokumentation/03_beach_craft.md` Abschnitt 12. Regel des Nutzers: Beach Craft darf ich nach grünen Tests selbst hochladen; kein zweiter Prüf-Agent nötig.
- **Beach Craft 3.4.1 (9.11., Freigabe „Mache 3.4.1 und lade hoch“):** Anzeigenamen für alle 63 Item-Tags (`tag.item.raft.*` in `src/main/resources/assets/raft/lang/en_us.json`, nicht in Modul-Lang-Dateien: die Generatoren überschreiben diese). 26.3: CurseForge 9533271, Modrinth Ph00GCn2, Branch `26.3` = 2ba9c08. 1.21.1: `port/1.21.1` = 5ec6114, CurseForge 9533319, Modrinth w0JXgjtq; beide CurseForge-Dateien freigegeben (9.11., 23:02 UTC). Upload-Helfer: `$SP/cf_upload.py`, `$SP/mr_upload.py` (Tokens nur zur Laufzeit). **Dreamcraft bekommt 3.4.1 erst beim nächsten größeren Update** (Wunsch des Nutzers). Offene Entscheidungen des Nutzers: Challenge Craft 1.1.4 (Crafter-Fix + Infinite-Chest-Dupe-Fix, Branch `bugcheck-2026-11`), Beach-Craft-Balance-Fragen 1–7 (Vorschlag: Update 3.5).
- **Beach Craft 3.4.0 (8.11., hochgeladen):** siehe `dokumentation/03_beach_craft.md` Abschnitt 10. Danach: 1.21.1-Port (Agent), Dreamcraft V1.6 mit 3.4.0 (Quest „Tackle Box“ statt „Golden Lure“, Kochtopf-Text). Frühere Planung: Feedback des Nutzers in drei Agenten-Worktrees von `26.3`: `wt/bc-look`
  (`feature/3.4-look`: Texturen Banane/Gerichte/Seilteppich/Laterne/Pflanzkübel/Blumenkasten/Vase, Sonnenschirm 3 hoch,
  fließendes Wasser an Fundamenten), `wt/bc-kitchen` (`feature/3.4-kitchen`: Kochtopf falsche Zutaten + Anzeige, JEI,
  Treibholz-Angel mit Köder-/Lure-Slots, Creative-Tabs sortieren), `wt/bc-world` (`feature/3.4-world`: große Strukturen
  seltener und weiter auseinander, Fässer mit Loot, Lootr, Strukturen bis zum Boden). Danach zusammenführen, 3.4.0,
  Port 1.21.1, Uploads CurseForge + Modrinth (mit Freigabe).
- **CurseForge-Uploads nur mit Freigabe im Chat:** Seit 7.11. stoppt die Auto-Mode-Prüfung Uploads als öffentliche
  Veröffentlichung, auch wenn alles vorbereitet ist. Vorher fragen (Datei, Version, Spielversionen nennen), alles
  andere (Beschreibung, Doku, Seite) schon fertig machen.
- **Große Videos nie über den Chat schicken:** Der Nutzer ist meist am Handy, und die Claude-App lädt große Dateien
  aus dem Chat nicht („offline“, 4.11. und 6.11.). Stattdessen eine Artifact-Seite mit „Video laden“ und „Als MP4
  speichern“ (downloads): bis 256 MB als Dateien der Seite, darüber als Assets (Quota 1 GiB je Artefakt, je Stück
  höchstens 20 MiB; ein Stück darf nicht mit `<` beginnen, sonst gilt es als Markup). Beispiel: Doku 1080p60,
  https://claude.ai/artifact/L3gp3aBtLzw4Rt7jdN8Z8L (20 Stücke, Quelltext in `beachcraft/documentary/v2/share/`).
- Beschreibungen im Stil der Tamagotchi-Seite: Header-Bild, Abschnitts-Streifen, Screenshots und Badges.
- Beschreibungen mit BisectHosting-Banner (Code KASAX007) und vielen Spoilern; Pack immer so testen, wie Spieler es installieren.

## Stand 12.11.2026 – NeoForge-Ports (Beach Craft, Tamacraft, Quest Icons)

- Auftrag des Nutzers: Forge-Welt für alle Versionen, auf denen es die Mods gibt; Upload nach eigener Prüfung
  freigegeben, Modrinth-Beschreibungen darf ich selbst ändern. Zwei Agenten (TC+QI, BC), ich prüfte jede Jar selbst
  (sha1, mods.toml, Java-Klassenversion, keine Fabric-Reste, Registry-Diff gegen Fabric, Bilder) vor dem Upload.
- Hochgeladen (CurseForge / Modrinth): BC 1.21.1 9568165/BolsUVzx, BC 26.3 9568661/8QWwng5j; TC 1.21.1
  9567877/eR1iHzPw, TC 26.3 9567878/RNpFeemN; QI 26.3 9567879/i89SZwEU, 26.2 9568900/ZFJSFvH3, 26.1.2
  9568902/1wkkdN5a, 1.21.11 9568903/E6u2yclB. Werkzeuge: `$SP/cf_upload.py`, `$SP/mr_upload2.py` (Loader + Deps).
  CurseForge-IDs: NeoForge 10150, Forge 7498; 26.2 16498, 26.1.2 16082, 1.21.11 14406.
- Klassisches Forge für 1.21.1/26.3 bewusst nicht (NeoForge ist dort der Standard). Details: `dokumentation/02–04`.
- Beschreibungen: Modrinth eingetragen; CurseForge-HTML in den Repos (26.3) und auf der Übergabeseite (Version 24);
  Kopfbilder BC/TC mit Schild „26.3 & 1.21.1 · Fabric & NeoForge“ (wirkt sofort auch auf der alten CF-Seite).
- Modrinth: BC, TC, QI, Dreamcraft, CC-Pack seit 8.11. „processing“ (keine Moderator-Nachricht), nur Challenge Craft frei.

## Stand 13.11.2026 – Icon-Pack, alle Projekte des Kontos, Tamacraft-Adresse

- **Icon-Pack** (Wunsch des Nutzers: „alle Icons meiner Projekte als Pack“): `Archive/icons/` mit `build_pack.py`
  (`--fetch` lädt die Plattform-Dateien neu), `pack/` (Inhalt), `Kasax-Projekt-Icons.zip` (100 Dateien, 19 MB),
  `quellen/` (Originale, die in keinem Repo liegen, mit `QUELLEN.md`), `plattform-originale/`, `manifest.json`.
  Regel: größte vorhandene Fassung bytegenau, kleinere per Lanczos, nichts hochskalieren (außer Pixel-Art).
  Zwei Prüfrunden per Workflow (0,7 + 0,5 Mio. Tokens); die erste fand die wichtigsten Lücken.
- **Lehre:** Originale von Logos stecken oft in den veröffentlichten Modpack-Dateien (Menü-Grafiken), nicht in den
  Repos. Alte Dateien liegen auf `mediafilez.forgecdn.net/files/<Datei-Nr. // 1000>/<Datei-Nr. % 1000>/<Dateiname>`
  (Nummern und Namen aus `api.cfwidget.com/<Projekt-Nr.>`).
- **Das CurseForge-Konto hat 9 Projekte** (Mitglieds-Nr. 102817337): die sechs aktiven und dazu Dreamcraft [FORGE]
  (582205), Lightspeed Performance (552356), Beautifully [NEW] (552343). Auf Modrinth sind es sechs.
  Abfrage ohne Zugangsdaten: `api.cfwidget.com/author/102817337` und `api.cfwidget.com/<Projekt-Nr.>` (kanonische
  Adresse, Logo unter `thumbnail`; Original: `media.forgecdn.net/avatars/<a>/<b>/<datei>`).
- **Größte Logo-Fassungen:** Challenge Craft 3240 px (`config/fancymenu/assets/final.png` im Modpack v4.2, jetzt in
  `icons/quellen`; dazu die Schriftzüge `cc_wordmark.png`, `by_kasax.png`), Beach Craft 1024 (Archiv), Dreamcraft 800
  und Quest Icons 800 (CurseForge), die zwei alten Modpacks 400. Dreamcraft-Logo mit Mond und Sternen:
  `logo_fabric.png` im Quest-Icons-Repo; Fenster-Icon (Mond) nur im Pack für 1.20.1; „DREAMCRAFT FORGE“ im Forge-Pack.
- **Tamacraft-Icon:** Die 400-px-Datei auf CurseForge ist eine Vergrößerung des Mod-Icons (128 px) und weich.
  `icons/render_tamacraft.py` zeichnet dasselbe Bild scharf (Zeichen-Code des Mods, 4096 px, verkleinert auf 1024);
  das Pack nutzt diese Fassung. Sie ist noch nirgends hochgeladen (Entscheidung des Nutzers offen).
- **Offen, dem Nutzer gemeldet:** Modrinth-Icon des Challenge-Craft-Modpacks hat nur 64 px. Im Dreamcraft-Pack für 26.3
  steht in `config/fancymenu/options.txt` der Fenstertitel `Challenge Craft 26.2` (seit V1, nicht im Spiel geprüft);
  beim nächsten Pack korrigieren (erledigt am 14.11. in V1.6.1).
- **Tamacraft auf CurseForge:** Adresse ist jetzt `/minecraft/mc-mods/tamacraft` (bis zur Umbenennung `/tamagotchi`).
  Ob die alte Adresse weiterleitet, ließ sich nicht prüfen: `www.curseforge.com` hat einen Bot-Schutz (HTTP 403), den
  ich nicht umgehe (auch nicht mit Browser-Kennung). 10 gesendete Outreach-Nachrichten (8.11. und 11.11.) enthalten
  die alte Adresse; Brief, Configs und alle ungesendeten Entwürfe (Seite und `outreach/drafts`) stehen auf der neuen.

## Stand 14.11.2026 – Wochenend-Update: alle sechs Projekte für 26.3 auf CurseForge

- **Auftrag:** jedes Projekt einmal für 26.3 aktualisieren, „um den Download Algorithmus zu pushen“; erst Mods, dann
  Modpacks; Changelog: Neues nennen, sonst „Bug fixes“; Packs „Mod update“; Freigabe zum Hochladen erteilt. Wortlaut
  und Challenge-Craft-Teil: `memory/challenge-craft-projekt.md`, Stand 14.11.
- **Ergebnis (alles Fabric 26.3, nur CurseForge):**

  | Projekt | Version | Datei | Branch | Echte Korrektur |
  | --- | --- | --- | --- | --- |
  | Beach Craft | 3.4.3+26.3 | 9608842 | `release/3.4.3` = 5cd91f5, `26.3` nachgezogen | Meldungen der Riesenmuschel (2 fehlende Sprachschlüssel), Website-Knopf (`/mc-mods/beach-craft` statt `/raft`) |
  | Tamacraft | 1.3.1 | 9608843 | `release/1.3.1` = ec3bf3a, `26.3` nachgezogen | Links in `fabric.mod.json` (Repo-Name, Website-Knopf) |
  | Quest Icons | 1.3.1+26.3 | 9608844 | `release/1.3.1` = 1d9e683, `26.3` nachgezogen | 25 Tag-Namen für JEI/REI/EMI |
  | Challenge Craft | 1.1.5 | 9608867 | `release/1.1.5` = 58686bc | Roulette-Nachricht, deutscher Text; erste CurseForge-Datei mit den 1.1.4-Fixes |
  | Dreamcraft | V1.6.1 | 9609213, Server-Pack 9609216 | Modpack-Repo `26.3` = 03e25f3 | die drei Mods, Fenstertitel `Dreamcraft 26.3` |
  | Challenge Craft Modpack | v4.3 | 9609296, Server-Pack 9609297 | – (aus den v4.2-Zips) | Challenge Craft 1.1.5, Fenstertitel `Challenge Craft 26.3` |

  Mods hochgeladen 11:28–11:31 UTC, alle vier nach 4 bis 6 Minuten freigegeben; Dreamcraft 12:01 (freigegeben 12:05),
  Challenge-Craft-Pack 12:08 UTC. Die von CurseForge ausgelieferten Jars sind bytegleich mit den gebauten.
- **Verlässliche Dateiliste:** `https://www.curseforge.com/api/v1/mods/<Projekt>/files?pageIndex=0&pageSize=20&sort=dateCreated&sortDescending=true`
  antwortet auf eine schlichte Anfrage (keine Browser-Kennung; bei 403 nicht umgehen) und zeigt alle freigegebenen
  Dateien mit `status` (4 = freigegeben), `dateModified` (Zeit der Freigabe), `totalDownloads`, `additionalFilesCount`
  und `hasServerPack`. **cfwidget hinkt hinterher:** 40 Minuten nach der Freigabe kannte es noch keine der neuen Dateien.
  Dateien in Prüfung stehen in keiner der beiden Listen; dafür die Freigabe-Adresse der einzelnen Datei (307/404).
  Zusatzdateien eines Packs: `…/api/v1/mods/<Projekt>/files/<Pack-Datei>/additional-files`.
- **Server-Pack-Markierung:** Über die Upload-API kommt das Server-Pack als Zusatzdatei an, aber `hasServerPack` bleibt
  `false` (V1.6.1 und v4.3 am 14.11.; bei V1.6 und v4.2 steht `true` – meine Annahme: der Nutzer hat es dort von Hand markiert; ob CurseForge es später
  selbst setzt, ist ungeprüft).
  Nach jedem Pack-Upload dem Nutzer sagen, dass er das Server-Pack markieren muss.
- **Nicht angefasst:** Modrinth (alle sechs), die NeoForge-26.3-Dateien (Beach Craft 3.4.2, Tamacraft 1.3.0,
  Quest Icons 1.3.0), andere Minecraft-Versionen, die drei alten Packs des Kontos. Dem Nutzer als nächster Schritt
  angeboten.
- **So fand ich die kleinen echten Fehler (für das nächste Mal):** statische Prüfungen statt langer Suche –
  Übersetzungsschlüssel im Code gegen die Sprachdateien, Tag-Namen (`tag.item.<ns>.<pfad>`), Item-Namen, JSON,
  doppelte Schlüssel, Platzhalter en/de, Links in `fabric.mod.json`, Fenstertitel der Packs.
- **Ablauf, der sich bewährt hat:** je Mod ein Release-Branch vom letzten Release, Jar gegen die Vorversion vergleichen
  (`$SP/we/jardiff.py`), Start auf einem echten Fabric-Server (`$SP/we/smoke.py`), hochladen (`$SP/cf_upload.py`),
  Freigabe abwarten, ausgelieferte Datei per sha1 vergleichen, erst dann die Packs.
- **Produktiv-Test der Packs:** Die Werkzeuge aus `tools/prodtest` in eine Kopie im Scratchpad legen (`$SP/we/prod`),
  weil `launch.py` neben sich `libraries/`, `assets/` und `natives/` anlegt (im Repo wären das unversionierte Dateien).
  `fabric_profile.json` kommt von `meta.fabricmc.net/v2/versions/loader/26.3/<loader>/profile/json` (Dreamcraft 0.20.1,
  Challenge-Craft-Pack 0.19.5). Die Installation aller 253 Dateien dauerte rund zwei Minuten.
- **`tools/qcheck.py`:** `$SP/regdump.json` ist vom 4.11. und kennt die eigenen Mods und Upgraded Iron Chests nur alt.
  Für die eigenen Mods `--offline` nehmen (liest die Jars aus `$SP/ownjars`), für fremde Mods den Dump; am 14.11.
  blieben so keine echten Treffer. Bei Gelegenheit einen neuen Dump schreiben.
- **Platz:** nur noch rund 2 GB frei. Nach jedem Pack-Test Instanz und entpackten Server löschen (mit vollem,
  wörtlichem Pfad – `rm` mit Variablen oder nach `cd` wird vom Sicherheits-Check abgelehnt).

## Stand 14./15.11.2026 – Dreamcraft V1.6.2: Truhen-Items rutschen nach (Discord-Meldung)

- **Meldung:** Items in Truhen rutschen nach, wenn man eins herausnimmt; Shift-Klick holt manchmal mehrere Stacks.
- **Ursache (Bytecode + im Spiel nachgestellt):** Upgraded Iron Chests 1.5.1 hat die Spieler-Einstellung
  „Keep stored items tidy“ (Auto-Compaction), Standard AN, gespeichert als Fabric-Attachment am Spieler je Welt/Server.
  Der Server schiebt beim Öffnen und bei jedem Klick alle Stacks nach vorn – auch Vanilla-Truhen, Fässer, Endertruhen,
  Lootr. Keine Config, kein Befehl, keine Gamerule ändert den Standard. Jeder Spieler kann es selbst abschalten
  (Inventar im Survival-Modus → Zahnrad unter dem Inventar; im Kreativ-Inventar gibt es den Knopf nicht).
  Dazu Inventory Profiles Next „container_swipe_moving_items“ (Shift+Linksklick gehalten = jeden Tick ein Shift-Klick)
  → mehrere Stacks. Zweiter Fund: R war IPN-Sortieren UND JEI-Rezept.
- **Hochgeladen und freigegeben 15.11. 00:19 UTC:** Dreamcraft V1.6.2 Client 9621125, Server-Pack 9621127 (Nutzer muss
  es evtl. von Hand als Server-Pack markieren). Ohne Ingame-Test des fertigen Packs (Nutzer: „No test just upload“).
- **Fix:** Quest Icons 1.3.2 (CF-Datei 9620815) mit Pack-Option `config/questsicons/pack_options.json`
  `{"upgraded_iron_chests_tidy": "off_by_default"}` (Server liest beim Start; schaltet einmal je Spieler und Welt ab,
  Marker-Attachment `questsicons:uic_tidy_default_applied`, Chat-Hinweis bei >1 min Spielzeit, Rücklese-Prüfung).
  Ohne Datei tut Quest Icons nichts. IPN-Config: `Hotkeys.sort_inventory.main.keys = ""`,
  `Tweaks.container_swipe_moving_items.value = false` (beides im Spiel geprüft).
- **Einmal-Datei:** `pack/overrides/config/upgraded-iron-chests-client.properties` (pendingServerApply=true) nur in
  V1.6.2 (für Server, die noch V1.6.1 haben). **Vor V1.6.3 löschen** (Repo und `$SP/pack/overrides`) und den Eintrag in
  `ONE_VERSION_ONLY` in `tools/mkpack.py` entfernen – der Builder bricht sonst ab. Grund: jede weitere Auslieferung
  würde das selbst wieder eingeschaltete „tidy“ still abschalten.
- `tools/mkpack.py` prüft jetzt auch, dass in `$SP/ownjars` genau ein QuestIcons- und ein raft-Jar liegen.
- Testrezept Truhe: `/execute align xyz run tp @s ~0.5 ~ ~0.5 0 29`, `/fill ~-1 ~ ~1 ~1 ~2 ~3 minecraft:air`,
  `/setblock ~ ~ ~2 minecraft:chest`, `/item replace block ~ ~ ~2 container.N with minecraft:stone 64`, Rechtsklick.
- Server-Update von V1.6.1: QuestIcons-Jar tauschen, `config/questsicons/pack_options.json` dazu,
  `config/questsicons/quests` ersetzen, neu starten.
- **Offen (Nutzer entscheidet):** Better Combat 3.2.2 trifft nicht durch eine 1-Block-Lücke. Grund: Zielsuche prüft zwei
  Strahlen vom Auge zum nächsten Hitbox-Punkt und zur Mitte des Mobs (`TargetFinder$RadialFilter`,
  `allow_attacking_thru_walls=false`); wohin man zielt, zählt nicht. Option `true` würde Schläge durch ganze Wände
  erlauben. Ausbauen geht technisch (kein Mod hat Better Combat als Pflicht), aber Arsenal, Archers, Paladins, Rogues,
  Wizards (und Ube's/Farmer's Delight) bringen ~170 Waffen-Dateien dafür mit; Quest „undead“ nennt Better Combat.
- **V1.6.3 (15.11., Client 9621616, Server 9621626):** Nutzer wählte „Wandprüfung abschalten“: Pack liefert
  `config/bettercombat/server.json5` mit `allow_attacking_thru_walls: true` (Server synchronisiert es an Clients;
  Nebenwirkung: Schläge treffen auch durch Wände in Waffenreichweite). Die Einmal-Datei
  `upgraded-iron-chests-client.properties` ist wieder raus, `ONE_VERSION_ONLY` in `tools/mkpack.py` ist leer.

- **Outreach-Routine pausiert (17.11.2026, Wunsch des Nutzers):** geplante Aufgabe „Outreach werktags“ (trig_01CCt95NzvUNE8aKqaNFs2oi) ist deaktiviert, bis der Nutzer sie selbst wieder startet. Nicht eigenmächtig wieder einschalten.

## Stand 22.11.2026 – Wochen-Update 2 (alle sechs Projekte, Fabric 26.3, nur CurseForge)

- **Auftrag (Nutzer):** einmal pro Woche ein Update aller Projekte für den CurseForge-Algorithmus; neuer Inhalt in den
  Changelog, sonst nur Versionsnummer und „Bug fixes“; für Dreamcraft zusätzlich der Mod, mit dem man bei
  Rezept-Konflikten das Ergebnis wählt (= **Polymorph+**, CurseForge 1586874, Fabric 26.3, Datei 9531235 = 1.5.0;
  1.5.1 vom 22.11. bringt nur ein Theme für den Mod „minuit“, deshalb 1.5.0). Freigabe zum Hochladen erteilt.
- **Mods:** Quest Icons 1.3.3+26.3 = 9762097 (nur Version), Challenge Craft 1.1.6 = 9762202 (nur Version, aus
  `release/1.1.5`, ohne Bob; GitHub-Release v1.1.6 per `publish.yml`, Jar bytegleich mit lokalem Build; Branch `26.3`
  des CC-Repos nicht angefasst), Beach Craft 3.4.4 = 9762099 und Tamacraft 1.3.2 = 9762100 (nur Version) und kurz
  danach **Beach Craft 3.4.5 = 9762197** (Cutlass hatte dasselbe Rezept wie die Machete → Cutlass jetzt `  I`/`II `/`T  `)
  und **Tamacraft 1.3.3 = 9762199** (Weizen + Kabeljau/Lachs ergab Fish Crackers UND Pet Kibble → Fish Crackers jetzt
  zwei Weizen). Gefunden mit `/polymorph conflicts` (schreibt `logs/polymorph-conflicts.log`; die Liste ist
  „potenziell“, viele Einträge sind unterschiedliche Muster; echte Doppelungen per Musterabgleich, siehe unten).
- **Offen:** dieselben zwei Rezept-Doppelungen stecken auch in Beach Craft 1.21.1/NeoForge und Tamacraft
  1.21.1/NeoForge (nicht angefasst).
- **Dreamcraft V1.6.4:** Polymorph+ (+ `config/cardinal-components-api.properties`, weil Polymorph+ Cardinal Components
  8.1.0 mitbringt und dessen erster Start sonst einen ERROR mit Stacktrace loggt), Quest Icons 1.3.3, Beach Craft 3.4.5,
  Tamacraft 1.3.3. Getestet: Server-Pack frisch (64 s, 0 Fehler, 212 Mods), Client (Menü, neue Welt, Werkbank: vier
  Kupferbarren → Polymorph-Knopf über dem Ergebnis, Auswahl Kupfer-Falltür / Dawn-of-Time-Kupferdachziegel wechselt
  das Ergebnis). Modpack-Repo `26.3` = 796823e.
- **Challenge-Craft-Modpack v4.4:** aus den v4.3-Zips (`$SP/we/ccpack/v43`) mit `mkpacks.py`; nur Manifest bzw. das
  Jar geändert; Server-Pack-Start (mit Fabric-Launcher aus `$SP/srv`) 16 s, 56 Mods, 0 Fehler.
- **Echte Rezept-Doppelungen im Pack (Musterabgleich über alle Jars):** Kupfer-Falltür/DoT-Kupferdachziegel,
  Beautify-Seil/Beach-Craft-Seil, Macaw's-Brückenpfeiler/DoT-Schmiedeeisenzaun, Macaw's-Japanische-Fichtentür/DoT-
  Papiertür, zwei Tech-Reborn-UU-Rezepte, BetterEnd-Neon-Kaktus-Stufen/-Treppen, BetterNether-Stalagnate-Stamm.
  Polymorph+ löst sie im Pack; für die eigenen Mods lieber eindeutige Rezepte.
- **Freigabe prüfen NUR über die Dateiliste** (`…/api/v1/mods/<Projekt>/files?…sort=dateCreated&sortDescending=true`,
  `status` 4 = freigegeben). Am 22.11. waren alle sechs Mod-Dateien nach 4–6 Minuten freigegeben, die Download-Adresse
  `…/files/<Datei>/download` lieferte aber noch 2 Stunden später 404 (vermutlich zwischengespeichert, weil sie während
  der Prüfung abgefragt wurde). Dadurch gingen die Packs erst um 00:52 UTC hoch (Dreamcraft V1.6.4 = 9764254, Server-Pack
  9764260; Challenge-Craft-Modpack v4.4 = 9764262, Server-Pack 9764263).
- **Freigaben 22./23.11.:** alle vier Mods 22:35–22:42 UTC, Challenge-Craft-Modpack v4.4 00:57 UTC (Server-Pack als
  Zusatzdatei, `hasServerPack` noch false → Nutzer markiert). **Dreamcraft V1.6.4 (9764254) wurde abgelehnt:** „Invalid manifest.json file:
  References invalid fileIDs: fileID: 9017226, projectID 634062 (No Chat Reports)“. **No Chat Reports ist komplett von
  CurseForge verschwunden** (alle Dateien 404, Dateiliste leer; auf Modrinth noch da, Stand 20.11.). Der Mod ist aus dem
  Pack entfernt (packdb, `pack/mods.json`, `tools/selection.py`, Modliste, Beschreibung; Server-Update: Jar löschen).
  Vorher alle 253 übrigen Manifest-Einträge über die Download-Adresse geprüft: alle 307. Neu hochgeladen 23.11.
  21:24 UTC: **Client 9781000, Server-Pack 9781048** (freigegeben 21:27 bzw. 21:37 UTC; Server-Pack als Zusatzdatei,
  `hasServerPack` false → Nutzer markiert) (der Server-Upload direkt nach dem Client scheiterte einmal mit
  „Invalid parentFileID“; eine Minute später ging es).
- **Lehre:** Vor jedem Pack-Upload alle Manifest-Dateien prüfen (Download-Adresse, 307 = gültig); fremde Mods können
  jederzeit von CurseForge verschwinden. Eine Ablehnung sieht nur der Nutzer im Autoren-Dashboard (mit Grund), es kommt
  keine Mail und sie steht in keiner Liste. Deshalb in der nächsten Sitzung zuerst die Dateiliste prüfen.
- **Testen:** In einer neuen 26.3-Welt fragt Minecraft per „Friends List“-Dialog nach; der blockiert Eingaben, bis
  „Turn OFF“ geklickt ist (bei 1920×1080 etwa (1113,624)). Werkbank-Raster bei GUI-Skala 2: erstes Feld (860,422),
  36 px Abstand, Ergebnis (1046,458), Hotbar-Feld 0 (816,672); Polymorph-Knopf über dem Ergebnis (1047,415).

## Stand 29.11.2026 – Wochen-Update 3 und End-Fehler (Discord-Meldung)

- **Meldung (Discord, Mariλan):** Im End laden irgendwann keine Chunks mehr; Log voller „Detected unsafe terrain read
  during worldgen … betterend:surface_vent“; Waystone-Teleports ins End hängen; im Einzelspieler Abstürze.
- **Ursache (per `jstack` beim Stillstand gefunden):** Smooth Chunk Save (`disableProtoSave`, Standard true) speichert
  halb fertige Chunks nicht → sie werden neben fertigen Chunks noch einmal erzeugt → Minecraft 26.3 verwirft
  Worldgen-Schreibzugriffe in fertige Chunks ohne Meldung (`ImposterProtoChunk`, `allowWrites` false, auch nach dem
  Laden von der Platte) → BetterEnds `EndTreeHelper.pruneUnsupportedFur` (Lucernia, Tenanea, Büsche) hält jede
  Entfernung für erfolgreich und läuft endlos. BCLib und BetterEnd ersetzen `WorldGenRegion.ensureCanWrite` per
  Mixin (Radius 1, ohne „far chunk“-Meldung). surface_vent ist ein zweiter, harmloser Fehler (doppelter Versatz).
- **Fix:** Beach Craft **3.4.7** = 9921346 (Compat-Mixin `compat/betterend`, nur mit BetterEnd aktiv, Plugin
  `BetterEndCompatPlugin`, MixinExtras `@Local`), Dreamcraft-Pack: `config/smoothchunk.json` (`disableProtoSave`
  false) und Datenpaket `wover-packs/dreamcraft-fixes` (surface_vent ohne `in_square`; WorldWeaver lädt
  `<Spielordner>/wover-packs/*` für jede Welt; `mkpack.py` kopiert `wover-packs` ins Server-Pack).
- **Test:** `$SP/endfix/endtest.py` (Server aus Ordner starten, optional `locate biome`, Chunky im End, alle 30 s
  Fortschritt, bei Stillstand zwei `jstack`-Dumps). V1.6.4-Testwelt hing zweimal bei rund 25 300 Chunks; mit 3.4.7
  meldete das Mixin dort „a tree could not remove a loose fur block at 1311 51 1023 (chunk 81 63 …)“, danach lief sie weiter
  bis 98 651 Chunks (am Ende Speicher voll: 6-GB-Heap, OutOfMemory beim Stoppen, kein Hänger). Frisches
  V1.6.5-Server-Pack: End mit Radius 1600 (40 401 Chunks) in 4:04 min, 0 Fehler, 0 „unsafe reads“, das Mixin
  musste nie eingreifen (mit `disableProtoSave` false gibt es keine zweite Erzeugung mehr). Ohne BetterEnd
  startet Beach Craft 3.4.7 ohne Warnung (Server nur mit Fabric API und Beach Craft).
- **Uploads (alle CurseForge):** Quest Icons 1.3.4 = 9920629, Beach Craft 3.4.6 = 9920632, Tamacraft 1.3.4 = 9920633,
  Challenge Craft 1.1.7 = 9920667 (aus `release/1.1.7`, ohne Bob; Branch `26.3` nicht angefasst), alle vier um
  22:32 UTC hochgeladen und vor 23:08 freigegeben. Challenge-Craft-Modpack v4.5 = 9921087, Server-Pack 9921090.
  Beach Craft 3.4.7 = 9921346 (hochgeladen 23:31 UTC, freigegeben 23:40 UTC). Dreamcraft V1.6.5 = 9921501, Server-Pack 9921507 (hochgeladen 23:41 UTC, beide freigegeben 23:53 UTC; `hasServerPack` false → Nutzer markiert, ebenso Challenge Craft v4.5).
- **Server-Packs markieren:** Recherche (Agent) ergab keinen API-Weg. Die Upload-API kennt kein Server-Pack-Feld,
  alle bekannten Tools senden nur `parentFileID`, und Monifactory und Nomi-CEu setzen das Häkchen von Hand.
  CurseForge-Idee CF-I-5068 steht seit 2023 auf „Future consideration“. Die interne Console-API bräuchte die
  Browser-Cookies des Nutzers und wird nicht genutzt. Der Nutzer markiert die Server-Packs weiter selbst.
- **Entwürfe für Fehlerberichte** an BetterEnd und Smooth Chunk Save: `research/end-bug-upstream-2026-11.md` (nicht
  abgeschickt).

## Stand 4.12.2026 – Wochen-Update 4, Market-Fehler (Issue #121), neuer Container

- **Neuer Container (alles aus dem alten Scratchpad war weg):** Java 25 aus der Adoptium-API nach
  `/opt/jdk25/jdk-25.0.5.1+2`, Gradle-Init-Skript `~/.gradle/init.d/central-mirror.gradle` (Maven Central → Google-
  Spiegel), Repos sind frische Einzel-Branch-Klone (`git config --add remote.origin.fetch …` und Branch holen).
  - **CurseForge-Token:** liegt jetzt als Netzwerk-Secret in der Default-Umgebung des Nutzers (über
    `request_credential`, Host `minecraft.curseforge.com`, Header `X-Api-Token`). Der Proxy setzt es ein; Skripte
    schicken **keinen** Token-Header. Nie in Dateien schreiben. `$SP/tools/cf_upload.py` (neu geschrieben) lädt so hoch,
    mit `parentFileID` als 7. Argument für Server-Packs.
  - **Pack-Bau ohne Cache:** `tools/repack.py` (Modpack-Repo) baut die nächste Version aus Client- und Server-Zip der
    Vorversion (Manifest-Dateien tauschen, Server-Jars nach Mod-ID tauschen, Overlay für Configs). `mkpack.py` braucht
    weiter `$SP/packdb.json`, `$SP/jars`, `$SP/ownjars`, `$SP/client_only.json`, `$SP/srv/fabric-server-launch.jar`.
  - **Test-Client:** `tools/prodtest/cf_install.py <Datei-ID>` installiert das Pack, `tools/dctest/prepare_from_instance.py`
    füllt den Run-Ordner, `tools/dctest/dcrun.sh NAME -Pscene=…` startet (Xvfb, EGL). **EGL fehlt im frischen
    Container:** `apt-get install -y libegl1 libegl-mesa0`, sonst „Couldn't find matching GLX visual“ und Hänger.
  - `pip install python-xlib` (für `tools/prodtest/xin.py`, echte X-Klicks) hat der Auto-Modus abgelehnt. Klicks über
    die Fabric-Testschnittstelle (dctest) gehen.
- **Issue #121 „Farming For Blockheads Market doesn't sell anything“ (claudmk, 3.12.):** Market leer, ein Smaragd gab
  nur Nether Agave. **Ursache:** Not Enough Recipe Book (NERB, `config/nerb-common.json5`, `buttonMode: "TOGGLE"`)
  ersetzt in `RecipeManager.finalizeRecipeLoading` das Ergebnis von `unpackRecipeInfo` durch eine leere Liste (nur im
  Modus DISCOVERED nicht). Der Market baut seine Liste aus `listDisplaysForRecipe` → 109 Rezepte, 0 Anzeigen, Client
  bekommt 0 Angebote und 0 Kategorien. Nether Agave war nur das erste Rezept (`market/betternether/agave`), das der
  Server für die Zahlung fand. **Fix:** Beach Craft 3.4.9, Mixin `compat/market/MarketDisplaysMixin` (nur mit FfB +
  NERB): ist die Anzeigeliste leer, baut es die Anzeigen nur der `farmingforblockheads`-Rezepte. Test (`-Pscene=market`):
  vorher `recipes=0 categories=0`, danach 109 Anzeigen, 31 Angebote in 3 Kategorien.
- **Presence Footsteps 1.14.0 (Datei 8890634) ist von CurseForge verschwunden** (404, neue 1.14.2 = 9930083 vom
  30.11.). Damit war V1.6.5 nicht installierbar. V1.6.6 hat 1.14.2.
- **Applied Energistics 2:** gibt es nicht für Fabric 26.3. Neueste Datei 26.1.14-beta (18.11.) nur NeoForge 26.1.2;
  Fabric nur bis 1.20.1 (15.4.12). Auch Refined Storage hat Fabric nur für 26.1.2. Im Pack: Tom's Simple Storage (zwei
  Quests), Storage Drawers, Tech-Reborn-Auto-Crafting-Table, Vanilla-Crafter.
- **Uploads (CurseForge):** Quest Icons 1.3.5 = 10030792, Beach Craft 3.4.8 = 10030793, Tamacraft 1.3.5 = 10030794,
  Challenge Craft 1.1.8 = 10030795 (GitHub-Release v1.1.8 per `publish.yml`, Jar bytegleich), alle 09:21 UTC
  hochgeladen und vor 09:47 freigegeben. Beach Craft 3.4.9 = 10031172 (10:02, freigegeben 10:04).
  Challenge-Craft-Modpack v4.6 = 10031069, Server-Pack 10031070.
  Dreamcraft V1.6.6 = 10031246, Server-Pack 10031248 (10:10 UTC, freigegeben 10:22; mit `tools/repack.py` aus V1.6.5
  gebaut). `hasServerPack` false bei V1.6.6 und CC v4.6: der Nutzer markiert.

## Stand 11.12.2026 – Wochen-Update 5 (vorbereitet, um 17:00 MEZ hochgeladen)

- **Auftrag:** „Bitte bereite unsere wöchentliche Update Runde vor und lade alles heute um 17 Uhr hoch.“ Keine neuen
  Meldungen (Issue #121 hat der Melder nach V1.6.6 selbst geschlossen: „fixed in the latest update“).
- **Vorbereitet (morgens):** Quest Icons 1.3.6, Beach Craft 3.4.10, Tamacraft 1.3.6, Challenge Craft 1.1.9 (nur
  Versionssprung, „Bug fixes“), Branches `release/…` gepusht. Manifeste von V1.6.6 und CC v4.6 vorher geprüft: alle
  Dateien laden.
- **Neues Werkzeug `tools/weekly/weekly_upload.py`** (Modpack-Repo, mit README): Plan-JSON → Mods hochladen →
  Freigabe abwarten → Packs per `repack.py` aus den Vorgänger-Zips (von CurseForge geladen) → alle Manifest-Dateien
  prüfen → Pack und Server-Pack hochladen → Freigabe abwarten. State-Datei verhindert doppelte Uploads; `--dry-run`
  baut und prüft ohne Upload (am Morgen erfolgreich). Plan dieser Woche: `tools/weekly/plan-2026-12-11.json`.
- **Zeitplan:** Erinnerung per `send_later` auf 2026-12-11 17:00 Europe/Berlin (trig_01Xi4XZjmgWPbEfDVF8sn87g); der
  Upload läuft dann aus dieser Sitzung.
- **Upload 17:00 MEZ (16:00 UTC), alles in einem Lauf von `weekly_upload.py`, fertig um 17:20:** Quest Icons 1.3.6 =
  10218927, Beach Craft 3.4.10 = 10218928, Tamacraft 1.3.6 = 10218929, Challenge Craft 1.1.9 = 10218930 (Mods
  freigegeben nach 5–8 min). Dreamcraft V1.6.7 = 10219097, Server-Pack 10219098; Challenge-Craft-Modpack v4.7 =
  10219102, Server-Pack 10219103 (alle vier um 16:20 UTC freigegeben). GitHub-Release CC v1.1.9 per `publish.yml`,
  `26.3` von BC/QI/TC vorgespult. Server-Packs (`hasServerPack` false) markiert der Nutzer.

## Stand 11.12.2026 (Abend) – Discord-Feedback, V1.6.8 und Beach Craft 3.4.11 (abends hochgeladen)

- **Feedback (Discord, 11.12.):**
  - Mariλan: Fell (`naturalist:fur`) und Zahn (`naturalist:tooth`, von Naturalist-Haien) haben keinen Nutzen.
    Quests mit doppelten Items (Schneidebrett, Messer, Kochtopf) nehmen nur eine Variante an.
  - Mamut: hängt am Ende von „Sparks of Industry“ an der Industrial Centrifuge und sieht eine Aluminium-Schleife.
- **Entscheidung des Nutzers:** „A2, B1, B2 C, D1, D2 umsetzen“. A1 (4 Fell → Wolle) ist abgelehnt.
  A2 = 2 Fell → 1 Leder, B1 = 1 Zahn → 1 Haizahn von Beach Craft, B2 = Zahn → Knochenmehl (umgesetzt als
  2 Zähne → 4 Knochenmehl, damit es nicht mit B1 kollidiert), C = Quests nehmen jede Variante, D1 = Hinweis in der
  letzten Industrie-Quest, D2 = drei Zwischen-Quests.
- **Beach Craft 3.4.11** (Branch `release/3.4.11` = `3021ae92`; `26.3` erst nach dem Upload vorspulen): drei Rezepte in
  `data/raft/recipe/compat/naturalist/` mit `"fabric:load_conditions"` (`fabric:all_mods_loaded`, `naturalist`), dazu
  Rezeptbuch-Advancements. Ohne Naturalist ändert sich nichts. Jar `build/libs/raft-3.4.11+26.3.jar`, Changelog
  `docs/curseforge/changelog-3.4.11+26.3.md`.
- **Warum nicht im Datenpaket des Packs:** Die Rezepte lagen zuerst in `wover-packs/dreamcraft-fixes` und luden im
  Client-Test nicht (`loaded=false`). WorldWeaver hängt die wover-packs nur in
  `ServerPacksSource.createPackRepository(Path, DirectoryValidator)` ein (Serverstart, Welt von der Platte laden). Eine
  neu erstellte Einzelspieler-Welt (`CreateWorldScreen`) läuft ihre erste Sitzung ohne das Paket, ihre `level.dat`
  kennt es nicht. Auf Servern ist es aktiv. Ob es beim zweiten Öffnen der Welt dazukommt, ist ungetestet. Der
  `surface_vent`-Fix von V1.6.5 ist davon genauso betroffen, aber harmlos. **Regel:** Was sofort wirken muss, gehört in
  einen Mod.
- **Dreamcraft V1.6.8** (Modpack-Repo `26.3` = `4754695`, Generator `tools/dc_quests.py` und `dc_quests_island.py`):
  - Quests nehmen Varianten (Item-Liste in Quest Icons): Gießkanne (Additional Additions und Farming for Blockheads),
    Schneidebrett (Farmer's Delight und Cooking for Blockheads), Kochtopf (Farmer's Delight und Beach Craft, Settler und
    Insel), Reis (Beach Craft und Farmer's Delight). Messer war schon `#c:tools/knife`.
  - Drei neue Quests im Industrie-Kapitel: Mixed Metal (D56C5597D14E9FCA), Advanced Alloy (EBE8661F25AA434D),
    Advanced Machine Frame (C79AADD8D332FF6F). „The Dream Never Sleeps“ (F357039F77C476A7) braucht jetzt auch den Frame
    und hat zwei Tipps: die Zentrifuge braucht kein Aluminium (Rezept mit Refined Iron in den Ecken, Advanced Circuit
    oben und unten, Mitte Frame–Extractor–Frame), Aluminium kommt später aus Industrial Electrolyzer und Industrial
    Blast Furnace.
  - Buch: 16 Kapitel, 372 Quests (vorher 369). Fertige Quests bleiben fertig, auch mit neuen Voraussetzungen.
  - Changelog `docs/curseforge/changelog-26.3-V1.6.8.md`.
- **Quest Icons** `26.3` = `71081dd` (unveröffentlicht, für 1.3.7 in der nächsten Wochenrunde): bei zwei erlaubten Items
  „X or 1 other item“ statt „X or 1 other items“.
- **Werkzeuge:** dctest `-Precipes=a,b` (RegDump prüft diese Rezepte), `tools/qcheck.py` kennt Item-Listen und
  `@mod`, `weekly_upload.py` hat das Feld `overlay` im Pack-Plan. Plan `tools/weekly/plan-2026-12-11-v168.json`
  (Beach Craft 3.4.11, dann Dreamcraft V1.6.8 aus V1.6.7 = 10219097/10219098). Das Overlay `$SP/ovl168` ist eine Kopie von
  `pack/overrides/config/questsicons/quests` und `pack/overrides/wover-packs/dreamcraft-fixes` (aus dem Repo neu
  anlegen, falls der Scratchpad weg ist).
- **Tests:** Client in neuer Welt: die drei `raft:compat/naturalist/*`-Rezepte geladen. `qcheck.py --game`: 372 Quests,
  0 Probleme. Server nur mit Fabric API und Beach Craft 3.4.11 (ohne Naturalist): oben in 13 s, 0 Fehler. Probelauf
  `weekly_upload.py --dry-run`: alle 253 Manifest-Dateien laden, Zip-Unterschied zu V1.6.7 nur Manifest, drei
  Kapiteldateien und README (Server: README und Beach-Craft-Jar). Server-Pack auf der V1.6.7-Testwelt: oben in 39 s,
  0 Fehler, 365 Mods, 372 Quests.
- **Upload (Nutzer: „In beachcraft passt. Hochladen“), ein Lauf von `weekly_upload.py`, 19:05–19:22 UTC:** Beach Craft
  3.4.11 = 10222767 (freigegeben 19:10), Dreamcraft V1.6.8 = 10222901 (19:16), Server-Pack 10222904 (19:22). Alle
  253 Manifest-Dateien laden, im Server-Pack `raft-3.4.10` → `raft-3.4.11`. IDs in
  `tools/weekly/state-2026-12-11-v168.json` (Modpack-Repo `26.3` = `0ff99f7`). `26.3` von Kasax_Raft_Mod auf
  `3021ae92` vorgespult. Beach Craft und Quest Icons stehen nicht in `pack/mods.json`/`modlist-26.3.md` mit Datei-ID,
  dort war nichts zu ändern. Server-Pack markiert der Nutzer (`hasServerPack`).

## Stand 15.12.2026 – Discord ehue: Waffen-Fähigkeiten blockieren die Zifferntasten (getestet)

- **Frage (ehue, #general, 15.12.):** „Wenn ich zu meinem Schwert wechseln will, löse ich die Fähigkeit aus“, und in
  den Controls findet er nichts zum Umbelegen. Auftrag des Nutzers: „Teste und gib mir eine Antwort“.
- **Ursache (Spell Engine 1.10.9, RPG Series):** Die Fähigkeit einer Waffe liegt auf Rechtsklick. Hält die Nebenhand
  etwas Benutzbares (Schild, Essen), bekommt der Rechtsklick dieses Item, und die Fähigkeit rutscht auf „Spell Hotbar
  Slot 1“. Die Zauber eines Zauberbuchs kommen auf Slot 2, 3, 4. Diese Tastenbelegungen sind leer und fallen auf die
  Zifferntasten 1–9 zurück (Client-Option `spell_hotbar_N_defer` = `HOTBAR_KEY_N`). Eine Ziffer, die einer Fähigkeit
  gehört, wählt keinen Slot mehr (Mixin `SpellHotbarMinecraftClient.selectSlot_Wrap`). Die kleine Leiste links neben
  der Hotbar zeigt die Taste über jeder Fähigkeit.
- **Getestet im Spiel (dctest `-Pscene=spellkeys`, Läufe `spellkeys3` bis `spellkeys6`, alle Exit 0; Tasten 4 Ticks
  gehalten, Fähigkeit an `spell_engine:spell_projectile` erkannt):**
  - Dolch und Fackel: Rechtsklick wirft „Fan of Knives“.
  - Dolch und Schild: Taste 1 wirft die Messer und bleibt auf dem Dolch (= ehues Fehler). Ebenso mit Brot.
  - Eigene Taste für „Spell Hotbar Slot 1“ (X oder Maus 4): Die Taste wirft die Messer, 1 wechselt wieder zum Schwert.
    Mit Zauberstab und Zauberbuch: eigene Tasten für Slot 2–4, dann wechselt auch 3.
  - Das Mausrad wechselt immer, auch mit der Standardbelegung.
  - „Bypass Spell Hotbar“ (Standard: Linke Alt) wirkt, wenn er auf einer freien Taste liegt (G gehalten → 1 wechselt).
    Linke Alt selbst geht im Pack nicht: Sie öffnet das Radialmenü von Effortless Building (ein Screen, der alle Tasten
    loslässt). Linke Alt belegen dreifach: Bypass, `key.effortlessbuilding.open_radial_menu`,
    `key.shouldersurfing.free_look`.
  - Freie Tasten im Pack: Maus 4, Caps Lock, Rechte Alt. Maus 5 = Ping Wheel. X = nur „Load Toolbar Activator“
    (Kreativ) und F3+X.
  - Mod Menu → Spell Engine → „Spell Hotbar Slot N fallback“ = NONE: Ziffern wechseln immer, die Fähigkeit hat dann
    ohne eigene Taste keine Taste.
- **Nebenbefund Questbuch:** Ein Zauberbuch in der Nebenhand bringt in 26.3 nichts (Server-Option
  `spell_container_from_offhand_any` = false, das Buch hat `slot: "spell/book"`). Es wirkt nur im eigenen
  Zauberbuch-Platz (Trinkets-Kästchen oben links am Inventar, neben der Rüstung). Zwei Quests in „4. Paths of Power“
  sagen „hold it in your offhand“: „The Spell Binding Table“ (B19B75E1AAAF1E51) und „A Book of Spells“
  (3516415A254F4A2F), Text in `tools/dc_quests.py` Zeilen 382/386.
- **Entscheidung des Nutzers (15.12.): „Ja korrigieren wenn wir den Wochen Update machen“.** In der nächsten
  Wochenrunde (18.12.) mit Dreamcraft V1.6.10 erledigen (V1.6.9 war am 16.12. der Kochtisch-Fix), vorher nichts
  hochladen. Der Platz heißt im Spiel „Spell Book“ (`trinkets.slot.spell.book`). Textentwürfe (vor dem Einbau das
  leere Kästchen im Inventar ansehen):
  - „The Spell Binding Table“: „&7At the &eSpell Binding Table&7 you bind &eSpell Scrolls&7 to a &eSpell Book&7 for
    levels and lapis. Put the book into the &eSpell Book&7 slot at the top left of your inventory and its spells join
    your weapon's spells.“
  - „A Book of Spells“: „&7Craft or find a &eSpell Book&7, bind a scroll to it and put it into the &eSpell Book&7 slot
    at the top left of your inventory: its spells join the spells of your weapon. Every class has its own books and
    scrolls.“ Dazu: „&7Book spells use the number keys 2, 3, 4 … To keep 1-9 for your items, bind &eSpell Hotbar
    Slot&7 keys in Options > Controls > Key Binds (search \"spell hotbar\").“
  - Optional im Einstieg „Paths of Power“ (8B0905B72719884C): Mit Schild oder Essen in der Nebenhand rutscht die
    Fähigkeit der Waffe auf Taste 1; Abhilfe wie oben.
  - Danach `qcheck.py --game` und den Client-Test wie bei V1.6.8.
- **Keine Pack-Änderung an den Tasten:** Dreamcraft liefert kein `options.txt` aus, und ein mitgeliefertes würde die
  Einstellungen der Spieler überschreiben. Ein Default-Options-Mod (YOSBR 0.1.2 nennt 26.3) würde nur neuen Installationen
  helfen, ehue also nicht.
- **Werkzeug:** dctest `-Pchecks=cast` (Tasten halten, Projektile zählen, Belegung von Alt/X/Z/Caps/Maus 4/5 loggen),
  `-Pchecks=book` (Nebenhand gegen Zauberbuch-Platz, Inventar-Bild). Lehre: `TestInput.pressKey` drückt und lässt im
  selben Tick los; Spell Engine sieht das nie (es prüft `isDown()` im Tick), die Hotbar-Wahl schon (`consumeClick`).
  Deshalb `holdKeyFor(key, 4)`. Abklingzeiten mit `SpellCooldownManager.reset(null)` löschen, sonst bleibt die
  Gruppe `group:weapon`. Modpack-Repo `26.3` = `10fefae`. Bilder in `research/spell-hotbar-2026-12-15/`.

## Stand 15.12.2026 – Quest Icons: Farbschema (Theme), Wunsch von Darkfiend009

- **Wunsch (CurseForge, Kommentar von Darkfiend009, ein Monat alt):** „Importing worked flawlessly! Is there a
  customization option i may have missed to change the purple overall theme?“ Kasax007 antwortete damals „Not yet will
  add it to the to do list :)“. Auftrag des Nutzers 15.12.: „Nehme das noch mit auf“. Gedeutet als: Bau es jetzt und
  bring es mit der Wochenrunde am 18.12. als **Quest Icons 1.3.7** (nur Fabric 26.3) heraus. Vorher nichts hochladen.
- **Nachtrag des Nutzers: „Also für meinen mod quest icons als feature für Entwickler“.** Auf Nachfrage gewählt:
  **Entwickler können den Theme-Knopf sperren** (Buch-Einstellung „Theme button“, Standard erlaubt) und **keine
  einzelnen Farben** (Vorlagen und eine eigene Grundfarbe reichen). Der Kern ist also die Einstellung des
  Pack-Entwicklers; der Knopf für Spieler ist die Zugabe, die der Entwickler abschalten kann.
- **Umsetzung (Branch `26.3` = `079698b`, dazu die Sperre `b9ad12f`, gepusht, noch unveröffentlicht):** Knopf **Theme** in der oberen Leiste des Questbuchs mit „Book
  default (…)“, Purple (alter Look), Blue, Cyan, Green, Red, Orange, Pink, Gray und „Custom…“ (Formular mit Farbfeld).
  Die Wahl des Spielers liegt in `config/questsicons/client.json`. Die Buch-Einstellungen (Edit → Book) haben
  **Theme** und **Theme colour** als Vorgabe für alle, die „Book default“ behalten (`data.snbt`: `theme: "green"`,
  bei `custom` auch `theme_color`, als Zahl oder `"#2E7D32"`), und **Theme button** (`allow_player_theme: false`
  blendet den Knopf aus, dann gilt für alle das Buch-Theme). Grün, Gold und Rot behalten in jedem Theme ihre
  Bedeutung. Klassen: `quest/ThemePalette` (Farbrechnung, auch für den Server), `client/gui/Theme`,
  `client/ClientSettings`. Einzelheiten in `dokumentation/02_quest_icons.md`, Abschnitt 17.
- **Geprüft:** 35/35 Unit-Tests (neu: `ThemePaletteTest` mit WCAG-Kontrast für alle Vorlagen und zehn eigene Farben,
  `ClientSettingsTest`). Im Selbsttest `runSelftest` sind 183/183 Checks grün, davon 44 im neuen Schritt `theme`
  (mit Sperre).
  Die Screenshots sehen in allen Themes lesbar aus (`research/quest-icons-theme-2026-12-15/`). Für den Selbsttest im Container braucht es Xvfb:
  `Xvfb :97 -screen 0 1920x1080x24 &` und `DISPLAY=:97 SDL_VIDEO_FORCE_EGL=1 sh ./gradlew runSelftest` unter dem
  Build-Lock. Ohne Bildschirm kommt „Unable to initialize SDL: No available video device“. Lehre: Ein Formularfeld
  findet der Test nur, wenn es `box()` liefert (beim Farbfeld fehlte das).
- **Changelog** `docs/curseforge/changelog-1.3.7+26.3.md` ist fertig (Theme und „X or 1 other item“). Die Version
  in `gradle.properties` erst in der Wochenrunde hochzählen.
- **Antwort an Darkfiend009 (Entwurf; der Nutzer postet sie nach dem Upload selbst):** „It's in now! With Quest Icons
  1.3.7 you can change the quest book's colours for your pack: turn on edit mode, click Book and pick a Theme - one of
  eight presets or Custom with any colour you like. It is saved in data.snbt, so it ships with your pack. Players also
  get a Theme button to pick their own colours; switch it off in the same settings if everyone should see your look.
  Thanks for the idea!“
- **Nicht dabei:** die anderen Loader und Minecraft-Versionen (wie bei allen Wochen-Updates nur Fabric 26.3) und die
  CurseForge-Beschreibung (nennt das Theme noch nicht; ändert der Nutzer auf der Website, falls gewünscht).


## Stand 15.12.2026 – Loot-Kisten verlieren die Beute (Meldung, behoben; Release mit der Wochenrunde 18.12.)

- **Meldung (vom Nutzer weitergegeben, 15.12.):** „I do believe that items aren't given from the loot crates unless you
  already have them in your inventory, from what I've noticed“. Auftrag: prüfen.
- **Ergebnis: echter Fehler in Quest Icons (alle Versionen mit Loot Crates bis 1.3.6).** `LootCrateItem.use()`
  verkleinert den Stapel und gibt die Beute mit `Inventory.add`. Ist es die letzte Kiste, wird ihr Slot frei. Gibt es
  keinen Stapel der Beute mit Platz, kommt sie in den ersten freien Slot, oft genau diesen. Danach macht Minecraft
  (26.3 `ItemStack.use` + `ServerPlayerGameMode.useItem`) aus dem einfachen `SUCCESS` „die Hand hält den leeren
  Kisten-Stapel“ und setzt die Hand auf leer. Die Beute ist weg, ohne Drop, Client und Server gleich. Hat man das Item
  schon, landet es auf dem vorhandenen Stapel (genau die Beobachtung). Nicht stapelbare Beute (Elytra, Totem,
  Werkzeug) verschwand sogar dann, wenn man schon eins hatte.
- **Fix:** `use()` gibt `InteractionResult.SUCCESS.heldItemTransformedTo(sp.getItemInHand(hand))` zurück. Quest Icons
  `26.3` = `c9b97ac`, gepusht, kommt mit **1.3.7** am 18.12. Der Changelog ist ergänzt.
- **Geprüft:**
  - Neuer Selbsttest-Schritt `crates`: 5 Fälle im Überlebensmodus mit der echten Benutzen-Taste, je Server, Client und
    Boden. Alt: 6 FAILED (genau die 3 Fehlerfälle). Neu: **198/198** und „all checks passed“. Dazu 35/35 Unit-Tests.
  - Echtes Dreamcraft-Pack mit der dctest-Szene `crates` (Modpack-Development `26.3` = `fbf1caf`,
    `./dcrun.sh crates -Pscene=crates`):
    - Eine Kiste, leeres Inventar: mit 1.3.6 gaben **12 von 12** Öffnungen nichts, mit Fix 0 von 12.
    - Kiste hinter Werkzeugen: mit 1.3.6 3 von 4 ohne Beute, mit Fix 0.
    - Für den Fix-Lauf wurde die Jar in `tools/dctest/build/run/client/mods` getauscht (Skript
      `$SP/qi/run_pack_fixed.sh`). Danach liegt wieder die Release-Jar dort (sha `f0406a7a…`).
  - Bilder und Logs in `research/quest-icons-crates-2026-12-15/`.
- **Gleicher Fehlertyp in Beach Craft:** Bei der letzten Message in a Bottle ging die leere Glasflasche verloren (die
  Briefe kamen an). Fix auf Branch **`release/3.4.12` = `c88ce1ec`** (gepusht; `26.3` bleibt bis zum Upload beim
  Release-Stand). Die letzte Flaschenpost wird in der Hand zur leeren Flasche, wie ein getrunkener Trank. Changelog
  `docs/curseforge/changelog-3.4.12+26.3.md` steht, die Version in `gradle.properties` wird erst in der Runde
  hochgezählt. Test `tools/bctest/scripts/message_bottle.txt`: vorher 8 PASS / 3 FAIL, jetzt 11/11.
  - `tools/bctest/run.sh` nimmt jetzt `$SP/ref/build.lock` und das JDK unter `/opt/jdk25`. Die alten festen Pfade
    gab es im Container nicht mehr.
  - Lehre: Der Elternordner des Ausgabeordners muss existieren, sonst ist `readlink -f` leer und das Log landet in
    `/gradle.log`.
- **Nicht betroffen** (geprüft): Supply Barrel und Trash Cube (lassen fallen), Mystery Reward (gibt, solange sie noch
  in der Hand ist), Tamacraft-Items, Challenge Craft.
- **Für die Wochenrunde 18.12.:**
  - Quest Icons 1.3.7 von `26.3`.
  - Beach Craft 3.4.12 von `release/3.4.12`, danach `26.3` vorspulen.
  - Dreamcraft V1.6.10 nimmt beide neuen Datei-IDs (über `tools/weekly`/`mkpack.py` wie immer). Damit erreicht der Fix
    die Spieler.
- **Antwort an den Melder (Entwurf; der Nutzer postet selbst):** „Thanks, you were right! If you opened your last
  crate (or a single one) and didn't have that item yet, the loot went into the crate's slot and the game cleared that
  slot right after, so it was gone. If you already had the item, it stacked onto your stack, which is why it seemed to
  work only then. Items that don't stack, like an elytra or a totem, could vanish even then. It's fixed in Quest Icons
  1.3.7, which comes with the next Dreamcraft update. Until then: crates opened from a stack of two or more are safe,
  only the last one is affected, and an empty hotbar slot to the left of it catches the loot.“

## Stand 15.12.2026 – Discord ehue: Werkzeug wird vor dem Bruch getauscht (IPN Auto Refill, getestet)

- **Frage (ehue, Discord, 15.12.):** „the notification when your item is low durability and it replaces it with another
  … i wouldnt want it to replace before it breaks basically / is that possible as a player to change?“ Auftrag des
  Nutzers: „Check and give answer“.
- **Ursache:** Kein Fehler. Das ist **Auto Refill von Inventory Profiles Next 2.3.8** (Client-Mod). Dreamcraft lässt die
  IPN-Standardwerte; die Pack-Config schaltet nur die Nachfüll-Symbole ab. Werte: „Replace Tools Before They Break“ = true,
  „Damage Threshold“ 10 (Absolute Value), 3 Warnungen im Abstand 5 in der Aktionsleiste („Small“) mit Ton.
  - Tausch nur, wenn ein passendes Werkzeug im Inventar liegt. Sonst meldet IPN „replace failed“, und das Werkzeug bricht.
  - Nach einem Bruch legt Auto Refill ein gleiches Werkzeug aus dem Inventar nach.
  - Logik: `AutoRefillHandler$ItemSlotMonitor.shouldHandleItem`.
- **Getestet** mit dctest `-Pscene=refill` (Modpack-Repo `26.3` = `32598b3`), Läufe `refill1` (alle) und `refill2`
  (`-Pchecks=A,B,E`), beide Exit 0. Aufbau: Eisenspitzhacke abgenutzt in der Hand, frische im ersten Inventarplatz,
  Angriffstaste auf Stein gehalten.
  - **A, wie ausgeliefert:** Warnung bei 25, 20, 15 („Durability is: 25 Replacing at: 10“). Bei 10 getauscht, die alte
    Spitzhacke liegt mit 10 im Inventar.
  - **B, „Replace Tools Before They Break“ aus (ab 27):** keine Warnung, benutzt bis 1, bricht. Im nächsten Tick liegt
    die Ersatz-Spitzhacke in der Hand.
  - **E, wie B, dazu „Notifications Without Tool Protection“ an:** Warnung bei 15, 10, 5, danach Bruch und Ersatz.
  - **C, „Allow Some Non Enchanted Gear to Break“ an:** unverzauberte Eisenspitzhacke (max. 250, unter „Max Durability
    Threshold“ 500) bricht und wird ersetzt. Eine mit Effizienz I wird weiter bei 10 getauscht.
  - **D, Linke Alt gehalten** („Disable Refill for Tools While Holding“ = Alt): geht im Pack nicht. Linke Alt öffnet das
    Radialmenü von Effortless Building (wie beim Spell-Engine-Test). Kein Abbau, IPN tauscht nicht und legt nach dem
    Bruch nichts nach. Nicht empfehlen.
- **Weg zu den Einstellungen** (geprüft): Esc → Listen-Symbol „Mods“ (ganz rechts in der Symbol-Reihe) →
  „Inventory Profiles“ suchen → Einstellungs-Symbol oben rechts. Oder im Spiel R halten und C drücken.
  - R ist im Pack auch Combat Roll, Walkers, JEI-Rezept, Tech-Reborn-Sprint und Iris-Neuladen; C ist auch Zoomify.
  - IPNs Zahnrad im Inventar ist seit V1.4.3 ausgeblendet.
  - Reiter „Auto Refill“: die Option steht auf der ersten Seite. Oben gibt es Sprung-Überschriften (General, Items
    Matching, Non Enchanted Items, Notifications) und ein Suchfeld.
- **Vermutlich bei Pack-Updates zurückgesetzt:** IPN speichert in `config/inventoryprofilesnext/inventoryprofiles.json`,
  also in der Datei, die Dreamcraft in den Overrides ausliefert. Laut CurseForge-Support überschreibt ein Versionswechsel
  eigene Änderungen am Pack-Inhalt, außer bei „Update to new Profile“. Nicht selbst mit der App geprüft.
- **Keine Pack-Änderung gemacht.** Der IPN-Standard schützt Werkzeuge. Möglich, falls der Nutzer will:
  - `AutoRefillSettings.refill_before_tool_break: false` in der Pack-Config ändert es für alle.
  - Pack-Configs nur kopieren, wenn sie fehlen (Mod wie YOSBR oder Dovetail): Spieler-Einstellungen überleben Updates.
    Das ist ein größerer Umbau und betrifft alle Configs.
- **Antwort an ehue (Entwurf; der Nutzer postet selbst):** „That's the Auto Refill feature of Inventory Profiles Next
  (IPN), and yes, you can turn it off for yourself. Press Esc, click the small list icon (Mods) at the right end of the
  row of icons, search for "Inventory Profiles", click it and then the settings icon at the top right. (In game you can
  also hold R and press C, but R is also the combat roll key.) In the Auto Refill tab, set "Replace Tools Before They
  Break" to false. Your tool is then used until it breaks, and IPN puts the next matching tool from your inventory into
  your hand right after. The low durability warnings stop too. If you want to keep a warning, also turn on
  "Notifications Without Tool Protection" (under Notifications): you get a heads-up at 15, 10 and 5 durability, but no
  swap. If you only want plain tools to break, leave it on and turn on "Allow Some Non Enchanted Gear to Break"
  instead: unenchanted tools with less than 500 max durability (wood, stone, copper, iron, gold) break, enchanted ones and
  diamond or netherite are still swapped. One heads-up: a Dreamcraft update can reset IPN's settings, so check it again
  after updating.“ Dazu das Bild `research/ipn-auto-refill-2026-12-15/02_einstellung_fuer_discord.png`.
- **Werkzeug und Lehren:**
  - Szene `refill`: Der Server setzt den Block nach jedem Abbau neu und räumt Drops mit `kill @e[type=item]` je Tick.
    `holdKey(o -> o.keyAttack)` baut im Überlebensmodus ab.
  - Aktionsleiste lesen: 26.3 `mc.gui.hud` (Klasse `net.minecraft.client.gui.Hud`), Felder `overlayMessageString` und
    `overlayMessageTime` per Reflection.
  - IPN-Optionen per Reflection: `AutoRefillSettings.INSTANCE.getX().setValue(boolean)`, nur im Speicher. Vor dem
    Einstellungs-Screen zurückgesetzt; die Config des Test-Clients war danach byte-gleich.
  - Der Einstellungs-Screen ist `org.anti_ad.mc.common.gui.screen.ConfigScreenBase`. Reiter über das Feld
    `navigationButtonsInfo` (kotlin.Pair mit Label) und `setSelectedIndex`. Über Mod Menu:
    `ModMenu.getConfigScreen(modid, parent)`.
  - IPN-Tasten sind SDL-Scancodes: R+C = [21, 6], Linke Alt = [226].
  - `-Pchecks=` wählt die Läufe (A, B, C, D, E, M). Bilder und Logs in `research/ipn-auto-refill-2026-12-15/`.

## Stand 16.12.2026 – Discord-DM eines Spielers: Kochtisch geht nicht → Dreamcraft V1.6.9 (Kochtisch-Fix)

- **Meldung (ein Spieler per Discord-DM, 16.12. 04:00; Name nur im Chat, weil privat):** „the cooking for blockheads
  mod seem to be broken the kitchen table wont work“. Auftrag des Nutzers: „Fix das noch und lad dann selbstständig
  die nächste Version hoch.“
  - So umgesetzt: sofort beheben und Dreamcraft V1.6.9 gleich hochladen.
  - Die Wochenrunde am 18.12. bleibt wie geplant, Dreamcraft dann als V1.6.10 (Quest Icons 1.3.7, Beach Craft 3.4.12,
    Zauberbuch-Quests).
- **Ursache:** Not Enough Recipe Book (NERB) 0.5 leert die Rezept-Displays des Servers (`unpackRecipeInfo` → leere
  Liste). Der Kochtisch von Cooking for Blockheads (`KitchenMenu`) zeigt und kocht Rezepte über Displays.
  - Folge: Die Liste der kochbaren Sachen ist da. Ein Klick bringt aber kein Rezept, und nichts lässt sich kochen.
  - Details, Bilder und Logs: `research/cooking-table-2026-12-16/`.
- **Fix in V1.6.9** (nur fremde Mods, eigene Mods unverändert):
  - NERB 0.6.2 (9563287); es behält die Displays.
  - ShatterLib 0.7.0-beta.5 (9573422). Projekt 916747 „shatterbyte-lib“; die Suche nach „ShatterLib“ findet ein anderes
    Projekt (649993).
  - Cooking for Blockheads 26.3.0.4 (10031261).
  - Neue Pack-Datei `config/nerb-client.json5` mit `buttonMode: "TOGGLE"` (Standard von 0.5; 0.6.2 hätte den Knopf
    sonst versteckt). Liegt im Modpack-Repo unter `pack/overrides/config/`.
- **Tests:**
  - dctest `-Pscene=cooking`: Theke, Kochtisch und Kühlschrank; 3 Weizen im Kühlschrank, 3 im Inventar. Klick auf Brot,
    dann Shift-Klick.
    - V1.6.8: FAIL (kein Rezept, 0 Brot).
    - Neue Jars: PASS in zwei Läufen (Rezept, 2 Brot, aller Weizen verbraucht).
  - Server-Pack V1.6.9: oben nach 40 s, `/reload` gut, keine Fehler.
  - Dry-Run: alle 253 Manifest-Dateien laden.
- **Upload (16.12., 03:48 UTC):** mit `tools/weekly/weekly_upload.py` und `plan-2026-12-16-v169.json`.
  - Client **10348622** (freigegeben 03:53 UTC), Server-Pack **10348623** (freigegeben 03:58 UTC).
  - Das Werkzeug kann jetzt fremde Mods tauschen: `extra_files` (Projekt → Datei-ID) und `extra_server_jars`. `mods`
    darf leer sein.
  - Modpack-Repo `26.3` = `e9edd9c` (vorbereitet), `00d4eae` (Upload-Ergebnis, Szene `recipebutton`). Den Server-Pack
    markiert der Nutzer von Hand.
  - **Für die Wochenrunde 18.12.:** Dreamcraft V1.6.10 baut auf V1.6.9 auf: `prev_client` 10348622, `prev_server`
    10348623. `repack.py` übernimmt die drei neuen Jars und `nerb-client.json5` aus diesen Zips.
- **Beach Craft `MarketDisplaysMixin`** (Market-Fix, Issue #121): Mit NERB 0.6.2 sind die Displays nicht mehr leer.
  Der Mixin bricht dann sofort ab (`if (!allDisplays.isEmpty()) return;`). Er bleibt als Schutz drin, falls ein
  anderes Pack NERB 0.5 nutzt.
  - Gegenprobe `market169` (`-Pscene=market`, V1.6.9-Jars): 109 Market-Rezepte, 109 Displays, Kauf klappt (1 Smaragd →
    Weizensamen). Die Zeile „Farming for Blockheads compatibility: kept …“ fehlt, der Mixin greift also nicht mehr.
- **Nebenbefund Rezeptbuch-Knopf** (Szene `-Pscene=recipebutton`): Ein echter Klick kommt nicht bei NERBs Umschalter
  an, ein anderer Handler fängt ihn ab. Direkt gedrückt schaltet NERB JEIs Overlay-Zustand um, JEIs Liste bleibt aber
  sichtbar.
  - Der Knopf hat also keine sichtbare Wirkung. So war es schon in V1.6.8 (gleicher NERB-Code).
  - Möglich, falls gewünscht: `buttonMode: "HIDDEN"`.
- **Antwort an den Spieler:** Entwurf in der Zusammenfassung an den Nutzer; der Nutzer schreibt selbst. Bild:
  `research/cooking-table-2026-12-16/02_before_after_for_discord.png`.
- **Lehren:**
  - Fremde Mods im Pack zuerst auf neuere 26.3-Dateien prüfen (cfwidget, `tools/cfscan.py`). Hier war der Fehler
    upstream schon behoben, ein eigener Mixin war nicht nötig.
  - Kochtisch per Test: `mc.gameMode.handleContainerInput(containerId, slot, 0, ContainerInput.PICKUP/QUICK_MOVE,
    player)` wie ein Klick im Screen. Menü-Felder per Reflection: `craftables`, `recipesForSelection`.
  - Kühlschrank füllen: `FridgeBlockEntity.getContainer()`. `item replace` geht nicht, das ist kein Vanilla-Container.
  - Block-IDs: `cookingforblockheads:cooking_table`, `counter`, `white_fridge` (es gibt kein „fridge“).

## Stand 16.12.2026 (später) – Dreamcraft V1.6.10: alle fertigen Fixes sofort (Quest Icons 1.3.7, Beach Craft 3.4.12)

- **Auslöser:** Nach V1.6.9 schrieb der Nutzer: „Ja ausblenden. Aber warum hast du nicht direkt alles geupdated damit
  auch die quest rewardes und alles fixed sind??? Das ist ja dumm...“
  - „Ja ausblenden“ war die Antwort auf die Frage nach dem Rezeptbuch-Knopf.
  - **Lehre (wichtig):** Geht ein Update raus, kommt alles Fertige und Getestete mit. Fixes nicht für einen späteren
    Termin (Wochenrunde) zurückhalten, auch wenn ein Termin vereinbart war. Steht auch in 07 („Arbeitsweise und
    Veröffentlichen“).
- **Inhalt:**
  - **Quest Icons 1.3.7** (CurseForge **10350876**, `26.3` = `46c82f0`): Kisten-Fix, Theme mit Sperre, „X or 1 other
    item“. 35/35 Unit-Tests.
  - **Beach Craft 3.4.12** (CurseForge **10350877**, `release/3.4.12` = `cd5177f4`): Flaschenpost-Fix.
  - **Dreamcraft V1.6.10:** die beiden Mods, dazu drei Quests in „4. Paths of Power“.
    - „The Spell Binding Table“ und „A Book of Spells“: Spell-Book-Platz oben links statt Nebenhand, dazu der Tasten-Hinweis.
    - Einstieg „Paths of Power“: Schild oder Essen in der Nebenhand schiebt den Zauber der Waffe auf Taste 1. Die
      Zauberleiste steht links neben der Hotbar (vorher hieß es „above“).
    - `config/nerb-client.json5`: `buttonMode: "HIDDEN"`.
    - Modpack-Repo `26.3` = `eb24cf8`. Plan `tools/weekly/plan-2026-12-16-v1610.json`, Overlay `$SP/ovl1610` mit
      `config/nerb-client.json5` und `config/questsicons/quests/chapters/power.snbt`.
- **Tests (Bilder und Logs in `research/dreamcraft-v1610-2026-12-16/`):**
  - Quests im Spiel geprüft (Screenshots der drei Quests). `qcheck.py --game`: 372 Quests, 0 Probleme.
  - Kisten mit der Release-Jar: 0 von 12 ohne Beute, andere Fälle 0 von 8.
  - Knopf weg (nichts an seiner Stelle, Drücken wirkungslos).
  - Kochtisch PASS.
  - Server-Pack auf V1.6.9-Welt: oben, 372 Quests, 0 ERROR.
  - Dry-Run: 253 Dateien laden. Unterschied zu V1.6.9 nur Manifest, Knopf-Config und `power.snbt`; im Server-Pack
    dazu die beiden Jars und README.
  - `qcheck.py` liest `SP` jetzt aus der Umgebung (vorher fest ein alter Scratchpad-Pfad; `mkpack.py`, `qrun_plan.py`,
    `qsource.py` u. a. haben ihn noch fest). Den Registry-Dump schreibt dctest `-Pscene=quests -Pdump=FILE`.
- **Upload (`weekly_upload.py`, State `tools/weekly/state-2026-12-16-v1610.json`):**
  - Quest Icons 10350876 und Beach Craft 10350877 hochgeladen 07:52 UTC, freigegeben 08:02 UTC.
  - Dreamcraft V1.6.10: Client **10350978** (hochgeladen 08:03, freigegeben 08:10 UTC), Server-Pack **10350999**
    (08:05, freigegeben 08:15 UTC). Den Server-Pack markiert der Nutzer von Hand. Modpack-Repo `26.3` = `09535d5`.
  - Der erste Versuch mit dem Server-Pack (448 MB) brach mit `ConnectionResetError` ab. CurseForge hatte keine Datei
    angelegt (`/files/<client>/additional-files` leer).
  - Fix in `weekly_upload.py`: Ein Abbruch zählt als Fehlversuch. Vor jedem Versuch prüft `additional_named()`, ob es
    die Datei schon gibt. Der zweite Lauf setzte dank State-Datei beim Server-Pack fort.
  - Beach Craft `26.3` auf `release/3.4.12` = `cd5177f4` vorgespult.
- **Antworten an die Melder (Entwürfe; der Nutzer postet selbst):** Darkfiend009 (Theme, Entwurf oben im Abschnitt vom
  15.12.) und der Kisten-Melder (aktualisiert: „fixed in Quest Icons 1.3.7, in Dreamcraft V1.6.10, out now“).
- **Wochenrunde 18.12.:** Quest Icons, Beach Craft und Dreamcraft hatten ihr Update diese Woche schon. Am 18.12. kommen
  nur Tamacraft, Challenge Craft und das Challenge-Craft-Pack, außer es gibt bis dahin wieder echte Fixes für die
  anderen.

## Stand 16.12.2026 – Beschreibung V16 für die Featured-Phase („Less is more“)

- **Auslöser:** Dreamcraft ist auf CurseForge gefeatured. Der Nutzer wollte eine neue Beschreibung: „Less is more,
  aber schön designed“, vom Handy aus einfügbar, gern mit neuen Grafiken und Ingame-Bildern, „High-Quality“, weil die
  Featured-Phase viel Traffic bringen kann.
- **Ergebnis (Modpack-Repo `26.3` = `7021b57`):**
  - `docs/curseforge/description.html` aus `description_v16.template.html`.
    - 14 statt 56 Bilder: 9 eigene `*_v16` und 5 Bisect-Grafiken (`bh_header`, `bh_promo`, `bh_1`, `bh_4`, `bh_5`).
    - 226 statt 340 Wörter außerhalb der Spoiler.
    - Die Seite ist halb so hoch (Vorschau 5.583 statt 11.319 px bei 1048 px Breite).
    - Nur erlaubte Tags, der einzige Stil ist `text-align:center`.
  - Reihenfolge der Seite:
    1. Bisect-Kopf, Überschrift „A story-driven adventure on Minecraft 26.3“, ein Satz zum Pack.
    2. Bisect-Zeile mit Promo-Banner.
    3. Trailer-Bild (Link zu YouTube G-whF3xKTQ4), darunter die Zahlen.
    4. Zeile „Minecraft 26.3 · Fabric · regular updates · server pack included“, dann `bh_1`.
    5. Sechs Karten: Quests, Magie, Welten, Technik, Meer (aus Beach Craft), Pets (aus Tamacraft). Dann
       „And so much more…“ und `bh_4`.
    6. Start in vier Schritten und das RAM-Tutorial.
    7. Zwei Spoiler (Server-Pack starten; Mods, die zurückkommen), `bh_5`, Spoiler mit der Mod-Liste, Schluss.
  - Kein eingebetteter Video-Block mehr. Das Trailer-Bild verlinkt auf YouTube.
  - Die Bilder baut `docs/curseforge/make_images_v16.py` aus den Quellen in `docs/curseforge/src_v16/`.
    - Karten: Der Text steht auf einer Seite, der Spieler auf der anderen (Ausschnitt über `zoom`/`focus`).
    - `wrap()` bricht die Zeilen ausgewogen um.
    - Questbuch-Karte: `BOOK_CROP` 0,697 zeigt Kapitel-Liste und Karte ohne die Knöpfe. Das Fenster passt sich dem
      Platz neben dem Titel an.
  - Neue Kurzbeschreibung (Vorschlag, 131 Zeichen): „251 mods, one story: 372 quests guide you through magic,
    machines, new worlds, an endless sea and rare pets. Minecraft 26.3 Fabric.“
    - Bisher: „251 mods and a 348-quest story on …“ (348 ist veraltet).
    - Der Name „Dreamcraft - Quests & Adventure“ bleibt.
- **Standbilder (dctest, Shader an, 1920×1080):**
  - Shots `castle`, `village`, `duel`, `tech`, `petsfront` in `Film.java`, gesteuert mit `-Pstillsonly`, `-Ptimes`,
    `-Pfov` und `-Pwarm`.
  - In `petsfront` stehen die Pets neben dem Spieler, die Kamera schaut von vorn.
  - Questbuch: `-Pqdone=$(python3 tools/dctest/qdone.py prologue:1 settler:1 deep:1 industry:0.45 power:0.3
    kitchen:0.6 island:0.4 pets:0.25 creatures:0.3)` markiert Quests in Abhängigkeitsreihenfolge als erledigt.
    Gewählt wurde der Screenshot `q_g3_c03_power`.
  - Ein Shader-Bild braucht auf llvmpipe rund 4,5 min.
- **Lehren:**
  - Partyhüte und schwebende Kopf-Kopien kommen vom Easter Egg von Subtle Effects, das im Dev-Start immer an ist
    (siehe Pack-Technik).
  - 26.3: Toasts schließt man mit `mc.gui.toastManager().clear()` (es gibt kein `getToastManager()`). Den offenen
    Screen liefert `mc.gui.screen()`. `PackTest` räumt die Toasts vor jedem Questbuch-Screenshot weg.
  - Nach Shader-Aufnahmen `config/iris.properties` zurücksetzen, damit die Shader wieder aus sind.
- **Nachtrag (Wunsch des Nutzers):** Der Rabatt soll sichtbar sein. Das Bisect-Banner zeigt nur den Code, deshalb steht
  direkt darüber jetzt fett „25% off your first month“ mit dem Code KASAX007, der Klick-Hinweis in eigener Zeile
  (Modpack `26.3` = `af10706`). Auch der Server-Spoiler nennt beides fett.
- **Übergabeseite** https://claude.ai/artifact/8ueVVjUpMDcYKjFBUNtdKL, Version 27 (`1797414273-7175`):
  - Die Dreamcraft-Karte steht zuerst: Chip „Neu: Featured-Fassung“, Kurzbeschreibung zum Kopieren, Vorschau.
  - Die anderen fünf sind als „unverändert seit 12.11.“ markiert, ohne die veralteten Versionsnummern.
  - So gebaut:
    1. Die alte Seite mit `Artifact read` holen. Ihr JSON `desc-data` enthält alle Texte (CurseForge-HTML,
       Modrinth-Markdown, YouTube-Texte).
    2. Daraus eine neue `config.json` erzeugen. Das Skript `$SP/hand/mkconfig.py` lag nur im Scratchpad.
    3. `build.py config.json out` ausführen.
  - `build.py`: `"preview": "keep"` verweist auf die schon veröffentlichte `<key>-preview.jpg`. Beim Veröffentlichen an
    dieselbe URL nur geänderte Dateien in `files` angeben, die übrigen bleiben.
  - `preview.js`: Die Spaltenbreite steht in `PREVIEW_WIDTH`.
  - Tests:
    - `test.js config.json SITE`: alle Prüfungen bestanden.
    - `test_meta.js [SITE] [SHOTS]` sucht die Karten mit Kurzbeschreibung jetzt selbst. Vorher war `#bc` fest
      eingetragen; seit 16.12. hat nur Dreamcraft eine Kurzbeschreibung.
- **Server-Packs (geprüft 16.12. über `www.curseforge.com/api/v1/mods/545167/files`):** V1.6.10 ist markiert
  (`hasServerPack` true). V1.6.9 ist es nicht; das ist egal, weil V1.6.10 aktuell ist. Die Antworten an die Melder hat
  der Nutzer gepostet.
- **Offen (Nutzer):** Beschreibung und Kurzbeschreibung auf CurseForge einfügen. Die Modrinth-Fassung ist unverändert
  (Stand 12.11.) und wird auf Wunsch nachgezogen.

## Stand 16.12.2026 (Nachmittag) – PRIO 1 „Im Inventar kann man nichts craften“ → V1.6.11 und Pflicht-Testliste

- **Auftrag (Nutzer, wörtlich):** „Achtung, wichtig, Prio 1. Anscheinend haben Spieler das Problem, dass sie im
  Inventar nichts craften können. Ein Spieler hat Holz ins Inventar gelegt und versucht, daraus Planks zu machen, aber
  diese wurden nicht angezeigt … jetzt machen, alles andere pausieren … wenn Problem, dann fixen und hochladen und
  große Testliste bauen vor neuen Versionsreleasen ab in Zukunft.“
- **Nachgestellt** (dctest `-Pscene=crafting`, `Crafting.java`, echte Mausklicks):
  - V1.6.10 wie veröffentlicht, Einzelspieler und Server-Pack: 2×2 und 3×3 funktionieren (Stamm → Bretter, Stöcke,
    Werkbank, Shift-Klick, Spitzhacke).
  - Rezept-Durchlauf: 10.114 Rezepte, 0 nicht gefunden, 44 „ein anderes Rezept gewinnt“ (gleiche Zutaten, harmlos).
  - Auf dem Server öffnet die Werkbank `fuzs.visualworkbench…VisualCraftingMenu`.
- **Echte Lücken:**
  1. **The Graveyard 4.0.0:** `charred_*` und `scorched_*` (Stamm, Holz, entrindet) haben kein Bretter-Rezept, die
     Bretter stehen nicht in `#minecraft:planks`. Diese Blöcke stehen in den Strukturen burnt_stump, burnt_tree_1/2,
     collapsed_house_1/2, fallen_beam, gallows und gallows_hill. Wahrscheinliche Ursache der Meldung.
  2. **Knochenstäbe:** `StaffRecipeLock` lässt nur Stab-Rezepte durch, die der Spieler freigeschaltet hat. Freigeschaltet
     werden sie durch das Advancement `graveyard:recipes/<farbe>_bone_staff` (einen Stab besitzen; der Lich droppt
     einen). NERB `DISABLED` schaltet nie etwas frei, also war kein Stab craftbar. Auf dem Server FAIL, nach dem Fix PASS.
  3. **Diagnose:** `/gamerule limited_crafting true` mit NERB `DISABLED` lässt gar nichts craften (Ergebnis leer).
     Standard ist `false`; Serverbetreibern sagen.
  - Andere Holz-Sonderfälle sind gewollt:
    - `betternether:gloomwood_transition_log` nur mit einem Gloomwood-Stamm.
    - Amaranita (BetterEnd) hat gar keine Rezepte.
    - Stalagnate- und Mushroom-Fir-Stiele (BetterNether) haben eigene `stem_to_log`-Rezepte.
- **Fix, Teil 1: Beach Craft 3.4.13** (`release/3.4.13` = `b148eb93`, CurseForge **10356216**, hochgeladen 14:21,
  freigegeben 14:27):
  - `data/raft/recipe/compat/graveyard/{charred,scorched}_planks_from_logs.json`: `#graveyard:charred_logs` → 4
    Bretter, `#graveyard:scorched_logs` → 4 Bretter, jeweils mit Load-Condition und Rezept-Advancement.
  - `data/minecraft/tags/item/planks.json`: beide Bretter als optionale Einträge.
  - 8 versengte Bretter + Kohle ergeben weiter verkohlte Bretter. Rezepte werden nach ID sortiert geprüft, und
    `charred_planks` kommt vor `scorched_planks`.
  - Bewusst in Beach Craft statt im Pack-Datenpaket: `wover-packs/dreamcraft-fixes` fehlt in der ersten Sitzung einer
    neuen Einzelspielerwelt.
- **Fix, Teil 2: `config/nerb-server.json5`** im Pack mit `recipeWhitelist: ["regex:graveyard:.*_bone_staff"]`.
  Die übrigen Werte entsprechen dem generierten Standard (`DISABLED`, `clearRecipeBookData: true`).
- **Testclient gegen das Server-Pack** (`-Pserver=127.0.0.1:25598 -Puser=DcTester`, Server offline, Spieler op):
  - WorldWeaver wies den Dev-Client ab (1599 statt 1580 Definitionen). Grund: 13 BetterEnd- und 6 BetterNether-Debug-
    Items mit der Bedingung `wover:dev_environment`.
  - `mixin/NoDebugItemsMixin` lässt `DevEnvironment.test()` bei `-Pserver` false liefern. Danach: „Join check: the 1580
    block and item definitions of this game are the server's“.
  - Nach einem Inventar-Screen fängt der erste Rechtsklick nur die Maus; der zweite öffnet die Werkbank.
  - `dcrun.sh` hat jetzt `DC_DISPLAY` (Standard 96).
- **Release-Check (ab jetzt Pflicht vor jedem Dreamcraft-Upload):** `tools/dctest/release_check.py --client-zip
  --server-zip --jars --out`, etwa 40 Minuten unter dem Build-Lock.
  - Testclient: aus dem Manifest der Zip (eigene Mods per Mod-ID aus dem Jar-Ordner, Fabric API und Neruina aus dem
    Dev-Start).
  - Szenen: Crafting im Einzelspieler (mit Durchlauf), Kochtisch, Kisten.
  - Server-Pack: Start, Neustart auf der eigenen Welt, `/datapack list enabled` (Pack-Datenpaket aktiv), Join,
    Crafting auf dem Server.
  - Ausgabe `report.md`/`report.json`, Exit 1 bei FAIL.
  - Ablauf: Dry-Run, dann Release-Check, dann Upload. Mods dürfen schon während des Checks hochgeladen werden (Plan mit
    `"packs": []` und derselben State-Datei).
  - Doku: `tools/dctest/README.md` (Abschnitt „Release check“) und `tools/weekly/README.md`.
  - Dem Nutzer am 16.12. die Liste gezeigt, mit Vorschlägen zum Ergänzen: Marktplatz, Quest-Check bei jedem Release,
    Update-Test, Zauber-Tasten, Dimensionen, BC-Checkliste, Shader und Leistung. Seine Antwort steht noch aus.
- **V1.6.11:** Release-Check 46/46 PASS. Im ersten Lauf startete der Server mit Java 21; `java()` nimmt jetzt nur
  Java 25. Client 10356649, Server-Pack 10356652 (hochgeladen 14:48 UTC, freigegeben 14:58/15:03 UTC). Bericht: `research/dreamcraft-v1611-2026-12-16/`.
  - Modpack-Repo `26.3` = `707420a`. Der Probelauf von `weekly_upload.py` nimmt die echten IDs schon hochgeladener Mods
    und lädt nie einen Mod hoch.
  - Die Hauptarbeitskopie `/home/user/Modpack-Development` steht noch auf `af10706`, mit den uncommitteten
    Film-Änderungen des TikTok-Agenten. Er wurde gebeten, vor seinem Commit zu mergen: `build.gradle` (`-Puser`)
    und `dctest.mixins.json` überschneiden sich.
  - Plan `tools/weekly/plan-2026-12-16-v1611.json`, State `state-2026-12-16-v1611.json`.
  - Overlay `$SP/ovl1611`, nur `config/nerb-server.json5`.
  - Unterschied zu V1.6.10: im Client nur Manifest und `nerb-server.json5`; im Server-Pack dazu die Jar
    3.4.12 → 3.4.13.
- **Neuer Auftrag (Nutzer, 16.12.):** Beim nächsten Update die Spell-Hotbar-Tasten 1–4 auf andere Tasten legen. Ein
  zweiter Spieler konnte mit einer Waffe in der Hand nicht per Taste 1 wechseln. Eigene Belegungen der Spieler dürfen
  nicht überschrieben werden.
  - Vorschlag an den Nutzer: X, Z, Feststelltaste, Maustaste 4. Laut Tasten-Scan vom 15.12. sind alle Buchstaben
    belegt; frei sind nur Feststelltaste, Maustaste 4 und Alt Gr, X nur im Kreativmodus.
  - Default Options 26.3.0.1 (Blay09, braucht Balm) setzt nur den Standard. Jede Taste, die schon in `options.txt`
    steht, gilt als „gesehen“ und bleibt (`KeyMappingDefaultsHandler`, `collectSeenKeys`). Bestehende Spieler bekämen
    die neuen Tasten also nicht; dafür braucht es eine einmalige Umstellung, z. B. als Quest-Icons-Feature.
  - Ziel: V1.6.12 mit der Wochenrunde 18.12.
- **Bisect-Community-Server (16.12., fertig):** „Dreamcraft Community Server“ (22 GB) läuft mit 26.3 und ist an V1.6.11
  angeglichen.
  - Die alte 1.20.1-Welt liegt in `/alte-welt-1.20.1/`. Eine Extra-Instanz ging nicht (15-GB-Grenze, die Welt hat 28,6 GB).
  - Tägliche Backups laufen; das vom 15.12. enthält die alte Welt komplett.
  - Vorgeneriert: Oberwelt r2500, Nether r1000, End r1500, Raft r1000.
  - Ablauf, Einstellungen und API-Grenzen: `dokumentation/01_dreamcraft.md`, Abschnitt „Community-Server“. Helfer
    `tools/bisecthosting.py`.
  - **Regeln:**
    - Vor jeder Änderung Backup prüfen.
    - `install` ohne Instanzname = Dateien löschen.
    - Löschen, Zurücksetzen oder Wipe nur mit ausdrücklicher Zustimmung.
  - **Nach jedem Bisect-Update** (Katalog-Jar, `type: "update"`):
    - die 8 von Bisect deaktivierten Mods wieder aktivieren;
    - `server.properties` zurück auf 8/6 und die MOTD;
    - das Datenpaket `beachcraft-3413-recipes` löschen, sobald die Jar 3.4.13 oder neuer ist.
  - Claims und Homes kommen mit V1.6.12 (Open Parties and Claims, Essential Commands).

## Stand 16.12.2026 (Abend) – Testliste erweitert, Spell-Tasten (Quest Icons 1.3.8), V1.6.12 vorbereitet

- **Testliste (Entscheidung beim Agenten, Nutzer 16.12.):** Ihm wichtig: Crafting, Chunk-Generierung, Server,
  Einzelspieler, neue Welt, Questbuch, Kontinuität zwischen Versionen („dass nichts verloren geht“). Umgesetzt im
  Release-Check (Modpack-Repo `26.3` = `5a3b768`, `7e17c41`), Liste in `dokumentation/01_dreamcraft.md`, Abschnitt
  „Testliste vor jedem Release“.
  - Neu: `tools/dctest/continuity.py` (Fakten der Zips, statische Vergleiche, Registry-Vergleich, Vergleichswelt),
    `nbt.py` (NBT lesen/schreiben), `WorldCheck.java` (`-Pscene=world`), `known_errors.json`,
    `continuity_allow.json` (leer).
  - Vergleichsbasis je Version: `research/dreamcraft-releases/<Version>/` (release.json, registry.json.gz,
    canary.tar.gz, report.md), angelegt mit `release_check.py --promote OUT` nach dem Upload. `--baseline DIR` nimmt
    eine bestimmte, `--no-baseline` keine.
  - Welt-Szene auf V1.6.11: 13/13 PASS. Danach CraftPresence-Meldungen („Unable to get … pack data“) als bekannt
    eingetragen.
  - Dungeons and Taverns 6.1.0: zwei Vorlagen laden nicht (Jigsaw-`final_state` mit `axys` bzw.
    `chisled_polished_blackstone`). Kein Fix im Pack, weil die Dateien „All Rights Reserved“ sind. Dem Nutzer einen
    Text für den Discord der Autoren gegeben.
- **Spell-Tasten (Auftrag 16.12., Tasten vom Nutzer bestätigt):** Quest Icons 1.3.8 (`26.3` = `efb9cbb`, Changelog
  `56787b9`, noch nicht veröffentlicht) hat `key_migrations` in `config/questsicons/pack_options.json`.
  - Eine Migration läuft einmal je Spielordner beim Start (`CLIENT_STARTED`). Eine Belegung zieht nur um, wenn sie noch
    auf `from` steht und `to` danach frei ist. F3-Kombinationen und Belegungen, die dieselbe Migration wegzieht, zählen
    nicht. Die Journal-Datei `config/questsicons/applied_key_migrations.txt` ist eine Spielerdatei (steht in
    `continuity.py` USER_FILES).
  - Dreamcraft (`dreamcraft-spell-keys`): Spell Hotbar 1–4 auf X, Z, Feststelltaste, Maus 4. Toolbar-Activator
    X → Punkt, EB-Undo Z → Minus, Traveler's-Backpack-Werkzeugwechsel Z → `grave.accent`, Xaero „Enlarge Minimap“
    Z → `left.bracket`.
  - Unit-Tests 7/7. Spieltest: `$SP/p1/sk/run.sh` (SpellKeys `-Pchecks=migrated`, Fälle Update, eigene Belegung,
    zweiter Start, Neuinstallation).
  - Hinweis an den Nutzer: Auf macOS wirkt die Feststelltaste in Spielen wie ein Schalter.
- **V1.6.12 (Wochenrunde 18.12.):**
  - Overlay `$SP/ovl1612`: `config/questsicons/pack_options.json` (mit `key_migrations`), `config/bhmenu/bhmenu.properties`
    (`pack_id` 19732 → 27187, Bisect-Liste: 27187 = „Dreamcraft 26.3 Fabric“, 19732 = 1.20.1; `partner_id` 4395
    bleibt), `config/EssentialCommands.properties`.
  - Neue Mods: Open Parties and Claims 636608 / Datei 9927864 (`fabric-26.3-0.34.1`, Client und Server, braucht Forge
    Config API Port, ist im Pack). Essential Commands 475964 / Datei 8944078 (`0.42.0-mc26.3`), nur im Server-Pack wie
    Ledger (`extra_server_jars`, in `pack/mods.json` mit `env: server`). Jars in `$SP/p1/new1612`.
  - Essential Commands gibt ohne Config jedem Spieler `/workbench`, `/stonecutter`, `/grindstone`, `/enderchest`,
    `/wastebin`, `/suicide` (Stufe 0). Die Config schaltet alles aus außer back, home (3), spawn, tpa, warp, afk,
    gametime. Teleport 3 s Verzögerung, Abbruch bei Bewegung und Schaden, Abklingzeit 5 s. Format von `home_limit`
    (`[3]`) im Server-Test prüfen.
  - OPAC-Standardwerte (Claims, Forceloads) im Server-Test ansehen, bevor sie auf den Bisect-Server gehen.
- **Lehren:** Gradle in den Mod-Repos immer mit `--no-daemon` (sonst bleibt je Lauf ein Daemon mit bis zu 0,9 GB).
  Ein `git worktree` des Archivs checkt 6,7 GB aus. Für Doku-Commits neben dem TikTok-Agenten deshalb den
  Sparse-Klon `$SP/arc` nehmen (`dokumentation/`, `memory/`, `research/dreamcraft-releases/`).
  Dort nie `git grep … <Commit>` oder `git log -S`: Dem Klon fehlen die Dateiinhalte, git lädt dann jede Datei samt Videos
  nach (23.12.: 1,4 GB). Nur im Arbeitsbaum suchen.

## Stand 16.12.2026 (spät) – Community-Server: Chatnachricht, Schutz, Standard-Server, ServerCore

- **Aufträge des Nutzers (16.12.):**
  - Alle 45 Minuten eine Chatnachricht auf dem Community-Server: eigener Server, Code (diktiert „K6007“, gemeint
    KASAX007) für 25 % im ersten Monat, klickbarer Link mit Dreamcraft 26.3 vorausgewählt. „Bitte prüft es.“
  - Ist der Server bereit für V1.6.12, und steht er im Pack als Standard-Community-Server? Ist der Spawn geschützt?
    „Über solche Sachen musst du dir auch Gedanken machen.“
  - Sicht- und Simulationsweite dynamisch nach TPS wie früher (er erinnerte „Maximum 32“; die alte ServerCore-Config
    hatte 10).
- **Umsetzung** (Einzelheiten in `dokumentation/01_dreamcraft.md`, Community-Server, „Stand am Abend des 16.12.“):
  - Datenpaket `tools/community-server/dreamcraft-server-ads` (Modpack `9bda7da`), Spieltest-Szene `chatad`
    (`ChatAd.java`), Link im Browser geprüft ($17.99 → $13.49).
  - Spawn-Schutz 16 und Chunk-Loader-Grenze (100 Chunks pro Spieler und Welt, 3 Tage offline) beim Einspielen.
    Werkzeug `$SP/p1/deploy_ads.py`: sichert die Dateien, startet nur neu, wenn niemand online ist.
  - Quest Icons 1.3.8: `default_servers` (`54a6e09`; `DefaultServers`, `DefaultServerRunner`, 7 Unit-Tests,
    Selbsttest-Schritt mit Screenshot `qi_default_servers`). Dreamcraft V1.6.12 trägt den Community-Server ein
    (`3d5d18b`). Release-Check: `KeyDump` schreibt die Serverliste, die Phase `keys` prüft sie bei Neuinstallation
    und Update (`56238bc`).
  - ServerCore 1.5.21 (CurseForge 550579/9702473, `env: server`) im V1.6.12-Serverpack mit eigener
    `config/servercore/config.yml` (`1a2ccf6`): Sicht 6–12, Simulation 4–8, Chunk-Tick 3–8, Mobcap 50–100 %, Ziel
    35 ms. Der Community-Server bekommt `tools/community-server/servercore-config.yml` mit Sicht 6–16 und Simulation
    4–10; jedes Server-Update überschreibt sie, also danach neu hochladen (README dort).
  - Probestart `$SP/p1/sc_smoke.py`: lädt die Pack-Config, `/servercore status`, dann die Community-Config per
    `/servercore reload`.
- **Mod-Updates:** 106 fremde Mods haben neuere 26.3-Dateien (`research/dreamcraft-mod-updates-2026-12-16.md`). Das
  ist nur ein Vorschlag an den Nutzer, als eigene Version mit vollem Release-Check, nicht in V1.6.12.
- **Offene Fragen an den Nutzer:** PvP auf dem Server aus? Höchste Sichtweite (Vorschlag 16)? Bisects öffentliche
  Serverliste im Partner-Panel freischalten? Warum fehlt das tägliche Backup vom 16.12.? (Letztes: 15.12., 02:01 UTC.)
- **Lehren:**
  - Bisect: manuelle Backups sind gesperrt (Limit 0).
  - „Starcatcher“ ist Bisects Schlafmodus, nicht die öffentliche Serverliste.
  - `files/contents` liest nur per POST.
  - Spawn-Schutz und Chunk-Loader-Config wirken erst nach einem Neustart. Vanilla-Spawn-Schutz gilt nur, wenn es
    mindestens einen Op gibt (`ops.json`: zwei), nur in der Spawn-Dimension und nicht für Ops. Er sperrt nur
    Spieler-Aktionen, keine Explosionen: dafür kommt der OPAC-Server-Claim.
  - ServerCore: `dynamic.enabled` ist ab Werk **aus**. Die Liste `dynamic-settings` senkt bei Last (über Ziel + 5 ms)
    den ersten Eintrag, der noch kann, und hebt bei Luft (unter Ziel − 5 ms) in umgekehrter Reihenfolge. Werte über
    dem Maximum setzt sie herunter. Fehlende Schlüssel ergänzt ServerCore beim Start und schreibt die Datei neu.
  - Bei Gradle in QI muss JAVA_HOME auf `/opt/jdk25/jdk-25*` zeigen. Ohne das meldet der Build „release version 25
    not supported“, und ein Daemon auf Java 21 bleibt stehen.

## Stand 16.12.2026 (19:00–20:00 UTC) – Spieltests grün, Zähler live, Spawn-Claim geprüft

- **Spell-Tasten:** Alle vier Fälle grün: Update 26/26, eigene Tasten 18/18, zweiter Start 12/12, Neuinstallation
  20/20.
  - Fall A war zuerst 23/26: Im Überleben kostet jeder Feuerzauber des Buchs eine Rune (`runes:fire_stone`). Ohne Rune
    zeigt das HUD „Missing Fire Rune“, obwohl die Taste stimmt.
  - Der Test gibt jetzt 64 Feuer-Runen (Modpack `ef7fb3e`).
- **Quest Icons 1.3.8:** Selbsttest 205/205, mit `default_servers` und Screenshot `qi_default_servers`.
- **Chatnachricht:** Zähler `#sent` im Ziel `dreamcraft_ads` (Modpack `f6e6cd7`, Test 13/13), live seit 19:28 UTC
  (`$SP/p1/deploy_counter.py`).
- **Spawn-Claim:** Szene `spawnclaim` (Modpack `aa9337e`), 11/11. Befehle und Ergebnisse in
  `dokumentation/01_dreamcraft.md` (Community-Server, Stand am Abend). Die Anleitung für den Nutzer:
  `/oclaims server claim ~-40 ~-40 ~40 ~40` am Spawn.
- **Freies Lock-Fenster:** Der TikTok-Agent filmt ab 20:00 UTC (B3 bis B6, Ende ca. 22:35) und meldet sich, wenn er den
  Lock freigibt. Danach laufen die Vergleichsbasis V1.6.11 und der Release-Check V1.6.12.
- **Lehren:**
  - Ein leerer 26.3-Server pausiert nach `pause-when-empty-seconds`. Dann ruft `tickServer` nur `tickConnection`
    auf: Konsolenbefehle gehen, aber weder Funktionen noch geplante Timer laufen. Nach `/reload` läuft der
    `load`-Tag erst, wenn jemand beitritt. Zum Prüfen also neu starten (niemand online) oder die Funktion von Hand
    aufrufen.
  - `tellraw` an Spieler steht nicht im Server-Log. Konsolenantworten stehen dort als `System chat: …`.
  - Der Test-Client (`tools/dctest/build/run/client`) hat bis zum Release die Mods der veröffentlichten Version. Neue
    Mods für einen Test von Hand dazulegen und danach wieder entfernen.
  - Ein Bash-Skript, das schon läuft, liest beim Austausch per `mv` weiter die alte Datei. Erst nach einem neuen
    Start gilt die neue.

## Stand 16.12.2026 (22:15 UTC) – Dreamcraft V1.6.12 hochgeladen, Spawn-Claim über die Konsole

- **V1.6.12** (Freigabe des Nutzers 20:00 UTC: „alles testen und dann hochladen … Server auf den aktuellen Stand“):
  - Inhalt: Quest Icons 1.3.8, OPAC 0.34.1, MezzConfig, nur im Server-Pack Essential Commands und ServerCore,
    105 Mod-Updates (ohne Tectonic 3.1.0 Beta), Meißel-Taste von Rechiseled 1.3 auf Komma (Migration).
  - Dateien: Client 10365462 (freigegeben 22:11), Server-Pack 10365464 (freigegeben 22:16 UTC). Die hochgeladenen Zips sind laut CRC gleich
    mit den geprüften.
  - Release-Check gegen V1.6.11: erster Lauf 111/115, die 4 FAIL behoben (Modpack 160c681, afdadd3, 966d73a), dann
    RUN3 65/65 PASS. Vergleichsbasis: `research/dreamcraft-releases/V1.6.12/`. Ausführlich:
    `dokumentation/01_dreamcraft.md`, Abschnitt V1.6.12.
- **Spawn-Claim:**
  - Das Datenpaket ging nicht: Minecraft parst Funktionen auf einem Worker-Thread, dort lädt OPACs `server`-Literal
    nicht. Außerdem muss der ausführende Spieler selbst OP sein.
  - Hochladen fertiger Dateien geht auch nicht: Die Datei-API von Bisect schreibt nur UTF-8-Text (Test: 5 Zeichen
    wurden 7 Bytes).
  - Neu: `tools/community-server/spawn_claim.py SERVER claim|check|watch [OP]` (Modpack 06089e6). Test
    `SpawnClaim -Pconsole` 7/7.
  - OPAC antwortet in der Konsole („Finished claiming the chunks from (26, 13) to (31, 18) as Server Claim …“),
    nicht im Chat des Spielers.
- **Essential Commands:** `/spawn set` braucht OP-Stufe 4 und nimmt die Position des Spielers (`MinecraftLocation(player)`).
  Ohne gesetzten Spawn antwortet `/spawn` „no spawn set“. Die Daten liegen in `world/essentialcommands/world_data.dat`
  (gzip-NBT: `spawn`, `warps`, `_sv`). iwaL hat in `ops.json` Stufe 4.
- **Offen:**
  - Server-Pack markieren (Nutzer): erledigt (gemeldet 22:30 UTC). Danach läuft `serverupdate1612.sh` (wartet auf
    den Bisect-Katalog, dann Sicherung, install, align, start), dann `spawn_claim.py watch`.
  - iwaL macht `/spawn set` am Spawn.
  - Sichtweite bis 16: vom Nutzer bestätigt.
- **Lehren:**
  - Die Bisect-API für Tagessicherungen liefert bei jedem Aufruf eine andere Teilmenge. Mehrmals abfragen und
    vereinigen.
  - Beim Neupacken nach einem Fix die Zips gegen eine CRC-Liste der geprüften vergleichen (`zips1612_tested.json`):
    Bei V1.6.12 waren sie gleich.

## Stand 16.12.2026 (22:45 UTC) – Dreamcraft-Beschreibung korrigiert

- Der Nutzer meldete per Screenshot: Die Beschreibung beginnt mit `![Dreamcraft](…bh_header.png)` und
  `**A story-driven adventure on Minecraft 26.3**` als Text. Das Bild selbst lädt (HTTP 200).
- Ursache: Im gespeicherten Text waren diese Stellen Markdown in einem HTML-Block (`<p style>`, `<h3 style>`).
  CurseForge setzt das dort nicht um. Dazu 7 Zeilenumbrüche als zwei Leerzeichen statt `<br>`. Der Rest war gleich
  dem Repo, außer dem vom Nutzer eingetragenen Bisect-Modpack 27187.
- Neu gebaut mit `make_images_v16.py … facts html` (Modpack `58c3e6b`): reines HTML, `BISECT`-Link mit 27187,
  255 Mods im Zahlenbild und in der Liste. Übergabeseite Version 28 (Konfiguration `$SP/hand/mkconfig1612.py`).
- Offen (Nutzer): einfügen in der Source-Ansicht, Kurzbeschreibung mit 255 Mods.
- **Lehre:** Live-Beschreibung lesen mit `curl https://api.cfwidget.com/545167` (Feld `description`, gerendert) und
  gegen `docs/curseforge/description.html` vergleichen. Dem Nutzer immer raten, nur in der Source-Ansicht zu ändern.

## Stand 17.12.2026 (00:00 UTC) – Warten auf den Bisect-Katalog, Server-Pack-Markierung prüfbar

- Der Server-Pack 10365464 ist markiert (22:26:50 UTC, `dateModified`). Der Bisect-Katalog (Jar 3770) stand um
  23:45 UTC noch auf 1.6.11. Früher kam er 24 bis 29 Minuten nach der Markierung (V1.6.10: 08:28 → 08:56,
  V1.6.11: 15:27 → 15:50). Sein `updated_at` zeigt seit etwa 22:12 UTC „2026-12-17T03:45:29Z“, eine Zeit in der
  Zukunft. Vielleicht liest Bisect dann neu ein; sicher ist das nicht.
- `serverupdate1612.sh` (PID 10576) fragt bis etwa 08:15 UTC und zieht dann selbst um. Steht der Katalog am Morgen
  noch auf 1.6.11, soll der Nutzer Bisect bitten, den Eintrag neu einzulesen. Andere Wege gibt es nicht:
  `files/pull` antwortet 204, es kommt aber nichts an; `files/wget` ist nur für Mitarbeiter; SFTP läuft auf Port 2022.
- **Server-Pack-Markierung prüfen geht automatisch:** `https://www.curseforge.com/api/v1/mods/<Projekt>/files/<Datei>`
  mit User-Agent `Kasax007-release/1.0` liefert beim Hauptfile `hasServerPack`. Die Liste aller Versionen gibt
  `…/files?pageSize=50&sort=dateCreated&sortDescending=true`. Ergebnis vom 16.12. steht in 08: Bei Dreamcraft fehlen
  V1.1, V1.2.1, V1.4.2, V1.6.1, V1.6.2, V1.6.7 und V1.6.9 (optional). Im Challenge-Craft-Pack ist alles markiert.

## Stand 17.12.2026 (00:35 UTC) – Community-Server läuft mit V1.6.12

- Bisects Katalog zog um 00:13 UTC nach, also 1 h 46 min nach der Markierung. Ein Container-Neustart um 00:11 hatte
  `serverupdate1612.sh` beendet; es wurde um 00:12 neu gestartet.
- **Erster Versuch gescheitert (meine Schuld):** `install()` wartete auf `status` statt auf `is_installing`.
  `align()` lief mitten in Bisects Install, verglich undekodierte Namen (`%2b`) und verschob 142 Jars sowie die neue
  Start-Jar. Der Server startete nicht. Das Skript meldete trotzdem „UPDATED“, weil es den alten Log las.
  Offline war er 00:18:44–00:28:14.
- **Behebung:** `$SP/p1/fix1612.py`: zweiter Install mit Warten auf `is_installing` (24 s), Angleichung dekodiert
  (215/215), dann Start. Danach Chunk-Loader-Grenzen (vom Install auf Pack-Standard gesetzt) zurück auf 100 / 4320
  und ein Neustart um 00:31.
- **Werkzeug für die nächsten Versionen:** `tools/community-server/server_update.py` (Modpack `59837cf`), Aufruf
  `server_update.py cea4ac7f VERSION ZIP check|snapshot|install|align [--dry]|start|all`. Lehren in 07.
- Spawn-Claim-Wächter läuft seit 00:30 UTC (PID 7122, Log `$SP/p1/spawnclaim_watch.log`, höchstens 12 h). Offen
  (Nutzer): online kommen, danach `/spawn set` am Spawn.
- Auf dem Server liegen `/alte-mods-V1.6.11` (alte Jars, alte Start-Jar, Rezept-Datenpaket), `/alte-mods-V1.6.12-extra`
  (leer) und `/sicherung-vor-V1.6.12/` (Welt-Zip, 1,39 GB). Nichts löschen ohne Zustimmung.
- Modpack `26.3` = `59837cf`. Davor kam der Film-Harness des TikTok-Agenten (`5b205c6`, geprüft: alle Film-Mixins
  sind ohne Film-Schalter wirkungslos, `require = 0` für Iris und Sodium).

## Stand 17.12.2026 (00:45 UTC) – TikTok v3 „The Dream“ fertig

- **Ergebnis:** 2:05,9, 1080×1920, 30 fps, 49 Clips aus 41 Shots, Spieler iwaL in jeder Szene. Das Konto „Ival“
  gehört jemand anderem. Whisper findet 100 % der 301 Wörter. Musik „Five Armies“ (Kevin MacLeod, CC BY 4.0).
  Dem Nutzer als volle Dateien geschickt.
- **Ablage:**
  - Archiv `dreamcraft/tiktok-v3/` (Teile je unter 72 MB) und `footage/dc3/` (41 Shots, CRF 16, mit Ton-Protokoll),
    Commits `372dc68`, `92f4a78`.
  - Film-Harness im Modpack `5b205c6` (von mir geprüft: Mixins nur mit Film-Schaltern aktiv, `require = 0` für Iris und
    Sodium).
- **Neu bauen:**
  1. Frames aus `footage/dc3/<shot>.mp4` nach `$SP/tt3/film/<shot>/f%05d.jpg` zurückholen, `.sounds.jsonl` und
     `.shot.json` dazulegen.
  2. Stimme mit `tools/tts_kokoro.py v3`.
  3. `tt3.py --endcard --deliver` (etwa 8 min auf 4 CPUs).
- **„250+ Mods“:** CurseForge zählt die Client-Mods ohne die 2 Shader-Packs, also 251 in V1.6.11 und 253 in V1.6.12.
  `mods.json` in V1.6.12 hat 255 Einträge, darunter Server-Mods.
- **Harness-Lehren** (Einzelheiten in `tools/dctest/README.md` und `PLAN.md`):
  - Direkt nach einem Teleport sind die Chunks nicht geladen. `getHeight` liest dann den Weltboden; erst nach `ready()`
    suchen.
  - Im Hochformat bei FOV 80 ist der halbe Bildwinkel nur etwa 25°: seitlicher Versatz unter 0,35 × Abstand.
  - Mit Shadern 1,15–2,1 s pro Bild, VmHWM bis 11,7 GB bei 6 GB Heap.
- **Optional (Nutzer):** Limiter auf −1 dBTP, Untertitel über dem Leviathan (siehe 08).

## Stand 17.12.2026 (03:00 UTC) – erste Nacht mit V1.6.12, Tagessicherungen fehlen

- **Spieler:** Von 00:31 bis 02:40 UTC kamen 14 Spieler (16 Logins), ohne Lag-Warnung. Es gab 15 Tode, 8 davon durch
  den Gelid (Schnee-Zombie aus Variants & Ventures). Ein neuer Spieler starb zweimal innerhalb einer Minute. Der Log
  zeigt Serverzeit (UTC+1). Spielernamen nicht ins Archiv, es ist öffentlich.
- **Spawn-Claim:** Der Wächter (PID 7122) läuft bis etwa 12:30 UTC und wartet weiter auf iwaL. Ohne Op online geht es
  nicht: OPACs Server-Claim braucht einen Op-Spieler als Quelle. Keinen anderen Spieler oppen.
- **Tagessicherungen:** die neueste vom 15.12., 02:01 UTC; die vom 16. und 17.12. fehlen. Der Server belegt 34,9 GB,
  davon 30,7 GB `/alte-welt-1.20.1`. Die Ursache ist offen; der Nutzer soll den Bisect-Support fragen. Den alten
  Server nur mit seiner Zustimmung löschen (vorher herunterladen).
- **Walkers 8.4.0:** NullPointerException in Player Ability Lib beim Login und Respawn, abgefangen (Lärm im Log).
- **Lehren:**
  - Ordnergrößen auf dem Server: rekursiv über `files/list` summieren (nur lesend; für alles etwa 1200 Aufrufe, 10 min).
  - Das Ausgabeformat von `execute if entity` ist „Test passed. Count: N“ (Punkt, nicht Komma).
  - `time query daytime` gibt es in 26.3 nicht mehr (Zeitleisten).
  - Bisects Hilfeseiten (`help.bisecthosting.com`) lehnen automatische Abrufe ab (403); die alten Wissensdatenbank-Links
    leiten dorthin um.

## Stand 17.12.2026 (17:45 UTC) – Spawn-Claim gesetzt

- **Spawn-Claim:** gesetzt um 17:41 UTC, als iwaL online kam (zweite Wächter-Runde ab 12:31 UTC; die erste endete um
  12:30 ohne iwaL). TNT-Prüfung 26/26 PASS. `/spawn set` hat der Nutzer um 17:42 UTC gemacht: 476,1 / 110 / 253,0, im
  Claim. Damit ist der Spawn fertig.
- **Erster Tag:** 32 Spieler bis 17:43 UTC, keine Lag-Warnung.
- **Tod und Items:** Kein Grab-Mod für 26.3 Fabric auf CurseForge (Universal Graves nur 26.3-Snapshot, Corpse und
  GraveStone nur NeoForge). Death Backup (Serilum) ist im Pack: `/deathbackup list`, `/deathbackup load <Nummer>`,
  `/deathbackup view <Nummer>`, nur für OPs, laut Beschreibung auch für andere Spieler und von der Konsole.
- **Walkers:** Außer der PAL-Meldung bei 10 Logins „CurrentShape: Failed to decode value "minecraft:empty"“ (harmlos).
- **Lehren:**
  - Der Login steht im Log als „System chat: <Name> joined the game“ (26.3 schreibt Systemnachrichten mit „System
    chat:“). Muster für Namen also nicht an „]: “ binden.
  - Binärdateien (NBT) vom Server: `POST /servers/<id>/files/contents` wie `bh.read`, aber die Bytes nicht als UTF-8
    dekodieren (GET gibt 405). Essential Commands speichert Spawn und Warps in `world/essentialcommands/world_data.dat`.
  - Im Hintergrund wartende Befehle enden nach 2 Stunden; für lange Wächter neu starten und den Wächter selbst länger
    laufen lassen (`spawn_claim.py watch` höchstens 12 h, dann neu starten).



## Stand 18.12.2026 (00:40 UTC) – Dreamcraft V1.7.0 gebaut und getestet, wartet auf Freigabe

- **Auftrag (19:40 UTC):** großes Update statt V1.6.13, Mod-Liste des Nutzers, jede Mod testen, Welten spielbar
  halten, Quests, Admin-Werkzeuge, /rtp für alle; Hochladen erst nach seiner Freigabe. Zusammenfassung als
  Übergabeseite (Artifact „Dreamcraft V1.7.0“).
- **Modpack-Repo:** Branch `dreamcraft-1.7` (von `26.3` = 59837cf abgezweigt). Bau: `$SP/maj/tools/mk17.py VERSION OUT`
  ruft `tools/repack.py` mit den V1.6.12-Zips, `--file` aus `pack/mods.json`, `--jar` für die Server-Jars
  (`$SP/maj/srvjars17`, echte Dateinamen), `--overlay pack/overrides`, `--modlist`, `--readme-add`.
- **Inhalt:** 67 neue Mods (Client 319, Server-Pack 274 Jars, 580 MB), 5 Updates, Quests 438. Nicht aufgenommen: JAMD +
  Trenzalore (Client hängt), Nameless/Fancy Trinkets (Trinkets Updated nur auf Modrinth), JEBr (Server startet
  nicht), C2ME, Amplified Nether, Geophilic, Sparse Structures, Cull Leaves, Loot Integrations, DeathLogPlus, Carpet,
  SDRP (braucht Discord-App des Nutzers).
- **Wichtige Erkenntnisse:**
  - End Remastered nimmt ein Auge nur in einem vollständigen Ring aus 12 Rahmen (`AncientPortalFrame.isFrameAbsent`).
  - Essential Commands: /rtp nur für OPs (Stufe 2); mit Permissions-API fällt jeder Befehl auf mindestens Stufe 2.
    Lösung FastRTP (Server, frei für alle, auch /rtpback). FastRTP wählt je Achse, nicht im Kreis: eine Achse
    `minRadius`–`radius` (in Chunks), die andere ±`radius`; diagonal also bis √2 × radius. Mitte = Weltgrenzen-Mitte.
  - Stoneworks 26.3.5 löscht 16 Blöcke von 26.3.4: Mod-Updates nie ohne Registry-Vergleich (Release-Check) übernehmen.
  - Neue Mods bringen neue Doppelbelegungen; `defaultoptions/keybindings.txt` setzt sie auf `key.keyboard.unknown` oder
    eine freie Taste. Die Berichtszeile des Release-Checks kürzt: alle Paare selbst gegen `keys.json` der Basis rechnen.
  - Walkers 8.4.0 loggt bei jedem Beitritt „PlayerAbilityLibIntegration couldn't succeed“ (PAL aus Essential Commands,
    abgefangen, schon in V1.6.12): harmlos, in `known_errors.json`.
  - Spell Engine (RPG Series): Gewicht gilt pro Item eines Tags; neben den Injektoren gibt es einen Fallback für alle
    übrigen Kisten. Ein Injektor ohne Einträge hält den Fallback fern.
  - Speicher: Test-Client (5G) + Test-Server (6G) sprengen die Speichergrenze der Sitzung (Client bei 7,8 GB
    beendet). Zusammen jetzt 4G + 4G (`DC_XMX`, `release_check.py`).
  - CTOV ersetzt Vanilla-Dörfer an denselben Stellen; Epic Villages wollte 70/30 (zurück auf 34/8 per Structurify).
  - Incendium ersetzt das Nether-Gelände (`dimension/the_nether.json`, `noise_settings/nether.json`).
  - JEI hat keine eigene Item-Größe; Item-Größe = Inventargröße × GUI-Größe.
  - `/spark health` lädt einen Bericht ins Netz hoch: im Test nicht mehr benutzen.
  - Befehle, die ein Text nennt, immer im Spiel prüfen, als OP und als normaler Spieler. Essential Commands 0.42.0 hat
    kein `/sethome` (Homes: `/home set <Name>`, `/home <Name>`); OPAC heißt `/oclaims`, `/oparties` (`/opac` sind die
    Einstellungen); Death Backup lädt mit `/deathbackup load <Nummer> <Spieler> confirm`. Positive Erwartungen im Test
    beginnen mit einem Ausschluss von „Unknown or incomplete command“ und `<--[HERE]`, sonst zählt die Fehlermeldung
    als Treffer (sie wiederholt den getippten Befehl). Admin-Test (`mkplan_admin.py`): 40/40 am 18.12. um 00:31 UTC.
- **Offen beim Nutzer:** Freigabe zum Hochladen und für den Community-Server; Entscheidungen (End-Augen, Klassen-
  Rüstung in Klassen-Gebäuden, JEI-Screenshot, SDRP, Krypton/FastBoot).

## Stand 18.12.2026 (02:40 UTC) – Backup-Nachprüfung

- Bisect-Tagessicherungen: weiter keine seit 15.12. 02:01 UTC (6 Abfragen, zusammen 13 Einträge 3.12.–15.12.). Von der
  26.3-Welt gibt es keine Bisect-Sicherung; nur das eigene Welt-Zip `/sicherung-vor-V1.6.12/` (1,49 GB, 17.12. 00:19
  UTC) auf demselben Server. `.pxarexclude` (nur `plugins/NMinimap/cache*`) ist nicht der Grund. Ursache offen,
  Nutzer fragt den Support; vor dem V1.7.0-Update sichert `server_update.py` die Welt selbst.
- Spawn-Claim-Wächter: fertig am 17.12. 17:42 UTC (TNT 26/26), Prozess beendet.

## Stand 18.12.2026 (08:45 UTC) – Dreamcraft V1.7.0 hochgeladen, Community-Server wartet auf den Katalog

- **Freigabe des Nutzers (06:15 UTC)** mit Bedingungen: Quests für QoL-, Schmuck- und Tech-Mods (Energized Power,
  Crafting on a Stick, XP Tome), alle Koch-Mods im Kochkapitel, keine zu volle Welt („das überlasse ich deinem
  Judgment“), alles getestet. Server-Update, wenn niemand online ist, sonst mit 30-Minuten-Ankündigung.
- **Umgesetzt:** Quests 461 in 18 Kapiteln (eigenes Kapitel Energized Power mit 20 Quests), 29/29 neue Quests im Spiel
  erfüllt; Strukturdichte gemessen und per Structurify angepasst (Meeresgrund 179 → 142, Nether 158 → 90); Muffler-
  Knopf über dem Inventar. Quest Icons brauchte kein Update.
- **Upload:** Client **10404392** (08:01 UTC, sofort frei), Server-Pack **10404794** (08:30 UTC, frei 08:40 UTC).
  Markieren macht der Nutzer; prüfbar mit `hasServerPack` (siehe Stand 17.12. 00:00 UTC), um 08:45 noch `False`.
- **Upload-Grenze 500 MiB** (Details in 07): Das Server-Pack ist mit `tools/slim_server.py` verschlankt (Client-Mods und
  WorldEdit raus, 261 Mods, 496,7 MiB). Release-Check darauf: 55/55 PASS (`$SP/maj/rc17e`).
- **Community-Server:** `serverupdate170.sh` läuft losgelöst (PID 15547, Log `$SP/maj/serverupdate170.log`): Katalog
  alle 5 Minuten, bei „1.7.0“ Schnappschuss und `server_update.py … all --announce 30`. Um 08:30 UTC 5 Spieler online.
  Die Welt geht vorher nach `/sicherung-vor-1.7.0`, alte Jars nach `/alte-mods-vor-1.7.0` (darunter WorldEdit; zurück,
  falls der Nutzer es auf dem Server nutzt).
- **Danach prüfen:** 261 Mods, 461 Quests, BCC zeigt V1.7.0, FastRTP (Mitte = Weltgrenzen-Mitte; Spawn 476/253),
  Community-Einstellungen, Log. Dann Vergleichsbasis V1.7.0 (`release_check.py --promote`) und die Übergabeseite.

## Stand 18.12.2026 (11:30 UTC) – Community-Server auf V1.7.0, Axolotl-Fehler, V1.7.1 vorbereitet

- **Server-Update:** Markierung durch den Nutzer 09:15 UTC, Bisect-Katalog 1.7.0 um 10:06 (51 min), Countdown ab 10:07
  (6 Spieler), Stopp 10:37, Weltsicherung `/sicherung-vor-1.7.0/world-archive-2026-12-18T103755Z.zip` (1,76 GB),
  Install 24 s, 261/261 Mods, Start 10:40. Geprüft: 0 ERROR, 461 Quests, BCC „V1.7.0“, server.properties gleich,
  /rtp im vorgenerierten Gebiet. Bisects Update ersetzt `mods/` und `config/` ganz: alte Jars sind weg (nicht
  verschoben), Configs ohne Gegenstück im Pack auch. Die Chunk-Loader-Grenzen standen danach auf den Standardwerten;
  live zurückgesetzt (SuperMartijn642s Config Lib liest geänderte Dateien neu). `server_update.py` (f52796a) setzt die
  Einstellungen jetzt auch nach dem Start und hat den Schritt `settings`.
- **Container-Neustart 09:45 UTC:** Die losgelöste Kette (setsid) war nur beim Katalog-Abfragen; neu gestartet.
- **Vergleichsbasis V1.7.0:** voller Release-Check rc17f 121/121 auf den hochgeladenen Zips, im Archiv (e9b3437).
- **Axolotl-Fehler (gefunden im Server-Log nach dem Update):** More Axolotl Variants API 2.4.0 liest das alte Feld
  `Variant` nur als Text (Vanilla 26.3 speichert eine Zahl 0–4) und ersetzt Vanillas eigenes Lesen; jedes alte Axolotl
  lädt als `minecraft:lucy` und bleibt nach dem Speichern rosa. Eimer sind nicht betroffen. Keine neuere MAVAPI-Version.
  - Korrektur: eigene Mod **Dreamcraft Fixes 1.0.0** (`tools/dcfixes`, MIT, Mixin am RETURN von
    `Axolotl.readAdditionalSaveData`, Priorität 1500: fehlt `variant` und ist `Variant` eine Zahl, `setVariant` erneut).
    Getestet: /summon 10/10, echter Ladeweg aus gespeichertem Chunk 5/5 (ohne Korrektur alle lucy), nach Neustart 5/5.
  - Release-Check prüft das jetzt (`axolotl_checks`, Gruppe continuity).
  - **V1.7.1** = V1.7.0 + Dreamcraft Fixes (Client: `overrides/mods`, Server: `--jar`), `tools/mk171.py`, Changelog
    `docs/curseforge/changelog-26.3-V1.7.1.md`, Upload-Skript `$SP/maj/tools/upload171.py`. **Upload wartet auf die
    Freigabe des Nutzers.**
- **Jars können nicht direkt auf den Server** (Upload über Port 8080, Proxy nur 443): die Korrektur kommt nur über das
  Pack und den Bisect-Katalog. Binärdateien LESEN geht (`files/contents` liefert die Bytes unverändert).
  `files/decompress {root, file}` entpackt in `root` (mit einem Probe-Archiv in `/dc-entpack-test` geprüft); die
  Sicherung ist dafür in `/sicherung-vor-1.7.0/world` entpackt (beides nicht gelöscht, Entscheidung beim Nutzer).
- **Folgen auf dem Server:** 6 Axolotl umgefärbt (wild, inzwischen normal verschwunden). In der ganzen Sicherung 15
  Axolotl, alle in der Oberwelt, 2 davon benannt (bleiben für immer), beide in der laufenden Welt noch unberührt.
  Vorbeugendes Umfärben per `data merge entity` wurde vom Auto-Modus blockiert; liegt beim Nutzer.

## Stand 18.12.2026 (13:00 UTC) – Decocraft-Absturz gefunden und abgesichert, V1.7.1 mit Dreamcraft Fixes 1.1.0

- **Release-Check V1.7.1 (rc171):** Start 3 stürzte beim Laden der V1.7.0-Vergleichswelt ab (StackOverflowError in
  Decocraft 4.0.3). Ursache: `DecoFootprintRepair.onChunkLoad` legt fehlende Füllblöcke jedes Möbelstücks in Luft;
  eine Spüle (`rest_on_below`) fragt die Kollisionsform des Blocks darunter ab (`restOffset`), ein Füllblock antwortet
  mit der Form seines Hauptblocks, und ist das die Spüle selbst, endet es nie. Der Kanarienvogel hatte alle 1.218
  Decocraft-Blöcke dicht nebeneinander ohne Füllblöcke. Reines V1.7.0 (volles Server-Pack mit WorldEdit) hing auf
  derselben Welt bei „Preparing spawn area 4 %“ (Lithiums Hopper-Hook für WorldEdit lädt dann blockierend).
- **Auch im Spiel möglich** (`tools/dctest/deco_test.py`): Spüle auf Spüle, Spüle frei, Spüle neben Arbeitsplatte →
  Absturz beim nächsten Laden des Chunks; Spüle auf Arbeitsplatte allein: sicher. Mit **Dreamcraft Fixes 1.1.0**
  (Mixin `@WrapMethod` an `DecoAnimatedBlock.restOffset`, Positionen pro Thread, eigene optionale Mixin-Konfig nur mit
  Decocraft) kein Absturz; auch der alte Kanarienvogel lädt, mit dem Füllblock unter der Spüle.
- Community-Server: Ledger-Suche nach allen 26 Spülen seit dem Update ohne Treffer (nur lesend).
- **Release-Check:** Kanarienvogel ohne Decocraft-Blöcke (`continuity.SKIP_BLOCK_NAMESPACES`), V1.7.0-Kanarienvogel neu
  gebaut (rc17g, 18.490 Blöcke) und in der Vergleichsbasis ersetzt. V1.7.1 mit 1.0.0 gegen die neue Basis: 58/58
  (static, server). V1.7.1 jetzt mit 1.1.0 neu gebaut (Modpack 8f805bf), voller Release-Check rc171c läuft.
- Upload von V1.7.1 wartet weiter auf die Freigabe des Nutzers.
- **13:00 UTC, mit Freigabe des Nutzers (genau dieser Befehl):** Die 2 benannten Axolotl auf dem Community-Server per
  `forceload` geladen (beide wurden dabei wie erwartet `lucy`), mit `data merge entity <UUID> {variant:"…"}` auf ihre
  Farbe aus der Sicherung gesetzt (türkis, braun), Chunks wieder freigegeben. Gegengeprüft in den gespeicherten
  Entity-Dateien: neues Feld `variant` mit der richtigen Farbe, altes Zahlenfeld weg. Damit sind sie unter V1.7.0 und
  V1.7.1 sicher.

## Stand 18.12.2026 (15:00 UTC) – Rejoin-Meldung geprüft, V1.7.1 hochgeladen

- **Spielermeldung (über den Nutzer):** nach „Hauptmenü und wieder beitreten“ durch die Welt gefallen (Blöcke sichtbar).
  Der Nutzer: Der Spieler hatte eigene Mods dazugenommen; trotzdem gegenprüfen und als feste Prüfung aufnehmen.
- **Neuer Test `RejoinCheck`** (Gruppe `rejoin` im Release-Check, Modpack 20bcf49): Einzelspieler (neue Welt, zweimal
  Speichern und zum Titel und dieselbe Welt im selben Spiel wieder öffnen, Reise in neues Land, dort verlassen und
  wieder beitreten) und Server (beitreten, trennen, wieder beitreten, zweimal, Reise, wieder beitreten, auf der Welt der
  letzten Version). Prüft je 10 s nach dem Zeichnen: auf dem Boden, nicht tiefer, echter Client-Chunk (kein Bobby-
  Ersatz), im Einzelspieler auch Server-Chunk geladen und entity-ticking.
- **Ergebnis V1.7.1:** Einzelspieler 6/6, Server 6/6 (rc171r4, rc171r5 = 62/62). Unser Pack hat den Fehler nicht; Bobby
  war aktiv (Client-Chunks wuchsen mit jedem Beitritt), der Chunk unter dem Spieler war trotzdem immer echt.
- Fallen im Test: `/spreadplayers` findet in diesem Pack keinen „sicheren“ Platz (10.000 Versuche, Meldung „spread of at
  most 0.00“); die Reise teleportiert jetzt zum ersten trockenen Platz nahe einem von sechs Zielen (1500/−900 ist Ozean,
  −1400/1100 Land). Ein abgestürztes Prüfskript ließ seinen Test-Server laufen (Port belegt beim nächsten Lauf); der
  Server wird jetzt per `atexit` gestoppt.
- **Upload V1.7.1** (Freigabe des Nutzers „Ja“, nach grünem Doppel-Check): Client **10412979** (14:55 UTC), Server-Pack
  **10412981** (14:56 UTC). Markieren macht der Nutzer. Volle Prüfung der hochgeladenen Zips: rc171c 122/122.
- Server-Update auf V1.7.1 (`$SP/maj/tools/serverupdate171.sh`, gleicher Ablauf wie V1.7.0) wurde vom Auto-Modus
  blockiert; liegt beim Nutzer.


## Stand 18.12.2026 (16:05 UTC) – Pack-Korrekturen zentral in Quest Icons, V1.7.1 neu hochgeladen

- **Regel des Nutzers (18.12.):** Keine eigene Jar, die nicht auf CurseForge liegt, in ein CurseForge-Modpack (wird
  normalerweise abgelehnt; eine neue Mod braucht lange zur Freigabe). Korrekturen für andere Mods gehören **zentral in
  Quest Icons**, jede einzeln per Schalter aktivierbar, nur aktiv, wenn ein Pack sie einschaltet. Beach Craft trägt keine
  Pack-Korrekturen mehr. Nach so einem Umbau nur „Schalter an / aus“ prüfen, nicht die ganze Test-Suite.
- **Quest Icons 1.3.9** (26.3 = a2efd20, CurseForge **10414350**, freigegeben 15:57 UTC): `"pack_fixes"` in
  `config/questsicons/pack_options.json`, Standard aus, Mixin-Konfig `questsicons.packfixes.mixins.json` mit Plugin
  (`net.kasax.questsicons.packfix`), liest die Schalter einmal beim Start (Änderung braucht Neustart), wendet einen Mixin
  nur an, wenn sein Schalter an ist und alle Mods da sind. Log: „Pack fixes switched on in …“ und je Mixin „Pack fix X is
  active (Klasse)“. Die vier Schalter: `axolotl_legacy_variant` (mavapi), `decocraft_sink_loop` (decocraft),
  `betterend_tree_fur` (betterend, aus Beach Craft), `farming_market_displays` (farmingforblockheads + nerb, aus Beach
  Craft). Neue Korrektur = Eintrag in `PackFix` + Mixin + Zeile in der Mixin-Konfig; Unit-Test prüft, dass beides passt.
- **Beach Craft 3.4.14** (release/3.4.14 = 26.3 = 8212015e, CurseForge **10414351**, freigegeben 15:57 UTC): ohne
  `compat/betterend` und `compat/market`.
- **Schalter-Test** (`tools/dctest/switch_check.py` + `deco_test.py`, Server mit allen V1.7.1-Mods): an = alle vier
  aktiv, alte Axolotl 4/4 richtig, Decocraft kein Absturz; aus = nichts angewendet, Axolotl lucy, Decocraft
  StackOverflowError. Client-Start mit dem neuen Pack (rc171s): Korrekturen auch dort aktiv, erster Beitritt PASS.
  `farming_market_displays` hat mit NERB 0.6.2 nichts zu tun (NERB behält die Rezeptanzeigen selbst; auch Beach Craft
  3.4.13 griff seitdem nie ein) – kein „kept N Market offers“ erwartet.
- **V1.7.1 neu gebaut** (`tools/mk171.py`, Modpack 8e7e4b4): V1.7.0 + QI 1.3.9 + BC 3.4.14 + Schalter an; Vergleich
  mit dem ersten Bau (`$SP/maj/tools/check171.py`): sonst nichts anders, Server-Pack 261 Mods, 496,7 MiB.
  Hochgeladen: Client **10414512** (16:02 UTC, freigegeben 16:08), Server-Pack **10414515** (16:03 UTC, freigegeben 16:13). Der erste Upload 10412979 /
  10412981 (mit der Fremd-Jar „Dreamcraft Fixes“) soll der Nutzer auf CurseForge löschen; das neue Server-Pack markiert
  der Nutzer nach der Freigabe.
- Die Server-Update-Kette (`serverupdate171.sh`) wartet weiter auf „1.7.1“ im Bisect-Katalog und nimmt das neu gebaute
  `$SP/maj/out171/…Server Pack.zip` (gleich dem hochgeladenen).
- Vergleichsbasis V1.7.1 noch nicht erstellt (kein voller Lauf gewünscht); der nächste Release-Check vergleicht sonst
  mit V1.7.0.

## Stand 18.12.2026 (20:05 UTC) – Community-Server auf V1.7.1, mit Panne beim Update

- Katalog zeigte 1.7.1 um 19:15 UTC; Kette: Sicherung 19:16, 30-Minuten-Countdown (2 Spieler online), Stopp 19:46,
  Welt-Zip `/sicherung-vor-1.7.1/world-archive-2026-12-18T194648Z.zip` (1,81 GB), Installation.
- **Panne:** Bisect hatte den Katalog aus dem **Client-Pack** gebaut (Server-Pack noch nicht markiert): 283 Jars statt
  261, Client-Mods drin, reine Server-Mods fehlten. CurseForge speichert `QuestIcons-1.3.9+26.3.jar` als
  `QuestIcons-1.3.9-26.3.jar` (ebenso Beach Craft): der Namensabgleich schob Quest Icons und Beach Craft nach
  `alte-mods-vor-1.7.1/`, und `all` startete trotzdem (19:50 UTC, ohne QI, BC, ServerCore, Essential Commands, Vanish,
  Death Backup, InvView, FastRTP, GPU-Fix).
- **Behebung:** Sofort-Stopp ohne Speichern (der Nutzer gab ihn frei, 19:54), die zwei Jars zurück, die fehlenden
  Server-Mods lädt der Server selbst (`files/pull`, Modrinth per SHA-1, GPU-Fix von CurseForge), Start 19:56: 261/261
  (GPU-Fix ab dem nächsten Neustart), 461 Quests, Korrekturen aktiv, keine fehlenden Datenpakete, Fehler wie unter
  V1.7.0. `server.properties` nur der Zeitstempel anders.
- **Kein Verlust:** Niemand war im fehlerhaften Lauf online; dessen Log hat keine „Recoverable errors“, „Skipping
  Entity/BlockEntity“ oder ungültigen Gegenstände (also kein Chunk mit BC/QI-Inhalt geladen). Die gespeicherten
  Entity-Dateien um 0/0 haben vorher und nachher gleich viele Beach-Craft-Einträge (1419/788/497/696). Spielregel-Datei
  nicht neu geschrieben. Die Sicherung ist zum Vergleich in `/sicherung-vor-1.7.1/world` entpackt (Löschen nur mit
  Zustimmung des Nutzers).
- **Skript repariert** (Modpack ef8e0eb): Namen mit `+`/`-` gleich, fehlende Jars per `files/pull` (genau die Datei,
  Größe geprüft), fehlt danach noch eine Mod, bleibt der Server AUS; Hinweis bei Client-Pack-Installation. Probelauf am
  laufenden Server: 261/261, keine Verschiebung.
- **Lehre:** `files/pull` geht (Wings lädt selbst, kein Port 8080 nötig) – damit kommen Jars doch auf den Server.
  Server-Pack sofort nach der Freigabe markieren, bevor Bisect den Katalog baut. Nie ohne eine Mod des Packs starten.

## Stand 19.12.2026 (11:15 UTC) – Koreanisch zeigt rohe Schlüssel (Spielermeldung), V1.7.2 vorbereitet

- **Ursache:** Chalk 3.2.0 `assets/chalk/lang/ko_kr.json` ohne Komma nach Zeile 5 (Debugify 26.3.0.0 ebenso in
  `vi_vn.json`). 26.3: `ClientLanguage.appendFrom` fängt nur IOException, Gson meldet JsonSyntaxException → die ganze
  Sprache lädt nicht (`LanguageManager` loggt „Unable to load languages“). Start mit Koreanisch = nur rohe Schlüssel
  (Meldung nachgestellt), Umschalten im Spiel = bleibt Englisch. Alle 120 Sprachen geprüft (`$SP/maj/tools/lang_scan.py`):
  nur diese zwei. Keine neueren Mod-Versionen; Ressourcenpaket hilft nicht (jede Kopie wird gelesen).
- **Korrektur:** Quest Icons 1.3.10 (26.3 = 68b611a), Pack-Korrektur `lang_skip_broken_files` (Client-Mixin
  `LanguageFileGuardMixin`, WrapOperation um `Language.loadFromJson`), Standard aus. Test im Client (Szene `lang`):
  an = Koreanisch/Vietnamesisch PASS, aus = 8/8 Schlüssel roh. Release-Check hat jetzt die statische Prüfung „jede
  Sprache lädt“ (Modpack e5744c2).
- **V1.7.2** (Plan `tools/weekly/plan-2026-12-19-v172.json`, Zips in `$SP/weekly-2026-12-19-v172`, statischer
  Release-Check 11/11, Szene `lang` auf genau diesem Inhalt 3/3): mit Freigabe des Nutzers hochgeladen: Quest Icons
  1.3.10 = **10435542** (freigegeben 12:33 UTC), Dreamcraft V1.7.2 Client **10435639** (12:40), Server-Pack
  **10435640** (12:45). Server-Kette `$SP/maj/tools/serverupdate172.sh` (Log `serverupdate172.log`) wartet auf 1.7.2 im
  Bisect-Katalog; der Nutzer markiert das Server-Pack und informiert den Spieler.
- Antwort an den Spieler als Entwurf beim Nutzer (Übergangslösung: `assets/chalk/lang/ko_kr.json` aus der Chalk-Jar
  löschen).
- **Community-Server auf V1.7.2 seit 21:12 UTC (19.12.):** Katalog erst um 20:36 UTC auf 1.7.2, nachdem der Nutzer das
  Server-Pack markiert hatte (vorher stand er 8 Stunden auf 1.7.1). Countdown 20:37–21:07 (6 Spieler). Danach brach die
  Kette ab: `logs/latest.log` war nach einem Tag zu groß fürs Panel (FileSizeTooLargeException beim Spielerzählen), der
  Server blieb unberührt. Skript repariert (Spielerzahl dann „unbekannt“, `all --warned` ohne zweiten Countdown,
  Modpack-Commit nach ef8e0eb) und sofort fortgesetzt: Sicherung `/sicherung-vor-1.7.2/world-archive-2026-12-19T210902Z.zip`
  (2,92 GB), Installation aus dem markierten Server-Pack 261/261, 461 Quests, Korrekturen an, Fehler wie unter V1.7.0.
- **Lehre:** Server-Pack sofort nach der Freigabe markieren; ohne Markierung baut Bisect den Katalog spät oder aus dem
  Client-Pack.

## Stand 19.12.2026 (22:10 UTC) – Meldung „Bisect 26.3 geht aus der Box nicht“ geprüft

- Bisect-Katalog: Eintrag **3770 „Dreamcraft 26.3 Fabric“** (1.7.2, empfiehlt 6 GB), daneben alte Einträge 1381/1543/1701/
  **2344 (1.20.1)**. Unsere Links (Beschreibung `modpack=27187`, In-Game-Menü bhmenu `pack_id=27187`) zeigen auf 26.3.
  Bisect setzt bei der Installation Java 25 (`adopt25`) und schaltet Death Backup und den GPU-Fix ab.
- **Nachgestellt (frischer Ordner, Java 25, -Xmx6144M wie der 6-GB-Tarif):**
  - V1.7.2 aus dem markierten Server-Pack (so installiert Bisect jetzt): Start ohne Fehler, 461 Quests, Korrekturen an,
    Testclient beitreten/neu beitreten/Reise 6/6 PASS.
  - Wie gestern aus dem Client-Pack installiert (ohne die 7 Server-Mods, mit den 25 Client-Extras, Blur und Shoulder
    Surfing aus): startet ebenfalls, 6/6 PASS. (Ein Nachbau mit *allen* Client-Mods stürzt über Drippy Loading Screen
    ab; die lässt Bisect aber weg.)
- Ergebnis: Mit dem jetzigen Stand geht es aus der Box. Antwortentwurf und Fragen an den Melder (Log, Tarif/RAM,
  Zeitpunkt, Eintrag im Bisect-Installer) beim Nutzer.

## Stand 20.12.2026 (09:25 UTC) – Start-Quests Team/Claims, Discord-Chatnachricht, Admin-Befehle

- **Start-Quests fürs nächste Update** (Wunsch des Nutzers, Modpack 81fb136): im Generator `tools/dc_quests.py` (die
  SNBT-Dateien werden daraus erzeugt, nie direkt ändern!) zwei optionale Quests am Startquest: „Better Together“
  (`/quests team create/invite/join/info/leave`) und „Claim Your Land“ (M → rechts gedrückt ziehen → Rechtsklick →
  Claim Selected; an der Basis stehen, OPAC `maxClaimDistance` 5; Freunde über `'` → My Party → Create → Invite Players,
  [ACCEPT]). qcheck 463/0, im Questbuch angesehen.
- **Discord-Chatnachricht** (Wunsch des Nutzers, Modpack a341328): `dreamcraft_ads:discord`, Link
  `https://discord.com/invite/zuZVtVvJaY` (Kasax Lounge, läuft nie ab), alle 45 min, 22,5 min versetzt zur Bisect-
  Werbung, Zähler `#discord`. Test `chatad` 23/23. Dateien auf dem Server geschrieben (Sicherung der alten Dateien in
  `$SP/p1/ads_remote_bak_discord`); `$SP/p1/deploy_discord.py` startet den Server neu, sobald niemand online ist.
- **Admin-Befehle (für den Nutzer geprüft im Code):** Wer hat einen Block gesetzt: `/lg i` (Ledger-Inspektionsmodus,
  Linksklick = Blockgeschichte, Rechtsklick = Kisteninhalt) oder `/lg i <x y z>` (Tab füllt den angeschauten Block).
  Chunk für einen anderen Spieler beanspruchen: im Chunk `/oclaims claim for <Spieler>`; mehrere über
  `/oclaims impersonate <Spieler>` + Karte, Ende mit `/oclaims impersonate`. OPAC-Befehle heißen `/oclaims …`.

## Stand 20.12.2026 (10:00 UTC) – Ledger speichert nichts: Quest Icons 1.3.11 von Hand auf den Server, /rtp 10 000

- **Meldung des Nutzers:** „`lg i` liefert immer no search result found“. Ursache (im Code geprüft): Ledger 1.3.25 legt
  einen unbekannten Spieler in `players` ohne Namen an (`getOrCreatePlayerId`), `player_name` ist NOT NULL, der ganze
  Stapel (bis 1000 Aktionen) scheitert, und Ledger wiederholt ihn endlos. Auslöser: ein „Fake Player“ einer Maschine
  (tritt nie bei). Seit 19.12. 22:22 UTC nichts gespeichert; `ledger status` um 09:38 UTC: 184 979 Aktionen im Speicher.
  Ledger 1.3.26 gibt es nur für 26.4.
- **Korrektur:** Quest Icons 1.3.11 (26.3 = 469a4ed), Pack-Korrektur `ledger_fake_players` (`LedgerFakePlayerMixin`,
  `LedgerPlayers`): beim Speichern wird das Profil der Aktion gemerkt; kennt Ledger den Spieler nicht, legt Ledgers
  eigenes `insertOrUpdatePlayer` (per Reflection, kein Ledger/Exposed beim Bauen) ihn mit Namen an (auf 16 Zeichen
  gekürzt, `varchar(16)`, Exposed prüft die Länge). Bekannte Spieler bleiben unberührt. 56 Unit-Tests.
- **Test:** `tools/dctest/ledger_check.py` + Test-Mod `tools/dctest-server` (`/dctestfake break <pos> <uuid> <name>`,
  Fabric-FakePlayer) auf dem V1.7.2-Server-Pack (Modpack c43028a): Schalter an 9/9, aus 5/5 (NOT NULL nachgestellt).
  Achtung: Ledger protokolliert auch `setblock` der Konsole (Quelle `command`), nur `player`-Zeilen zählen.
- **Wunsch des Nutzers:** sofort auf den Community-Server, aber **keine neue Modpack-Version** und **nur ein Neustart**
  („starten wir den Server halt erst neu, wenn die Jar verfügbar ist“). Der zuerst gestartete Countdown wurde nach 8 min
  abgebrochen (Chat: „restart is postponed“). Jars kann die Sitzung nicht hochladen: die Jar liegt öffentlich im Archiv
  (`dreamcraft/server-hotfix/`, 853dcab), der Server holt sie per `files/pull` (Größe geprüft). Schalter in der
  Server-`pack_options.json`, 1.3.10 nach `/alte-mods-vor-ledger-fix`, `$SP/p1/deploy_ledger_fix.py` mit Countdown.
- **/rtp 10 000** (Wunsch des Nutzers): `config/fast-rtp.json` `"radius": 10000` (Pack: 2000, `minRadius` 300 bleibt),
  in `server_update.py` SETTINGS, damit Updates es nicht zurücksetzen. Im Pack selbst nicht geändert.
- **Nächstes Modpack-Update:** Quest Icons 1.3.11 auf CurseForge mit hochladen (Changelog `docs/curseforge/
  changelog-1.3.11+26.3.md`); `pack_options.json` des Packs hat den Schalter schon (c43028a). Dazu die Start-Quests
  (81fb136) und die Discord-Nachricht (a341328).
- **InvView (Frage des Nutzers):** `/view inv <Spieler>`, `/view echest <Spieler>` (OP 2), auch offline; Änderungen
  werden gespeichert; bei Offline-Spielern vor ihrem Beitritt schließen; Trinkets-Plätze zeigt 1.4.22 nicht.
- **Creator-Name (Wunsch des Nutzers, 20.12. 10:00 UTC):** Scoreboard-Team `creator` über die Konsole: Farbe `dark_red`,
  Präfix `[Creator] ` (Klammern `dark_gray`, „Creator“ fett `dark_red`), Mitglied das Konto des Nutzers (Op, Stufe 4).
  Wirkt sofort in Chat, Tab-Liste und Namensschild, bleibt über Neustarts (Scoreboard der Welt). Quest Icons nutzt keine
  Vanilla-Teams (geprüft). Rückgängig: `/team leave <Name>` oder `/team remove creator`.
- **Ergebnis Neustart (20.12. 10:26:54 UTC, ein Neustart wie gewünscht):** vorher `Database Queue: 196038`. Server nach
  97 s wieder da, Quest Icons 1.3.11+26.3 geladen, `ledger_fake_players` aktiv, Chat-Datenpaket an (Discord-Nachricht
  live). 7 s nach dem Start meldete die Korrektur den Auslöser: Fake Player **`[QuarryPlus]`** (Steinbruch-Maschine des
  Mods QuarryPlus), angelegt, seine Aktionen werden jetzt unter diesem Namen gespeichert. Queue 0, keine NOT-NULL-Zeile.
  Die Aktionen vom 19.12. 22:22 bis 20.12. 10:26 UTC sind verloren (nur im Speicher; `/lg search after:3h before:2h`:
  keine Ergebnisse); alles davor ist da (21:30–22:30 UTC: 1355 Seiten). Creator-Team nach dem Neustart noch da.

## Stand 21.12.2026 (02:00 UTC) – Vein Miner, Öfen, Generatoren, /repair, Litematica, Nether-Dach

- **Wünsche des Nutzers:** Vein Miner, mehr Generatoren, Admin-`/repair`, aufrüstbare Öfen/Fässer, Litematica prüfen
  („not too important“), Nether-Portal kam auf dem Nether-Dach raus – Fehler?
- **Fürs nächste Update im Pack (Modpack ccdeaff, noch nicht hochgeladen):**
  - **Profet's Veinminer 2.3.13** (CF 1709829, Datei 10068850): Schleichen + Erz abbauen = ganze Ader (max. 64,
    Haltbarkeit pro Block, Werkzeug geht nie kaputt), kein Telemetrie-/Update-Code. Lizenz: im Pack Profet nennen
    und verlinken. Test (NewMods, neue Schritte `sneakattack`, `keyname`): 27/27 mit Schleichen, 1 ohne.
    Verworfen: VeinMiner (Miraculixx; `metrics` standardmäßig an, lädt Jars nach `config/Veinminer/update`), Veinst
    (eigene Taste auf „5“ = Hotbar, max. 32).
  - **Iron Furnaces (Fabric & NeoForge) 1.1.0** (CF 1506700, Datei 8948133): Test 4/4 (setzen, schmelzen, GUI,
    Upgrade mit Schleichen + Rechtsklick; ohne Schleichen öffnet der Rechtsklick nur den Ofen).
  - Essential Commands `enable_repair=true` (`/repair`, `/repair <Spieler>`, OP 2), Server-README ergänzt.
  - `wover-packs/dreamcraft-fixes/data/minecraft/dimension_type/the_nether.json` = Incendiums Nether-Typ mit
    `logical_height` 128 (siehe unten).
- **Fässer:** für 26.3 Fabric nichts Brauchbares (Metal Barrels nur bis 26.1.2, Reinforced Barrels nur 26.4,
  „Expanded Storage REMAKE“ 307 Downloads, drei Wochen alt). Upgraded Iron Chests (im Pack) hat nur Truhen.
- **Generatoren:** Tech Reborn 6.2.2 + Reborn Core sind schon im Pack (viele Generatoren) neben Energized Power;
  Powah nur Alpha, Oritech bis 26.1.2, Mekanism nur NeoForge. Iron Furnaces hat ein Generator-Augment.
- **Litematica 0.29.1 (Beta) + MaLiLib 0.30.2:** laden ohne Fehler; Taste M ist im Pack schon belegt (Simple
  Voice Chat: Onboarding/Stumm, Weltkarte), Werkzeug = Stock. Nicht ins Pack; Spieler können es selbst (nur Client)
  hinzufügen.
- **/repair auf dem Server:** `enable_repair=true` in `/config/EssentialCommands.properties` geschrieben (Sicherung
  `$SP/p1/ec_bak_20261221`), aktiv ab dem nächsten Neustart. Bis dahin Vanilla (getestet):
  `/item modify entity @s weapon.mainhand {type:"minecraft:set_damage",damage:1.0}` – 26.3 heißt der Schlüssel
  `type`, nicht mehr `function`.
- **Nether-Dach (Fehler bestätigt):** Incendium (seit V1.7.0) macht den Nether 192 hoch (`logical_height` 192, Dach
  bei y 186–191). Die Welt des Community-Servers ist vom 16.12.; im damals erkundeten Nether liegt das alte Dach bei
  y 123–127, und darauf darf ein neues Portal stehen. Test `nether_portal_check.py` (altes Dach nachgebaut, Schwein
  durchs Portal): ohne Korrektur Portal auf dem Dach, mit `logical_height` 128 darunter. Die Datei auf dem Live-
  Server zu schreiben, hat die Sicherheitsprüfung blockiert (Welt-Änderung ohne ausdrücklichen Auftrag) – braucht
  das OK des Nutzers; im Pack für das nächste Update vorbereitet.
- **Panel-Grenze:** `latest.log` ist nach einem Tag zu groß fürs Panel (FileSizeTooLargeException) – dann kann ich
  weder Befehlsantworten noch `/list` lesen, bis zum nächsten Neustart.

## Stand 21.12.2026 (12:40 UTC) – Discord-Meldungen: Trial Key, Quest-Team, Mining-Portal, Markt

- **Trial Key wirft aus dem Einzelspieler:** Ursache Fancy World Animations 1.3.15 (neueste für 26.3): die
  `VaultAnimation` liest im Render-Thread die Welt des eingebauten Servers (`getSingleplayerServer().getLevel(...)
  .getChunkAt` → `getChunkOffThread`) und das Spiel hängt (Thread-Dump im Test). Der Schalter `vault_state` hilft nicht
  (die Animation wird vor der Prüfung gebaut); `config/fwa-blacklist.json` mit `"blocks": ["minecraft:vault"]` schon.
  Test (NewMods, Plan `$SP/maj/req1221/plan_reports.json`): vorher Hänger direkt nach „Under Lock and Key“, danach 6/6
  (normaler und ominöser Tresor, Belohnung kommt). Nur Einzelspieler/LAN-Host; auf Servern ist der Zweig aus.
- **Quest-Team:** QI-Befehl `/quests team join` löschte den eigenen Fortschritt des Beitretenden, `leave` startete leer,
  `create` als Besitzer eines geteilten Teams verließ es. **QI 1.3.12** (26.3 = 37b6b66, noch nicht auf CurseForge):
  `TeamData.mergeFrom` (erledigte Quests vereinigt, höherer Fortschritt, abgeholte Belohnungen bleiben abgeholt,
  Team-Belohnungen nicht doppelt), `copyFor` beim Verlassen, Besitzer benennt um; 60 Unit-Tests. „Neither one of us can
  progress“ ließ sich im Code nicht finden – im Antwortentwurf nachgefragt.
- **Mining-Portal (Minion's Mining Dimension 1.1.2):** Multitool (Steinziegel/Steinspitzhacke/Steinziegel,
  Feuerzeug, Stock); Rahmen = Multitool + 1 Steinziegel (formlos, Multitool bleibt, -1 Haltbarkeit); 10 Rahmen um eine
  2×3-Öffnung, Ecken unnötig; Rechtsklick mit dem Multitool auf einen Rahmen; nicht im Nether/End. Quest-Text ergänzt.
- **Markt zeigt nur Grundsachen:** Farming for Blockheads 26.3.0.2 hat `includedGroups = ["default"]` (nur Samen,
  Setzlinge, Vanilla-Dünger). Pack: `config/farmingforblockheads-common.toml` mit `["default", "selling"]`: Test
  `-Pscene=market` 31 Angebote/3 Kategorien → 109/6, Kauf klappt. Spawn-Eier (Tiere, keine Dorfbewohner) kosten 1
  Diamant. Sofort im Spiel (OP 2): `/farmingforblockheads enable selling` (speichert die Config). Markt-Quest-Text
  angepasst.
- Modpack d6882dc (Markt, FWA-Blacklist, Quest-Texte), ccdeaff (Veinminer, Iron Furnaces, /repair, Nether). Alles fürs
  nächste Update; nichts hochgeladen.

## Stand 21.12.2026 (14:20 UTC) – Abstürze des Community-Servers (Ledger), Log-Flut, Team-Auswahl: Quest Icons 1.3.13

- **Abstürze 20.12. 11:20 und 21.12. 13:09 UTC** (je „Exception in server tick loop“, Server startete selbst neu):
  Ledger 1.3.25 `AbstractContainerMenuMixin.ledgerCloseScreenLogChanges` (Inject RETURN in `removed`) geht über
  `changedStacks.keySet()` und holt `get(key)`; hat sich ein Schlüssel (`ItemData(item, DataComponentPatch)`, die
  Komponenten-Werte sind geteilte Objekte) nach dem Notieren in place geändert, kommt null → NPE. Ablauf beide Male: das
  Schließen-Paket scheitert („Failed to handle packet ServerboundContainerClosePacket, suppressing error“), der
  Bildschirm bleibt offen, beim Tick (`ServerPlayer.tick` → `closeContainer`, Neruina kickt) bzw. beim Verlassen
  (`Player.remove` → `doCloseContainer`) kommt die NPE im Server-Tick → Absturz. Beide Male derselbe Spieler (Name nicht
  ins Archiv). Ledger-master hat denselben Code (kein Fix upstream).
- **Fix QI 1.3.13 `ledger_container_close`** (Schalter, nur mit Ledger): Inject HEAD `AbstractContainerMenu.removed`:
  findet ein Schlüssel seinen Wert nicht (`!Objects.equals(get(k), v)`), wird die Notiz neu aufgebaut (gleich gewordene
  Schlüssel addiert) – Ledger loggt dann normal. Dazu `@WrapMethod` auf `removed`: eine Ausnahme mit Ledgers Handler im
  Stack (oberhalb unseres Wrappers) wird geloggt, der Container schließt normal (bei ChestMenu läuft `stopOpen` weiter).
  WrapMethod umfasst Ledgers RETURN-Handler (im Test mit einer ClassCastException bewiesen).
- **Log-Flut:** 26.x loggt in `WorldGenRegion.warnIfReadOutsideWriteZone` (`Util.logAndPauseIfInIde`) jeden Lesezugriff
  einer Struktur außerhalb ihres Schreibbereichs. The Graveyard (overrun_plains/snowy/savanna/taiga_village): 1,47 Mio.
  Zeilen in 13 h (447 MB, gz 2,4 MB); ein einziges Dorf im Test: 231.233 Zeilen. Folge auch: `latest.log` > 4 MiB nach
  Minuten, das Panel liest es nicht (keine Befehlsantworten). **Fix QI 1.3.13 `worldgen_read_warnings`** (Schalter):
  die ersten 3 Zeilen je Art (Schritt + Struktur), dann gezählt mit Zeile bei 1.000/10.000/100.000 …; Worldgen gleich.
- **Panel-Trick:** `files/contents` liefert Bytes unverändert: rotierte `.log.gz` lassen sich byte-genau holen und
  entpacken (`$SP/crash1221/fetchraw.py`). `.dat` lehnt das Panel ab (HTTP 400).
- **Team-Auswahl (Wunsch des Nutzers, QI 1.3.13):** `/quests team join <spieler> [combine|team|mine|fresh]`; ohne
  Auswahl und mit Fortschritt, den das Team nicht hat, kommen anklickbare Wörter (RunCommand). `mine`/`fresh` ersetzen den
  Team-Stand → Besitzer muss zustimmen (`/quests team accept|decline <spieler>`, 5 min, nur online). Eingelöste
  Belohnungen bleiben immer eingelöst (auch nach `fresh`, sonst ließe sich mit Beitreten/Verlassen farmen). `TeamData.join`,
  `lacksProgressOf`, `JoinMode`.
- **Tests:** QI 69 Unit-Tests; `tools/dctest/crash1221_check.py` 47/47 (Modpack 040db79): teams 18 (Minimalserver nur
  Fabric API + QI + Testmod: Test-Spieler in der PlayerList brachten Open Parties and Claims zum Absturz, Spreadout-Task
  null), on 17 (Truhe schließt, Ledger loggt auch das geänderte Papier, 3 Worldgen-Zeilen + Zähler), off 12 (NPE wie auf
  dem Server, Truhe bleibt offen; CCE; 231.233 Zeilen). Testmod: `/dctestfake ledgerclose`, `/dctestteam`.
- **CurseForge:** QI 1.3.12 = 10500553 (freigegeben 13:32 UTC), QI 1.3.13 = 10501224 (QI 26.3 = 4207791). Freigabe des
  Nutzers: „Sobald du Quest-Icons 13 fertig gebaut hast, kannst du es auch hochladen und dann das in den Modpack 1.7.3
  reinmachen und hochladen.“ V1.7.3: pack_options mit beiden Schaltern, Release-Check `$SP/maj/rc173` (Jars
  `$SP/maj/jars173`), Pläne `tools/weekly/plan-2026-12-21-v173*.json`.
- Spieler-Teleport auf Bitte des Nutzers per Panel-Befehl (`execute in minecraft:overworld run tp …`): Antwort 204,
  Ergebnis wegen des zu großen Logs nicht lesbar.
- **V1.7.3 veröffentlicht:** QI 1.3.13 = 10501224 (freigegeben 14:09 UTC), Client 10503185 (15:30), Server-Pack
  10503189 (15:35 UTC). Release-Check `$SP/maj/rc173` 131/135 (4 FAIL, keine Pack-Fehler: Xaero's World Map meldet
  „Online mod data expired“, weil die Versionsdatei auf data.chocolateminecraft.com seit 20.12. zu alt ist → in
  known_errors.json; `/repair` stand noch in der „absent“-Liste → jetzt „present“), Nachlauf `rc173b` (world, keys,
  server) 90/90; Vergleichsbasis V1.7.3 aus rc173b (+ report-full-run.md). Achtung: `release_check.py --out` immer
  absolut angeben (relativ landeten die Spielszenen unter tools/dctest/). Die Neuerstellung der Zips im echten
  Upload-Lauf ist inhaltsgleich (CRC je Eintrag vorher geprüft). Modpack 040db79/db8366a.
- **Community-Server auf V1.7.3 (21.12.2026, 23:22–23:57 UTC):** Der Nutzer markierte den Server-Pack erst am Abend
  (bis 19:30 UTC war `hasServerPack` an Client 10503185 noch false; Prüfung über
  `www.curseforge.com/api/v1/mods/545167/files/<id>`). Danach bot Bisect 1.7.3 an. Ablauf: `snapshot` (Ordner
  `$SP/maj/server-snapshot-1.7.3`, server.properties gleich wie bei 1.7.2), dann `all --announce 30` mit VERSION
  `1.7.3` (ohne „V“, sie wird mit `modpack_version` des Katalogs verglichen) aus `$SP/maj`. 9 Spieler online →
  Countdown 30 Minuten, Stopp 23:53, Weltsicherung `/sicherung-vor-1.7.3/world-archive-2026-12-21T235326Z.zip`
  (10,31 GB; vor 1.7.2 waren es 2,92 GB), Installation 86 s, 263/263 Mods, Start mit neuem Log 23:56:51. Die Einstellungen
  (Voice-Chat-Port, RTP 10 000, ServerCore, Chunk-Loader 100/4320 nach dem Start) wurden wieder gesetzt. Prüfung
  `$SP/verify173.py`: 16/16 PASS (QI 1.3.13 geladen, `ledger_container_close` und `worldgen_read_warnings` aktiv,
  Nether-Datenpaket da, `/repair` an, Markt mit „selling“, RTP, Chunk-Loader). Das neue Log blieb klein (0,17 MiB nach
  2 Minuten). Seine einzigen ERROR-Zeilen kommen von Walkers/PlayerAbilityLib beim Einloggen (bekannt, harmlos).
  Plattenlimit des Servers ist 0 (= unbegrenzt). Die Tages-Logs rollen um Mitternacht Serverzeit (MEZ) um. Darum war
  `latest.log` am Abend wieder klein und `players online` lesbar.


## Stand 22.12.2026 (20:30 UTC) – Dreamcraft V1.8.0 mit Quest Icons 1.3.14 und Beach Craft 3.4.15

- **Auftrag des Nutzers (22.12., 09:22 UTC):** eigene Vein-Miner-Taste in Quest Icons (sichtbar in der Steuerung), Quests
  zum Mining-Portal, zu Iron Furnaces und zum Veinminer (Prolog), alle Vorschläge eines Spielers zu Beach Craft (Reis,
  Kokosnuss, Seesterne), Nameless Trinkets und **alle** RFTools-Mods mit ausführlicher Questreihe, dazu eine
  Showcase-Basis auf dem Community-Server. Freigabe für QI, BC, Client und Server-Pack: „You can upload once ready.“
- **Quest Icons 1.3.14** = 10524291 (26.3 = cadb16a): Pack-Korrekturen `vein_miner_key`, `missing_names`, `rftools_claims`
  (Builder, Schild und Absorber von RFTools fragten Claims nicht), Rezeptbilder für alle Rezeptarten; 77 Unit-Tests.
- **Beach Craft 3.4.15** = 10524292 (`release/3.4.15` = `26.3` = 2aceef3f): 288/288 mit anderen Mods, 107/107 allein.
- **V1.8.0:** Client 10526378 (328 Mods + 2 Shader), Server-Pack 10527047 (269 Mods), beide freigegeben, vom Nutzer um 15:48
  UTC markiert. 597 Quests in 22 Kapiteln, 114 davon zu Nameless Trinkets und RFTools. Release-Check rc180 111/114, rc180b
  91/92, rc180c 6/6, schlanker Server-Pack rc180d 63/63; Vergleichsbasis `research/dreamcraft-releases/V1.8.0`.
- **DecoCraft bleibt auf 4.0.3:** 4.0.6 stürzt zusammen mit Sodium Extra 0.9.7 bei jedem Client ab.
- **CurseForge nimmt höchstens 500,0 MiB je Datei.** Der Server-Pack lag darüber: spark, fzzy_config und creativecore sind
  nicht mehr drin (für den Server nicht nötig), `weekly_upload.py` bricht ab 499 MiB ab. Nächste Reserve wären Ledger
  (19,0 MiB) und fabric-language-kotlin (8,0 MiB), nur mit OK des Nutzers.
- **Grenzen, die Spieler merken:** alle acht RFTools-Mods sind Betas; auf Fabric gibt es kein Handbuch und keine
  Sicherheits-Items; eine neue RFTools-Dimension ließ den Testclient einmal 13 s stehen. Vier Sanduhren von Nameless
  Trinkets sind aus, weil sie die Tickrate des ganzen Servers ändern (Rückweg in der README von `dreamcraft-fixes`).
  Auf dem Live-Server nie `/rftoolsdim create|tp|setpower`: die Befehle schalten Minecrafts Entwickler-Schalter ein.
- Die Taste der Chunk Loaders liegt wieder auf F10. Beschreibung und Kurztext für V1.8.0 liegen auf der Übergabeseite
  „CurseForge Beschreibungen“ (Version 29), einfügen muss sie der Nutzer.

## Stand 22.12.2026 (20:30 UTC) – Community-Server in der Absturzschleife: Steinbruch + Tesserakt + Tech-Reborn-Kabel

- **Bild:** Abstürze 18:56:04 und 18:57:01 UTC, danach blieb der Server aus (Bisect startet nur einmal neu). Meldung
  „Neruina has caught too many ticking exceptions“: zehn Ausnahmen an Glasfaserkabeln von Tech Reborn, jede
  `Energy storage of class 'com.yogpc.qp.fabric.integration.RebornEnergyStorage' … returned '-1' for #insert()`.
- **Ursache:** Tech Reborns Kabel fragen jeden Verbraucher mit `Long.MAX_VALUE`, wie viel er nimmt. QuarryPlus rechnet erst
  in seine Einheit um (`maxAmount * conversionRate`, 62.500.000 bei Faktor 0,0625) und kappt danach. Das läuft über: bei
  einem geraden Faktor kommt eine kleine negative Zahl heraus, geteilt -1. Direkt am Kabel fällt das nicht auf, ein
  Tesserakt prüft die Antwort und wirft. Neruina schaltet das Kabel ab, das nächste Kabel wirft wieder, nach zehn Fehlern
  beendet Neruina den Server. Jeder Neustart „verbraucht“ so zehn weitere Kabel (`neruina$errored:1b` im Blockdatensatz).
- **Sofort-Korrektur (ohne neue Mod-Version):** `config/quarryplus.toml` → `rebornEnergyConversionCoefficient =
  0.0625000015` (Faktor 62.500.001, ungerade: der Überlauf wird groß und positiv, die Kappung stimmt wieder). Der Wert
  ändert für Spieler nichts Messbares. Dazu `config/neruina.json5` → `ticking_exception_threshold: 500` als Netz.
  Nachgestellt auf dem Testserver: alter Wert = gleicher Absturz, neuer Wert = Steinbruch lädt voll, kein Fehler.
- **Live seit 20:17:20 UTC**, danach fünf Spieler ohne neue Ausnahme. Beide Dateien liegen nicht im Pack. Bisects
  Pack-Installation löscht solche Configs (die Mods legen beim nächsten Start ihre Standardwerte neu an), deshalb beim
  Update mit `server_update.py … --put quarryplus.toml=/config/quarryplus.toml --put neruina.json5=/config/neruina.json5`
  wieder einspielen.
- **Dauerhaft:** Quest Icons 1.3.15, Schalter `quarryplus_energy_overflow` (kappt das Angebot vor der Umrechnung).
- Abgeschaltete Kabel weckt `/neruina resume block_entity <x y z>` (nur in geladenen Chunks).
- Ein Server, der so abstürzt, beendet seine Java-Prozesse nicht von selbst (Mods lassen Threads offen): im Testlauf per PID
  beenden.

## Stand 22.12.2026 (20:30 UTC) – Showcase-Basis: Werkzeuge und Lehren

Anleitung und Werkzeuge: `dreamcraft/showcase-base/` (README auf Deutsch). Privat bleiben Koordinaten, Seed, Spielernamen,
Server-Id und alle erzeugten Pakete.

- **Weg auf den Server:** Entwurf in Python → Datenpaket (`mkbase.py`, 250.000 Befehle mit `strict`, 16 Kacheln, 33 s) →
  Dateien über das Panel → `/reload` bei leerem Server → `function base:go` → Selbstprüfung (8.400 Stichproben) → Paket
  löschen. Das echte Gelände kommt über `mkscan.py`: Kopien der Bereiche in eine leere Dimension, drei Region-Dateien von
  2,1 bis 2,9 MB (das Panel liest höchstens 4 MiB). Generalprobe 20:20–20:26 UTC: alles in 7 Minuten, 0 Blöcke falsch, 0
  von 22 nachgestellten Spielerblöcken verloren.
- **Ein leerer Server pausiert** (`pause-when-empty-seconds=60`): geplante Funktionen stehen dann still. `tick sprint N` von
  der Konsole hält ihn wach, beim Beitritt eines Spielers `tick sprint stop`.
- **Ein Datenpaket ohne `pack.mcmeta`** wird bei `/reload` still ignoriert („Found non-pack entry“).
- **Ledger protokolliert auch `/setblock` und `/fill`:** vor einem großen Einbau `sourceBlacklist = ["command"]` in
  `config/ledger.toml` (braucht einen Serverstart), danach zurück auf `[]`.
- **Halb fertige Randchunks** machen Region-Dateien groß: Kopien in die Ecken der Regionen legen, 1.024 Blöcke
  auseinander.
- **Tech Reborn:** jede laufende Maschine filtert in jedem Tick alle 13.000 Rezepte (1,7 bis 2,8 ms), Übertakter ohne Strom
  suchen endlos weiter; Hallen deshalb mit Spieler-Detektor und schaltbarer IDSU, sie laufen nur, wenn jemand da ist.
  Schalter `techreborn_recipe_lookup` in QI 1.3.15 hebt die Suche auf.
- **Tom's Storage:** ein Netz braucht mindestens einen Inventar-Verbinder an einem Kabel; Zierleisten (`trim`) leiten weiter;
  ein Kabel-Verbinder der einen Seite gegenüber einem Inventar-Verbinder der anderen ist eine Brücke zwischen zwei Netzen.
- **Easy Mob Farm:** Abgabe an jeder Seite außer oben, eine volle Farm hält an. **Storage Drawers:** `controller_io` nimmt
  Trichter an; ohne Leerungs-Upgrade stoppt die Maschine, wenn das Fach voll ist (gewollt).
- **Rauswurf „Network Protocol Error“ beim Respawn nahe der Basis:** ein Plattenspieler neben einer Kiste, Cooking for
  Blockheads sucht beim Entladen des Chunks nach einem Kuhglas. In der Basis steht deshalb keiner; Schalter
  `chunk_refresh_kick` in QI 1.3.15.
- **Friedenszonen:** RFTools-Umgebungsregler mit dem Friedensmodul halten Monster fern, ohne unsichtbare Lichtblöcke.
- **Blockzustände in Daten** (26.3): `"minecraft:stone"` oder `{id:…,properties:{…}}` in Kleinschreibung, die alte Form
  mit `Name`/`Properties` scheitert.
- **Speicher im Container:** Server und Client zusammen brauchen 13 von 16 GB. Daneben nichts Großes starten, sonst beendet
  der Kernel den Client.


## Stand 23.12.2026, früh – Showcase-Basis auf dem Community-Server eingebaut, V1.8.1 in Vorbereitung

Beschreibung der Basis: `dokumentation/01_dreamcraft.md`, Abschnitt „Schaubasis“. Werkzeuge und Entwurf:
`dreamcraft/showcase-base/`. Lage, Seed und Namen stehen bewusst nirgends im Archiv.

- **Einbau:** 23.12.2026, 02:58–03:02 UTC mit 7 Spielern, ohne Neustart (Warnung, 30-s-Countdown, 124 s Bauzeit, längster Aussetzer
  2,1 s, 8.400 Stichproben, 0 falsch).
- **Rechenzeit:** live davor 30–36 ms je Tick, danach 31–33 ms (kein messbarer Unterschied).
- **Dauerhaft geladene Chunks:** Ein mit `/forceload` geladener Chunk lässt in sich alles laufen (auch Wachstum), in seinen acht
  Nachbarn Maschinen, Trichter, Kabel und geplante Block-Ticks; im Ring danach sind Blöcke nur geladen. Die Basis lädt deshalb
  nur Felder, Farmen, Lagerknoten, den Fusionsreaktor samt Brennstoffleitung und die Schutzfelder (40 statt 204 Chunks,
  `tools/force.py`): 9,4 → 3,1–3,7 ms je Tick auf dem Testrechner.
- **Falle dabei:** Zuerst schlief der Reaktor ohne Besucher. Alle Flug- und Schutzfelder ziehen aber aus dem gemeinsamen
  IDSU-Vorrat (1 Mrd. E), der nach wenigen Minuten bis einer Stunde leer gewesen wäre. Gefunden, weil im Nachttest ein Zombie in
  der Luftschiffhülle stand: Schutzfelder wirken nur, solange ihr Chunk tickt (Simulationsweite + 1 Chunk um Spieler).
- **Falle im eigenen Prüfwerkzeug:** `Block.updateFromNeighbourShapes` merkt für jeden Wasserblock einen Tick vor. Über das ganze
  Grundstück waren das 5,9 Millionen, der Testserver lief beim Speichern in den Speichermangel. Prüfungen dürfen nichts vormerken
  (`ScheduledTickAccess`, der alles vergisst). `tools/ticksaved.py` zählt vorgemerkte Ticks in einer Welt.
- **Zombies im Marktdorf (Nachttest):** kein Fehler der Schutzfelder, sondern die Zombie-Belagerung aus Minecraft. Sie wird jede
  Nacht mit 1:10 ausgelost, sobald ein Spieler in einem Dorf ist, und umgeht das Friedlich-Modul von RFTools. Nur im Biom
  `mushroom_fields` findet sie nicht statt; das Dorf liegt deshalb im Pilzland.
- **Kleinigkeiten aus dem Entwurf:** Rahmen des Mods Fast Item Frames zeigen beim Ansehen einen Namen, wenn der Gegenstand einen
  `custom_name` hat (`rooms.itemname()`, übersetzbar). `tools/shut.py` findet überdachte Räume, die niemand zu Fuß erreicht; so fiel
  auf, dass die Küche der Zitadelle einen Durchgang verstellte.
- **Klima je Insel** mit `/fillbiome` (höchstens 32 × 32 × 32 Blöcke je Befehl, Raster 4 × 4 × 4): Himmel, Nebel, Musik, Gras, Laub.
- **Quest Icons 1.3.15** (Release mit V1.8.1): fünf Dinge für das Pack: `chunk_refresh_kick`, `techreborn_recipe_lookup`,
  `quarryplus_energy_overflow`, `flight_cut_off` (alle in `config/questsicons/pack_options.json` einschalten) und `other_addresses`
  bei `default_servers` (ein Server mit mehreren Adressen steht nur noch einmal in der Liste).
  - Rauswurf am Plattenspieler im Spiel nachgestellt: vier Plattenspieler zwischen 290 Kisten, sterben und wieder einsteigen.
    Ohne Korrektur fliegt der Spieler beim ersten Mal raus, mit Korrektur bleibt er 3 von 3 Mal drin. Mit wenigen Kisten tritt der
    Fehler nicht auf, ein bestandener Test ohne Gegenprobe beweist also nichts.
  - Tech Reborn: 10 laufende Mahlwerke 12,5 ms → 2 ms je Tick. Auf dem Community-Server waren es am 22.12. abends mit 6
    Spielern 32–36 ms je Tick (Grenze 50); die Korrektur dürfte dort spürbar helfen.
- **Absturzschleife vom 22.12.:** Einstellungen `rebornEnergyConversionCoefficient` = 0.0625000015 und
  `ticking_exception_threshold` = 500 sind nach dem Update auf V1.8.0 wieder gesetzt. 20 Kabel, die Neruina
  abgeschaltet hat, warten noch: nach dem Update auf V1.8.1 (dann mit der Korrektur in Quest Icons) wieder einschalten.
- **Panel und Log:** `latest.log` lässt sich nur bis 4 MiB lesen, bei 6 Spielern nach etwa drei Stunden erreicht; um Mitternacht
  (Serverzeit) beginnt ein neues. `deploy.py` und `livewatch.py` kommen mit beidem zurecht.
- **Flug bricht ab (`flight_cut_off`):** Essential Commands bringt die Bibliothek PlayerAbilityLib mit. Sie prüft bei jedem Senden
  der Fähigkeiten, ob ein fremder Mod Fliegen erlaubt hat, verbietet es dafür kurz und beendet damit den Flug. RFTools sendet bei
  jeder Erneuerung seines Flugfelds (alle 180 Ticks je Controller). Im Test 11 Abbrüche in 45 Sekunden. Nur auf Servern, nicht im
  Einzelspieler. Dieselbe Bibliothek schreibt beim allerersten Start zu jeder Meldung einen Stacktrace ins Log (10 MB je Stunde),
  bis zum nächsten Neustart; das Pack bringt deshalb `config/pal.properties` mit.
- **Prüfungen müssen das Verhalten messen, nicht den Schalter:** `abilities.mayfly` stand die ganze Zeit auf 1.
- **Maschinen, die ihren Inhalt beim ersten Tick lesen** (Umweltcontroller von RFTools), zusammen mit ihren Daten in einem Befehl
  setzen (`setblock block{…} strict`), sonst merken sie sich das leere Fach.
- **Leer-Erkennung ohne Log** (über 4 MiB liest das Panel nichts mehr): Netzwerkverkehr, CPU und das Alter der Spielerdateien.
  Nie `save-all flush` in einer Schleife auf dem Live-Server: jedes Mal 3,5 Sekunden Stillstand.
- **Wunsch des Nutzers (23.12.):** Zu jedem Server-Pack-Update gehört eine Anleitung, was Server-Betreiber tun müssen. Sie steht
  jetzt im README des Server-Packs (`pack/server_readme_update.txt`) und kurz im Changelog.
- **Fehlende Blockflächen neben TamaCraft-Möbeln und dem Steuerrad aus Beach Craft:** More Culling nimmt den *Umriss* eines Blocks als
  das, was er verdeckt. Ist der Umriss größer als das Modell, sieht man durch den Boden. Abhilfe im Block selbst:
  `getOcclusionShape` gibt `Shapes.empty()` zurück. `CullCheck` (Szene `cullcheck` im Test-Client) prüft alle Blöcke des Packs.

## Stand 23.12.2026 (11:20 UTC) – Dreamcraft V1.8.1 mit Quest Icons 1.3.15, Beach Craft 3.4.16 und TamaCraft 1.3.7

- **Auftrag des Nutzers (23.12., nachts):** durchsichtige Blöcke unter TamaCraft-Möbeln beheben, Slime Boots, Slime Slingshot und
  Infinite Steak in Beach Craft nachbauen (mit Quests, das Steak schwer zu bekommen), die Absturzkorrektur ins Pack, künftig zu
  jedem Server-Pack eine Update-Anleitung. Freigabe für Minecraft 26.3: erst 18 Uhr MEZ, am 23.12. mittags vorgezogen („jetzt
  schon“), dazu ein neuer, sicherer Spawn für den Community-Server.
- **Quest Icons 1.3.15** = 10547532 (26.3 = d384a28): `chunk_refresh_kick`, `techreborn_recipe_lookup`, `quarryplus_energy_overflow`,
  `flight_cut_off` und `other_addresses` (Einzelheiten im Eintrag davor); 91 Unit-Tests, Selbsttest im Spiel 206/206.
- **Beach Craft 3.4.16** = 10547534 (`release/3.4.16` = `26.3` = 34ebc95b): drei neue Gegenstände, alle mit Quest.
  - *Slime Boots:* kein Fallschaden; ab drei Blöcken Fallhöhe federt man zurück (90 % der Geschwindigkeit, auf Schleimblöcken
    100 %). 30 Blöcke Fall geben sechs Sprünge, der erste 14,8 Blöcke hoch. Schleichen landet weich.
  - *Slime Slingshot:* im Stehen auf einen Block in Reichweite zielen, eine Sekunde ziehen, loslassen: Flug entgegen der
    Blickrichtung, voller Schuss gemessen 41 Blöcke, mit den Stiefeln 57.
  - *Infinite Steak:* wächst 20 Sekunden nach dem Essen nach. Braucht Schuppen und Herz des Leviathans, also spät im Spiel.
  - Das Steuerrad nimmt der Wand dahinter nicht mehr die Textur.
- **TamaCraft 1.3.7** = 10547535 (`release/1.3.7` = 9dcbc16): `getOcclusionShape` leer bei 14 Block-Klassen (Drachennest, Tierhaus,
  Hüpfpilz, Bilderrahmen). Nachprüfung über 19.835 Blöcke: 31 Fehler vorher, 0 nachher. 26 Blöcke anderer Mods mit demselben Fehler
  stehen im Tag `moreculling:dont_cull` in `wover-packs/dreamcraft-fixes`.
- **V1.8.1:** Client 10548119 (328 Mods + 2 Shader), Server-Pack 10548121 (269 Mods), beide freigegeben. 600 Quests in 22
  Kapiteln. Release-Check: 135 von 135 Prüfungen bestanden (23.12., 12:34–13:38 UTC, mit den hochgeladenen Dateien). Vergleichsbasis `research/dreamcraft-releases/V1.8.1`.
- **Update-Anleitung ist jetzt Pflicht:** Abschnitt „How to update your server“ im Changelog, lange Fassung im README des
  Server-Packs. `weekly_upload.py` bricht ab, wenn der Abschnitt fehlt. `tools/dctest/update_steps.py` spielt die Schritte auf
  einem echten Server nach (neuer Ordner und gleicher Ordner): V1.8.0 → V1.8.1 23 von 23 Prüfungen bestanden.
- **Community-Server:** seit 12:26 UTC auf V1.8.1. Eingespielt mit `server_update.py … byhand`, ohne auf Bisects Katalog zu warten: 30 Minuten Countdown (6 Spieler online), 3 Mods getauscht, 9 Konfigurationsdateien und 5 Einstellungen geschrieben. 29 von 30 Prüfungen bestanden; der Rest waren zwei Fehlermeldungen eines eigenen Befehls, der dabei noch lief. 269 Mods, 600 Quests, 11 Korrekturen aktiv. 14 arbeiten wieder, 6 haben Spieler inzwischen selbst abgebaut. 2.576 Blöcke und 69 Figuren, 0 falsch. 156 Tiere und Bewohner, 0 falsch. 2.974 Blöcke, 0 falsch; 916 Behälter gefüllt, dazu 34 Notizen und 12 Büchlein. Neuer, geschützter Spawn seit 12:27 UTC (siehe `dokumentation/01_dreamcraft.md`).

## Stand 24.12.2026 (04:30 UTC) – Schaubasis Etappe 1 und 2 live: Reparaturen, Fabrik „Autoforge“, Dauerversorgung, Tesserakt-Dock

Auftrag des Nutzers vom 23.12., 17 Uhr MEZ (lange Wunschliste): Fehler der Basis beheben, alles ohne Nachlegen laufen lassen, Rüstung
und Werkzeuge bis zur Quantum-Stufe automatisch bauen, Strom und Lager auch unterwegs. Beschreibung:
`dokumentation/01_dreamcraft.md`, Abschnitt „Schaubasis, zweiter Teil“. Entwurf und Werkzeuge: `dreamcraft/showcase-base/`.

- **Etappe 1 (23.12., 19:14 UTC):** 2.739 Blöcke. Fischerei, Pflanzenkammern, Hochofen, Solarpanels, Ladestation und 36 verborgene
  Ladepunkte, Moos vor dem Schleichen geschützt (Sperrliste von Squat Grow, nicht ersetzt), Diagonalzäune, Kisten der kleinen Insel im großen Lager.
- **Etappe 2 (24.12., 04:13–04:18 UTC, zwei Spieler online):** vier Datenpakete, ein `/reload`, 83.261 Zellen, 0 falsch, längste
  Verzögerung 0 s, niemand flog raus, kein Neustart. Danach vier Minuten live beobachtet: alle Maschinen haben Strom, alle Farmen liefern.
- **Ablauf, der sich bewährt hat:** Paket hochladen (wirkungslos) → `dry` (Plan mit der Welt vergleichen, ändert nichts) → `build` →
  nachlesen → Paketordner entfernen. Jeder Block wird nur geändert, wenn dort genau das Erwartete steht. Vorher dieselben Befehle
  mit denselben Paketen auf einer Kopie der Welt.

**Lehren (Automatisierung)**

- **Raten messen, nicht ausrechnen:** Der Recycler von Tech Reborn braucht zwei Ticks je Stück (Fortschritt und Abschluss), nicht einen.
  Die Fabrik machte deshalb 1.400 statt 2.800 Einheiten Materie pro Stunde. Zweite Reihe gebaut, gemessen 2.580 bis 2.820.
- **Zu jedem Tempo-Modul ein Effizienz-Modul (Energized Power):** Tempo 8 macht eine Maschine 40-mal so schnell, kostet aber 80-mal so viel
  Strom (Frostmaschine: 10.240 E je Tick). Das Effizienz-Modul 8 senkt das auf 256 E. Ohne es fielen die Frostmaschinen der Fabrik auf 2.220 bis
  2.400 Einheiten je Stunde, sobald andere Maschinen mitarbeiteten; mit ihm sind es 2.760 bis 2.940 (`d_forge.snow`).
- **Tom's Storage, Gedächtnis:** Ein Kabelnetz merkt sich seine Kabel vom ersten Blick. Teile in noch nicht geladenen Chunks fehlen, bis
  dort ein Verbinder selbst sucht. In jeden solchen Chunk gehört ein Verbinder (`fixkit.pulse()`). Je Netz nur ein `inventory_connector`.
- **Tom's Storage, Reihenfolge:** höchste Priorität zuerst, innerhalb einer Stufe zufällig je Serverstart. Schubladen mit Void-Upgrade
  vernichten Überschuss; was das Lager behalten soll, braucht deshalb die höhere Priorität. `filing_cabinet` fasst nur *eine* Sorte.
  Terminals schauen mit `facing` zum Kabel. Neue Kabel ohne `strict` und alle in einem Tick setzen.
- **Storage Drawers:** Bei gleichem Rang entscheidet die Position (erst y, dann z, dann x), wer zuerst bekommt. So kommen in der Fabrik
  Rüstung und Werkzeuge vor den Interdimensional SUs an die Reihe, ganz ohne Redstone. `Lock:3b` = Fächer behalten ihre Sorte, leere
  nehmen nichts Neues. Zum Balanced Fill Upgrade gibt es eine Korrektur in Quest Icons 1.3.16 (`drawer_balance_loop`).
- **Vorrangschaltung:** Ein `level_emitter` schaltet die Leitungen zu den alten Hallen ab, solange zu wenig Materie da ist. Die Fabrik
  bedient dadurch zuerst sich selbst.
- **Easy Mob Farm:** vier Verbesserungsplätze. Dreimal Beute bringt dreimal so viel wie dreimal Tempo. Beute, die einen Spieler
  verlangt (Blaze und Breeze Rods, Smaragde der Evoker, Wither-Schädel), fällt nur mit der Schwert-Verbesserung; Phantome und der Drache brauchen keine.
- **Tesserakt:** kein Puffer, beide Seiten müssen geladen sein. Kanäle stehen in Dateien, die nur beim Weltstart gelesen werden, also
  im Menü des Blocks anlegen (Knöpfe „Create“ und „Activate“). Einstellungen im Blockspeicher unter `data:{…}`. Das Dock steht im immer geladenen Lagerkeller.
- **QuarryPlus** schiebt Items und Flüssigkeiten selbst in Nachbarblöcke und lädt beim Arbeiten den eigenen Chunk. Ein Tesserakt im
  *selben* Chunk reicht also, ohne dass jemand da ist. Per Befehl gesetzt braucht der Block `maxEnergy`.
- **Energized Power:** Einstellungen im Blockspeicher sind flache Schlüssel mit Punkt (`"recipe.id"`). **Hochöfen von Tech Reborn:** sich
  berührende Gehäuse zählen als *ein* Körper, eine Lücke lassen.
- **Ledger** protokolliert `fill` und `setblock`, nicht `clone`. Zählungen mit `fill … air` hatten 4,4 Millionen Einträge erzeugt; sie sind
  gelöscht, und Einträge älter als 30 Tage verfallen ab dem nächsten Neustart.
- **Block-Tags in Datenpaketen** dürfen keine IDs der Mods Diagonal Fences/Windows/Walls, Visual Workbench, Easy Anvils und Easy Magic
  enthalten: Diese Mods tauschen Blöcke beim Laden, der Tag wird ungültig.
- **Dauerhaft geladene Chunks nie mit `forceload remove` anfassen**, ohne die Liste vorher zu sichern. Ein Lesewerkzeug hatte einen Chunk der
  Harvest Isle entladen (vom 23.12., 19:17 bis 24.12., 02:32 UTC); seither liest nur noch ein Werkzeug, das die Liste vorher und
  nachher vergleicht.
- **`pause-when-empty-seconds=60`:** Ist niemand da, steht die Spielzeit, und Funktionen mit `schedule` laufen nicht weiter.
- **Anleitungen:** Namen von Knöpfen vorher in der Sprachdatei des Mods nachsehen. „Add“ und „Set“ standen nur im Kopf, nicht im Spiel.
- **Panel:** nur Textdateien, unter 1 MB je Datei. Die Endless Sea reicht nur von y 0 bis 255.
- **Eigene Hilfsspieler** (Testserver): Forge Config API Port erwartet einen Eintrag, der nur beim echten Anmelden entsteht; der Testspieler
  darf die Kanäle `*:config_file` nicht melden.

**Herkunft von Fehlern, die ich selbst gemacht habe**

- **Superior-Armor-Vorlage fehlte seit V1.7.0:** Beim Entfernen der RPG-Rüstung aus den Kisten flog die Gruppe `tier_5_armors` heraus. Sie
  enthält aber gar keine Rüstung, sondern die Schmiedevorlage und acht Kristalle. Korrigiert in ff986c6 (Modpack), Test: 17 Vorlagen in 300
  End-City-Kisten. **Merke:** vor dem Entfernen den Inhalt eines Tags ansehen; zu jedem Quest-Gegenstand gehört ein Test, dass man ihn
  bekommt. `rpg_series/tag_cache.json` muss im Pack liegen, sonst löst der erste Start einer neuen Installation keine Beutegruppe auf.

## Stand 24.12.2026 – Dreamcraft V1.9.0: Mystical Agriculture, Aquarium, Plüschtiere

Auftrag des Nutzers (24.12., 00:35 Uhr MEZ): die inoffiziellen Fabric-Ports von Mystical Agriculture (TylerJM) prüfen und, wenn sie gut sind,
mit Pflicht-Quests für den Dream Star aufnehmen. Ergebnis: **aufgenommen mit Änderungen**. Beschreibung und Messwerte:
`dokumentation/01_dreamcraft.md`, Abschnitt „V1.9.0“.

- **Was ohne Änderung passiert wäre:** Keine Welt lässt sich öffnen, weil zwei Meißel-Rezepte Blöcke nennen, die unser Chisel nicht hat.
  Abhilfe doppelt: Pflanzen aus (`config/mysticalcustomization/configure-crops.json`) *und* Rezepte im Datenpaket `dreamcraft-fixes`.
  **Merke:** Ein Rezept mit unbekanntem Ergebnis verhindert auf 26.3 den Weltstart. Nach jedem Mod-Update zuerst eine Welt öffnen.
- **Fehler der Ports** stehen als fünfzehn Schalter in Quest Icons 1.3.16 (`pack_fixes` in `pack_options.json`). Vor einem Update der Ports
  jeden Schalter prüfen: Gibt es die Methode noch? Die Mixins sind mit `defaultRequire 0` still, wenn nicht. Der Autor lädt nur noch für
  Minecraft 26.4 hoch, für 26.3 kommt also voraussichtlich nichts mehr.
- **Quests:** `tools/dc_quests_mystical.py` (35 Quests, 17 Hauptlinie). Jede Stufe der Hauptlinie wurde im Überlebensmodus mit echten Klicks
  durchgespielt: rund 4.800 Inferium Essence bis zum Insanium Gemstone, rund 13.000 für alle Pflicht-Quests, 25.000 mit allem.
- **Prüfstand:** Server mit allen Pack-Mods und Hilfsspielern (Tests als Java-Klassen, die im Spiel laufen) plus echter Client mit
  Drehbuch. Jeder Fehler wurde mit und ohne Korrektur gezeigt.

**Lehren aus der Prüfung**

- **Welche Dateien liefen in dem Lauf?** Zwei rote Ergebnisse stammten aus Sitzungen mit alten Dateien, drei aus dem Test selbst. Erst Lauf
  und Code lesen, dann von einem Fehler sprechen.
- **Schleichen im Test:** Mods fragen teils die Taste (`isShiftKeyDown`), teils die Haltung (`isCrouching`). Die Haltung folgt erst im
  nächsten Tick. Taste setzen, ein paar Ticks warten, dann klicken.
- **Bilder genau lesen:** Die Zahlen am Awakening Altar waren im ersten Bild sichtbar, aber falsch. „Es wird etwas gezeichnet“ reicht nicht.
- **Attribute und Fähigkeiten nach dem Sterben, dem Weg aus dem End und dem Neuanmelden prüfen:** Der Server baut dabei eine neue
  Spielfigur. Mods, die sich die alte merken, verlieren oder vergessen Boni. Im Test `handleClientCommand(PERFORM_RESPAWN)` benutzen.
- **Mit Shader noch einmal hinsehen:** Iris lässt Zeichnungen weg, deren Pipeline es nicht kennt (Logzeile „Skipping … draw: no Iris shader
  mapping for pipeline …“). So waren die Geister-Podeste der Altäre mit Shader unsichtbar. Quest Icons zeichnet sie dann als kleinen
  beweglichen Block von Minecraft (Teil von `mystical_overlay`).
- **Zwei Spieler am selben Block** und **Abbauen, während es arbeitet,** gehören zu jedem Test von Maschinen und Altären.
- **Aufräumen im Test:** Erst die gefüllten Test-Blöcke entfernen, dann den Boden leeren. Sonst zählt die nächste Runde den Inhalt der
  vorigen mit und meldet verdoppelte Items. Test-Plattformen am Himmel brauchen einen unzerstörbaren Boden, sonst fällt alles ins Leere.
- **Was deckt eine Zahl ab?** „4.800 Essence“ galt nur bis zum Insanium Gemstone, nicht für alle Pflicht-Quests (rund 13.000). Vor dem
  Zitieren nachsehen, wo die Messung aufhört.
- **Klick, Wurf und Rohr sind drei Wege aus einem Fach:** Ein Mod kann dieselbe Regel („Rohre dürfen hier nichts herausnehmen“) aus Versehen
  auch auf den normalen Klick anwenden. Jeden Maschinen-Test mit Klick, Umschalt-Klick, Zifferntaste und Q machen.
- **Pflicht-Quests gegenprüfen:** Zu jeder Pflicht-Quest gehört ein Weg zur letzten Quest. `Book` (Prüfstand) fand eine, die niemand brauchte.
- **Items, die nur zum Teil lesbar sind:** `Codec.orElse(…)` wirft auch weg, was noch lesbar war, und ruft seinen Fehler-Empfänger nicht auf.
  Erst `promotePartial(…)`, dann `orElse(…)`. Test `Part` (Prüfstand): eine Spitzhacke mit einer Verzauberung aus einem entfernten Mod muss in
  jeder Maschine so übrig bleiben wie in einer Truhe.
- **Claims fragen, ohne andere Mods zu stören:** Wer wissen will, ob ein Spieler etwas darf, soll nicht das Ereignis „Block wird abgebaut“ von
  Fabric auslösen. Das hören alle Mods, und manche handeln schon beim Zuhören. Open Parties and Claims hat eine eigene Schnittstelle dafür
  (`IChunkProtectionAPI`), Quest Icons fragt sie direkt (`packfix/OpenClaims`). Immer mit dem echten Spieler fragen: Mit einem erfundenen
  Namen merkt sich der Claim-Mod den falschen Namen, und der Admin-Modus zählt nicht. `rftools_claims` (seit 1.3.14) fragt noch auf die alte
  Art, das kann mit der nächsten Fassung umgestellt werden.
- **Drache zurückholen:** Das Portal auf der End-Insel stammt von BetterEnd und ist größer als das von Minecraft. End-Kristalle wirken 4 oder
  5 Blöcke von der Mitte, also auf dem erhöhten Rand direkt am Portal, nicht auf dem äußersten Block. So steht es jetzt in der Quest.
- **Visual Workbench lässt Items in der Werkbank liegen,** wenn man das Fenster schließt. Im Test nicht als Verlust zählen.
- **Genau die geprüften Dateien hochladen:** `weekly_upload.py … --built` nimmt die Zips des letzten Probelaufs und vergleicht ihre
  Prüfsummen. Ohne den Schalter baut das Skript sie neu (gut zehn Minuten, andere Bytes).
- **Neue Erze auf dem Community-Server:** nur außerhalb des vorberechneten Gebiets oder in neuen Teilen der Mining-Dimension. Eine Weltgrenze
  gibt es nicht (24.12. abgefragt).
- **Server-Pack:** rund 499 von 500 MB (Grenze von CurseForge). `zipsqueeze.py` holt noch wenige MB heraus. Der nächste große Mod braucht
  zuerst Platz.
- **Plüschtiere in Rahmen:** Seit TamaCraft 1.3.8 stehen Plüschtiere als Item aufrecht. In Rahmen, die jemand vorher zum Ausgleich gedreht
  hat, stehen sie jetzt kopfüber und müssen zurückgedreht werden.
- **Blockzustände zählen mit:** Bekommt ein Block mehr oder weniger Zustände (das Aquarium hat seit Beach Craft 3.4.17 zwölf neue Ja/Nein-
  Eigenschaften), verschieben sich die Nummern aller Blöcke dahinter. Fabric vergleicht nur die Namen, nicht die Anzahl. Ein neuer Client auf
  einem alten Server zeigt dann falsche Mod-Blöcke, ohne Meldung (im Spiel nachgestellt). Beach Craft 3.4.17 fängt das ab: Kennt der Server
  das Fenster des Aquariums nicht, zählt der Client das Aquarium wie früher als einen Zustand (`OlderServer`, `OlderServerMixin`). Die
  Liste des Servers muss man sich dafür *vor* dem Umordnen merken: Fabric trägt dabei alles, was nur der Client kennt, in dieselbe Liste
  ein (die erste Fassung sah deshalb nie einen alten Server). **Regel:**
  Ändert ein eigener Mod die Eigenschaften eines Blocks, vor dem Upload `tools/dctest/old_server.py` laufen lassen (neues Pack auf dem
  Server-Pack der letzten Version). Fremde Mods können das jederzeit auch auslösen.
- **Test-Client und Pack müssen dieselbe Fabric API haben:** Der Test-Client lief noch mit 0.169.4, das Pack bringt 0.170.0 mit (kein Fehler
  dadurch gefunden, angeglichen am 24.12.). `release_check.py` vergleicht beides jetzt. Neue Fassung laden: einmal `./gradlew classes` *mit* den
  Umgebungsvariablen der Sitzung laufen lassen (`JAVA_TOOL_OPTIONS` enthält die Zertifikate des Proxys).
- **Arbeitsspeicher:** Das ganze Pack belegt in einer frischen Einzelspieler-Welt rund 3,9 GB (nach dem Aufräumen gemessen, ohne Shader). Mit
  4,3 GB Heap endet das Einschalten eines Shaders in „Out of memory“. Größte Posten: Block-Modelle von Minecraft (588 MB), die geladene Welt
  (342 MB, 1,156 Millionen Blockzustände im Pack), Fusion (279 MB), DataFixer (232 MB), WorldEdit (148 MB). Die fünf Mods von Mystical
  Agriculture machen nur rund 44 MB aus (4.015 MB ohne, 4.059 MB mit ihnen, dieselbe Messung).
- **Offen, schon länger so:** Verlässt man eine Einzelspieler-Welt und öffnet eine andere, bleibt die vorige im Arbeitsspeicher (rund 190 MB,
  mit und ohne die neuen Mods gemessen). Es wird nicht mehr: In der dritten Welt liegt wieder nur eine alte im Speicher. Welcher Mod sie
  festhält, ist noch nicht gesucht.
- **CurseForge und Speicher:** Im `manifest.json` eines Packs kann `"recommendedRam"` (in MB, im Block `minecraft`) stehen, andere Packs tun das.
  Unseres hat den Wert nicht. Vorschlag an den Nutzer: 8192.
- **Rezept-Prüfung und fremde Rezeptarten:** Die Rezepte von Cucumber geben ihr Muster nicht heraus. Die Prüfung legte die Zutaten deshalb
  falsch ins Raster und meldete 101 Rezepte als fehlend. Sie nimmt jetzt die Anordnung des Rezeptbuchs und prüft auch, dass etwas herauskommt.
- **Neue Block-Tags in 26.3:** Ob eine Pflanze auf einem Boden steht und wie schnell sie wächst, fragt Minecraft jetzt über die Block-Tags
  `minecraft:supports_crops` und `minecraft:grows_crops` ab. Mods mit eigenem Ackerboden, die sie nicht füllen, bremsen das Wachstum. So war
  es bei Farming for Blockheads (behoben in `dreamcraft-fixes`). Bei jedem neuen Mod mit eigenem Boden nachsehen.
- **Inventory Profiles Next und fremde Maschinen:** Liegt der Sortierknopf über einem Fach, hilft eine Datei in
  `config/inventoryprofilesnext/integrationHints/` mit `"playerSideOnly": true` je Fenster-Klasse.
- **Zwei Versionen fair vergleichen:** gleicher Ablauf, gleiche Weltkopie, gleiche geladene Chunks, gleiche Tageszeit, gleicher Vorlauf. Eine
  Mob-Farm ohne Tempo-Upgrade braucht 6.000 Ticks je Durchgang. Wer kürzer misst, meldet „liefert nicht“, obwohl alles stimmt.
- **Community-Server:** läuft seit dem 24.12., 15:38 UTC mit V1.9.0 (nächster Abschnitt).
- **Test-Clients nach einem Zeitlimit prüfen:** `timeout` beendet nur Gradle, das Spiel selbst kann mit 7 GB weiterlaufen. Vor dem nächsten
  Lauf `pgrep -x java -a` ansehen und den Rest über seine Prozessnummer beenden.
  - Der Spawn-Schutz von Minecraft (`spawn-protection`) hält Flächenwerkzeuge und Erntemaschinen nicht auf, auch nicht die Hämmer, die
    schon vorher im Pack waren. Ein Claim schützt den Spawn (auf dem Community-Server ist das so).
  - Eine Erntemaschine von Mystical Agriculture kennt ihren Besitzer nicht. Sie arbeitet für den, dem das Land unter ihr gehört. Steht
    sie auf freiem Land, lässt sie auch den Claim des eigenen Besitzers in Ruhe (steht so in der Quest).


## Stand 24.12.2026 (abends) – Community-Server auf V1.9.0, Absturz behoben (Quest Icons 1.3.17), Insel „The Mystic Fields“

Auftrag des Nutzers (24.12., 15:59 Uhr MEZ): alte 1.20.1-Welt löschen, Server sofort updaten, Tesseract-Netzwerke anlegen, Fabrik auf dem
Server prüfen und eine eigene, vorbereitete Insel für das Kapitel „The Mystic Fields“ bauen. Alles erledigt, Einzelheiten in
`dokumentation/01_dreamcraft.md` (Abschnitte „Update auf V1.9.0“ und „Insel The Mystic Fields“).

- **Absturz auf dem Server:** Ein Mod hatte eine Klasse, die ein reiner Server nicht laden kann, weil eine Methode darin nur für den Client
  gedacht ist. Behoben mit Quest Icons 1.3.17 (Schalter `nameless_trinkets_server`, nur auf dem Server nötig). Spieler mit 1.3.16 können
  beitreten. Auf dem Community-Server seit dem 24.12., 16:48 UTC. Hochgeladen mit Freigabe des Nutzers (24.12., 20:48 Uhr MEZ): Quest Icons
  1.3.17 = 10584833, Dreamcraft V1.9.1 = 10584971, Server-Pack 10584972.
- **Solche Klassen findet man vorher:** Alle Klassen der Server-Mods durchgehen und fragen: Nennt eine Methode einen Client-Typ, der beim Prüfen
  der Klasse geladen werden muss? Und führt ein Weg vom Server dorthin? Der eigene Prüfer dafür (Java, `java.lang.classfile`) fand in den
  272 Server-Mods 336 solche Wege, 78 davon ohne Client-Code dazwischen. Dazu kam ein
  zweiter Durchgang Methode für Methode (231 Stellen). Von Hand nachgesehen blieb genau ein echter Fehler übrig.
  **Bei jedem neuen Mod wiederholen**, der Fehler zeigt sich sonst erst im Spiel.
- **Neue Prüfung beim Hochladen:** `weekly_upload.py` vergleicht jetzt jedes Paket mit der zuletzt veröffentlichten Fassung und bricht ab, wenn eine
  Datei oder eine Einstellung fehlt (`tools/weekly/lost_settings.py`, gewollte Ausnahmen stehen als `lost_ok` im Plan).
- **Erst Gegenprobe, dann Korrektur glauben:** Der erste Test ging grün durch, hatte aber nichts bewiesen, weil die Voraussetzung für den Fehler
  gar nicht erfüllt war. Erst als der Testserver mit der alten Fassung genauso abstürzte wie der echte, zählte das Ergebnis mit der neuen.
- **Wie viele Spieler sind da?** Nur dem Befehl `list` glauben. Mein schnelles Auszählen des Logs meldete null, es waren vier.
- **Dateien auf den Bisect-Server bringen:** Kleine Binärdateien (einige KB) gehen als Formular über die Schnittstelle zum Schreiben. Das
  Panel schneidet dabei Leerzeichen am Anfang und Ende ab, deshalb als `tar` mit einem Schlusswort verpacken und auf dem Server entpacken.
  Ein Jar mit 1,35 MB lehnte die Schnittstelle mit 403 ab. Weg dafür: Datei ins öffentliche Archiv legen und der Server holt sie selbst
  (`files/pull`).
- **Tesseract-Kanäle ohne Menü anlegen:** Der Mod liest seine Dateien (`world/tesseract/…`) nur beim Start. Kanal und Zuordnung vor dem Start
  schreiben, dann wirken auch Einträge für Tesserakte, die erst später gesetzt werden.
- **Insel in einem Zug planen und prüfen:** Entwurf → Bau in einer Kopie der Basis → zwei unabhängige Prüfer (Mechanik und Texte) → ein dritter
  prüft deren Befunde → echter Spiel-Client. Die Prüfer fanden 42 Punkte, der dritte bestätigte 40 und fand noch sieben, darunter eine
  echte Falle in der Reihenfolge der Quests. Ein vierter las am Schluss jede
  Tafel und jede Buchseite gegen die Spieldaten: 191 Aussagen, sechs kleine Fehler. Ein fünfter prüfte diese sechs nach, spielte das Kapitel in
  Gedanken durch und fand noch fünf Lücken, vor allem fehlende Mengenangaben. Der Aufwand lohnt sich bei allem, was ein Spieler Schritt
  für Schritt nachmacht.
- **Insel live seit dem 24.12., 18:11 UTC:** 155.875 Blöcke in 18 Sekunden, keiner falsch, keine spürbare Verzögerung, danach kein Neustart nötig.
- **Tesserakte wirklich ausprobieren:** Zehn Maschinen auf der Insel achtmal per Befehl geleert, jedes Mal nach zwei Sekunden wieder voll. Ein voller
  Speicher allein beweist nichts, denn den hatte der Bauplan so gesetzt.
- **Einen Server im Test so verlassen wie ein Spieler:** `Minecraft.disconnectFromWorld(...)`, nicht `Minecraft.disconnect(screen, false)`. Der zweite
  Aufruf lässt die Verbindung offen. Der Server beendet sie zwei Minuten später, und mitten in der nächsten Welt werden deren Einstellungen
  entladen. Das sah wie ein Absturz des Packs aus, war aber der Test (`PackTest.leaveServer` im Testprogramm).
- **4 GB reichen dem Pack nicht,** wenn man von einem Server in eine eigene Welt wechselt: Der Test-Client war zu 99,9 % voll und räumte fast nur
  noch auf (118-mal in sieben Minuten, zusammen fünf Minuten Stillstand). Mit 5 GB lief dieselbe Prüfung durch. Die Welt des Servers bleibt
  dabei im Speicher (zwei `ClientLevel` statt einem). Spricht für `"recommendedRam": 8192` im Manifest (Entscheidung des Nutzers).
- **Text auf Tafeln immer im Bild prüfen,** nicht nur im Entwurf: Ein Block davor kann eine Zeile verdecken.
- **Quests zählen nur, was man bei sich trägt,** und nur, wenn die Quest offen ist. Vorbereitete Blöcke auf der Insel zählen nicht. Deshalb liegen
  in den Kisten die Zutaten für eigene Geräte, aber nie das Quest-Item selbst.

## 25.12.2026: V1.9.1 live, Obergrenzen, Quarry

- **Community-Server auf V1.9.1** seit 11:43 UTC (54 Sekunden offline, 30-Minuten-Countdown im Chat). Einzelheiten in `dokumentation/01_dreamcraft.md`.
- **Schubladen begrenzen die Fabrik,** nicht die Maschinen: Grundwert je Fach 32, 16 oder 8 Stapel (ein, zwei, vier Fächer), Faktor je Aufrüstung: Obsidian 2,
  Kupfer 4, Eisen 8, Gold 16, Smaragd 64, Diamant 256. Eine Aufrüstung lässt sich im laufenden Betrieb tauschen, der Inhalt bleibt.
- **Nach dem Einbau den Verbrauch über Stunden vergleichen,** nicht nur prüfen, ob alles läuft: Erst der Vergleich zweier Tage zeigte, dass eine ältere Maschine
  das Zinn der Fabrik aufbrauchte. Eine Maschine ohne nahe Obergrenze ist ein Verbraucher ohne Ende.
- **Stoppt eine Maschine wirklich?** Erst wenn auch ihr eigener Ausgabeplatz voll ist (bis 64 Stück). Vorher sieht es aus, als liefe sie trotz voller Schublade
  weiter.
- **QuarryPlus hält seinen Chunk über die normale `forceload`-Liste wach.** Läuft auf dem Server eine Quarry, stehen dort mehr Einträge als die eigenen.
  Diese Liste nie blind auf den alten Stand zurücksetzen, sonst bleibt die Quarry stehen. Dasselbe passiert im Test: Ist der Chunk beim Aufstellen schon
  eingetragen, legt die Maschine keinen eigenen Eintrag an, und ein späteres `forceload remove` hält sie an.
- **Strom in Testkopien:** Dort steht die Uhr still (zuletzt mitten in der Nacht), und der gemeinsame Speicher ist nur teilweise gefüllt. Vor jeder Messung mit
  Maschinen Uhrzeit und Speicherstand setzen, sonst misst man den leeren Speicher.
- **Maschinen und Claims:** Eine Quarry gräbt in keinem Claim, auch nicht im eigenen. Ihren Fake Player nicht ungeprüft in
  `staticFakePlayers` eintragen: Er hat keinen eigenen Standort, der Claim-Mod kann ihn also keiner Maschine zuordnen. Dann könnten auch fremde Quarrys in fremden
  Claims graben (vermutet, nicht getestet).
- **Lager vergleichen heißt die ganze Basis vergleichen:** Ein Blick nur in die dauerhaft geladenen Chunks fand die Ware der Quarry nicht, sie lag einen Chunk
  weiter. Teilt man das Gebiet auf, die Chunk-Reihe an der Nahtstelle nicht doppelt zählen.
- **Reihenfolge im Lager** (Tom's Storage): Ohne Angabe ist die Kiste zuerst dran, die das Netz zuerst findet. Steuern lässt sich das je Anschluss mit der
  Priorität (`lowest` bis `highest`), auch im laufenden Betrieb per `data merge block`; nach wenigen Sekunden gilt sie.
- **Nach einem Test auch die Festplatte lesen,** nicht nur den laufenden Server: Erst der Vergleich der Weltdatei (nach `save-all flush`) mit dem Stand im Spiel
  zeigte, dass ein Tank seinen Füllstand nicht speichern ließ. Ein Test mit Neustart gehört zu jedem Lager für Flüssigkeiten und Strom.
- **Sagen, was wirklich gemessen ist:** Bis zum Ende gegraben wurde die 64 × 64-Grube nur mit dem Chunk Destroyer. Die Quarry Plus lief in dieser Größe
  nur für die ersten Minuten, ihre Dauer ist hochgerechnet.
- **Angaben zu Mod-Teilen erst in der Einstellung nachsehen:** Den „Void Module“ hatte ich dem Nutzer empfohlen, unter Fabric gibt es ihn nicht.

## 26.12.2026: Schaubasis wächst ohne Obergrenze

- **Auftrag des Nutzers:** Lager ohne Obergrenze für Rüstungen, High-End-Teile und Rohstoffe; Fabrik läuft auch ohne Spieler; viel mehr Platz für Flüssigkeiten; genug Strom durch die
  Tesserakte; Übersicht, wo alles steht; Ausrüstungsstation neben einem großzügigen Schlafraum; ein neuer, eigener Mod (noch nicht öffentlich, Stand und Dateien nur im Chat). **Kein Update des Packs** bis auf Weiteres.
- **Eingebaut am 26.12. gegen 08:20 UTC** nach 30 Minuten Ankündigung, 54 Sekunden offline, danach alles im laufenden Betrieb und ohne Spieler. Vorher acht Proben in einer Weltkopie, zwei
  davon mit echtem Client. Entwürfe: `dreamcraft/showcase-base/design` (`d_deep`, `d_suite`, `d_crown`, `d_coal`, `d_limit`).
- **Der Server hält ohne Spieler nicht mehr an** (`pause-when-empty-seconds=-1`). Vier weitere Chunks sind dauerhaft geladen. Rechenzeit danach 10 bis 14 ms je Tick.
- **Obergrenzen:** 509 vorhandene Schubladen und alle neuen (Schatzkammer, Mühle, Rüstkammer) haben die Aufrüstung ohne Obergrenze. Sie hat kein Rezept, es gibt sie nur für Admins. Die
  Zwischenprodukte der Fabrik behalten ihre Grenze, sonst fräße ein Schritt die Rohstoffe aller anderen.
- **Strom:** 20 weitere Dimensionsspeicher an vier Tesserakten; gemessen kamen etwa 185.000 E je Tick an einem fernen Tesserakt an, vorher höchstens 16.384. Die Sonnenkrone liefert in der Probe
  1,33 Millionen E je Tick am Mittag und 0,98 Millionen in der Nacht.
- **Gefundene Verschwendung:** Ein Abfalltank verbrannte in der Fabrik stündlich Tausende Einheiten Materie. Ein kleinerer Tank hat das beendet.
- **Tech-Reborn-Tanks:** Was ein Rohr oder Tesserakt hineinlegt, wird nicht immer gespeichert (behoben in Quest Icons 1.3.18, noch nicht veröffentlicht). In der Basis hält bis dahin eine Uhr
  je Chunk die Tanks im Speicher aktuell.
- **Absturzmeldung eines Spielers zu Nameless Trinkets:** betraf V1.8.0 bis V1.9.0 und ist seit V1.9.1 behoben (Quest Icons 1.3.17). Wer sie noch sieht, muss Client und Server-Pack
  aktualisieren.


## 28.12.2026: Schaubasis: alles läuft immer, nichts wird mehr weggeworfen

- **Regeln des Nutzers (27.12.):** Alle Farmen und Maschinen laufen immer, auch ohne Spieler. Die Serverlast wird nicht mehr gemessen, Proben prüfen nur noch, ob alles stimmt und produziert.
  Jedes Zwischenprodukt sammelt sich im Lager und wird immer mehr. Reihenfolge: erst die Basis, dann der eigene Mod, dann Film und CurseForge-Texte. **Weiterhin kein Update des Packs ohne Freigabe.**
- **Live seit 27./28.12.** (ohne Neustart, mit kurzer Warnung im Chat): Werkstatt unter einem Eisberg mit 70 Werkbänken und zweiter Materie-Mühle, zwei Maschinenwände (45 Maschinen, 132 Waren),
  Trophäenwand für Boss-Beute (105 Fächer), Essenz-Glashaus (27 Waren), zwölf Erntemaschinen, Versorgungskammer der Tech-Insel, eigener Nachschub für Leuchtsteinstaub, Fächer ohne Obergrenze statt
  der Mülleimer in Fabrikhalle und Hafen. 64 Chunks sind dauerhaft geladen.
- **In Arbeit:** eine Halle für die Uran-Kette (Erz bis Brennstab), goldene Äpfel und Harzziegel. Rezepte und Bauplatz sind geprüft, das Bauteil ist geschrieben, aber noch nie gelaufen.
- **Vorbereitet, nicht hochgeladen:** Quest Icons 1.3.18 (`release/1.3.18` = ca43c07: Tank-Korrektur, Rezept für die unendliche Schubladen-Erweiterung, RFTools geht mit weniger Arbeit durch ein
  Inventar und antwortet schneller) und das nächste Pack (`dreamcraft-1.7` = 00f6cb1). Beides braucht eine Freigabe und einen Neustart des Community-Servers.
- **Eigener Mod (noch nicht öffentlich):** 1.0.1 hat der Nutzer getestet; 1.1 setzt das Feedback um und ist seit 29.12. geliefert, 1.1.1 vom 30.12. bessert Kleinigkeiten nach (Stand und Dateien nur im Chat). Quelltext liegt nur lokal und nie in einem öffentlichen Repo.
- **Wo der genaue Stand liegt:** Entwürfe, Koordinaten und Messwerte der Basis sind privat und nicht im Archiv. Der Arbeitsstand steht in `STATE.md` im Arbeitsordner der Sitzung; eine Sicherung hat
  der Nutzer als ZIP im Chat.
- **Gelernt:**
  - Tech-Reborn-Maschinen verteilen jedes Produkt zu gleichen Teilen auf alle Seiten mit „Ausgang“. Ein Mülleimer an der zweiten Seite frisst deshalb die Hälfte, auch wenn das Fach noch Platz hat.
  - Eine gesperrte Walzmaschine verteilt ihre Zutaten nur, wenn alle neun Felder belegt sind. Bei Rezepten mit Lücken füllt sich ein Feld nach dem anderen.
  - Ein Trichter von Tom's Storage liest einen geänderten Filter erst, wenn er neu gesetzt wird. Ein Listenfilter verteilt nicht reihum: ein Trichter je Ware.
  - Vor jedem Einbau zeigt eine Funktion „erst nur schauen“ die Abweichungen vom Plan. Weicht die Weltkopie ab, auf dem Server nachsehen: Es kann auch nur in der Kopie fehlen.
  - Bestände immer zweimal lesen und den Zuwachs je Stunde rechnen. Ein einzelner Blick verwechselt aufgebrauchte Startvorräte mit Stillstand.

## 29.12.2026: Schaubasis: fast jede Ware wächst, Bericht ist beim Nutzer

- **Zählung am 29.12. (alle Fächer, Kisten und Maschinen):** 1.006 von 1.182 Waren nehmen zu, zusammen rund 75.000 Stück pro Stunde. 164 stehen, weil es für sie keine automatische Quelle gibt oder weil
  sie sofort weiterverarbeitet werden, 12 gehen leicht zurück. Lager: 15.070 Plätze, 3.774 belegt. Von jedem Teil der Nano- und Quantum-Rüstung kommt alle 40 Minuten eines dazu.
- **Live seit dem 28./29.12.** (ohne Neustart, jeweils kurze Warnung im Chat): Halle der Uran-Kette, dritte Materie-Mühle, „Great Kitchen“ mit Kochtöpfen und Schneidebrettern, Obstgarten mit 26 Früchten,
  16 Wachstumskammern ohne Obergrenze, Lehrstücke für Nethersteine, Kelp und Farbstoffe, Nachschub für Öl, Lithium und Endstein-Staub. 69 Chunks sind dauerhaft geladen.
- **Nachtrag 29.12. (06:24 UTC):** 1.079 von 1.182 Waren nehmen zu, keine wird mehr stetig weniger, 6,4 Millionen Teile liegen in den Schubladen. Neu seit dem Bericht: eine Kristall-Galerie, in der acht
  Edelsteine aus Mythic Upgrades nachwachsen, eigene Zufuhr für Soulsand-Öl und Lithium, ein Elektrolyseur für Wasserstoff und ein fester Nachschub für leere Brennstäbe. Damit ist die Basis fertig.
- **Der Bericht an den Nutzer ist geliefert.** Am 29.12. abends kam die Freigabe für die neue Fassung (nächster Abschnitt).
- **Gelernt:**
  - Vor jedem neuen Trichter nachsehen, ob das Netz die Ware überhaupt sieht: Schubladen in einer Gruppe hängen nicht automatisch am Netz.
  - Ein Trichter von Tom's Storage vergleicht Ware **und** Zusatzdaten. Bleiben beim Umstellen alte Zusatzdaten im Filter stehen, steht er still. Deshalb ganz neu setzen statt nur den Filter zu ändern.
  - Nach einem `/reload` erkennen Schubladen und Trichter manche Werkzeuge nicht mehr als dieselbe Ware. Ein kleines Datenpaket liest die betroffenen Fächer danach neu ein.
  - Kabelanschlüsse lesen ihren Filter erst nach einer Sekunde. Immer offene Trichter erst danach öffnen.
  - Schneidebrett und Kochtopf von Farmer's Delight lassen sich mit Trichtern betreiben, Früchte von Croptopia mit Tech-Reborn-Gewächshäusern ernten. Vorher war das Gegenteil behauptet worden, ohne im
    Quelltext nachzusehen.
  - Wird ein Bauteil durch ein neueres ersetzt, vorher prüfen, ob jede Maschine danach noch alle Zutaten bekommt. Ein entfernter Trichter ließ die Brennstab-Maschine fast sechs Stunden stehen.
- **Weihnachtsgeschenk (seit V1.9.1 im Pack):** Der Block `presents` lag bis Weihnachten nur in den fertigen Dateien. Seit dem 29.12. steht er im Pack-Repo (`dreamcraft-1.7` = `26.3` = 807afc7), damit
  ihn das nächste Update nicht verliert. Er kommt jedes Jahr am 24./25.12. wieder. Aufbau: `dokumentation/02_quest_icons.md`, Abschnitt 23.
- **Eigener Mod (noch nicht öffentlich):** Version 1.1 (29.12.) und die Nachbesserung 1.1.1 (30.12.) sind fertig und geliefert: alle Servertests, der Spielbeginn im ganzen Pack und Reisen in neuer und alter Welt bestanden. Auch der englische Film mit Shadern, Bilder und Texte für die Projektseite sind geliefert (29.12.). Offen: Der Nutzer entscheidet über Lizenz, Release oder Beta und die Veröffentlichung.

## 30.12.2026: Dreamcraft V1.9.2 und Quest Icons 1.3.18 hochgeladen

- **Auftrag vom 29.12. (abends):** neueste Fassung mit den angekündigten Korrekturen hochladen; ein Spieler meldete Fehler bei diagonalem Glas und Clear Connected Glass.
- **Dateien:** Quest Icons 1.3.18 = 10725663, Dreamcraft V1.9.2 = 10726956, Server-Pack 10726960. Branches: Quest Icons `release/1.3.18` = `26.3`, Pack `dreamcraft-1.7` = `26.3`.
- **Inhalt und Prüfungen:** `dokumentation/01_dreamcraft.md` (V1.9.2) und `02_quest_icons.md` (Abschnitt 22). Basislinie für das nächste Update: `research/dreamcraft-releases/V1.9.2`.
- **Community-Server:** Läuft seit 30.12.2026, 02:39 UTC mit V1.9.2. Niemand war online, deshalb ohne Countdown, ein Neustart von 94 Sekunden. Getauscht wurden nur vier Mods und fünf Textdateien; Welt, Einstellungen und Datenpakete sind unverändert, alle 35 Korrekturen sind eingeschaltet.
- **Rote Meldung „Access to this claim is limited“:** Sie kommt von Open Parties and Claims, sobald der Besitzer eines Claims oder der Besucher selbst mehr Chunks belegt, als `maxPlayerClaims` erlaubt (im Pack 500).
  Dann lässt der Mod jeden Besucher nur einmal in fünf Minuten etwas benutzen. Abhilfe in der Konsole: `opac player-config for <Spieler> set claims.bonusChunkClaims <Zahl>`. Das gilt sofort, ohne Neustart;
  `oclaims about <Spieler>` zeigt den Stand. Der Mod schreibt den Wert alle zehn Minuten auf die Platte. Auf dem Community-Server am 30.12. einmal angewandt, mit Freigabe des Nutzers.
- **Gelernt:**
  - Wer fertig gebackene Modellteile dreht, nimmt ihnen Ort und Nachbarn. Mods mit verbundenen Texturen sehen dann nichts mehr. Die Korrektur muss außerhalb von deren Hülle sitzen, sonst laufen ihre Regeln ins Leere.
  - Vor einer eigenen Korrektur nachsehen, ob es neuere Fassungen der beteiligten Mods gibt. Hier halfen sie nur zum Teil, brachten aber andere Verbesserungen mit.
  - Kleiner Test-Client nur mit den beteiligten Mods (3 GB, fünf Minuten je Lauf): Fehler nachstellen, dann mit und ohne Korrektur dieselben Bilder. Erst danach das ganze Pack.
  - Für wenige getauschte Mods reicht der kurze Weg auf dem Community-Server: neue Jars vom Server selbst in einen Nebenordner laden lassen, Textdateien schreiben, dann im kurzen Stopp umbenennen. CurseForge schreibt
    `+` in Dateinamen als `-`, deshalb Namen vergleichbar machen, bevor man das alte Jar sucht.
- **Für die nächste Version vorgemerkt (30.12.):** zwei gemütliche Mods (Kaleidoscope Cookery Refabricated, Cluttered als Fabric-Port). Nicht gewünscht ist, dass das Questbuch Fortschritt vor dem Freischalten zählt; das bleibt, wie es ist.
  Einzelheiten und Prüfstand stehen oben in `dokumentation/08_offen_und_zu_testen.md`. Vor einer Zusage an Spieler immer erst nachsehen, ob es einen Mod für Fabric 26.3 gibt.

## 02.01.2027: Wochen-Update, Dreamcraft V1.10.0 mit Kaleidoscope Cookery und Cluttered

- **Auftrag:** vier gemeldete Fehler prüfen und beheben, nach weiteren Meldungen suchen, dann alle sechs Projekte hochladen. Ohne Helfer gearbeitet, wie gewünscht.
- **Dateien:** Quest Icons 1.3.19 = 10839575, Beach Craft 3.4.18 = 10839576 (Server-Fassung 10839579), Tamacraft 1.3.9 = 10839577, Challenge Craft 1.1.10 = 10839578, Dreamcraft V1.10.0 = 10840107 (Server-Pack 10840109),
  Challenge Craft Modpack v4.8 = 10840119 (Server-Pack 10840121). Basislinie: `research/dreamcraft-releases/V1.10.0`.
- **Inhalt und Prüfungen:** `dokumentation/01_dreamcraft.md` (V1.10.0), `02_quest_icons.md` (Abschnitt 24), `03` (20), `04` (8), `05`, offene Punkte in `08`.
- **Community-Server:** Der Community-Server läuft noch mit V1.9.2. Das Update kommt nach der Regel vom 18.12.2026: Erst markiert der Nutzer das Server-Pack, dann folgt das Update bei leerem Server oder mit 30 Minuten Ansage im Chat.
- **Gelernt:**
  - Meldungen nicht nach der Vermutung des Spielers untersuchen. „Liegt an der Tierart“ war der Grundstücksschutz, „keine Ember Pups“ war Pech plus zwei echte Fehler.
  - Seit 26.3 entscheidet das Block-Tag `blocks_motion_no_leaves`, ob Regen an einem Block hängen bleibt. Jeder eigene Mod mit festen Blöcken braucht den Eintrag.
  - Der Test-Client mischt die Startreihenfolge der Mods, ein Spieler-Client und ein Server nicht. `-Dfabric.debug.loadLate=<mod>` stellt eine schlechte Reihenfolge auch auf einem Server nach.
  - Unmittelbar vor dem letzten Bau nachsehen, ob neue Mods des Updates schon eine neuere Datei haben. Hier waren es beide; eine davon bringt einen Blockzustand mehr und hätte später alte und neue
    Spieler durcheinandergebracht.
  - Überschneidungen von Rezepten: Die Liste von Polymorph nennt auch Rezepte, deren Muster auf dem Kopf steht. Ob sie sich wirklich stören, zeigt erst der Vergleich der Muster.
  - Große Klangdateien gehören nicht ins Server-Pack. Eine Server-Fassung des eigenen Jars schafft Platz.
