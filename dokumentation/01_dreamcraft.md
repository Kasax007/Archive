# 01 – Das Modpack Dreamcraft 26.3

**Dreamcraft [FABRIC]** ist dein Modpack auf CurseForge (Projekt **545167**, Slug `dreamcraft-new`). In diesem Projekt
wurde es von Minecraft 1.20.1 auf **Minecraft 26.3** gebracht, mit eigenem Quest-System, eigenem Ozean-Mod und neuem
Menü. Die Quelle liegt im Repo `Kasax007/Modpack-Development`, Branch **`26.3`** (alles gepusht, letzter Commit
`1a8ad17`).

## 1. Überblick

| Eckdaten | |
| --- | --- |
| Minecraft / Loader / Java | 26.3, Fabric Loader 0.20.1, Java 25 |
| Mods | 250 CurseForge-Mods (inkl. Tamagotchi seit V1.3) plus deine Mods **Quest Icons** und **Beach Craft** |
| Quests | 14 Kapitel, **328 Quests** (V1.3); bis V1.2.1 waren es 13 Kapitel und 164 Quests |
| Endgame | der **Dream Star** (Quest Icons 1.1.0) |
| Menü | FancyMenu mit 8 zufälligen Hintergründen, Drippy-Ladebildschirm mit lila Balken |
| Shader | Iris mit BSL und Complementary Reimagined, standardmäßig **aus** |
| Server | Server-Pack mit Startskripten für Linux, macOS und Windows |
| Aktuell veröffentlicht | **V1.4** (Datei 9475197, Server-Pack 9475219, hochgeladen am 6.11.2026) |
| Davor | V1.2.1 (Datei 9415062, Server-Pack 9415063) |

### Was im Repo liegt
| Pfad | Inhalt |
| --- | --- |
| `modlist-26.3.md` | alle Mods mit CurseForge-Datei und Seite (Client / beide) |
| `pack/mods.json` | Projekt- und Datei-ID jeder Mod (Quelle der `manifest.json`) |
| `pack/overrides/` | alles außer den Mods: Configs, Hauptmenü und Ladebildschirm, das Quest-Buch |
| `pack/removed.md` | Mods aus 1.20.1 V4, die auf 26.3 fehlen, mit Grund |
| `pack/client_only.json` | Mods, die nicht in den Server-Pack kommen (`drippyloadingscreen`) |
| `tools/pack.py`, `selection.py`, `cfscan.py`, `cfslug.py`, `cfname.py` | Mods auswählen, 26.3-Dateien finden und laden, Abhängigkeiten prüfen |
| `tools/mkpack.py` | baut Client-Zip und Server-Pack |
| `tools/dc_quests.py` + `dc_quests_raft.py` + `dc_quests_pets.py`, `qlib.py` | die Quest-Story als Generator |
| `tools/qcheck.py`, `qjars.py` | prüfen jede ID der Quests gegen das laufende Pack |
| `tools/menu_gen.py` | FancyMenu-Layouts (8 Titelbildschirme, Drippy-Overlay) und Menü-Bilder |
| `tools/gen_models.py` | Hilfsskript aus der Beach-Craft-2.0-Arbeit (schreibt Modelle ins Raft-Repo) |
| `tools/srv.sh`, `srv_bisect.py`, `srv_sync.py` | Test-Server, Fehlersuche per Halbierung der Modliste |
| `tools/dctest/` | Client-Test und Film-Harness (Szenen boot, smoke, quests, film) |
| `tools/prodtest/` | Test der echten CurseForge-Installation |
| `docs/curseforge/` | Beschreibung (`description.html`), Changelogs, Bilder (`make_images.py`) |

---

## 2. Der Port von 1.20.1 V4 auf 26.3

**Ausgangslage:** Die neueste Version war **Dreamcraft 1.20.1 V4** (CurseForge-Datei 5042444, 262 Mods). Auftrag vom
2.11.2026: Pack und Server-Pack auf 26.3, ohne Rückfragen (`dreamcraft/PLAN.md` im Archiv).

**Vorgehen:**
1. **Alle 262 Mods geprüft**, ob es eine 26.3-Fabric-Datei gibt (über die cfwidget-API; Werkzeuge `cfscan.py`,
   `cfslug.py`, `cfname.py`).
2. **Ersatz gesucht** für Kategorien, die sonst fehlen würden: Bauen, Abenteuer, Magie, Technik, Lager, Essen.
   Die Auswahl steht als Projekt-ID → Kategorie in `tools/selection.py`.
3. **Laden und Abhängigkeiten prüfen** mit `tools/pack.py fetch|deps`: Es nimmt je Projekt die neueste
   Release-Datei für 26.3 + Fabric, liest `fabric.mod.json` und ergänzt fehlende Abhängigkeiten (in `selection.py`
   als „dependencies found by the resolver“ markiert).
4. **Fehlersuche im Pack:** Mods, die das Spiel oder den Server auf 26.3 kaputt machten, flogen raus (Abschnitt 4).
5. **Drei Lücken mit eigenem Code geschlossen:** FTB Quests gibt es für 26.3 Fabric nicht → Quest-System in
   **Quest Icons** ([02_quest_icons.md](02_quest_icons.md)). Custom Portal API gibt es nicht → eigenes Portal in
   **Beach Craft** ([03_beach_craft.md](03_beach_craft.md)). Das Menü wurde mit FancyMenu neu gebaut.

**Ergebnis (V1):** 250 CurseForge-Mods. Neu gegenüber 1.20.1 kamen laut V1-Changelog u. a. die **RPG Series**
(Wizards, Paladins & Priests, Archers, Rogues & Warriors, Jewelry, Relics, Arsenal, Armory), **Tech Reborn**,
**Quarry Reborn**, **Mutant Monsters**, **Woodwalkers**, **Tectonic**, **Towns and Towers**, **Dungeons and Taverns**,
**ATi Structures**, Moog's Strukturen, **Farmer's Delight** mit Add-ons, **Cooking for Blockheads**, alle **Macaw's**-Mods,
**Rechiseled** und **Dawn of Time** dazu. Wie viele der 262 V4-Mods genau übernommen wurden, ist nirgends als Zahl
festgehalten (unklar).

**Mod-Anzahl je Version** (aus `pack/mods.json` in Git):

| Version | CurseForge-Mods | dazu |
| --- | --- | --- |
| V1, V1.1 | 250 (mit Just Enough Resources) | Quest Icons, Beach Craft |
| V1.2, V1.2.1 | 249 (JER entfernt) | Quest Icons, Beach Craft (Client-Manifest V1.2.1: 251 Dateien) |
| V1.3 | 250 (Tamagotchi neu) | Quest Icons, Beach Craft |

---

## 3. Alle Mods nach Kategorie

Erzeugt mit einem Skript aus `pack/mods.json` (Stand V1.3, 250 Einträge). Die deutschen Kurzbeschreibungen fassen die
CurseForge-Zusammenfassungen zusammen; bei Bibliotheken steht dabei, welche Mods des Packs sie brauchen (aus den
`fabric.mod.json`-Abhängigkeiten). Die Kategorien folgen `tools/selection.py`, für die Lesbarkeit feiner aufgeteilt.
„Seite“: *Client* = nur im Client-Pack, *beide* = auch im Server-Pack, *Server* = nur Server.

**Deine eigenen Mods** (Quest Icons und Beach Craft stehen nicht in `mods.json`, `mkpack.py` fügt sie mit der
angegebenen Datei-ID hinzu):

| Mod | Was sie macht | Stand im Pack |
| --- | --- | --- |
| [Quest Icons](https://www.curseforge.com/minecraft/mc-mods/quest-icons) | Quest-Buch (Taste J), Loot Crates, Icons, Dream Star | V1.2.1: 1.0.2 · V1.3: 1.1.0 |
| [Beach Craft (Raft)](https://www.curseforge.com/minecraft/mc-mods/beach-craft) | Die Raft-Dimension „Endless Sea“: Floß-Überleben, Story, Boss | V1.2.1: 2.0.1 · V1.3: 3.0.0 |
| [Tamagotchi](https://www.curseforge.com/minecraft/mc-mods/tamagotchi) | Zehn seltene Haustiere | ab V1.3: 1.2.0 (Datei 9431312, siehe [04](04_tamagotchi.md)) |

#### Welt, Gelände und Biome (6)

| Mod | Was sie macht | Seite |
| --- | --- | --- |
| [Accelerated Decay](https://www.curseforge.com/minecraft/mc-mods/accelerated-decay) | Blätter zerfallen schneller, wenn der Baum gefällt ist | beide |
| [BetterEnd](https://www.curseforge.com/minecraft/mc-mods/betterend) | Überarbeitetes End: Biome, Mobs, Blöcke, eigene Metalle und ewige Portale | beide |
| [BetterNether](https://www.curseforge.com/minecraft/mc-mods/betternether) | Überarbeiteter Nether: Pflanzen, Biome, Strukturen wie die Nether-Städte, Mobs wie die Naga | beide |
| [Tectonic](https://www.curseforge.com/minecraft/mc-mods/tectonic) | Neue Geländeformen: höhere Berge, tiefe Täler, Canyons und Klippen | beide |
| [Terralith](https://www.curseforge.com/minecraft/mc-mods/terralith) | Fast 100 neue Biome und Höhlen in der Oberwelt | beide |
| [This Rocks!](https://www.curseforge.com/minecraft/mc-mods/this-rocks) | Kleine Steine, Stöcke, Zapfen, Muscheln und Seesterne liegen natürlich am Boden | beide |

#### Strukturen und Erkundung (20)

| Mod | Was sie macht | Seite |
| --- | --- | --- |
| [ATi Structures](https://www.curseforge.com/minecraft/mc-mods/ati-structures) | Viele Strukturen in der Oberwelt, z. B. Burgen und Burgruinen | beide |
| [Better Archeology](https://www.curseforge.com/minecraft/mc-mods/better-archeology) | Artefakte und Fossilien in neuen Strukturen ausgraben | beide |
| [Dungeons and Taverns](https://www.curseforge.com/minecraft/mc-mods/dungeon-and-taverns) | Strukturen im Vanilla-Stil, z. B. Tavernen | beide |
| [Explorations](https://www.curseforge.com/minecraft/mc-mods/explorations) | Weitere Strukturen im Vanilla-Stil | beide |
| [Formations (Structure Library)](https://www.curseforge.com/minecraft/mc-mods/formations) | Hilfsfunktionen für Struktur-Datapacks (Strukturbibliothek) | beide |
| [Hang Glider](https://www.curseforge.com/minecraft/mc-mods/hang-glider) | Hängegleiter, um durch die Luft zu segeln | beide |
| [Lootr (Fabric)](https://www.curseforge.com/minecraft/mc-mods/lootr-fabric) | Beute-Truhen gibt es pro Spieler: niemand geht leer aus | beide |
| [Lost Relics](https://www.curseforge.com/minecraft/mc-mods/lost-relics) | Einzigartige, mächtige Artefakte in alten Strukturen | beide |
| [MES - Moog's End Structures](https://www.curseforge.com/minecraft/mc-mods/moogs-end-structures) | Moog's End Structures: Strukturen für das End | beide |
| [MMV - Moog's Missing Villages](https://www.curseforge.com/minecraft/mc-mods/mmv-moogs-missing-villages) | Moog's Missing Villages: die fehlenden Dschungel- und Sumpfdörfer | beide |
| [MNS - Moog's Nether Structures](https://www.curseforge.com/minecraft/mc-mods/mns-moogs-nether-structures) | Moog's Nether Structures: Strukturen mit Beute und Gegnern im Nether | beide |
| [MSS - Moog's Soaring Structures](https://www.curseforge.com/minecraft/mc-mods/mss-moogs-soaring-structures) | Moog's Soaring Structures: schwebende Inseln mit Beute, Mobs und Dungeons (z. B. Himmelsburgen) | beide |
| [MVS - Moog's Voyager Structures](https://www.curseforge.com/minecraft/mc-mods/moogs-voyager-structures) | Moog's Voyager Structures: über 160 Strukturen in der Oberwelt | beide |
| [Repurposed Structures (Fabric)](https://www.curseforge.com/minecraft/mc-mods/repurposed-structures-fabric) | Viele neue Varianten der Vanilla-Strukturen (Pyramiden, Hexenhütten, Minen, Anwesen …) | beide |
| [Structory](https://www.curseforge.com/minecraft/mc-mods/structory) | Atmosphärische Strukturen | beide |
| [Structory: Towers](https://www.curseforge.com/minecraft/mc-mods/structory-towers) | Türme passend zu ihrem Biom | beide |
| [Structure Essentials](https://www.curseforge.com/minecraft/mc-mods/structure-essentials-forge-fabric) | Struktur-Helfer: schnelleres Orten, Abstände, Befehl für nahe Strukturen, keine Überlappung | beide |
| [Structurify - Structure Control](https://www.curseforge.com/minecraft/mc-mods/structurify) | Struktur-Einstellungen ohne Datapack: Abstände, Überlappung, flaches Gelände, Größe, Biome | beide |
| [The Graveyard (Fabric/Neoforge)](https://www.curseforge.com/minecraft/mc-mods/the-graveyard-fabric) | Friedhof-Strukturen, Mobs (z. B. der Lich) und Blöcke | beide |
| [Towns and Towers](https://www.curseforge.com/minecraft/mc-mods/towns-and-towers) | Neue Dörfer, Plünderer-Außenposten und sogar Schiffe | beide |

#### Kreaturen und Bosse (9)

| Mod | Was sie macht | Seite |
| --- | --- | --- |
| [Ecologics](https://www.curseforge.com/minecraft/mc-mods/ecologics) | Kleine Biom-Updates mit neuen Tieren (z. B. Pinguine) und Blöcken | beide |
| [Friends&Foes (Fabric)](https://www.curseforge.com/minecraft/mc-mods/friends-and-foes) | Mobs aus den Mob-Votes: Copper Golem, Crab, Glare, Moobloom, Iceologer, Rascal, Tuff Golem, Wildfire, Illusioner, Zombiepferd | beide |
| [Lovely Snails](https://www.curseforge.com/minecraft/mc-mods/lovely-snails) | Niedliche Schnecken | beide |
| [More Villagers [Fabric]](https://www.curseforge.com/minecraft/mc-mods/more-villagers-fabric) | Neue Dorfbewohner-Berufe mit eigenen Handelsangeboten und Arbeitsblöcken | beide |
| [Mutant Monsters](https://www.curseforge.com/minecraft/mc-mods/mutant-monsters) | Mutierte Monster als starke Gegner: Mutant Zombie, Creeper, Skeleton, Enderman und mehr | beide |
| [Naturalist](https://www.curseforge.com/minecraft/mc-mods/naturalist) | 47 Tierarten mit eigenem Verhalten und Drops (z. B. Bären, Giraffen, Elefanten, Schmetterlinge) | beide |
| [Respawnable Pets](https://www.curseforge.com/minecraft/mc-mods/respawnable-pets) | Haustiere kehren nach dem Tod zurück, wenn du schläfst (mit dem Etheric Gem) | beide |
| [Variants&Ventures](https://www.curseforge.com/minecraft/mc-mods/variants-and-ventures) | Neue Varianten bekannter Mobs (z. B. der Gelid) | beide |
| [Woodwalkers](https://www.curseforge.com/minecraft/mc-mods/woodwalkers) | Verwandle dich selbst in einen Mob | beide |

#### Ausrüstung und Fortschritt (3)

| Mod | Was sie macht | Seite |
| --- | --- | --- |
| [Additional Additions for Fabric: Vanilla+ QoL, Sniffers, Music, Food](https://www.curseforge.com/minecraft/mc-mods/additional-additions) | Vanilla+-Ergänzungen: Sniffer, Musik-Discs, Verzaubern, Landwirtschaft, Essen, Redstone und mehr | beide |
| [Advanced Netherite (Fabric)](https://www.curseforge.com/minecraft/mc-mods/advanced-netherite-fabric) | Weitere Netherit-Stufen über normalem Netherit | beide |
| [Mythic Upgrades](https://www.curseforge.com/minecraft/mc-mods/mythic-upgrades) | Kristalle und Edelsteine in neuen Höhlen; wertet Netherit-Ausrüstung auf (Ametrine aus dem End) | beide |

#### Magie, Klassen und Kampf (14)

| Mod | Was sie macht | Seite |
| --- | --- | --- |
| [Archers (RPG Series)](https://www.curseforge.com/minecraft/mc-mods/archers) | Klasse Bogenschütze: Bögen, Armbrüste und Fähigkeiten | beide |
| [Armory (RPG Series)](https://www.curseforge.com/minecraft/mc-mods/armory-rpg-series) | Epische Rüstungssets mit eigenem Aussehen und Set-Boni | beide |
| [Arsenal (RPG Series)](https://www.curseforge.com/minecraft/mc-mods/arsenal-rpg-series) | Legendäre Waffen, die man erbeutet statt herstellt | beide |
| [Better Combat [Fabric & Forge]](https://www.curseforge.com/minecraft/mc-mods/better-combat-by-daedelus) | Nahkampf wie in Minecraft Dungeons: jede Waffe schwingt anders | beide |
| [Combat Roll [Fabric & Forge]](https://www.curseforge.com/minecraft/mc-mods/combat-roll) | Ausweichrolle im Kampf (Taste R) mit Attributen und Verzauberungen | beide |
| [Easy Magic](https://www.curseforge.com/minecraft/mc-mods/easy-magic) | Verzauberungstisch behält die Items und lässt neu würfeln | beide |
| [Enchanting Infuser](https://www.curseforge.com/minecraft/mc-mods/enchanting-infuser) | Neuer Verzauberungstisch: Verzauberungen gezielt zu fairen Preisen wählen | beide |
| [Grind enchantments](https://www.curseforge.com/minecraft/mc-mods/grind-enchantments) | Mit dem Schleifstein Verzauberungen abnehmen und übertragen | beide |
| [Jewelry (RPG Series)](https://www.curseforge.com/minecraft/mc-mods/jewelry) | Edelsteine tief unten finden und zu starkem Schmuck verarbeiten | beide |
| [Paladins & Priests (RPG Series)](https://www.curseforge.com/minecraft/mc-mods/paladins-and-priests) | Klassen Paladin und Priester: Freunde schützen und heilen (Netherite Holy Staff) | beide |
| [Relics (RPG Series)](https://www.curseforge.com/minecraft/mc-mods/relics-rpg) | Mächtige Relikte (Trinkets) mit besonderen Fähigkeiten | beide |
| [Rogues & Warriors (RPG Series)](https://www.curseforge.com/minecraft/mc-mods/rogues-and-warriors) | Klassen Schurke und Krieger: leise Klingen und wuchtige Schläge | beide |
| [Runes](https://www.curseforge.com/minecraft/mc-mods/rune-crafting) | Runen herstellen – die Munition für Zauber | beide |
| [Wizards (RPG Series)](https://www.curseforge.com/minecraft/mc-mods/wizards) | Klasse Magier: Arkan-, Feuer- und Frostmagie mit Stäben (Netherit-Stab = Dream-Star-Zutat) | beide |

#### Technik, Maschinen und Lager (16)

| Mod | Was sie macht | Seite |
| --- | --- | --- |
| [Additional Enchanted Miner](https://www.curseforge.com/minecraft/mc-mods/additional-enchanted-miner) | Verzauberbare Abbau-Maschinen, u. a. der Steinbruch „Quarry Plus“ | beide |
| [Chunk Loaders](https://www.curseforge.com/minecraft/mc-mods/chunk-loaders) | Chunk-Lader in mehreren Stufen halten Chunks geladen | beide |
| [Copper Hopper](https://www.curseforge.com/minecraft/mc-mods/copper-hopper) | Kupfer-Trichter als einfacher Item-Filter | beide |
| [Dark Utilities](https://www.curseforge.com/minecraft/mc-mods/dark-utilities) | Vielseitiger Inhalts-Mod mit „ein bisschen von allem“ | beide |
| [Item Collectors](https://www.curseforge.com/minecraft/mc-mods/item-collectors) | Sammler, die Items in einem Umkreis aufsammeln | beide |
| [JustHammers](https://www.curseforge.com/minecraft/mc-mods/justhammers) | Hämmer, die 3×3 bis 5×5×5 Blöcke auf einmal abbauen | beide |
| [Moving Elevators](https://www.curseforge.com/minecraft/mc-mods/moving-elevators) | Echte, fahrende Aufzüge | beide |
| [Quarry Reborn](https://www.curseforge.com/minecraft/mc-mods/quarry-reborn) | Steinbruch (Quarry) als Erweiterung für Tech Reborn | beide |
| [Reborn Core](https://www.curseforge.com/minecraft/mc-mods/reborncore) | Kern-Bibliothek von Tech Reborn | beide |
| [Simple Magnets](https://www.curseforge.com/minecraft/mc-mods/simple-magnets) | Magnete, die Items um den Spieler einsammeln | beide |
| [Storage Drawers](https://www.curseforge.com/minecraft/mc-mods/storage-drawers) | Schubladen-Lager für die Werkstatt | beide |
| [Tech Reborn](https://www.curseforge.com/minecraft/mc-mods/techreborn) | Großer Technik-Mod: Maschinen, Strom, Werkzeuge – bis zum Lapotronic Energy Orb | beide |
| [Tesseract](https://www.curseforge.com/minecraft/mc-mods/tesseract) | Items, Flüssigkeiten und Energie drahtlos übertragen | beide |
| [Tom's Simple Storage Mod (Fabric)](https://www.curseforge.com/minecraft/mc-mods/toms-storage-fabric) | Einfaches Lagersystem im Vanilla-Stil mit Terminal und Crafting-Terminal | beide |
| [Traveler's Backpack [Fabric]](https://www.curseforge.com/minecraft/mc-mods/travelers-backpack-fabric) | Aufrüstbare Rucksäcke mit zwei Tanks und Upgrades (Taste B öffnet) | beide |
| [Wireless Chargers](https://www.curseforge.com/minecraft/mc-mods/wireless-chargers) | Ladegeräte, die Blöcke und Spieler in der Nähe kabellos laden | beide |

#### Essen und Landwirtschaft (8)

| Mod | Was sie macht | Seite |
| --- | --- | --- |
| [Cooking for Blockheads](https://www.curseforge.com/minecraft/mc-mods/cooking-for-blockheads) | Mehrblock-Küche, die zeigt, was du mit deinen Zutaten kochen kannst | beide |
| [Farmer's Delight Refabricated](https://www.curseforge.com/minecraft/mc-mods/farmers-delight-refabricated) | Kochen und Landwirtschaft: Kochtopf, Schneidebrett, neue Pflanzen und Gerichte | beide |
| [Farming for Blockheads](https://www.curseforge.com/minecraft/mc-mods/farming-for-blockheads) | Markt, Sprinkler und weitere Farm-Helfer | beide |
| [More Delight (Fabric)](https://www.curseforge.com/minecraft/mc-mods/more-delight-fabric) | Add-on für Farmer's Delight: mehr Gerichte, Messer und Zutaten | beide |
| [RightClickHarvest](https://www.curseforge.com/minecraft/mc-mods/rightclickharvest) | Pflanzen per Rechtsklick ernten | beide |
| [Rustic Delight](https://www.curseforge.com/minecraft/mc-mods/rustic-delight) | Add-on für Farmer's Delight: Pfannkuchen, Baumwolle, Kaffee, Paprika, Frittiertes und mehr | beide |
| [Storage Delight (Fabric)](https://www.curseforge.com/minecraft/mc-mods/storage-delight-fabric) | Küchenmöbel für Farmer's Delight im Vanilla-Stil | beide |
| [Ube's Delight](https://www.curseforge.com/minecraft/mc-mods/ubes-delight) | Add-on für Farmer's Delight mit philippinisch inspirierten Pflanzen und Gerichten | beide |

#### Bauen und Dekoration (25)

| Mod | Was sie macht | Seite |
| --- | --- | --- |
| [Additional Lanterns](https://www.curseforge.com/minecraft/mc-mods/additional-lanterns) | Viele neue Laternen in verschiedenen Farben und Materialien | beide |
| [Armor Statues](https://www.curseforge.com/minecraft/mc-mods/armor-statues) | Rüstungsständer frei einstellen (Posen, Arme und mehr) | beide |
| [Beautify: Refabricated](https://www.curseforge.com/minecraft/mc-mods/beautify-refabricated) | Viele Deko-Möglichkeiten im Vanilla-Stil für schönere Bauten | beide |
| [Chalk (Fabric)](https://www.curseforge.com/minecraft/mc-mods/chalk-fabric) | Kreide-Zeichen auf Blöcken, z. B. als Wegmarkierung in Höhlen | beide |
| [Construction Wand (Fabric)](https://www.curseforge.com/minecraft/mc-mods/construction-wand-fabric) | Bau-Zauberstab, der Blöcke flächig an vorhandene Blöcke anbaut | beide |
| [Dawn Of Time](https://www.curseforge.com/minecraft/mc-mods/dawn-of-time) | Über 350 Bau- und Möbelblöcke japanischer, Maya-, römischer und französischer Kultur | beide |
| [Diagonal Fences](https://www.curseforge.com/minecraft/mc-mods/diagonal-fences) | Zäune verbinden sich auch diagonal | beide |
| [Diagonal Walls](https://www.curseforge.com/minecraft/mc-mods/diagonal-walls) | Mauern verbinden sich auch diagonal | beide |
| [Diagonal Windows](https://www.curseforge.com/minecraft/mc-mods/diagonal-windows) | Fenster (Glasscheiben) verbinden sich auch diagonal | beide |
| [Effortless Building](https://www.curseforge.com/minecraft/mc-mods/effortless-building) | Bauhilfen: Spiegel, Reihen, Baumodi und Block-Zufall, in Survival und Kreativ | beide |
| [Macaw's Bridges](https://www.curseforge.com/minecraft/mc-mods/macaws-bridges) | Viele Brücken | beide |
| [Macaw's Doors](https://www.curseforge.com/minecraft/mc-mods/macaws-doors) | Türen in jeder Holzfarbe plus neue besondere Türen | beide |
| [Macaw's Fences and Walls](https://www.curseforge.com/minecraft/mc-mods/macaws-fences-and-walls) | Neue Zäune, Mauern und Tore im Vanilla-Stil | beide |
| [Macaw's Furniture](https://www.curseforge.com/minecraft/mc-mods/macaws-furniture) | Möbel: Schränke, Kommoden, Stühle, Schreibtische, Tische, Sofas, Waschbecken und mehr | beide |
| [Macaw's Lights and Lamps](https://www.curseforge.com/minecraft/mc-mods/macaws-lights-and-lamps) | Lampen, Fackeln, Straßenlaternen, Papierlampen und mehr | beide |
| [Macaw's Paintings](https://www.curseforge.com/minecraft/mc-mods/macaws-paintings) | Viele neue Gemälde | beide |
| [Macaw's Paths and Pavings](https://www.curseforge.com/minecraft/mc-mods/macaws-paths-and-pavings) | Wege und Pflaster im Vanilla-Stil | beide |
| [Macaw's Roofs](https://www.curseforge.com/minecraft/mc-mods/macaws-roofs) | Echte Dachblöcke statt Treppen | beide |
| [Macaw's Stairs](https://www.curseforge.com/minecraft/mc-mods/macaws-stairs) | Neue Treppen, Treppengeländer und Balkone | beide |
| [Macaw's Trapdoors](https://www.curseforge.com/minecraft/mc-mods/macaws-trapdoors) | Falltüren in jeder Holzart plus neue Falltüren | beide |
| [Macaw's Windows](https://www.curseforge.com/minecraft/mc-mods/macaws-windows) | Fenster, Mosaikglas, Jalousien, Fensterläden, Vorhänge und mehr | beide |
| [Magic Vibe Decorations](https://www.curseforge.com/minecraft/mc-mods/magic-vibe-decorations) | Hexen-Deko und Kristalle; manche Kristalle geben Schutz-Effekte | beide |
| [Rechiseled](https://www.curseforge.com/minecraft/mc-mods/rechiseled) | Meißel: Blöcke in viele Deko-Varianten mit verbundenen Texturen umwandeln | beide |
| [Reconnectible Chains](https://www.curseforge.com/minecraft/mc-mods/reconnectible-chains) | Zäune und Mauern mit Deko-Ketten verbinden | beide |
| [Stoneworks](https://www.curseforge.com/minecraft/mc-mods/stoneworks) | Vanilla-Steinarten in vielen zusätzlichen Varianten | beide |

#### Karten, Navigation und Teleport (7)

| Mod | Was sie macht | Seite |
| --- | --- | --- |
| [Explorer's Compass](https://www.curseforge.com/minecraft/mc-mods/explorers-compass) | Kompass, der Strukturen überall in der Welt findet | beide |
| [Nature's Compass](https://www.curseforge.com/minecraft/mc-mods/natures-compass) | Kompass, der Biome überall in der Welt findet | beide |
| [Ping Wheel](https://www.curseforge.com/minecraft/mc-mods/ping-wheel) | Orte und Mobs für Freunde kurz markieren (Mittelklick) | beide |
| [Waystones](https://www.curseforge.com/minecraft/mc-mods/waystones) | Wegsteine zum Teleportieren und Warp-Schriftrollen | beide |
| [WITS (What Is This Structure?)](https://www.curseforge.com/minecraft/mc-mods/wits) | Befehl /wits zeigt den Namen der Struktur an deiner Stelle | beide |
| [Xaero's Minimap](https://www.curseforge.com/minecraft/mc-mods/xaeros-minimap) | Minikarte mit Wegpunkten (B neuer Wegpunkt, Y Liste) | beide |
| [Xaero's World Map](https://www.curseforge.com/minecraft/mc-mods/xaeros-world-map) | Vollbild-Weltkarte von allem, was du erkundet hast (Taste M) | beide |

#### Komfort, Inventar und Oberfläche (42)

| Mod | Was sie macht | Seite |
| --- | --- | --- |
| [AppleSkin](https://www.curseforge.com/minecraft/mc-mods/appleskin) | Zeigt Hunger und Sättigung eines Essens direkt in der Hungerleiste | beide |
| [AttributeFix](https://www.curseforge.com/minecraft/mc-mods/attributefix) | Hebt willkürliche Grenzen des Attribut-Systems auf | beide |
| [Better Advancements](https://www.curseforge.com/minecraft/mc-mods/better-advancements) | Größerer, schönerer Fortschritte-Bildschirm | Client |
| [Better Mount HUD](https://www.curseforge.com/minecraft/mc-mods/better-mount-hud) | Besseres HUD beim Reiten | Client |
| [Blur+](https://www.curseforge.com/minecraft/mc-mods/blur-fabric) | Animierte, einstellbare Unschärfe hinter Menüs | Client |
| [Carry On](https://www.curseforge.com/minecraft/mc-mods/carry-on) | Truhen, Öfen samt Inhalt und kleine Tiere hochheben und tragen (schleichen, leere Hände) | beide |
| [Controlling](https://www.curseforge.com/minecraft/mc-mods/controlling) | Suchleiste im Tastenbelegungs-Menü | Client |
| [Crafting Tweaks](https://www.curseforge.com/minecraft/mc-mods/crafting-tweaks) | Werkbank-Raster per Knopf drehen, verteilen oder leeren | beide |
| [Death Backup](https://www.curseforge.com/minecraft/mc-mods/death-backup) | Sichert das Inventar vor dem Tod; per Befehl wiederherstellbar | beide |
| [Double Doors](https://www.curseforge.com/minecraft/mc-mods/double-doors) | Doppeltüren, Falltüren und Tore öffnen sich gemeinsam | beide |
| [Durability Tooltip](https://www.curseforge.com/minecraft/mc-mods/durability-tooltip) | Zeigt die Haltbarkeit eines Items im Tooltip | beide |
| [Easy Anvils](https://www.curseforge.com/minecraft/mc-mods/easy-anvils) | Amboss behält Items, faire Kosten, keine Strafe mehr für wiederholtes Reparieren | beide |
| [Easy Shulker Boxes](https://www.curseforge.com/minecraft/mc-mods/easy-shulker-boxes) | Shulker-Kisten direkt im Inventar durchsuchen, befüllen und leeren | beide |
| [Enchantment Descriptions](https://www.curseforge.com/minecraft/mc-mods/enchantment-descriptions) | Beschreibungen der Verzauberungen im Tooltip | Client |
| [Fabric Capes](https://www.curseforge.com/minecraft/mc-mods/capes) | Zeigt Umhänge (Capes) von OptiFine, LabyMod und anderen Cape-Mods | Client |
| [FallingTree](https://www.curseforge.com/minecraft/mc-mods/falling-tree) | Ganze Bäume mit einem Schlag fällen (schleichen = nur ein Stamm) | beide |
| [Fast Item Frames](https://www.curseforge.com/minecraft/mc-mods/fast-item-frames) | Schnellere Item-Rahmen, färbbar und unsichtbar schaltbar | beide |
| [Forgiving Void](https://www.curseforge.com/minecraft/mc-mods/forgiving-void) | Wer in die Leere fällt, kommt oben wieder heraus | beide |
| [Healing Campfire](https://www.curseforge.com/minecraft/mc-mods/healing-campfire) | Lagerfeuer heilen Spieler und friedliche Tiere in der Nähe | beide |
| [Inventory Profiles Next](https://www.curseforge.com/minecraft/mc-mods/inventory-profiles-next) | Inventar sortieren, Slots sperren, Ausrüstungs-Sets und mehr | Client |
| [Jade 🔍](https://www.curseforge.com/minecraft/mc-mods/jade) | Zeigt oben am Bildschirm, worauf du schaust und welches Werkzeug es braucht | beide |
| [Just Enough Items (JEI)](https://www.curseforge.com/minecraft/mc-mods/jei) | Rezepte und Verwendungen aller Items ansehen (über ein Item: R = Rezept, U = Verwendung) | beide |
| [Just Enough Professions (JEP)](https://www.curseforge.com/minecraft/mc-mods/just-enough-professions-jep) | JEI-Add-on: zeigt die Arbeitsblöcke der Dorfbewohner-Berufe | beide |
| [Magnum Torch](https://www.curseforge.com/minecraft/mc-mods/magnum-torch) | Starke Fackeln, die Mob-Spawns in großem Umkreis verhindern | beide |
| [Mob Lassos](https://www.curseforge.com/minecraft/mc-mods/mob-lassos) | Lassos, um Mobs einzufangen und mitzunehmen | beide |
| [Mod Menu](https://www.curseforge.com/minecraft/mc-mods/modmenu) | Liste aller installierten Mods im Menü | Client |
| [Mouse Tweaks](https://www.curseforge.com/minecraft/mc-mods/mouse-tweaks) | Mehr Funktionen der Maustasten im Inventar | Client |
| [Not Enough Recipe Book [NERB]](https://www.curseforge.com/minecraft/mc-mods/notenoughrecipebook) | Entfernt das Vanilla-Rezeptbuch (spart Spielerdaten); Rezepte zeigt JEI | beide |
| [Overflowing Bars](https://www.curseforge.com/minecraft/mc-mods/overflowing-bars) | Leben-, Rüstungs- und Härteleisten über Vanilla hinaus, kompakt ohne verwirrende Farben | Client |
| [Pick Up Notifier](https://www.curseforge.com/minecraft/mc-mods/pick-up-notifier) | Meldet, was du gerade aufgesammelt hast | Client |
| [Searchables](https://www.curseforge.com/minecraft/mc-mods/searchables) | Such- und Filterhilfen mit Autovervollständigung (Bibliothek) | Client |
| [Shoulder Surfing Reloaded](https://www.curseforge.com/minecraft/mc-mods/shoulder-surfing-reloaded) | Schulterkamera für die dritte Person (F5); Dreamcraft startet seit V1.2 in der Ego-Sicht | Client |
| [Shulker Box Tooltip [Fabric/Forge/NeoForge]](https://www.curseforge.com/minecraft/mc-mods/shulkerboxtooltip) | Zeigt den Inhalt von Shulker-Kisten im Tooltip | beide |
| [Smooth Swapping](https://www.curseforge.com/minecraft/mc-mods/smooth-swapping) | Items gleiten sichtbar durch das Inventar | Client |
| [Starter Kit](https://www.curseforge.com/minecraft/mc-mods/starter-kit) | Startausrüstung für neue Spieler (einstellbar) | beide |
| [Trade Cycling](https://www.curseforge.com/minecraft/mc-mods/trade-cycling) | Handel der Dorfbewohner neu würfeln, ohne den Arbeitsblock abzubauen | beide |
| [Trading Post](https://www.curseforge.com/minecraft/mc-mods/trading-post) | Mit allen Dorfbewohnern in der Nähe auf einmal handeln | beide |
| [Trash Cans](https://www.curseforge.com/minecraft/mc-mods/trash-cans) | Mülleimer für Items, Flüssigkeiten und Energie | beide |
| [Villager In A Bucket](https://www.curseforge.com/minecraft/mc-mods/villager-in-a-bucket) | Dorfbewohner im Eimer mitnehmen | beide |
| [Visual Workbench](https://www.curseforge.com/minecraft/mc-mods/visual-workbench) | Items bleiben auf der Werkbank liegen und sind sichtbar | beide |
| [XP Storage](https://www.curseforge.com/minecraft/mc-mods/xp-storage) | Erfahrung speichern, auf mehrere Arten | beide |
| [Zoomify](https://www.curseforge.com/minecraft/mc-mods/zoomify) | Zoom-Taste, sehr einstellbar | Client |

#### Mehrspieler und Server (8)

| Mod | Was sie macht | Seite |
| --- | --- | --- |
| [BisectHosting Server Integration Menu [FABRIC]](https://www.curseforge.com/minecraft/mc-mods/bisecthosting-server-integration-menu-fabric) | BisectHosting-Integration im Menü (Knopf „Rent a Server“) | Client |
| [Chat Heads](https://www.curseforge.com/minecraft/mc-mods/chat-heads) | Zeigt den Kopf des Spielers neben seinen Chat-Nachrichten | Client |
| [Chunky (Fabric)](https://www.curseforge.com/minecraft/mc-mods/chunky-pregenerator) | Chunks im Voraus generieren, schnell und sicher | beide |
| [CraftPresence](https://www.curseforge.com/minecraft/mc-mods/craftpresence) | Discord-Status (Rich Presence) frei gestalten | Client |
| [Ledger](https://www.curseforge.com/minecraft/mc-mods/ledger) | Server-Protokoll: wer hat was gemacht (nur Server) | Server |
| [No Chat Reports](https://www.curseforge.com/minecraft/mc-mods/no-chat-reports) | Macht den Chat (wo möglich) nicht meldbar | beide |
| [Simple Voice Chat](https://www.curseforge.com/minecraft/mc-mods/simple-voice-chat) | Sprachchat im Spiel | beide |
| [WorldEdit](https://www.curseforge.com/minecraft/mc-mods/worldedit) | Welt-Editor im Spiel für große Bauvorhaben | beide |

#### Optik und Klang (14)

| Mod | Was sie macht | Seite |
| --- | --- | --- |
| [[EMF] Entity Model Features [Fabric & Forge]](https://www.curseforge.com/minecraft/mc-mods/entity-model-features) | Eigene Entity-Modelle im OptiFine-Format | Client |
| [[ETF] Entity Texture Features - [Fabric & Forge]](https://www.curseforge.com/minecraft/mc-mods/entity-texture-features-fabric) | Eigene, leuchtende und variierte Mob-Texturen im OptiFine-Format | Client |
| [AmbientSounds 6](https://www.curseforge.com/minecraft/mc-mods/ambientsounds) | Naturgeräusche passend zur Umgebung | Client |
| [Bobby](https://www.curseforge.com/minecraft/mc-mods/bobby) | Größere Sichtweite als der Server erlaubt (Chunk-Cache) | Client |
| [Continuity](https://www.curseforge.com/minecraft/mc-mods/continuity) | Verbundene Texturen, effizient | Client |
| [Falling Leaves (Fabric)](https://www.curseforge.com/minecraft/mc-mods/falling-leaves-fabric) | Blätter fallen als Partikel von den Bäumen | Client |
| [LambDynamicLights](https://www.curseforge.com/minecraft/mc-mods/lambdynamiclights) | Dynamisches Licht, z. B. eine Fackel in der Hand | Client |
| [Not Enough Animations](https://www.curseforge.com/minecraft/mc-mods/not-enough-animations) | Ego-Animationen auch in der dritten Person | beide |
| [Particle Rain](https://www.curseforge.com/minecraft/mc-mods/particle-rain) | Wetter als Partikel-Effekte | Client |
| [Presence Footsteps](https://www.curseforge.com/minecraft/mc-mods/presence-footsteps) | Realistische Schrittgeräusche | Client |
| [Skin Layers 3D](https://www.curseforge.com/minecraft/mc-mods/skin-layers-3d) | Die äußere Skin-Ebene in 3D | beide |
| [Sound Physics Remastered](https://www.curseforge.com/minecraft/mc-mods/sound-physics-remastered) | Realistischer Hall und Dämpfung des Klangs durch Blöcke | beide |
| [Subtle Effects](https://www.curseforge.com/minecraft/mc-mods/subtle-effects) | Viele kleine Partikel- und Klang-Details; am 2. November Partyhüte (Geburtstags-Easter-Egg) | beide |
| [Visuality](https://www.curseforge.com/minecraft/mc-mods/visuality) | Kleine optische Verbesserungen mit neuen Partikeln | Client |

#### Shader (2)

| Mod | Was sie macht | Seite |
| --- | --- | --- |
| [BSL Shaders](https://www.curseforge.com/minecraft/customization/bsl-shaders) | Shaderpack: hell, farbenfroh, eigenständig (mit Iris, standardmäßig aus) | Shaderpack |
| [Complementary Shaders - Reimagined](https://www.curseforge.com/minecraft/customization/complementary-reimagined) | Shaderpack mit hoher Qualität und Leistung (mit Iris, standardmäßig aus; im TikTok v2 verwendet) | Shaderpack |

#### Hauptmenü und Ladebildschirm (2)

| Mod | Was sie macht | Seite |
| --- | --- | --- |
| [Drippy Loading Screen](https://www.curseforge.com/minecraft/mc-mods/drippy-loading-screen) | FancyMenu-Add-on für den Ladebildschirm (Dreamcraft-Ladebildschirm mit lila Balken) | beide |
| [FancyMenu](https://www.curseforge.com/minecraft/mc-mods/fancymenu) | Menüs gestalten – das Dreamcraft-Hauptmenü mit acht zufälligen Hintergründen | beide |

#### Leistung und Stabilität (23)

| Mod | Was sie macht | Seite |
| --- | --- | --- |
| [BadOptimizations](https://www.curseforge.com/minecraft/mc-mods/badoptimizations) | Optimierungen abseits des Renderns | Client |
| [Clumps](https://www.curseforge.com/minecraft/mc-mods/clumps) | Fasst XP-Kugeln zusammen, weniger Lag | beide |
| [Debugify](https://www.curseforge.com/minecraft/mc-mods/debugify) | Behebt bekannte Minecraft-Fehler aus dem Bugtracker | beide |
| [Dynamic FPS](https://www.curseforge.com/minecraft/mc-mods/dynamic-fps) | Spart Leistung, wenn das Spiel im Hintergrund läuft | Client |
| [Entity Culling Fabric/Forge](https://www.curseforge.com/minecraft/mc-mods/entityculling) | Blendet nicht sichtbare Entities und Block-Entities aus | beide |
| [FerriteCore (Fabric)](https://www.curseforge.com/minecraft/mc-mods/ferritecore-fabric) | Weniger Arbeitsspeicher | beide |
| [fix GPU memory leak](https://www.curseforge.com/minecraft/mc-mods/fix-gpu-memory-leak) | Behebt Grafikspeicher-Lecks im Client | beide |
| [ImmediatelyFast](https://www.curseforge.com/minecraft/mc-mods/immediatelyfast) | Beschleunigt das Immediate-Mode-Rendering | Client |
| [Iris Shaders](https://www.curseforge.com/minecraft/mc-mods/irisshaders) | Shader-Mod, kompatibel mit OptiFine-Shadern (Shader sind standardmäßig aus) | Client |
| [Language Reload](https://www.curseforge.com/minecraft/mc-mods/language-reload) | Kürzere Ladezeiten für Sprachen, Ersatz-Sprachen | Client |
| [Lithium (Fabric/NeoForge)](https://www.curseforge.com/minecraft/mc-mods/lithium) | Optimiert die Spiel- und Serverlogik deutlich | beide |
| [Memory Settings](https://www.curseforge.com/minecraft/mc-mods/memory-settings) | Warnt beim Start, wenn zu wenig RAM eingestellt ist | beide |
| [MoreCulling](https://www.curseforge.com/minecraft/mc-mods/moreculling) | Besseres Culling für mehr FPS | Client |
| [Neruina - Ticking Entity Fixer](https://www.curseforge.com/minecraft/mc-mods/neruina) | Verhindert, dass Tick-Abstürze von Entities eine Welt unbrauchbar machen | beide |
| [Not Enough Crashes (Fabric)](https://www.curseforge.com/minecraft/mc-mods/not-enough-crashes) | Nach einem Absturz zurück ins Hauptmenü statt Neustart | beide |
| [Packet Fixer](https://www.curseforge.com/minecraft/mc-mods/packet-fixer) | Behebt Probleme mit Paketen, NBT und Timeouts | beide |
| [Reese's Sodium Options](https://www.curseforge.com/minecraft/mc-mods/reeses-sodium-options) | Übersichtlicheres Optionsmenü für Sodium | Client |
| [ScalableLux](https://www.curseforge.com/minecraft/mc-mods/scalablelux) | Schnellere Lichtberechnung (auf Starlight-Basis) | beide |
| [Server Performance - Smooth Chunk Save](https://www.curseforge.com/minecraft/mc-mods/smooth-chunk-save) | Speichert Chunks laufend ohne Lag-Spitzen, mehr Server-TPS | beide |
| [Sodium](https://www.curseforge.com/minecraft/mc-mods/sodium) | Schnelles Rendering, deutlich mehr FPS | Client |
| [Sodium Extra](https://www.curseforge.com/minecraft/mc-mods/sodium-extra) | Zusätzliche Grafikoptionen für Sodium | Client |
| [spark](https://www.curseforge.com/minecraft/mc-mods/spark) | Leistungs-Profiler für Client und Server | beide |
| [Structure Layout Optimizer](https://www.curseforge.com/minecraft/mc-mods/structure-layout-optimizer) | Schnellere Generierung von Jigsaw-Strukturen | beide |

#### Bibliotheken (Abhängigkeiten anderer Mods) (50)

| Mod | Was sie macht | Seite |
| --- | --- | --- |
| [Architectury API](https://www.curseforge.com/minecraft/mc-mods/architectury-api) | Bibliothek für Mods auf mehreren Loadern (u. a. für Better Archeology) | beide |
| [Armor Model API](https://www.curseforge.com/minecraft/mc-mods/armor-model-api) | Bedrock-/GeckoLib-Rüstungsmodelle (für die RPG Series) | beide |
| [Athena](https://www.curseforge.com/minecraft/mc-mods/athena) | Bibliothek für verbundene Block-Texturen | beide |
| [Balm](https://www.curseforge.com/minecraft/mc-mods/balm) | Bibliothek für Waystones, Cooking/Farming for Blockheads, Crafting Tweaks, Forgiving Void | beide |
| [BCLib](https://www.curseforge.com/minecraft/mc-mods/bclib) | Bibliothek der BetterX-Mods (BetterNether, BetterEnd) | beide |
| [Bookshelf](https://www.curseforge.com/minecraft/mc-mods/bookshelf) | Bibliothek (u. a. für Dark Utilities) | beide |
| [Cloth Config API (Fabric/Forge/NeoForge)](https://www.curseforge.com/minecraft/mc-mods/cloth-config) | Einstellungs-Menüs für viele Mods | beide |
| [Collective](https://www.curseforge.com/minecraft/mc-mods/collective) | Gemeinsamer Code der Serilum-Mods (Death Backup, Double Doors, Healing Campfire, Starter Kit) | beide |
| [Configurable](https://www.curseforge.com/minecraft/mc-mods/configurable) | Einstellungs-Bibliothek (für Neruina) | beide |
| [CraftedCore](https://www.curseforge.com/minecraft/mc-mods/crafted-core) | Bibliothek (u. a. für Woodwalkers) | beide |
| [CreativeCore](https://www.curseforge.com/minecraft/mc-mods/creativecore) | Bibliothek (für AmbientSounds) | beide |
| [Cristel Lib](https://www.curseforge.com/minecraft/mc-mods/cristel-lib) | Struktur-Einstellungen und Laufzeit-Datapacks (für Towns and Towers) | beide |
| [Cupboard](https://www.curseforge.com/minecraft/mc-mods/cupboard) | Bibliothek (für Memory Settings, Smooth Chunk Save, Structure Essentials) | beide |
| [Delight Lib](https://www.curseforge.com/minecraft/mc-mods/delight-lib) | Bibliothek für Farmer's-Delight-Add-ons (für More Delight) | beide |
| [EpheroLib](https://www.curseforge.com/minecraft/mc-mods/epherolib) | Bibliothek für Mods auf Fabric und Forge | beide |
| [Fabric API](https://www.curseforge.com/minecraft/mc-mods/fabric-api) | Die Grund-API aller Fabric-Mods | beide |
| [Fabric Language Kotlin](https://www.curseforge.com/minecraft/mc-mods/fabric-language-kotlin) | Kotlin-Unterstützung (u. a. für Inventory Profiles Next, Zoomify, Ledger, Fzzy Config) | beide |
| [Forge Config API Port](https://www.curseforge.com/minecraft/mc-mods/forge-config-api-port) | Forge-Konfigurationssystem für Fabric (für die Fuzs-Mods wie Easy Anvils oder die Diagonal-Mods) | beide |
| [Fusion (Connected Textures)](https://www.curseforge.com/minecraft/mc-mods/fusion-connected-textures) | Verbundene Texturen und Modelle für Ressourcenpakete (für Rechiseled) | beide |
| [Fzzy Config](https://www.curseforge.com/minecraft/mc-mods/fzzy-config) | Einstellungs-Bibliothek mit automatischen Menüs (für Subtle Effects) | beide |
| [GeckoLib](https://www.curseforge.com/minecraft/mc-mods/geckolib) | 3D-Animationen für Mobs, Blöcke und Items (für The Graveyard) | beide |
| [JamLib](https://www.curseforge.com/minecraft/mc-mods/jamlib) | Bibliothek (für RightClickHarvest) | beide |
| [Konkrete](https://www.curseforge.com/minecraft/mc-mods/konkrete) | Bibliothek für FancyMenu und Drippy Loading Screen | beide |
| [libIPN](https://www.curseforge.com/minecraft/mc-mods/libipn) | Oberflächen-Bibliothek für Inventory Profiles Next | Client |
| [Lithostitched](https://www.curseforge.com/minecraft/mc-mods/lithostitched) | Weltgen-Bibliothek (für Tectonic und Terralith) | beide |
| [Melody](https://www.curseforge.com/minecraft/mc-mods/melody) | Hintergrundmusik-Bibliothek (für FancyMenu) | beide |
| [MidnightLib](https://www.curseforge.com/minecraft/mc-mods/midnightlib) | Bibliothek mit eingebautem Einstellungssystem | beide |
| [Moog's Structure Lib (moogs_structures)](https://www.curseforge.com/minecraft/mc-mods/moogs-structure-lib) | Bibliothek der Moog's-Strukturmods | beide |
| [Nanite Library](https://www.curseforge.com/minecraft/mc-mods/nanite-library) | Bibliothek (für JustHammers) | beide |
| [Player Animation Library](https://www.curseforge.com/minecraft/mc-mods/player-animation-library) | Spieler-Animationen (für Better Combat, Combat Roll, Spell Engine) | beide |
| [Prickle](https://www.curseforge.com/minecraft/mc-mods/prickle) | JSON-Einstellungsformat (für AttributeFix, Enchantment Descriptions) | beide |
| [Puzzles Lib](https://www.curseforge.com/minecraft/mc-mods/puzzles-lib) | Bibliothek der Fuzs-Mods (Easy Anvils, Easy Magic, Easy Shulker Boxes, Diagonal-Mods, Armor Statues …) | beide |
| [Ranged Weapon API](https://www.curseforge.com/minecraft/mc-mods/ranged-weapon-api) | Bögen und Armbrüste als API (für die RPG Series) | beide |
| [Resourceful Config](https://www.curseforge.com/minecraft/mc-mods/resourceful-config) | Einstellungs-Bibliothek von Team Resourceful | beide |
| [Resourceful Lib](https://www.curseforge.com/minecraft/mc-mods/resourceful-lib) | Bibliothek (für Friends&Foes, Variants&Ventures) | beide |
| [Scalable Cat's Force](https://www.curseforge.com/minecraft/mc-mods/scalable-cats-force) | Scala-Unterstützung (für Additional Enchanted Miner) | beide |
| [ShatterLib \| OctoLib](https://www.curseforge.com/minecraft/mc-mods/shatterbyte-lib) | Bibliothek (für Not Enough Recipe Book) | beide |
| [Shogi](https://www.curseforge.com/minecraft/mc-mods/shogi) | Regelbasierte Einstellungen (für Waystones) | beide |
| [Spell Engine](https://www.curseforge.com/minecraft/mc-mods/spell-engine) | Datengetriebene Magie-Engine der RPG Series (Zauber, Zauberbücher) | beide |
| [Spell Power Attributes](https://www.curseforge.com/minecraft/mc-mods/spell-power) | Zauberkraft-Attribute mit Effekten und Verzauberungen | beide |
| [StrawberryLib](https://www.curseforge.com/minecraft/mc-mods/strawberrylib) | Bibliothek (für Lost Relics, Respawnable Pets) | beide |
| [Structure Pool API](https://www.curseforge.com/minecraft/mc-mods/structure-pool-api) | Fügt Strukturen in Struktur-Pools ein (für die RPG Series) | beide |
| [SuperMartijn642's Config Lib](https://www.curseforge.com/minecraft/mc-mods/supermartijn642s-config-lib) | Einstellungs-Bibliothek der SuperMartijn642-Mods | beide |
| [SuperMartijn642's Core Lib](https://www.curseforge.com/minecraft/mc-mods/supermartijn642s-core-lib) | Kern-Bibliothek der SuperMartijn642-Mods (Chunk Loaders, Item Collectors, Moving Elevators, Simple Magnets, Tesseract, Trash Cans, Rechiseled) | beide |
| [TerraBlender (Fabric)](https://www.curseforge.com/minecraft/mc-mods/terrablender-fabric) | Bibliothek zum Hinzufügen von Biomen | beide |
| [Trinkets Updated](https://www.curseforge.com/minecraft/mc-mods/trinkets-updated) | Zubehör-Slots (Trinkets), z. B. für Lost Relics | beide |
| [UniLib](https://www.curseforge.com/minecraft/mc-mods/unilib) | Hilfsbibliothek (u. a. für CraftPresence) | Client |
| [VillagersTradingPlus](https://www.curseforge.com/minecraft/mc-mods/villagerstradingplus) | Dorfbewohner-Handel per Datapack (für The Graveyard) | beide |
| [WorldWeaver](https://www.curseforge.com/minecraft/mc-mods/worldweaver) | Weltgen-Bibliothek der BetterX-Mods | beide |
| [YetAnotherConfigLib](https://www.curseforge.com/minecraft/mc-mods/yacl) | Einstellungs-Bibliothek (für Zoomify, Structurify, Reconnectible Chains) | beide |

---

## 4. Entfernte und fehlende Mods

### Entfernt, weil sie auf 26.3 im Pack nicht liefen (`pack/removed.md`)
| Mod (Projekt) | Grund |
| --- | --- |
| Enhanced Quarries (528338) | schreibt Rezept-JSON um (`item`→`id`) und zerstört BetterEnd/BCLib-Rezepte → der Server startet nicht |
| MCPitanLib (682213) | wandelt Rezept-JSON global um; zerstört BetterEnd- und Farming-for-Blockheads-Daten (keine Mod braucht sie mehr) |
| Display Case (517791) | seine 26.3-Advancements nutzen noch das 1.20-NBT-Format → Registry-Ladefehler |
| Kaleidoscope Cookery Refabricated (1394201) | REI konnte seine Topf-/Teekannen-Rezepte nicht anzeigen (Hunderte Fehler); Farmer's Delight und Add-ons decken das Kochen ab. **Seit V1.10.0 im Pack** (JEI zeigt die Rezepte) |
| Wakes (884267) | FancyMenu 3.9.14 erklärt sich als inkompatibel |
| Cherished Worlds (308240) | die mitgelieferte SpectreLib lädt `ComponentSerialization` zu früh → CreativeCore-Mixin schlägt fehl, Client startet nicht |
| ModernFix-mVUS (1367508) | lädt Chat-Klassen zu früh → Mixins von Language Reload/CreativeCore schlagen fehl |
| FrozenLib (709773) + Wilder Wild (648511) + Simple Copper Pipes (571336) | FrozenLibs Early-Entrypoint lädt Chat-Klassen zu früh → Client startet nicht |
| Item Highlighter (541578) + Iceberg (539382) | Iceberg bringt eine alte NightConfig mit → jede Fuzs-Mod-Config stürzt ab |
| Roughly Enough Items (310111) + REP (597988) | REI 26.3 kann die datengetriebenen Brau-Rezepte (557) und den Kochtopf (27) nicht anzeigen → **ersetzt durch JEI + Just Enough Professions** |
| Just Enough Resources (240630), **entfernt in V1.2** | sein JEI-Plugin baut eine eigene Weltgen-Registry und scheitert an BetterNethers Biomen („No value registered for key betternether:flooded_deltas“) – es zeigte gar keine Seite |

### Noch nicht für Fabric 26.3 verfügbar (aus der CurseForge-Beschreibung)
Create, Botania, Applied Energistics 2, Spectrum, Ad Astra, Modern Industrialization und The Bumblezone. Sie sollen
zurückkommen, sobald es sie für Fabric 26.3 gibt. Die Beschreibung listet außerdem die getesteten, aber (noch) nicht
lauffähigen Mods: Enhanced Quarries, Display Case, Wakes, Cherished Worlds, ModernFix-mVUS, Wilder Wild, Simple Copper
Pipes, Item Highlighter und Just Enough Resources.

### Bekannte harmlose Log-Meldungen
In Dungeons and Taverns lassen sich zwei Vorlagen nicht laden (Tippfehler in der Mod: `axys`,
`chisled_polished_blackstone`). Die Teile fehlen dann einfach, das Spiel stürzt nicht ab.

---

## 5. Hauptmenü und Ladebildschirm

- **FancyMenu-v3-Layouts** `config/fancymenu/customization/title_screen_dreamcraft_1.txt` … `_8.txt`: acht Layouts,
  eines pro Hintergrund (`assets/dreamcraft/bg1.jpg` … `bg8.jpg`). Zufallsmodus mit `randomonlyfirsttime = true`:
  beim ersten Öffnen des Menüs wird eines der acht gewählt.
- **Knöpfe als Schriftzug-Bilder** (`btn_single`, `btn_multi`, `btn_options`, `btn_mods`, `btn_rent`, `btn_quit`, jeweils
  mit `_hover`), dazu eine **Seitenleiste mit Logo** (`sidebar.png`) und ein Versions-Schild (`version_tag.png`).
  „Mods“ öffnet die Mod-Liste (Mod Menu), „Rent a Server“ öffnet `https://bisecthosting.com/kasax007`.
- **Skalierung (seit V1.2):** `setscale 2` plus `autoscale` mit Basis 1920×1080, damit das Menü in jedes Fenster passt.
- **Drippy Loading Screen:** Hintergrund `loading_bg.jpg`, Logo `loading_logo.png`, **lila Ladebalken #7e0cc9**. Seit
  V1.2 zeichnet ihn Drippys eigenes Balken-Element (`drippy_vanilla_bar` mit Farbe), weil der Vanilla-Balken Farben
  ignoriert und weiß blieb.
- **Ausgeschaltete Willkommens-Fenster:** BetterX (`config/wover/client.json`: `did_present_welcome_screen`,
  `check_for_new_versions: false`) und Terralith (`config/terralith.json`: `intro_message: false`).
- Bilder und Layouts erzeugt `tools/menu_gen.py`. In V1.2 wurde dort `fresh_ids()` repariert: es vergab für dieselbe
  UUID verschiedene neue IDs, dadurch hatten „Mods“ und „Rent a Server“ keine Aktion mehr.

## 6. Configs im Pack (`pack/overrides/config`)

| Datei | Zweck |
| --- | --- |
| `questsicons/quests/**` | das Quest-Buch (vom Generator geschrieben, siehe Abschnitt 9) |
| `fancymenu/**`, `drippyloadingscreen/options.txt` | Hauptmenü und Ladebildschirm |
| `shouldersurfing-client.toml` | `default_perspective = "FIRST_PERSON"`: Start in der Ego-Sicht (seit V1.2; vorher startete man in der Schulterkamera) |
| `terralith.json` | Terralith-Module, Intro-Nachricht aus |
| `wover/client.json` | BetterX: kein Willkommens-Fenster, keine Update-Prüfung, BetterX-Welttyp erzwungen |

Hinweise aus dem Projektgedächtnis: **Subtle Effects** zeigt am 2. November (Geburtstag der Mod) Partyhüte und
kreisende Köpfe – für Aufnahmen `enableEasterEggs = false` setzen. Für Aufnahmen mit HUD wurde die Minikarte im
Testclient abgeschaltet (`display_minimap = false`); im Pack selbst ist sie an.

## 7. Der Server-Pack

`tools/mkpack.py` baut neben dem Client-Zip einen fertigen Server-Ordner:
- alle server-fähigen Mods (ohne reine Client-Mods und ohne `drippyloadingscreen`), dazu Quest Icons, Beach Craft und
  Tamagotchi – in V1.2.1 waren das **209 Mods**;
- `config/` ohne FancyMenu/Drippy, also mit den Quest-Dateien;
- `fabric-server-launch.jar` (lädt beim ersten Start Minecraft 26.3 selbst herunter);
- `start.sh` (Linux/macOS) und `start.bat` (Windows) mit **EULA-Prüfung**: Beim ersten Start entsteht
  `eula.txt` mit `eula=false`; nach dem Lesen auf `true` setzen und neu starten. RAM: `-Xms4G`, `-Xmx` 8 GB
  (bei `start.sh` per `DREAMCRAFT_RAM=10G` änderbar);
- `server.properties`: MOTD „Dreamcraft 26.3 – a dream of a modpack“, normal, Sichtweite 10, Simulationsweite 8,
  kein Spawn-Schutz, Fliegen erlaubt, `max-tick-time=120000`, `sync-chunk-writes=false`;
- `README.txt` (Anleitung, BisectHosting-Code KASAX007) und `server-icon.png`.

**Getestet:** Server-Pack aus dem Zip gestartet (Start in 32 s, Quest-Buch geladen); Chunky in allen Dimensionen ohne
Fehler (Oberwelt 1521 Chunks in 1:43, Raft-Dimension 729 Chunks, früher auch Nether und End).

**Von Hand nötig:** Auf CurseForge muss die Zusatzdatei als **Server Pack markiert** werden – das geht nicht per API.
Ob es geschehen ist, zeigt die Website-API: `https://www.curseforge.com/api/v1/mods/545167/files/<Hauptfile>`
liefert `hasServerPack` (User-Agent `Kasax007-release/1.0`; Stand aller Versionen in 08).

---

## 8. Versionen und der Produktiv-Installationstest

### Alle Versionen
| Version | Client-Datei | Server-Pack | Inhalt (Changelog `docs/curseforge/changelog-26.3-*.md`) |
| --- | --- | --- | --- |
| **V1** | 9403038 | 9403042 | Dreamcraft auf 26.3: neue Quest-Story (13 Kapitel, über 160 Quests), Quest Icons 1.0, Beach Craft 2.0, neue Mods, neues Menü, JEI mit JEP und JER, Server-Pack |
| **V1.1** | 9408516 | 9408519 | Beach Craft 2.0.1 (über 20 Fehler behoben); Raft-Quests korrigiert: Treibholz-Stümpfe an Stränden, „Land Ho!“ wurde **„Driftwood Ahoy!“** (16 Treibholz-Stämme), Titan-Quest nennt Diamantspitzhacke und Metalldetektor, echter Set-Bonus der Titan-Rüstung |
| **V1.2** | 9409459 | 9409463 | nach dem Test der echten Installation: Menü passt in jedes Fenster, Mods- und Rent-a-Server-Knopf gehen, lila Ladebalken, Start in der Ego-Sicht, Quest Icons 1.0.1 (kein zweites Quest-Buch), Quests nennen JEI statt REI; **Just Enough Resources entfernt** |
| **V1.2.1** | 9415062 | 9415063 | Hotfix: Quest Icons 1.0.2 – das Quest-Buch reagiert wieder auf Klicks (26.3-Maustasten) |
| **V1.3** | 9431378 | 9431379 | Beach Craft 3.0.0 (9431301), Tamagotchi 1.2.0 (9431312), Quest Icons 1.1.0 (9429010) mit Dream Star, Quests 164 → 328 (hochgeladen am 4.11.2026) |
| **V1.4** | 9475197 | 9475219 | Beach Craft 3.1.0 (9474711: eigenes Floß, Menschen der See, Sounds und Musik, Kai in allen Lagern), Upgraded Iron Chests 1.5.1 neu, Kapitel „Quality of Life“, Quests 328 → 348 in 15 Kapiteln (hochgeladen am 6.11.2026) |
| **V1.4.1** | 9487507 | 9487509 | Menü-Fix: Singleplayer, Multiplayer, Options und Quit Game lagen hinter dem lila Seitenbalken (gemeldet vom Nutzer am 6.11. anhand des Trailers); sonst identisch mit V1.4 |
| **V1.4.2** | 9499392 | 9499399 | BisectHosting-Menü-Config (`config/bhmenu/bhmenu.properties`) mit Partner-ID wieder im Pack (gemeldet vom Nutzer am 7.11.); öffentlicher Changelog nur „Bug fixes“; sonst identisch mit V1.4.1 |
| **V1.4.3** | 9500352 | 9500367 | Aufgeräumtes Inventar (Inventory Profiles Next ohne Nachfüll-Pfeile, Profil-Leiste, Slot-Highlight, Ecken-Knöpfe, Crafting-Häkchen; nur noch ein Sortierknopf), Smooth Swapping aus, WorldEdit-Wand = Holzhacke (Wunsch des Nutzers am 7.11.) |
| **V1.5** | 9507488 | 9507490 | Beach Craft 3.3.0, Tamacraft 1.3.0 (vorher Tamagotchi), Quest Icons 1.3.0, Nebenpfad Island Life, 369 Quests (siehe unten) |
| **V1.5.1** | 9508556 | 9508559 | `pack_edit_mode=false` in der Bisect-Config (Banner „Need a server?“ im Release-Modus); öffentlicher Changelog nur „Bug fixes“; sonst identisch mit V1.5 |
| **V1.6** | 9512605 | 9512608 | Beach Craft 3.4.0 (9512111); Island-Life-Quest „Tackle Box“ (Treibholz-Angel) statt „Golden Lure“, Kochtopf-Text; 369 Quests; README: neue 26.3-Server haben eine Whitelist; Modrinth 26.3-V1.6 (ltyw0nwK) |
| **V1.6.1** | 9609213 | 9609216 | Mod-Update: Beach Craft 3.4.3 (9608842), Quest Icons 1.3.1 (9608844), Tamacraft 1.3.1 (9608843); Fenstertitel „Dreamcraft 26.3“; sonst identisch mit V1.6; nur CurseForge |

### Was V1.3 bringt (Changelog `changelog-26.3-V1.3.md`)
- **Beach Craft 3.0 „Tides of the Deep“** – Inselwelt, Story, Boss, Expedition Raft, Tauchen ([03](03_beach_craft.md)).
- **Tamagotchi** als neue Mod ([04](04_tamagotchi.md)).
- **Quest Icons 1.1.0 und der Dream Star** ([02](02_quest_icons.md)).
- **Quests 164 → 328:** Kapitel 6 neu (81 Quests), neuer Seitenpfad Tamagotchi (27), Dream-Star-Kette im Epilog,
  mehr vom Pack in jedem Kapitel (Tech-Reborn-Weg zum Lapotronic Energy Orb, Quarry Reborn, Tesseract, Dark Utilities,
  Netherit-Stäbe, Relics, Armory, BetterNether, BetterEnd-Metalle und Portale, Drachenei und -kopf, Küche, Bauen,
  Erkunden, mehr Kreaturen und Bosse). **Master of Dreams** gibt jetzt zwei Quest Crowns; wer die Quest schon hatte,
  kann die zweite Krone abholen. Alle alten Quest-IDs bleiben, Fortschritt bleibt erhalten.
- Loot-Kisten enthalten auch Pet Kibble, Seil, Titan, Tamagotchi Hearts, Ancient Crystals und Netherit-Vorlagen.
- **Korrekturen:** „Let the Machines Dig“ nannte die falsche Mod (es ist Quarry Plus aus Additional Enchanted Miner;
  Quarry Reborn hat eine eigene Quest); Mythic Upgrades nannte falsche Fundorte (Ametrine kommt aus dem End); die
  Tech-Reborn-Batterie heißt Battery Box; der Explorer's Atlas nannte Wilder Wild (nicht im Pack); zwei Belohnungen
  nannten Items, die es in 26.3 nicht gibt („Path of the Wizard“ gibt jetzt einen Arcane Wand, „Chalk Marks“ eine
  Glowing Chalk); „Friendsoes“ statt Friends&Foes (das „&F“ wurde als Farbcode gelesen); Karten aufgeräumt.
- **Bestehende Welten:** Schon erkundete Teile der Endless Sea behalten ihre alte Form – weiter hinausfahren. Alte
  Ankunftsplattformen haben keine Castaway-Truhe: Expedition Journal herstellen (Buch, Kompass, Papier) und auf See
  schleichend benutzen.

### V1.4.3: aufgeräumtes Inventar, WorldEdit-Wand (7.11.2026 abends)
- **Wunsch des Nutzers:** WorldEdit-Wand nicht mehr die Holzaxt (wählte beim Holzhacken Blöcke aus), sondern die
  Holzhacke; das Inventar sei zu voll mit Symbolen; keine Wisch-Animationen und kein Slot-Highlight; die lila Pfeile
  störten.
- **Ursachen:** lila Pfeile = Nachfüll-Symbole von Inventory Profiles Next (IPN) auf Hotbar- und Rüstungs-Slots;
  die Leiste „NONE“ = IPN-Profilumschalter; Highlight = IPN „Highlight same as focused item“ und „Highlight clicking
  slot“; Wisch-Animation = Smooth Swapping. Die Knopfleiste unter dem Inventar (Z, ◆, Lupe, ↑, ↥) gehört zu
  Upgraded Iron Chests (Kisten-Suche, Quick Stack, alles einlagern) und bleibt, weil sie Funktionen hat.
- **Configs** (neu in `pack/overrides/config/`, Commit 37e6e0f):
  - `inventoryprofilesnext/inventoryprofiles.json`: ModSettings `highlight_foused_items`, `highlight_clicking_slot`,
    `enable_profiles` = false; GuiSettings `enable_profiles_ui`, `enable_inventory_settings_button`,
    `enable_inventory_editor_button`, `show_continuous_crafting_checkbox`, `show_fast_rename_checkbox`,
    `show_sort_in_columns_button`, `show_sort_in_rows_button`, `show_move_all_button` = false;
    AutoRefillSettings `auto_refill_enable_indicator_icons`, `auto_refill_enable_horbar_indicator_icons` = false.
    Die Schlüssel stammen aus den Klassen `org/anti_ad/mc/ipnext/config/*Settings` im Jar (Kotlin-Delegates).
  - `smoothswapping.json`: `toggle_mod` = false.
  - `worldedit/worldedit.properties`: `wand-item=minecraft\:wooden_hoe` (auch im Server-Pack, die Wand stellt der
    Server ein).
- **Test:** dctest-Szene `smoke` mit den neuen Configs (Screenshot `dc_08_inventory`): keine Pfeile, keine
  NONE-Leiste, kein Häkchen, nur ein Sortierknopf, eine Ecken-Schaltfläche (Quest-Buch). Wichtig für den Testclient:
  `SDL_VIDEO_FORCE_EGL=1` setzen, sonst findet SDL unter Xvfb kein GLX-Visual und der Client hängt; `gradlew` mit
  `sh ./gradlew` starten (das Ausführungsrecht fehlt). **`rsync` gibt es im Container nicht:** Overrides mit
  `cp -a pack/overrides/. $SP/pack/overrides/` kopieren (der erste Bau hatte die Configs deshalb nicht; der
  Zip-Vergleich zeigte es).
- **Upload** am 7.11. (Freigabe des Nutzers „Ja, V1.4.3 hochladen wenn der Test passt“): Client 9500352, Server-Pack
  9500367 (`parentFileID` 9500352), beide um 22:52 Uhr deutscher Zeit freigegeben. Den Server-Pack auf
  CurseForge von Hand als Server Pack markieren.

### V1.4.2: die Bisect-Config (7.11.2026 abends)
- **Problem:** Der Nutzer meldete, dass die Config der BisectHosting-Mod fehlt, über die er seine Provision bekommt.
  Die Mod (*BisectHosting Server Integration Menu [FABRIC]*, `bhmenu-fabric-26.3-3.0.0.jar`) war seit V1 im Pack,
  ihre Config aber nie: Ohne Datei schreibt die Mod eine leere (`partner_id=`), Käufe werden dann nicht zugeordnet.
- **Fix:** `pack/overrides/config/bhmenu/bhmenu.properties` im Format von bhmenu 3.0.0 (wie im Challenge-Craft-Pack)
  mit den Werten aus Dreamcraft 1.20.1 (`$SP/dl/dc120/overrides/config/bhmenu/`): `partner_id=4395`,
  `pack_id=19732`, Banner „Need a server?“ / „Click me to get your own server, use code "Kasax007" for 25% off!“,
  `pack_edit_mode=true` wie bisher. Modpack-Development 96a3780.
- **Achtung:** Das Challenge-Craft-Modpack (v4/v5) hat `partner_id=4385`, Dreamcraft 1.20.1 hatte 4395. Eine der
  beiden Zahlen ist vermutlich ein Tippfehler; die richtige steht in der BisectHosting-Partnerkonsole.
- **Bau und Upload:** `python3 tools/mkpack.py V1.4.2 9429010 9474711` (vorher die Config nach `$SP/pack/overrides`
  kopiert). Gegenüber V1.4.1 sind nur `manifest.json` und die neue Config anders; der Server-Pack enthält sie auch.
  Upload am 7.11. um 21:33 Uhr deutscher Zeit per `$SP/upload142.sh`, Changelog nur „Bug fixes“ (Wunsch des
  Nutzers): Client 9499392, Server-Pack 9499399 (`parentFileID` 9499392), beide um 22:11 Uhr deutscher Zeit
  freigegeben (Download-Link 307). Den Server-Pack auf CurseForge von Hand als Server Pack markieren.

### V1.4.1: der Menü-Fix (6.11.2026 abends)
- **Ursache:** Der lila Seitenbalken ist ein eigenes Bild-Element (`sidebar.png`). FancyMenu zeichnet eigene Elemente
  über den Vanilla-Widgets, solange `render_custom_elements_behind_vanilla = false` ist. Singleplayer, Multiplayer,
  Options und Quit Game sind restylte Vanilla-Knöpfe und lagen deshalb unter dem halbdurchsichtigen Balken (lila
  getönt). Mods und Rent a Server sind eigene Knöpfe nach dem Balken und lagen davor.
- **Fix:** `render_custom_elements_behind_vanilla = true` in allen acht `title_screen_dreamcraft_*.txt` (und in
  `tools/menu_gen.py`). Geprüft im echten Client (Produktiv-Test): bei 854×480, 1366×768 und 1920×1080 haben alle
  sechs Knöpfe die Textfarbe der Grafik (255, 251, 206), Hover geht, Quit Game beendet das Spiel. Server-Pack: 364 Mods,
  „Done“ nach 10 s, 15 Kapitel, 348 Quests.
- **Achtung beim Bauen:** `tools/mkpack.py` nimmt die Overrides aus `$SP/pack/overrides`, nicht aus dem Repo. Eine
  Änderung im Repo zuerst dorthin kopieren (der erste V1.4.1-Build enthielt den Fix deshalb nicht; geprüft durch
  Vergleich der Zips mit V1.4: anders sind nur `manifest.json` und die acht Layouts).
- Dazu neu: das Menübild der CurseForge-Seite (`menu_v14.jpg`) und der Menü-Shot des Trailers (`footage/dc/menu_land.mp4`,
  aus dem neuen Screenshot mit derselben langsamen Zoomfahrt).
- Upload am 7.11. um 7:31 Uhr deutscher Zeit (Wunsch des Nutzers: 7:30) per `$SP/upload141.sh`: Client 9487507,
  Server-Pack 9487509 (`parentFileID` 9487507), beide um 7:39 Uhr freigegeben (Download-Link 307). Den Server-Pack auf
  CurseForge von Hand als Server Pack markieren.

### So wurde V1.4 gebaut (6.11.2026)
1. Beach Craft 3.1.0 hochgeladen (Datei 9474711), nach rund 15 Minuten freigegeben (Download-Link 307).
2. `python3 tools/mkpack.py V1.4 9429010 9474711` → Client-Pack (253 CurseForge-Mods), Server-Pack (211 Mods, 426 MB).
3. Wie ein Launcher installiert (alle 253 Mods von CurseForge, 0 Fehler), Client bis in eine neue Welt, Quest-Buch
   („0/217“ Pflicht-Quests), Mods geladen: raft 3.1.0+26.3, questsicons 1.1.0, tamagotchi 1.2.0, upgraded-iron-chests
   1.5.1. Server-Pack aus der Zip: 364 Mods, „Done“ nach 12 s, „15 chapters, 348 quests“, Floß-Strukturen per
   `/locate` gefunden. Im Log nur Umgebungs- und Erststart-Meldungen.
4. Client (9475197) und Server-Pack (9475219, `parentFileID`) hochgeladen.

### So wurde V1.3 gebaut (4.11.2026, Reihenfolge ist wichtig)
1. Beach Craft 3.0.0 hochgeladen (Datei 9431301) und die CurseForge-Prüfung abgewartet: Eine neue Datei ist erst nach
   rund 10 Minuten herunterladbar (der öffentliche Download-Link antwortet dann mit 307); erst dann darf ein Pack sie
   referenzieren.
2. Tamagotchi 1.2.0 direkt auf CurseForge hochgeladen (Datei 9431312). Der Weg über den Release-Workflow ging aus der
   Sitzung nicht (Tag-Push bricht ab, `workflow_dispatch` braucht den Workflow auf dem Default-Branch `main`).
   `pack/mods.json` zeigt jetzt auf 9431312.
3. `python3 tools/mkpack.py V1.3 9429010 9431301` – Quest Icons 1.1.0 ist 9429010; Tamagotchi kommt aus
   `pack/mods.json` (ein viertes Argument würde es überschreiben).
4. Wie ein Launcher installiert und getestet (unten), dann Client (9431378) und Server-Pack (9431379, mit
   `parentFileID`) hochgeladen. Ob das Server-Pack als Server Pack markiert ist, muss man auf CurseForge von Hand prüfen.

### Der Produktiv-Installationstest (`tools/prodtest`)
**Warum:** Der Client-Test in `tools/dctest` läuft in Loom, einer Entwicklungsumgebung. Er lässt z. B. Neruina weg
(dessen Test-Mixins in einer Dev-Umgebung werfen) und die reinen Server-Mods. Nur ein echter Launcher-Start zeigt, was
Spieler sehen.

1. **Installieren wie ein Launcher:** `python3 -I cf_install.py <Client-Datei> <Server-Datei>` lädt das Modpack-Zip
   von CurseForge, holt jede Manifest-Datei über Projekt- und Datei-ID, entpackt die Overrides nach `instance/` und
   schreibt `report.json` mit der sha1 jedes Jars. Die zwei Shaderpack-Zips gehören (wie bei der CurseForge-App) von
   `mods/` nach `shaderpacks/`.
2. **Client starten:** `launch.py` startet Minecraft 26.3 + Fabric Loader 0.20.1 produktiv (Classpath aus dem
   Fabric-Profil, Version-JSON und Assets aus dem Loom-Cache), unter Xvfb.
3. **Ansehen und klicken:** `shot.sh` macht Screenshots, `xin.py` sendet Mausbewegungen, Klicks und Tasten (XTEST),
   `xwin.py` ändert die Fenstergröße.
4. **Server-Pack** entpacken, `start.sh` einmal starten (EULA), `eula=true` setzen, neu starten.

**Checkliste vor jedem Pack-Upload** (Projektgedächtnis): installieren wie ein Launcher; Hauptmenü bei 854×480,
1366×768 und 1920×1080 ansehen und jeden Knopf klicken; Welt laden, Quest-Buch (J) öffnen; Server-Pack aus der Zip
starten.

**Was der Test in V1.1 fand (behoben in V1.2):** Menü zu groß für kleine Fenster (bei 854×480 war kein Knopf
klickbar, bei 1366×768 fehlte „Quit Game“); Mods- und Rent-a-Server-Knopf ohne Aktion; Ladebalken weiß; Start in der
Schulterkamera; JER scheitert an BetterNether-Biomen; Quests nannten REI. **Was er nicht fand:** den Klick-Fehler im
Quest-Buch (der Test öffnete das Buch, klickte aber keine Quest an) – den meldeten Spieler im Discord, siehe
[02](02_quest_icons.md#wie-es-zum-hotfix-102-kam).

---

## 9. Die Quests

### Wie die Quests entstehen
- Die Quests werden nicht von Hand geschrieben, sondern **erzeugt**: `python3 tools/dc_quests.py OUT_DIR` schreibt
  `data.snbt`, `chapter_groups.snbt`, `chapters/*.snbt` und `reward_tables/*.snbt`. Kapitel 6 kommt aus
  `dc_quests_raft.py`, der Tamagotchi-Pfad aus `dc_quests_pets.py`; `qlib.py` ist die kleine Bibliothek dazu.
- Ziel im Pack: `pack/overrides/config/questsicons/quests`. Für diese Doku wurde der Generator erneut in einen
  Testordner laufen gelassen – das Ergebnis ist **identisch** mit den Dateien im Repo.
- **Stabile IDs:** Jede Quest-ID ist ein FNV-1a-Hash von „Kapitel:Quest-Schlüssel“. Solange ein Schlüssel bleibt,
  bleibt der Fortschritt der Spieler. Belohnungen sind durchnummeriert; neue Belohnungen kommen ans Ende einer Liste
  (so konnte „Master of Dreams“ eine zweite Krone bekommen, die auch alte Spieler abholen können).
- **Prüfung:** `tools/qcheck.py` prüft jede Item-, Mob-, Advancement-, Struktur-, Biom- und Dimensions-ID gegen einen
  Registry-Dump des laufenden Packs, dazu Abhängigkeiten (keine Zyklen), doppelte IDs, übereinanderliegende Quests,
  Kisten-Tabellen und `&`-Zeichen, die Buchstaben fressen. Lauf für diese Doku gegen den V1.3-Dump
  (`$SP/v13/regdump3.json`): **„checked 328 quests in 14 chapters … 0 problems“**.
- **Erzählstimme:** Der **Dreamkeeper** spricht in lila Kursivschrift, Tipps stehen in Grau. Jede Quest erklärt, wie
  ihre Mod wirklich funktioniert. Zutaten des Dream Star sind mit „✦ Dream Star:“ markiert.
- **Buch-Einstellungen** (`data.snbt`): Titel „Dreamcraft – Quest Book“, Icon Quest Book, Standardform Kreis,
  Belohnungen pro Spieler (`default_reward_team: false`), Buch beim ersten Betreten (`give_book_on_first_join: true`).

### Die 14 Kapitel
| Gruppe | Kapitel | Quests | davon optional |
| --- | --- | --- | --- |
| ✦ The Dream | Prologue: A Strange Dream | 13 | 4 |
| ✦ The Dream | 1. The Settler | 18 | 7 |
| ✦ The Dream | 2. Into the Deep | 20 | 8 |
| ✦ The Dream | 3. Sparks of Industry | 36 | 10 |
| ✦ The Dream | 4. Paths of Power | 23 | 13 |
| ✦ The Dream | 5. Through the Fire | 15 | 5 |
| ✦ The Dream | 6. The Endless Sea | 81 | 16 |
| ✦ The Dream | 7. The End of the Dream | 15 | 6 |
| ✦ The Dream | Epilogue: Lucid Dreamer | 19 | 3 |
| ✦ Side Paths | Kitchen & Farm | 15 | 9 |
| ✦ Side Paths | Builder's Dream | 14 | 7 |
| ✦ Side Paths | Explorer's Atlas | 16 | 10 |
| ✦ Side Paths | Creatures & Companions | 16 | 12 |
| ✦ Side Paths | Tamagotchi | 27 | 15 |
| **Summe** | 14 Kapitel | **328** | 125 |

### Loot-Kisten in Dreamcraft
Die vier Loot Crates von Quest Icons würfeln diese Tabellen aus (Chance = Gewicht / Summe der Gewichte, aus dem
Generator berechnet):

**Common Crate** (`reward_tables/common_crate.snbt`, 16 Einträge):

| Item | Anzahl | Chance |
| --- | --- | --- |
| Bread | 8 | 12.7 % |
| Torch | 32 | 12.7 % |
| Steak | 6 | 9.5 % |
| Iron Ingot | 4 | 9.5 % |
| Coal | 16 | 9.5 % |
| Arrow | 24 | 6.3 % |
| Bone Meal | 16 | 6.3 % |
| Apple | 6 | 6.3 % |
| Leather | 6 | 5.1 % |
| Gold Ingot | 3 | 5.1 % |
| Emerald | 3 | 3.8 % |
| Lantern | 4 | 3.8 % |
| Rope *(Farmer's Delight)* | 12 | 3.2 % |
| Pet Kibble *(Tamagotchi)* | 8 | 2.5 % |
| Rope *(Beach Craft)* | 8 | 2.5 % |
| Name Tag | 1 | 1.3 % |

**Rare Crate** (`reward_tables/rare_crate.snbt`, 16 Einträge):

| Item | Anzahl | Chance |
| --- | --- | --- |
| Diamond | 2 | 11.2 % |
| Emerald | 8 | 11.2 % |
| Golden Apple | 2 | 9.0 % |
| Ender Pearl | 4 | 9.0 % |
| Block of Iron | 2 | 7.5 % |
| Bottle o' Enchanting | 16 | 7.5 % |
| Block of Gold | 1 | 6.0 % |
| Block of Lapis Lazuli | 2 | 6.0 % |
| Obsidian | 8 | 6.0 % |
| Saddle | 1 | 4.5 % |
| Name Tag | 2 | 4.5 % |
| Trial Key | 1 | 4.5 % |
| Ruby *(Jewelry (RPG Series))* | 2 | 3.7 % |
| Sapphire *(Jewelry (RPG Series))* | 2 | 3.7 % |
| Tamagotchi Heart *(Tamagotchi)* | 1 | 3.0 % |
| Titanium Ingot *(Beach Craft)* | 3 | 3.0 % |

**Epic Crate** (`reward_tables/epic_crate.snbt`, 15 Einträge):

| Item | Anzahl | Chance |
| --- | --- | --- |
| Diamond | 5 | 13.9 % |
| Bottle o' Enchanting | 48 | 11.1 % |
| Netherite Scrap | 1 | 9.3 % |
| Block of Emerald | 2 | 9.3 % |
| Totem of Undying | 1 | 7.4 % |
| Block of Diamond | 1 | 7.4 % |
| Shulker Shell | 2 | 7.4 % |
| Ancient Debris | 2 | 7.4 % |
| Nautilus Shell | 3 | 4.6 % |
| Ominous Trial Key | 1 | 4.6 % |
| Heart of the Sea | 1 | 3.7 % |
| Wither Skeleton Skull | 1 | 3.7 % |
| Netherite Upgrade | 1 | 3.7 % |
| Ancient Crystal *(Beach Craft)* | 1 | 3.7 % |
| Enchanted Golden Apple | 1 | 2.8 % |

**Legendary Crate** (`reward_tables/legendary_crate.snbt`, 11 Einträge):

| Item | Anzahl | Chance |
| --- | --- | --- |
| Netherite Ingot | 2 | 14.6 % |
| Totem of Undying | 2 | 14.6 % |
| Block of Diamond | 4 | 14.6 % |
| Enchanted Golden Apple | 2 | 12.2 % |
| Netherite Upgrade | 2 | 9.8 % |
| Elytra | 1 | 7.3 % |
| Nether Star | 1 | 7.3 % |
| Dragon's Breath | 8 | 6.1 % |
| Beacon | 1 | 4.9 % |
| Music Disc | 1 | 4.9 % |
| Heavy Core | 1 | 3.7 % |

### Alle Quests, Kapitel für Kapitel
Die Tabellen sind direkt aus dem Generator erzeugt. Lesehilfe: **Haben** = Items im Inventar haben, **Abgeben** =
Items werden über „Submit“ abgegeben, **Häkchen** = Knopf „Done!“, **Fortschritt** = Advancement, **Ansehen** = einen
Block oder Mob eine Weile anschauen. Kursiv in Klammern steht die Mod des Items. Quests ohne Aufgabe schließen sich
selbst ab, sobald ihre Voraussetzungen erledigt sind. Die Titel sind die englischen Namen aus dem Spiel.

### Prologue: A Strange Dream

*You fell asleep... and woke up somewhere else.* – Gruppe „✦ The Dream“, Datei `chapters/prologue.snbt`, **13 Quests**, davon 4 optional.

Der Einstieg. Der **Dreamkeeper** begrüßt dich und erklärt das Quest-Buch (J, Claim). Danach die ersten Schritte, jeweils mit dem Mod, der dabei hilft: Holz (FallingTree), Werkbank (JEI: R = Rezept, U = Verwendung), Steinzeit (Jade), Essen (AppleSkin), Bett, Lagerfeuer (Healing Campfire), Tragen (Carry On), Karte (Xaero, Ping Wheel), Rucksack (Traveler's Backpack) und Eisen. „The Dream Calls“ schließt sich selbst ab und öffnet die übrigen Kapitel. Die erste Quest („I am ready to dream“) war die, die vor dem Hotfix 1.0.2 nicht anklickbar war.

| # | Quest | Aufgabe | Belohnung |
| --- | --- | --- | --- |
| 1 | A Strange Dream | Häkchen: „I am ready to dream“ | 25 XP, 6× Bread |
| 2 | Punch a Tree | Haben: 16× beliebige Stämme | 4× Apple |
| 3 | The First Workbench | Haben: Crafting Table | 16× Stick |
| 4 | Stone Age | Haben: 32× Cobblestone + Haben: Stone Pickaxe | 16× Torch |
| 5 | Carry On *(optional)* | Häkchen: „I carried something“ | 30 XP |
| 6 | Hunger Pangs | Haben: 8× beliebiges Essen | Flint Knife |
| 7 | A Place to Sleep | Haben: ein beliebiges Bett | 3× Lantern |
| 8 | A Warm Fire *(optional)* | Haben: Campfire | 4× Cooked Chicken |
| 9 | Survive the Night | Besiegen: 5× Untote (beliebige) | 3× Iron Ingot, 50 XP |
| 10 | Where Am I? *(optional)* | Häkchen setzen | Common Loot Crate |
| 11 | Pack Your Bags *(optional)* | Haben: ein Traveler's Backpack | 60 XP |
| 12 | Iron Will | Haben: 12× Eisenbarren | 2× Common Loot Crate |
| 13 | The Dream Calls | – (fertig, sobald die Voraussetzungen erledigt sind) | Rare Loot Crate, 100 XP |

### 1. The Settler

*A home, a farm and a full belly.* – Gruppe „✦ The Dream“, Datei `chapters/settler.snbt`, **18 Quests**, davon 7 optional.

Haus, Hof und Küche: Farmer's Delight (Schneidebrett, Kochtopf, Herd, Rich Soil), RightClickHarvest, die Gießkanne aus Additional Additions, Farming for Blockheads (Futtertrog, Markt, Hühnernest), Mob Lassos, Villager In A Bucket und Trading Post, neue Berufe (More Villagers), Macaw's-Möbel, Waystones und die Mehrblock-Küche von Cooking for Blockheads.

| # | Quest | Aufgabe | Belohnung |
| --- | --- | --- | --- |
| 1 | A Home in the Dream | – (fertig, sobald die Voraussetzungen erledigt sind) | 20 XP |
| 2 | Till the Soil | Haben: eine beliebige Hacke + Haben: 16× Wheat | 16× Bone Meal |
| 3 | Watering Can *(optional)* | Haben: Watering Can *(Additional Additions)* | 16× Bone Meal |
| 4 | Wild Crops | Haben: 4× Cabbage *(Farmer's Delight)* + Haben: 4× Onion *(Farmer's Delight)* | 4× Rice |
| 5 | Knife and Board | Haben: Cutting Board *(Farmer's Delight)* + Haben: ein beliebiges Messer | 4× Tomato Seeds |
| 6 | The Cooking Pot | Haben: Cooking Pot *(Farmer's Delight)* + Haben: Stove *(Farmer's Delight)* | 4× Dumplings |
| 7 | Rich Soil *(optional)* | Haben: 4× Organic Compost *(Farmer's Delight)* | 8× Rich Soil |
| 8 | A Feast for Friends *(optional)* | Haben: Roast Chicken *(Farmer's Delight)* | Common Loot Crate |
| 9 | Animal Husbandry | Haben: Feeding Trough *(Farming for Blockheads)* | 2× Lead, 16× Wheat |
| 10 | The Market | Haben: Market *(Farming for Blockheads)* | 6× Emerald |
| 11 | Chicken Nest *(optional)* | Haben: Chicken Nest *(Farming for Blockheads)* | 16× Wheat Seeds |
| 12 | Catch Them All *(optional)* | Haben: Golden Lasso *(Mob Lassos)* | 8× Golden Carrot |
| 13 | A Villager in a Bucket | Haben: Villager In A Bucket *(Villager In A Bucket)* + Haben: Trading Post *(Trading Post)* | 12× Emerald |
| 14 | New Jobs in Town *(optional)* | Häkchen: „A villager took a new job“ | 8× Emerald |
| 15 | Home Sweet Home | Häkchen: „My house is built“ | 6× Lantern, Common Loot Crate |
| 16 | Waystones | Haben: Warp Stone *(Waystones)* | 3× Return Scroll |
| 17 | A Proper Kitchen *(optional)* | Haben: Cooking Table *(Cooking for Blockheads)* | Cooking for Blockheads I |
| 18 | Settled In | Haben: 16× Steak | Rare Loot Crate, 150 XP |

### 2. Into the Deep

*Ores, storage and the magic of enchanting.* – Gruppe „✦ The Dream“, Datei `chapters/deep.snbt`, **20 Quests**, davon 8 optional.

Bergbau, Lager und Verzaubern: Kohle, Kupfer, Gold, Necoium (Mythic Upgrades), Tiefenschiefer, Hämmer (JustHammers), Diamanten, Magnete (Simple Magnets), Magnum Torch, Tom's Simple Storage samt Crafting Terminal, Storage Drawers, Verzaubern mit Easy Magic und dem Enchanting Infuser, Easy Anvils, XP Storage, Better Archeology und Lootr.

| # | Quest | Aufgabe | Belohnung |
| --- | --- | --- | --- |
| 1 | Into the Deep | Haben: Iron Pickaxe | 32× Torch |
| 2 | Fuel for the Fire | Haben: 32× Coal | 2× Furnace |
| 3 | Copper Shine | Haben: 24× Kupferbarren | 40 XP |
| 4 | Gold Rush | Haben: 12× Goldbarren | 6× Golden Carrot |
| 5 | Necoium *(optional)* | Haben: 4× Necoium Ingot *(Mythic Upgrades)* | 80 XP |
| 6 | Deepslate | Haben: 64× Cobbled Deepslate | 4× Iron Ingot |
| 7 | Smash It | Haben: Iron Hammer *(Just Hammers)* | 3× Iron Ingot |
| 8 | Diamonds! | Haben: 5× Diamanten | Rare Loot Crate |
| 9 | Magnetic Personality *(optional)* | Haben: Magnet *(Simple Magnets)* | 50 XP |
| 10 | Keep the Dark Away *(optional)* | Haben: Diamond Magnum Torch *(Magnum Torch)* | Common Loot Crate |
| 11 | Organized Chaos | Haben: Inventory Connector *(Tom's Simple Storage Mod)* + Haben: Storage Terminal *(Tom's Simple Storage Mod)* | 16× Inventory Cable |
| 12 | Crafting Terminal *(optional)* | Haben: Crafting Terminal *(Tom's Simple Storage Mod)* | 16× Inventory Cable |
| 13 | Drawers *(optional)* | Haben: beliebige Schubladen (Storage Drawers) + Haben: Drawer Controller *(Storage Drawers)* | 2× Storage Upgrade (III) |
| 14 | Enchanted | Haben: Enchanting Table + Haben: 15× Bookshelf | 32× Lapis Lazuli |
| 15 | The Enchanting Infuser | Haben: Enchanting Infuser *(Enchanting Infuser)* | 10 Level |
| 16 | A Kinder Anvil *(optional)* | Haben: Anvil | 8× Bottle o' Enchanting |
| 17 | A Book of Experience *(optional)* | Haben: XP Book *(XP Storage)* | 200 XP |
| 18 | Dig Up the Past *(optional)* | Haben: Brush + Haben: Archeology Table *(Better Archeology)* | Common Loot Crate |
| 19 | Loot for Everyone | Struktur: „Explore a mineshaft“ | Rare Loot Crate |
| 20 | Master of the Deep | Haben: Diamond Pickaxe | 2× Rare Loot Crate, 300 XP |

### 3. Sparks of Industry

*Machines, power and automation.* – Gruppe „✦ The Dream“, Datei `chapters/industry.snbt`, **36 Quests**, davon 10 optional.

Das Technik-Kapitel, seit V1.3 mit 36 Quests der ganze Weg durch **Tech Reborn**: Gummibäume, Refined Iron, Schaltkreise, Maschinenrahmen, Generator und Kabel, Elektroofen, Erzverdopplung, Solarpanel, Battery Box und größere Speicher, Legierungen, Bohrer und Kettensäge, dann die Großmaschinen (Industrial Grinder, Industrial Blast Furnace, Assembling Machine, Chemical Reactor), Iridium, Implosion Compressor, Lapotron Crystal und am Ende der **Lapotronic Energy Orb** (Dream-Star-Zutat). Daneben: Quarry Plus (Additional Enchanted Miner), Quarry Reborn, Item Collectors, Trash Cans, Copper Hopper, Chunk Loaders, Moving Elevators, Tesseract, Wireless Chargers und die Platten von Dark Utilities.

| # | Quest | Aufgabe | Belohnung |
| --- | --- | --- | --- |
| 1 | Sparks of Industry | Haben: 32× Eisenbarren | Tech Reborn Manual |
| 2 | Rubber Trees | Haben: Treetap *(Tech Reborn)* + Haben: 8× Sap *(Tech Reborn)* | 4× Rubber Sapling |
| 3 | Refined Iron | Haben: 16× Refined Iron Ingot *(Tech Reborn)* | 2× Block of Coal |
| 4 | Electronic Circuits | Haben: 4× Electronic Circuit *(Tech Reborn)* | 32× Redstone Dust |
| 5 | Machine Frame | Haben: 2× Basic Machine Frame *(Tech Reborn)* | 8× Refined Iron Ingot |
| 6 | Let There Be Power | Haben: Generator *(Tech Reborn)* | 16× Insulated Copper Cable |
| 7 | Electric Furnace | Haben: Electric Furnace *(Tech Reborn)* | 80 XP |
| 8 | Ore Doubling | Haben: Grinder *(Tech Reborn)* | 16× Raw Iron |
| 9 | Free Energy | Haben: 2× Basic Solar Panel *(Tech Reborn)* | Red Cell Battery |
| 10 | Battery Bank | Haben: Battery Box *(Tech Reborn)* | 100 XP |
| 11 | Bigger Batteries *(optional)* | Haben: MFE *(Tech Reborn)* | 150 XP |
| 12 | Alloys | Haben: Alloy Smelter *(Tech Reborn)* | 16× Refined Iron Ingot |
| 13 | Power Tools *(optional)* | Haben: Basic Drill *(Tech Reborn)* + Haben: Basic Chainsaw *(Tech Reborn)* | Red Cell Battery |
| 14 | Let the Machines Dig | Haben: Quarry Plus *(QuarryPlus)* + Haben: 4× Marker Plus *(QuarryPlus)* | Rare Loot Crate |
| 15 | Quarry Reborn *(optional)* | Haben: Quarry *(Industrial Quarry Mod)* | 16× Quarry Tube |
| 16 | Item Collectors *(optional)* | Haben: Basic Item Collector *(Item Collectors)* | 2× Hopper |
| 17 | Take Out the Trash *(optional)* | Haben: Item Trash Can *(Trash Cans)* | 60 XP |
| 18 | Copper Hoppers *(optional)* | Haben: 4× Copper Hopper *(Copper Hopper)* | 16× Copper Ingot |
| 19 | Never Sleeping | Haben: Single Chunk Loader *(Chunk Loaders)* | Rare Loot Crate |
| 20 | Going Up *(optional)* | Haben: 2× Elevator Controller *(Moving Elevators)* | 100 XP |
| 21 | Tesseract *(optional)* | Haben: 2× Tesseract *(Tesseract)* | 150 XP |
| 22 | Wireless Charging *(optional)* | Haben: Basic Wireless Player Charger *(Wireless Chargers)* | 120 XP |
| 23 | Plates of Power *(optional)* | Haben: 4× Vector Plate *(DarkUtilities)* | 8× Blank Plate |
| 24 | The Dream Never Sleeps | Haben: Industrial Centrifuge *(Tech Reborn)* | Epic Loot Crate, 400 XP |
| 25 | Squeeze and Extract | Haben: Compressor *(Tech Reborn)* + Haben: Extractor *(Tech Reborn)* | 8× Refined Iron Ingot |
| 26 | Advanced Circuits | Haben: 4× Advanced Circuit *(Tech Reborn)* | 16× Glowstone Dust |
| 27 | Industrial Grinder | Haben: Industrial Grinder *(Tech Reborn)* | 8× Standard Machine Casing |
| 28 | Industrial Blast Furnace | Haben: Industrial Blast Furnace *(Tech Reborn)* | 4× Cupronickel Heating Coil |
| 29 | The Assembling Machine | Haben: Assembling Machine *(Tech Reborn)* | 200 XP |
| 30 | Chemical Reactor | Haben: Chemical Reactor *(Tech Reborn)* + Haben: 2× Synthetic Redstone Crystal *(Tech Reborn)* | 4× Block of Redstone |
| 31 | Energy Crystal | Haben: Energy Crystal *(Tech Reborn)* | 250 XP |
| 32 | Iridium | Haben: 4× Raw Iridium *(Tech Reborn)* | Rare Loot Crate |
| 33 | Implosion Compressor | Haben: Implosion Compressor *(Tech Reborn)* + Haben: Iridium Alloy Plate *(Tech Reborn)* | 16× TNT |
| 34 | Industrial Circuits | Haben: 2× Industrial Circuit *(Tech Reborn)* | 250 XP |
| 35 | Lapotron Crystal | Haben: Lapotron Crystal *(Tech Reborn)* | Epic Loot Crate |
| 36 | Lapotronic Energy Orb | Haben: Lapotronic Energy Orb *(Tech Reborn)* | Legendary Loot Crate, 500 XP |

### 4. Paths of Power

*Wizard, paladin, archer or rogue?* – Gruppe „✦ The Dream“, Datei `chapters/power.snbt`, **23 Quests**, davon 13 optional.

Klassen und Magie der RPG Series: Spell Binding Table und Zauberbücher (Spell Engine), die Wege des Magiers, Paladins, Bogenschützen und Schurken mit Rüstungen, die vier **Netherit-Stäbe** (einer davon ist Dream-Star-Zutat), Runes, Jewelry, Relics, Arsenal und die epischen Rüstungen von Armory.

| # | Quest | Aufgabe | Belohnung |
| --- | --- | --- | --- |
| 1 | Paths of Power | Häkchen: „Show me the paths“ | 50 XP |
| 2 | The Spell Binding Table | Haben: Spell Binding Table *(Spell Engine)* | 32× Lapis Lazuli, 5 Level |
| 3 | A Book of Spells *(optional)* | Haben: ein beliebiges Zauberbuch | 16× Lapis Lazuli, 5 Level |
| 4 | Path of the Wizard | Haben: Arcane Staff *(Wizards (RPG Series))* | Arcane Wand |
| 5 | Robes of Power *(optional)* | Haben: Arcane Hat *(Wizards (RPG Series))* + Haben: Arcane Robe Top *(Wizards (RPG Series))* + Haben: Arcane Robe Bottom *(Wizards (RPG Series))* + Haben: Arcane Boots *(Wizards (RPG Series))* | 16× Amethyst Shard |
| 6 | Fire and Frost *(optional)* | Haben: Fire Staff *(Wizards (RPG Series))* + Haben: Frost Staff *(Wizards (RPG Series))* | Rare Loot Crate |
| 7 | Path of the Paladin | Haben: Monk Workbench *(Paladins & Priests (RPG Series))* + Haben: Iron Claymore *(Paladins & Priests (RPG Series))* | Golden Apple |
| 8 | Crusader Plate *(optional)* | Haben: Crusader Chestplate *(Paladins & Priests (RPG Series))* | Iron Kite Shield |
| 9 | Path of the Archer | Haben: Archery Artisan Table *(Archers (RPG Series))* + Haben: Composite Longbow *(Archers (RPG Series))* | 64× Arrow |
| 10 | Ranger Gear *(optional)* | Haben: Archer Tunic *(Archers (RPG Series))* | Auto-Fire Hook |
| 11 | Path of the Rogue | Haben: Arms Station *(Rogues & Warriors (RPG Series))* + Haben: Iron Dagger *(Rogues & Warriors (RPG Series))* | 6× Iron Ingot |
| 12 | Assassin or Berserker *(optional)* | Haben: Assassin Tunic *(Rogues & Warriors (RPG Series))* | Iron Sickle |
| 13 | Netherite Mastery | Haben: Netherite Upgrade | 4× Diamond |
| 14 | Netherite Arcane Staff *(optional)* | Haben: Netherite Arcane Staff *(Wizards (RPG Series))* | Rare Loot Crate |
| 15 | Netherite Fire Staff *(optional)* | Haben: Netherite Fire Staff *(Wizards (RPG Series))* | Rare Loot Crate |
| 16 | Netherite Frost Staff *(optional)* | Haben: Netherite Frost Staff *(Wizards (RPG Series))* | Rare Loot Crate |
| 17 | Netherite Holy Staff *(optional)* | Haben: Netherite Holy Staff *(Paladins & Priests (RPG Series))* | Rare Loot Crate |
| 18 | Runes | Haben: Rune Crafting Altar *(Runes)* + Haben: Rune Pouch *(Runes)* | 16× Arcane Rune |
| 19 | Gems and Jewelry | Haben: Jeweler's Kit *(Jewelry (RPG Series))* + Haben: Ruby *(Jewelry (RPG Series))* | Gold Ring |
| 20 | Relics *(optional)* | Haben: ein beliebiges Relikt (Relics) | Rare Loot Crate |
| 21 | Legendary Arsenal *(optional)* | Haben: Cataclysm's Edge *(Arsenal (RPG Series))* | Epic Loot Crate |
| 22 | Epic Armor *(optional)* | Haben: Smithing Template *(Armory (RPG Series))* | Epic Loot Crate |
| 23 | Awakened Power | XP: 20 Level | Epic Loot Crate, Wahl: Ruby Ring / Sapphire Ring / Jade Ring / Citrine Ring |

### 5. Through the Fire

*The burning layer of the Dream.* – Gruppe „✦ The Dream“, Datei `chapters/nether.snbt`, **15 Quests**, davon 5 optional.

Der Nether mit BetterNether: Quarz und Gold, Nether-Rubine, Festung, Tränke, die neuen Bewohner (z. B. Nagas), Bastion, Nether-Stadt, antiker Schrott und Netherit, Advanced Netherite, der Ember Pup aus Tamagotchi und die Wither-Schädel.

| # | Quest | Aufgabe | Belohnung |
| --- | --- | --- | --- |
| 1 | Through the Fire | Haben: 10× Obsidian + Haben: Flint and Steel | 8× Golden Carrot |
| 2 | Into the Nether | Dimension: „Enter the Nether“ | 100 XP |
| 3 | Quartz and Gold | Haben: 32× Nether Quartz + Haben: Golden Helmet | 8× Gold Ingot |
| 4 | Nether Rubies *(optional)* | Haben: 4× Nether Ruby *(Better Nether)* | 120 XP |
| 5 | The Fortress | Struktur: „Find a nether fortress“ + Haben: 8× Blaze Rod | Rare Loot Crate |
| 6 | Potion Master | Haben: Brewing Stand + Haben: 8× Nether Wart | 16× Glass Bottle |
| 7 | Strange Locals *(optional)* | Besiegen: Naga | Rare Loot Crate |
| 8 | Bastion Remnant | Struktur: „Find a bastion“ | Rare Loot Crate |
| 9 | A City in the Fire *(optional)* | Struktur: „Find a nether city“ | Epic Loot Crate |
| 10 | Ancient Debris | Haben: 4× Ancient Debris | 16× Gold Ingot |
| 11 | Netherite | Haben: Netherite Ingot | Netherite Upgrade |
| 12 | Advanced Netherite *(optional)* | Haben: Netherite-Diamond Ingot *(Advanced Netherite)* | Epic Loot Crate |
| 13 | A Friend in the Flames *(optional)* | Ansehen: „Spot an Ember Pup“ | 4× Ember Jerky |
| 14 | Skulls of the Wither | Haben: 3× Wither Skeleton Skull | Rare Loot Crate |
| 15 | Forged in Fire | Haben: 12× Ender Pearl | Epic Loot Crate, 400 XP |

### 6. The Endless Sea

*A drowned dream: rafts, reefs and wrecks.* – Gruppe „✦ The Dream“, Datei `chapters/sea.snbt`, **81 Quests**, davon 16 optional.

Das Beach-Craft-Kapitel, für Beach Craft 3.0 neu geschrieben (81 Quests): der Weg zum Portal (Ancient Broken Ring, Crystal, Energy, Treibholz, Energy Staff, Rahmen), das Seafarer's Almanac und das Expedition Journal, Überleben auf dem Floß (Seil, Fundamente, Hai, Plastic Hook, Item Catcher, Receiver, Frischwasser, Grill, Floß-Farm, Ananas), die **ganze Story als Fortschritts-Quests** in der Reihenfolge ihrer Kapitel, Bauen, Titan, Energie, Boote und das Expedition Raft mit Upgrades, Tauchen und die Nebenorte und Kreaturen. Das **Heart of the Tide** führt zum Dream Star. Die Quest-Titel sind spoilerarm, die Aufgaben nennen aber die Story-Orte.

> ⚠️ **Spoiler-Warnung:** Die Aufgaben dieses Kapitels nennen die Story-Orte und den Endgegner von Beach Craft 3.0. Wer sich überraschen lassen will, überspringt die Tabelle.

| # | Quest | Aufgabe | Belohnung |
| --- | --- | --- | --- |
| 1 | The Endless Sea | Haben: Fishing Rod | 6× Raw Cod |
| 2 | Ancient Broken Ring | Haben: Ancient Broken Ring *(Beach Craft)* | 2× Empty Map |
| 3 | Ancient Crystal | Haben: Ancient Crystal *(Beach Craft)* | 80 XP |
| 4 | Ancient Energy | Haben: 3× Ancient Energy *(Beach Craft)* | 80 XP |
| 5 | Driftwood | Haben: 12× Driftwood Log *(Beach Craft)* | 16× Bone Meal |
| 6 | The Energy Staff | Haben: Energy Staff *(Beach Craft)* | 8× Glowstone Dust |
| 7 | Portal Frames | Haben: 10× Driftwood Portal Frame *(Beach Craft)* | 100 XP |
| 8 | Beyond the Horizon | Dimension: „Enter the Endless Sea“ | 8× Rope, 8× Raft Foundation |
| 9 | The Castaway | Fortschritt: „Find the Expedition Journal“ | Seafarer's Almanac, 100 XP |
| 10 | Keeper of the Light | Fortschritt: „Reach the Old Lighthouse“ | Common Loot Crate, 100 XP |
| 11 | Saltmere | Fortschritt: „Visit Saltmere“ | Common Loot Crate, 150 XP |
| 12 | The Coral Sigil | Fortschritt: „Take the Coral Sigil“ | 200 XP |
| 13 | Deep Science | Fortschritt: „Dive to Helix Research Station“ | Rare Loot Crate, 200 XP |
| 14 | The Pearl Sigil | Fortschritt: „Recover the Pearl Sigil“ | 250 XP |
| 15 | The Drowned City | Fortschritt: „Explore Port Solace“ | Rare Loot Crate, 250 XP |
| 16 | The Storm Sigil | Fortschritt: „Claim the Storm Sigil“ | 300 XP |
| 17 | Through Fire | Fortschritt: „Enter the Ashen Forge“ | Rare Loot Crate, 300 XP |
| 18 | The Ember Sigil | Fortschritt: „Carry the Ember Sigil out“ | 350 XP |
| 19 | The Coral Temple | Fortschritt: „Find the Coral Temple“ | Epic Loot Crate, 350 XP |
| 20 | The Tidewarden Key | Fortschritt: „Forge the Tidewarden Key“ | 400 XP |
| 21 | The Abyssal Sanctum | Fortschritt: „Reach the Abyssal Sanctum“ | Epic Loot Crate, 400 XP |
| 22 | The Leviathan | Fortschritt: „Defeat the Leviathan“ | Legendary Loot Crate, 20 Level |
| 23 | Heart of the Tide | Haben: Heart of the Tide *(Beach Craft)* | Epic Loot Crate, 500 XP |
| 24 | Tidebreaker *(optional)* | Haben: Tidebreaker *(Beach Craft)* | Epic Loot Crate |
| 25 | Master of the Sea | Haben: Raft Flag *(Beach Craft)* | Epic Loot Crate, 400 XP |
| 26 | The Seafarer's Almanac | Haben: Seafarer's Almanac *(Beach Craft)* | 50 XP, 3× Fresh Water |
| 27 | Rope | Haben: 8× Rope *(Beach Craft)* | 8× String |
| 28 | Expand the Raft | Haben: 32× Raft Foundation *(Beach Craft)* | 16× Palm Thatch |
| 29 | Shark Proof | Haben: 8× Reinforced Foundation *(Beach Craft)* | 6× Scrap Metal |
| 30 | Bruce | Besiegen: Bruce the Shark | 4× Cooked Shark Meat, Rare Loot Crate |
| 31 | Hammerhead *(optional)* | Besiegen: Hammerhead Shark | Rare Loot Crate |
| 32 | Shark Trophy *(optional)* | Haben: Shark Jaw Trophy *(Beach Craft)* | 100 XP |
| 33 | Plastic Hook | Haben: Plastic Hook *(Beach Craft)* | 6× Scrap Metal |
| 34 | Item Catcher | Haben: Item Catcher *(Beach Craft)* + Haben: Item Catcher Net *(Beach Craft)* | 8× Plastic |
| 35 | Receiver | Haben: Receiver *(Beach Craft)* | 150 XP |
| 36 | Driftwood Ahoy! | Haben: 16× Driftwood Log *(Beach Craft)* | Rare Loot Crate |
| 37 | Fresh Water | Haben: Water Purifier *(Beach Craft)* + Haben: 3× Fresh Water *(Beach Craft)* | 8× Glass Bottle |
| 38 | Simple Grill | Haben: Simple Grill *(Beach Craft)* | 8× Raw Cod |
| 39 | A Floating Farm | Haben: 4× Crop Plot *(Beach Craft)* + Haben: Scarecrow *(Beach Craft)* | 4× Coconut |
| 40 | Pineapples | Haben: 4× Pineapple *(Beach Craft)* | 2× Pineapple Crown |
| 41 | Island Drinks *(optional)* | Haben: Coconut Milk *(Beach Craft)* + Haben: Pina Colada *(Beach Craft)* | Common Loot Crate |
| 42 | Beach Builder | Haben: 16× Weathered Planks *(Beach Craft)* + Haben: 16× Teak Planks *(Beach Craft)* | 16× Bone Meal |
| 43 | Coral and Tidestone | Haben: 16× Coral Stone Bricks *(Beach Craft)* + Haben: 16× Tidestone Bricks *(Beach Craft)* + Haben: 4× Aqua Sea Glass *(Beach Craft)* | 16× Prismarine Shard |
| 44 | Island Lights | Haben: 4× Red Paper Lantern *(Beach Craft)* + Haben: 4× Warm String Lights *(Beach Craft)* + Haben: Hammock *(Beach Craft)* | 8× Rope |
| 45 | Pirate Style *(optional)* | Haben: Ship Cannon *(Beach Craft)* + Haben: 8× Cannonball *(Beach Craft)* + Haben: Treasure Chest *(Beach Craft)* | 8× Gunpowder |
| 46 | Steel and City *(optional)* | Haben: 2× Porthole *(Beach Craft)* + Haben: 4× Catwalk *(Beach Craft)* | 8× Scrap Metal |
| 47 | An Aquarium *(optional)* | Haben: Aquarium *(Beach Craft)* | Common Loot Crate |
| 48 | Titanium | Haben: 12× Titanium Ingot *(Beach Craft)* | Rare Loot Crate |
| 49 | Titanium Armor *(optional)* | Haben: Titanium Helmet *(Beach Craft)* + Haben: Titanium Chestplate *(Beach Craft)* + Haben: Titanium Leggings *(Beach Craft)* + Haben: Titanium Boots *(Beach Craft)* | Epic Loot Crate |
| 50 | Sun Power | Haben: Makeshift Solar Panel *(Beach Craft)* + Haben: Makeshift Battery *(Beach Craft)* | 16× Copper Cable |
| 51 | Wind Turbine | Haben: Wind Turbine *(Beach Craft)* | 2× Circuit Board |
| 52 | Raft Quarry *(optional)* | Haben: Quarry *(Beach Craft)* | Epic Loot Crate |
| 53 | Small Boats | Haben: Paddle *(Beach Craft)* | 60 XP |
| 54 | The Expedition Raft | Haben: Expedition Raft *(Beach Craft)* + Fortschritt: „Take the helm“ | Seafarer's Almanac, 150 XP |
| 55 | Raft Sail | Haben: Raft Sail *(Beach Craft)* | 8× Rope |
| 56 | Raft Engine | Haben: Raft Engine *(Beach Craft)* | 4× Block of Coal |
| 57 | Anchor and Cargo | Haben: Raft Anchor *(Beach Craft)* + Haben: Raft Cargo Crate *(Beach Craft)* | Rare Loot Crate |
| 58 | Raft Lanterns *(optional)* | Haben: Raft Lanterns *(Beach Craft)* | 100 XP |
| 59 | Diving Helmet | Haben: Diving Helmet *(Beach Craft)* | Seafarer's Almanac, 100 XP |
| 60 | Deep Breath | Haben: Oxygen Tank *(Beach Craft)* + Fortschritt: „Wear helmet and tank“ | 150 XP |
| 61 | Wetsuit and Flippers | Haben: Wetsuit *(Beach Craft)* + Haben: Flippers *(Beach Craft)* | 16× Dried Kelp |
| 62 | Air Compressor | Haben: Air Compressor *(Beach Craft)* | 150 XP |
| 63 | Helmet Lamp | Besiegen: Anglerfish + Häkchen: „My helmet has a lamp“ | Rare Loot Crate |
| 64 | Harpoon Gun | Haben: Harpoon Gun *(Beach Craft)* + Haben: 8× Harpoon *(Beach Craft)* | 8× Harpoon |
| 65 | Deep Diver *(optional)* | Haben: Sea Scooter *(Beach Craft)* + Haben: Titanium Oxygen Tank *(Beach Craft)* | Epic Loot Crate |
| 66 | Sunken Ruins | Struktur: „Find sunken ruins“ | Common Loot Crate |
| 67 | The Broken Freighter | Struktur: „Explore a cargo ship wreck“ | Rare Loot Crate |
| 68 | Lost Flight *(optional)* | Struktur: „Find a sunken plane“ | Rare Loot Crate |
| 69 | Ghost Ship | Fortschritt: „Explore a galleon wreck“ + Fortschritt: „Find a pirate gold coin“ | Rare Loot Crate |
| 70 | Saltjaw's Gold | Fortschritt: „Find the pirate cove“ | Epic Loot Crate, 9× Gold Coin |
| 71 | Rusted Giant | Fortschritt: „Climb aboard a rig“ | Rare Loot Crate |
| 72 | Cold Outpost *(optional)* | Struktur: „Find an iceberg outpost“ | Rare Loot Crate |
| 73 | Songs of the Sea *(optional)* | Haben: Lofi Beat Music Disc *(Beach Craft)* + Haben: Crystal Castles Music Disc *(Beach Craft)* + Haben: Some Game Music Disc *(Beach Craft)* | Epic Loot Crate |
| 74 | Crab Dinner | Ansehen: „Watch a crab“ + Fortschritt: „Eat a cooked crab claw“ | Seafarer's Almanac, 4× Cooked Crab Claw |
| 75 | Seagulls | Ansehen: „Watch a seagull“ | 8× Feather |
| 76 | Penguins on Ice *(optional)* | Ansehen: „Watch a penguin“ | 8× Raw Cod |
| 77 | Sea Otters | Ansehen: „Watch a sea otter“ | 4× Seashell |
| 78 | Reef Life | Ansehen: „Watch a manta ray“ + Ansehen: „Spot a moray eel“ | 2× Pearl |
| 79 | Jellyfish *(optional)* | Ansehen: „Watch a jellyfish“ | 4× Slimeball |
| 80 | Whale Watcher | Fortschritt: „Watch a whale through a spyglass“ | Rare Loot Crate |
| 81 | Cursed Crew | Besiegen: 3× Drowned Corsair | 6× Gold Coin |

### 7. The End of the Dream

*Find the stronghold. Face the dragon.* – Gruppe „✦ The Dream“, Datei `chapters/end.snbt`, **15 Quests**, davon 6 optional.

Augen des Enders, Festung, Endportal, der Drache („The Last Nightmare“), das Drachenei, die äußeren Inseln mit BetterEnd (End Stone Smelter, Terminite, Aeternium, ewige Portale), Endstadt, Elytren, der Drachenkopf am End-Schiff, Shulker-Kisten (Easy Shulker Boxes) und das Void Kitten aus Tamagotchi.

| # | Quest | Aufgabe | Belohnung |
| --- | --- | --- | --- |
| 1 | Eyes of Ender | Haben: 12× Eye of Ender | 4× Ender Pearl |
| 2 | The Stronghold | Struktur: „Find the stronghold“ | Rare Loot Crate |
| 3 | The End Portal | Dimension: „Enter the End“ | 200 XP |
| 4 | The Last Nightmare | Besiegen: Ender Dragon | Legendary Loot Crate, 30 Level |
| 5 | The Dragon Egg *(optional)* | Haben: Dragon Egg | Epic Loot Crate |
| 6 | The Outer Islands | Biom: „Visit the Foggy Mushroomland“ | Rare Loot Crate |
| 7 | Metals of the End | Haben: End Stone Smelter *(Better End)* + Haben: 4× Terminite Ingot *(Better End)* | Rare Loot Crate |
| 8 | Aeternium *(optional)* | Haben: Aeternium Ingot *(Better End)* | Epic Loot Crate |
| 9 | On Eternal Paths *(optional)* | Fortschritt: „Discover an eternal portal“ | Epic Loot Crate |
| 10 | End City | Struktur: „Find an End city“ + Haben: 4× Shulker Shell | Epic Loot Crate |
| 11 | Wings | Haben: Elytra | 32× Firework Rocket |
| 12 | A Dragon's Head *(optional)* | Haben: Dragon Head | Rare Loot Crate |
| 13 | Boxes in Boxes *(optional)* | Haben: Shulker Box | 2× Shulker Shell |
| 14 | A Kitten from the Void *(optional)* | Ansehen: „Spot a Void Kitten“ | 4× Fish Crackers |
| 15 | The Dream Is Free | – (fertig, sobald die Voraussetzungen erledigt sind) | Legendary Loot Crate, 1000 XP |

### Epilogue: Lucid Dreamer

*For those who never want to wake up.* – Gruppe „✦ The Dream“, Datei `chapters/epilogue.snbt`, **19 Quests**, davon 3 optional.

Für alle, die nie aufwachen wollen: Wither, Leuchtfeuer, Mythic Upgrades, Warden, eine legendäre Kiste und **Master of Dreams** (gibt seit V1.3 zwei Quest Crowns). Danach die Dream-Star-Kette: je eine Quest pro Zutat, „Living the Dream“ (Stern herstellen), „A Place of Honour“ (Sockel) und „The Dreamer's Legacy“ als letzte Quest.

| # | Quest | Aufgabe | Belohnung |
| --- | --- | --- | --- |
| 1 | Lucid Dreamer | – (fertig, sobald die Voraussetzungen erledigt sind) | 100 XP |
| 2 | The Wither | Besiegen: Wither | Epic Loot Crate |
| 3 | A Beacon in the Dream | Haben: Beacon | 2× Block of Diamond |
| 4 | Mythic Upgrades *(optional)* | Haben: Ametrine Ingot *(Mythic Upgrades)* | Epic Loot Crate |
| 5 | The Warden *(optional)* | Besiegen: Warden | Legendary Loot Crate |
| 6 | Crate Collector *(optional)* | Abgeben: Legendary Loot Crate | Legendary Loot Crate |
| 7 | Master of Dreams | Häkchen: „Finish the journey“ | 2× Legendary Loot Crate, Crown Icon, Crown Icon |
| 8 | The Dream Star | – (fertig, sobald die Voraussetzungen erledigt sind) | 500 XP |
| 9 | The Quest Crown | Haben: Crown Icon | 100 XP |
| 10 | Ametrine Ingots | Haben: 2× Ametrine Ingot *(Mythic Upgrades)* | 200 XP |
| 11 | Lapotronic Energy Orb | Haben: Lapotronic Energy Orb *(Tech Reborn)* | 200 XP |
| 12 | Heart of the Tide | Haben: Heart of the Tide *(Beach Craft)* | 200 XP |
| 13 | A Dragon's Treasure | – (fertig, sobald **eine** der Voraussetzungen erledigt ist) | 200 XP |
| 14 | Tamagotchi Heart | Haben: Tamagotchi Heart *(Tamagotchi)* | 100 XP |
| 15 | A Netherite Staff | – (fertig, sobald **eine** der Voraussetzungen erledigt ist) | 200 XP |
| 16 | Nether Star | Haben: Nether Star | 200 XP |
| 17 | ✦ Living the Dream ✦ | Haben: Dream Star | Legendary Loot Crate, 30 Level |
| 18 | A Place of Honour | Haben: Dream Star Pedestal + Ansehen: „Admire your Dream Star on its pedestal“ | Legendary Loot Crate |
| 19 | The Dreamer's Legacy | Häkchen: „Thank you, Dreamkeeper“ | 3× Legendary Loot Crate, 50 Level, 2× Enchanted Golden Apple, 64× Firework Rocket |

### Kitchen & Farm

*Everything about food, farming and cooking.* – Gruppe „✦ Side Paths“, Datei `chapters/kitchen.snbt`, **15 Quests**, davon 9 optional.

Seitenpfad Küche: Pfanne und Reis (Farmer's Delight), More Delight, Rustic Delight und Kaffee, Ube's Delight, Leckereien aus Additional Additions, Ahornsirup (Ecologics), Storage Delight, Dünger und Sprinkler (Farming for Blockheads) und die Küche von Cooking for Blockheads bis zur Kochmütze.

| # | Quest | Aufgabe | Belohnung |
| --- | --- | --- | --- |
| 1 | Kitchen & Farm | Haben: 32× beliebiges Essen | 30 XP |
| 2 | The Skillet | Haben: Skillet *(Farmer's Delight)* | 8× Egg |
| 3 | Rice Paddies *(optional)* | Haben: 8× Rice Panicle *(Farmer's Delight)* | Bag of Rice |
| 4 | More Delight *(optional)* | Haben: Loaded Hamburger *(More Delight)* | 6× Tomato |
| 5 | Rustic Delight *(optional)* | Haben: Green Bell Pepper *(Rustic Delight)* | Common Loot Crate |
| 6 | Morning Coffee *(optional)* | Haben: Coffee *(Rustic Delight)* | 4× Cabbage |
| 7 | Ube's Delight *(optional)* | Haben: 4× Ube *(Ube's Delight)* | Common Loot Crate |
| 8 | Sweet Little Things *(optional)* | Haben: Sweet Berry Pie *(Additional Additions)* + Haben: Honeyed Apple *(Additional Additions)* | 16× Sweet Berries |
| 9 | Maple Syrup *(optional)* | Haben: Maple Syrup Bottle *(Ecologics)* | 16× Sugar |
| 10 | Crate and Barrel | Haben: Carrot Crate *(Farmer's Delight)* | 4× Canvas |
| 11 | Fertilizer | Haben: 4× Green Fertilizer *(Farming for Blockheads)* | 32× Bone Meal |
| 12 | Sprinkler *(optional)* | Haben: Sprinkler *(Farming for Blockheads)* | Common Loot Crate |
| 13 | Kitchen Multiblock | Haben: Sink *(Cooking for Blockheads)* + Haben: Kitchen Counter *(Cooking for Blockheads)* | Rare Loot Crate |
| 14 | Ovens and Toasters *(optional)* | Haben: Toaster *(Cooking for Blockheads)* + Haben: Milk Jar *(Cooking for Blockheads)* | Milk Bucket |
| 15 | Master Chef | Haben: Chef Hat *(Cooking for Blockheads)* + Häkchen: „I cooked my way through the add-ons“ | Rare Loot Crate, 150 XP |

### Builder's Dream

*Blocks, furniture and the tools to build big.* – Gruppe „✦ Side Paths“, Datei `chapters/builder.snbt`, **14 Quests**, davon 7 optional.

Seitenpfad Bauen: Meißel (Rechiseled), Stoneworks, Bau-Zauberstab, Effortless Building, Kreide, die Macaw's-Mods, Beautify, Additional Lanterns, Magic Vibe Decorations, Dawn of Time, Ketten (Reconnectible Chains) und Armor Statues.

| # | Quest | Aufgabe | Belohnung |
| --- | --- | --- | --- |
| 1 | Builder's Dream | Haben: 64× beliebige Bretter | 30 XP |
| 2 | The Chisel | Haben: Chisel *(Rechiseled)* | 64× Stone Bricks |
| 3 | Stoneworks *(optional)* | Haben: Stonecutter + Haben: 16× Andesite Tiles *(Stoneworks)* | 64× Andesite |
| 4 | Building Wand | Haben: Iron Wand *(Construction Wand (Fabric))* | 64× Cobblestone |
| 5 | Effortless Building | Häkchen: „I tried a build mode“ | 32× Glass |
| 6 | Chalk Marks *(optional)* | Haben: Chalk *(Chalk)* | Glow Chalk |
| 7 | Macaw's Collection | Haben: Oak Roof *(Macaw's Roofs)* + Haben: Resizeable Oak Window *(Macaw's Windows)* + Haben: Oak Bridge *(Macaw's Bridges)* | Common Loot Crate |
| 8 | Furnish It | Haben: 2× Oak Chair *(Macaw's Furniture)* + Haben: Oak Table *(Macaw's Furniture)* | 32× Oak Planks |
| 9 | In the Details *(optional)* | Haben: Oak Barn Door *(Macaw's Doors)* + Haben: 16× Andesite Flagstone *(Macaw's Paths and Pavings)* + Haben: Oak Blinds *(Beautify)* | Common Loot Crate |
| 10 | Light It Up *(optional)* | Haben: 4× Amethyst Lantern *(Additional Lanterns)* | 32× Torch |
| 11 | Magic Vibes *(optional)* | Haben: Ametrine Crystal Lamp *(Magic Vibe Decorations)* | 16× Amethyst Shard |
| 12 | Dawn of Time *(optional)* | Häkchen: „I found a style I like“ | Common Loot Crate |
| 13 | Hang in There *(optional)* | Haben: 8× Iron Chain + Haben: Armor Stand | 4× Lantern |
| 14 | Master Builder | Häkchen: „My dream build is done“ | Rare Loot Crate, 200 XP |

### Explorer's Atlas

*Biomes, structures and how to find them.* – Gruppe „✦ Side Paths“, Datei `chapters/atlas.snbt`, **16 Quests**, davon 10 optional.

Seitenpfad Erkunden: Nature's Compass, Explorer's Compass, /wits, Hängegleiter, Dörfer, Tavernen, Plünderer-Außenposten, Bryce Canyon (Terralith), Berge (Tectonic), Friedhöfe, Burgen, Himmelsinseln, Trial Chambers, Lost Relics und 10 km Wandern.

| # | Quest | Aufgabe | Belohnung |
| --- | --- | --- | --- |
| 1 | Explorer's Atlas | Haben: Compass | 4× Empty Map |
| 2 | Nature's Compass | Haben: Nature's Compass *(Nature's Compass)* | 60 XP |
| 3 | Explorer's Compass | Haben: Explorer's Compass *(Explorer's Compass)* | 60 XP |
| 4 | What Is This Place? *(optional)* | Häkchen: „I asked /wits“ | 40 XP |
| 5 | Hang Glider | Haben: Hang Glider *(Hang Glider)* | 16× Feather |
| 6 | A Village | Struktur: „Find a village“ | 8× Emerald |
| 7 | The Tavern *(optional)* | Struktur: „Find a tavern“ | Rare Loot Crate |
| 8 | Pillagers! *(optional)* | Struktur: „Find a pillager outpost“ | Rare Loot Crate |
| 9 | Bryce Canyon *(optional)* | Biom: „Visit a Bryce Canyon“ | Common Loot Crate |
| 10 | Above the Clouds *(optional)* | Biom: „Stand on a mountain“ | Spyglass |
| 11 | A Graveyard *(optional)* | Struktur: „Find a large graveyard“ | Rare Loot Crate |
| 12 | Castles and Keeps *(optional)* | Struktur: „Find a ruined castle“ | Epic Loot Crate |
| 13 | Islands in the Sky *(optional)* | Struktur: „Visit a sky castle tower“ | Epic Loot Crate |
| 14 | Trial Chambers *(optional)* | Struktur: „Find the trial chambers“ + Haben: Trial Key | Epic Loot Crate |
| 15 | Lost Relics *(optional)* | Haben: ein beliebiges Relikt (Lost Relics) | Rare Loot Crate |
| 16 | World Traveller | Statistik: „Walk 10 km“ | Epic Loot Crate, 300 XP |

### Creatures & Companions

*Friends, foes and fearsome mutants.* – Gruppe „✦ Side Paths“, Datei `chapters/creatures.snbt`, **16 Quests**, davon 12 optional.

Seitenpfad Tiere und Monster: Naturalist (Schmetterlinge, Bären, Safari-Tiere, Fangnetz), Friends&Foes (Moobloom, Tuff Golem, Glare, Wildfire), Pinguine (Ecologics), Lovely Snails, Respawnable Pets, Woodwalkers, Variants&Ventures (Gelid und Co.), die ganze Mutant-Familie und der „Lich“ aus The Graveyard (im Spiel heißt er Corrupted Champion).

| # | Quest | Aufgabe | Belohnung |
| --- | --- | --- | --- |
| 1 | Creatures & Companions | Häkchen setzen | 30 XP |
| 2 | Butterflies | Ansehen: „Watch a butterfly“ | 2× Honey Bottle |
| 3 | Bear Country *(optional)* | Ansehen: „Spot a bear“ | 16× Sweet Berries |
| 4 | Safari *(optional)* | Ansehen: „Spot an elephant“ + Ansehen: „Spot a giraffe“ | 4× Hay Bale |
| 5 | Bug Net *(optional)* | Haben: Capture Net *(Naturalist)* | 4× Glass Bottle |
| 6 | Moobloom *(optional)* | Ansehen: „Find a moobloom“ | 4× Sunflower |
| 7 | Little Helpers *(optional)* | Ansehen: „Find a glare“ | 16× Copper Ingot |
| 8 | Penguins *(optional)* | Ansehen: „Find a penguin“ | 8× Raw Cod |
| 9 | The Slow Lane *(optional)* | Ansehen: „Find a snail“ | Saddle |
| 10 | A Loyal Friend | Haben: 8× Bone | Name Tag |
| 11 | Walk in Their Shoes *(optional)* | Häkchen: „I walked as a mob“ | 100 XP |
| 12 | New Faces in the Dark *(optional)* | Besiegen: Gelid | Common Loot Crate |
| 13 | Mutant Zombie | Besiegen: Mutant Zombie | Epic Loot Crate |
| 14 | The Whole Mutant Family *(optional)* | Besiegen: Mutant Skeleton + Besiegen: Mutant Creeper + Besiegen: Mutant Enderman | Legendary Loot Crate |
| 15 | The Wildfire *(optional)* | Besiegen: Wildfire | Epic Loot Crate |
| 16 | The Lich *(optional)* | Besiegen: Corrupted Champion | Legendary Loot Crate |

### Tamagotchi

*Ten rare pets hide in the world. Find them all!* – Gruppe „✦ Side Paths“, Datei `chapters/pets.snbt`, **27 Quests**, davon 15 optional.

Neuer Seitenpfad für Tamagotchi (27 Quests): Tamagotchi Heart und Tamacon, „Pets in Hiding“ mit den zehn Pets rundherum (je eine optionale Quest „Spot a …“), Zähmen, Pager, Füttern, Spielen, Baden, Schlafen, Rucksack, Talente, Möbel, Gadgets, Plüschtiere und „Gotta Pet 'Em All“ (alle zehn zähmen).

| # | Quest | Aufgabe | Belohnung |
| --- | --- | --- | --- |
| 1 | Tamagotchi | Haben: Tamagotchi Heart *(Tamagotchi)* | 8× Pet Kibble |
| 2 | The Tamacon | Haben: Tamacon *(Tamagotchi)* | 50 XP |
| 3 | Pets in Hiding | – (fertig, sobald die Voraussetzungen erledigt sind) | 50 XP |
| 4 | Desert Dragon *(optional)* | Ansehen: „Spot a Desert Dragon“ | 4× Dragon Fruit |
| 5 | Jungle Dragon *(optional)* | Ansehen: „Spot a Jungle Dragon“ | 4× Dragon Fruit |
| 6 | Tide Dragon *(optional)* | Ansehen: „Spot a Tide Dragon“ | 4× Fish Crackers |
| 7 | Frost Penguin *(optional)* | Ansehen: „Spot a Frost Penguin“ | 4× Fish Crackers |
| 8 | Ember Pup *(optional)* | Ansehen: „Spot an Ember Pup“ | 4× Ember Jerky |
| 9 | Sculk Wisp *(optional)* | Ansehen: „Spot a Sculk Wisp“ | 4× Glow Gummy |
| 10 | Void Kitten *(optional)* | Ansehen: „Spot a Void Kitten“ | 4× Fish Crackers |
| 11 | Pebble Golem *(optional)* | Ansehen: „Spot a Pebble Golem“ | 4× Rock Candy |
| 12 | Hex Toad *(optional)* | Ansehen: „Spot a Hex Toad“ | 4× Glow Gummy |
| 13 | Mimic *(optional)* | Ansehen: „Spot a Mimic“ | 4× Golden Biscuit |
| 14 | A New Best Friend | Fortschritt: „Tame a pet“ | Rare Loot Crate, 16× Pet Kibble |
| 15 | Beep Beep! | Fortschritt: „Get a Tama Pager“ | 100 XP |
| 16 | Feeding Time | Haben: 8× Pet Kibble *(Tamagotchi)* + Haben: Food Bowl *(Tamagotchi)* | 16× Pet Kibble |
| 17 | Favourite Treats *(optional)* | Haben: Dragon Fruit *(Tamagotchi)* + Haben: Fish Crackers *(Tamagotchi)* + Haben: Ember Jerky *(Tamagotchi)* + Haben: Rock Candy *(Tamagotchi)* + Haben: Glow Gummy *(Tamagotchi)* + Haben: Golden Biscuit *(Tamagotchi)* | Rare Loot Crate |
| 18 | Playtime | Haben: Laser Pointer *(Tamagotchi)* + Haben: Squeaky Ball *(Tamagotchi)* + Haben: Feather Wand *(Tamagotchi)* | 150 XP |
| 19 | Squeaky Clean | Haben: Pet Brush *(Tamagotchi)* + Haben: Pet Bath *(Tamagotchi)* | 8× White Wool |
| 20 | Sweet Dreams | Haben: Pet Bed *(Tamagotchi)* | 16× Pet Kibble |
| 21 | A Backpack for Your Pet | Haben: Chest + Häkchen: „My pet wears a backpack“ | 2× Golden Apple |
| 22 | Hidden Talents | Häkchen: „My pet used its talent“ | Rare Loot Crate |
| 23 | Brave Little Friend *(optional)* | Haben: Pet Incubator *(Tamagotchi)* | Rare Loot Crate |
| 24 | Pet Paradise *(optional)* | Haben: Bouncy Mushroom *(Tamagotchi)* + Haben: Running Wheel *(Tamagotchi)* + Haben: Scratching Post *(Tamagotchi)* + Haben: Pet House *(Tamagotchi)* | Rare Loot Crate |
| 25 | Pet Gadgets *(optional)* | Haben: Treat Dispenser *(Tamagotchi)* + Haben: Toy Box *(Tamagotchi)* + Haben: Pet Flap *(Tamagotchi)* | Rare Loot Crate |
| 26 | Plushies and Portraits *(optional)* | Haben: Pet Portrait *(Tamagotchi)* + Haben: Egg Lamp *(Tamagotchi)* | 100 XP |
| 27 | Gotta Pet 'Em All | Fortschritt: „Tame all ten pets“ | 2× Legendary Loot Crate, 1000 XP |

---

## 10. Das Dream-Star-Endgame

Der **Dream Star** ist die End-Trophäe – „Proof that you finished Dreamcraft“, wie der ATM Star der All-The-Mods-Packs.
Die Idee: Das Rezept braucht **einen Schatz aus jeder Ecke des Packs**, deshalb führt jedes Kapitel ein Stück näher.

| Zutat | Woher | Kapitel |
| --- | --- | --- |
| 2× Ametrine Ingot | Mythic Upgrades: Ametrine aus dem End + Necoium Ingots | Epilog, Kapitel 2 (Necoium) |
| Quest Crown | Belohnung von „Master of Dreams“ (gibt zwei) | Epilog |
| Netherite Arcane/Fire/Frost Staff oder Netherite Holy Staff | Wizards / Paladins & Priests, Schmiedetisch + Netherit-Vorlage | 4. Paths of Power |
| Nether Star | Wither | Epilog |
| Lapotronic Energy Orb | Tech Reborn: 8 Lapotron Crystals um eine Iridium Alloy Plate | 3. Sparks of Industry |
| Tamagotchi Heart | 5 rote Farbe um eine Amethystscherbe | Tamagotchi |
| Dragon Egg oder Dragon Head | Drachenei auf dem Ausgangsportal, Kopf am End-Schiff | 7. The End of the Dream |
| Heart of the Tide | Beute des Leviathan in Beach Craft | 6. The Endless Sea |

**Die Quest-Kette im Epilog:** „Master of Dreams“ → „The Dream Star“ (Erklärung, schließt sich selbst ab) → je eine
Quest pro Zutat → **„✦ Living the Dream ✦“** (Stern herstellen: Legendary Crate + 30 Level) → **„A Place of Honour“**
(Sockel herstellen und den Stern darauf 3 s ansehen) → **„The Dreamer's Legacy“** (3 Legendary Crates, 50 Level,
2 verzauberte goldene Äpfel, 64 Feuerwerksraketen). Das Herstellen schaltet zusätzlich die Challenge „Living the
Dream“ frei. Rezepte und Sockel im Detail: [02_quest_icons.md](02_quest_icons.md#9-der-dream-star-und-sein-sockel-neu-in-110).

---

## 11. Testen im Container (`tools/dctest`)

- Ein kleiner Fabric-Mod startet das ganze Pack in einem Client-Game-Test (`./gradlew runPack`); `tools/dc_prepare.py`
  kopiert vorher Mods und Configs nach `build/run/client`. Szenen: `boot`, `smoke` (Welt erstellen, umsehen),
  `quests` (Kapitel-Screenshots `-Pchapters=all`, Fenster/GUI-Skalen `-Pwin`, `-Pgui`, Quests öffnen `-Pquests`,
  Dimension besuchen und `/locate` mit `-Pvisit`/`-Plocate`, Registry-Dump `-Pdump`) und `film`.
- `KeyFix` füllt spät registrierte Tastenbelegungen und behält Tasten, die Mods beim Client-Start umlegen (sonst
  setzt der Fabric-Game-Test sie vor dem Test im Speicher zurück, siehe Testliste), `mixin/ScreenshotLeakMixin`
  behebt ein Speicherleck der Fabric-Gametest-API (8 MB pro Bild), `FilmSound` + `SoundLogMixin` protokollieren alle Spielgeräusche für die Videos.
- **V1.3 wurde so geprüft:** Smoke-Lauf und Kapitel-Screenshots (Ordner `$SP/v13/run/`), Registry-Dump mit
  Dream-Star-Rezept-Check (`dream_star` geladen, `dream_star_vanilla` nicht, Sockel geladen), `qcheck.py` ohne Fehler.
  Gelaufen ist das mit den Jars aus `$SP/ownjars` (Quest Icons 1.1.0, Beach Craft 3.0.0, Tamagotchi 1.2.0). Der
  Produktiv-Test folgte am 4.11.: das fertige Zip wie ein Launcher installiert (252 Mods, 0 Fehler), Client bis ins
  Spiel (Hauptmenü, neue Welt, Quest-Buch mit 14 Kapiteln; „0/203“ zählt nur Pflicht-Quests, dazu 125 optionale = 328),
  Server-Pack gestartet (363 Mods, „Done“ nach 33 s, 328 Quests, Raft-Strukturen per `/locate` gefunden). Im Log nur
  Umgebungsfehler (kein Ton, keine Anmeldung, kein Discord).

## V1.5 (8.11.2026): Island Life, Tamacraft, Quest Icons 1.3.0

Client-Pack 9507488, Server-Pack 9507490 (Projekt 545167). Mit Freigabe des Nutzers („Beides“) nach bestandenem Test hochgeladen.

- **Mods:** Beach Craft 3.3.0 (9507188, mit allem aus 3.2.0), Tamacraft 1.3.0 (9501672, vorher Tamagotchi; gleiches
  CurseForge-Projekt 1758309, Slug jetzt `tamacraft`), Quest Icons 1.3.0 (9501059). 253 Mods im Manifest.
- **Quests (369):** neuer Nebenpfad **Island Life** (21 Quests, `tools/dc_quests_island.py`): bewachte Orte und
  Mini-Bosse, Segel und Ankerwinde, Gemütlichkeit/Rested, Inselpflanzen, Kochtopf, Fischfalle, Bumerang, Muschel- und
  Entdecker-Rüstung, Wrack-Kompass, Goldener Köder. Scavenger Chief und Reef Warden sind Elite-Varianten ohne eigenen
  Entity-Typ, ihre Quests sind deshalb Häkchen. Im Endless-Sea-Kapitel erklären Leviathan, Haken, Item Catcher und
  eigenes Floß den Stand von 3.2. Tamagotchi heißt überall Tamacraft (IDs `tamacraft:`, Herz `tamacraft_heart`); die
  Quest-IDs blieben gleich, der Fortschritt bleibt erhalten.
- **Werkzeuge:** `mkpack.py` überspringt `tamacraft-*` wie `tamagotchi-*` (sonst doppelt im Server-Pack),
  `prodtest/cf_install.py` nimmt jetzt auch eine lokale Pack-Zip (Test vor dem Upload).
- **Tests:** `qcheck --offline` (alle neuen IDs gültig; die 8 Meldungen sind veraltete Offline-Listen von V1.4-Mods),
  Quest-Durchlauf im Spiel (`dcrun.sh v15_qrun -Pscene=qrun -Pqonly=island,pets,nether:pup,end:kitten,epilogue:star_heart`:
  49 von 51, die zwei Fehler führten zu den Häkchen), Installation wie ein Launcher (253 Mods, 0 Fehler), echter Client
  (neue Welt, Questbuch mit Tamacraft und Island Life), Server-Pack (Start in 25 s, keine Fehler unserer Mods; im
  Container mit Java 25 im PATH, das Standard-Java ist 21).
- **Beschreibung:** alle Bilder als `*_v15` (`make_images_v15.py`: Kopfbild V1.5, 369 Quests in 16 Kapiteln, sieben
  Nebenpfade, „Neu in V1.5“, Tamacraft-Texte); Changelog `docs/curseforge/changelog-26.3-V1.5.md`.

## V1.5.1 (8.11.2026): Bisect im Release-Modus, Bestell-Link in der Beschreibung

Client-Pack 9508556, Server-Pack 9508559, Changelog nur „Bug fixes“ (Freigabe des Nutzers im Chat; von CurseForge freigegeben um 11:58 und 12:02 UTC). Gegenüber V1.5 sind
nur `manifest.json` und `config/bhmenu/bhmenu.properties` anders: `pack_edit_mode=false` (BisectHosting: „Set this as
false … once they are done“), `pack_id=19732`, `partner_id=4395`.

- **Beschreibung:** Das Bisect-Banner (`bh_promo.png`) und der Satz „Play with friends“ verlinken jetzt die Bestellung
  eines **6-GB-Servers** mit Dreamcraft vorinstalliert:
  `https://www.bisecthosting.com/modredirect.php?pid=597&aid=4395&configoption[29]=19732&configoption[2553]=25893&source=mod`
  (in HTML `&amp;`, eckige Klammern als `%5B`/`%5D`). Der Link leitet auf `/configure?id=597&…&modpack=2344&aid=4395`
  weiter. Ohne `pid` landet er auf der Startseite, ohne `configoption[2553]` und `source=mod` ebenfalls.
- **Warum 6 GB:** BisectHostings eigene Empfehlung für Pack 19732 (1–4 Spieler, RAM-API) und das Minimum der
  Beschreibung; 17,99 $ im Monat, mit Code Kasax007 25 % weniger im ersten Monat. Kleiner ruckelt das Pack mit 253 Mods,
  das kostet Kündigungen; größer verkauft sich schlechter. Die Tarife: 3 GB pid 594 (8,99 $), 4 GB 595 (11,99 $),
  5 GB 596 (14,99 $), 6 GB 597 (17,99 $), 7 GB 598 (20,99 $), 8 GB 599 (23,99 $).

## V1.6 (8.11.2026): Beach Craft 3.4.0

Client 9512605, Server-Pack 9512608 (von CurseForge freigegeben um 16:58 und 17:02 UTC), Modrinth-Version ltyw0nwK (.mrpack, 244 von 251 Mods wie V1.5.1). Quests: „Golden
Lure“ heißt jetzt **„Tackle Box“** (Aufgaben: Treibholz-Angel und Goldener Köder, gleiche Quest-ID), der Kochtopf-Text
beschreibt den neuen Topf; weiter 369 Quests. Test: Server aus dem Server-Pack + Client wie aus dem Launcher, Client
tritt bei, das JEI-Plugin von Beach Craft lädt (`raft:jei_plugin`), Angel/Kochtopf/Sonnenschirm im Spiel, keine
Mod-Fehler; Lootr läuft auf dem Server mit. **Achtung:** Ein frischer 26.3-Server schaltet die Whitelist ein
(`white-list=true`), der erste Test wurde deshalb abgewiesen; das README des Server-Packs sagt es jetzt.


## V1.6.1 (14.11.2026): Mod-Update zum Wochenende

Auftrag: jedes Projekt einmal für 26.3 aktualisieren, erst die Mods, dann die Packs, Changelog der Packs „Mod update“.
Client 9609213, Server-Pack 9609216 (hochgeladen 12:01 UTC, Client freigegeben 12:05 UTC, Server-Pack bis 12:12 UTC).

- **Inhalt:** Beach Craft 3.4.3 statt 3.4.0 (also alles aus 3.4.1 bis 3.4.3: Maschinen behalten ihre Energie,
  Item Catcher mit neun Fächern, Chunk Destroyer, Plastic Hook, kein Treibholz-Setzling mehr, Tag-Namen in JEI,
  Meldungen der Riesenmuschel), Quest Icons 1.3.1, Tamacraft 1.3.1. Quests, Menü und die 250 anderen Mods sind gleich.
- **Fenstertitel:** In `config/fancymenu/options.txt` stand seit V1 `Challenge Craft 26.2`. Jetzt `Dreamcraft 26.3`
  (im Test am Fenster abgelesen).
- **Prüfung vor dem Upload:** Quest-Buch gegen die neuen Jars (`tools/qcheck.py --offline`: keine Treffer in den
  eigenen Mods), Pack wie ein Launcher installiert (253 Dateien von CurseForge; gegenüber der letzten Installation
  unterscheiden sich nur die drei eigenen Mods), Hauptmenü bei 854×480, 1366×768 und 1920×1080, alle Knöpfe, neue Welt,
  Questbuch (J) mit den Kapiteln Island Life und Tamacraft, Website-Knopf von Beach Craft in der Mod-Liste,
  Server-Pack mit `start.sh` (364 Mods, bereit nach 27 s, `list`, sauberes Stoppen).
- **Nicht dabei:** Modrinth (die .mrpack-Fassung steht weiter auf V1.6) und keine Updates fremder Mods.
- Modpack-Repo: `26.3` = `03e25f3`, Changelog `docs/curseforge/changelog-26.3-V1.6.1.md`.


## V1.6.5 (29.11.2026): Das End lädt wieder

Anlass: Meldung im Discord. Im End luden irgendwann keine Chunks mehr, das Log war voller „Detected unsafe terrain read
during worldgen … betterend:surface_vent“, Waystone-Teleports ins End hingen, im Einzelspieler gab es Abstürze.

- **Ursache der hängenden Chunks:** Smooth Chunk Save speicherte halb fertige Chunks nicht (`disableProtoSave`). Sie
  wurden neben fertigen Chunks noch einmal erzeugt, Minecraft 26.3 verwirft dabei Schreibzugriffe in fertige Chunks,
  und BetterEnds Fell-Bereinigung der Lucernia-/Tenanea-Bäume lief deshalb endlos. Einzelheiten unter
  „Mods im Pack“ in `07_entscheidungen_und_lehren.md`.
- **Fix im Pack:** `config/smoothchunk.json` (`disableProtoSave` false) und Beach Craft 3.4.7 (Compat-Mixin auf
  `EndTreeHelper.dropIfUnsupported`, nur mit BetterEnd aktiv).
- **surface_vent:** Das Placed Feature hatte `minecraft:in_square`, obwohl das Feature selbst schon 0–15 Blöcke
  versetzt. Die Schlote reichten so bis zu zwei Chunks weit. Ein Datenpaket in `wover-packs/dreamcraft-fixes`
  ersetzt das Placed Feature ohne `in_square`. WorldWeaver lädt Ordner aus `<Spielordner>/wover-packs` als Datenpaket
  für jede Welt, auch auf dem Server (`/datapack list` zeigt `wover/dreamcraft-fixes (WorldWeaver)`). `mkpack.py`
  kopiert den Ordner jetzt auch ins Server-Pack.
- **Test:** End-Vorgenerierung mit Chunky (Radius 3200 um 0,0, Seed „endtest“) auf der Testwelt.
  - Mit V1.6.4 blieb die Generierung zweimal bei rund 25 300 Chunks stehen, an der Grenze des schon erzeugten
    Gebiets.
  - Mit Beach Craft 3.4.7 griff das Mixin genau dort: „a tree could not remove a loose fur block at 1311 51 1023
    (chunk 81 63 …)“. Danach lief die Generierung weiter bis 98 651 Chunks. Am Ende war der 6-GB-Heap voll (viele
    volle GCs, OutOfMemory beim Stoppen); kein Thread hing.
  - Frisches V1.6.5-Server-Pack: End mit Radius 1600 (40 401 Chunks) in 4:04 min, 0 Fehler, 0 „unsafe terrain
    read“. Das Mixin musste nie eingreifen.
  - Beach Craft 3.4.7 ohne BetterEnd (Server nur mit Fabric API): startet ohne Warnung.
- **Dateien:** Beach Craft 3.4.7 = 9921346 (freigegeben 23:40 UTC), Client 9921501, Server-Pack 9921507 (freigegeben 23:53 UTC; hochgeladen
  23:41 UTC). Modpack-Repo `26.3` = `965991a`, Changelog `docs/curseforge/changelog-26.3-V1.6.5.md`.


## V1.6.6 (4.12.2026): Der Market verkauft wieder

Anlass: GitHub-Issue #121 im Modpack-Repo („Farming For Blockheads Market doesn't sell anything“). Der Market zeigte
keine Angebote, ein Smaragd kaufte nur Nether Agave.

- **Ursache:** Not Enough Recipe Book (NERB, `buttonMode: "TOGGLE"`) lässt beim Laden alle Rezept-Anzeigen weg. Der
  Market von Farming for Blockheads baut seine Angebotsliste genau aus diesen Anzeigen. Der Server hatte 109
  Market-Rezepte, aber 0 Anzeigen. Der Client bekam 0 Angebote und 0 Kategorien.
- **Fix:** Beach Craft 3.4.9 (Mixin `compat/market/MarketDisplaysMixin`, nur mit beiden Mods aktiv) baut die Anzeigen
  der Market-Rezepte allein, wenn NERB alle weggelassen hat. Das Rezeptbuch bleibt aus.
- **Test** im echten Pack-Client (`tools/dctest`, `-Pscene=market`):
  - Vorher: `recipes=0 categories=0`, die Liste war leer wie im Issue.
  - Nachher: 109 Anzeigen, im Menü 31 Angebote in 3 Kategorien (Samen, Setzlinge, Dünger).
  - Kauf: Weizensamen für 1 Smaragd, danach 1 Samen und 7 von 8 Smaragden im Inventar.
  - Server-Pack frisch: 365 Mods, 0 Fehler, der Fix greift auch auf dem dedizierten Server.
- **Presence Footsteps:** 1.14.0 (Datei 8890634) ist von CurseForge verschwunden. Damit ließ sich V1.6.5 nicht
  installieren. V1.6.6 hat 1.14.2 (9930083).
- **Bau:** erstmals mit `tools/repack.py` aus den V1.6.5-Zips. Getauscht: Quest Icons 1.3.5, Beach Craft 3.4.9,
  Tamacraft 1.3.5, Presence Footsteps 1.14.2.
- **Dateien:** Client 10031246, Server-Pack 10031248 (hochgeladen 10:10 UTC, freigegeben 10:22 UTC). Modpack-Repo `26.3` = `d3c3da9`.


## V1.6.7 (11.12.2026): Mod-Update

Wochen-Update ohne neue Inhalte: Quest Icons 1.3.6, Beach Craft 3.4.10 und Tamacraft 1.3.6, je nur „Bug fixes“.
- **Ablauf:** Am Morgen vorbereitet (Jars, Changelogs, Probelauf von `tools/weekly/weekly_upload.py --dry-run`,
  Server-Pack-Start in 74 s ohne Fehler). Um 17:00 MEZ lief der ganze Upload in einem Durchgang: Mods hochladen,
  Freigabe abwarten, Packs mit `repack.py` bauen, alle Manifest-Dateien prüfen, Packs hochladen.
- **Dateien:** Client 10219097, Server-Pack 10219098 (beide um 16:20 UTC freigegeben). Modpack-Repo `26.3` = `9501ec0`.


## V1.6.8 (11.12.2026, abends): Feedback aus dem Discord

- **Meldungen:**
  - Mariλan: Fell und Zähne von Naturalist haben keinen Nutzen.
  - Mariλan: Quests mit doppelten Items (Schneidebrett, Messer, Kochtopf) zählen nur eine Variante.
  - Mamut: bleibt am Ende von „Sparks of Industry“ an der Industrial Centrifuge hängen und sieht eine
    Aluminium-Schleife.
- **Entscheidung des Nutzers:** Leder, Haizahn und Knochenmehl aus Fell und Zähnen, Varianten in den Quests, Hinweis
  und drei Zwischen-Quests. Wolle aus Fell ist abgelehnt.
- **Rezepte (in Beach Craft 3.4.11, nur mit Naturalist):** 2 Fell → 1 Leder, 1 Zahn → 1 Haizahn von Beach Craft,
  2 Zähne → 4 Knochenmehl. Sie liegen im Mod und nicht im Datenpaket `wover-packs/dreamcraft-fixes` (siehe 07,
  „Mods im Pack“): eine neue Einzelspieler-Welt läuft ihre erste Sitzung ohne dieses Paket.
- **Quests nehmen jede Variante:**
  - Gießkanne: Additional Additions und Farming for Blockheads.
  - Schneidebrett: Farmer's Delight und Cooking for Blockheads.
  - Kochtopf: Farmer's Delight und Beach Craft.
  - Reis: Beach Craft und Farmer's Delight.
  - Jedes Messer zählte schon vorher (`#c:tools/knife`).
- **Weg zur Industrial Centrifuge:**
  - Drei neue Quests: Mixed Metal (3 Refined Iron, 3 Bronze, 3 Zinn), Advanced Alloy (Barren schmelzen, im Compressor
    zur Platte pressen) und Advanced Machine Frame (Basic Frame, 2 Advanced-Alloy-Platten, 2 Carbon-Platten).
  - „The Dream Never Sleeps“ braucht jetzt auch den Frame. Die Quest erklärt das Zentrifugen-Rezept ohne Aluminium:
    Refined Iron in den Ecken, Advanced Circuit oben und unten, in der Mitte Frame, Extractor, Frame.
  - Aluminium kommt erst später aus Industrial Electrolyzer und Industrial Blast Furnace.
  - Das Buch hat jetzt 372 Quests in 16 Kapiteln. Fertige Quests bleiben fertig.
- **Getestet:**
  - Client in neuer Welt: die drei Rezepte sind geladen.
  - `qcheck.py` gegen das Spiel: 372 Quests, 0 Probleme.
  - Bilder des Industrie-Kapitels und der Hinweis-Quest geprüft.
  - Probelauf des Uploads: alle 253 Manifest-Dateien laden.
  - Server-Pack auf einer V1.6.7-Welt: oben in 39 s, 0 Fehler, 365 Mods.
- **Dateien:** Beach Craft 3.4.11 = 10222767, Client 10222901, Server-Pack 10222904 (hochgeladen ab 19:05 UTC mit
  `tools/weekly/weekly_upload.py` und `plan-2026-12-11-v168.json`, alle drei bis 19:22 UTC freigegeben).
  Modpack-Repo `26.3` = `0ff99f7`.


## V1.6.9 (16.12.2026): Der Kochtisch geht wieder

- **Meldung:** Ein Spieler per Discord-DM: Der Kochtisch von Cooking for Blockheads geht nicht. Der Nutzer ließ das
  sofort beheben und hochladen; die Wochenrunde am 18.12. bringt dann V1.6.10.
- **Ursache:** Not Enough Recipe Book 0.5 leert auf dem Server die Rezept-Displays. Der Kochtisch braucht sie, um
  Rezepte zu zeigen und zu kochen. Die Liste der Speisen erschien, ein Klick zeigte aber kein Rezept, und nichts ließ
  sich kochen.
- **Fix (nur fremde Mods):**
  - Not Enough Recipe Book 0.6.2 (vorher 0.5). Es behält die Displays.
  - ShatterLib 0.7.0-beta.5 (vorher beta.1), von NERB 0.6.2 verlangt.
  - Cooking for Blockheads 26.3.0.4 (vorher 26.3.0.2).
  - Neue Pack-Datei `config/nerb-client.json5` mit `buttonMode: "TOGGLE"`, damit der Rezeptbuch-Knopf wie bisher da
    ist (0.6.2 würde ihn sonst verstecken).
- **Getestet:**
  - dctest `-Pscene=cooking` (Theke, Kochtisch, Kühlschrank mit Weizen; Brot anklicken, dann Shift-Klick): V1.6.8 FAIL,
    V1.6.9 PASS in zwei Läufen (2 Brot, aller Weizen aus Inventar und Kühlschrank verbraucht).
  - Server-Pack: oben in 40 s, `/reload` ohne Fehler.
  - Probelauf des Uploads: alle 253 Manifest-Dateien laden; im Server-Pack sind genau die drei Jars getauscht.
- **Dateien:** Client 10348622, Server-Pack 10348623 (hochgeladen 03:48 UTC mit `tools/weekly/weekly_upload.py` und
  `plan-2026-12-16-v169.json`, beide bis 03:58 UTC freigegeben). Das Werkzeug kann jetzt mit `extra_files` und
  `extra_server_jars` fremde Mods tauschen. Modpack-Repo `26.3` = `00d4eae`.
  Bericht mit Vorher-/Nachher-Bildern: `research/cooking-table-2026-12-16/` im Archiv.


## V1.6.10 (16.12.2026): Loot-Kisten behalten die Beute, Farbschemas im Questbuch

Am selben Tag wie V1.6.9 nachgeschoben. Der Nutzer wollte nicht bis zur Wochenrunde am 18.12. warten, sondern alle
fertigen Fixes sofort draußen haben („warum hast du nicht direkt alles geupdated … Das ist ja dumm“).
- **Quest Icons 1.3.7** (10350876): Loot-Kisten behalten die Beute. Neu sind außerdem das Farbschema (Theme-Knopf im
  Questbuch) und „X or 1 other item“.
- **Beach Craft 3.4.12** (10350877): Die letzte Flaschenpost behält die leere Glasflasche.
- **Quests in „4. Paths of Power“:**
  - „The Spell Binding Table“ und „A Book of Spells“: Das Zauberbuch gehört in den Spell-Book-Platz oben links im
    Inventar, nicht in die Nebenhand. Dazu ein Hinweis auf die Tasten „Spell Hotbar Slot“.
  - Der Einstieg erklärt, dass Schild oder Essen in der Nebenhand den Zauber der Waffe auf Taste 1 schiebt.
  - Die Zauberleiste steht links neben der Hotbar.
- **Rezeptbuch-Knopf im Inventar ausgeblendet** (`config/nerb-client.json5`: `buttonMode: "HIDDEN"`). Er hatte keine
  sichtbare Wirkung.
- **Getestet im Pack:**
  - Quest-Texte im Spiel geprüft; `qcheck.py --game` meldet 372 Quests, 0 Probleme.
  - Loot-Kisten: 0 von 12 Öffnungen ohne Beute (mit 1.3.6: 12 von 12).
  - Knopf weg, Kochtisch PASS.
  - Server-Pack auf der V1.6.9-Testwelt: oben, 372 Quests, 0 Fehler.
  - Probelauf: 253 Dateien laden.
  - Bilder und Logs: `research/dreamcraft-v1610-2026-12-16/`.
- **Dateien:** Client 10350978, Server-Pack 10350999 (hochgeladen 08:03 und 08:05 UTC mit
  `plan-2026-12-16-v1610.json`, freigegeben bis 08:15 UTC; Modpack-Repo `26.3` = `09535d5`). Der erste Upload des Server-Packs brach mit „Connection reset“ ab; CurseForge hatte
  keine Datei angelegt. `weekly_upload.py` wertet so einen Abbruch jetzt als Fehlversuch und prüft vor jedem neuen
  Versuch, ob die Datei schon da ist. Beach Craft `26.3` ist auf `release/3.4.12` vorgespult.

## V1.6.11 (16.12.2026): Crafting-Fixes, Pflicht-Testliste vor jedem Release

Prio 1 vom Nutzer: Ein Spieler legte Holz ins Crafting-Feld im Inventar, und die Bretter erschienen nicht.
- **Nachgestellt** mit dem Testclient (`-Pscene=crafting`, echte Mausklicks), im Einzelspieler und auf dem Server-Pack
  (der Testclient verbindet sich per `-Pserver`):
  - Normales Holz funktioniert in V1.6.10: Stamm → Bretter, Stöcke, Werkbank, Shift-Klick, 3×3 an der Werkbank.
  - Alle 10.114 Crafting-Rezepte des Packs wurden aus ihren Zutaten gelegt, 0 nicht gefunden.
- **Gefundene Lücken:**
  - **Verbranntes Holz:** Die verkohlten und versengten Stämme und Hölzer von The Graveyard hatten kein
    Bretter-Rezept, und ihre Bretter zählten nicht als Bretter. Sie stehen in verbrannten Bäumen, eingestürzten Häusern
    und an Galgen. Das ist die wahrscheinliche Ursache der Meldung.
  - **Knochenstäbe** (The Graveyard) ließen sich nie craften. Der Mod erlaubt nur freigeschaltete Stab-Rezepte, und im
    Pack schaltet der Rezeptbuch-Mod NERB (`recipeBookMode: DISABLED`) nie ein Rezept frei.
  - **Hinweis für Server:** Mit `/gamerule limited_crafting true` lässt sich in diesem Pack gar nichts craften (geprüft).
    Standard ist `false`.
- **Fixes:**
  - **Beach Craft 3.4.13** (10356216): Verkohlte und versengte Stämme und Hölzer ergeben je 4 Bretter. Beide Bretter
    zählen als `#minecraft:planks` (Stöcke, Werkbank, Truhen, Werkzeuge). Das gilt nur, wenn The Graveyard installiert
    ist.
  - **`config/nerb-server.json5`:** `recipeWhitelist: ["regex:graveyard:.*_bone_staff"]`. Die fünf Stab-Rezepte
    schalten sich wieder wie vorgesehen frei, sobald man einen Stab besitzt.
- **Neu: Release-Check vor jedem Upload (Pflicht):** `tools/dctest/release_check.py` läuft auf genau den Zips, die
  hochgeladen werden (etwa 40 Minuten, Bericht `report.md`). Ein einziges FAIL bedeutet: kein Upload. Er prüft:
  - Crafting im Einzelspieler und auf dem Server, mit dem Durchlauf über alle Rezepte, alle Stämme und alle Bretter.
  - Kochtisch und Loot-Kisten.
  - Server-Pack: Start, Neustart auf der eigenen Welt, Datenpaket des Packs aktiv, Join-Prüfung.
  - Details stehen in `tools/dctest/README.md` im Modpack-Repo.
- **Ergebnis für V1.6.11:** 46 Prüfungen, alle PASS. Bericht und Bilder liegen in
  `research/dreamcraft-v1611-2026-12-16/`.
  - Einzelspieler: 21 Crafting-Prüfungen samt Durchlauf über 10.116 Rezepte, 159 Stämme und 54 Bretter, dazu
    Kochtisch und 2 Kisten-Prüfungen.
  - Server-Pack: 22 Prüfungen (Start, Neustart, Datenpaket aktiv, Beitritt, 18 Crafting-Prüfungen).
  - Der erste Lauf scheiterte nur am Server-Start, weil das Skript Java 21 aus `JAVA_HOME` nahm. `java()` nimmt
    jetzt nur ein Java 25.
  - Der getestete Client-Zip unterschied sich vom hochgeladenen nur in der Beach-Craft-Datei-ID (Platzhalter des
    Probelaufs). Der Server-Pack war gleich.
- **Dateien:** Client 10356649, Server-Pack 10356652. Beide wurden um 14:48 UTC hochgeladen und um 14:58 bzw. 15:03 UTC freigegeben (Plan `plan-2026-12-16-v1611.json`, Overlay nur
  `config/nerb-server.json5`). Modpack-Repo `26.3` = `707420a`. Beach Craft `26.3` ist auf `release/3.4.13` =
  `b148eb93` vorgespult.
- **Upload-Skript:** Der Probelauf nimmt jetzt für schon hochgeladene Mods die echten Datei-IDs. Mods also zuerst
  hochladen, dann sind die geprüften Zips die, die hochgehen. Bei V1.6.11 waren alle Einträge und CRCs gleich. Ein
  Probelauf lädt nie einen Mod hoch; vorher hätte er einen Mod hochgeladen, der in keinem Pack steht.

## V1.6.12 (16.12.2026, abends): Claims, Homes, 105 Mod-Updates, Community-Server in der Serverliste

Freigabe des Nutzers am 16.12. um 20:00 UTC: „PvP können wir anlassen. Schlafen machen wir 50 %, und wenn es noch Updates
von Mods gibt, dann kannst du die noch in 1.6.12 mit aufnehmen, alles testen und dann hochladen.“ Damit kam V1.6.12
zwei Tage vor der Wochenrunde (18.12.) heraus.

**Inhalt:**
- **Quest Icons 1.3.8** (10363563, hochgeladen 20:12, freigegeben 20:18 UTC):
  - Option `default_servers`: Der Dreamcraft Community Server steht oben in der Serverliste. Eigene Server des
    Spielers bleiben erhalten.
  - Tasten-Migration: Spell Hotbar 1–4 liegen auf X, Z, Feststelltaste und Maustaste 4. Eigene Belegungen der Spieler
    bleiben.
- **Neu im Pack:**
  - Open Parties and Claims 0.34.1: Claims, Partys und Schutz, mit Xaero-Karte. Die Party-Taste G ist frei.
  - MezzConfig 0.7.4: Das neue JEI 31.25 braucht es, auch auf dem Server.
  - Nur im Server-Pack: Essential Commands 0.42.0 (Homes, TPA, Spawn, Warps, /back) und ServerCore 1.5.21 (dynamische
    Sicht- und Simulationsweite).
- **105 Mod-Updates** (alle fremden Mods mit neuerer 26.3-Datei, Liste im Changelog):
  - Darunter Fabric API 0.169.4, JEI 31.25, Iris 1.12.3, Sodium 0.9.4, FancyMenu 3.11.2, Drippy 3.2.1, Collective 9.1,
    Moog's Structure Lib 4.1.1 und Visuality 0.8.0.
  - Tectonic bleibt bei der stabilen Version: 3.1.0 ist eine Beta und ändert das Gelände, an der Grenze zu schon
    erzeugten Chunks gäbe es Kanten.
  - Prüfung der Abhängigkeiten aller Jars samt eingebetteter Jars (`$SP/p1/upd1612/tools/depcheck.py`, statisch aus
    `fabric.mod.json`): 0 Probleme, nachdem MezzConfig dazukam.
- **Meißel-Taste (Rechiseled 1.3.0):** Der Meißel öffnet sich jetzt auch per Taste aus dem Inventar oder einem
  Trinket-Platz (Rechtsklick in der Hand geht weiter). Rechiseled legt die Taste auf N, wo schon Voice Chat (aus) und
  die Nachtsicht von Tech Reborn liegen. Vanilla 26.3 löst bei doppelter Belegung alle Bindungen aus. Eine neue
  Migration (`dreamcraft-rechiseled-chisel-key`) legt sie deshalb auf das freie Komma. Eigene Belegungen bleiben.
- **Dateien:** Client 10365462 und Server-Pack 10365464, beide um 22:06 UTC hochgeladen und um 22:11 bzw. 22:16 UTC freigegeben (Plan `plan-2026-12-16-v1612.json`; Overlay: `EssentialCommands.properties`, `questsicons/pack_options.json`, `bhmenu/bhmenu.properties`, `servercore/config.yml`). Die hochgeladenen Zips sind Eintrag für Eintrag (CRC) gleich mit den geprüften. Modpack-Repo `26.3` = `966d73a` beim Upload, danach `06089e6` (Spawn-Claim, nur Werkzeuge).

**Release-Check gegen V1.6.11:** Der erste volle Lauf (RUN2, 21:09–21:42 UTC) hatte 111 von 115 PASS. Die vier FAIL waren drei Fehler des Checks selbst und das echte Doppel auf N (siehe unten). Nach den Fixes wurden die Zips neu gepackt; nur `pack_options.json` war anders. Dann liefen die betroffenen Teile noch einmal (RUN3, `--only static,keys,server`, 21:51–22:04 UTC): **65/65 PASS**. Darunter: V1.6.11-Welt lädt in V1.6.12 ohne Fehler, 14.795 Blöcke und 17.395 Items des V1.6.11-Kanarienvogels sind da, Chunky in vier Dimensionen, Befehle, Questbuch 16/372 auf dem Server. Alles andere aus RUN2 (neue Welt, Questbuch, Registries, Crafting über alle Rezepte, Kochtisch, Kisten) gilt unverändert. Vergleichsbasis V1.6.12 mit dem Bericht beider Läufe: `research/dreamcraft-releases/V1.6.12/`.

**Fünf Fehler im Release-Check selbst** (beim ersten Vergleich gegen eine Vorversion gefunden und behoben):
- **Tasten-Phase (Modpack `f87359d`):** Fabrics Client-Gametest schreibt `options.txt` schon beim Spielstart. Die Prüfung
  „`options.txt` gab es vorher nicht“ war deshalb immer falsch. Ein Pack ohne Standard-Server meldete außerdem ein
  leeres Ergebnis als Fehler.
- **Kanarienvogel, unbekannte IDs (Modpack `aa8c580`):**
  - Die Registry-Liste kommt vom Test-Client, und der läuft in Fabrics Entwicklungsumgebung. Dort registriert die
    RPG-Serie (Spell Engine) 14 Aether-Waffen ohne den Aether-Mod, und Formations registriert seinen Template-Editor.
    Spieler und Server haben diese 15 Items nicht.
  - Schon eine unbekannte ID verhindert, dass eine Funktion lädt. Die Bau-Funktion des Kanarienvogels fehlte deshalb
    ganz.
  - Jetzt prüft Start 1 jede ID in einer eigenen Funktion (Probe-Datenpaket, über 32.000 Funktionen, dazu eine
    Kontroll-ID, die scheitern muss). Was der Server nicht kennt, bleibt aus dem Kanarienvogel. Es muss mit Begründung
    in `continuity_allow.json` unter `client_only` stehen, sonst gibt es FAIL. So fällt auch ein Server-Pack auf, dem
    ein Inhalts-Mod fehlt.
- **Doppelte Tasten durch JEI (Modpack `160c681`):** JEI 31.25 trägt seine Tasten jetzt mit Zusatztaste in die
  Steuerung ein (Strg+F, Umschalt+Bild auf, Strg+Linksklick …). Der Tasten-Dump sieht nur die Grundtaste und meldete
  63 neue Doppel (F, O, Bild auf/ab, linke und rechte Maustaste). JEI reagiert auf sie nur mit der Zusatztaste und nur
  in seinen eigenen Fenstern. `continuity_allow.json` nimmt unter `keys` jetzt auch Bindungsnamen; die 14
  JEI-Bindungen stehen dort mit Begründung. Echt war nur das Doppel auf N (Meißel, siehe oben).
- **Kanarienvogel, Blöcke ohne Halt (Modpack `afdadd3`):** Start 3 meldete 255 der 15.050 Blöcke aus V1.6.11 als
  „weg“: Pflanzen und Saaten ohne Boden, Laub, Sand und Kies, Laternen, Ambosse, halbe Betten und Särge. Direkt aus
  den Region-Dateien der gespeicherten V1.6.11-Welt gelesen, waren genau diese 255 schon dort Luft. Sie brachen,
  während der V1.6.11-Server nach dem Bau weiterlief (ein Client trat bei und craftete), nicht im Update. Start 3 liest
  diese Blöcke jetzt vor dem Start aus den Region-Dateien der Vorversion (`continuity.canary_saved_air`, auch das neue
  Palettenformat von 26.x) und zählt sie nicht. Dass keine Block-ID fehlt, zeigt ohnehin der Registry-Vergleich.
- **Befehle (Modpack `966d73a`):** `help back` gibt für Befehle ohne Argumente gar nichts aus. /back, /afk und
  /gametime galten deshalb als stumm, obwohl Essential Commands sie hat. Die Prüfung liest jetzt einmal die ganze
  `help`-Liste der Konsole. /extinguish steht nicht mehr auf der Aus-Liste: Das ist der gleichnamige Befehl von
  WorldEdit (nur für OPs). Der eigene von Essential Commands ist aus (`enable_extinguish=false`).

**Sichtprüfung** (`vis.sh`, Szene `film`): Das FancyMenu-Titelbild mit „Rent a Server“ erscheint, Iris 1.12 mit
Complementary r5.10.1 rendert Schatten, Wolken und Wald.

**Vergleichsbasis V1.6.11** (`research/dreamcraft-releases/V1.6.11/`, Archiv `5d9a0aa`): zwei Läufe auf den
veröffentlichten Zips, der zweite 37/37 PASS. Der Kanarienvogel hat 15.050 Blöcke und 17.395 Items in 645 Truhen.

**Community-Server:** Spawn-Claim: Das Datenpaket `dreamcraft-spawn-claim` (Claim beim ersten Spieler) ging nicht und ist gelöscht. Minecraft parst Funktionen auf einem Worker-Thread, und dort lädt das `server`-Literal von OPAC nicht („Failed to load function … Incorrect argument“). Außerdem verlangt OPAC, dass der ausführende Spieler selbst OP ist (Stufe 2) oder die Berechtigung hat. Fertige Claim-Dateien hochladen geht auch nicht: Die Datei-Schnittstelle von Bisect schreibt nur Text (UTF-8), die Claim-Dateien von OPAC sind binäres NBT. Neuer Weg: `tools/community-server/spawn_claim.py` schickt `execute as iwaL run oclaims server claim 416 208 511 303 anyway` über die Konsole (`watch` wartet, bis iwaL online ist) und prüft den Schutz selbst mit TNT in einem Steinwürfel hoch über dem Spawn. Test genau dieser Befehle (`SpawnClaim -Pconsole`): 7/7 PASS. `/spawn set` (Essential Commands) braucht einen OP der Stufe 4, der am Spawn steht: Das macht iwaL selbst.

## V1.7.0 (vorbereitet 17.12.2026): das große Update

Auftrag des Nutzers am 17.12. (gegen 19:40 UTC): keine V1.6.13, sondern eine neue Major-Version mit seiner Mod-Liste,
jeder Mod einzeln getestet, das ganze Pack funktionsfähig, bestehende Welten spielbar, Quests wo sinnvoll, Admin-
Werkzeuge für den Community-Server, /rtp für alle. „Qualität 100 %, make no mistakes.“ Hochladen und Server-Update
erst nach seiner Freigabe. Arbeitszweig im Modpack-Repo: `dreamcraft-1.7`.

**Inhalt (Client 319 CurseForge-Mods statt 255, Server-Pack 274 Jars statt 215, 580 MB):**
- **67 neue Mods** (Liste und Testergebnis je Mod auf der Übergabeseite und in `$SP/maj/plan.json`):
  - Welt: CTOV, Villages&Pillages, Epic Structures (Villages, Dungeons, Jungle Temples, Igloo, Witch Huts),
    Formations Overworld und Nether, Explorify, Underwater Village, Incendium, Promenade, Minion's Mining Dimension,
    End Remastered 6.2.2, AdventureZ, More Axolotl Variants (+ API), Snow Under Trees, Let Me Despawn (+ Almanac Lib,
    Dungeon Config).
  - Bauen: Decocraft, CobbleFurnies, Additional Lights, Factory Blocks, Chimes, Macaw's Holidays, Connected Glass,
    Chisel Reborn (+ Cryonic Config), Dark Paintings, Paintings++, Crate Delight.
  - Essen: Croptopia, Chef's Delight, Squat Grow, Easy Mob Farm.
  - Helfer: Energized Power, Time in a Bottle, XP Tome, Crafting on a Stick, OpenBlocks Elevator, Totem Slot,
    Bartering Station, Immersive Melodies, Jump Over Fences, Hullspark Death Log, MezzConfig GUI.
  - Grafik und Leistung: Euphoria Patches, BetterF3, Better FPS Render Distance, Fancy World Animations, Ambient
    Environment, Extreme Sound Muffler, Default Options, FastBoot (nur Client); Particular Reforged (+ BaguetteLib),
    Biome Music, Krypton, Chunk Sending, Load My F***ing Tags, Better Compatibility Checker.
  - Nur Server-Pack: InvView, Melius Vanish, FastRTP.
- **5 Updates:** Collective 9.2, Farmer's Delight Refabricated 3.6.32, Fusion 1.3.17.1, SuperMartijn642's Core Lib
  1.1.28.1, Trash Cans 1.1.3. Neu-Scan aller 321 Mods um 21:20 UTC: sonst nur die Tectonic-Beta 3.1.0 (bleibt draußen,
  siehe V1.6.12).
- **Stoneworks bleibt auf 26.3.4:** 26.3.5 löscht 16 Blöcke und Items (Treppen und Mauern aus geschnittenem
  Sandstein und rotem Sandstein; Quarzziegel-Stufe, -Treppe und -Mauer; Mauern aus dunklem Prismarin,
  Prismarinziegeln, Purpur, Quarz, Glattstein und glattem Basalt; Stufe und Treppe aus glattem Basalt; Glattstein-
  Treppe) und damit 9 Blöcke von Diagonal Walls. In bestehenden Welten wären sie verschwunden. Gefunden hat es der
  Registry-Vergleich des Release-Checks gegen V1.6.12 (`$SP/maj/upd/excluded.json`).
- **Nicht aufgenommen (mit Grund):**
  - JAMD + Trenzalore: Dem Client-Teil von Trenzalore 26.3.0.0 fehlt eine Mixin-Klasse, der Client hängt beim Start.
    Ersatz: Minion's Mining Dimension (flache Graswelt über Stein und Tiefenschiefer mit allen Erzen).
  - Nameless Trinkets, Fancy Trinkets (+ McJtyLib): brauchen Trinkets Updated 4.2.1, das es nur auf Modrinth gibt.
  - Just Enough Breeding 3.4.1: 51 kaputte Datendateien, der Server startet nicht.
  - C2ME (nur Alpha), Amplified Nether (laut Stardust Labs unverträglich mit Incendium), Geophilic (überschreibt
    Vanilla-Biome, Streit mit Terralith), Sparse Structures (Structurify reicht), Cull Leaves (MoreCulling reicht),
    Loot Integrations + ATi-Zusatz (noch mehr fremde Beute), DeathLogPlus (nur Client), Carpet (zu groß für den
    Zweck), Simple Discord Rich Presence (braucht eine eigene Discord-App des Nutzers; CraftPresence läuft).
  - Nicht für 26.3 auf CurseForge: Fastload, TabTPS (nur Modrinth). Vom Nutzer gestrichen: Litematica, Simple Heads,
    Easy Bundles.

**Einstellungen (pack/overrides):**
- **RPG-Rüstung aus den Kisten** (`config/rpg_series/loot_equipment_v2.json`):
  - Spell Engine (RPG Series) streut Beute auf zwei Wegen ein: feste Injektoren für 248 Tabellen und einen
    „Fallback“ für alle übrigen Kisten-Tabellen (152 davon bekamen Rüstung, z. B. Dungeons and Taverns, Epic
    Structures, ATi Structures). Beide sind jetzt ohne Rüstungs-Einträge.
  - Spell Engine gibt **jedem Item eines Tags** das Gewicht des Eintrags (`LootHelper.buildPool`). Die Rüstungs-Tags
    haben 24 bis 32 Items, Waffen 13 bis 21, Schmuck 3 bis 12. Rüstung war also gut die Hälfte jedes Pools. Ohne
    Ausgleich kamen Waffen und Schmuck doppelt so oft (Test: 599 statt 300). Die Würfe jedes Injektors sind deshalb
    mit dem Rest-Anteil (Gewicht × Tag-Größe) skaliert, Wüstentempel z. B. 1,0 → 0,467. Spell Engine würfelt
    Bruchzahlen als Binomialverteilung (`applyRolls`), der Erwartungswert bleibt genau.
  - Die 6 Tabellen, die nur Rüstung hatten, behalten einen Injektor ohne Einträge. Der spritzt nichts ein, hält aber
    den Fallback fern (`configure` kehrt bei vorhandenem Injektor zurück).
  - In den eigenen Gebäuden der Klassen-Mods (Bogenschießplatz, Kaserne, Mönchsklause, Magierturm, Juwelier) bleibt
    die Klassenrüstung; sie steht dort in den Tabellen der Mods selbst.
- **/rtp für alle:** Essential Commands registriert sein /rtp mit Stufe 2 (`ECPerms.require(randomteleport, 2)`); mit
  `use_permissions_api=true` fiele jeder Befehl ohne Rechte-Mod auf Stufe 2 zurück (`max(2, level)`). Deshalb FastRTP
  (Server, `requirePermission=false`): `config/fast-rtp.json` mit bis zu 2.000 Blöcken je Achse um die
  Weltgrenzen-Mitte 0/0, auf einer der beiden Achsen mindestens 300. FastRTP sucht in einem Quadrat
  (`PositionLocator`: eine Achse 300–2.000 in Chunks, die andere ±2.000), diagonal also bis etwa 2.830 Blöcke weit.
  180 s Pause, Ozeane, Flüsse und Strände gesperrt. Das eigene /rtp von Essential Commands ist wieder aus.
- **Dörfer:** Epic Villages setzt `minecraft:villages` auf 70/30. `config/structurify.json` stellt Vanilla 34/8
  (Salt 10387312) wieder her.
- **Ladebildschirme:** FancyMenu-Layouts für `level_loading_screen`, `connect_screen`, `progress_screen`,
  `generic_dirt_message_screen`, `generic_waiting_screen` und `disconnected_screen` mit `loading_dark.jpg` (das
  Drippy-Motiv, weichgezeichnet und abgedunkelt; Werkzeug `tools/loading_layouts.py`).
- **Tasten:** Default Options mit `config/defaultoptions/keybindings.txt` für neue Installationen: die 10 Pack-Tasten
  und 5 neue Tasten, die sonst doppelt lägen. Ohne Taste starten: AdventureZ Feueratem (sonst ^, mit dem
  Werkzeugwechsel des Rucksacks) und Sinkflug (sonst linke Alt, mit Effortless Building und Shoulder Surfing), das
  Fenster von Dungeon Config (sonst K, mit Iris und Crafting Tweaks) und „Crafting on a Stick: Curios öffnen“ (sonst V;
  der Stick geht weiter per Rechtsklick). Der Teleporter von Energized Power liegt auf der freien rechten Strg-Taste
  (sonst V). Bestehende Spieler bekommen die Pack-Tasten weiter über die Quest-Icons-Migration; eigene Belegungen
  bleiben.
- **Sonst:** Better Compatibility Checker „Dreamcraft 26.3“ / Version (setzt `repack.py`), Time in a Bottle höchstens
  ×32, Particular ohne Effekte, die andere Mods schon zeigen (Blätter, Regen, Wasserfälle, Glühwürmchen), Dungeon
  Config ohne Titel-Knopf, End Remastered mit fertigen Configs. Die Server-README listet die Befehle
  (`pack/server_readme_commands.txt`, `repack.py --readme-add`) und nennt die echte Mod-Zahl.
- **Quests:** 372 → 438. Neues Seitenkapitel Croptopia (16 Quests); End-Kapitel: erste Quest „Eyes of the End“
  (Schlüssel bleibt), 16 optionale Augen-Quests mit Fundort; dazu Energized Power, AdventureZ, Bergbau-Dimension,
  neue Helfer, Deko, Chef's Delight, Crate Delight, neue Strukturen, Incendium (`tools/dc_quests_v17.py`). Keine alte
  Quest verschoben oder umbenannt. Die Start-Quests von AdventureZ und Energized Power sagen, wo die Drachen-Tasten
  zu binden sind und dass der Teleporter auf rechter Strg liegt.

**Tests:**
- Funktionstest jeder Mod im Einzelspieler (`tools/dctest`, Szene `newmods`, Plan aus `$SP/maj/tools/mkplan_newmods.py`):
  Läufe nm1 bis nm6. Fehlschläge unterwegs waren Fehler des Tests (End-Remastered-Augen gehen nur in einen
  vollständigen Ring aus 12 Rahmen, Blickwinkel beim Stuhl, Axolotl-Varianten sind eine Daten-Registry, kein Item)
  und wurden korrigiert.
- Neue Schritte im Harness: `modcfg`, `dist`, `locatetp`, `fwdjump`, `call`, und `-Pserver=HOST:PORT` (der Test-Client
  tritt einem Server bei).
- Server mit Test-Client (`$SP/maj/tools/server_session.sh`, `server_e.sh`, Plan `mkplan_admin.py`, Kopien unter
  `research/dreamcraft-v170-2026-12-17/tools/`): jeder Befehl der Server-README einmal im Spiel. Als OP: spark,
  `/ledger status`, InvView, Vanish, Death Log, Death Backup (Tod mit 3 Diamanten, Items weg, `load … confirm`, wieder
  3 Diamanten), `/spawn set`, `/warp set`. Als normaler Spieler: `/home set|list|delete`, `/home <Name>`, `/tpa` und
  `/tpaccept`, `/warp list` und `/warp tp`, `/back`, `/spawn`, `/oclaims claim`, `/oparties create`, `/rtp` (mit
  180 s Pause in der Aktionsleiste), `/rtpback`; jeder Teleport mit gemessener Zielposition. Nicht erlaubt: `/vanish`,
  `/view`, `/deathbackup`, `/ledger`. Endstand **40/40 PASS** (adm9, 18.12., 00:31 UTC); Server-Log nur mit den zwei
  bekannten Meldungen (Taverne, Walkers).
- Was die Läufe davor fanden: Die erste Befehlsliste der README nannte `/sethome`, das es in Essential Commands
  0.42.0 nicht gibt (Homes: `/home set <Name>`, `/home <Name>`), `/opac` statt `/oclaims` und `/oparties`, und
  `/deathbackup load <Spieler>` statt `/deathbackup load <Nummer> <Spieler> confirm` (Death Backup fragt nach, weil es
  das aktuelle Inventar ersetzt; das wird vorher selbst gesichert). Die README ist korrigiert (Modpack 317f361). Der
  Test selbst hatte zwei Fehler: Er zählte eine Fehlermeldung als Treffer, weil sie den getippten Befehl wiederholt
  (jetzt beginnt jede positive Erwartung mit einem Ausschluss von „Unknown or incomplete command“ und `<--[HERE]`),
  und er maß den /rtp-Abstand im Kreis (2.227 Blöcke bei 1122/1925), FastRTP wählt aber je Achse; der `dist`-Schritt
  kann jetzt `"metric": "square"`.
- Kisten (`loottest.py`, Konsole des Test-Servers): V1.6.12-Config 381 Rüstungen und 300 Waffen/Schmuck in 68 × 15
  Würfen; ohne Rüstung und ohne Ausgleich 599; Endstand siehe Übergabeseite. 152 Fallback-Tabellen × 15: 0 Rüstungen.
- Dörfer (`villages.py`, gleicher Seed, 25 Punkte): 17 an derselben Stelle wie in V1.6.12 (CTOV tauscht dort nur das
  Aussehen), 8 finden ein näheres neues CTOV-Dorf in Biomen ohne Vanilla-Dorf.
- Questbuch: `qcheck.py --game` gegen den Registry-Dump von 1.7: 438 Quests, 0 Probleme (vorher ein falsches Icon,
  `adventurez:spawn_mammoth`). Alle 17 Kapitel im Spiel angesehen.
- Shader: Complementary r5.10.1 mit Euphoria Patches 1.11.7 lädt und rendert.
- Update-Scan, Größe (CurseForge erlaubt laut Hilfe-Center Dateien unter 2 GB).

**Release-Check gegen V1.6.12** (`tools/dctest/release_check.py`, Bericht im Archiv unter
`research/dreamcraft-v170-2026-12-17/`):
- Erster Lauf (22:06 UTC) abgebrochen, nachdem der Registry-Vergleich Stoneworks 26.3.5 erwischt hatte (16 Items und
  25 Blöcke fehlten). Außerdem: Nether 41/49 Chunks, als das Bild stand (Prüfung zu früh), und zwei unbekannte, harmlose
  Logzeilen (Promenade, End Remastered über Repurposed Structures).
- Zweiter Lauf (22:52–23:26 UTC) mit Stoneworks 26.3.4: **119/121 PASS**. Darunter: kein Block, Item, Mob, keine
  Struktur, Biom oder Dimension von V1.6.12 fehlt (Items 17.874 → 22.464, Blöcke 15.586 → 19.712); Questfortschritt
  und abgeholte Belohnungen bleiben (372 → 438 Quests, 434 Belohnungen); jedes Crafting-Rezept wird gefunden;
  Kochtisch und Loot-Kisten gehen; Chunky in vier Dimensionen; alle Befehle; die Welt von V1.6.12 lädt ohne ERROR,
  alle 15.576 Blöcke und 17.858 Items der Testwelt sind da; der Test-Client tritt bei, bekommt das ganze Questbuch,
  und die 16 erledigten Quests bleiben erledigt. Neuer Kanarienvogel: 19.708 Blöcke, 22.448 Items in 832 Truhen.
- Die zwei FAIL: Croptopias Zimt-Stämme haben kein Bretter-Rezept (so gewollt; jetzt in `Crafting.BY_DESIGN`) und
  neue Doppelbelegungen (^ und K). Teillauf rc17b (`--only static,crafting,keys`, 23:30–23:41 UTC): Crafting PASS, aber
  zwei weitere neue Doppel (linke Alt, V); die Zeile im Bericht kürzt, deshalb alle 12 neuen Paare selbst gegen
  `keys.json` von V1.6.12 gerechnet. Alle 5 Tasten über Default Options gelöst (siehe Einstellungen). Teillauf rc17c
  (`--only static,keys`, 23:43–23:53 UTC): **24/24 PASS**, auch beim Update einer V1.6.12-Installation (252 eigene
  Belegungen bleiben, keine neue Doppelbelegung, eigene Server bleiben in der Liste).
- Danach nur noch der /rtp-Satz der Server-README geändert und neu gepackt: Vergleich der Zip-Einträge (CRC) gegen den
  geprüften Stand: Client gleich, im Server-Pack nur `README.txt` anders.
- Speicher: Der Server-Teil (Server und Client gleichzeitig) lief erst mit 4G + 4G durch.

**Folgen für bestehende Welten:** Blöcke, Items, Quests und Tasten bleiben (Release-Check). Neue Strukturen und
Biome nur in neuen Chunks. Incendium ersetzt das Nether-Gelände (`data/minecraft/dimension/the_nether.json`,
`noise_settings/nether.json`): an der Grenze zu erkundetem Nether gibt es Kanten, und neue Nether-Chunks brauchen
etwa doppelt so lange (Release-Check: 49 Chunks in 25 statt 12 s; `WorldCheck` wartet dafür jetzt bis zu 60 s). End Remastered: Enderaugen lassen
sich weder werfen noch einsetzen (`USE_EYE_OF_ENDER`, `THROW_EYE_OF_ENDER` = false), 12 verschiedene Spezial-Augen
öffnen das Portal; die Augen gehen auch in Vanilla-Rahmen (sie werden dabei zu Ancient Portal Frames); offene Portale
bleiben offen.

**Bekannte Meldungen:** Repurposed Structures findet `endrem:minecraft/chests/simple_dungeon` nicht (End Remastered
verweist auf eine Tabelle, die es nicht mitliefert; nur in der Entwicklungsumgebung gesehen, der Server-Test hatte es
nicht). Iris warnt über Block-IDs von Mods, die nicht im Pack sind. Auf dem Server loggt Walkers 8.4.0 bei jedem
Beitritt und Respawn „PlayerAbilityLibIntegration couldn't succeed“: Es nimmt das Fliegen über PlayerAbilityLib (in
Essential Commands 0.42.0 enthalten) zurück, bevor der Spieler fertig gebaut ist, und fängt die NullPointerException
selbst ab. Die Jars sind byte-gleich mit V1.6.12, die Meldung gab es dort also auch; harmlos, in `known_errors.json`.

**Nachtrag 18.12.2026 (Rückmeldung des Nutzers, 06:15 UTC):** Er gab die Freigabe zum Hochladen unter Bedingungen:
Quests für QoL-, Schmuck- und Tech-Mods („wenn man die Spieler nicht darauf hinweist, werden sie dieses niemals
finden“), das Kochkapitel mit allen Koch-Mods, keine zu volle Welt („das überlasse ich deinem Judgment“), alles
getestet. Server-Update, wenn niemand online ist, sonst mit 30-Minuten-Ankündigung.
- **Quests 438 → 461** (`tools/dc_quests_v17.py`):
  - Neues Seitenkapitel **Energized Power** (20 Quests vom Hammer bis zum Teleporter). Die Reihenfolge folgt den
    Rezepten im Jar: Silizium aus Nether-Quarz (Ofen), Kabelisolierung = Wolle mit der Schere, der Maschinenrahmen
    braucht einen Siliziumblock, die Metallpresse Stahl aus dem Legierungsofen, der Charger macht Energized Copper,
    der Energizer braucht den Advanced Machine Frame. Die 6 EP-Quests aus Kapitel 3 sind dorthin gewandert;
    Kapitel 3 hat einen Hinweis-Quest. Energized Power und Tech Reborn nutzen beide Team Reborn Energy.
  - Quality of Life: „Too Loud?“ (Muffler-Knopf im Inventar, Extreme Sound Muffler), Bartering Station, Immersive
    Melodies, „Rings and Relics“ (Zubehör-Plätze, Verweis auf Kapitel 4).
  - Kitchen & Farm: Squat Grow; der Start-Quest verweist auf das Croptopia-Kapitel. Alle anderen Koch-Mods
    hatten schon Quests (Farmer's/More/Rustic/Ube's/Chef's Delight, Crate Delight, Storage Delight, Additional
    Additions, Ecologics, Cooking und Farming for Blockheads).
  - Builder: Chisel Reborn; Dark Paintings und Paintings++ beim Namen. Creatures: More Axolotl Variants.
    Atlas: Formations als Häkchen-Quest. Ein eigener Struktur-Tag im Datenpaket `wover-packs/dreamcraft-fixes`
    ging auf dem Server (frische Welt und nach Neustart: `locate structure #dreamcraft:formations` findet), im
    Einzelspieler aber nicht in der ersten Sitzung einer neuen Welt: WorldWeaver meldet das globale Paket erst
    („Found new data pack wover/dreamcraft-fixes“), wenn die Weltgen-Registries schon geladen sind (Registry-Dump und
    QuestRun ohne Tag). Das gilt auch für den BetterEnd-Fix im selben Paket (seit V1.6.x, erst ab der zweiten Sitzung).
    Quest Icons kann bei Struktur-Aufgaben nur eine ID oder einen Tag, keine Liste.
  - Darstellung: Neue 1.7-Quests, die an einer alten Quest hängen, zeigen keine Abhängigkeitslinie mehr
    (`hide_dependency_lines`; vorher kreuzten lange Linien QoL, Atlas, Kitchen und Creatures). Im EP-Kapitel kommt
    der Legierungsofen nach dem Powered Furnace.
  - Extreme Sound Muffler: Sein Knopf lag bei (75, 7) im Inventar unter der Zubehör-Spalte (Trinkets, Totem Slot).
    `config/extremesoundmuffler.json5` setzt ihn auf (158, −14), über die rechte obere Ecke des Inventars.
  - Test: `QuestRun` (dctest) nimmt bei Item-Listen jetzt die letzte Alternative (vorher ClassCastException bei 5
    Quests); Quest Icons zählt jede Alternative (`ItemSpec.isList`).
  - Schon da und vom Nutzer gefragt: Easy Mob Farm, AdventureZ (7), Bergbau-Dimension, Time in a Bottle, XP Tome,
    Crafting on a Stick, Totem Slot, Elevator, Schmuck und Relics (Kapitel 4), Lost Relics (Atlas).
  - Nameless und Fancy Trinkets bleiben draußen: Sie brauchen Trinkets Updated 4.2.1 (nur Modrinth); im Pack ist
    Trinkets 4.2.0.
- **Strukturdichte** (`$SP/maj/tools/density.sh`, `count_structures.py`, `compare_density.py`): gleicher Seed,
  Chunky über 128 × 128 Chunks Oberwelt und 64 × 64 Chunks Nether, gezählt werden die Structure Starts in den
  Region-Dateien.
  - Oberwelt V1.6.12 → V1.7.0: an Land 232 → 264 (+14 %; vor allem 8 CTOV-Dörfer in Biomen ohne Vanilla-Dorf,
    15 Formations, 7 Explorify, 5 Epic), unterirdisch 339 → 340, im Wasser 106 → 179 (Underwater Village 57,
    Formations-Flöße 16).
  - Nether: 87 → 283, davon Formations Nether 85 (Sets `common` 5/2 und `ore_shards` 4/1 Chunks) und Nether-
    Fossilien 26 → 115 (Incendium-Biome; Vanilla-Deko, bleibt).
  - Geändert in `config/structurify.json`: `formationsnether:common` 12/6, `formationsnether:ore_shards` 10/5,
    die 16 Underwater-Village-Sets mit Abstand × 1,5 (60–75/30).
  - Nachmessung: Oberwelt im Wasser 142 (Underwater Village 20), Nether an Land 51 → 90 (Formations 17); der mittlere
    Abstand zum nächsten Bau im Nether 48 Blöcke (V1.6.12: 51).
- **Server-Update:** `server_update.py ... all --announce 30` zählt bei Spielern online im Chat herunter (30, 20, 10,
  5, 2, 1 Minuten, `tellraw`, getestet) und aktualisiert dann; sonst sofort.
- Changelog für CurseForge: `docs/curseforge/changelog-26.3-V1.7.0.md`.
- **Upload (18.12.):** Client-Pack 10404392 um 08:01 UTC hochgeladen (sofort freigegeben, Status 4). Das Server-Pack
  (552,6 MiB) brach fünfmal nach Sekunden mit „Connection reset“ ab. Ursache, gemessen mit unvollständigen Anfragen
  (`$SP/maj/tools/probe_answer.py`: Metadaten und 1 MiB, dann lesen; so entsteht keine Datei): CurseForges Upload-API
  antwortet „413 Payload Too Large“ ab 505,4 MiB, bis 500,0 MiB nimmt sie an. V1.6.12 hatte 453,8 MiB.
  - `tools/slim_server.py` (läuft in `mk17.py` nach dem Bau) lässt im Server-Pack weg, was nur auf dem Client wirkt:
    FancyMenu mit Konkrete und Melody (38 MiB), Skin Layers 3D, Not Enough Animations, Entity Culling, Subtle Effects,
    Particular, Sound Physics Remastered, MezzConfig GUI (mezz_config bleibt, JEI braucht es), Biome Music, Durability
    Tooltip, dazu FancyMenus Bilder in `config/fancymenu`. Dazu WorldEdit (Admin-Werkzeug, nie gewünscht; im
    Client-Pack bleibt es). Jade, AppleSkin und Shulker Box Tooltip behalten ihre Server-Teile. Packen mit Stufe 9:
    261 Mods, 496,7 MiB. `continuity_allow.json` nennt die weggelassenen Mods.
  - Das Client-Pack auf CurseForge ist Eintrag für Eintrag gleich dem lokalen Bau (CRC-Vergleich der heruntergeladenen
    Datei).
  - Release-Check auf dem schlanken Server-Pack (`rc17e`, `--only static,server`): **55/55 PASS**, auch der
    Beitritt mit dem vollen Client (319 Mods) auf dem Server ohne die Client-Mods, das Questbuch (461 Quests) über
    den Server, die V1.6.12-Welt mit 0 Fehlern und alle Blöcke und Items ihres Kanarienvogels.
  - Server-Pack **10404794** um 08:30 UTC hochgeladen (in 17 s, als Zusatzdatei des Clients 10404392). Als
    Server-Pack markieren muss der Nutzer auf CurseForge.
- **Community-Server:** `$SP/maj/tools/serverupdate170.sh` (Kopie in `research/dreamcraft-v170-2026-12-17/tools/`)
  fragt alle 5 Minuten Bisects Katalog ab. Sobald er „1.7.0“ zeigt, folgen der Schnappschuss und
  `all --announce 30`. Um 08:30 UTC waren 5 Spieler online. `server_update.py` (Modpack ea195b6): Antwortet `/list`
  bei laufendem Server nicht, zählt es trotzdem herunter; vorher hätte das als „niemand online“ gegolten.

## V1.7.1 (18.12.2026, hochgeladen: Client 10414512, Server-Pack 10414515): Axolotl behalten ihre Farbe, Decocraft-Spülen stürzen nicht mehr ab

**Community-Server mit V1.7.0:** seit 10:40 UTC (Countdown ab 10:07 für 6 Spieler, Weltsicherung 1,76 GB in
`/sicherung-vor-1.7.0`, 261/261 Mods, 461 Quests, 0 ERROR, BCC „V1.7.0“). Bisects Update ersetzt `mods/` und `config/`
ganz; die Chunk-Loader-Grenzen (nicht im Pack) standen danach auf „unbegrenzt“ und sind live zurückgesetzt.

**Fehler:** More Axolotl Variants API 2.4.0 (neu in V1.7.0) liest das alte Feld `Variant` nur als Text. Vanilla 26.3
speichert dort eine Zahl (0 lucy, 1 wild, 2 gold, 3 cyan, 4 blue), und die API ersetzt Vanillas eigenes Lesen: Jedes
Axolotl einer älteren Welt lädt rosa und bleibt es nach dem Speichern. Im Server-Log als WARN „Failed to decode value
'3' from field 'Variant': Not a string“ (zwei Zeilen je Tier). Eimer sind nicht betroffen (getestet mit einem Werfer:
blau, cyan, gold, wild, lucy richtig). Es gibt keine neuere Version der API.

**Korrektur:** eigene Mod **Dreamcraft Fixes 1.0.0** (`tools/dcfixes`, MIT): Mixin am RETURN von
`Axolotl.readAdditionalSaveData` (Priorität 1500, nach der API). Fehlt das neue Feld `variant` und ist `Variant` eine
Zahl, ruft sie `setVariant(Variant.byId(n))` auf; die API übersetzt das in ihre eigene Variante.
- Getestet auf dem vollen Server: `/summon` mit alten Zahlen und Gegenproben 10/10; echter Ladeweg (Welt ohne die
  API gespeichert, dann geladen): ohne Korrektur 4/4 rosa, mit Korrektur 5/5 richtig; nach Neustart 5/5, ohne Warnung.
- Der Release-Check prüft das jetzt fest (`axolotl_checks`).
- V1.7.1 = V1.7.0 + diese Mod (`tools/mk171.py`): im Client unter `overrides/mods`, im Server-Pack per `--jar`.

**Folgen auf dem Community-Server:** 6 Axolotl umgefärbt, alle wild und inzwischen normal verschwunden (ihre Chunks
haben keine Entities mehr). In der Sicherung gibt es 15 Axolotl, 2 davon mit Namen; die beiden sind in der laufenden
Welt noch unberührt. Eine Jar lässt sich aus dem Container nicht auf den Server laden; die Korrektur kommt mit V1.7.1
über den Bisect-Katalog.

**Zweiter Fund (Release-Check von V1.7.1):** Decocraft 4.0.3 kann eine Welt beim Laden eines Chunks mit einem
StackOverflowError abstürzen lassen. Eine Spüle (`rest_on_below`) fragt die Kollisionsform des Blocks darunter ab; ist
das ein Füllblock, antwortet er mit der Form seines Hauptblocks, und ist das die Spüle selbst, endet es nie. Solche
Füllblöcke legt Decocrafts Fußabdruck-Reparatur beim Laden jedes Chunks. Nachgestellt (`tools/dctest/deco_test.py`,
Speichern und Neustart): Spüle auf Spüle, Spüle frei und Spüle neben einer Arbeitsplatte zusammen → Absturz; Spüle auf
einer Arbeitsplatte allein → kein Absturz. Gefunden hat es der Release-Check, weil sein Kanarienvogel alle
Decocraft-Blöcke ohne Füllblöcke nebeneinander setzte; der Kanarienvogel lässt Decocraft-Blöcke jetzt aus, der von
V1.7.0 ist neu gebaut.
- **Dreamcraft Fixes 1.1.0:** `@WrapMethod` an `DecoAnimatedBlock.restOffset`; wird die Auflage einer Position erneut
  gefragt, während sie noch berechnet wird, gibt es 0 (die Spüle steht auf ihrem Block). Eigene optionale
  Mixin-Konfiguration, nur mit Decocraft. Getestet: alle Anordnungen zusammen ohne Absturz, der alte Kanarienvogel
  (mit dem Füllblock unter der Spüle) lädt.
- Community-Server: Ledger findet seit dem Update keine platzierte Spüle.

**Spielermeldung „durch die Welt gefallen nach dem Wiederbeitritt“:** Neuer fester Test (`RejoinCheck`, siehe Testliste).
V1.7.1: Einzelspieler 6/6 und Server 6/6 (auch nach einer Reise in neues Land). Der Fehler kommt nicht aus dem Pack; der
Spieler hatte eigene Mods dazugenommen.

**Prüfung der hochgeladenen Zips:** voller Release-Check 122/122 (rc171c), dazu `rejoin` 6/6 + 6/6 (rc171r4, rc171r5).

**Neu gebaut ohne eigene Jar (18.12., 16 Uhr, Wunsch des Nutzers):** Eine Jar, die nicht auf CurseForge liegt, darf
nicht ins Modpack. Die beiden Korrekturen von „Dreamcraft Fixes“ stecken jetzt in **Quest Icons 1.3.9** (CurseForge
10414350), zusammen mit den zwei Korrekturen, die bisher in Beach Craft waren (BetterEnd-Baum, Farming-for-Blockheads-
Markt; **Beach Craft 3.4.14**, 10414351, ohne sie). Jede Korrektur hat einen eigenen Schalter in
`config/questsicons/pack_options.json` unter `"pack_fixes"`, alle sind von Haus aus aus; Dreamcraft schaltet alle vier
ein. Die Schalter werden beim Start gelesen.
- Schalter-Test: an = alle vier aktiv, alte Axolotl behalten 4/4 die Farbe, Decocraft-Spülen ohne Absturz; aus = keine
  Korrektur angewendet, Axolotl werden rosa, Decocraft stürzt mit StackOverflowError ab. Client-Start mit dem neuen Pack
  ebenfalls ohne Fehler, Korrekturen aktiv.
- Das neue V1.7.1 ist V1.7.0 plus Quest Icons 1.3.9, Beach Craft 3.4.14 und die Schalter; sonst gleich dem ersten Bau.
  Der erste Upload (10412979 / 10412981) wird gelöscht.

**Community-Server auf V1.7.1 (18.12., 19:15–19:56 UTC):** Bisects Katalog zeigte 1.7.1, bevor das Server-Pack markiert
war, und installierte das Client-Pack. Weil CurseForge „+“ in Dateinamen zu „-“ macht, sortierte der Abgleich Quest
Icons und Beach Craft aus; der Server lief eine Minute ohne sie und ohne 7 reine Server-Mods (niemand war online). Sofort
ohne Speichern gestoppt (mit Freigabe des Nutzers), Jars zurück, Server-Mods vom Server selbst geladen (`files/pull`),
neu gestartet: 261/261 Mods, 461 Quests. Kein Verlust (Log und Entity-Dateien gegen die Sicherung geprüft). Das
Update-Skript gleicht Namen jetzt tolerant ab, lädt fehlende Jars nach und startet nie ohne eine Mod des Packs.

**Spielermeldung „Koreanisch zeigt nur rohe Schlüssel“ (19.12.2026):** Chalk 3.2.0 liefert eine kaputte
`assets/chalk/lang/ko_kr.json` (nach Zeile 5 fehlt ein Komma), Debugify 26.3.0.0 eine kaputte `vi_vn.json`. Minecraft
26.3 fängt beim Laden einer Sprachdatei nur Lesefehler ab; einen JSON-Fehler nicht. Dann lädt die ganze Sprache nicht:
Wer das Spiel mit Koreanisch startet, sieht überall Schlüssel wie `gui.done` (im Testclient nachgestellt: 8 von 8
Stichproben roh); wer im laufenden Spiel umschaltet, bleibt auf Englisch. Alle 120 Sprachen aller Mods geprüft: nur
diese zwei Dateien. Neuere Versionen der beiden Mods gibt es nicht; ein Ressourcenpaket hilft nicht (das Spiel liest
jede Kopie). Korrektur: **Quest Icons 1.3.10**, Pack-Korrektur `lang_skip_broken_files` (überspringt so eine Datei und
nennt sie im Log; nur die Texte dieser einen Mod bleiben englisch). Test: an = Koreanisch beim Start und Vietnamesisch
nach dem Umschalten richtig; aus = rohe Schlüssel. **V1.7.2** = V1.7.1 + Quest Icons 1.3.10 + Schalter an (statischer
Release-Check 11/11), hochgeladen und freigegeben am 19.12.: Quest Icons 1.3.10 = 10435542, Client 10435639, Server-Pack
10435640. Community-Server seit 21:12 UTC auf V1.7.2 (261/261 Mods aus dem markierten Server-Pack, 461 Quests;
ein zu großes Server-Log stoppte die Kette kurz nach dem Countdown, Skript repariert und fortgesetzt).

## V1.8.0 (22.12.2026, hochgeladen: Client 10526378, Server-Pack 10527047): RFTools, Nameless Trinkets, eigene Vein-Miner-Taste

- **Neu im Pack:** Nameless Trinkets und alle acht RFTools-Mods (Base, Power, Utility, Builder, Storage, Control, Dimensions
  und McJtyLib), dazu 33 Mod-Updates. Der Client hat 328 Mods und 2 Shader, der Server-Pack 269 Mods. (Profet's Veinminer
  und Iron Furnaces kamen schon mit V1.7.3, ihre Quests kommen jetzt.)
- **Quests: 597 in 22 Kapiteln.**
  - 114 neue Quests zu RFTools (vier Kapitel) und Nameless Trinkets. Die RFTools-Reihe führt vom ersten Generator über
    Lager, Builder, Schild und Umgebungsregler bis zur eigenen Dimension.
  - Das Mining-Portal ist Schritt für Schritt erklärt, mit Rezept- und Bauplan-Bildern im Questtext.
  - Iron Furnaces hat 13 Quests, der Veinminer steht im Prolog, vier Quests drehen sich um Seesterne und Kokosnüsse.
- **Vein Miner:** eine eigene Taste in der Steuerung (links neben der 1), Schleichen geht weiter. Die Taste kommt aus Quest
  Icons 1.3.14 (Schalter `vein_miner_key`).
- **RFTools und Claims:** Builder, Schild und Absorber fragten Open Parties and Claims nicht. Der Schalter `rftools_claims`
  in Quest Icons 1.3.14 ergänzt das (19 Prüfungen im Spiel).
- **Bewusst anders:**
  - DecoCraft bleibt auf 4.0.3. Die Version 4.0.6 stürzt mit Sodium Extra 0.9.7 bei jedem Client ab.
  - Vier Sanduhren von Nameless Trinkets sind aus, weil sie die Geschwindigkeit des ganzen Servers ändern.
  - Der Server-Pack kommt ohne spark, fzzy_config und creativecore: CurseForge nimmt höchstens 500 MiB je Datei.
  - Die Taste der Chunk Loaders liegt wieder auf F10.
- **Was Spieler wissen sollten:** Alle RFTools-Mods sind Betas. Auf Fabric gibt es weder das Handbuch noch die
  Sicherheits-Items. Eine neue Dimension ließ den Testclient einmal 13 Sekunden stehen.
- **Geprüft:** Release-Check gegen V1.7.3 111 von 114, Nachläufe 91 von 92 und 6 von 6 (Gründe der Abweichungen stehen in der
  Vergleichsbasis), der verkleinerte Server-Pack 63 von 63. Vergleichsbasis: `research/dreamcraft-releases/V1.8.0`.

## V1.8.1 (23.12.2026, hochgeladen: Client 10548119, Server-Pack 10548121): Slime Boots, Slime Slingshot, Infinite Steak, Korrekturen

- **Neu in Beach Craft 3.4.16 (10547534):**
  - Slime Boots: kein Fallschaden, man federt zurück, Schleichen landet weich.
  - Slime Slingshot: auf den Boden zielen, wie einen Bogen ziehen, loslassen und davonfliegen.
  - Infinite Steak: 20 Sekunden nach dem Essen ist es nachgewachsen. Es braucht Schuppen und ein Herz des Leviathans.
  - Drei neue Quests (Kapitel „Island Life“ und „The Endless Sea“), zusammen 600 in 22 Kapiteln.
- **Korrekturen:**
  - TamaCraft 1.3.7 (10547535): Der Block unter Drachennest, Tierhaus und Hüpfpilz und die Wand hinter dem Bilderrahmen bleiben
    sichtbar. Dasselbe gilt für das Steuerrad aus Beach Craft und 26 Blöcke anderer Mods.
  - Quest Icons 1.3.15 (10547532): kein Rauswurf mehr nach dem Wiedereinstieg neben einem Plattenspieler, der Community-Server
    steht nur noch einmal in der Serverliste, Fliegen in den Feldern der RFTools-Umgebungsregler bricht auf Servern nicht mehr ab.
  - Für Server: Ein Steinbruch, der seinen Strom über Tech-Reborn-Kabel und einen Tesserakt bekommt, kann den Server nicht mehr
    zum Absturz bringen. Laufende Tech-Reborn-Maschinen kosten 1,7 bis 2,8 ms weniger je Maschine (im Test).
- **Update-Anleitung für Server-Betreiber:** kurz im Changelog, ausführlich im README des Server-Packs, beides Pflicht für jede
  Version. Die Schritte sind auf einem echten Server nachgespielt: neuer Ordner und gleicher Ordner, 23 von 23 Prüfungen.
- **Geprüft:** Release-Check gegen V1.8.0: 135 von 135 Prüfungen bestanden (23.12., 12:34–13:38 UTC, mit den hochgeladenen Dateien). Vergleichsbasis: `research/dreamcraft-releases/V1.8.1`.

## V1.9.0 (24.12.2026, hochgeladen: Client 10578385, Server-Pack 10578390): Mystical Agriculture, Aquarium, Korrekturen

- **Neu im Pack:** Mystical Agriculture mit Mystical Agradditions, Mystical Customization, Tiered Crystals und der Bibliothek
  Cucumber (Fabric-Ports von TylerJM). Der Client hat 333 Mods und 2 Shader, der Server-Pack 272 Mods.
- **Quests: 636 in 23 Kapiteln.**
  - Neues Kapitel „8. The Mystic Fields“ mit 35 Quests, 17 davon auf der Hauptlinie: vom ersten Prosperity Shard über die sechs
    Stufen bis Insanium und zur Dracheneier-Pflanze.
  - Der Dream Star braucht jetzt neun Schätze. Neu ist der Insanium Gemstone. Ein schon gebauter Dream Star bleibt gültig.
- **Beach Craft 3.4.17 (10574087):** Das Aquarium nimmt Fische aus Eimern und Dekoration auf, benachbarte Becken verbinden sich,
  jeder Block bringt weitere Fächer.
- **TamaCraft 1.3.8 (10574089):** kein Flackern mehr an Tieren, Möbeln und Items; Plüschtiere stehen als Item richtig herum.
- **Quest Icons 1.3.16 (10574086):** sechzehn neue Pack-Korrekturen. Eine betrifft Storage Drawers (Balanced Fill Upgrade), fünfzehn
  betreffen Mystical Agriculture und Cucumber. Alle sind im Pack eingeschaltet.
- **Weitere Korrekturen:**
  - Die Schmiedevorlage „Superior Armor Upgrade“ der RPG Series liegt wieder in den Kisten der End-Städte. Sie fehlte seit
    V1.7.0, weil beim Herausnehmen der Rüstungen eine ganze Gruppe entfernt wurde, ohne ihren Inhalt anzusehen.
  - Tesseract 1.0.41: Kanäle gehen bei einem Absturz nicht mehr verloren, der graue Knopf „Activate“ trennt nichts mehr.
  - Squat Grow: Ducken verbreitet kein Moos, Gras und keine Blumen mehr. Die Pflanzen von Mystical Agriculture sind
    ausgenommen, sie brauchen die Gießkanne.
  - Gedüngter Ackerboden (Farming for Blockheads) lässt Pflanzen jetzt wirklich schneller wachsen. Bisher war er langsamer als
    normaler Boden, und beim Düngen sprangen Kürbis- und Melonenranken ab. Ursache: Der Mod trägt seine fünf Böden nicht in die
    Block-Tags `grows_crops` und `supports_crops` ein. Behoben in `wover-packs/dreamcraft-fixes`.

    | Stufen in derselben Zeit | normaler Boden | healthy | rich | stable |
    | --- | --- | --- | --- | --- |
    | Weizen, vorher | 1,9 | 1,1 | 0,3 | 0,2 |
    | Weizen, jetzt | 2,2 | 5,8 | 2,2 | 2,2 |
    | Eisenpflanze, vorher | 2,1 | 0,7 | 0,2 | 0,2 |
    | Eisenpflanze, jetzt | 1,9 | 5,7 | 2,2 | 1,9 |
- **Neues Pack auf altem Server:** Ein Spieler mit V1.9.0 kann auf einem Server mit V1.8.1 weiterspielen. Alle 886 geprüften Blöcke aus
  100 Mods sehen dort richtig aus. Umgekehrt lässt ein Server mit V1.9.0 niemanden mit dem alten Pack hinein.

### Mystical Agriculture: Prüfung vor der Aufnahme (23. und 24.12.2026)

- **Ergebnis: aufgenommen mit Änderungen.** Ohne Änderung öffnet das Pack mit diesen Mods keine Welt, und im Spieltest fielen
  mehrere Fehler auf. Alle bekannten sind im Pack oder in Quest Icons behoben.
- **Im Pack geändert:**
  - `config/mysticalcustomization/configure-crops.json`: Sechs Pflanzen sind aus, weil ihr Rohstoff im Pack fehlt (Limestone,
    Marble, Basalt, Apatite, Graphite, Constantan). 76 Pflanzen sind baubar.
  - `config/cucumber-tags.json`: Zinn und Stahl kommen als Barren von Tech Reborn heraus, Silizium von Energized Power.
  - Datenpaket `wover-packs/dreamcraft-fixes`: Gummi und Uran passen zu Tech Reborn, Soul Glass lässt sich abbauen.
  - `config/inventoryprofilesnext/integrationHints/mysticalagriculture.json`: Der Sortierknopf von Inventory Profiles Next lag bei
    drei Maschinen über dem Fach für das Upgrade. Er erscheint dort jetzt nur noch auf der Seite des Spielers.
- **In Quest Icons 1.3.16 behoben (Schalter in `pack_options.json`):** `cucumber_energy_insert`, `cucumber_slot_saved`,
  `cucumber_tool_order`, `cucumber_sync_rate`, `cucumber_big_slots`, `cucumber_take_out`, `cucumber_unknown_items`, `mystical_altars`,
  `mystical_duplicates`, `mystical_claims`, `mystical_enchanter`, `mystical_augments`, `mystical_soul_jars`, `mystical_fuel`,
  `mystical_overlay`. Was jeder Schalter macht, steht im Changelog von Quest Icons.
- **Gemessen:**
  - Erze je neuem Chunk in der Oberwelt: 77 Inferium, 54 Prosperity (zum Vergleich: 73 Eisen, 25 Diamant). Alte Chunks bekommen
    keine, dort hilft die Mining-Dimension.
  - Last: 800 Pflanzen, 1.000 Beschleuniger, vier große Erntemaschinen und 50 Maschinen kosten zusammen rund 2 ms je Tick.
  - Alle 130 Infusionen, 20 Erweckungen, 36 Maschinen-Rezepte und 43 Verzauberungen funktionieren.
  - Aufwand im Überlebensmodus, mit echten Klicks durchgespielt: rund 4.800 Inferium Essence, 10 Diamanten und 22 Gold bis zum
    Insanium Gemstone, rund 13.000 (und etwa 60 Prosperity Ores) für alle Pflicht-Quests bis zur Dracheneier-Pflanze, rund 25.000
    zusammen mit Master Crystal und Netherstern-Pflanze.
  - Dauerlauf: 800 Pflanzen und 44 Maschinen arbeiten einen ganzen Spieltag lang ohne Verlust, der Speicher wächst nicht.
  - Arbeitsspeicher im Einzelspieler: 4.015 MB ohne, 4.059 MB mit den fünf neuen Mods.
  - Shader: Complementary mit Euphoria Patches und BSL zeigen alles. Iris lässt die durchsichtigen Geister-Podeste der Altäre
    aus; Quest Icons zeichnet sie dann wie einen bewegten Block, halb so groß.
- **Gut zu wissen:**
  - Der Port ist inoffiziell. Der Autor lädt neue Fassungen nur noch für Minecraft 26.4 hoch.
  - Wer die Mods später wieder entfernt, verliert ihre Blöcke und Items. Die Welt lädt trotzdem (geprüft).
  - Bessere Maschinen-Upgrades brauchen viel mehr Energie: das beste 96-mal so viel. Kohle reicht dann nicht mehr.
  - Ein Schlag mit der Sense oder mit der Erweiterung „Attack AOE“ trifft auch eigene Haustiere und Dorfbewohner neben dem Ziel. Beide
    Quests warnen davor.
  - Ein Altar, der gerade arbeitet, wenn der Server stoppt, wartet danach auf einen neuen Klick mit dem Stab. Seine Items bleiben.
  - Knochenmehl wirkt auf diese Pflanzen nicht, die Gießkanne und Mystical Fertilizer schon.
  - Jedes fünfte getötete Wesen lässt eine Inferium Essence fallen, auch in automatischen Mob-Farmen mit echten Wesen. Eine
    Sortieranlage braucht dafür einen Platz oder einen Überlauf. Easy Mob Farm ist nicht betroffen (dort stirbt kein Wesen).
  - Der Spawn-Schutz von Minecraft (`spawn-protection`) hält Flächenwerkzeuge und Erntemaschinen nicht auf, auch nicht die Hämmer, die
    schon vorher im Pack waren. Ein Claim schützt den Spawn (auf dem Community-Server ist das so).
  - Eine Erntemaschine von Mystical Agriculture kennt ihren Besitzer nicht. Sie arbeitet für den, dem das Land unter ihr gehört. Steht
    sie auf freiem Land, lässt sie auch den Claim des eigenen Besitzers in Ruhe (steht so in der Quest).
- **Geprüft:** Release-Check 137 von 137, neues Pack auf altem Server 5 von 5, Update-Schritte für Server 23 von 23. Alles lief mit genau
  den Dateien, die hochgeladen sind. Vergleichsbasis: `research/dreamcraft-releases/V1.9.0`.
- **Probe mit der Schaubasis:** Eine Kopie der fertigen Basis lief nacheinander auf V1.8.1 und auf V1.9.0, beide Male mit demselben Ablauf.
  Alle 165 geprüften Maschinen haben Strom, alle 19 Farmarten liefern, die Last ist gleich (24 bis 27 ms je Tick). Der Vergleich Block für
  Block über 1.120 Chunks zeigt nur, was von selbst wächst oder gerade arbeitet. Es ist nichts verschwunden.

## V1.9.1 (24.12.2026, hochgeladen: Client 10584971, Server-Pack 10584972): Korrektur für reine Server

- **Quest Icons 1.3.17 (10584833):** Ein reiner Server konnte eine Klasse von Nameless Trinkets nicht laden und hielt an. Betroffen waren V1.8.0 bis V1.9.0,
  Einzelspieler nie. Schalter `nameless_trinkets_server`, im Pack an.
- **Quest „Bottled Souls“:** Der Text nennt jetzt, wie viele volle Gläser die Samen eines Tieres brauchen (vier Gläser desselben Tieres, ein Soulium
  Seed Base, vier Essences).
- Alle anderen Mods sind dieselben wie in V1.9.0. **Wer V1.9.0 schon auf dem Server hat, tauscht nur zwei Dateien aus** (Schritte im Changelog).
- **Weihnachtsgeschenk (Wunsch des Nutzers, bis nach Weihnachten geheim):** Wer am 24. oder 25. Dezember in einer Welt mit dem Pack spielt, allein oder auf einem
  Server, bekommt einmal pro Welt und Jahr eine Kiste „Christmas Present“ mit 27 Dingen: Slime Slingshot, Slime Boots und Infinite Steak aus Beach Craft, ein
  Christbaum in vier Teilen, Lichterkette und Stiefel, Kakao und Kekse, Feuerwerk, ein Trinket, eine seltene Quest-Kiste, Erfahrungsflaschen, drei Diamanten und
  ein Buch, das alles erklärt. Dazu ein Titel, ein paar Takte Glocken und Schneeflocken. Server geben es neun Stunden länger aus, für andere Zeitzonen.
  - Der Block `presents` steht in `config/questsicons/pack_options.json`. Bis Weihnachten lag er nur in den fertigen Dateien, seit dem 29.12.2026 auch im
    Pack-Repo (807afc7). Es kommt also jedes Jahr wieder, bis der Block gelöscht wird. Wie er aufgebaut ist, steht in `02_quest_icons.md`, Abschnitt 23.
  - **Geprüft** (Einzelspieler 15 von 15, zwei Serverläufe je 3 von 3): Geschenk nach dem Beitreten, um Mitternacht für Spieler, die schon da sind, kein zweites beim
    Wiederkommen, volles Inventar, Kreativmodus. Prüfpläne: `research/dreamcraft-releases/V1.9.1/geschenk`.
- **Beitreten geht in beide Richtungen:** V1.9.0 und V1.9.1 spielen auf demselben Server zusammen.
- **Geprüft:** Release-Check 98 von 98, Dateien und neue Welt auf den fertigen Paketen 38 von 38, Rezepte, Kochen, Kisten und Tasten 42 von 42,
  Server-Update von V1.9.0 auf V1.9.1 23 von 23, neuer Client auf einem Server mit V1.9.0 4 von 4 (auch danach in der eigenen Welt).
  Auf den fertigen Paketen noch einmal 50 von 50: Verlassen und Wiederbeitreten im Einzelspieler und auf einem Server, eine Serverwelt von
  V1.9.0 und Werkbank-Rezepte auf dem Server. Die Dateien, die CurseForge ausliefert, sind Byte für Byte die geprüften.
- **Fehlalarm im Test:** Nach der Prüfung „neuer Client auf altem Server“ stürzte der Test-Client in seiner eigenen Welt ab. Grund war das
  Testprogramm: Es verließ den Server, ohne die Verbindung zu schließen. Der Server gab den Spieler erst nach zwei Minuten auf, und dieses
  späte Ende räumte die Einstellungen der inzwischen geöffneten Welt weg. Der Knopf „Verbindung trennen“ im Spiel schließt die Verbindung
  sofort. Das Testprogramm macht es jetzt genauso, die Wiederholung lief ohne Absturz. Alle 334 Client-Mods durchgesehen: Keiner verlässt einen
  Server auf die falsche Art, keiner greift in den Knopf ein.

## V1.9.2 (30.12.2026, hochgeladen: Client 10726956, Server-Pack 10726960): diagonales Glas, endlose Schublade, zwei Korrekturen für Server

- **Anlass:** Ein Spieler meldete Darstellungsfehler bei diagonalem Glas und Clear Connected Glass. Der Nutzer gab am 29.12. die neue Fassung frei, zusammen mit den
  Korrekturen, die in Quest Icons 1.3.18 warteten.
- **Quest Icons 1.3.18 (10725663):** Verbundenes Glas verbindet sich auch in diagonalen Wänden (Schalter `diagonal_panes`, nur beim Spieler nötig), Tech-Reborn-Tanks behalten
  ihren Füllstand, RFTools geht mit weniger Arbeit durch ein Lager (beide nur auf dem Server nötig), Rezept für die unendliche Schubladen-Erweiterung. Einzelheiten in
  `02_quest_icons.md`, Abschnitt 22.
- **Connected Glass 1.1.15, Fusion 1.3.20, SuperMartijn642's Core Lib 1.1.30:** Seitenränder neben anderen Blöcken, kein Regen mehr durch Scheiben, gefärbtes Glas auf Karten.
  Verbundenes Glas fällt jetzt nur noch mit Behutsamkeit, wie das Glas des Grundspiels (getöntes immer). Blöcke, Gegenstände und Rezepte sind dieselben.
- **Quests:** neue optionale Quest „A Drawer Without a Bottom“ (jetzt 637), „Let the Machines Dig“ sagt jetzt, was der Steinbruch wirklich macht.
- **Beitreten geht in beide Richtungen:** V1.9.0, V1.9.1 und V1.9.2 spielen auf demselben Server zusammen.
- **Wer V1.9.1 schon auf dem Server hat, tauscht vier Mods und vier Dateien aus** (Schritte im Changelog; per Skript nachgegangen: danach
  unterscheidet sich der Server nur noch in der README vom neuen Server-Pack).
- **Geprüft:** Release-Prüfung 140 von 140 (Dateien, Register, Kontinuität, Questbuch, neue Welt, Wiederbeitritt, Server, Chunk-Erzeugung, alle Rezepte, Kochen, Beutekisten, Tastenbelegung); geprüfte und hochgeladene Dateien unterscheiden sich nur in der Dateinummer von Quest Icons im Manifest. Dazu neuer Client auf einem V1.9.1-Server (4 von 4), V1.9.1-Client auf dem neuen Server (4 von 4) und die Update-Schritte V1.9.1 → V1.9.2 (23 von 23). Was CurseForge ausliefert, ist Byte für Byte gleich. Bilder der Glaswände im ganzen Pack: ohne Shader 17 von 17 angesehen, mit Complementary + Euphoria 15 von 17 (bei den letzten zwei lief der Test in sein Zeitlimit).
- **Community-Server:** Läuft seit 30.12.2026, 02:39 UTC mit V1.9.2. Niemand war online, deshalb ohne Countdown, ein Neustart von 94 Sekunden. Getauscht wurden nur vier Mods und fünf Textdateien; Welt, Einstellungen und Datenpakete sind unverändert, alle 35 Korrekturen sind eingeschaltet.

## V1.10.0 (02.01.2027, hochgeladen: Client 10840107, Server-Pack 10840109): Kochen, Einrichten, alle Meldungen der Woche behoben

- **Anlass:** Wochen-Update vom 02.01.2027. Dazu kamen drei Meldungen aus dem Discord, ein Absturzbericht und ein Eintrag auf GitHub (#123). Zwei gemütliche Mods standen seit dem
  30.12. auf der Liste.
- **Neu: Kaleidoscope Cookery Refabricated 1.8.0.3** (1394201): Herd, Wok, Suppentopf, Dampfgarer, Mühlstein mit Tier, Teekanne, 118 Gerichte, Suppen und Tees. Der Mod war beim Port
  ausgeschieden, weil REI seine Rezepte nicht zeigen konnte; JEI kann es. Eigenes Questkapitel „Kaleidoscope Cookery“ mit 16 Quests.
- **Neu: Cluttered 3.0.3 (inoffizieller Fabric-Port 0.1.1)** (1545340): rund 1.000 Möbel und Dekoteile. Sechs Quests im Kapitel „Builder's Dream“. Die Fassung 0.1.1 kam am Tag des
  Updates und behebt, dass man beim Aufstehen von einem Stuhl hängen blieb.
- **Quests:** jetzt 659 in 24 Kapiteln (vorher 637 in 23).
- **Meldungen behoben** (Einzelheiten in `02_quest_icons.md`, Abschnitt 24, und `04_tamagotchi.md`): Kuh im Milchglas auf geschütztem Land, Information Screen von RFTools, Wolf des
  Trinkets „Eclipse Ashes“, Strom der Iron Furnaces für alle Maschinen, Ember Pup in den großen Netherfestungen, Fehlerflut von Woodwalkers im Server-Protokoll.
- **Regen und Schnee** fallen nicht mehr durch die Blöcke der eigenen Mods (Beach Craft 3.4.18, Tamacraft 1.3.9, Quest Icons 1.3.19).
- **Zehn Mod-Updates:** McJtyLib und die sechs RFTools-Mods (Sicherheitskorrekturen für den Mehrspieler, nur zusammen), Tesseract 1.0.41.1, AdventureZ 1.6.3, Cryonic Config 1.0.1.
- **Nicht genommen** (neuere Fassungen vorhanden, kein Anlass): Decocraft 4.0.6, Farmer's Delight Refabricated 3.6.33, Collective 9.13, Neruina 3.3.7, Naturalist 2.1.2,
  BetterEnd/BetterNether/BCLib/WorldWeaver 26.303.0, Nameless Trinkets 1.4.0 (Beta).
- **Server-Pack:** 485,5 MiB von 499,5 MiB. Beach Craft liegt dort jetzt als kleine Fassung ohne Musik und Klänge (23 MB weniger); ein Server spielt keine. Gebaut wird sie vom Mod-Repo mit
  (`raft-<version>-server.jar`) und liegt auf CurseForge als Zusatzdatei neben der normalen.
- **Beitreten:** Erst die Spieler, dann der Server. Mit V1.10.0 kann man auf einem Server mit V1.9.2 weiterspielen, nur die neuen Sachen fehlen dort (4 von 4 Prüfungen, 908 von 908 Blöcken richtig). Mit V1.9.2 kommt man
  nicht auf einen Server mit V1.10.0 („Received 2540 registry entries that are unknown to this client“).
- **Geprüft:** Release-Check 143 von 143 (Dateien und neue Welt 38, Werkbank, Kochen, Wiederbetreten, Kisten und Tasten 48, Server 57). Die Welt von V1.9.2 lädt mit allen 18.656 Blöcken und 23.481 Gegenständen. Bericht und
  Basislinie: `research/dreamcraft-releases/V1.10.0`. Der Server-Teil lief zweimal: Beim ersten Mal fiel dreimal dieselbe Zeile auf („failed to connect to mojang session server“, eine Bibliothek in StrawberryLib). Sie
  kommt vom Testrechner, der Mojangs Anmelde-Server nicht erreicht; V1.9.2 schreibt sie dort auch.
- **Community-Server:** Der Community-Server läuft noch mit V1.9.2. Das Update kommt nach der Regel vom 18.12.2026: Erst markiert der Nutzer das Server-Pack, dann folgt das Update bei leerem Server oder mit 30 Minuten Ansage im Chat.

## Testliste vor jedem Release (ab 16.12.2026, nach V1.6.11 erweitert, nach V1.6.12 nachgeschärft, 18.12. ergänzt)

Auftrag des Nutzers: „Ich überlasse dir auch die Entscheidung, was wir immer testen müssen für die neuesten Versionen.
Mir ist wichtig, craften, Chunk-Generierung, Server, Singleplayer, neue Welt erstellen, Questbuch und Kontinuität
zwischen Versionen, dass nichts verloren geht.“

`tools/dctest/release_check.py` im Modpack-Repo prüft genau die zwei Zips, die hochgehen (Client und Server-Pack).
Ein einziges FAIL heißt: kein Upload. Ein voller Lauf dauert etwa eine Stunde unter dem Build-Lock.

| Bereich | Was geprüft wird |
| --- | --- |
| Dateien | Client- und Server-Pack haben dieselbe Version, dasselbe Questbuch, dieselben Configs und dieselbe Version jeder gemeinsamen Mod. Im Client-Pack liegen keine Spielerdateien (Tasten, Serverliste, Welten, Karten, Questbuch-Einstellungen, Tasten-Journal). Im Server-Pack liegen keine Welt- und Spielerdaten. |
| Kontinuität (Dateien) | Gegen die letzte Version: kein Kapitel, keine Quest, keine Aufgabe, keine Belohnung und keine Mod ist weg. Ausnahmen nur mit Begründung in `tools/dctest/continuity_allow.json`. Geänderte Configs und Mod-Versionen stehen als Info im Bericht. |
| Neue Welt (Einzelspieler) | Die Welt wird erstellt und gezeichnet. Die Oberwelt hat die Terralith-Biome, der Nether BetterNether, das End BetterEnd, und die Raft-Dimension existiert. In allen vier Dimensionen werden neue Chunks erzeugt und gezeichnet (je 7×7 Chunks an einem neuen Ort, mit Bild). |
| Questbuch (Einzelspieler) | J öffnet das Questbuch, es hat alle Kapitel und Quests der Pack-Dateien, und eine Quest lässt sich abschließen. |
| Kontinuität (Spiel) | Gegen die letzte Version fehlt kein Item, Block, Mob, Blockentity-Typ, Effekt, Trank, Beruf, keine Verzauberung, kein Biom, keine Struktur und keine Dimension. Jede ID, die das Questbuch nennt, existiert. |
| Crafting | Inventar (2×2) und Werkbank mit echten Mausklicks: Stamm zu Brettern, Stöcke, Werkbank, Werkzeug, Shift-Klick. Dazu ein Durchlauf über alle Crafting-Rezepte (über 10.000), alle Stämme und alle Bretter. |
| Weitere Szenen | Kochtisch (Cooking for Blockheads), Loot-Kisten (keine Öffnung bleibt leer). |
| Wieder beitreten (seit 18.12.) | Wunsch des Nutzers nach einer Spielermeldung („zum Hauptmenü und wieder rein, dann fällt er durch die Welt“). Einzelspieler: neue Welt, zweimal „Speichern und zum Titel“ und dieselbe Welt im selben Spiel wieder öffnen, eine Reise in neues Land (geprüft, dass sie wirklich stattfindet), dort verlassen und wieder beitreten. Server: beitreten, trennen, wieder beitreten (zweimal), Reise, wieder beitreten, auf der Welt der letzten Version. Nach jedem Beitritt steht der Spieler 10 s nach dem Zeichnen noch auf dem Boden, ist nicht mehr als 2 Blöcke gefallen, und der Chunk unter ihm ist ein echter Chunk (kein Ersatz aus Bobbys Zwischenspeicher); im Einzelspieler ist er auch auf dem Server geladen und aktiv (`RejoinCheck`, Gruppe `rejoin`). |
| Alte Tier-Daten (seit 18.12.) | Axolotl mit der alten Farbe (Zahl im Feld `Variant`) behalten ihre Farbe (`axolotl_checks`, More Axolotl Variants). |
| Sprachen (seit 19.12.) | Jede Sprachdatei (`lang/*.json`) jeder Client-Mod wird so gelesen wie im Spiel. Eine einzige kaputte Datei schaltet sonst die ganze Sprache ab, das Spiel zeigt dann nur rohe Schlüssel wie `gui.done` (Spielermeldung: Koreanisch). FAIL, außer der Quest-Icons-Schalter `lang_skip_broken_files` ist an; dann stehen die übersprungenen Dateien im Bericht. Im Spiel: Szene `lang` (`LangCheck`, startet in der Sprache aus `options.txt` und schaltet um wie das Sprachmenü). |
| Tasten | Neue Installation ohne `options.txt`: Jede Tasten-Migration des Packs (Quest Icons, `key_migrations` in `pack_options.json`) läuft genau einmal, die verlegten Tasten liegen im Spiel und in `options.txt` dort, wo das Pack sie haben will, und keine Taste ist doppelt belegt, die es in der letzten Version nicht war. Update: Mit der `options.txt` und dem Tasten-Journal der letzten Version bleiben alle anderen Belegungen des Spielers erhalten, eine verlegte Taste landet nur dann am neuen Platz, wenn der Spieler sie nie geändert hat, und das Update erzeugt keine neue Doppelbelegung. Erlaubte Doppel stehen mit Grund nach Bindungsnamen in `continuity_allow.json` unter `keys` (zum Beispiel JEI-Tasten, die nur mit Zusatztaste in JEI-Fenstern wirken). Die Tasten jeder Version liegen mit in der Vergleichsbasis (`keys.json`, `options.txt`). |
| Server | Erster Start mit neuer Welt und Neustart. Die Datenpakete des Packs sind aktiv, und das Questbuch ist mit allen Kapiteln und Quests geladen. Chunky erzeugt in allen vier Dimensionen Chunks ohne Fehler. Der Testclient tritt bei, bekommt das ganze Questbuch, öffnet es mit J und craftet auf dem Server. Die Befehle, die Spieler brauchen (Essential Commands: `/home`, `/tpa`, `/back`, `/spawn`, `/warp`; Open Parties and Claims: `/opac`), gibt es, die abgeschalteten (zum Beispiel `/fly`, `/heal`, `/workbench`) nicht; Liste in `tools/dctest/server_commands.json`, gelesen aus einer einzigen `help`-Liste der Konsole. |
| Kontinuität (Welt) | Auf dem Server wird eine Vergleichswelt gebaut: jeder Block des Spiels einmal und ein Item jeder Art in Truhen, dazu die erste Quest jedes Kapitels als erledigt. Sie wird als Vergleichsbasis dieser Version gespeichert. Die nächste Version startet die Welt der letzten mit dem neuen Server-Pack: Kein Block und kein Item darf fehlen (Blöcke, die schon in der gespeicherten Welt der letzten Version Luft sind, zählen nicht: Pflanzen, Sand und Ähnliches fallen oder brechen nach dem Bau), der Client tritt bei, und die erledigten Quests sind noch erledigt. |
| Neues Pack auf dem Server der letzten Version (seit 24.12.) | `old_server.py`: Der neue Client tritt einem Server mit dem letzten Server-Pack bei. Jeder geprüfte Block muss dort richtig aussehen, das Questbuch muss aufgehen, danach läuft eine eigene Welt. Findet verschobene Block-Nummern, die Fabric nicht meldet. |
| Anleitung für Server (seit 23.12.) | `update_steps.py` spielt die Schritte aus dem README auf einem echten Server nach, im neuen und im selben Ordner. Falle bei V1.9.0: Mit nur den neuen `mods`, ohne `config` und `wover-packs`, startet der Server nicht. |
| Logs | Kein unbekannter ERROR in Client- und Server-Logs. Bekannte, harmlose Meldungen stehen mit Grund in `tools/dctest/known_errors.json`. |

- **Nach dem Upload:** `release_check.py --promote OUT` legt die Version als Vergleichsbasis ins Archiv
  (`research/dreamcraft-releases/<Version>/`: Fakten der Zips, Registry, Vergleichswelt, Bericht).
- **Fallen im Game-Test (gefunden 16.12.):** Der Fabric-Client-Game-Test merkt sich die Optionen beim Erzeugen
  und setzt sie vor dem Test im Speicher zurück; Tasten, die ein Mod beim Client-Start umlegt, wären im Spiel
  wieder alt (in `options.txt` aber neu). `KeyFix` übernimmt sie deshalb in einer späten CLIENT_STARTED-Phase.
  Minecraft 26.3 nutzt SDL-Scancodes: In Bytecode heißt `bipush 8` die Taste E, `52` Apostroph, `10` G.
- **Nicht automatisch:** Shader und Bildrate, zwei echte Spieler gleichzeitig, macOS und Windows. Das bleibt Handarbeit
  bei größeren Änderungen.
- **Kanarienvogel ohne Decocraft-Blöcke (seit 18.12.):** Decocrafts Fußabdruck-Reparatur baute aus den dicht gesetzten
  Möbeln eine Endlosschleife; ihre Items bleiben in den Truhen, ihre Block-IDs im Registry-Vergleich.
- **Einzelne Szenen** laufen auch allein (`--only static,world,crafting,cooking,crates,keys,rejoin,server`); Details in
  `tools/dctest/README.md`.

## Community-Server bei BisectHosting (16.12.2026)

Der Nutzer will wieder einen Community-Server. Sein Bisect-Server („Dreamcraft Community Server“, 22 GB RAM) lief
noch mit der 1.20.1-Welt. Am 16.12. wurde er über die Panel-API komplett auf Dreamcraft 26.3 umgestellt. Der
API-Schlüssel steht im Netzwerk-Geheimnis der Umgebung; der Proxy fügt ihn ein.

**Die alte Welt ist erhalten:**
- Ein eigener Instanz-Slot ging nicht, weil Bisect Instanzen auf 15 GB begrenzt und die alte Welt 28,6 GB hat.
- Deshalb liegen alle alten Dateien im Ordner `/alte-welt-1.20.1/` auf demselben Server. Dazu gehören die Welt
  `worldNew` (7.599 Regionsdateien, 22,7 GB), Configs und Mods. Nach dem Verschieben stimmten Anzahl und Bytes überein.
- `ops.json`, `whitelist.json`, die Bann-Listen, `server-icon.png` und `eula.txt` liegen zusätzlich im Hauptordner.
- Das tägliche Backup vom 15.12. (02:01) enthält die alte Welt vollständig.
- Die Instanz trägt jetzt den Namen „Dreamcraft 26.3 (1.20.1-Welt in alte-welt-1.20.1)“.

**Installation:**
- Bisects Katalog-Jar „Dreamcraft 26.3 Fabric“ (Stand V1.6.10) wurde mit `type: "update"` darübergespielt. Damit
  laufen Java 25 (`adopt25`), 22 GB und G1.
- **Vorsicht:** `install` ohne Instanzname löscht alle Dateien.
- Danach wurde der Server an den getesteten Server-Pack V1.6.11 angeglichen:
  - Bisect hatte 8 Mods deaktiviert: deathbackup, durabilitytooltip, entityculling, fancymenu, gpumemleakfix,
    notenoughanimations, skinlayers3d, sound-physics-remastered. Alle sind wieder aktiv; es laufen 211 Mods wie im
    Server-Pack.
  - `config/nerb-server.json5` aus V1.6.11 ergänzt (Knochenstäbe).
  - Die Brett-Rezepte aus Beach Craft 3.4.13 liegen als Datenpaket `wover-packs/beachcraft-3413-recipes` bei. Grund:
    Jars lassen sich über die API nicht hochladen, und die Beach-Craft-Jar bleibt 3.4.12, bis Bisect V1.6.11 übernimmt.
- **`server.properties`:**

  | Einstellung | Wert | Bisect-Standard | Pack-Standard |
  | --- | --- | --- | --- |
  | Sichtweite | 8 | 7 | 10 |
  | Simulationsweite | 6 | 7 | 8 |

  Weitere Werte:
  - normal
  - kein Spawn-Schutz
  - Fliegen erlaubt
  - `max-tick-time=120000`
  - `sync-chunk-writes=false`
  - Whitelist aus
  - MOTD „Dreamcraft 26.3 - Community Server“

  Die alte Datei liegt in der Ablage.
- Sprachchat läuft auf Port 25566 (`{{server_port_1}}` aus den Bisect-Ports 25565–25569).

**Geprüft:**
- Erster Start in 6 s, Neustart in 0,7 s, beide ohne ERROR.
- Beide Datenpakete aktiv. Quest-Buch mit 16 Kapiteln und 372 Quests, Weltvoreinstellung `wover:normal`.
- **Vorgeneriert mit Chunky:**

  | Dimension | Radius | Chunks | Dauer |
  | --- | --- | --- | --- |
  | Oberwelt (um den Spawn) | 2.500 | 99.225 | 12:09 |
  | Nether | 1.000 | 16.129 | 2:34 |
  | End | 1.500 | 35.721 | 2:53 |
  | Raft-Dimension | 1.000 | 16.129 | 1:56 |

  - Absturz gab es keinen.
  - Im Log stehen 80-mal „unsafe terrain read“ aus `terralith:fortified_village` und `graveyard:overrun_taiga_village`.
  - Dazu die bekannte Taverne `nova_structures:tavern/tavern_event_farm_jungle` (Tippfehler `axys` in der Mod) und
    einmal ein fehlender Spawner.
- Bisects Schlafmodus „Starcatcher“ (der Server schläft, wenn niemand online ist, und wacht beim Verbinden auf) war
  während der Vorgenerierung aus und ist wieder an. Mit Bisects öffentlicher Serverliste hat er nichts zu tun.

**Offen:**
- Claims, Homes und Schutz: Open Parties and Claims und Essential Commands laufen seit dem V1.6.12-Update
  (17.12.). Ledger (Block- und Kisten-Protokoll mit Rollback) und Neruina (Absturz-Entities) sind schon im Pack.
- Neue Pack-Versionen kommen mit `tools/community-server/server_update.py` auf den Server (siehe „Update auf
  V1.6.12“ unten und die README dort).
- Zwei alte Zeitpläne „Server Restart 1“ sind noch aktiv, liefen aber seit 2024 nicht mehr. Sie bleiben unverändert.

**Was über die API geht und was nicht (Starbase/Pterodactyl):**
- **Geht:**
  - Dateien: anlegen, kopieren, umbenennen bzw. verschieben, Text schreiben.
    - Beim Schreiben (`files/write` mit JSON `{file, content}`) entfernt das Panel den letzten Zeilenumbruch.
    - Ein Roh-Body ergibt eine leere Datei.
  - Server: Strom, Befehle, Starcatcher, Instanz umbenennen, Backups lesen.
- **Geht nicht:**
  - Jars hochladen: Der Upload läuft über den Wings-Host auf Port 8080, und der Proxy kann nur 443.
  - `files/pull`: meldet Erfolg, aber es kommt nichts an.
  - `wget`: nur für Bisect-Mitarbeiter.
  - Der Mod-Manager findet für 26.3 nichts.
  - SFTP: Port 2022, das Passwort fehlt.
- Helfer `tools/bisecthosting.py` im Modpack-Repo.

### Stand am Abend des 16.12.: Chatnachricht, Schutz, Serverliste, Last

**Chatnachricht alle 45 Minuten** (Wunsch des Nutzers):
- Datenpaket `tools/community-server/dreamcraft-server-ads` im Modpack-Repo, auf dem Server unter
  `world/datapacks/dreamcraft-server-ads`.
- Text: „[Dreamcraft] Want your own server? Use my code KASAX007 for 25% off your first month! [Get your server]“.
  Beim Darüberfahren stehen Code und Rabatt; der Klick öffnet nach Rückfrage die Bisect-Bestellung.
- Link: `modredirect.php?pid=597&configoption[2553]=25893&configoption[29]=27187&source=mod&aid=4395` (in der Datei
  sind die eckigen Klammern als `%5B`/`%5D` geschrieben, sonst ist es keine gültige URL).
  - Im Browser geprüft: Dreamcraft 26.3 Fabric ist vorausgewählt, 6 GB für $17.99; mit KASAX007 kostet der erste
    Monat $13.49.
  - Die Meldung „Insufficient RAM“ auf der Bestellseite erscheint bei jedem Plan, auch beim alten 1.20.1-Link. Sie
    kommt von der Seite, nicht vom Link.
- `load` stellt einen Timer auf 54.000 Ticks, `announce` sendet und stellt ihn neu. Der leere Server pausiert
  (`pause-when-empty-seconds=60`), dann steht auch der Timer: Die Nachricht kommt nur, wenn jemand spielt.
- Spieltest: Szene `chatad` im Test-Harness (`ChatAd.java`, `-Pdatapack=…`), am 16.12. um 19:07 UTC **12/12 PASS**.
  - Geprüft werden der Timer, der Text, der Link in jedem Teil, der Hover und der Klick bis zum Bestätigungsdialog.
  - Für die Wiederholung zieht der Test den Timer auf 40 Ticks vor. Danach muss die Nachricht von selbst wiederkommen
    und der nächste 45-Minuten-Timer laufen (`/schedule … replace`).
  - `/tick sprint` über 54.000 Ticks schaffte mit dem ganzen Pack nur rund 6 Ticks pro Sekunde, das hätte 2,5 Stunden
    gedauert (Modpack `932dff5`).
- **Auf dem Server seit 16.12., 19:09 UTC:**
  - Neustart ohne Spieler mit `$SP/p1/deploy_ads.py`; der Server war nach 48 s wieder oben.
  - „Found new data pack file/dreamcraft-server-ads“; 142 Datenpakete aktiv; keine Fehler im Log.
  - Die erste Nachricht kommt 45 Minuten Spielzeit nach dem Start.
- Rabattcode: Der Nutzer diktierte „K6007“; gemeint ist sein Code KASAX007.
- **Zähler (seit 16.12., 19:28 UTC):** `announce` zählt mit, `load` legt das Ziel `dreamcraft_ads` an (Modpack
  `f6e6cd7`, Spieltest 13/13).
  - In der Konsole zeigt `scoreboard players get #sent dreamcraft_ads`, wie viele Nachrichten rausgingen. Vor der ersten
    Nachricht antwortet sie „none is set“.
  - Eingespielt mit `$SP/p1/deploy_counter.py`: alte Dateien lokal gesichert, Neustart ohne Spieler (48 s), Ziel
    vorhanden, keine Fehler.
  - `/reload` hätte nicht gereicht: Der leere Server pausiert und führt dann keine Funktionen aus. Konsolenbefehle
    gehen trotzdem (26.3: `tickServer` ruft im Pausenzustand nur `tickConnection`, das liest die Konsole).

**Spawn-Schutz und Chunk-Loader** (aktiv seit dem Neustart am 16.12. um 19:09 UTC, Werkzeug `$SP/p1/deploy_ads.py`):
- `spawn-protection` war 0, ist jetzt 16: Im Bereich von 33×33 Blöcken dürfen nur Ops bauen, abbauen und Eimer
  ausschütten. Spieler ohne Bett respawnen im Radius 10 um den Spawn, also darin.
- Gegen TNT, Lava von außerhalb, Mobs und PvP hilft das nicht. Dafür kommt mit V1.6.12 ein Server-Claim von OPAC über
  den Spawn. Ledger kann Griefing zurückrollen.
- Chunk Loaders: `maxLoadedChunksPerPlayer` war -1 (unbegrenzt), ist jetzt 100 pro Spieler und Welt; ein Ultimate-Loader
  (81 Chunks) läuft also noch voll. `inactivityTimeout` sinkt von 10080 auf 4320 Minuten (3 Tage offline).
- Vor jeder Änderung liegt eine Kopie daneben (`server.properties.bak-…`, `config/chunkloaders-common.toml.bak-…`).

**Spielregeln (gelesen am 16.12., Log-Zeit MEZ):** `pvp` true, `players_sleeping_percentage` 100, `keep_inventory`
false, `mob_griefing` true, `respawn_radius` 10, `spawn_monsters` true. In 26.3 heißen die Regeln in snake_case
(`keepInventory` gibt „Incorrect argument“). Vorschläge an den Nutzer: PvP aus, Schlafen ab 30 %.

**Backups:** Die letzte tägliche Sicherung ist vom 15.12., 02:01 UTC (sie enthält noch die alte Welt). Die vom 16.12.
fehlt (Stand 18:40 UTC). Manuelle Backups sind gesperrt (`feature_limits.backups = 0`). Ob die nächste am 17.12. kommt,
wird geprüft; sonst muss der Nutzer im Panel nachsehen. Der Grund ist unbekannt: Am 16.12. um 02:00 UTC lagen
noch dieselben Dateien auf dem Server wie bei der Sicherung vom 15.12.

**Community-Server in der Serverliste des Packs:**
- Quest Icons 1.3.8 hat die Pack-Option `default_servers`. Dreamcraft V1.6.12 trägt damit „Dreamcraft Community
  Server“ (209.102.254.137) oben in die Mehrspieler-Liste ein.
- Das passiert einmal pro Spielordner (Journal `config/questsicons/applied_default_servers.txt`). Eigene Server der
  Spieler bleiben in ihrer Reihenfolge, eine schon vorhandene Adresse kommt nicht doppelt, und ein gelöschter Eintrag
  kommt nicht wieder. `servers.dat` selbst darf das Pack nie mitliefern.
- Geprüft: 7 Unit-Tests, ein Schritt im Selbsttest von Quest Icons und im Release-Check die Phase `keys`
  (Neuinstallation und Update mit zwei eigenen Servern des Spielers).
- Bisects eigene öffentliche Serverliste (`api/v1/public_servers?id=27187`) ist leer. Freischalten kann sie nur der
  Modpack-Autor im Partner-Panel. Danach stellt man am Server unter Settings → Server Properties
  `discoverability=public` und einen Anzeigenamen ein und startet neu.

**Sicht- und Simulationsweite (ServerCore):**
- Die 1.20.1-Welt lief mit ServerCore 1.3.9 dynamisch (`config/servercore.toml`): Ziel 35 ms pro Tick, Sichtweite
  4–10, Simulationsweite 2–10, Chunk-Tick 2–10, Mobcap 30–100 %. In `server.properties` standen 14 und 7. Das
  Maximum war also 10, nicht 32, wie der Nutzer sich erinnerte.
- V1.6.12 bekommt ServerCore 1.5.21 (CurseForge 550579, Datei 9702473) nur im Serverpack.
- ServerCore 1.5.21 ist ab Werk spielfreundlich eingestellt:
  - Activation Range ist aus.
  - Enderperlen und Zufalls-Ticks verhalten sich wie in Vanilla.
  - Die dynamische Anpassung ist aus (`dynamic.enabled: false`). Ohne eigene Config regelt ServerCore also nichts.
- **Eigene Config:** `config/servercore/config.yml` (Modpack `1a2ccf6`). Sie liegt im Overlay und damit in beiden
  Zips; der Client lädt ServerCore nicht. Ziel sind 35 ms:
  - Bei Last (über 40 ms) senkt der Server eine Stufe nach der anderen, zuerst, was Spieler am wenigsten merken:
    Chunk-Tick 8→5, Mobcap 100→70 %, Simulation 8→6, Sicht 12→8, dann Chunk-Tick bis 3, Mobcap bis 50 %, Simulation
    bis 4 und Sicht bis 6.
  - Bei Luft (unter 30 ms) hebt er in umgekehrter Reihenfolge wieder an.
  - Sicht- und Simulationsweite starten mit den Werten aus `server.properties` (Pack: 10 und 8).
  - Ein Wert über dem Maximum wird beim nächsten Schritt heruntergesetzt.
- **Community-Server:** `tools/community-server/servercore-config.yml` (22 GB, 8 Kerne). Sicht 6–16, Simulation 4–10
  und Chunk-Tick 3–10, sonst wie oben.
  - Jedes Server-Update überschreibt die Datei mit der Fassung des Packs. Danach muss sie neu hochgeladen werden
    (README in `tools/community-server/`).
  - Gegen Simulationsweite 32: Dann ticken pro Spieler rund 4.200 Chunks, das hält der Server nicht.
- **Probestart des V1.6.12-Serverpacks** (`$SP/p1/sc_smoke.py`, 16.12., 19:00–19:04 UTC): **6/6 PASS**.
  - Der Server startet in 76 s.
  - Die Pack-Config lädt ohne YAML-Fehler; ServerCore behält die Leiter beim Zurückschreiben.
  - `/servercore status` antwortet.
  - Bei leerem Server stieg die Sichtweite von 6 (Testwert des Harness) über 7 auf 9.
  - Die Community-Config lädt per `/servercore reload` und bleibt erhalten.
  - Im Log stehen nur bekannte Meldungen (Client-Klassen, Taverne mit `axys`).
- **OPAC-Server-Claim über den Spawn** (nach dem V1.6.12-Update), im Test-Client geprüft: Szene `spawnclaim`
  (`SpawnClaim.java`, Modpack `aa9337e`), 16.12., 19:48 UTC, **11/11 PASS**.
  - Ein Op stellt sich auf den Spawn und tippt `/oclaims server claim ~-40 ~-40 ~40 ~40`. Damit gehören 6×6 Chunks
    (rund 96×96 Blöcke) dem Server (Besitzer `00000000-…`). `/oclaims server unclaim ~-40 ~-40 ~40 ~40` gibt sie
    wieder frei.
  - Ohne „anyway“ oder Admin-Modus claimt OPAC nur in der Nähe des Spielers; 200 Blöcke weg kommt „too far away“.
  - Ebenfalls geprüft: erst `/oclaims server-claim-mode`, dann `/oclaims claim ~-40 ~-40 ~40 ~40`, dann wieder
    `/oclaims server-claim-mode`.
  - TNT im Claim zerstört nichts (26 von 26 Steinen bleiben), außerhalb bleibt 1 von 26.
  - Auch ein Op im normalen Modus darf im Server-Claim nicht abbauen („You are not allowed to interact with this
    block“). Zum Bauen am Spawn `/oclaims server-claim-mode` an- und danach wieder ausschalten.
  - Die Konsole kannte `/oclaims` nur deshalb nicht, weil OPAC auf dem Live-Server (V1.6.11) noch fehlte. Die
    Server-Claim-Befehle verlangen Rechte-Stufe 2 und beim Ausführen einen Spieler (`getPlayerOrException`). Aus der
    Konsole geht es also mit `execute as <Spieler> run oclaims server claim 416 208 511 303 anyway`, sobald jemand
    online ist (korrigiert am 16.12. abends, aus dem Bytecode von OPAC 0.34.1).
  - Das Datenpaket `dreamcraft-spawn-claim` (Modpack `d3e2a71`, `tools/community-server/`) macht genau das beim
    ersten Spieler nach dem Update: Es claimt 416..511 × 208..303 (6 × 6 Chunks um den Welt-Spawn 464 / 256) für den
    Server und merkt sich das im Scoreboard (`#claimed dreamcraft_spawn`).
  - Nach dem Update gehören in `world/serverconfig/openpartiesandclaims-server-claim-config.toml`
    `playersByPlayers = false` (kein PvP im Claim) und `naturalSpawnHostile = false` (keine feindlichen Mobs).
  - Im Test-Client liegen bis zum V1.6.12-Release die Mods von V1.6.11. Für den Test kopiert `$SP/p1/spawnclaim.sh`
    die OPAC-Jar aus `$SP/p1/jars1612` dazu und räumt danach wieder auf.

**Mod-Updates:** Für 106 fremde Mods gibt es neuere 26.3-Dateien. Die Liste mit Auffälligkeiten (Betas, große Sprünge)
steht in `research/dreamcraft-mod-updates-2026-12-16.md`. Mein Vorschlag war eine eigene Version. Der Nutzer entschied
um 20:00 UTC anders: Die Updates kommen in V1.6.12, 105 davon (Tectonic 3.1.0 bleibt als Beta draußen), mit vollem
Release-Check (Abschnitt V1.6.12).

### Update auf V1.6.12 (17.12.2026, 00:13–00:32 UTC)

**Ablauf:**
- Der Nutzer markierte den Server-Pack 10365464 um 22:26 UTC. Bisects Katalog zog erst um 00:13 UTC nach (sonst
  nach 24 bis 29 Minuten).
- `serverupdate1612.sh` fragte alle 5 Minuten nach. Ein Container-Neustart um 00:11 hatte es beendet; es wurde um
  00:12 neu gestartet.
- Um 00:17 erkannte es 1.6.12. Es stoppte den Server (0 Spieler) und sicherte die Welt als Zip (1,39 GB) in
  `/sicherung-vor-V1.6.12/`. Dann installierte es mit `{"type": "update"}`.

**Panne beim ersten Versuch:**
- `install()` wartete auf `attributes.status`. Bisect meldet eine laufende Installation aber in `is_installing`.
  Die Angleichung begann deshalb 23 s nach dem Aufruf, mitten in Bisects Installation.
- Sie verglich die Jar-Namen nicht URL-dekodiert (`%2b` statt `+`, `%20` statt Leerzeichen) und verschob 142 Jars
  nach `/alte-mods-V1.6.11`.
- Sie verschob auch die neue Start-Jar: `SERVER_JARFILE` zeigt nach dem Install auf
  `CF_Dreamcraft263_<Version>.jar` (617 Bytes), und diese Datei fehlte danach.
- Der Start schlug fehl. Das Skript meldete trotzdem „UPDATED“, weil es den alten `latest.log` las.
- Ab 00:18:44 war der Server offline.

**Behebung (00:25–00:32, `$SP/p1/fix1612.py`):**
- Zweite Installation mit Warten auf `is_installing`: nach 24 s lagen 215 Mods und die Start-Jar da. Diesmal hatten
  die Namen keine Kodierung.
- Angleichung mit dekodierten Namen: 215 von 215 Mods, die 8 von Bisect deaktivierten wieder an.
- Außerdem:
  - `server.properties` aus dem Schnappschuss.
  - ServerCore-Community-Config.
  - OPAC-Server-Claim-Config (`playersByPlayers = false`, `naturalSpawnHostile = false`).
  - Das Datenpaket `beachcraft-3413-recipes` liegt jetzt in `/alte-mods-V1.6.11`, weil Beach Craft 3.4.13 im Pack ist.
- Start 00:28:14 (`Done (0.777s)`). Geladen sind 374 Mods (mit eingebetteten), das Quest-Buch mit 16 Kapiteln und
  372 Quests, OPAC, Essential Commands 0.42.0, ServerCore 1.5.21 und MezzConfig.
- Der Sprachchat läuft auf Port 25566. Kein ERROR im Log, nur die bekannten Client-Klassen-Warnungen.
- **Die Installation überschreibt Configs:** Die Chunk-Loader-Grenzen standen danach wieder auf `-1` / `10080`. Sie
  sind zurück auf 100 / 4320, die Pack-Fassung liegt als `.bak-20261217-pack-default` daneben. Dann folgte ein Neustart
  um 00:31 (0 Spieler).
- Die ServerCore-Config schreibt ServerCore beim Start mit Kommentaren neu. Die Werte bleiben: Sicht 10–16,
  Simulation 6–10, MSPT-Ziel 35.
- Offline war der Server rund 10 Minuten (00:18:44–00:28:14).

**Für die nächsten Versionen:** `tools/community-server/server_update.py` (Modpack `59837cf`) macht alles richtig:
- `check`, `snapshot`, `all` (Sicherung, Install, Angleichung, Start) und `align --dry`.
- Es wartet auf `is_installing`, die Start-Jar und einen ruhigen Mods-Ordner.
- Es vergleicht dekodierte Namen und verschiebt nie die aktuelle Start-Jar.
- Es schreibt die Community-Einstellungen neu: Chunk Loaders, Sprachchat-Port, OPAC-Server-Claims, ServerCore.
- Ein Start zählt nur mit neuem `latest.log`.
- Am Live-Server getestet: `check`, `snapshot`, `align --dry` (215 von 215, keine Änderung).

**Danach:**
- Der Spawn-Claim-Wächter (`spawn_claim.py cea4ac7f watch`) läuft seit 00:30 UTC. Er claimt, sobald iwaL online ist,
  und prüft dann mit TNT.
- `/spawn set` am Spawn macht der Nutzer.
- Abgelegt auf dem Server: `/alte-mods-V1.6.11` (alte Jars, die alte Start-Jar und das Rezept-Datenpaket),
  `/alte-mods-V1.6.12-extra` (leer) und `/sicherung-vor-V1.6.12/` (Welt-Zip). Gelöscht wird nichts ohne Zustimmung.

### Die erste Nacht mit V1.6.12 (17.12.2026, 00:31–03:00 UTC)

**Spieler** (aus `logs/latest.log`; der Log zeigt Serverzeit, also UTC+1):
- 14 verschiedene Spieler mit 16 Logins. Alle Abmeldungen waren normal („Disconnected“, einmal „logged in from another
  location“). Es gab keine Warnung „Can't keep up“.
- 15 Tode, fast alle nachts:
  - 8 durch den Gelid, den Schnee-Zombie aus Variants & Ventures;
  - 3 durch Spinnen und 1 durch einen Zombie;
  - 2 durch Stürze und 1 durch Ertrinken.
- Ein neuer Spieler starb 27 s nach dem Login und 19 s später noch einmal. Wo die Tode passierten, steht nicht im Log.
  Um 02:42 UTC war in 64 Blöcken um den Spawn kein Spieler und nur ein Wesen.
- Der Server-Claim am Spawn (`naturalSpawnHostile = false`) wartet weiter darauf, dass iwaL online kommt.

**Fehler im Log:**
- Walkers 8.4.0 meldet 39-mal „PlayerAbilityLibIntegration couldn't succeed“.
  - Ursache: eine NullPointerException in Player Ability Lib beim Entzug des Flugs (`PlayerAbility.getTracker` gibt
    `null`), offenbar beim Login und nach dem Respawn.
  - Walkers fängt sie ab, es ist nur Lärm im Log. In der nächsten Update-Runde prüfen, ob eine neuere Walkers-Version
    sie behebt.
- Better Combat meldet 2-mal „No current attack hand!“ bei leeren Händen. Das ist harmlos.

**Tagessicherungen von Bisect:**
- Die neueste ist vom 15.12., 02:01 UTC. Die vom 16.12. und vom 17.12. fehlen (abgefragt um 02:30 und 02:58 UTC).
  Sonst kamen sie zwischen 01:27 und 02:02 UTC.
- Vom 3. bis 15.12. gab es jeden Tag eine. Die scheinbaren Lücken am 6. und 12.12. lagen nur an der API-Antwort, die
  bei jedem Aufruf eine andere Teilmenge liefert.
- Manuelle Sicherungen sind gesperrt (`feature_limits.backups = 0`).
- Belegt sind 34,9 GB:

| Ordner | Größe |
| --- | --- |
| `/alte-welt-1.20.1` (der alte 1.20.1-Server; seine Welt `worldNew` hat 29,8 GB, davon 22,7 GB Regionen) | 30,7 GB |
| `/world` (die neue Welt) | 1,5 GB |
| `/sicherung-vor-V1.6.12` (Welt-Zip vor dem Update) | 1,5 GB |
| `/mods` | 0,55 GB |
| `/alte-mods-V1.6.11` | 0,40 GB |
| alles andere | 0,2 GB |

- **Ob die Größe der Grund ist, ist offen:**
  - Für die einstellbaren Backup-Plätze nennt Bisect 20 GB pro Backup (40 GB mit BisectBoost). Für die
    Tagessicherungen fand ich keine Angabe.
  - Die Hilfeseiten von Bisect lehnen automatische Abrufe ab (403).
  - Die Datei `/.pxarexclude` nimmt nur `plugins/NMinimap/cache*` aus. Sie wird beim Start neu geschrieben
    (Zeitstempel 00:31). Der Name deutet auf Proxmox Backup (pxar) hin.
- **Vorschlag an den Nutzer:**
  1. Den Bisect-Support fragen, warum seit dem 16.12. keine Tagessicherung mehr kommt und ob die 35 GB der Grund sind.
  2. Den alten 1.20.1-Server (30,7 GB) herunterladen und danach vom Server löschen. Das geht nur mit seiner Zustimmung.

### Der erste Tag mit V1.6.12 und der Spawn-Claim (17.12.2026, bis 17:45 UTC)

**Spawn-Claim gesetzt (17:41 UTC):**
- Die erste 12-Stunden-Runde des Wächters endete um 12:30 UTC ohne iwaL. Die zweite lief ab 12:31 UTC.
- iwaL kam um 17:39 UTC online. Der Wächter sah das um 17:41:15 und schickte 20 s später
  `execute as iwaL run oclaims server claim 416 208 511 303 anyway`.
- Antwort von OPAC: „Finished claiming the chunks from (26, 13) to (31, 18) as Server Claim … 1) Successfully claimed
  the chunk(s)!“
- TNT-Prüfung: Steinwürfel bei x 469–471, y 299–301, z 261–263; Chunk [29, 16] nur dafür geladen. Ergebnis 26 von 26
  Steinen stehen, PASS. Danach ist der Chunk wieder freigegeben und der Würfel entfernt.
- `/spawn set` (Essential Commands) hat der Nutzer gemacht, gespeichert um 17:42:15 UTC.
  - Ort: x 476,1 / y 110 / z 253,0 in der Oberwelt, gelesen aus `world/essentialcommands/world_data.dat`.
  - Das liegt im Claim (x 416–511, z 208–303), 12 Blöcke östlich vom Weltspawn (464 / 110 / 256).
- 3 s nach dem Claim steht im Log „Nothing changed. The player is already an operator“. Den `op`-Befehl hat jemand
  anderes geschickt; das Skript schickt keinen.

**Der Tag im Log (00:31–17:43 UTC):**
- 32 verschiedene Spieler, keine Warnung „Can't keep up“. Der Server lief ohne Unterbrechung (um 12:30 UTC 12 h).
- Bei 10 Logins meldet Minecraft „Serialization errors … CurrentShape: Failed to decode value "minecraft:empty"“.
  - `CurrentShape` ist die Tiergestalt von Walkers. Ist sie leer gespeichert, lässt sie sich nicht lesen.
  - Der Spieler lädt trotzdem normal, nur dieses eine Feld fehlt.
  - Mit dem Walkers-Update in der nächsten Runde prüfen.
- Ein Spieler schrieb nachts im Chat, seine Items seien verschwunden. Nach dem Tod liegen sie 5 Minuten.
  - Death Backup (Serilum) ist im Pack. Es sichert das Inventar vor jedem Tod.
  - Ein OP holt es mit `/deathbackup list` und `/deathbackup load <Nummer>` zurück. Laut Beschreibung geht das auch
    für andere Spieler, die online sind, und von der Konsole.
  - Einzelne Items gibt `/deathbackup view <Nummer>` heraus.
- Einen Grab-Mod für 26.3 Fabric gibt es auf CurseForge nicht (Stand 17.12.):
  - Universal Graves hat nur eine Datei für einen 26.3-Snapshot (3.13.0 vom September).
  - Corpse und GraveStone gibt es nur für NeoForge.
  - You're in Grave Danger reicht nur bis 1.21.1.

### Ledger speicherte nichts mehr, Quest Icons 1.3.11 von Hand, /rtp bis 10.000 Blöcke (20.12.2026)

- **Meldung:** `/lg i` fand nichts mehr („no search results found“).
- **Ursache:** Ledger 1.3.25 trägt einen Spieler, den es nicht kennt, ohne Namen in seine Spielertabelle ein. Die
  Datenbank lehnt das ab (`NOT NULL constraint failed: players.player_name`), der ganze Stapel scheitert, und Ledger
  versucht denselben Stapel immer wieder. Auslöser ist ein „Fake Player“: Maschinen anderer Mods bauen mit so einem
  Ersatz-Spieler ab oder setzen Blöcke, und der tritt nie bei. Seit 19.12. 22:22 UTC wurde nichts gespeichert; am
  20.12. um 09:38 UTC warteten 184.979 Aktionen im Arbeitsspeicher. Ledger 1.3.26 gibt es nur für 26.4.
- **Korrektur:** Quest Icons 1.3.11 mit der Pack-Korrektur `ledger_fake_players`: Kennt Ledger den Spieler nicht, legt
  Quest Icons ihn vorher mit seinem Namen an (höchstens 16 Zeichen), mit Ledgers eigener Funktion. Bekannte Spieler
  bleiben unberührt. Getestet mit nachgestellten Fake Players auf dem V1.7.2-Server-Pack: Schalter an 9/9 (alles
  gespeichert), Schalter aus 5/5 (der Fehler tritt genau so auf).
- **Auf dem Server:** Wunsch des Nutzers war sofort, ohne neue Modpack-Version und mit nur einem Neustart. Die Jar
  liegt im Archiv unter `dreamcraft/server-hotfix/` und wurde vom Server selbst geholt; der Schalter ist in der
  `pack_options.json` des Servers an. Quest Icons 1.3.11 kommt mit dem nächsten Modpack-Update auf CurseForge; der
  Schalter steht dafür schon in der `pack_options.json` des Packs.
- **/rtp:** Auf dem Community-Server führt `/rtp` jetzt bis zu 10.000 Blöcke weit (`config/fast-rtp.json`,
  `"radius": 10000`; mindestens 300 Blöcke wie bisher). Das Update-Skript setzt den Wert nach jedem Update wieder.
- **InvView:** `/view inv <Spieler>` und `/view echest <Spieler>` (nur OPs) zeigen Inventar und Endertruhe, auch von
  Spielern, die offline sind. Änderungen werden gespeichert. Trinkets-Plätze zeigt InvView 1.4.22 nicht.
- **Creator-Name:** Der Nutzer steht auf dem Server im Scoreboard-Team `creator`: Name in Dunkelrot, davor
  „[Creator]“ (Chat, Tab-Liste, Namensschild). Rückgängig mit `/team leave <Name>` oder `/team remove creator`.
- **Ergebnis:** Neustart am 20.12. um 10:26 UTC, nach 97 Sekunden lief der Server wieder. Gleich nach dem Start fand
  die Korrektur den Auslöser: den Fake Player `[QuarryPlus]` der Steinbruch-Maschine aus QuarryPlus. Seine Aktionen
  speichert Ledger jetzt unter diesem Namen, die Warteschlange ist leer. Die Aktionen zwischen 19.12. 22:22 UTC und
  20.12. 10:26 UTC (rund 196.000) sind verloren, weil sie nur im Arbeitsspeicher lagen. Alles davor ist noch da.

### Wünsche vom 21.12.2026: Vein Miner, Öfen, Generatoren, /repair, Litematica, Nether-Dach

- **Vein Miner:** Profet's Veinminer 2.3.13 kommt ins nächste Update. Wer schleicht und ein Erz abbaut, baut die ganze
  Ader ab (höchstens 64 Blöcke). Jeder Block kostet Haltbarkeit, ein Werkzeug geht dabei aber nie kaputt. Getestet:
  27 von 27 mit Schleichen, ohne Schleichen nur der eine Block. VeinMiner von Miraculixx sendet von Haus aus
  Statistiken und lädt Dateien nach, Veinst braucht eine eigene Taste (Standard 5) – beide nicht genommen.
- **Aufrüstbare Öfen:** Iron Furnaces 1.1.0 (Kupfer bis Netherite, Aufrüsten mit Schleichen + Rechtsklick). Getestet:
  setzen, schmelzen, Fenster, Aufrüsten.
- **Fässer:** Für 26.3 Fabric gibt es keinen brauchbaren Mod.
- **Generatoren:** Tech Reborn und Energized Power sind schon im Pack und bringen viele Generatoren mit. Andere
  Generator-Mods gibt es für 26.3 Fabric nicht.
- **Litematica:** läuft mit dem Pack, die Taste M ist aber schon belegt (Sprachchat, Weltkarte). Nicht im Pack;
  wer will, kann es selbst hinzufügen (nur Client).
- **/repair:** Essential Commands hat `/repair` für OPs; im Pack und auf dem Server eingeschaltet, auf dem Server ab dem
  nächsten Neustart. Ohne Mod geht es mit `/item modify entity @s weapon.mainhand {type:"minecraft:set_damage",damage:1.0}`.
- **Portal auf dem Nether-Dach:** Fehler bestätigt. Incendium macht den Nether seit V1.7.0 höher. Wo der Nether vorher
  schon erkundet war, liegt noch das alte Dach bei y 127, und das Spiel durfte ein neues Portal darauf bauen. Die
  Korrektur (Nether-Höhe für Portale wieder 128) ist im Pack fürs nächste Update; im Test steht das Portal damit
  unter dem Dach.

### Discord-Meldungen vom 21.12.2026

- **Trial Key wirft aus dem Einzelspieler:** Der Client-Mod Fancy World Animations hängt das Spiel auf, wenn ein Tresor
  aufgeht (seine Tresor-Animation liest die Welt des eingebauten Servers aus dem falschen Thread). Das nächste Update
  liefert `config/fwa-blacklist.json` mit dem Tresor; getestet: Tresor und ominöser Tresor gehen auf, kein Hänger.
- **Quest-Team:** Beitreten hat den eigenen Fortschritt verworfen. Quest Icons 1.3.12 führt ihn mit dem des Teams
  zusammen, beim Verlassen behält man eine Kopie, der Besitzer kann das Team umbenennen.
- **Mining-Portal:** Das Quest erklärt jetzt Multitool, Rahmen-Rezept (Multitool + Steinziegel) und die 2×3-Öffnung.
- **Markt zeigt nur Grundsachen:** Farming for Blockheads verkauft ab Werk nur Samen, Setzlinge und Dünger. Im Pack sind
  jetzt alle Gruppen an (Blumen, Pilze, Böden, Spawn-Eier für einen Diamanten); getestet: 109 statt 31 Angebote.

### Abstürze des Community-Servers und Quest Icons 1.3.13 (21.12.2026)

- **Was passierte:** Der Server stürzte am 20.12. (11:20 UTC) und am 21.12. (13:09 UTC) ab. Ursache war der Log-Mod
  Ledger: Er merkt sich, was ein Spieler in eine Truhe legt, und schreibt es beim Schließen ins Protokoll. Hatte sich ein
  Gegenstand in der Zwischenzeit verändert, fand Ledger seinen eigenen Eintrag nicht mehr und warf einen Fehler. Beim
  Verlassen des Spiels mit offener Truhe riss dieser Fehler den ganzen Server mit.
- **Fix:** Quest Icons 1.3.13 bringt die Pack-Korrektur `ledger_container_close`. Sie baut Ledgers Notiz vor dem Lesen
  neu auf, sodass Ledger weiter protokolliert. Scheitert Ledger trotzdem, schließt die Truhe normal und der Server läuft
  weiter. Im Test mit dem echten Server-Pack: ohne Korrektur derselbe Fehler wie auf dem Server, mit Korrektur kein Fehler.
- **Log-Flut:** Die „überrannten Dörfer“ von The Graveyard schreiben beim Entstehen neuer Landschaft für jeden geprüften
  Block eine Fehlerzeile. Das waren 1,4 Millionen Zeilen am Tag, ein einziges Dorf im Test 231.233 Zeilen. Die
  Korrektur `worldgen_read_warnings` schreibt je Struktur nur noch 3 Zeilen und zählt den Rest. Die Welt entsteht wie
  vorher.
- **Team-Auswahl (Wunsch):** Wer einem Quest-Team mit anderem Stand beitritt, wählt im Chat: zusammenführen, den Stand des
  Teams übernehmen, den eigenen behalten oder neu anfangen. Die beiden letzten ersetzen den Stand des ganzen Teams, darum
  muss der Team-Besitzer zustimmen. Eingelöste Belohnungen bleiben eingelöst. Getestet mit sieben Test-Spielern (18/18).
- Alles kommt mit Dreamcraft V1.7.3 auf den Server (beide Korrekturen sind im Pack eingeschaltet).
- **Server-Update am 21.12.2026:** Seit 23:57 UTC läuft der Community-Server mit V1.7.3. Vorher gab es 30 Minuten
  Countdown im Chat, und die Welt wurde gesichert (10,3 GB). Danach liefen alle 263 Mods. Eine Prüfung mit 16 Punkten
  war grün: Quest Icons 1.3.13, beide Korrekturen aktiv, Nether-Korrektur, `/repair`, voller Markt, RTP und
  Chunk-Loader-Grenzen. Das Log bleibt jetzt klein, und Befehlsantworten sind wieder lesbar.

### Absturzschleife am 22.12.2026: Steinbruch, Tesserakt und Tech-Reborn-Kabel

- **Was passierte:** Der Community-Server stürzte um 19:56 und 19:57 Uhr (MEZ) ab und blieb aus, bis 21:17 Uhr. Ein Spieler
  hatte einen Steinbruch (QuarryPlus) über einen Tesserakt mit Glasfaserkabeln von Tech Reborn verbunden.
- **Ursache:** Tech Reborn fragt jeden Verbraucher, ob er „beliebig viel“ Strom nimmt. QuarryPlus rechnet diese riesige Zahl
  um, und das Ergebnis läuft über: Aus „alles“ wird „minus eins“. Ein Tesserakt prüft die Antwort und meldet einen Fehler. Der
  Mod Neruina schaltet das Kabel dann ab, damit der Server weiterläuft; nach zehn solchen Kabeln beendet er den Server.
- **Korrektur auf dem Server:** zwei Einstellungen, keine neue Mod-Version.
  - `config/quarryplus.toml`: `rebornEnergyConversionCoefficient` von `0.0625` auf `0.0625000015`. Damit bleibt das Ergebnis der
    Umrechnung positiv, und der Steinbruch lädt normal. Für Spieler ändert sich nichts Messbares.
  - `config/neruina.json5`: `ticking_exception_threshold` von 10 auf 500, damit ein einzelner Fehler den Server nicht mehr beendet.
- **Geprüft:** Auf dem Testserver kommt mit dem alten Wert derselbe Absturz, mit dem neuen lädt der Steinbruch voll, ohne Fehler.
- **Dauerhaft:** Quest Icons 1.3.15 (noch nicht hochgeladen) bekommt den Schalter `quarryplus_energy_overflow`.
- **Offen:** Die zwei Abstürze haben 20 Kabel dieses Spielers abgeschaltet. `/neruina resume block_entity <x y z>` weckt sie,
  sobald der Bereich geladen ist.

### Update auf V1.8.0 (22.12.2026, 21:08–21:42 UTC)

- **Ablauf:** Bisects Katalog hatte V1.8.0 um 20:57 UTC, rund fünf Stunden nach der Markierung auf CurseForge. Acht Spieler
  waren online, deshalb 30 Minuten Countdown im Chat (Hinweise bei 30, 20, 10, 5, 2 und 1 Minute).
- **Ausfall:** rund vier Minuten (gestoppt 21:38:36, wieder da 21:42:30 UTC). Davor hat das Werkzeug die Welt gesichert:
  `/sicherung-vor-1.8.0/`, 12,87 GB.
- **Danach geprüft, 27 von 27:** 269 Mods wie im Server-Pack, 597 Quests in 22 Kapiteln, alle sieben Pack-Korrekturen aktiv,
  Chunk-Loader-Grenzen, `/rtp` bis 10.000 Blöcke, `/repair`, Markt, Nether-Fix. Kein Fehler außer der bekannten, harmlosen
  Meldung von Walkers. Nach einer Minute waren vier Spieler wieder da.
- **Mit eingespielt** (liegen nicht im Pack, Bisects Installation löscht sie): die zwei Einstellungen gegen die Absturzschleife
  (oben) und `config/ledger.toml` mit `sourceBlacklist = ["command"]`. Letzteres gilt nur, bis die Schaubasis steht: Ledger würde
  sonst jeden gebauten Block einzeln aufschreiben. Danach wieder `[]`.

### Update auf V1.8.1 (23.12.2026, 12:22 bis 12:28 UTC)

- **Ablauf:** Eingespielt mit `server_update.py … byhand`, ohne auf Bisects Katalog zu warten: 30 Minuten Countdown (6 Spieler online), 3 Mods getauscht, 9 Konfigurationsdateien und 5 Einstellungen geschrieben.
- **Ausfall:** Rund 3 Minuten (12:22:57 bis 12:25:56 UTC). Vorher gesichert: `/sicherung-vor-1.8.1/`, 14,84 GB.
- **Danach geprüft:** 29 von 30 Prüfungen bestanden; der Rest waren zwei Fehlermeldungen eines eigenen Befehls, der dabei noch lief. 269 Mods, 600 Quests, 11 Korrekturen aktiv.
- **Mit eingespielt:** die zwei Einstellungen gegen die Absturzschleife und `config/ledger.toml` (`sourceBlacklist = []`, Ledger
  schreibt also wieder alles mit, auch Befehle).
- **20 abgeschaltete Kabel:** 14 arbeiten wieder, 6 haben Spieler inzwischen selbst abgebaut.
- **Bounce Bay:** 2.576 Blöcke und 69 Figuren, 0 falsch.
- **Tiere und Bewohner:** 156 Tiere und Bewohner, 0 falsch.
- **Eingerichtete Räume:** 2.974 Blöcke, 0 falsch; 916 Behälter gefüllt, dazu 34 Notizen und 12 Büchlein.

### Neuer Spawn des Community-Servers (23.12.2026)

- **Anlass:** Neue Spieler wurden am Spawn von wilden Bären getötet (sie verteidigen ihre Jungen). Außerdem fehlte ein Ort, der
  neuen Spielern den Einstieg erklärt.
- **Woher die Bären kamen:** aus einem Gehege direkt am Rand des Spawns mit einem automatischen Futtertrog (Farming for Blockheads).
  Der Trog züchtet von selbst nach, bis 24 Tiere da sind (`feedingTroughMaxAnimals`), und das Gehege war zum Spawn hin offen: Jeder
  Bär, der hinauslief, wurde ersetzt. 39 Tiere im eigenen Claim wurden entfernt. Das neue Gelände schließt die Öffnung (18 von 18
  Zellen geprüft). Außerhalb des eigenen Claims wurde nichts angefasst.
- **Schutz im Spawn-Claim** (Open Parties and Claims, `/world/serverconfig/openpartiesandclaims-server-claim-config.toml` und
  die Gruppen in `/config/openpartiesandclaims-server.toml`):
  - `playersByMobs = false`: Kein Tier und kein Monster macht im Claim Schaden. Im Test: 0 Schaden mit einem Bären direkt neben
    dem Spieler, außerhalb über 300 Lebenspunkte in 10 Sekunden.
  - Barriere-Gruppe `Beasts` (108 Raubtiere und Monster) = `N`: Sie kommen nicht herein. Die Barriere prüft erst ab dem zweiten
    Chunk-Wechsel eines Tieres nach dem Laden, deshalb räumt zusätzlich das Datenpaket auf (siehe unten).
  - Alles, was ein neuer Spieler braucht, ist benutzbar: Werkbank, Öfen, Amboss, Zaubertisch, Webstuhl, Betten, Markt, Lesepulte,
    Türen, Sitzbänke, Wegsteine, Bücher, Rückkehr-Rollen. Truhen und Fässer bleiben zu, Blöcke lassen sich nicht abbauen.
- **Aufbau:** runder Platz mit Leuchtfeuer in der Mitte und geschmückter Tanne am Vorplatz, dazu sieben Stationen mit englischen Tafeln:
  1. *Halle:* Lesepulte mit dem Buch „First Light“ (8 Seiten: Start, Schutz, Teams, Befehle, Regeln für gute Nachbarn)
  2. *Werkstatt:* alle Arbeitsblöcke, Ambosse, die sich selbst reparieren (auch am Markt)
  3. *Gasthaus:* Betten (setzen den Wiedereinstiegspunkt) und eine Wirtin, die Essen verkauft
  4. *Garten:* genau ein Chunk groß, zeigt, wie ein Claim aussieht
  5. *Wandertor:* durchgehen, und man steht irgendwo in der Wildnis (`/rtp`)
  6. *Lagerfeuer:* Partys, Quest-Teams und Freunde (`/quests team …`, `/tpa`)
  7. *Markt:* drei Händler und der Marktblock
- **Neue Spieler** bekommen mit den ersten Schritten (spätestens nach 45 Sekunden) einmal eine Begrüßung und das Buch. So sieht
  man sie erst, wenn die Welt fertig geladen ist. Das Startpaket kommt wie bisher vom Mod „Starter Kit“. Wer schon mehr als eine
  Stunde gespielt hat, bekommt keine Begrüßung.
- **Datenpaket `spawn`** (liegt nur auf dem Server, nicht im Pack): baut den Spawn nur in Zellen, die noch so aussehen wie beim
  Entwurf, und zählt danach nach. Laub, Schnee, Gras und Erde, die sich von selbst ändern, zählen dabei als gleich. Zwei Sperren
  im Bauplan sorgen dafür, dass nichts außerhalb des Server-Claims gesetzt wird. Danach laufen drei kleine Aufgaben: das Tor (alle 0,5 s), Bücher und Ambosse nachfüllen und
  wilde Raubtiere aus dem eigenen Claim entfernen (alle 5 s; zahme, benannte und angeleinte Tiere bleiben).
- **Fallen, die der Test gezeigt hat:**
  - In 26.3 heißt der Schlüssel in Bedingungen `type`, nicht mehr `condition`.
  - Befehle von Mods wie `/rtp` sind noch nicht da, wenn der Server beim Start die Funktionen liest. Eine Funktion mit so einem
    Befehl lädt dann nicht. Lösung: Makro-Zeile `$$(c)`, sie wird erst beim Aufruf gelesen.
  - Werkbank, Amboss und Zaubertisch werden von Visual Workbench, Easy Anvils und Easy Magic beim ersten Klick ausgetauscht. Der
    Bauplan setzt deshalb gleich deren Blöcke. Ausnahme Schmiedetisch: Der Block von Visual Workbench öffnet dort die Werkbank,
    also bleibt der normale stehen.
  - Diese ausgetauschten Blöcke dürfen in keinem Block-Tag eines Datenpakets stehen. Sonst bricht `/reload` ab („Target block tags …
    not empty“), und danach kann niemand mehr beitreten („Network Protocol Error“). Ein Neustart mit so einem Tag wurde nicht probiert. Jede Tag-Änderung
    zuerst auf dem Testserver laden.
  - Wer am alten Spawn ausgeloggt war, käme mitten in einer neuen Wand heraus. Das Datenpaket setzt solche Spieler auf den Platz.
  - Blöcke zählen mit `clone` lässt die Ledger-Datenbank wachsen (jeder kopierte Block ist ein Eintrag). Lieber die Regionsdateien
    lesen oder beim Setzen prüfen lassen.
- **Ergebnis live:** gebaut um 12:27 UTC in 21 Sekunden, während kaum jemand da war: 74.818 Blöcke und 113 Figuren, Tafeln und
  Schilder. 214 Zellen wichen ab, alles Schnee und Laub, die sich von selbst ändern. Generalproben auf dem Testserver mit einem
  neuen Spieler: 88 von 93, danach mit den Korrekturen 20 von 20 Prüfungen bestanden.
- **Anzeigeblöcke in 26.3:** Bei `block_display` heißt der Schlüssel in `block_state` jetzt `id` (und `properties`), nicht mehr `Name`
  (und `Properties`). Mit dem alten Namen bleibt der Block unsichtbar, und im Log steht nur „Serialization errors“. 15 Teile der
  Einrichtung (zwei Paar Ski, Fernrohr und Planeten der Sternwarte) waren so betroffen, sind seit 12:45 UTC berichtigt und im Bild geprüft. Nach jedem
  Einspielen im Log nach „Failed to decode“ suchen.

### Schaubasis auf dem Community-Server (23.12.2026)

Auftrag vom 22.12.: „the biggest and best base ever that showcases all the areas of the modpack“. Entstanden ist eine Landschaft aus
schwebenden Inseln im Gebiet des Nutzers, 544 × 496 Blöcke groß. Die kleine alte Basis auf ihrer Insel ist unverändert.

- **Zwölf Bezirke, durch Portale verbunden:** Zitadelle mit Bibliothek und Vault, Maschinenhalle „The Great Works“ mit dem Bergwerk
  „The Deep“ darunter, Tech Isle (Fusionsreaktor, Atomkraftwerk, Tech Reborn, Energized Power, RFTools-Labor), Harvest Isle (Felder
  und kleine Tierfarmen), Ember Forge (Nether, Stahlwerk, Golem-Altar), End Spire, Hollow Hill (Gruft mit Monsterfarmen), Coral Cove
  (Beach Craft mit Floß, Leuchtturm und Portal zur Endless Sea), Crooked Tower (Magie), Sakura Garden (Teehaus mit Küche), Winter
  Market, Wild Island. Dazu Marktdorf mit 33 Händlern, Villa, Beacon Hill, Luftschiff, Galeone, Pagode und Windmühle.
- **Alles läuft:** Farmen und Maschinen füllen einen gemeinsamen Speicher (Tom's Storage und Storage Drawers), Strom liefern
  Fusionsreaktor und Solardeck über Interdimensional SUs. Maschinen halten an, wenn ihr Vorrat voll ist, und laufen weiter, sobald
  jemand etwas herausnimmt.
- **Dauerhaft geladen** sind Felder, Tier- und Monsterfarmen, das Lager, der Fusionsreaktor und die Schutzfelder gegen Monster
  (40 Chunks). Hallen und Ausstellungsstücke laufen, sobald jemand in der Nähe ist. Grund: Ein geladener Chunk hält auch die
  Maschinen in seinen acht Nachbarn wach. Mit allen Kabelwegen geladen kostete die Basis 9,4 ms je Tick, so sind es 3,1 bis 3,7 ms
  (Testrechner, etwa halb so schnell wie der Server). Der Reaktor muss dabei sein: Flug-, Schutz- und Portalfelder leben aus dem
  gemeinsamen Energievorrat, ohne Nachschub wäre er nach wenigen Minuten bis einer Stunde leer.
- **Jede Insel hat ihr eigenes Klima** (Biom): Frühling an der Zitadelle und im Sakura Garden, Herbst auf der Harvest Isle, Schnee auf
  dem Winter Market. Gras, Laub, Himmel, Nebel und Musik wechseln von Insel zu Insel. Das Marktdorf liegt im Pilzland, weil dort
  keine Zombie-Belagerung stattfindet.
- **Sicher und erreichbar:** RFTools-Umweltcontroller erlauben Fliegen und halten Monster fern. Jede Insel ist auch zu Fuß
  erreichbar, Aufzüge führen durch die Türme. Nachts leuchten Wege, Räume und Gebäude.
- **Rund ums Questbuch:** Im „Walk of Chapters“, den vier Säulengängen der Zitadelle, hängt für jedes der 22 Kapitel ein Bild mit
  Titel und Zahl der Quests. Das Juwelenzimmer im Nordostturm zeigt die 61 eingeschalteten Nameless Trinkets; wer einen ansieht,
  liest seinen Namen. Über dem Winter Market fliegt ein Schlitten mit neun Rentieren.
- **Ein Reiseführer** (geschriebenes Buch, 20 Seiten) liegt auf zwei Lesepulten.

**Wie sie gebaut wurde:** Python-Entwurf (Werkzeuge und Entwurf im Archiv, `dreamcraft/showcase-base/`) → Datenpaket aus Funktionen →
`/reload` und `function base:go` auf dem laufenden Server → Pack-Dateien wieder entfernt. Vorher wurde das Gelände des
Servers gelesen, damit nichts von Spielern überbaut wird. Die betroffenen Weltdateien sind vor dem Einbau gesichert
(`/sicherung-vor-basis`).

**Prüfungen** (Testserver mit derselben Welt und denselben Mods):

- Aufbau in 16 Abschnitten, 8.400 Stichproben, 0 falsch; Generalprobe des ganzen Einbaus auf einem pausierenden Server bestanden.
- Neustart ohne Spieler: Das Lager zeigt wieder alle 558 Gegenstandsarten, jede Farm liefert weiter.
- Hallen wachen auf, sobald jemand kommt, und schlafen danach wieder ein. Der Reaktor läuft durch, auch nach einem Neustart;
  der Energievorrat blieb ohne Besucher voll.
- Rundgang mit dem echten Spiel-Client: 52 von 52 Prüfungen bestanden (Portale, Aufzüge, Flugfelder, Lager,
  Händler, Pflanzen, Bildschirme). Nachts an 16 Orten 0 Monster.
- **Was der Rundgang nicht sah:** Er prüfte nur, ob Fliegen *erlaubt* ist, nicht ob ein Flug *anhält*. Auf Servern mit Essential
  Commands brach er alle neun Sekunden ab (siehe Quest Icons 1.3.15, `flight_cut_off`). Seitdem fliegt der Testspieler 45 Sekunden
  lang und zählt die Abstürze.
- Einbau auf dem Community-Server: 23.12.2026, 02:58 bis 03:02 UTC, bei laufendem Betrieb mit 7 Spielern: Warnung im Chat, 30
  Sekunden Countdown, 124 Sekunden Bauzeit, längster Aussetzer 2,1 Sekunden, niemand flog vom Server, kein Neustart. 8.400 Blöcke
  nachgelesen, keiner falsch. Tickzeit davor 30–36 ms, danach 31–33 ms. Ledger war für die Dauer des Baus stumm geschaltet
  (sonst stünde jeder gesetzte Block in seiner Datenbank).

### Schaubasis, zweiter Teil: Reparaturen und die Fabrik „Autoforge“ (23. und 24.12.2026)

Nach dem Einbau hat der Nutzer die Basis durchgesehen und eine lange Wunschliste geschickt. Ziel: alles läuft von allein, niemand
muss etwas nachlegen, und die Basis baut selbst die besten Sachen. Beides ist live: Etappe 1 (Reparaturen) seit dem 23.12.,
19:14 UTC, Etappe 2 (Fabrik und Versorgung) seit dem 24.12., 04:18 UTC. Beide Male bei laufendem Betrieb, ohne Neustart.

**Etappe 1, Reparaturen (2.739 Blöcke):** Die Fischerei steht jetzt am Wasser (720 Fänge je Stunde und Station), die Pflanzenkammern haben
Wasser, der Hochofen der Ember Forge hat genug Strom, die Solarpanels der Villa hängen am Netz, vier Panels liegen nicht mehr im Meer.
Schleichen breitet auf dem ganzen Server kein Moos mehr aus (Sperrliste von Squat Grow); die Moosblöcke stehen noch, nur das Gewucherte ist
zurückgesetzt. Diagonalzäune und Scheiben verbinden sich. Die Kisten der kleinen Starter-Insel gehören zum großen Lager. Eine leere
Quantum-Rüstung lädt an der Station in rund einer Minute, an 36 verborgenen Ladepunkten (je 13 Blöcke Reichweite) in etwa vier Minuten.

**Etappe 2, die Fabrik:** eine eigene Insel nördlich der Tech Isle mit 211 Maschinen, 452 Schubladen und 32 Mob-Farmen im Keller. Sie macht aus
endlosem Wasser rund 2.800 Einheiten UU-Materie je Stunde (gemessen), daraus Stein, Holz, Erze und Metalle, und baut daraus Nano- und
Quantum-Rüstung, Werkzeuge, Quantum Solar Panels, Tesserakte und Interdimensional SUs. Redstone, Diamanten, Gold, Smaragde, Glowstone und
Schleim liefern die Mob-Farmen.

Nachgebessert am 24.12., 14:13 UTC: Die 14 Frostmaschinen brauchten fast den ganzen Strom ihrer Leitung. Arbeiteten andere Maschinen daran
mit, kamen nur 2.220 bis 2.400 Einheiten je Stunde heraus. Jetzt steckt in jeder ein Effizienz-Modul: 2.760 bis 2.940, und ihre
Speicher bleiben voll (in einer Kopie der Basis gemessen).

**Dreizehn Schritte bis zur Quantum-Rüstung**

1. **Wasser wird Materie:** Frostmaschinen machen aus endlosem Wasser Schneebälle, Recycler daraus Schrott. 30 Schrott ergeben im
   Matter Fabricator eine UU-Materie. Nebenan entstehen Diamond Dust, Emerald Dust und Synthetic Redstone Crystals.
2. **Materie wird Rohstoff:** Werkbänke machen aus Materie Stein, Clay, TNT, Titanium Dust, Platinum Dust und Raw Tungsten.
   Zentrifuge und Elektrolyseur holen Helium aus Glowstone und Beryllium aus Smaragdstaub.
3. **Erze ohne Mine:** Materie und Stein ergeben Erz: Eisen, Zinn, Silber, Kupfer, Kohle, Lapis, Iridium. Die ersten Barren sind
   Platinum, Tungsten und Titanium.
4. **Mahlen:** Grinder verdoppeln die Erze. Der Industrial Grinder holt Raw Iridium heraus, der Assembler baut Energy Crystals.
5. **Schmelzen:** Eisen, Zinn, Silber, Kupfer und Iridium werden Barren. Aus Clay entsteht Silizium, aus Lapis Lazurite Dust, aus
   Kohle Coal Dust.
6. **Legierungen und Platten:** Electrum aus Gold und Silber, dazu Bronze und Refined Iron. Pressen machen Platten, aus Zinn werden
   leere Zellen, mit Helium werden sie zu Coolant Cells.
7. **Einfache Bauteile:** Electronic Circuit, Electrum Plate, Neutron Reflector, Mixed Metal Ingot und Steel.
8. **Bessere Bauteile:** Advanced Circuit, Data Storage Core, Thick Neutron Reflector, Advanced Alloy und glühender Tungstensteel.
9. **Industriestufe:** Industrial Circuit und Iridium Neutron Reflector. Der Vacuum Freezer kühlt den Tungstensteel ab.
10. **Speicherkristalle:** Lapotron Crystal, Data Storage Chip, Tungstensteel Plate und Iridium Alloy Ingot.
11. **Pressen mit TNT:** Der Implosion Compressor macht die Iridium Alloy Plate. Dazu kommt der Energy Flow Chip.
12. **Supraleiter:** Aus Coolant Cells, Tungsten, Iridium Alloy Plate und Energy Flow Chip wird der Superconductor.
13. **Die Rüstung:** Vier Werkbänke setzen Quantum Helmet, Chestplate, Leggings und Boots zusammen und legen sie in die Schublade.

**Was ein Stück kostet** (UU-Materie, dazu Beute der Mob-Farmen)

| Fertiges Teil | UU-Materie | Dazu |
| --- | ---: | --- |
| Ganze Quantum-Rüstung | 1.331 | 24 Diamanten, 85 Smaragde, 36 Gold, 656 Redstone, 96 Glowstone Dust |
| Ganze Nano-Rüstung | 247 | 12 Diamanten, 2 Gold, 384 Redstone |
| Omni Tool | 93 | 8 Diamanten, 1 Schleimball |
| Industrial Drill, Chainsaw oder Jackhammer | 195 | 6 Diamanten, 3 Gold, 48 Glowstone Dust, 42 Redstone |
| Nanosaber | 59 | 4 Diamanten, 2 Gold, 64 Redstone |
| Quantum Solar Panel | 527 | 24 Diamanten, 16 Gold |
| Tesseract | 28 | 9 Diamanten |
| Interdimensional SU | 11.334 | 556 Diamanten, 512 Gold, 16.640 Redstone |

**Was dauerhaft entsteht** (Fabrik: Höchstwert, wenn nur das gebaut wird; Mob-Farmen: Durchschnitt)

| Was | Je Stunde | Woher |
| --- | --- | --- |
| Iron, Copper, Tin, Silver, Lead Ingot | je bis 1.400 | Fabrik: Materie und Stein werden Erz, gemahlen und geschmolzen |
| Iron Ingot (zusätzlich) | rund 1.500 | Golem-Farmen auf Tech Isle und im Fabrikkeller |
| Gold Ingot | rund 240 | Piglin-Beast-Farmen und Zombified Piglins |
| Diamond | rund 300 | vier Summoner-Farmen |
| Emerald | rund 65 | zwei Evoker-Farmen |
| Redstone | rund 1.700 | acht Hexen-Farmen |
| Redstone Ore | bis 500 | Fabrik: Materie und Stein, versorgt die Erzmühle |
| Lapis Lazuli, Coal | über 1.000 | Fabrik: Erz aus Materie, gemahlen |
| Chromium Ingot | bis 350 | Fabrik: Chrome Dust aus Materie, dann Blast Furnace |
| Nickel, Invar Ingot | 64 und 190 | Fabrik: Nickel aus Raw Iron in der Zentrifuge, Invar mit Eisen |
| Platinum Ingot | bis 420 | Fabrik: Platinum Dust aus Materie |
| Iridium Ingot | bis 300 | Fabrik: Iridium-Erz aus Materie, Industrial Grinder |
| Titanium, Tungsten, Aluminum Ingot | 350 bis 520 | Fabrik: aus Materie, dann Blast Furnace |
| Steel, Tungstensteel, Electrum, Bronze | 150 bis 1.400 | Fabrik: Legierungsöfen und Blast Furnaces |
| Holz in neun Sorten: Oak, Spruce, Birch, Jungle, Acacia, Dark Oak, Mangrove, Crimson, Warped | bis 1.800 | Fabrik: Materie und Sägespäne |
| Bretter, Stöcke, Holzkohle | laufend | Sägewerk und Öfen auf Tech Isle, gefüttert aus der Fabrik |
| Cobblestone, Stone, Gravel, Sand, Flint, Glass, Clay | bis 2.000 | Fabrik: Stein aus Materie, dann Brecher |
| Obsidian, TNT, Ender Pearl, Sea Lantern | 500 bis 700 | Fabrik: direkt aus Materie |
| Raw Uranium, Ruby Ore, Sapphire Ore | bis 420 | Materie-Galerie unter der Fabrik |
| Netherite Scrap, Ancient Debris | rund 150 und 80 | Piglin Beast, Blackstone Golem und Enderwarthog |
| Nether Star | rund 15 bis 20 | Wither-Farm |
| Dragon’s Breath | rund 75 | Ender-Dragon-Farm, selten auch Elytra und Dragon Egg |
| Bottle o’ Enchanting | rund 9 | Phantom-Farm |
| Wither Skeleton Skull | rund 80 | Soul-Reaper-Farm |
| Totem of Undying | rund 125 | zwei Evoker-Farmen |
| Breeze Rod | rund 100 | Breeze-Farm |
| Glowstone Dust, Sugar, Glass Bottle | je rund 200 | acht Hexen-Farmen |
| Books | rund 300 | vier Summoner-Farmen |
| Amethyst Shard, Tuff | rund 80 und 150 | Golem-Farmen im Fabrikkeller |
| Froglights | rund 25 | Magma-Cube-Farm mit Froschkatalysatoren |
| Prismarine, Sponge, Trident Shard | rund 150, 60 und 20 | Elder-Guardian- und Guardian-Farmen |
| Arcane, Fire, Frost, Healing Runes | aus Vorrat, füllt nach | Materie-Galerie: Cobblestone mit Perle, Blaze Powder, Eis oder Gold Nugget |
| Bones, Leather, Wool, Fleisch, Federn, Schleim, Perlen | je 50 bis 500 | dreißig ältere Mob-Farmen |
| Ghast Tear, Shulker Shell, Phantom Membrane | 50 bis 90 | ältere Mob-Farmen und Phantom-Farm |
| Fisch und Angelfunde | 720 Fänge je Station | drei Fishing Stations |
| Weizen, Gemüse, Beeren, Baumwolle | laufend | Felder auf Harvest Isle, Greenhouse Controller erntet |
| Melonen, Kürbis, Zuckerrohr, Kaktus, Kelp, Pilze, Chorus Fruit, Nether Wart, Blumen | je 50 bis 150 | Growth Chambers in der Fabrik und auf Harvest Isle |
| Ice, Packed Ice, Blue Ice | bis 1.200 | Wasser und Frostmaschinen, Blue Ice im Vacuum Freezer auf Tech Isle |
| Deuterium, Tritium, Helium-3, Helium-Plasma | deckt den Verbrauch | Fabrik und Fusion II, Brennstoff für beide Reaktoren |
| Lava, Hydrogen, Coal, Charcoal für Generatoren | deckt den Verbrauch | Fabrik |

**So hängen die älteren Hallen daran**

- **Sägewerk:** bekommt Holz aus der Fabrik statt aus dem Startvorrat
- **Erzmühle:** bekommt Redstone Ore aus der Fabrik
- **Voltage Hall:** bekommt Gold, Kupfer, Zinn, Eisen, Sand, Holz und Amethyst
- **Generatoren:** bekommen Coal, Charcoal, Lava, Hydrogen und Helium-Plasma. Diesel und Oil sind Vorrat, der reicht bei
  Dauerbetrieb über ein Jahr. Die Lava-Vorführung in den Pipe Works hat Netherrack für rund 15 Betriebsstunden.
- **Fusionsreaktor:** bekommt Deuterium und Tritium aus der Fabrik. Der Vorrat allein reicht schon rund 155 Tage.
- **Implosion Compressor:** bekommt TNT, Packed Ice und Diamond Dust

**Was es nicht endlos gibt** (davon liegt nur ein Startvorrat im Lager)

- Echo Shards, Trial Keys, Ominous Trial Keys: gibt es nur in Kisten und Vaults
- Mob-Köpfe außer Wither Skeleton: lassen sich nicht farmen
- Lightning Runes und Soul Runes: haben kein Rezept
- Quartz, Netherrack, End Stone, Basalt, Red Sand: hier lohnt sich ein Steinbruch
- Holzstämme mit Rinde und Blätter, Cherry und Pale Oak: die Fabrik macht Wood-Blöcke, keine Logs
- Korallen, Myzel, Podzol, Milch, Äpfel, Schallplatten: nur Startbestand

**Unterwegs:** Für Strom genügt eine Interdimensional SU, sie gehört nur dem Besitzer. Für Lager, Strom und Tanks zusammen steht im Lagerkeller das
„Tesseract Dock“. Im Test bekam ein Steinbruch weit draußen darüber Strom und schickte rund 4.000 Blöcke ins
Lager und 1.900 Eimer Wasser in die Tanks am Dock, ohne dass jemand dort war. Der Tesserakt muss im selben Chunk stehen wie der Steinbruch.

**Ehrlich dazugesagt**

- Der erste Vorrat stammt nicht aus den Maschinen: Fertigteile (acht je Rüstungsteil und Werkzeug, je 64 Solar Panels, Tesserakte und SUs) und
  24 Vorratsschubladen wurden beim Einbau einmal gefüllt. Ab dann füllt sich alles selbst.
- Die Fabrik arbeitet, solange jemand in der Nähe ist; das spart Rechenzeit. Mit vollen Lagern kostet sie rund 2 ms je Tick.
- Holt man sehr viel auf einmal, bestimmt die Materie das Tempo; bei vielen Rüstungen hintereinander sind es die Smaragde (85 je Rüstung bei
  rund 65 je Stunde). Rüstung und Werkzeuge sind vor den Interdimensional SUs eingeordnet; bei leerem Teilelager gemessen ist das nicht.

**Prüfungen:** acht Testläufe auf einer Kopie der Welt, zwei Rundgänge mit dem echten Spiel-Client (auch nach einem Neustart), eine
Generalprobe des Einbaus mit denselben Paketen. Live 83.261 Zellen, keine falsch, 24 bis 27 ms je Tick mit zwei Spielern.


### Update auf V1.9.0 und Quest Icons 1.3.17 (24.12.2026)

- **15:32 bis 15:38 UTC, V1.9.0:** 272 Mods, 636 Quests in 23 Kapiteln, keine neuen Fehler im Log. Vorher wurde die ganze Welt auf dem Server
  gesichert (16,3 GB). Die alten Mods liegen in `/alte-mods-vor-V1.9.0`. Alle Spieler brauchen jetzt V1.9.0.
- **Alte 1.20.1-Welt gelöscht** (nach dem Ja des Nutzers).
- **Private Tesseract-Kanäle angelegt:** „Storage“ (Gegenstände), „Power“ (Energie) und „Fluids“ (Flüssigkeiten). Die beiden Tesserakte am Dock
  im Lagerkeller sind eingestellt. An einem neuen Tesserakt wählt der Besitzer die Kanäle nur noch aus der Liste.
- **Fabrik auf dem Server geprüft:** 209 von 211 Maschinen antworteten beim Lesen, keine ohne Strom. Alle 452 Schubladen gelesen, alle fertigen
  Teile auf ihrem Zielbestand, alle 24 Vorratsschubladen der älteren Hallen voll oder fast voll.
- **16:48 UTC, Quest Icons 1.3.17:** Zwischen 16:02 und 16:22 UTC war der Server achtmal abgestürzt. Eine Klasse von Nameless Trinkets ließ sich
  auf einem reinen Server nicht laden. Die Korrektur liegt als Schalter `nameless_trinkets_server` in Quest Icons (nur auf dem Server
  nötig), im Test mit Gegenprobe bestätigt. Neustart in 64 Sekunden. Für andere Server steckt sie in V1.9.1.
- **19:49 UTC, Rest der alten 1.20.1-Installation gelöscht** (nach dem Ja des Nutzers): Mods, Einstellungen, Logs, Todes-Sicherungen und
  Bauplan-Dateien, rund 0,7 GB.
- **20:17 UTC, der Rest von V1.9.1:** Versionsanzeige für die Serverliste, korrigierter Quest-Text und README liegen auf dem Server. Sie gelten seit
  dem Neustart am 25.12. (nächster Abschnitt).

### V1.9.1 auf dem Community-Server, Obergrenzen der Fabrik und Quarry-Test (25.12.2026)

- **Neustart um 11:42:57 UTC** nach einem Countdown von 30 Minuten im Chat (Regel des Nutzers: leerer Server sofort, sonst 30 Minuten). Nach
  54 Sekunden wieder da: 272 von 272 Mods, alle dauerhaft geladenen Bereiche und alle Tesseract-Kanäle unverändert, kein Absturz. Das
  Bisect-Panel zeigt weiter 1.8.0, weil V1.8.1 bis V1.9.1 von Hand eingespielt wurden. Das betrifft nur die Anzeige.
- **Was die Fabrik ansammelt:** Jede Sorte füllt sich bis zur Obergrenze ihrer Schublade, dann wartet die Maschine, bis etwas entnommen wird.
  - 8 Stück je Rüstungsteil und Werkzeug
  - 64 Quantum Solar Panels, Interdimensional SUs und Tesserakte
  - 512 je Zwischenprodukt, bei Grundstoffen mehr
  - Beim Lesen am 25.12. standen 172 von 210 Sorten genau an der Obergrenze, alle 14 Rüstungsteile und Werkzeuge bei 8 von 8.
- **Korrektur im Fusionslabor (11:47 UTC):** Eine Maschine verbrauchte Zinn und Helium der Fabrik für Kühlzellen, bis ihre Schublade mit
  32.768 Plätzen voll gewesen wäre. Das Zinn der Fabrik war dadurch fast leer. Die Obergrenze liegt jetzt bei 8.192, die vorhandenen 7.065 Zellen sind
  noch da. Vorher in einer Kopie geprüft: Sind Schublade und Ausgabeplatz voll, steht die Maschine, Zinn und Helium bleiben gleich.
- **Obergrenze 64 statt 8 für Rüstungen und Werkzeuge, nur in der Kopie getestet:** In den 14 Schubladen je eine Aufrüstung getauscht (Eisen gegen
  Smaragd). Die Fertigung läuft sofort weiter. Nach 14 Spielminuten lagen elf der 14 Sorten bei 57 bis 64. Solar Panels, SUs und Tesserakte blieben
  bei 64. Auf dem Server nicht geändert, das entscheidet der Nutzer.
- **Quarry mit drei Tesserakten, in Kopien der Basis getestet:**
  - Aufbau: oben Energie („Power“, nur empfangen), daneben Flüssigkeiten („Fluids“, nur senden) und Gegenstände („Storage“, nur senden).
  - Quarry Plus und Chunk Destroyer gruben eine Fläche von 13 × 13 (innen 11 × 11) bis zum Bedrock, ohne dass jemand in der Nähe war. Nach einem
    Neustart des Servers machten beide von selbst weiter. Alle Gegenstände kamen im Lager an.
  - Häufige Blöcke und Erze landen in der Wandschublade ihrer Sorte im Lagerkeller (Massengut bis 524.288 je Sorte). Sorten ohne eigene Schublade
    kommen in eine Kiste des Lagers. Welche das ist, hängt davon ab, welcher Teil der Basis gerade geladen ist: Lagerkeller, Sammelkiste der End-Farmen oder
    Fabrikkeller. Jedes Lager-Terminal zeigt alles zusammen. Flüssigkeiten gehen in die zwei Tanks am Dock, also höchstens zwei Sorten. Eine dritte bleibt in
    der Quarry.
  - **Fund dabei:** Ein Tank von Tech Reborn meldete seinen neuen Füllstand nicht zum Speichern an. Was über ein Rohr oder einen Tesserakt ankam, konnte nach einem
    Neustart fehlen. In der Kopie nachgestellt: vor dem Neustart 82 Eimer Lava, danach ein leerer Tank. Behoben mit Quest Icons 1.3.18 (Schalter
    `techreborn_tank_saved`, Kapitel 22 in `02_quest_icons.md`), noch nicht auf dem Server. Gegenstände und Strom waren nie betroffen, auf der Festplatte nachgesehen.
  - Auch aus dem Nether und der Mining-Dimension kommen Strom, Gegenstände und Flüssigkeiten an: 7.071 Cobbled Deepslate im Lagerkeller, 1.302 Eimer Lava im
    Tank am Dock. Das passt zu dem, was neben den Gruben noch im Boden steckt.
  - **Große Grube, 64 × 64 (innen 62 × 62), mit dem Chunk Destroyer:** nach 31.200 Ticks fertig, das sind 26 Minuten. In der Maschine blieb nichts
    liegen, das Loch war bis zum Bedrock leer. Nur Beutekisten lässt sie stehen. Im Lager kamen unter anderem rund 200.000 Cobbled Deepslate, 4.500 Rohkupfer,
    2.900 Lapislazuli, 2.000 Redstone, 1.500 Kohle, 1.100 Roheisen und 369 Diamanten an.
  - **Tempo der Quarry Plus:** unverzaubert ein Block je vier Ticks (5 pro Sekunde), mit Efficiency V rund ein Block je Tick (20 pro Sekunde, gemessen auf
    einem Feld aus Stein). Hochgerechnet auf 64 × 64 bis zum Bedrock: rund 27 Stunden und knapp 7 Stunden. Fortune III braucht viermal so viel Strom,
    Unbreaking III gleicht das wieder aus.
  - **Strom:** Über das Dock kommen höchstens 16.384 E je Tick. Der Chunk Destroyer nutzt das ganz aus, für die große Grube rund 510 Millionen E. Der
    gemeinsame Speicher (1 Milliarde E) blieb dabei am Tag voll. Ist niemand in der Nähe, macht die Basis am Tag mehr als 200.000 E je Tick Überschuss, nachts
    deckt sie ihren Verbrauch. Auch wenn die ganze Basis geladen ist, sinkt der Speicher nachts nur um rund 900 E je Tick.
  - **In einem Claim gräbt keine Quarry,** auch nicht im eigenen: Für den Claim-Schutz ist sie ein fremder Spieler. Steht sie selbst im Claim und liegt
    die Grube daneben, gräbt sie normal.
  - Die Module für Pumpe, Müllfilter und Bedrock gibt es unter Fabric nicht. Wasser und Lava räumt die Quarry selbst weg. Der Chunk Destroyer wirft
    Erde, Stein und Cobblestone von sich aus weg. Der Quest-Text „Let the Machines Dig“ ist für die nächste Version korrigiert.

### Insel „The Mystic Fields“ auf dem Community-Server (24.12.2026)

Eine eigene schwebende Insel, auf der der Nutzer das Quest-Kapitel „The Mystic Fields“ selbst durchspielen kann. Alles ist vorbereitet, aber
nichts vorweggenommen: Die Felder sind leer, und in keiner Kiste liegt ein Quest-Item oder Essence.

- **Aufbau:** drei Terrassen mit sechs Feldern (je eine Stufe besserer Boden, 80 Pflanzplätze, Wasser in der Mitte), dazwischen der Altarplatz
  vor einem Wasserfall, oben der Gipfel mit einem Drachen. Zwei Gewächshäuser: „Workshop“ im Westen, „Soul House“ im Osten. Brücke zur
  Hauptinsel, Pavillon, Brunnen, Bäume in den Farben der sechs Stufen, darüber ein Luftschiff.
- **Zwölf Stationen mit Nummern:** Jede hat eine Tafel mit den passenden Quests, eine Kiste mit den Zutaten und, wo nötig, eine Werkbank. Am Tor
  liegt ein Büchlein, das der Reihe nach durch das Kapitel führt.
- **Rohstoffe:** Hinter dem Wasserfall liegt eine Grotte mit Inferium-, Prosperity- und Soulium-Erz (rund 380, 460 und 340 Blöcke). Auf dem Server
  gäbe es diese Erze sonst nur in neuen Gebieten.
- **Maschinen:** Growth Accelerators unter allen Feldern (zehn je Pflanze auf den beiden unteren, vier auf den anderen, neun unter den
  beiden Crux-Beeten), sechs Harvester mit Hebel, Furnace, Seed
  Reprocessor, Ore Infuser und Soul Extractor mit Strom. Ein Tesserakt holt Strom und verbindet das Lager.
- **Lager:** Vier Terminals zeigen das ganze große Lager. Die Harvester füllen einen eigenen „Essence Store“ aus Schubladen.
- **Gemessen im Test:** Alle sechs Harvester zusammen brachten in 200 Sekunden rund 1.500 Inferium Essence. Die Insel kostet keine spürbare
  Rechenzeit: Der Testserver brauchte mit der ganzen Basis und laufenden Feldern 17,7 von 50 ms je Tick.
- **Live seit 18:11 UTC:** 155.875 Blöcke, 119 Figuren und Schilder, keiner falsch, kein Neustart, niemand flog raus. Danach auf dem Server geprüft:
  Strom kommt über den Kanal „Power“ (zehn Maschinen achtmal geleert, jedes Mal sofort wieder voll), Gegenstände gehen aus der Sendekiste
  ins Lager.
- **Nachgeprüft am Abend:**
  - Alle Tafeln und alle Buchseiten im echten Spiel-Client im Bild gelesen. An Station 3 verdeckte das Terminal eine Zeile. Der Text ist jetzt
    kürzer, die beiden Tafeln sind seit 18:44 UTC auch auf dem Server geändert.
  - Kanal „Fluids“ in einer Kopie der Basis ausprobiert: 25 Eimer Lava verschickt, alle 25 kamen im Tank am Dock an.
  - Die Insel liegt vollständig im geschützten Gebiet des Besitzers.
- **Läuft nur, wenn jemand in der Nähe ist.** Die Insel ist nicht dauerhaft geladen. Ist niemand da, ruhen Felder und Maschinen.
- **Das Kapitel ist am Anfang gesperrt,** bis die Quest „Settled In“ geschafft ist. Ein Admin kann sie mit
  `/quests complete 70AE548090DE3D9A` abhaken.
