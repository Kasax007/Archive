# 02 – Quest Icons: das Quest-System von Dreamcraft

**Quest Icons** ist dein Mod, der früher nur Icons für Quest-Bücher geliefert hat (Repo
`Kasax007/Kasax_Quests_Items_Mod-1.19.2`, Branch `26.3`, CurseForge-Projekt **690531**). Für Minecraft 26.3 ist daraus
ein komplettes Quest-Buch im Stil von FTB Quests geworden.

**Warum im eigenen Mod?** FTB Quests gibt es für Fabric nur bis 26.1.2, also nicht für 26.3. Dreamcraft braucht aber
eine Quest-Story. Quest Icons hatte schon ein CurseForge-Projekt und lässt sich per API hochladen, deshalb kam das
Quest-System dort hinein (siehe `dreamcraft/PLAN.md` im Archiv).

Stand 7.11.2026: Die neueste FTB-Quests-Datei ist 26.1.2.10 vom 5.11. (nur NeoForge); für 26.2 und 26.3 gibt es
keine. Seit 1.2.0 holt `/quests import ftbquests` ein FTB-Quests-Buch herüber (Abschnitt 12).

| Eckdaten | |
| --- | --- |
| Minecraft / Loader | 26.3 (Loader 0.19.5 oder neuer, Branch `26.3`), seit 1.2.0 auch 26.2 (Loader 0.18.4 oder neuer, Branch `26.2`); Fabric, Java 25, braucht Fabric API |
| Aktuelle Version | **1.3.0** für 26.3 (Datei 9501059) und 26.2 (Datei 9501060), freigegeben am 7.11.2026 um 23:24 Uhr deutscher Zeit; davor 1.2.0 (9499549 / 9499550) |
| Mod-ID / Paket | `questsicons` / `net.kasax.questsicons` |
| Port | von 1.21.1 (Yarn-Namen) auf 26.3 (offizielle Mojang-Namen) |
| Server | muss auf dem Server **und** auf jedem Client installiert sein |
| Quest-Dateien | `config/questsicons/quests` (SNBT, Aufbau wie bei FTB Quests) |

---

## 1. Das Quest-Buch für Spieler

### Öffnen
- Taste **J** (in den Steuerungs-Einstellungen änderbar; nochmal J schließt das Buch).
- Rechtsklick mit dem Item **Quest Book**. Jeder neue Spieler bekommt beim ersten Betreten eines eine
  (abschaltbar mit `give_book_on_first_join` in `data.snbt`).
- Im Inventar der kleine **✉-Knopf** oben links.
- Befehl `/quests open`.
- Seit 1.1.0 nennt der Tooltip des Quest Book die Taste, mit der es aufgeht.

### Aufbau
- **Links die Kapitelliste**, gruppiert in Kapitelgruppen (in Dreamcraft „✦ The Dream“ und „✦ Side Paths“).
- **Rechts die Quest-Karte** des gewählten Kapitels: ziehen verschiebt sie, das Mausrad zoomt.
  Abhängigkeits-Linien verbinden die Quests, Kapitel können Bilder auf der Karte zeigen.
- **Farben:** gesperrte Quests sind grau, erledigte grün, ein goldenes **!** zeigt Belohnungen, die auf dich warten.
- **Formen:** 10 Quest-Formen – circle, square, rounded square (`rsquare`), diamond, pentagon, hexagon, octagon,
  heart, gear und star. Ein Kapitel kann eine Standardform haben, jede Quest eine eigene Form und Größe.
- **Quest-Fenster:** Klick auf eine Quest öffnet Text, Aufgaben (Tasks) und Belohnungen (Rewards) mit Knöpfen
  *Submit*, *Done!*, *Claim*, *Choose*, *Pin* und *Close*.
- **Claim all (n)** in der oberen Leiste holt alles ab, was wartet – außer Auswahl-Belohnungen und Belohnungen mit
  `exclude_from_claim_all`.
- **Kapitel-Fortschritt:** Prozentanzeige; seit 1.1.0 steht dort 99 % statt eines Hakens, wenn noch eine Quest fehlt.
- **Toasts:** Ein Popup meldet „Quest completed!“ und „Chapter completed!“ (seit 1.1.0 nur von der Quest, die das
  Kapitel wirklich abschließt).
- **Theme (ab 1.3.7):** Der Pack-Entwickler legt die Farben des Buchs fest (Buch-Einstellungen). Spieler können sie mit
  dem Knopf **Theme** oben rechts (links neben ✕) für sich ändern, wenn der Entwickler das nicht abgeschaltet hat.
  Mehr in Abschnitt 17.

### Pins
- Im Quest-Fenster **Pin** klicken: bis zu 4 angeheftete Quests stehen oben links im Bildschirm, jeweils mit dem
  Fortschritt ihrer Aufgaben. **Unpin** nimmt sie wieder weg.
- Pins werden auf dem eigenen Rechner gespeichert, in `config/questsicons-pinned.txt`.

### Quests ohne Aufgabe
Eine Quest ohne Tasks schließt sich von selbst ab, sobald ihre Voraussetzungen erfüllt sind
(`QuestServer.java`, „tasks.isEmpty() … completeQuest“). Dreamcraft nutzt das z. B. für Kapitel-Starts wie
„The Dream Calls“ oder für „A Dragon's Treasure“ (eine von zwei Voraussetzungen reicht).

---

## 2. Alle Aufgaben-Typen (11)

| Typ (`type`) | Was der Spieler tun muss | Wichtige Felder |
| --- | --- | --- |
| `item` | Items im Inventar haben. Item-Tags gehen auch (`#minecraft:logs`). Mit `consume_items` werden sie über den Knopf **Submit** abgegeben. | `item`, `count`, `consume_items`, `match_components` |
| `checkmark` | Nur ein Häkchen setzen (Knopf **Done!**). | `title` |
| `kill` | Eine Anzahl Mobs eines Typs oder eines Entity-Tags besiegen. | `entity`, `value` |
| `advancement` | Einen Fortschritt (Advancement) erreichen, oder nur eines seiner Kriterien. | `advancement`, `criterion` |
| `dimension` | Eine Dimension betreten. | `dimension` |
| `biome` | Ein Biom oder einen Biom-Tag finden. | `biome` |
| `structure` | In einer Struktur stehen, z. B. einem Dorf (auch Struktur-Tags). | `structure` |
| `xp` | Eine Anzahl Level oder XP-Punkte erreichen, oder per Knopf bezahlen. | `value`, `points`, `consume` |
| `stat` | Einen Statistik-Wert erreichen, z. B. Sprünge oder gelaufene Zentimeter. | `stat`, `value` |
| `observation` | Einen Block oder Mob eine Weile ansehen. | `observe`, `entity`, `timer` (Ticks) |
| `location` | Einen Ort in einer Dimension erreichen (mit Radius). | `dimension`, `x`, `y`, `z`, `radius` |

Seit 1.1.0 gilt: Steht in einer Aufgabe ein Tippfehler (falscher Tag, Mob, Biom, Struktur, Statistik oder
Advancement), wird die Aufgabe mit **einer** Meldung im Log abgeschaltet, statt jeden Tick Fehler zu werfen – bis
`/quests reload`.

## 3. Alle Belohnungs-Typen (8)

| Typ (`type`) | Was der Spieler bekommt |
| --- | --- |
| `item` | Ein beliebiges Item in beliebiger Menge |
| `xp` | XP-Punkte |
| `xp_levels` | XP-Level |
| `command` | Führt einen Befehl für den Spieler aus; Platzhalter `{p}`, `{x}`, `{y}`, `{z}`, `{quest}`. Im Buch steht „Surprise!“ |
| `random` | Ein gewichteter Zufallsgriff aus einer Reward-Tabelle |
| `choice` | Der Spieler wählt eines von mehreren Items (Knopf **Choose**, Auswahlfenster „Pick one reward“) |
| `loot` | Würfelt eine Loot-Tabelle aus (Vanilla oder aus einem Datapack) |
| `advancement` | Vergibt ein Advancement |

- Eine Belohnung kann **pro Spieler** oder **einmal für das ganze Team** gelten (`team_reward`; Standard für das Buch
  über `default_reward_team`) und **automatisch** abgeholt werden (`auto`).
- Seit 1.1.0: Ein Eintrag, der ein nicht existierendes Item nennt (Tippfehler, entfernte Mod), gibt **keinen
  Barrier-Block** mehr aus; die Kiste bleibt zu und das Log nennt den kaputten Eintrag.

## 4. Loot Crates und Mystery Reward

### Loot Crates (vier Stufen)
| Item | Seltenheit | Tabelle |
| --- | --- | --- |
| Common Loot Crate | gewöhnlich | `reward_tables/common_crate.snbt` |
| Rare Loot Crate | ungewöhnlich | `reward_tables/rare_crate.snbt` |
| Epic Loot Crate | selten | `reward_tables/epic_crate.snbt` |
| Legendary Loot Crate | episch | `reward_tables/legendary_crate.snbt` |

- Rechtsklick öffnet die Kiste und gibt einen zufälligen Eintrag ihrer Tabelle („You found 3x …!“).
- Eine Reward-Tabelle ist eine Liste aus Item, Anzahl und Gewicht. Höheres Gewicht = wahrscheinlicher.
- **Das Pack füllt die Tabellen**, deshalb passen die Kisten in jedes Modpack. Fehlt eine Tabelle, sagt die Kiste,
  dass sie leer ist, und bleibt in der Hand.
- Kisten sind normale Items und taugen deshalb selbst als Quest-Belohnung.
- Seit 1.1.0 kommen große Belohnungen in normalen Stapeln.
- **Bis 1.3.6 ging die Beute der letzten Kiste oft verloren** (Meldung vom 15.12.2026). Hatte man das Item noch nicht
  (oder war es nicht stapelbar), landete es im Slot der Kiste, und Minecraft leerte diesen Slot nach dem Benutzen.
  Ab 1.3.7 (`26.3` = `c9b97ac`) meldet `use()` mit `heldItemTransformedTo`, was wirklich in der Hand liegt. Seitdem
  liegt die Beute im Slot der Kiste. Geprüft mit dem Selbsttest-Schritt `crates` und im Dreamcraft-Pack
  (`research/quest-icons-crates-2026-12-15/`).
- Was in Dreamcraft in den vier Tabellen liegt, steht in [01_dreamcraft.md](01_dreamcraft.md#loot-kisten-in-dreamcraft).

### Mystery Reward (`questsicons:quest_reward`)
- Die frühere „Treasure Chest“ heißt in 26.3 **Mystery Reward**.
- **5 Nutzungen**; jeder Rechtsklick gibt 1 bis 3 eines zufälligen Items aus dem ganzen Spiel (jede Mod zählt mit).
- **Keine Preise sind:** Luft, Barriere, Licht, Strukturleere, Debug-Stick, Wissensbuch, Grundgestein,
  Endportalrahmen, verstärkter Tiefenschiefer, Spawner, Trial Spawner, Vault, knospender Amethyst, versteinerte
  Eichenstufe, alle Operator-Blöcke (Befehlsblöcke usw.), Items abgeschalteter Experimente, Quest Icons' eigene Items
  und alles mit `spawn_egg`, `command`, `creative` oder `debug` im Namen. (Die Sperrliste kam mit 1.1.0.)

---

## 5. Teams

- Jeder Spieler startet in einem **eigenen Team**.
- `/quests team create <Name>` gibt dem Team einen Namen; wer in einem geteilten Team ist, startet damit ein neues.
- `/quests team invite <Spieler>` lädt ein; der Eingeladene tritt mit `/quests team join <dein Name>` bei. Seit 1.1.0
  lässt sich die Einladung im Chat **anklicken**.
- Team-Mitglieder teilen Aufgaben-Fortschritt und erledigte Quests. Wer beitritt, **ersetzt seinen eigenen
  Fortschritt durch den des Teams**.
- Belohnungen holt jeder selbst ab – außer Team-Belohnungen, die einmal für alle zählen.
- `/quests team info` zeigt Team, Mitglieder und erledigte Quests; `/quests team leave` verlässt das Team (man
  beginnt mit leerem eigenem Fortschritt).

## 6. Alle Befehle

| Befehl | Wer | Wirkung |
| --- | --- | --- |
| `/quests open` | alle | öffnet das Buch |
| `/quests reload` | OP (Level 2) | lädt die Quest-Dateien neu von der Platte |
| `/quests givebook <Spieler>` | OP | gibt ein Quest Book |
| `/quests complete <Quest\|all> [Spieler]` | OP | erledigt eine Quest oder alle |
| `/quests reset <Quest\|all> [Spieler]` | OP | setzt eine Quest oder den ganzen Fortschritt zurück |
| `/quests import ftbquests [preview\|run\|merge] [Ordner]` | OP (Level 2) | importiert ein FTB-Quests-Buch (seit 1.2.0, Abschnitt 12) |
| `/quests team info \| create \| invite \| join \| leave` | alle | Teams (siehe oben) |

`/questbook` funktioniert genauso wie `/quests` (Weiterleitung). Quelle: `server/QuestCommands.java`.

---

## 7. Für Pack-Macher: Editor und SNBT-Dateien

### Dateien (Aufbau wie FTB Quests)
```
config/questsicons/quests/
  data.snbt              Buch-Einstellungen
  chapter_groups.snbt    Kapitelgruppen
  chapters/<name>.snbt   ein Kapitel pro Datei
  reward_tables/<name>.snbt  Reward-Tabellen (auch die der Loot Crates)
```
- Beim ersten Start schreibt der Mod ein kleines Beispielkapitel.
- Kommas zwischen Einträgen sind optional. IDs sind 16-stellige Hex-Zahlen oder ein beliebiger lesbarer Name.
- Texte können `&`-Farbcodes, Übersetzungsschlüssel in geschweiften Klammern (`{mypack.quest.title}`) und JSON-Text.
- Beschreibungen können Bilder zeigen: `{image:namespace:path.png width:120 height:60}`.
- **`data.snbt`:** `title`, `icon`, `default_quest_shape`, `default_reward_team`, `give_book_on_first_join`,
  `background`, ab 1.3.7 `theme` (Vorlage oder `custom`, fehlt bei Purple), `theme_color` (nur bei `custom`) und
  `allow_player_theme` (nur `false` wird geschrieben: kein Theme-Knopf für Spieler).
- **Kapitel:** `id`, `filename`, `title`, `subtitle`, `icon`, `group`, `order_index`, `default_quest_shape`,
  `hide_until_startable`, `quests`, `images`.
- **Quest:** `id`, `title`, `subtitle`, `icon`, `x`, `y`, `shape`, `size`, `dependencies`,
  `dependency_requirement` (`all_completed` oder `one_completed`), `optional`, `hide_until_deps_complete`,
  `hide_dependency_lines`, `invisible`, `disable_toast`, `description`, `tasks`, `rewards`.
- Nach Änderungen an den Dateien: `/quests reload`. Jede Änderung geht sofort an alle Spieler.
- Seit 1.1.0 überschreiben sich von Hand geschriebene Quests ohne ID nicht mehr gegenseitig.

### Der Editor im Spiel
- Operatoren (Level 2) sehen oben im Buch den Knopf **Edit**.
- Im Edit-Modus zieht man Quests auf der Karte herum.
- **Rechtsklick auf eine Quest:** als SNBT bearbeiten, Abhängigkeit hinzufügen/entfernen (danach die Quest anklicken,
  die vorher fertig sein muss; Esc bricht ab), alle Abhängigkeiten löschen, Icon = Item in der Hand, Item-Aufgabe
  oder Item-Belohnung aus dem Item in der Hand, Häkchen-Aufgabe, 100-XP-Belohnung, Form wechseln, duplizieren,
  löschen.
- **Rechtsklick auf eine freie Stelle:** neue Quest, Kapitel-Einstellungen (SNBT), „Reload files from disk“.
- **Kapitelliste:** „+ New chapter“; Rechtsklick auf ein Kapitel: verschieben, Einstellungen, Icon, löschen (mit Shift,
  wenn es noch Quests hat).

### Wie Dreamcraft seine Quests schreibt
Dreamcraft schreibt die SNBT-Dateien nicht von Hand, sondern mit einem Generator im Modpack-Repo
(`tools/dc_quests.py`, `dc_quests_raft.py`, `dc_quests_pets.py`, Bibliothek `qlib.py`). Die Quest-IDs sind
FNV-1a-Hashes von „Kapitel:Quest-Schlüssel“ und bleiben deshalb stabil. Details in
[01_dreamcraft.md](01_dreamcraft.md#9-die-quests).

---

## 8. Die 32 Icons

Alle liegen im Creative-Tab **Quest Icons**, stapeln sich nicht (1 pro Slot) und taugen als Icon für Quests und
Kapitel – oder als Belohnung. Die ersten zwölf gab es schon vor 26.3, die zwanzig `icon_*` kamen mit 1.0.0 dazu.

| ID | Name im Spiel | Bedeutung |
| --- | --- | --- |
| `chapter_lock` | Chapter Lock | Schloss für gesperrte Kapitel |
| `end_lock` | End Lock | Schloss im End-Stil |
| `quest_backpack` | Backpack Icon | Rucksack |
| `quest_crown` | Crown Icon | Krone – in Dreamcraft die **Quest Crown**, Zutat des Dream Star |
| `quest_dungeon` | Dungeon Icon | Dungeon |
| `quest_key` | Key Icon | Schlüssel |
| `quest_portal_one` | Green Portal Icon | grünes Portal |
| `quest_portal_two` | Purple Portal Icon | lila Portal |
| `quest_portal_three` | Blue Portal Icon | blaues Portal |
| `quest_portal_four` | Yellow Portal Icon | gelbes Portal |
| `quest_portal_five` | Grey Portal Icon | graues Portal |
| `logo_fabric` | Dreamcraft Logo | das Dreamcraft-Logo |
| `icon_compass` | Compass Icon | Kompass |
| `icon_sword` | Sword Icon | Schwert |
| `icon_shield` | Shield Icon | Schild |
| `icon_pickaxe` | Pickaxe Icon | Spitzhacke |
| `icon_magic` | Magic Orb Icon | Magiekugel |
| `icon_gear` | Gear Icon | Zahnrad |
| `icon_house` | House Icon | Haus |
| `icon_food` | Food Icon | Essen |
| `icon_map` | Map Icon | Karte |
| `icon_star` | Star Icon | Stern |
| `icon_trophy` | Trophy Icon | Pokal |
| `icon_skull` | Skull Icon | Totenkopf |
| `icon_heart` | Heart Icon | Herz |
| `icon_question` | Question Icon | Fragezeichen |
| `icon_exclamation` | Exclamation Icon | Ausrufezeichen |
| `icon_raft` | Raft Icon | Floß |
| `icon_potion` | Potion Icon | Trank |
| `icon_chest` | Chest Icon | Truhe |
| `icon_tree` | Tree Icon | Baum |
| `icon_moon` | Moon Icon | Mond (Icon von Dreamcraft-Prolog und Story-Gruppe) |

Weitere Items des Mods: **Quest Book**, die vier **Loot Crates**, **Mystery Reward**, **Dream Star** und
**Dream Star Pedestal** (siehe nächster Abschnitt). Wer ein eigenes Icon will, kann laut Beschreibung Pixel-Art
schicken („giant collaboration of icons“).

---

## 9. Der Dream Star und sein Sockel (neu in 1.1.0)

Der **Dream Star** ist die End-Trophäe von Dreamcraft – wie der ATM Star der All-The-Mods-Packs. Tooltip: „Proof
that you finished Dreamcraft“.

**Eigenschaften (aus Code und Changelog):**
- stapelt nicht (1), Seltenheit episch, glänzt, animierte leuchtende Textur;
- fallengelassen verbrennt er nicht in Feuer oder Lava, übersteht Explosionen, Kaktus und Blitz
  (Damage-Tag `questsicons:dream_star_immune`) und **verschwindet nie**;
- das Herstellen schaltet die Challenge **„Living the Dream“** frei (Advancement `questsicons:dream_star`).

### Rezept in Dreamcraft
Es gibt das Rezept nur, wenn **alle** Mods `techreborn`, `mythicupgrades`, `wizards`, `paladins`, `raft` und
`tamagotchi` geladen sind und alle Zutaten-IDs existieren (Fabric-Ladebedingung).

```
Ametrine Ingot   | Quest Crown        | Ametrine Ingot
Netherite-Stab   | Nether Star        | Lapotronic Energy Orb
Tamagotchi Heart | Dragon Egg / Head  | Heart of the Tide
```

| Zutat | Mod | Woher in Dreamcraft |
| --- | --- | --- |
| 2× Ametrine Ingot | Mythic Upgrades | 4 Ametrine (End) + 4 Necoium Ingots ergeben 1 Barren |
| Quest Crown | Quest Icons | kein Rezept – Belohnung der Quest „Master of Dreams“ (sie gibt zwei) |
| Netherite Arcane/Fire/Frost Staff **oder** Netherite Holy Staff | Wizards bzw. Paladins & Priests | Kapitel 4 „Paths of Power“ |
| Nether Star | Minecraft | den Wither besiegen |
| Lapotronic Energy Orb | Tech Reborn | Spitze von Tech Reborn, Kapitel 3 |
| Tamagotchi Heart | Tamagotchi | 5 rote Farbe um eine Amethystscherbe |
| Dragon Egg **oder** Dragon Head | Minecraft | Ei nach dem ersten Drachenkampf, Kopf am Bug jedes End-Schiffs |
| Heart of the Tide | Beach Craft | Beute des Bosses Leviathan (Kapitel 6) |

### Rezept überall sonst (ohne diese Mods)
```
Totem of Undying        | Dragon Egg / Head | Totem of Undying
Block of Netherite      | Nether Star       | Block of Netherite
Enchanted Golden Apple  | Heavy Core        | Enchanted Golden Apple
```
Die beiden Rezepte schließen sich gegenseitig aus. Im laufenden Dreamcraft-V1.3-Testclient hat der Registry-Dump
bestätigt: `dream_star` geladen, `dream_star_vanilla` nicht geladen, `dream_star_pedestal` geladen.

### Dream Star Pedestal
```
Gold Ingot          | Amethyst Shard      | Gold Ingot
                    | Quartz Pillar       |
Polished Blackstone | Polished Blackstone | Polished Blackstone
```
- Rechtsklick mit dem Stern legt ihn auf den Sockel: Er **schwebt, dreht sich langsam, funkelt** und der Sockel
  leuchtet mit Lichtstufe 15.
- Mit leerer Hand nimmt man ihn zurück. Wird der Sockel abgebaut, fällt der Stern heraus; der Sockel droppt sich
  selbst. Trichter können den Stern nicht herausziehen, Kolben schieben den Sockel nicht.
- Das Rezept des Sockels wird freigeschaltet, sobald man einen Dream Star hat.

---

## 10. Versionen

| Version | CurseForge-Datei | Datum | Was |
| --- | --- | --- | --- |
| **1.0.0+26.3** | 9402494 | 2.11.2026 | Port auf 26.3 und das komplette Quest-System: Kapitel und Gruppen, Karten mit 10 Formen, Linien und Bildern; 11 Aufgaben- und 8 Belohnungs-Typen; Teams, „Claim all“, Toasts, Pins; SNBT-Dateien; Editor; Quest Book, vier Loot Crates und 20 neue Icons |
| **1.0.1+26.3** | 9409345 | 2.11.2026 | Wer mit `/quests team join` einem Team beitrat, bekam beim nächsten Login ein zweites Quest Book. Das Team merkt sich jetzt, dass der Spieler schon eines hat. |
| **1.0.2+26.3** | 9415031 | 3.11.2026 | **Hotfix:** Klicks im Quest-Buch gingen nicht (siehe unten). |
| **1.1.0+26.3** | 9429010 | 3./4.11.2026 | Dream Star und Pedestal; Escape schließt zuerst das offene Fenster; keine Klicks mehr „durch“ Auswahlfenster und Menüs; weggescrollte Knöpfe reagieren nicht mehr; Team-Reparatur nach Server-Neustart; kaputte Aufgaben werden abgeschaltet statt Log-Spam; Quests ohne ID überschreiben sich nicht; XP-Aufgaben zählen die aktuellen XP; 99 % statt Haken; Mystery Reward ohne Creative-Blöcke; Loot Crates in normalen Stapeln; kein Barrier-Block für unbekannte Items |
| **1.2.0+26.3** | 9499549 | 7.11.2026 | FTB-Quests-Import (`/quests import ftbquests`, Abschnitt 12); dafür neu: optionale Aufgaben, Items als „eins von“ oder ganze Mod (`@mod`), unscharfer Abgleich der Item-Daten, zufällige Bonus-Menge, Befehle mit Level 3 und 4, Bilder nach einer Quest, versteckte Linien zu Folge-Quests, unsichtbare Kapitel, Form „none“, FTB-Text (`&#RRGGBB`, `{keys}`); große Bücher als „large payload“; abgeschnittene Titel behalten ihre Farbe; fehlende Bilder werden weggelassen |
| **1.2.0+26.2** | 9499550 | 7.11.2026 | Erste Fassung für 26.2 (Branch `26.2`), gleicher Umfang wie auf 26.3; Loader 0.18.4 oder neuer |
| **1.3.0+26.3** | 9501059 | 7.11.2026 | 470 Icons in 23 Kategorien (A–Z, Zahlen 0–20/25/30/32/50/64/99, Symbole, Pfeile, Status, Ränge, Tech, Magie, Natur, Erze, NPC-Sprechblasen …), 56 Questkarten-Bilder, sechs neue Creative-Tabs und Tags `#questsicons:icons/<kategorie>`; Ingame-Editor ohne SNBT (Abschnitt 13); Dream-Star-Rezept nimmt das Tamacraft Heart (Tag `questsicons:dream_star_hearts`) |
| **1.3.0+26.2** | 9501060 | 7.11.2026 | gleicher Umfang auf 26.2 |

Die Changelogs liegen in `docs/curseforge/changelog-<version>.md` im Mod-Repo. Dreamcraft nutzte 1.0.0 (V1, V1.1),
1.0.1 (V1.2), 1.0.2 (V1.2.1); V1.3 bis V1.4.1 nutzen 1.1.0.

### Wie es zum Hotfix 1.0.2 kam
1. **Das Symptom:** Spieler meldeten im Discord (Dreamcraft V1.2 mit Quest Icons 1.0.1), dass sie keine Quest öffnen
   konnten.
   Die erste Prolog-Quest („I am ready to dream“) und die Klassenwahl ließen sich nicht abhaken, Belohnungen nicht
   abholen. Ein Linksklick verschob nur die Karte.
2. **Die Ursache:** Minecraft 26.3 nutzt für Eingaben **SDL statt GLFW**. Dort ist die linke Maustaste **1**, die
   mittlere 2 und die rechte 3 (bei GLFW war links 0). Das Buch prüfte noch `button == 0`. Ein Linksklick kam also nie
   als Linksklick an.
3. **Warum es vorher nicht auffiel:** Die automatischen Tests öffneten Quests per Methodenaufruf, nicht mit echten
   Mausklicks. Der Code war deshalb „grün“, obwohl kein Mensch klicken konnte.
4. **Der Fix:** Links-, Rechts- (Edit-Menüs) und Mittelklick (Karte verschieben) nutzen jetzt
   `InputConstants.MOUSE_BUTTON_LEFT/RIGHT/MIDDLE`. Quest-Fortschritt blieb erhalten.
5. **Auslieferung:** Quest Icons 1.0.2 (Datei 9415031), sofort danach **Dreamcraft V1.2.1** (Datei 9415062,
   Server-Pack 9415063) mit Dank an den Discord im Changelog.
6. **Die Lehre:** Eigene Oberflächen immer mit **echten Klicks** testen (Cursor setzen und
   `pressMouse(InputConstants.MOUSE_BUTTON_LEFT)`), nie mit festen GLFW-Zahlen arbeiten. Dieselbe Falle traf in 1.1.0
   die Escape-Taste (GLFW 256, SDL 41) und in Tamagotchi und Challenge Craft weitere Screens. Seit 1.1.0 klickt der
   Selbsttest (`./gradlew runSelftest`, Quelle `src/selftest`) jeden Knopf des Buches wirklich: Aufgabe, Claim,
   Pin/Unpin, Close, Choose, Auswahlfenster, Escape und das Edit-Menü; außerdem Stern und Sockel im Überlebensmodus,
   in Lava, bei TNT, beim Droppen und die Rezepte.

---

## 11. Beschreibung auf CurseForge

`docs/curseforge/description.html` im Mod-Repo (Branch `26.3`), im Stil deiner alten Seite: Logo-Bild,
„Made with love, sweat and tears“, Bisect-Banner und deine Abschnittsbilder (imgur), dazu drei Screenshots
(`docs/curseforge/img/book.png`, `quest.png`, `icons.png`) und **10 Spoiler-Boxen** (Screenshots, Öffnen, Befehle,
Aufgaben- und Belohnungs-Typen, Kisten, Teams, Pins, Dream-Star-Rezepte, Quest-Dateien, Editor). Einfügen von Hand,
siehe [06_videos_und_beschreibungen.md](06_videos_und_beschreibungen.md).

Seit 7.11.2026 (1.2): `docs/curseforge/make_images_v3.py` baut `header_v3` (Sticker „1.2“, beide Versionen, „FTB
Quests import“), `glance_v3` (Band „Neu in 1.2“), `strip_import_v3`, `import_v3` (drei Schritte und was mitkommt) und
`strip_star_v3`; die übrigen Bilder bleiben `*_v2`. Die Seite hat einen neuen Abschnitt „Import from FTB Quests“, der
Spoiler nennt 26.2 und die Grenzen des Imports (Commit 81919fa). Kurzbeschreibung (Vorschlag auf der Übergabeseite):
„A quest book in the style of FTB Quests that imports your FTB Quests book with one command – chapters, quest map,
rewards, loot crates, teams, an in-game editor and 32 quest icons.“ Die neue Seite erst einfügen, wenn 1.2.0 auf
CurseForge freigegeben ist.

---

## 12. FTB-Quests-Import (neu in 1.2.0)

`/quests import ftbquests [preview|run|merge] [Ordner]` (Operatoren, Level 2). Quelle: `server/FtbImportCommand.java`
und das Paket `importer/` (`FtbFolder`, `FtbSnbtReader`, `Json5Reader`, `FtbItems`, `FtbImporter`, `ImportReport`).

- **Ordner:** Standard ist `config/ftbquests/quests` im Spiel- oder Server-Ordner. Ein Instanz-Ordner, ein
  `config`-Ordner oder ein absoluter Pfad geht auch.
- **preview** (Standard) liest nur und schreibt `config/questsicons/ftbquests-import-report.txt`.
- **run** sichert `config/questsicons/quests` nach `config/questsicons/backups/quests-<Zeit>/`, ersetzt das Buch und
  lädt es für alle neu. **merge** sichert genauso, behält die eigenen Kapitel und ersetzt oder ergänzt die FTB-Kapitel
  nach ID.
- **Chat:** Zahlen, die häufigsten Abweichungen und die fehlenden Mods mit der Zahl ihrer IDs. Lesen und Umwandeln
  laufen neben dem Server-Thread.

**Drei Formate:** 1.20 und älter (SNBT, Texte in den Kapitel-Dateien), 1.21 (SNBT mit `lang/<sprache>.snbt` oder
geteilten `lang/<sprache>/`-Ordnern wie in ATM10) und 26.1 (JSON5 mit geteilten Sprach-Ordnern; so speichert FTB
Quests 26.1.2.x alles). Der SNBT-Leser folgt den Regeln von FTB Library; der JSON5-Leser hält 64-Bit-IDs exakt.

**Was übernommen wird:** Buch (Titel, Icon, Standard-Form, Team-Belohnungen, Auto-Claim), Kapitelgruppen und Kapitel
in FTB-Reihenfolge, Kartenbilder (Position, Größe, Drehung, Farbe, „erst nach Quest X“), Quests (Platz, Größe, Form,
Linien, Texte mit `&`-Codes, `&#RRGGBB`, `{keys}`; Abhängigkeiten „eine“ oder „alle“, optional, unsichtbar, versteckt
bis erledigt, ohne Toast). Aufgaben: Item (IDs, 1.20-NBT, 1.21-Components, Upgrade mit dem Data Fixer von Minecraft,
Item-Filter als „eins von“, Tags, ganze Mods; Forge-Tags werden `c`-Tags), Checkmark, Kill, Advancement, Dimension,
Biom, Struktur, XP, Statistik, Observation (alle 7 Arten), Ort. Belohnungen: Item (mit Zufallsbonus), XP, Level,
Advancement, Befehl (Level 2–4, Platzhalter), random, loot (mit FTBs Chance auf „nichts“), choice, „all of table“
(eine Belohnung je Eintrag); Reward Tables nach Dateiname mit skalierten Gewichten. Die FTB-IDs bleiben, ein zweiter
Import aktualisiert das Buch statt es zu verdoppeln (getestet).

**Was nicht genau übernommen wird (steht alles im Bericht):** Flüssigkeit, Energie, Game Stages, KubeJS und andere
Mod-Aufgaben werden Checkmarks mit beschreibendem Titel. Übersprungen: Toast-, Game-Stage-, KubeJS- und
Währungs-Belohnungen (FTB Money), Quest-Links, Klick-Aktionen auf Bildern, Mob-Loot-Kisten, sequenzielle Aufgaben,
Guide-Seiten. Angenähert: flexible Progression, „versteckt bis Abhängigkeiten sichtbar“, „mindestens N“, wiederholbare
Quests (einmalig), Ort als Kugel statt Box. **Fortschritt wird nicht übernommen** (FTB speichert ihn in den
Weltdaten).

**Tests:**
- 16 JUnit-Tests (26.3 und 26.2): ein handgeschriebenes Buch in allen drei Formaten, beide Leser, Filter,
  Re-Import, zweite Sprache, unbekannte IDs nach Mod.
- Sechs echte Modpack-Bücher, gegengeprüft mit einem unabhängigen Python-Leser (`-PftbSamples=<Ordner>`; die Bücher
  sind „All Rights Reserved“ und nicht im Repo, `python3 -I tools/ftb_samples.py fetch <dir>` lädt sie neu):

| Pack | Format | Gruppen / Kapitel | Quests | Aufgaben (→ Checkmarks) | Belohnungen FTB → QI | Paket |
| --- | --- | --- | --- | --- | --- | --- |
| ATM9 | 2001, Texte im Kapitel | 9 / 67 | 4.034 | 4.898 (66) | 5.469 → 5.468 | 400 KiB |
| Prominence II (Fabric) | 2001 | 8 / 30 | 1.754 | 2.431 (16) | 2.133 → 2.085 | 259 KiB |
| ATM10 | 2101, geteilte lang | 10 / 67 | 4.891 | 6.137 (4) | 7.351 → 7.350 | 910 KiB |
| FTB StoneBlock 4 | 2101, `lang/en_us.snbt` | 3 / 22 | 942 | 1.611 (93) | 1.421 → 410 | 224 KiB |
| ATM11 | 26.1.2.9, JSON5 | 10 / 69 | 4.978 | 6.171 (4) | 7.085 → 6.575 | 907 KiB |
| FTB Evolution 2 | 26.1.2.10, JSON5 | 5 / 42 | 1.784 | 2.586 (56) | 3.364 → 1.733 | 475 KiB |

  Weniger Belohnungen: StoneBlock 4 hat 794 Währungs- und 248 Game-Stage-Belohnungen, Evolution 2 1.620
  Währungs-Belohnungen; bei ATM11 fehlt 508 Choice-Belohnungen schon im Original die Tabelle.
- Selbsttest im Spiel (`./gradlew runSelftest [-PselftestFtb=<Ordner>] [-PselftestFtbLarge=<Ordner>]`): 60 Prüfungen,
  0 Fehler auf 26.3 und 26.2. Einzelspieler mit echten Klicks (Kapitel, Quest, drei Checkmarks, Belohnung; 8
  Eichenstämme erfüllen die `#minecraft:logs`-Quest), dazu ein Server im Prozess, der ATM11 (4.978 Quests, 907 KiB) über
  den Large-Payload-Weg an den Client schickt.
- Produktiv-Rauchtests mit echten Fabric-Servern und den Release-Jars: 26.3 mit Loader 0.19.5 und ATM10; 26.2 mit
  Loader 0.18.4 und FTB Evolution 2 sowie ATM11.

**Unterschiede der 26.2-Fassung:** `Player.drop` ohne Vorhersage-Argument, `PushReaction.BLOCK` statt `IMMOVEABLE`,
Blöcke mit Block-Entity deklarieren noch `codec()`, Eingabe über GLFW (`InputConstants.Type.KEYSYM`), der Stern dreht
sich mit `PoseStack.mulPose`. Der Trigger `recipe_unlocked` liest dort `"recipe"` statt `"recipes"` (drei Advancements
korrigiert).

**Dateien und Commits:** `QuestIcons-1.2.0+26.3.jar` (sha1 `e8d50612cdbaf8f3df6ec6b31c8a583bc3fe6fc9`) und
`QuestIcons-1.2.0+26.2.jar` (sha1 `0f871056fd17883002c8762787c3b1ad811f1d1b`) lagen im Scratchpad
(`release_qi12/`); neu bauen mit `./gradlew build` auf dem jeweiligen Branch. 26.3: 441f27a, 1bed1c6, b088270
(Changelog), 81919fa (Beschreibung). 26.2: 441f27a, da1e46b, a5c4fd4, a561573. Changelogs
`docs/curseforge/changelog-1.2.0+26.3.md` und `changelog-1.2.0+26.2.md` mit „How to import from FTB Quests“.
CurseForge-Spielversionen: 26.3 = 17045, 26.2 = 16498, dazu Fabric 7499, Client 9638, Server 9639, Java 25 14454.

**Offen:** Bücher von FTB Quests 2111 (1.21.11) werden wie 1.21.1 behandelt (ungetestet, nur 4 Packs nutzen 2111).
ATM9-Texte sind Übersetzungsschlüssel `{atm9.…}` und brauchen die KubeJS-Sprachdateien des Packs.

---

## 13. Icon-Bibliothek und Ingame-Editor (neu in 1.3.0)

**Wunsch des Nutzers (7.11.):** „mega viele Symbole … das ABC, Zahlen und was in Kommentaren auf der Page erwähnt
wurde … direkt ingame einfügen“ und „Not everyone can easily write SNBT“. Umgesetzt von einem Agenten, gepusht auf
26.3 (05caa46 … 63c9080) und 26.2 (cba18fb … b312da0).

- **Kommentar-Wünsche abgedeckt:** Buchstaben (dreams01), Science/Industrie/Zukunft (madscientistslack: 24
  Tech-Icons, 12 Barren, 11 Erze), „mit NPC sprechen“ (tayengo: Questgeber- und Abgabe-Marker, Sprechblasen mit !, ?
  und rot), „so wenig Inhalt“ (jetzt 470 Icons, 56 Bilder). Offene Wünsche aus den Kommentaren: Forge-1.20.1-Port
  (läuft im Port-Agenten), Hinweis „nur Fabric“ (steht schon auf der Seite).
- **Aufbau:** Jedes Icon steht einmal in `tools/icons/manifest.py` (+ Kunst-Module); `generate.py` schreibt Texturen,
  Modelle, Sprache, Tags und `icon_library.json`, die der Mod beim Start liest (Registrierung, Tabs, Picker). Für
  Versionen vor 1.21.4 `--legacy`, für 1.20.x `--tag-folder items` (README in `tools/icons/`).
- **Editor (Edit-Modus, Operatoren):** Formulare für Quests, alle 11 Aufgaben- und 8 Belohnungstypen, Kapitel,
  Gruppen, Buch-Einstellungen, Reward Tables und Kartenbilder; Picker für Icons (Bibliothek nach Kategorie mit Suche,
  Inventar, alle Items, Item in der Hand), Bilder, Mobs, Biome, Dimensionen, Strukturen, Advancements, Loot-Tabellen,
  Statistiken, Quests und Tabellen; Prüfung vor dem Speichern (rotes Feld statt kaputtem Buch). Karte: Rechtsklick
  „New quest here / Paste here / Add picture here“, Ziehen mit Raster, Shift-Ziehen verbindet, Klick auf eine Linie
  entfernt sie, Strg für Mehrfachauswahl; Kopieren/Einfügen (Strg+C/V), Duplizieren, In Kapitel verschieben, Löschen
  mit Rückfrage, Undo (30 Schritte, Strg+Z). Speichert in dieselben SNBT-Dateien und schickt Änderungen sofort an alle.
- **Tests:** 15 Unit-Tests, Selbsttest 139/139 auf beiden Versionen (ein ganzes Kapitel nur über den Editor gebaut,
  dann neu geladen), Server-Selbsttest, Produktiv-Server 26.3 und 26.2. Nicht getestet: Produktiv-Client, zweiter
  Client gleichzeitig.
- **Beschreibung:** `description.html` mit `*_v4`-Bildern (`make_images_v4.py`), auf der Übergabeseite zum Kopieren.
  Seit 7.11. 23:24 Uhr freigegeben: jetzt einfügen.

## 14. Ports von 1.3.0 (8.11.2026)

Ausgewählt nach den neuen Modrinth-Modpacks (11.5.–7.11.2026): NeoForge 1.21.1 (857), Fabric 1.21.11 (624), Forge 1.20.1
(451), Fabric 1.21.1 (327), Fabric 26.1.x (381), Fabric 1.20.1 (211). Je ein Branch `port/<version>`, kein Architectury;
die Loader-Teile stecken in den Einstiegsklassen, `QuestNet`/`ClientNet` und (Forge) `ModRegistry`, ein kleines
`compat`-Paket hält den Quest-Code gleich wie in 26.x. Große Pakete gehen auf 1.21.1 und älter in nummerierten Teilen.

| Version | Datei | Getestet |
| --- | --- | --- |
| Fabric 1.21.1 | 9506691 | 16 JUnit, 139 Selbsttest-Prüfungen, ATM10-Import (4891 Quests), Produktiv-Server + Client |
| NeoForge 1.21.1 | 9506692 | 16 JUnit, 128 Prüfungen inkl. JEI, Produktiv: Import, Quest per echten Klicks gespeichert |
| Fabric 1.21.11 | 9506693 | 16 JUnit, 139 Prüfungen, Produktiv mit ATM10 |
| Fabric 26.1.2 | 9506695 | 16 JUnit, 139 Prüfungen, Produktiv mit ATM10 |
| Forge 1.20.1 | 9506696 | 15 JUnit im Spiel, 128 Prüfungen inkl. JEI, Produktiv (zwei Jar-Fehler gefunden und behoben) |
| Fabric 1.20.1 | 9506697 | 16 JUnit, 139 Prüfungen, Produktiv |

Unterschiede: auf 1.20.1 ist Item-Daten NBT (`tag`), Komponenten aus 1.21/26.1-FTB-Büchern fallen beim Import weg; das
Vanilla-Rezept des Dream Star nimmt dort ein Heart of the Sea statt Heavy Core. JEI 15.74 auf Forge 1.20.1 muss auch auf
dem Server liegen. Die Beschreibung nennt jetzt alle Versionen und Loader (Kopfbild „Fabric · NeoForge · Forge“).


## 15. NeoForge auf allen 1.21+-Versionen (12.11.2026)

- **Neu:** NeoForge 26.3 (`port/26.3-neoforge`, a16e423), 26.2 (42d12fc), 26.1.2 (b61a958), 1.21.11 (ff65fcf); dazu
  wie bisher NeoForge 1.21.1 und Forge 1.20.1. Große Bücher teilt NeoForge selbst in Pakete; die Dream-Star-Rezepte
  nutzen NeoForges Ladebedingungen. 26.1.2 und 1.21.11 nutzen `logoFile` (kennen `iconFile` noch nicht).
- **Geprüft je Version:** Unit-Tests 16/16 in NeoForge, Selbsttest 128/128 mit Bildern, Registry-Abgleich mit Fabric
  leer (1.034 Zeilen), echter NeoForge-Server per RCON und mit verbundenem Client 12/12 (Buch übers Netz, Editor,
  FTB-Import, Belohnungen).
- **Hochgeladen:** CurseForge 9567879 (26.3), 9568900 (26.2), 9568902 (26.1.2), 9568903 (1.21.11); Modrinth i89SZwEU,
  ZFJSFvH3, 1wkkdN5a, E6u2yclB. Damit zwölf Versionen 1.3.0 auf beiden Seiten.
- **Beschreibung:** Versionszeile und Voraussetzungen nennen NeoForge für 26.3, 26.2, 26.1.2, 1.21.11 und 1.21.1.

## 16. Quest Icons 1.3.1 (14.11.2026, nur Fabric 26.3)

Kleines Update zum Wochenende (Auftrag: jedes Projekt einmal für 26.3 aktualisieren).

- **Behoben:** Die 25 Item-Tags des Mods haben jetzt Namen. JEI, REI und EMI zeigen „Quest Icons: Arrows“ statt
  `#questsicons:icons/arrows` (Schlüssel `tag.item.questsicons.icons`, `…icons.<kategorie>`,
  `…dream_star_hearts`). Der Generator `tools/icons/generate.py` schreibt die Namen mit.
- **Geprüft:** Jar-Vergleich mit 1.3.0 (nur Sprachdatei und `fabric.mod.json`), Start auf einem echten Fabric-Server.
- **Hochgeladen:** CurseForge 9608844 „Quest Icons 1.3.1 (Minecraft 26.3)“, freigegeben. Branch `release/1.3.1`
  = `1d9e683`, `26.3` nachgezogen.
- **Nicht dabei:** Modrinth, NeoForge und die anderen Minecraft-Versionen stehen weiter auf 1.3.0.

## 17. Farbschemas (Themes), seit 1.3.7 (Wunsch vom 15.12.2026)

**Anlass:** Darkfiend009 fragte auf CurseForge nach dem Import seines FTB-Buchs: „Is there a customization option i may
have missed to change the purple overall theme?“ Kasax007 antwortete „Not yet will add it to the to do list :)“.
Auftrag des Nutzers am 15.12.: „Nehme das noch mit auf“, dann „Also für meinen mod quest icons als feature für
Entwickler“. Seine Wahl auf Nachfrage: Entwickler können den Theme-Knopf der Spieler sperren (Standard: erlaubt),
einzelne Farben exakt festlegen braucht es nicht. Das Theme kam am 16.12. mit 1.3.7 heraus (nur Fabric 26.3,
siehe Abschnitt 18).

**Für Spieler:**
- Knopf **Theme** in der oberen Leiste des Buchs. Das Menü zeigt vor jedem Namen ein Farbkästchen und einen Haken
  bei der aktuellen Wahl.
- **Book default (…)**: das Theme, das das Buch vorgibt (Standard: Purple). **Purple** ist der alte Look.
- Vorlagen **Blue, Cyan, Green, Red, Orange, Pink, Gray**.
- **Custom…** öffnet ein kleines Formular mit einem Farbfeld (z. B. `2E7D32`). Das Buch übernimmt Farbton und Sättigung
  dieser Farbe. Die Helligkeit bleibt die des alten Looks, damit alles lesbar bleibt.
- Die Wahl gilt sofort, auch in den Editor-Fenstern. Sie wird pro Spieler in `config/questsicons/client.json`
  gespeichert: `{"theme": "book" | Vorlage | "custom", "theme_color": "#RRGGBB"}`.
- Grün (erledigt), Gold (Belohnungen, Auswahl) und Rot (Fehler) bleiben in jedem Theme gleich.

**Für Pack-Entwickler (der Kern des Features):**
- Buch-Einstellungen (Edit → **Book**) haben die Felder **Theme**, **Theme colour** und **Theme button**.
- Jeder Spieler, der „Book default“ behält, bekommt dieses Theme. Es liegt in `data.snbt` und kommt so mit dem Pack.
- **Theme button: No** (`allow_player_theme: false`) blendet den Knopf für alle aus. Dann sieht jeder das Theme des
  Packs, auch wer vorher selbst etwas gewählt hatte. Die Wahl des Spielers bleibt in seiner `client.json` und gilt
  wieder, wenn der Entwickler den Knopf erlaubt.
- In `data.snbt` steht es als `theme: "green"`. Bei `custom` kommt `theme_color` dazu: Der Editor schreibt eine Zahl,
  von Hand geht auch `"#2E7D32"`. Groß- und Kleinschreibung des Namens ist egal. Ein unbekannter Name ergibt Purple
  und eine Zeile im Log. Purple selbst wird nicht geschrieben.

**Technik (Branch `26.3` = `b9ad12f`):**
- `quest/ThemePalette`: reine Farbrechnung ohne Minecraft-Klassen, 25 Farben. Purple sind genau die alten Werte.
  Jede Vorlage dreht den Farbton aller Farben um denselben Winkel und behält Helligkeit und Alpha: blue 218°,
  cyan 186°, green 138° (Sättigung × 0,9), red 356°, orange 26°, pink 322°, gray 220° (Sättigung × 0,12).
  „custom“ nimmt Farbton und Sättigung der Farbe. Die Grundfarbe `7E0CC9` ergibt wieder Purple, unbekannte Namen
  ebenfalls.
- `client/gui/Theme`: die Farben als statische Felder. `Theme.update()` vor jedem Frame (QuestBookScreen und
  QiScreen) rechnet nur neu, wenn sich die Wahl geändert hat.
- `client/ClientSettings`: liest und schreibt `client.json`. Eine fehlende oder kaputte Datei lässt die Standardwerte
  (mit einer Zeile im Log).
- **Geprüft:**
  - Unit-Tests `ThemePaletteTest` (11) und `ClientSettingsTest` (3); alle 35 Unit-Tests des Mods laufen grün. Für alle Vorlagen und zehn eigene Farben (auch
    Schwarz, Weiß, Gelb) hat der Text auf Feldern einen WCAG-Kontrast von mindestens 7, Akzent und Kapitelnamen
    mindestens 4,5.
  - Neuer Schritt `theme` im Selbsttest `runSelftest`: Menü, fünf Vorlagen, Custom `00897B`, Buch-Theme Green über das
    Formular, die eigene Wahl des Spielers schlägt das Buch, mit „Theme button: No“ verschwindet der Knopf und das
    Buch-Theme gilt wieder für alle. Danach wieder Purple. Test-Hilfe `FormScreen.buttonPos(label)` klickt den Knopf
    eines Formularfelds (Ja/Nein, Auswahl) über seine Beschriftung.
  - Der Selbsttest braucht im Container einen Bildschirm: `Xvfb :97 …` und `DISPLAY=:97 SDL_VIDEO_FORCE_EGL=1`. Sonst
    bricht er mit „Unable to initialize SDL: No available video device“ ab.
- **Changelog:** `docs/curseforge/changelog-1.3.7+26.3.md`. Release-Commit `46c82f0` (siehe Abschnitt 18).


## 18. Quest Icons 1.3.7 (16.12.2026, nur Fabric 26.3)

- **Inhalt:**
  - Farbschemas mit Sperre für Pack-Entwickler (Abschnitt 17).
  - Loot-Kisten behalten die Beute (Abschnitt 4).
  - Bei zwei erlaubten Items heißt es „X or 1 other item“.
- **Warum schon am 16.12.:** Geplant war die Wochenrunde am 18.12. Nach Dreamcraft V1.6.9 (Kochtisch-Fix) wollte der
  Nutzer alle fertigen Fixes sofort draußen haben, vor allem den Kisten-Fix für die Quest-Belohnungen. Deshalb kam 1.3.7
  zusammen mit Dreamcraft V1.6.10.
- **Hochgeladen:** CurseForge **10350876** „Quest Icons 1.3.7 (Minecraft 26.3)“ (07:52 UTC, freigegeben 08:02 UTC).
  Branch `26.3` = `46c82f0`.
- **Geprüft:**
  - 35/35 Unit-Tests beim Release-Build.
  - Selbsttest 198/198 auf demselben Code (15.12.).
  - Im Dreamcraft-Pack mit der Release-Jar: Loot-Kisten 0 von 12 ohne Beute (1.3.6: 12 von 12)
    (`research/dreamcraft-v1610-2026-12-16/`).

## 19. Quest Icons 1.3.8 bis 1.3.15 (16. bis 23.12.2026, nur Fabric 26.3)

| Version | Datei | Inhalt |
| --- | --- | --- |
| 1.3.8 | Wochenrunde 18.12. | `key_migrations` (Tasten in einem Update verlegen, ohne die Wahl des Spielers anzufassen), `default_servers` (eigener Server in der Mehrspielerliste) |
| 1.3.9 | 10414350 | `pack_fixes`: Korrekturen für andere Mods an einer Stelle, jede hinter einem Schalter, ab Werk aus. Dabei: `axolotl_legacy_variant`, `decocraft_sink_loop`, `betterend_tree_fur`, `farming_market_displays` |
| 1.3.10 | 10435542 | `lang_skip_broken_files`: eine kaputte Sprachdatei eines Mods macht nicht mehr die ganze Sprache kaputt (Koreanisch) |
| 1.3.11 | nur auf dem Server | `ledger_fake_players`: Maschinen anderer Mods legen Ledger nicht mehr lahm |
| 1.3.12 | 10500553 | Quest-Teams: Beitreten führt den Fortschritt zusammen, Verlassen behält eine Kopie, der Besitzer benennt um |
| 1.3.13 | 10501224 | Auswahl beim Beitritt (combine, team, mine, fresh), `ledger_container_close`, `worldgen_read_warnings` |
| 1.3.14 | 10524291 | Rezept- und Bauplan-Bilder im Questtext (`{grid:…}`), `vein_miner_key`, `missing_names`, `rftools_claims` |
| 1.3.15 | 10547532 | `chunk_refresh_kick` (Rauswurf beim Respawn neben einem Plattenspieler), `techreborn_recipe_lookup` (Tech-Reborn-Maschinen suchen nicht mehr in jedem Tick alle Rezepte ab), `quarryplus_energy_overflow` (Absturz vom 22.12., siehe 01), `flight_cut_off` (Flug in den RFTools-Feldern), `other_addresses` für `default_servers` (derselbe Server steht nicht zweimal in der Liste) |

- Die Regel dahinter: Korrekturen für andere Mods kommen in Quest Icons statt in geänderte Jars, weil ein CurseForge-Pack keine
  fremden Jars enthalten darf.

## 20. Quest Icons 1.3.16 (24.12.2026, nur Fabric 26.3)

Sechzehn weitere Pack-Korrekturen, eine für Storage Drawers und fünfzehn für die Fabric-Ports von Mystical Agriculture und deren Bibliothek
Cucumber. Jede steht hinter einem Schalter in `pack_options.json` und greift nur, wenn ihr Mod da ist.

| Schalter | Was er behebt | Nötig auf |
| --- | --- | --- |
| `drawer_balance_loop` | Das Balanced Fill Upgrade konnte in manchen Lagern den Server aufhalten und in seltenen Fällen Items verlieren | Server |
| `cucumber_energy_insert` | Volle Maschinen antworten Kabeln nicht mehr mit einer negativen Menge | Server |
| `cucumber_slot_saved` | Per Umschalt-Klick eingelegte Items werden mit der Welt gespeichert | Server |
| `cucumber_tool_order` | Die Flächenwerkzeuge von Tech Reborn verlieren den mittleren Block nicht mehr | beiden |
| `cucumber_sync_rate` | Laufende Maschinen schicken ihre Daten zweimal statt zwanzigmal pro Sekunde | Server |
| `cucumber_big_slots` | Ein Klick nimmt höchstens einen Stapel aus Fächern mit bis zu 512 Items; Komparator und Rohre sehen die richtige Füllung | beiden |
| `cucumber_take_out` | Ein normaler Klick holt Items auch aus den Eingangs- und Brennstoff-Fächern der Maschinen | beiden |
| `cucumber_unknown_items` | Fehlt ein Mod, verschwindet nur sein Item aus einer Maschine, nicht der ganze Inhalt | Server |
| `mystical_altars` | Beide Altäre richten sich nur nach dem, was gerade auf den Podesten liegt | Server |
| `mystical_duplicates` | Verzauberer, Werkbank, Ernter und Erfahrungskapseln geben genau das zurück, was drin war | Server |
| `mystical_claims` | Ernter und zwei Augmente halten sich an fremde Claims | beiden |
| `mystical_enchanter` | Richtige Verträglichkeit und richtiger Preis der Verzauberungen | Server |
| `mystical_augments` | Bonus eines Rüstungs-Augments endet mit der Rüstung; die Ethereal Wings behalten ihren Flug | beiden |
| `mystical_soul_jars` | Mit 32 oder mehr Soul Jars im Inventar werden wieder Seelen gesammelt | Server |
| `mystical_fuel` | Der leere Eimer bleibt nach dem Verbrennen von Lava übrig | Server |
| `mystical_overlay` | Lesbare und richtige Zahlen am Awakening Altar; die Geister-Podeste sieht man auch mit Shadern | Client |

- **Geprüft:** 125 Unit-Tests. Zur Schublade ein unabhängiger Prüfer mit 4.800 zufälligen Lagern und 116.089 Ausgleichsrechnungen: keine
  Summe verändert, keine Schublade überfüllt. Zu Mystical Agriculture 19 eigene Spieltests, dazu 23 Läufe des ersten und zwölf des
  zweiten Prüfers, jede Korrektur mit ausgeschaltetem Schalter als Gegenprobe.
- **Code-Prüfung vor dem Hochladen:** Ein weiterer Prüfer hat den Code gelesen und acht Stellen gefunden, vor allem in `mystical_claims`
  und `cucumber_unknown_items`. Alle sind behoben und im Spiel belegt: neue Fassung 49 von 49 Prüfungen, alte Fassung 10 von 20.
- **Merksatz daraus:** Ob ein Spieler etwas darf, fragt `mystical_claims` direkt bei Open Parties and Claims an (`OpenClaims`), nicht über
  Fabrics Ereignis „Block wird abgebaut“. Das hören auch andere Mods, und die halten die Frage für einen echten Abbau.
- **Ghost-Podeste mit Shadern:** Iris überspringt Zeichenarten, die es nicht kennt (Zeile „Skipping TRANSLUCENT draw“ im Log). Mit einem
  Shader zeichnet Quest Icons die Geister deshalb mit einer Zeichenart von Minecraft, dafür in halber Größe.
- **Hochgeladen:** CurseForge **10574086** „Quest Icons 1.3.16 (Minecraft 26.3)“. Branch `release/1.3.16`, `26.3` nachgezogen.
- **Nicht dabei** (Kandidaten): der Speicherbedarf von Tom's Storage, die Rechenzeit der Tech-Reborn-Kabel, lose Stücke in
  Verdichter-Schubladen, übrig gebliebene Boni beim direkten Tausch zweier Rucksäcke.

## 21. Quest Icons 1.3.17 (24.12.2026, nur Fabric 26.3)

- **Eine neue Pack-Korrektur, Schalter `nameless_trinkets_server`, nur auf dem Server nötig:** Eine Klasse von Nameless Trinkets nennt einen Typ, den
  es nur im Client gibt. Ein reiner Server konnte sie deshalb nicht laden und hielt an. Quest Icons ersetzt dort die eine Methode, die ein
  Server nie braucht. Einzelspieler war nie betroffen.
- **Geprüft:** 126 Unit-Tests. Der Testserver blieb mit 1.3.16 genauso stehen wie der echte, mit 1.3.17 bestand er 9 von 9 Prüfungen. Seit dem
  24.12., 16:48 UTC, läuft die Fassung auf dem Community-Server.
- **Verträglich in beide Richtungen:** Spieler mit 1.3.16 können auf einen Server mit 1.3.17 und umgekehrt.
- **Hochgeladen:** CurseForge **10584833** „Quest Icons 1.3.17 (Minecraft 26.3)“. Branch `release/1.3.17`, `26.3` nachgezogen.

## 22. Quest Icons 1.3.18 (30.12.2026, nur Fabric 26.3, hochgeladen: 10725663)

- **Eine neue Pack-Korrektur, Schalter `techreborn_tank_saved`, nur auf dem Server nötig:** Ein Tank von Tech Reborn meldete seinen neuen Füllstand nicht zum
  Speichern an, wenn ein Rohr oder ein Tesserakt ihn änderte. Angekommene Flüssigkeit konnte nach einem Neustart fehlen. Quest Icons ergänzt die Meldung,
  für die Tanks und für alle Maschinen von Tech Reborn, die einen Tank haben.
- **Geprüft:** 127 Unit-Tests. In einer Kopie der Basis fehlten ohne die Korrektur nach einem Neustart 82 Eimer Lava. Mit ihr standen Weltdatei und Spiel sofort auf
  demselben Stand, und nach dem Neustart war er unverändert (8 von 8 Prüfungen). Sie greift im Tank und in allen sieben Blockarten von Tech Reborn, die einen
  haben.
- **Verträglich in beide Richtungen** mit 1.3.17: Es ändert sich nur, was der Server speichert.
- **Pack-Korrektur `mcjtylib_item_views` (28.12.2026):** RFTools geht mit weniger Arbeit durch ein Inventar und antwortet schneller. Gemessen an einem sehr großen
  Lager: 12 statt 74.570 Millisekunden. Nur auf dem Server nötig.
- **Rezept für die unendliche Schubladen-Erweiterung (27.12.2026):** Schalter `infinite_drawer_upgrade` unter `pack_recipes` in `pack_options.json`, Standard aus, im Pack
  an. Netherstern in der Mitte, Endertruhen an den vier Seiten, Storage Upgrades (VII) in den Ecken. Dazu im Pack die Quest „A Drawer Without a Bottom“.
- **Diagonales Glas (29.12.2026), Schalter `diagonal_panes`, nur beim Spieler nötig, nur mit Diagonal Windows:** Verbundene Scheiben (Connected Glass mit Fusion) zeigten in
  diagonalen Wänden um jeden Block einen Rahmen, und die geraden Scheiben daneben verloren ihre Verbindung.
  - **Ursachen:** Diagonal Windows dreht nur fertig gebackene Modellteile und sagt ihnen nicht, wo sie stehen. Fusion erkennt Nachbarn an der Blockkennung, die diagonale
    Scheibe ist aber ein eigener Block (`diagonalwindows:<namespace>/<pfad>`). Fusions Regel für verdeckte Kanten gilt nur für die normalen Scheiben und kennt nur gerade Seiten.
  - **Lösung:** Jedes gedrehte Teil bekommt seine Umgebung so gezeigt, als wäre die Wand gerade (`PaneModels`, `DiagonalPanes`); normale Scheiben neben einer diagonalen sehen dort eine
    normale. Das geschieht außerhalb der Hülle von Fusion (`ModelManager.createBlockStateToModelDispatch`), damit auch deren Regeln greifen. Enden und Kanten zwischen zwei Scheiben fallen
    weg. Die Seiten von Pfosten und Armen bilden genau einen geschlossenen Umriss (`reachPost`, `trimPost`), sonst hat gefärbtes Glas an Knicken und Kreuzungen helle oder dunkle Streifen.
    Gekürzt wird nur die Seite, die eine Scheibe ohne Arm zeigt (`isSideWithoutArm`); Pfosten von Gittern und Geländern bleiben ganz, man sieht sie zwischen den Stäben.
  - **Geprüft:** Unit-Tests für Drehung, Nachbarn, Kanten und Enden, dazu der geschlossene Umriss für alle Arten von Knicken und Kreuzungen; ein Prüflauf mit den Formen aller 114 Glasscheiben und 70 Gitter, Geländer und Rahmen des Packs; im Spiel Erker, Kreuz, Raute, Achteck, gemischte Wände und Stufen aus sechs Arten von Scheiben, je ohne und mit der Korrektur, dann im
    ganzen Pack ohne und mit Shadern.
- **Branch `release/1.3.18`** = `26.3`. Die Schalter stehen im Pack in `pack_options.json`; ältere Fassungen überlesen sie.

## 23. Geschenke an bestimmten Tagen (`presents`, seit 1.3.15)

Ein Pack kann an festen Tagen im Jahr allen Spielern etwas schenken, im Einzelspieler und auf Servern. Ohne den Eintrag passiert nichts. Dreamcraft nutzt es seit V1.9.1 für
Weihnachten.

| Feld in `pack_options.json` → `presents` | Bedeutung |
| --- | --- |
| `id` | Name des Geschenks; jeder bekommt es einmal pro Welt und Jahr |
| `from`, `to` | erster und letzter Tag (`MM-TT`), nach der Uhr des Rechners oder Servers; `to` darf fehlen, der Jahreswechsel darf dazwischen liegen |
| `extra_hours_on_servers` | so viele Stunden gibt ein Server es länger aus, für Spieler in anderen Zeitzonen |
| `title`, `subtitle`, `message` | Texte auf dem Bildschirm und im Chat, alle freiwillig |
| `wrapping` | Item mit Inventar, in dem alles liegt (zum Beispiel eine Kiste); ohne `wrapping` kommen die Dinge einzeln |
| `contents` | bis zu 27 Items mit Menge und Komponenten |
| `tune` | Glockenspiel: Noten 0 bis 24 wie beim Notenblock, `.` lässt die letzte klingen, ein Schritt sind 3 Ticks |
| `snow` | Schneeflocken um den Spieler |

- Das Geschenk kommt ein paar Sekunden nach dem Beitreten oder wenn der Tag beginnt. Ist das Inventar voll, liegt es vor den Füßen, gehört nur diesem Spieler und
  verschwindet nicht nach fünf Minuten. Im Kreativmodus wartet es auf ein freies Feld.
- **Testen:** `/quests present <id> <Spieler>` gibt es sofort (nur für Admins). Ein falscher Eintrag wird übersprungen und steht im Log.
- **Code:** `server/Presents.java`, `progress/PresentData.java`; neun Unit-Tests in `PresentsTest`.

## 24. Quest Icons 1.3.19 (02.01.2027, nur Fabric 26.3, hochgeladen: 10839575)

Sechs Pack-Korrekturen (Schalter unter `pack_fixes` in `pack_options.json`, Standard aus, in Dreamcraft an) und eine eigene Korrektur. Jede ist im Spiel oder auf einem Server mit dem
ganzen Pack nachgewiesen, mit der alten und der neuen Fassung.

| Schalter | Nötig | Was war | Was jetzt gilt |
| --- | --- | --- | --- |
| `cow_jar_claims` | Server, Einzelspieler | Auf geschütztem Land (Open Parties and Claims) ging die Kuh nicht ins Milchglas von Cooking for Blockheads: Der Schutz nahm das Ereignis weg, auf das der Mod wartet | Der Amboss über einem Milchglas darf die Kuh treffen; der Schutz bleibt sonst unverändert |
| `rftools_information_screen` | Spieler | Beim Abbauen oder Wegtragen eines Information Screen konnte das Spiel beim Zeichnen schließen | Der eine Moment, in dem der Block schon weg ist, wird übersprungen |
| `nameless_trinkets_wolf` | Server, Einzelspieler | Der Wolf des Trinkets „Eclipse Ashes“ konnte beim Verschwinden einen Spieler aus der Welt werfen | Er verschwindet immer sauber |
| `ironfurnaces_energy` | Server, Einzelspieler | Strom aus Iron Furnaces kam nur bei eigenen Blöcken des Mods an (GitHub #123) | Öfen und Wireless Energy Heater bieten die Energie von Team Reborn an (`EnergyStorage.SIDED`), 1 RF = 1 E; Seiten auf „output“ speisen das Gerät daneben |
| `walkers_flight_log` | Server | Jeder Beitritt und jede Maschine, die wie ein Spieler arbeitet, schrieb 40 Zeilen Fehler (Walkers zusammen mit PlayerAbilityLib) | Die Abfrage wartet, bis der Spieler fertig gebaut ist |
| `villager_gifts` | beide Seiten | More Villagers machte die Liste der Dorfbewohner-Geschenke unveränderlich. Mods, die danach etwas eintragen (Kaleidoscope Cookery), konnten den Start abbrechen, je nach Reihenfolge | Die Liste bleibt offen |

- **Dream Star Pedestal:** Regen und Schnee bleiben an ihm hängen. Seit 26.3 fragt das Spiel dafür ein Block-Tag ab (`blocks_motion_no_leaves`), in das Mods ihre Blöcke selbst eintragen müssen.
- **Zur Startreihenfolge:** Im normalen Spiel ordnet der Fabric Loader die Mods nach Namen, dann ging es zufällig gut. Nur Testumgebungen mischen sie. Nachgestellt auf einem Server mit
  `-Dfabric.debug.loadLate=friendsandfoes`: ohne Schalter Abbruch, mit Schalter Start.
- **Branch `release/1.3.19`** = `26.3`. 154 Unit-Tests.
