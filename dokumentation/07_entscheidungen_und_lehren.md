# 07 – Wichtige Entscheidungen und technische Lehren

## 1. Entscheidungen und warum

### Modpack Dreamcraft
| Entscheidung | Warum |
| --- | --- |
| **Quest-System in Quest Icons statt FTB Quests** | FTB Quests gibt es für Fabric nur bis 26.1.2. Quest Icons hatte schon ein CurseForge-Projekt und lässt sich per API hochladen. |
| **Quest Icons 1.2: FTB-Quests-Import und 26.2** (7.11.2026) | Die neueste FTB-Quests-Datei ist 26.1.2.10 (nur NeoForge). Packs, die auf 26.2 oder 26.3 wechseln, haben kein FTB Quests; mit einem Befehl kommt ihr Buch in Quest Icons. Das ist der stärkste Grund für Pack-Macher, Quest Icons zu nehmen (Outreach). |
| **Quests per Generator** (`dc_quests*.py`) statt von Hand | 328 Quests bleiben einheitlich, jede ID lässt sich automatisch prüfen (`qcheck.py`), Änderungen sind reproduzierbar. |
| **Quest-IDs als FNV-1a-Hash** von „Kapitel:Schlüssel“, neue Belohnungen nur ans Ende | Der Fortschritt der Spieler bleibt bei jedem Update erhalten; so konnte „Master of Dreams“ eine zweite Krone bekommen, die auch alte Spieler abholen. |
| **REI ersetzt durch JEI + Just Enough Professions** | REI 26.3 konnte die datengetriebenen Brau-Rezepte (557) und den Kochtopf von Farmer's Delight (27) nicht anzeigen – Hunderte Fehler. |
| **Just Enough Resources entfernt** (V1.2) | Sein JEI-Plugin scheitert an BetterNethers Biomen und zeigte keine einzige Seite. |
| **Mods mit frühen Mixin-Konflikten entfernt** (FrozenLib mit Wilder Wild und Simple Copper Pipes, ModernFix-mVUS, Cherished Worlds/SpectreLib) | Sie laden Chat-Klassen schon im preLaunch; dann schlagen die Mixins anderer Mods fehl und der Client startet nicht. |
| **Mods mit Registry-Fehlern entfernt** (MCPitanLib, Enhanced Quarries, Display Case) | Sie schreiben Rezept-JSON global um oder nutzen alte Formate – der Server startet nicht. |
| **Shader eingebaut, aber aus** | Gut für starke PCs, ohne schwache PCs auszubremsen. |
| **Start in der Ego-Sicht** (V1.2) | Shoulder Surfing setzte neue Spieler in die Schulterkamera; F5 geht weiterhin. |
| **Menü mit Autoscale** (V1.2) | Bei 854×480 war kein Knopf klickbar, bei 1366×768 fehlte „Quit Game“. |
| **Jede Version erst wie ein Spieler installieren** (`tools/prodtest`) | Der Loom-Test ist eine Entwicklungsumgebung und zeigt nicht alles, was Spieler sehen (er fand die Menü-Fehler von V1.1). |
| **Reihenfolge: erst Mod hochladen, Freigabe abwarten, dann Pack** | Eine neue CurseForge-Datei ist erst nach rund 10 Minuten Prüfung herunterladbar; ein Pack, das sie früher referenziert, wäre kaputt. |
| **Tamagotchi als normale CurseForge-Datei im Manifest** | Das Pack zieht die veröffentlichte Datei; `mkpack.py` nimmt eine andere Datei-ID als viertes Argument (z. B. 1.2.0). |
| **Dream Star braucht Zutaten aus allen Ecken des Packs**, mit Ladebedingung und Ersatzrezept | Er soll beweisen, dass man das ganze Pack gespielt hat (wie der ATM Star). In anderen Packs fehlen die Mods – dort gilt ein teures Vanilla-Rezept. |
| **„Master of Dreams“ gibt zwei Quest Crowns** | Der Stern verbraucht eine, die andere bleibt als Trophäe. |

### Beach Craft
| Entscheidung | Warum |
| --- | --- |
| **Eigenes Treibholz-Portal** | Die Custom Portal API gibt es für 26.3 nicht. Treibholz an Oberwelt-Stränden, 4 Rahmen pro Rezept und Ringe im Loot machen es überhaupt erreichbar. |
| **Archipel statt Oberwelt-Gelände** (3.0) | Die alte Dimension kopierte die Oberwelt-Form mit Meeresspiegel 100 – riesige Steinmassive im „endlosen Meer“ (Design-Frage aus dem 2.0.1-Review). |
| **Raft-Dimension dunkler** (Umgebungslicht 0 wie die Oberwelt) | Vorher war alles immer voll hell: der Graben, die Tiefsee und Räume waren nie dunkel, Leuchtpflanzen fielen nicht auf. Die Sonne steht weiter fest, deshalb bleibt die Oberfläche hell. Folge: Licht mitnehmen oder Helmlampe – deshalb kam die Helmlampe dazu. |
| **16×16-Texturen im Vanilla-Stil** | Qualität durch gute Pixel-Art statt Auflösung; alles passt zu Vanilla und den anderen Mods. Auch die 2.0-Texturen wurden in diesem Stil neu gezeichnet. |
| **Story mit hartem Gating, aber ohne Sackgassen** | Der Boss soll erst nach der Story kommen (unzerstörbares Sanktum, Schlüssel nur aus vier Sigils). Damit niemand hängen bleibt, hat jede Truhe eine Karte und das Journal zeichnet neue. |
| **Module mit festen Besitzern, Ressourcen per Python** | Mehrere Agenten bauten parallel; jedes Modul ändert nur seine Dateien. Der Resource-Merge bricht bei doppelten Dateien ab, statt still zu überschreiben. Generatoren sind wiederholbar und prüfbar. |
| **Haie beißen Flöße, verstärkte Fundamente nicht; Spielregel zum Abschalten** | Spannung wie in Raft, aber mit Ausweg; Server können es mit `/gamerule raft:shark_bites false` abstellen. |
| **Boss-Infos nur hinter Spoilern** (Almanac, CurseForge, Doku) | Die Überraschung bleibt für die, die sie wollen. |

### Arbeitsweise und Veröffentlichen
| Entscheidung | Warum |
| --- | --- |
| **Höchstens 4 Agenten gleichzeitig** (dein Wunsch), Arbeit vorher in WIP-Commits sichern | Nutzungslimit; mehrere Pausen durch das Limit verloren so keine Arbeit (die WIP-Commits sieht man in jedem Repo). In der ersten Dreamcraft-Runde war es höchstens ein Subagent. |
| **CurseForge-Beschreibungen von Hand einfügen** | Für Projektbeschreibungen gibt es keine API. Deshalb liegt jede als fertiges HTML für die Quellcode-Ansicht im Repo. |
| **Server-Pack von Hand markieren** | `isServerPack` wird beim API-Upload ignoriert. Prüfen geht aber automatisch: `https://www.curseforge.com/api/v1/mods/<Projekt>/files/<Datei>` (User-Agent `Kasax007-release/1.0`) zeigt beim Hauptfile `hasServerPack`; beim Server-Pack ist `dateModified` der Zeitpunkt der Markierung. `…/files?pageSize=50&sort=dateCreated&sortDescending=true` listet alle Versionen. |
| **Geht ein Update raus, kommt alles Fertige mit** (seit 16.12.2026) | V1.6.9 brachte nur den Kochtisch-Fix. Der Kisten-Fix für die Quest-Belohnungen, der Flaschenpost-Fix und die Zauberbuch-Texte waren fertig, aber für die Wochenrunde am 18.12. zurückgehalten. Deine Antwort: „warum hast du nicht direkt alles geupdated … Das ist ja dumm“. Deshalb kam am selben Tag V1.6.10. Fertige und getestete Fixes warten nicht auf einen Termin. |
| **Vor jedem Dreamcraft-Upload läuft der Release-Check** (seit 16.12.2026, V1.6.11) | Ein Spieler konnte keine Bretter craften. Bis dahin prüfte nichts vor einem Release das Crafting. Dein Auftrag: „große Testliste bauen vor neuen Versionsreleasen ab in Zukunft“. `tools/dctest/release_check.py` prüft die fertigen Zips: Crafting im Einzelspieler und auf dem Server (alle ~10.100 Rezepte), Kochtisch, Loot-Kisten, Start und Neustart des Server-Packs. Hochgeladen wird nur bei PASS. Jeder Fehler, der Spieler erreicht, bekommt dort einen eigenen Check. |
| **Challenge Craft: Fixes nur auf einem Branch, keine Versionsänderung** | Jede Änderung von `mod_version` auf `26.3`/`26.3-lockout-bot` veröffentlicht automatisch – das braucht dein Go. |
| **Tamagotchi 1.2.0 nicht selbst veröffentlicht** | Release läuft über Tag/Workflow; eine Sitzung darf keine Tags pushen und ein Release ist nach außen sichtbar. |
| **Beach Craft 3.0.0 nicht hochgeladen** | Das Berechtigungssystem hat den Upload blockiert – du entscheidest. |
| **Kein CurseForge-Token in Dateien oder Ausgaben** | Seit 4.12.2026 ein Netzwerk-Secret der Umgebung, das der Proxy einsetzt (vorher `$SP/.cf_token` außerhalb der Repos). |
| **Videos mit echten Spielgeräuschen** (Reviews) und Shadern (TikTok v2) | Reviews sollen zeigen, wie es sich wirklich anhört; der TikTok soll so schön wie möglich aussehen. |
| **Bob immer als „early stage of development“** | Deine Vorgabe für alles Öffentliche zu Challenge Craft. |

---

## 2. Technische Lehren

### Minecraft 26.3 und SDL
- **26.3 nutzt SDL statt GLFW für Eingaben.** Maustasten: links = **1**, Mitte = 2, rechts = 3 (GLFW: links 0). Escape ist
  **41** (GLFW 256). Nie feste Zahlen verwenden, immer `InputConstants.MOUSE_BUTTON_LEFT/RIGHT/MIDDLE` bzw. die
  Tasten-Konstanten. Das hat das Quest-Buch (Hotfix 1.0.2), Escape in Quest Icons (1.1.0), das Tamacon von Tamagotchi
  und den Film-Harness von Challenge Craft getroffen.
- **Oberflächen mit echten Klicks testen** (Cursor setzen + `pressMouse(InputConstants.MOUSE_BUTTON_LEFT)`), nicht per
  Methodenaufruf. Im Gametest hat `pressMouse(1)` Blöcke abgebaut (Truhe zerbrochen) – Klicks deshalb über die
  Tastenbelegung auslösen: `pressKey(o -> o.keyUse)` bzw. `holdKey(o -> o.keyAttack)`.
- 26.3-Eigenheiten beim Modden: Blöcke und Items brauchen `properties.setId(key)` vor dem Bau; Item-Modelle sind
  `assets/<ns>/items/<id>.json`; Rüstungen über `assets/<ns>/equipment/<material>.json`; Spawn-Eier über
  `Item.Properties().spawnEgg(TYPE)`; Ofen-Brennstoff über `cookingFuel(...)`; kein `BlockRenderLayerMap` (die
  Render-Schicht kommt aus den Textur-Pixeln); `Identifier` statt `ResourceLocation`; Entity-Renderer mit Render-States.
- **Spielregeln sind Registry-IDs in Kleinbuchstaben** (`raft:shark_bites`, nicht `raftSharkBites`).
- **Eine unbekannte Item-ID in irgendeiner Loot-Tabelle** stoppt das Laden der ganzen Welt; ebenso **eine unbekannte
  Entity-ID in einer Biom-Datei**. Lösung: optionale Ein-Item-Tags in Loot-Tabellen, `fabric:registry_contains` für
  Rezepte, Kreaturen-Spawns per Fabric-Biom-Modifikation.
- 26.3 liest `minecraft:is_ocean`/`is_deep_ocean`/`is_beach` nicht mehr so wie früher – sie würden der Raft-Dimension
  nur Vanilla-Monumente, Ozeanruinen und Ruinenportale bringen.
- Vanilla lädt den Zustand „Sitting“ ohne `setOrderedToSit` (der Pet-Screen von Tamagotchi zeigte nach dem Laden
  nicht „Sit“);
  `minecraft:chain` heißt in 26.3 `minecraft:iron_chain` (Challenge Craft).

### Strukturen
- **Blöcke ohne `rotate()`/`mirror()`** (z. B. `BaseEntityBlock` mit FACING) drehen sich bei gedrehten Jigsaw-Starts
  nicht mit – der Leviathan-Altar zeigte in 3 von 4 Drehungen ins Leere. Behoben für Altar und Research Terminal.
- Ein Jigsaw-Start mit fester Höhe liegt **einen Block unter** `start_height` (Ground-Level-Delta) – feste Höhen deshalb
  um eins höher schreiben.
- **Teppiche und Fackeln in gefluteten Strukturen** werden weggespült (Items liegen herum) – Wolle statt Teppich.
- Große Bauten über 48 Blöcke gehen als einzelne Jigsaw-Vorlage; trockene Räume unter Wasser müssen ganz geschlossen
  sein und Luft enthalten; `ignore_waterlogging` mit selbst gesetzten `waterlogged`-Flags hält sie trocken.
- `beard_box` schnitt rechteckige Gräben in Nachbarinseln – die Piratenbucht nutzt deshalb `none` mit eigenem
  Felshügel.
- Strukturdateien mit gzip-mtime 0 schreiben, dann ergeben gleiche Builds gleiche Dateien.

### Licht, Spawns, Items
- **Dimension-Licht:** `ambient_light` 0.0 und `ambient_light_color` #0a0a0a wie die Oberwelt, sonst ist alles immer hell.
  Vanilla hellt Wasser-Nebel nach ein paar Sekunden auf (Kanal-Skalierung) – Tiefsee-Nebel ohne Rotanteil wählen.
- **Spawn-Limits:** Kreaturen-Dichte über Spawn-Kosten (Fabric `addMobCharge`), sonst füllen Korsaren, Wale oder Mantas
  die Caps; das gemeinsame Limit unter Wasser ist schnell voll (Leuchttintenfische im Graben).
- In einer immer hellen Dimension lehnt die Monster-Lichtprüfung jeden natürlichen Spawn ab (Hai in 2.0.0).
- **`/give` erzeugt zuerst ein Fake-Item** (Alter 5999). Ein Despawn-Schutz im ENTITY_LOAD-Event muss es auslassen, sonst
  schwebt ein Geister-Stern bzw. Geister-Sigil für immer am Boden.
- Was der Client steuert, muss auf dem Client passieren: Der Paddel-Schub kam nur beim Server an, Boote steuert aber
  der Client.

### Testen und Filmen im Container
- **Speicherleck der Fabric-Gametest-API 6.0.11:** `takeScreenshot` gibt das `NativeImage` nie frei (8 MB pro Bild bei
  1080×1920); nach ~600 Bildern beendete der OOM-Killer den Client. Behoben mit `mixin/ScreenshotLeakMixin`;
  trotzdem in Batches zu 5–7 Shots filmen.
- Der integrierte Server tickt in Echtzeit weiter, während ein Bild 0,5–2 s braucht – Öfen, Wachstum, Treibgut und
  Portale laufen pro Filmsekunde 3–5-mal schneller. Sichtbare Abläufe erst im Shot starten.
- Koordinaten nie als `"%d.5"` formatieren (bei negativen Werten einen halben Block daneben), sondern `%.1f` mit `+0.5`.
- `tp … facing <Ziel>` setzt das Ziel genau hinter die Figur – Kamera seitlich versetzen. Luftaufnahmen: Spieler auf
  einen Barriere-Block stellen (Fliegen hielt nicht).
- Shader auf llvmpipe: 5–7 s pro Bild, Client braucht 10–13 GB; das End mit Shadern hing; mehr als 6 GB Heap führte
  einmal zum SIGKILL.
- Der Testrechner ist langsam (neues Gebiet 3–5 min bei Sichtweite 8): `rd 5`, Läufe bündeln; höchstens 2 JVMs
  gleichzeitig, nie `pkill -f` mit einem Muster aus dem eigenen Befehl.
- **Testclient auf dem Server-Pack** (`-Pserver=HOST:PORT`, Server im Offline-Modus): WorldWeaver weist einen
  Dev-Client ab („blocks and items do not match“, 1599 statt 1580). 19 Debug-Items von BetterEnd/BetterNether hängen an
  der Bedingung `wover:dev_environment` und sind im Dev-Start an. `mixin/NoDebugItemsMixin` schaltet sie ab wie in
  einem echten Client.
- Nach dem Schließen eines Inventar-Screens fängt der erste Rechtsklick nur die Maus, erst der zweite öffnet einen
  Block (Werkbank). Tests klicken deshalb bis zu dreimal.
- **Rezepte, die erst freigeschaltet werden müssen, gehen im Pack nicht:** NERB `DISABLED` schaltet nie ein Rezept
  frei. Betroffen waren die Knochenstäbe von The Graveyard (Lösung: `recipeWhitelist` in `config/nerb-server.json5`)
  und jede Welt mit `/gamerule limited_crafting true`. Bei neuen Mods mit „Rezept freischalten“-Mechanik daran denken.
- Inhalte, die in einer neuen Einzelspielerwelt sofort gelten müssen (Rezepte, Tags), gehören in einen Mod, nicht ins
  Pack-Datenpaket `wover-packs/dreamcraft-fixes`. Das wird erst geladen, wenn eine Welt von der Platte kommt.
- `dcrun.sh` nie ändern, während ein Lauf es benutzt: `dash` liest das Skript beim Start, eine Änderung mittendrin
  bringt Syntaxfehler.
- **Release-Check und Upload:** Der Server-Pack braucht Java 25. Das `JAVA_HOME` des Containers zeigt auf Java 21; im
  ersten V1.6.11-Lauf kam deshalb `UnsupportedClassVersionError`. Der Probelauf von `weekly_upload.py` nimmt für
  schon hochgeladene Mods die echten Datei-IDs. Darum die Mods zuerst hochladen: Dann sind die geprüften Zips genau
  die, die hochgehen. Bei V1.6.11 wurde das Eintrag für Eintrag verglichen.

### Mods im Pack
- Mods, die im preLaunch Chat-Klassen laden, zerstören die Mixins anderer Mods (FrozenLib, ModernFix-mVUS, SpectreLib).
- Iceberg bringt eine alte NightConfig mit, die jede Fuzs-Config zum Absturz bringt.
- Mods, die Rezept-JSON global umschreiben (`item`→`id`), zerstören die Daten anderer Mods.
- FancyMenu: Beim Neuvergeben von IDs muss dieselbe UUID immer dieselbe neue ID bekommen, sonst verlieren Knöpfe ihre
  Aktion; der Vanilla-Ladebalken ignoriert Farben.
- CurseForge ersetzt Leerzeichen in Dateinamen durch Bindestriche; der Anzeigename behält sie.
- **End-Chunks luden nicht mehr (29.11.2026, V1.6.5):** Smooth Chunk Save speichert mit `disableProtoSave` (Standard
  `true`) halb fertige Chunks nicht. Solche Chunks werden später neben fertigen Chunks noch einmal erzeugt. Minecraft
  26.3 verwirft dabei jeden Schreibzugriff in den fertigen Nachbarn ohne Meldung (`ImposterProtoChunk` mit
  `allowWrites = false`, auch für Chunks, die von der Platte geladen wurden). Vanilla-Features werden dann nur am
  Chunk-Rand abgeschnitten. BetterEnds `EndTreeHelper.pruneUnsupportedFur` wiederholt seinen Durchlauf aber, bis nichts
  mehr entfernt wird, und hält jeden Versuch für erfolgreich: Endlosschleife im Worldgen-Thread, die Chunks drumherum
  laden nie, der Server lässt sich nicht stoppen. Gefunden per `jstack` beim Stillstand (Worker-Main mit stetig
  steigender CPU in `LucerniaFeature.place`).
  - **Fix:** `config/smoothchunk.json` mit `disableProtoSave` = false, dazu ein Compat-Mixin in Beach Craft 3.4.7.
    Das Mixin wirkt nur, wenn BetterEnd installiert ist, und zählt eine Entfernung nur, wenn der Block wirklich weg
    ist.
  - **Lehre:** Bei „Chunks laden nicht“ zuerst Thread-Dumps ziehen, nicht die Fehlermeldungen im Log jagen. Die
    „unsafe terrain read“-Meldungen von `betterend:surface_vent` waren ein harmloser zweiter Fehler.
- **Market von Farming for Blockheads leer (4.12.2026, V1.6.6, Issue #121):** Not Enough Recipe Book (NERB) baut außer im
  Modus `DISCOVERED` keine Rezept-Anzeigen (`RecipeManager.finalizeRecipeLoading` bekommt statt `unpackRecipeInfo` eine
  leere Liste). Seit 26.x schicken Mods ihre Rezeptlisten oft als solche Anzeigen (`listDisplaysForRecipe`), der Market
  von Farming for Blockheads ebenso. Er blieb deshalb leer. Fix in Beach Craft 3.4.9 (Compat-Mixin, nur mit beiden Mods):
  bei leerer Anzeigeliste die Anzeigen der Market-Rezepte allein bauen.
  - **Lehre:** Optimierungs-Mods, die „unnötige“ Vanilla-Daten weglassen, brechen still andere Mods, die genau diese
    Daten nutzen. Bei „GUI zeigt nichts“ zuerst prüfen, ob die Daten auf dem Server ankommen (Test-Szene mit Log der
    Zahlen auf Server und Client), dann nach Mixins auf die beteiligten Vanilla-Methoden suchen.
- **Datenpaket des Packs fehlt in neuen Einzelspieler-Welten (11.12.2026, V1.6.8):** WorldWeaver fügt die Pakete aus
  `wover-packs/` nur in `ServerPacksSource.createPackRepository(Path, DirectoryValidator)` hinzu. Das passiert beim
  Serverstart und wenn eine Welt von der Platte geladen wird. Beim Erstellen einer Welt (`CreateWorldScreen`) nutzt
  Minecraft ein anderes Repository. Die erste Sitzung läuft dann ohne `wover/dreamcraft-fixes`, die `level.dat` kennt
  das Paket nicht. Die Fell- und Zahn-Rezepte waren deshalb im Client-Test nicht da, obwohl das Log „Found new data
  pack … loading it automatically“ meldete.
  - **Fix:** Die Rezepte liegen in Beach Craft 3.4.11, mit Ladebedingung auf Naturalist.
  - **Lehre:** Was sofort wirken muss, gehört in einen Mod. Ein Datenpaket des Packs nur für Server oder Korrekturen
    nutzen, die in der ersten Sitzung fehlen dürfen.
- **Rezepte in 26.3 laden wie Registry-Einträge:** Ein einziges Rezept, das sich nicht lesen lässt, bricht das Laden der
  Welt oder den Serverstart ab („Errors in element … Failed to parse …“). Jede neue Rezept-JSON vor dem Release im
  Spiel laden (dctest `-Precipes=a,b`). Die Ladebedingung von Fabric heißt `"fabric:load_conditions"`.
- **Tasten im Client-Test und doppelt belegte Tasten (15.12.2026, Spell Engine):** `TestInput.pressKey` drückt und lässt
  im selben Tick los. Vanilla zählt den Klick (`consumeClick`), Mods, die im Tick `isDown()` prüfen (Spell Engine), sehen
  ihn nie. Deshalb Tasten wie ein Spieler 3–4 Ticks halten (`holdKeyFor`). Eine Modifikator-Taste kann im Pack mehrere
  Besitzer haben: Linke Alt öffnet das Radialmenü von Effortless Building, und dieser Screen lässt alle Tasten los. Darum
  griff „Bypass Spell Hotbar“ nicht.
  - **Lehre:** Vor einem Tipp an Spieler die Belegung der Taste im Pack loggen (alle `KeyMapping`s mit derselben Taste),
    und Quest-Texte zu Mod-Mechaniken gegen die aktuelle Mod-Version prüfen. Das Zauberbuch in der Nebenhand stammte
    aus älteren Versionen von Spell Engine.

### Community-Server bei Bisect (Update auf V1.6.12, 17.12.2026)

- **Auf `is_installing` warten, nicht auf `status`:** Bisects Modpack-Install (`minecraft/jars/3770/install` mit
  `{"type": "update"}`) läuft im Hintergrund, etwa 30 s. In der Zeit antwortet die Dateiliste mit 409.
  `attributes.status` bleibt dabei `None`.
- **Fertig heißt dreierlei:** `is_installing` ist falsch, die Start-Jar aus `SERVER_JARFILE` (`CF_Dreamcraft263_<Version>.jar`)
  ist da, und der Mods-Ordner ändert sich eine Minute lang nicht. Die Start-Jar nie verschieben.
- **Jar-Namen URL-dekodiert vergleichen:** Bisect hat schon `+` als `%2b` und Leerzeichen als `%20` geschrieben.
- **Der Install überschreibt Configs:** Danach alles, was nur auf dem Server gilt, neu schreiben:
  - `server.properties` aus einem Schnappschuss;
  - Chunk Loaders 100 / 4320;
  - Sprachchat-Port 25566;
  - OPAC-Server-Claims;
  - ServerCore.
- **Ein Start zählt nur mit neuem `latest.log`:** Der alte Log enthält noch das letzte „Done“.
- **Nach einem Fehler nie offline lassen:** Das Werkzeug startet den Server auch dann, wenn die Angleichung scheitert.
- Alles das macht `tools/community-server/server_update.py`.

### Großes Update V1.7.0 (17./18.12.2026)

- **CurseForge nimmt per Upload nur Dateien bis 500 MiB an.** Darüber bricht der Upload nach Sekunden mit
  „Connection reset“ ab, ohne Fehlermeldung. Gemessen mit unvollständigen Anfragen (Metadaten und 1 MiB senden, dann
  die Antwort lesen; so entsteht keine Datei): „413 Payload Too Large“ ab 505,4 MiB, angenommen bis 500,0 MiB.
  - **Lehre:** Die Größe des Server-Packs vor dem Upload prüfen. `tools/slim_server.py` (läuft im Bau) lässt die Mods
    weg, die nur auf dem Client wirken, und stoppt über 499 MiB. Der Release-Check muss danach auf genau diesem Zip
    laufen, mit Beitritt des vollen Clients.
- **Globale Datenpakete von WorldWeaver (`wover-packs/`) greifen im Einzelspieler erst ab der zweiten Sitzung einer
  neuen Welt.** WorldWeaver findet das Paket erst, wenn die Weltgen-Registries schon geladen sind. Auf einem Server
  gilt es sofort. Ein eigener Struktur-Tag dort taugt deshalb nicht für eine Quest.
- **Struktur-Dichte messen statt schätzen:** gleicher Seed, Chunky über eine feste Fläche, Structure Starts aus den
  Region-Dateien zählen (`count_structures.py`). Erst dann mit Structurify Abstände ändern.
- **Mod-Updates nie ohne Registry-Vergleich:** Stoneworks 26.3.5 hätte 16 Blöcke aus bestehenden Welten gelöscht.
- **Quests folgen den echten Rezepten im Jar**, nicht der Erinnerung. Bei Energized Power braucht die Metallpresse
  Stahl aus dem Legierungsofen, und der Energizer kommt nach dem Advanced Machine Frame.
- **Neue Quests an alten Quests:** `hide_dependency_lines`, sonst ziehen sich lange Linien quer durch das Kapitel.
- **Update-Werkzeug:** Kann der Server nicht sagen, wie viele Spieler online sind, gilt das als „vielleicht jemand
  da“. Dann läuft der Countdown im Chat.
- **Ein neuer Mod kann alte Entity-Daten umdeuten.** More Axolotl Variants machte alle alten Axolotl rosa. Der
  Release-Check verglich nur Blöcke, Items und ERROR-Zeilen; der Fehler stand als WARN („Failed to decode value '3'
  from field 'Variant'“) im Log. **Lehre:** Nach jedem Update die WARN-Zeilen „Serialization errors“ der Welt-Ladung
  lesen und Mods, die Vanilla-Tiere ändern, mit alten Tieren testen (`/summon` mit dem alten Feld nimmt denselben
  Ladeweg wie ein gespeicherter Chunk). Der Release-Check prüft Axolotl jetzt fest.
- **Bisects Modpack-Update ersetzt `mods/` und `config/`.** Configs, die nur auf dem Community-Server gelten und nicht
  im Pack sind, verschwinden; die Mods schreiben beim Start ihre Standardwerte. Deshalb die Einstellungen nach dem
  Start erneut setzen (`server_update.py`).
- **Ein künstlicher Testaufbau kann Reparatur-Logik von Mods auslösen.** Der Kanarienvogel setzte alle Decocraft-
  Möbel ohne ihre Füllblöcke dicht nebeneinander; Decocrafts Fußabdruck-Reparatur beim Chunk-Laden baute daraus eine
  Endlosschleife. Der Fund war trotzdem echt: Dieselbe Schleife entsteht im Spiel mit Spülen auf Spülen oder ohne
  Arbeitsplatte. **Lehre:** Einen Absturz im Testaufbau nicht als Testfehler abtun, sondern mit realistischen
  Anordnungen nachstellen (`deco_test.py`), bevor man entscheidet.
- **Die Vergleichswelt einer Version wird erst beim nächsten Release-Check geladen.** Ein Fehler darin fällt also eine
  Version später auf. Ein Neuaufbau nur des Server-Teils (`--only static,server` mit dem `regdump.json` des Volllaufs)
  ersetzt den Kanarienvogel in etwa 12 Minuten.

