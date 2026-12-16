# Dreamcraft 26.3 – TikTok v3 („The Dream“): Plan

Stand: 16.12.2026, Phase 1 (Vorproduktion). Noch nichts gefilmt außer Testbildern. Phase 2 (Drehen, Sprecher,
Schnitt) beginnt erst nach Freigabe.

**Auftrag:** Neuer Trailer für das Modpack Dreamcraft (CurseForge 545167, Minecraft 26.3, Fabric, V1.6.10), etwa
2–3 Minuten, hochkant 1080×1920, 30 fps, Englisch, mit Shadern und hoher Sichtweite. Er soll zeigen, worauf wir am
stolzesten sind und was in Dreamcraft am bekanntesten und coolsten ist, so dass Zuschauer denken: „Wow, das geht
hier – das will ich machen, das will ich entdecken.“ Also ein echter Modpack-Showcase, keine Feature-Liste.

## 1. Was v3 besser macht als v2

| v2 (44 s, 2.11.) | v3 |
| --- | --- |
| Feature-Liste, ein Shot pro Mod | Eine Geschichte: einschlafen, im Traum aufwachen, Kapitel für Kapitel bis zum Dream Star |
| Spieler klein von hinten, oft auf Barrier-Blöcken in der Luft | Freie Kamera (Drohne, Begleitfahrt, Orbit); der Spieler steht oder läuft echt im Gelände |
| Sichtweite 12, viel Nebel | Sichtweite 24 für die großen Landschaften, 16 sonst, 10–12 nur wo Nebel ohnehin dazugehört (Nether, Unterwasser, Höhle, Innenraum) |
| Gestellte Kreativ-Sets (Küche, Technik) | Echte Orte aus dem Weltgenerator (Dorf, Burg, Höhle, Nether-Dschungel, End-Inseln, Leuchtturm), Sets nur innen |
| Unechte Feuerbälle (summon) | Echte Zauber der Klassen (Spell Engine), echte Bossangriffe |
| Kopf-Kopien auf dem Kopf (Easter Egg von Subtle Effects) | Easter Egg aus (`enableEasterEggs = false`), Bild für Bild geprüft |
| Wackelnde Blätter und Wellen (Shader-Uhr lief in Echtzeit) | Shader-Uhr läuft 1/30 s pro Bild (neuer `IrisClockMixin`) |
| Welt lief während des Bildauslesens weiter (Clips zu schnell) | Welt steht beim Auslesen still (`HoldWorldMixin`) |
| Wechselnde Skins je Lauf | Immer derselbe Spieler („Dreamer“, Standard-Skin Alex) |
| Fortschritt unsichtbar | Kapitel-Etikett mit den echten Kapitelnamen aus dem Questbuch und ein Fortschrittsbalken EARLY → MID → LATE → END |

## 2. Highlights (gewählt nach Bekanntheit, Wow im Bild und Fortschritt)

Bekanntheit: Modrinth-Downloads vom 16.12.2026 (öffentliche API). CurseForge-Zahlen ließen sich ohne API-Schlüssel
nicht abrufen; bei Mods, die vor allem auf CurseForge laufen (Mutant Monsters, Tech Reborn), ist die echte Reichweite
viel größer als die Modrinth-Zahl. Wow: Wirkung im Hochkant-Bild in 2–3 Sekunden. Fortschritt: welche Stufe der Shot
erzählt.

| Rang | Highlight | Mods | Bekanntheit | Wow im Bild | Fortschritt | Warum es beeindruckt |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | **Das Endlose Meer** mit eigenem Floß, Haien, Leuchtturm, versunkener Stadt und dem **Leviathan** | Beach Craft (eigene Mod) | eigene Mod, nur hier im Pack | sehr hoch (Floß im Sonnenuntergang, Taucher in Ruinen, Riesenboss) | spät (Kapitel 6, das größte Kapitel des Questbuchs) | **einzigartig + spektakulär.** Das Alleinstellungsmerkmal von Dreamcraft und das, worauf der Autor am stolzesten ist. Liefert den stärksten Hook (Leviathan) |
| 2 | **Die Geschichte bis zum Dream Star**: 372 Quests in 16 Kapiteln, Finale mit dem schwebenden Stern auf dem Sockel | Quest Icons (eigene Mod) | eigene Mod | mittel bis hoch (Questkarte, schwebender, funkelnder Stern als Schlussbild) | ist der Fortschritt: Prolog → Epilog | **einzigartig.** Macht aus 251 Mods ein Abenteuer mit Ziel. Gibt dem Trailer seinen roten Faden und das Ende |
| 3 | **Neue Welten mit Shadern**: 157 neue Biome, Gebirge, Bryce Canyon, Himmelsinseln | Terralith 25,8 M, Tectonic 18,4 M, Complementary 76,2 M | sehr hoch | sehr hoch (Drohnenflug bei Sichtweite 24 im Sonnenaufgang) | früh, die Bühne für alles | **bekannt + spektakulär.** Das, was Leute zuerst sehen wollen: „So sieht Minecraft hier aus.“ Bester Einstieg nach dem Hook |
| 4 | **Magie-Klassen**: Zauberer, Paladin, Bogenschütze, Schurke | Wizards 5,8 M, Paladins 3,7 M, Archers 3,5 M, Rogues 2,7 M, Better Combat 18,0 M, Spell Engine 6,6 M | hoch | sehr hoch (echte Zauber, Feuer, Frost, Heiliges Licht) | Mitte (Kapitel 4) bis Endgame (Netherite-Stäbe) | **bekannt + spektakulär.** „Ich will Feuerbälle werfen“ – der stärkste Wunsch-Moment für junge Zuschauer |
| 5 | **Mutierte Monster** | Mutant Monsters 5,4 M (viel mehr auf CurseForge), Friends & Foes 12,6 M | hoch | sehr hoch (riesiger Mutant Zombie, der brüllt und zuschlägt) | Mitte | **bekannt + spektakulär.** Der Gegner, gegen den die Magie etwas wert ist. Zweitbester Hook nach dem Leviathan |
| 6 | **Burgen, Dörfer, Tavernen, Türme** | Towns and Towers 19,4 M, Dungeons and Taverns 22,8 M, Repurposed Structures 15,4 M, ATi Structures, Moog's Structures | sehr hoch | hoch (Burg aus der Luft, belebte Dorfstraße) | früh bis Mitte | **bekannt.** Beweist „hier gibt es überall etwas zu entdecken“ |
| 7 | **Neues End und neuer Nether**, Drache, Elytra-Flug | BetterEnd 16,3 M, BetterNether 14,0 M | hoch | sehr hoch (leuchtende End-Inseln, Elytra-Flug, Nether-Dschungel) | spät und Endgame | **bekannt + spektakulär.** Der klassische Minecraft-Höhepunkt, aber neu. Elytra-Flug ist das Bild für „du hast es geschafft“ |
| 8 | **Zehn seltene Haustiere** (Drachen, Pinguin, Ember Pup, Void Kitten …) | Tamacraft (eigene Mod) | eigene Mod | hoch (niedlich, gut für Kinder) | quer durch: Ember Pup im Nether, Void Kitten im End | **einzigartig.** Zeigt Fortschritt nebenbei: jedes Haustier wohnt in einer anderen Welt |
| 9 | **Maschinen und Steinbrüche**: Strom, Erzverdopplung, Quarry | Tech Reborn (Klassiker, vor allem CurseForge), Quarry Reborn, Additional Enchanted Miner | mittel | mittel bis hoch (Quarry mit Rahmen und Bohrkopf über einer Grube) | Mitte (Kapitel 3) | **bekannt (Klassiker).** Der „Automatisierung“-Wunsch: „die Maschine gräbt für mich“ |
| 10 | **Gleiten, Bäume fällen, Rucksack, Wegsteine** | Hang Glider 1,4 M, FallingTree 13,6 M, Traveler's Backpack 22,6 M, Waystones 29,3 M | hoch | mittel bis hoch (Hängegleiter über dem Canyon, ganzer Baum fällt mit einem Schlag) | früh | **bekannt + „das geht hier?“.** Die ersten „das geht hier?“-Momente der ersten Minuten |
| 11 | **Kochen und Farmen** | Farmer's Delight Refabricated 17,6 M, Cooking for Blockheads, Delight-Addons | hoch | mittel (dampfender Kochtopf, Festessen) | früh (Kapitel 1) | **bekannt.** Die gemütliche Seite, die viele Spieler suchen |

**Highlight-Quests** (echte Questnamen aus dem Questbuch, die der Trailer ins Bild bringt):

| Kapitel | Quest | Shot |
| --- | --- | --- |
| Prologue: A Strange Dream | „Punch a Tree“, „Pack Your Bags“, „The Dream Calls“ | tree_fall, questbook |
| Explorer's Atlas | „Hang Glider“, „Bryce Canyon“, „Above the Clouds“, „Castles and Keeps“ (und „Islands in the Sky“, falls der Scout einen Himmelsturm von Moog's Soaring Structures findet: dann statt biome_sky) | glide, biome_bryce, wake_vista, castle_reveal |
| 1. The Settler | „A Feast for Friends“, „Waystones“, „Home Sweet Home“ | kitchen, village_walk |
| 2. Into the Deep | „Diamonds!“ | cave_diamonds |
| 3. Sparks of Industry | „Let There Be Power“, „Let the Machines Dig“, „Quarry Reborn“ | tech_workshop, quarry |
| 4. Paths of Power | „Path of the Wizard / Paladin / Archer / Rogue“ | class_* |
| Creatures & Companions | „Mutant Zombie“, „The Whole Mutant Family“ | mutant |
| 5. Through the Fire | „Into the Nether“, „A Friend in the Flames“ (Ember Pup) | nether_portal, ember_pup |
| 6. The Endless Sea | „Beyond the Horizon“, „Bruce“, „Keeper of the Light“, „The Drowned City“, „The Leviathan“ | raft_sail, sharks, lighthouse, dive_city, leviathan |
| 7. The End of the Dream | „The Last Nightmare“ (Drache), „The Outer Islands“, „Wings“ | dragon, end_islands, elytra |
| Epilogue: Lucid Dreamer | „The Dream Star“, „A Place of Honour“ | dream_star |
| Tamacraft | „Pets in Hiding“, „Gotta Pet 'Em All“ | pets_meadow, ember_pup |

Nicht im Trailer (bewusst): Speicher, Sortieren, Minimap, Leistungs-Mods. Sie sind bekannt (Xaero's Minimap 125 M),
aber im Bild langweilig; sie stehen auf der CurseForge-Seite.

## 3. Konzept und Aufbau

**Idee:** „You fall asleep in Minecraft … and wake up in a dream.“ Der Zuschauer begleitet einen Spieler (den
„Dreamer“) vom Aufwachen bis zum Dream Star. Jede Stufe ist ein echtes Kapitel des Questbuchs. Der Sprecher erzählt
in ganzen Sätzen, was man hier **tun kann** („you build your own raft“, „you pick your path“), nie „ich habe gemacht“.

**Hook (0,0–0,5 s):** Bild 0 zeigt schon Bewegung: der Leviathan steigt brüllend vor dem Spieler aus dem Wasser.
Untertitel ab Bild 6. Danach drei weitere Blitzbilder aus dem späteren Spiel (Feuerzauber gegen Mutant, Gleiter
über dem Canyon, Elytra über dem End), dann Titel „DREAMCRAFT – 251 MODS. ONE DREAM.“ Erst dann beginnt die
Geschichte von vorn. Ersatz-Hook, falls der Leviathan-Shot nicht gelingt: Mutant Zombie mit Feuerzauber.

**Fortschrittsanzeige:** Oben (unter der TikTok-Kopfzeile, y ≈ 230) ein schmaler Balken mit vier Abschnitten EARLY ·
MID · LATE · END und einem Stern, der wandert. Darunter beim Kapitelwechsel 1,5 s lang das Kapitel-Etikett mit dem
echten Namen aus dem Questbuch („PROLOGUE: A STRANGE DREAM“, „2. INTO THE DEEP“ …). Untertitel wie gewohnt bei
y ≈ 1400, Akzentwörter gold.

Mock-up mit zwei Bildern aus v2: [`overlay_mockup.jpg`](overlay_mockup.jpg), links der Hook-Titel, rechts
Fortschrittsbalken, Kapitel-Etikett und Untertitel (gebaut mit `tools/mockup.py`, Untertitel-Stil aus
`dreamcraft/tiktok/tools/cut.py`).

**Zeitplan (Ziel etwa 2:05–2:15; die genauen Schnittzeiten ergeben sich aus der Sprachaufnahme):**

| Zeit | Teil | Stufe / Kapitel-Etikett | Inhalt |
| --- | --- | --- | --- |
| 0:00–0:08 | Hook | – | Leviathan, Feuerzauber gegen Mutant, Gleiter, Elytra; Titel |
| 0:08–0:18 | Welt | EARLY | Sonnenaufgang über dem Gebirge, Bryce Canyon, Himmelsinseln, Gleitflug ins Tal |
| 0:18–0:31 | Anfang | PROLOGUE: A STRANGE DREAM | Baum fällt mit einem Schlag, Questbuch |
| 0:31–0:45 | Siedeln | 1. THE SETTLER | Dorfstraße, Taverne, Küche, Feld, Haustiere |
| 0:45–0:56 | Tiefe und Technik | MID · 2. INTO THE DEEP · 3. SPARKS OF INDUSTRY | Höhle mit Diamanten, Maschinenhalle, Quarry |
| 0:56–1:10 | Klassen und Monster | 4. PATHS OF POWER | vier Klassen in je 1,5–2 s, Mutant Zombie, Burg aus der Luft |
| 1:10–1:17 | Nether | LATE · 5. THROUGH THE FIRE | Portal, Nether-Dschungel, Ember Pup |
| 1:17–1:37 | Endloses Meer | 6. THE ENDLESS SEA | Floß mit Segel im Sonnenuntergang, Haie, Leuchtturm, Tauchgang zur versunkenen Stadt, Leviathan |
| 1:37–1:48 | End | END · 7. THE END OF THE DREAM | End-Inseln, Drache, Elytra-Flug |
| 1:48–1:55 | Finale | EPILOGUE: LUCID DREAMER | Dream Star schwebt auf seinem Sockel |
| 1:55–2:06 | CTA | – | Spieler mit Haustieren auf der Klippe im Sonnenuntergang, Endkarte |

Rund 39 Schnitte in gut zwei Minuten, im Mittel 3,2 s pro Clip. Länger stehen nur die drei Höhepunkte Leviathan,
Dream Star und Schlussbild (je 7 s, im Schnitt aus zwei Kamerafahrten).

## 4. Sprechertext (Englisch, Kokoro `am_michael`, speed 0.95, im Builder ×1,06)

Ein Absatz = eine Einheit für Stimme und Schnitt. `*Wort*` = goldenes Akzentwort im Untertitel. Zahlen
ausgeschrieben. Aussprache wie bisher: „Dreamcraft“ → „Dream craft“, „CurseForge“ → „Curse Forge“. 280 Wörter,
bei ~2,6 Wörtern pro Sekunde etwa 108 s Sprache, mit Titel, Musikmomenten und Endkarte etwa 2:05–2:15.

| Nr. | Text | Shots |
| --- | --- | --- |
| P01 Hook | You fall asleep in Minecraft, and you wake up in a *dream* with *two hundred and fifty one* mods. | leviathan (Roar), class_wizard × mutant, glide, elytra; Titel |
| P02 Welt | This is *Dreamcraft*. *One hundred and fifty seven* new biomes are out there, and every one of them is waiting for you. | wake_vista, biome_bryce, biome_sky, glide |
| P03 Prolog | It starts small. You chop a single log, and the *whole tree* comes down. Then you open the quest book: *three hundred and seventy two* quests in *sixteen* chapters show you the way. | tree_fall, questbook |
| P04 Siedler | You find villages and taverns, build a home, grow your crops and cook *real meals*. And if you are lucky, a rare pet starts to follow you. *Ten* of them are hiding in the dream. | village_walk, tavern, kitchen, farm, pets_meadow |
| P05 Tiefe | Then you dig deeper. You find *diamonds*, you build machines that make *power* and double your ores, and a *quarry* digs the mine for you. | cave_diamonds, tech_workshop, quarry |
| P06 Klassen | Now pick your path: *wizard*, *paladin*, *archer* or *rogue*. Every class fights in its own way, and you will need every trick, because some monsters here have *mutated*. | class_wizard, class_paladin, class_archer, class_rogue, mutant, castle_reveal |
| P07 Nether | Step through the fire into a brand new *Nether*, full of jungles, cities and treasure. | nether_portal, nether_jungle, ember_pup |
| P08 Meer | And then there is the *endless sea*: a whole ocean dimension where you build your *own raft*, sail past sharks and lonely lighthouses, and dive down to cities beneath the waves. But deep down, something *huge* is waking up. | raft_sail, sharks, lighthouse, dive_city, leviathan |
| P09 End | At the end of the dream waits a new *End*, with a *dragon* to beat and *wings* to fly over everything you have conquered. | end_islands, dragon, elytra |
| P10 Stern | Bring back the rarest treasures of every chapter, and the *Dream Star* is yours. | dream_star |
| P11 CTA | Play alone or with your friends, because the *server pack* is included. Two shader packs come with it too, just switch them on. *Dreamcraft*, free on *CurseForge*. | outro, Endkarte |

Alle Zahlen stammen aus der freigegebenen Liste (251 Mods, 157 Biome, 372 Quests, 16 Kapitel, zehn Haustiere, zwei
Shader-Pakete). Nicht gesagt wird, wie viele Schätze der Dream Star braucht (steht nicht in der Liste). Den Namen
„Leviathan“ zeigt nur der Untertitel-Einblender, der Sprecher sagt „something huge“.

Einblendungen (PIL, Schrift wie v2): Titel „251 MODS. ONE DREAM.“; Kapitel-Etiketten; kleiner Hinweis unten links
in P02: „Filmed with Complementary Reimagined – included, off by default“; Leviathan-Einblender „THE LEVIATHAN“;
Endkarte „FREE ON CURSEFORGE“ wie v2 mit vier neuen Kacheln (wake_vista, raft_sail, class_wizard, dream_star).

## 5. Shotliste

### 5.1 Shotfolge vom Hook bis zum Finale (ein Shot pro Highlight)

Rang = Platz in der Highlight-Tabelle (Abschnitt 2). „Brücke“ = verbindender Shot ohne eigenes Highlight.

| Nr. | Zeit | Shot | Highlight (Rang) | Quest / Stufe | Was man sieht (der Wow-Moment) |
| --- | --- | --- | --- | --- | --- |
| 1 | 0:00 | leviathan (Hook) | Endloses Meer: der Leviathan (1) | „The Leviathan“, 6. The Endless Sea – Vorgriff aufs Spätspiel | Riesiges Seeungeheuer steigt brüllend vor dem Spieler auf |
| 2 | 0:02 | mutant × class_wizard (Hook) | Magie-Klassen (4) + Mutanten (5) | „Path of the Wizard“, „Mutant Zombie“ – Vorgriff auf die Mitte | Feuerzauber trifft einen riesigen Mutant Zombie |
| 3 | 0:03 | glide (Hook) | Hängegleiter (10) über neuen Welten (3) | „Hang Glider“, Explorer's Atlas – Vorgriff | Sprung von der Klippe, Gleitflug über ein Tal |
| 4 | 0:05 | elytra (Hook) + Titel | End und Elytra (7) | „Wings“, 7. The End of the Dream – Vorgriff aufs Endgame | Flug über leuchtende End-Inseln; „251 MODS. ONE DREAM.“ |
| 5 | 0:08 | wake_vista | Neue Welten mit Shadern (3) | „Above the Clouds“ (auf einem Berg stehen), Explorer's Atlas – EARLY | Sonnenaufgang, Kamera steigt über der Schulter auf, Tal mit Sichtweite 24 |
| 6 | 0:11 | biome_bryce | 157 neue Biome (3) | „Bryce Canyon“, Explorer's Atlas – EARLY | Roter Canyon im Nachmittagslicht, Kamera kreist |
| 7 | 0:14 | biome_sky | 157 neue Biome (3) | Explorer's Atlas – EARLY (oder „Islands in the Sky“, falls der Scout einen Himmelsturm findet) | Schwebende Inseln, Kamera gleitet an der Kante entlang, Blick in die Tiefe |
| 8 | 0:16 | glide | Hängegleiter (10) | „Hang Glider“, Explorer's Atlas – EARLY | Absprung von der Klippe, Gleitflug ins Tal („every one of them is waiting for you“) |
| 9 | 0:18 | tree_fall | FallingTree (10) | „Punch a Tree“, Prologue – EARLY | Ein Schlag, der ganze Baum fällt, Blätter rieseln |
| 10 | 0:23 | questbook | Geschichte bis zum Dream Star (2) | „A Strange Dream“, Prologue – EARLY | Spieler öffnet das Questbuch, dann die Kapitelkarte als schwebendes Feld über ihm |
| 11 | 0:31 | village_walk | Dörfer (6) | „Home Sweet Home“, 1. The Settler – EARLY | Spieler läuft durch eine belebte Dorfstraße auf die Kamera zu |
| 12 | 0:34 | tavern | Tavernen (6) | „The Tavern“, Explorer's Atlas – EARLY | Taverne am Abend, Laternen, Drohne von oben |
| 13 | 0:36 | kitchen | Kochen (11) | „A Feast for Friends“, 1. The Settler – EARLY | Dampfender Kochtopf, Festessen auf dem Tisch |
| 14 | 0:38 | farm (Brücke) | Farmen (11) | „Till the Soil“, 1. The Settler – EARLY | Ernte per Rechtsklick |
| 15 | 0:40 | pets_meadow | Seltene Haustiere (8) | „Pets in Hiding“, Tamacraft – EARLY | Kleiner Drache, Pinguin und Steingolem um den Spieler |
| 16 | 0:45 | cave_diamonds | Tiefe (Kapitel 2, Brücke zu Technik) | „Diamonds!“, 2. Into the Deep – MID | Fackellicht in einer Riesenhöhle, Diamanten |
| 17 | 0:48 | tech_workshop | Maschinen (9) | „Let There Be Power“, „Ore Doubling“, 3. Sparks of Industry – MID | Halle voller laufender Maschinen |
| 18 | 0:52 | quarry | Quarry (9) | „Let the Machines Dig“, 3. Sparks of Industry – MID | Bohrkopf fährt über eine riesige Grube |
| 19 | 0:56 | class_wizard / _paladin / _archer / _rogue | Magie-Klassen (4) | „Path of the Wizard / Paladin / Archer / Rogue“, 4. Paths of Power – MID | Vier echte Zauber in sieben Sekunden, ein Schnitt pro Klassenname |
| 20 | 1:03 | mutant | Mutierte Monster (5) | „Mutant Zombie“, Creatures & Companions – MID | Mutant brüllt und schlägt auf den Boden |
| 21 | 1:07 | castle_reveal | Burgen (6) | „Castles and Keeps“, Explorer's Atlas – MID | Drohne fliegt vom Spieler übers Tal zur Burg (Musikmoment) |
| 22 | 1:10 | nether_portal (Brücke) | Neuer Nether (7) | „Into the Nether“, 5. Through the Fire – LATE | Spieler tritt ins Portal |
| 23 | 1:12 | nether_jungle | Neuer Nether (7) | „Into the Nether“, 5. Through the Fire – LATE | Nether-Dschungel über einem Lavasee |
| 24 | 1:15 | ember_pup | Haustier im Nether (8) | „A Friend in the Flames“, 5. Through the Fire – LATE | Ember Pup zu Füßen des Spielers |
| 25 | 1:17 | raft_sail | Eigenes Floß (1) | „Beyond the Horizon“, 6. The Endless Sea – LATE | Floß mit Segel im Sonnenuntergang |
| 26 | 1:22 | sharks | Haie (1) | „Bruce“, 6. The Endless Sea – LATE | Haie kreisen ums Floß |
| 27 | 1:24 | lighthouse | Leuchtturm (1) | „Keeper of the Light“, 6. The Endless Sea – LATE | Alter Leuchtturm in der Dämmerung |
| 28 | 1:27 | dive_city | Versunkene Stadt (1) | „The Drowned City“, 6. The Endless Sea – LATE | Taucher mit Lampe in Ruinen |
| 29 | 1:30 | leviathan | Leviathan (1) | „The Leviathan“, 6. The Endless Sea – LATE | Der Boss erwacht am Altar und steigt hinter dem Spieler auf |
| 30 | 1:37 | end_islands | Neues End (7) | „The Outer Islands“, 7. The End of the Dream – END | Leuchtende Inseln schweben im Nichts |
| 31 | 1:41 | dragon | Drache (7) | „The Last Nightmare“, 7. The End of the Dream – END | Drache stürzt herab, Spieler schießt |
| 32 | 1:44 | elytra | Flügel (7) | „Wings“, 7. The End of the Dream – END | Elytra-Flug über die Inseln |
| 33 | 1:48 | dream_star | Dream Star (2) | „The Dream Star“, „A Place of Honour“, Epilogue: Lucid Dreamer – END | Der Stern schwebt, dreht sich, funkelt |
| 34 | 1:55 | outro | Server-Pack, Shader, Haustiere (CTA) | – | Spieler mit Haustieren auf der Klippe im Sonnenuntergang, Kamera zieht weit auf |
| 35 | 2:02 | endcard | – | – | „DREAMCRAFT – FREE ON CURSEFORGE“ (bis 2:06) |

### 5.2 Technik pro Shot

Alle Shots: Welt-Seed `dreamcraft-film`, Kreativmodus (Überleben nur wo Drops oder Schaden zu sehen sein sollen),
`advance_time`/`advance_weather` aus, Uhrzeit pro Shot per `-Ptimes`, HUD aus, Spieler „Dreamer“ (Standard-Skin
Alex), 30 fps Spielzeit, freie Kamera wo angegeben (sonst dritte Person von hinten), Ton: echte Spielgeräusche aus
`FilmSound` (`<shot>.sounds.jsonl`), im Schnitt unter die Stimme geduckt. Länge = Länge im Schnitt; gefilmt wird mit
je 10 Bildern Vorlauf und Nachlauf. Spalte „Harness“: ✔ = geht schon, ＋ = muss in `Film.java` ergänzt werden.

| ID | Stufe | Ort und Aufbau (wie der Harness ihn findet) | Spieler | Kamera | RD | Zeit / Wetter | Länge (Bilder) | Mods | Harness |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| wake_vista | EARLY | Terralith `alpine_highlands` (Kalibrierung fand ihn bei 1525 80 1921): `findLand` → `peak(48)` → `vantage` | steht am Grat, schaut ins Tal | FilmCam: startet über der Schulter, steigt auf 8 m und zieht 12 m zurück | 24 | Sonnenaufgang 23 300 → 23 900 (Zeitraffer `time add` pro Tick) | 3,5 s (125) | Terralith, Tectonic, Complementary | ✔ (Zeitraffer ＋ als perTick) |
| biome_bryce | EARLY | `terralith:bryce_canyon` per `findLand`, höchster Fels per `vantage` | steht auf rotem Fels | Orbit 40° um den Spieler, leicht steigend | 20 | 10 500 (Nachmittag) | 2,5 s (95) | Terralith | ✔ |
| biome_sky | EARLY | `terralith:skylands_*` oder `mirage_isles` per `findLand`, Kante der Insel | steht an der Kante | Schiebefahrt seitlich, Blick in die Tiefe | 20 | 1 500 | 2,0 s (80) | Terralith | ✔ |
| glide | EARLY | Klippe in `painted_mountains`/`alpine_highlands` mit Tal davor (`peak`, Richtung per `vantage`) | läuft los, springt, öffnet den Hängegleiter (`hangglider:hang_glider`, Rechtsklick) | Verfolgerkamera hinten-oben, dann seitlich | 24 | 11 300 (goldenes Licht), Wind im Film-Lauf aus | 2,5 s + 1,5 s Hook (140) | Hang Glider, Terralith | ＋ (Tasten/Maus zu bestimmten Bildern, Gleiterwind aus) |
| tree_fall | EARLY | Wald (`minecraft:forest`/`birch_forest`) per `findLand`, freistehender Baum 3 Blöcke vor dem Spieler | Überleben, Axt, schlägt den Stamm: der ganze Baum fällt auf einmal (FallingTree, `INSTANTANEOUS`), Blätter rieseln | halbnah seitlich, tief | 12 | 2 500 | 5,0 s (170) | FallingTree, Falling Leaves | ＋ (Abbau per gehaltener Maustaste) |
| questbook | EARLY | beliebiger Ort | liest im Questbuch (dritte Person, von vorn) | statisch, dazu GUI-Aufnahme Prolog-Seite und Kapitelliste | 12 | 6 000 | 7,5 s (110 im Spiel + 155 GUI) | Quest Icons | ✔ (GUI wie v2); im Schnitt als schwebendes Feld über dem Spieler, damit er sichtbar bleibt |
| village_walk | EARLY | echtes Dorf per `findNearestMapStructure(VILLAGE)` | läuft die Dorfstraße entlang auf die Kamera zu (W gehalten, Auto-Sprung) | FilmCam vor dem Spieler, fährt rückwärts mit (getestet in `cal_walk`) | 16 | 2 000 | 3,0 s (110) | Towns and Towers, More Villagers | ✔ |
| tavern | EARLY | Taverne (Dungeons and Taverns) per `/locate structure` | steht vor der Tür | Drohne von oben herab | 16 | 12 500 (Abend, Laternen) | 2,0 s (80) | Dungeons and Taverns | ＋ (`locate structure` als Suche) |
| kitchen | EARLY | Innenraum: Dorfhaus oder kleines Set mit Herd, Kochtopf (dampft), Schneidebrett, Festessen-Blöcke | schneidet am Brett | halbnah, langsame Seitfahrt | 8 | 6 000 | 2,5 s (95) | Farmer's Delight, Cooking for Blockheads, Delight-Addons | ✔ (Set wie v2, schöner) |
| farm | EARLY | Feld am Dorf, Sprinkler, Reis | erntet per Rechtsklick | tief über den Pflanzen | 12 | 3 000 | 2,0 s (80) | Farmer's Delight, RightClickHarvest, Farming for Blockheads | ＋ (Rechtsklick zu bestimmten Bildern) |
| pets_meadow | EARLY | Blumenwiese (`flower_forest`/`lavender_valley`) | steht, um ihn Jungle Dragon, Frost Penguin, Pebble Golem | tiefer Orbit | 12 | 1 800 | 4,5 s (155) | Tamacraft | ✔ (wie `petsfront`) |
| cave_diamonds | MID | große Höhle: Suche nach Diamanterz mit Luft daneben unter y −20 | Fackel in der Hand (Licht wandert mit), baut Diamant ab | Verfolgerkamera seitlich | 8 | – | 3,5 s (125) | Tectonic-Höhlen, LambDynamicLights | ＋ (Höhlensuche) |
| tech_workshop | MID | Steinhalle als Set, Maschinen laufen (Generator mit Brennstoff, Öfen leuchten) | geht an den Maschinen entlang | Begleitfahrt seitlich | 10 | 6 000 | 3,5 s (125) | Tech Reborn | ✔ (Set wie v2, mit Strom) |
| quarry | MID | freie Fläche, Quarry mit Rahmen und Bohrkopf, Stromquelle | steht am Rand der Grube | Drohne von schräg oben | 12 | 6 000 | 4,0 s (140) | Additional Enchanted Miner / Quarry Reborn | ＋ (Grube vorgraben, Maschine mit Strom; welche Quarry besser aussieht, im Scout-Lauf prüfen) |
| class_wizard | MID | Wiese, drei Ziele (Zombies, Skelett) | Feuer-Robe, Feuerstab, echter Zauber (rechte Maustaste) | seitlich vorn, Ziele im Bild | 16 | 11 300 | 2,0 s + 1,5 s Hook (125) | Wizards, Spell Engine | ＋ (Maus halten, wie `SpellKeys`) |
| class_paladin | MID | gleiche Wiese | Kreuzritter-Rüstung, Schild, heiliger Zauber | wie oben | 16 | 11 300 | 1,5 s (65) | Paladins & Priests | ＋ |
| class_archer | MID | gleiche Wiese | Ranger-Rüstung, Langbogen, Salve | wie oben | 16 | 11 300 | 1,5 s (65) | Archers | ＋ |
| class_rogue | MID | gleiche Wiese | Assassinen-Rüstung, Dolche, Sprung/Schlag | wie oben | 16 | 11 300 | 2,0 s (80) | Rogues & Warriors, Better Combat | ＋ |
| mutant | MID | gleiche Wiese, Mutant Zombie mit KI, Spieler mit Resistenz | Feuer-Magier zaubert, Mutant brüllt und schlägt auf den Boden | tief, Mutant groß im Bild | 16 | 11 300 | 4,0 s (140) | Mutant Monsters, Wizards | ＋ (KI an, Resistenz, Zauber-Timing) |
| castle_reveal | MID | Burg `ati_structures:catalonian_castle` per `place structure` auf flachem Land (wie v2), Spieler auf Hügel davor | steht, schaut zur Burg | Drohne fliegt vom Spieler über das Tal zur Burg | 20 | 11 800 (goldenes Licht) | 3,5 s (125) | ATi Structures | ✔ |
| nether_portal | LATE | Portal-Rahmen neben dem Spieler (Set) | geht ins Portal, Wirbel | hinter dem Spieler | 12 | Nacht 14 000 | 1,5 s (65) | Vanilla | ✔ |
| nether_jungle | LATE | `betternether:nether_jungle` per `spreadIn` (wie v2) | steht auf einem Vorsprung | Drohne über Lavasee | 12 | – | 3,0 s (110) | BetterNether | ✔ |
| ember_pup | LATE | gleicher Ort | Ember Pup zu seinen Füßen | tief, nah | 10 | – | 2,5 s (95) | Tamacraft | ✔ |
| raft_sail | LATE | `raft:raftdim`, offenes Meer; Expeditionsfloß mit Segel (`raft_sail`) | sitzt am Steuer, fährt (W gehalten) | Begleitfahrt neben dem Floß knapp über dem Wasser | 12 | Sonnenuntergang 12 300 | 4,5 s (155) | Beach Craft | ＋ (Floß setzen, aufsteigen, Upgrade) |
| sharks | LATE | gleiches Meer, 2–3 Haie um das Floß | steht am Rand, Haken in der Hand | von oben, dann halb unter Wasser | 12 | 12 300 | 2,5 s (95) | Beach Craft | ✔ (wie `raft`/`shark`) |
| lighthouse | LATE | alter Leuchtturm (Doku-Koordinaten um 445 105 125 im Meer; Suche nach `raft:lighthouse_lens`) | steht auf dem Steg | Drohne um den Turm | 16 | Dämmerung 13 000 | 2,5 s (95) | Beach Craft | ＋ (Blocksuche, Koordinaten im Dreamcraft-Meer prüfen) |
| dive_city | LATE | Port Solace (versunkene Stadt) unter Wasser | taucht mit Helm und Lampe in die Ruinen | folgt schräg hinten | 10 | Tag | 3,5 s (125) | Beach Craft (Tauchen) | ＋ (Ort suchen, Taucherausrüstung) |
| leviathan | LATE | Abyssal Sanctum, Altar (Doku: Altar bei −497 69 −318); sonst `summon raft:leviathan` | weckt ihn am Altar, Resistenz an | tief vor dem Spieler, Leviathan steigt dahinter auf | 10 | – | 7,0 s, Höhepunkt auch im Hook (230) | Beach Craft | ＋ (wie Doku: Altar benutzen, Kampf-Kamera) |
| end_islands | END | `betterend:glowing_grasslands` per `spreadIn` (wie v2) | steht am Inselrand | Drohne zieht zurück, Inseln schweben | 16 | – | 3,5 s (125) | BetterEnd | ✔ (Server hat ohne Zwischenbilder jetzt Luft) |
| dragon | END | Hauptinsel, Drache fliegt um die Säulen | schießt mit dem Bogen | weit, Drache im Vordergrund | 16 | – | 3,0 s (110) | Vanilla | ＋ (Drachen-Timing) |
| elytra | END | über den BetterEnd-Inseln | fliegt mit Elytra, Raketen-Schub | Verfolgerkamera | 16 | – | 4,5 s + 1,5 s Hook (200) | BetterEnd, Vanilla | ＋ (Gleitflug starten) |
| dream_star | END | Saal in der Burg (oder Set mit Beautify-/Macaw's-Deko), `questsicons:dream_star_pedestal` mit Stern (Rechtsklick) | geht auf den Sockel zu | Schiebefahrt auf den schwebenden Stern | 8 | Nacht innen | 7,0 s, zwei Kamerafahrten (230) | Quest Icons, Beautify, Macaw's | ＋ (Sockel setzen, Stern einsetzen) |
| outro | END | Klippe aus `wake_vista` | steht mit drei Haustieren | Orbit, zieht weit auf | 24 | Sonnenuntergang 12 200 | 7,0 s, zwei Kamerafahrten (230) | Tamacraft, Terralith | ✔ |
| endcard | – | aus Kacheln | – | – | – | – | 4,0 s | – | Archiv `tiktok/tools/endcard.py` |

Summe gefilmt: rund 4 250 Bilder in 33 Shots, das sind gut zwei Minuten Bild plus je 10 Bilder Vor- und Nachlauf.
Die Hook-Bilder stammen aus leviathan, class_wizard/mutant, glide und elytra. Mit Ersatz-Takes plane ich mit
**rund 4 900 Bildern**.

## 6. Harness (tools/dctest, Branch 26.3)

**Schon gebaut (Phase 1, kompiliert):** aus dem Beach-Craft-Harness übernommen und angepasst:

- `NoRenderMixin`: zwischen zwei Filmbildern und beim Auslesen keine Bilder zeichnen (der Screenshot zeichnet sein
  eigenes); verlorene Chunk-Updates werden weitergereicht. Neu: Sicherheitsnetz (hängt das Auslesen länger als 15 s,
  wird ein Bild gezeichnet), Drosselung ab Ende des letzten Bildes, Zählung der gezeichneten Bilder.
- `HoldWorldMixin`, `HoldPlayerMixin`: Welt und Spieler stehen still, während ein Bild ausgelesen wird.
- `IrisClockMixin`: Shader-Uhr (frameTimeCounter) läuft 1/30 s pro Bild.
- `FreeCamMixin` + `FilmCam`: freie Kamera mit Pfad (Catmull-Rom, weiches Ein-/Ausblenden), Blickziel oder Blick auf
  den Spieler, Koordinaten auch relativ zum laufenden Spieler (Begleitfahrt).
- `UserMixin`: im Film-Lauf immer „Dreamer“ (Standard-Skin Alex), andere Szenen unverändert (`-Puser` überschreibt).
- `Film.java`: `name@rd` in `-Pshots` (Sichtweite pro Shot), Setzen in zwei Phasen (erst Server-Chunks ohne Bilder,
  dann Meshing), JPEG im Hintergrund (Qualität 95), Toasts vor jedem Bild weg, Zeit- und Speicher-Protokoll
  (`SETTLE`, `FILMED`, `VmRSS/VmHWM`), Dynamic FPS im Film-Lauf aus (es drosselt das unfokussierte Xvfb-Fenster vermutlich
  auf 1 Bild/s), Kalibrier-Shots `cal_vista` und `cal_walk`.

**Für Phase 2 noch zu bauen:**

1. Aktionen zu bestimmten Bildern (Taste/Maus halten, Rechtsklick, Befehl) wie `rec … at=` im Beach-Craft-Harness.
2. Orte merken: gefundene Posen pro Shot in `poses.json` schreiben und mit `-Pposes` wiederverwenden.
3. Welt behalten und wieder öffnen (`-Pkeep`, `-Pworld`), damit Wiederholungen keine Chunks neu erzeugen.
4. Suchen: `locate structure` (Taverne), Höhle mit Diamanten, Blocksuche im Meer (Leuchtturm-Linse, Altar).
5. Shot-Aufbauten der Tabelle (Floß, Gleiter, Klassen, Mutant-KI, Drache, Elytra, Dream-Star-Saal).
6. Film-Lauf: Gleiter-Wind aus (`hangglider-server.toml`, nur im Test-Client), Easter Egg bleibt aus.

## 7. Kalibrierung und Renderzeit

Messung 16.12. (Complementary Reimagined r5.9.3, llvmpipe auf 4 CPUs, Xvfb, Heap 6 GB).

**Stand:** Der erste Kalibrier-Lauf (`cal_vista@16, cal_vista@24, cal_walk@24`) musste um 13:13 für dringende
Tests des Packs abgebrochen werden, bevor Bilder entstanden. Er wird wiederholt, sobald der Lock frei ist. Bisher
gemessen:

| Messgröße | Wert |
| --- | --- |
| Lock bis Testbeginn (Gradle ~1 min, Spielstart mit Iris und Complementary ~3 min) | ~4 min |
| Welt erzeugen (Seed `dreamcraft-film`) | 58 s |
| Speicher (RSS) im Titelmenü / nach Welt / bei Shot-Beginn | 6,4 / 8,2 / 8,8 GB (Heap 3,8 von 6 GB) |
| Ort suchen (`alpine_highlands` per `findLand`, dann `peak`) | 64 s, gefunden bei 1525 80 1921 |

**Befund aus dem Lauf:** Das Setzen bei RD 16 war nach 2 min noch nicht fertig. Wahrscheinlicher Grund: Dynamic FPS
(im Pack) drosselt ein unfokussiertes Fenster auf 1 Bild/s, und unter Xvfb gilt das Test-Fenster als unfokussiert.
Jeder Tick ohne gezeichnetes Bild wartet dann bis zu einer Sekunde, beim Setzen wie zwischen den Filmbildern. Der
Film-Lauf schaltet Dynamic FPS jetzt per Reflexion aus (`noDynamicFps()`); ob das reicht, zeigt `cal2`.

Geplante Messung (Lauf `cal2`): je 60 Bilder `cal_vista` bei RD 16 und 24 (gleicher Ort, freie Kamera steigt über
der Schulter auf) und `cal_walk` bei RD 16 (Spieler läuft, Kamera fährt rückwärts vor ihm her). Gemessen werden
Setzzeit (Server und Client getrennt), Millisekunden pro Bild (davon Ticks, Screenshot, Auslese-Ticks), RSS/HWM,
dazu Kontaktbogen und Flacker-Prüfung (Bilddifferenzen).

## 8. Ablauf Phase 2

Jeder Stapel ist ein eigener Lauf unter `flock $SP/ref/build.lock` (höchstens ~90 min, dazwischen Lock frei),
höchstens 5–7 Shots pro JVM. Shader an (`iris.properties` vorher sichern, danach zurück), Easter Egg aus.

| Stapel | Inhalt | Shots | Bilder (ca.) |
| --- | --- | --- | --- |
| S0 Scout | ohne Shader, RD 12: alle Orte suchen, Posen in `poses.json`, Welt `dc3` behalten; prüft Beach-Craft-Orte, Leviathan-Altar, Gleiter, Zauber, Drache | – | Standbilder |
| S1 Landschaft | wake_vista, glide, biome_bryce, biome_sky, outro (RD 24/20) | 5 | 670 |
| S2 Leben | tree_fall, village_walk, tavern, farm, pets_meadow, kitchen, questbook | 7 | 955 (falls zu lang: zwei Läufe) |
| S3 Kampf | class_wizard, class_paladin, class_archer, class_rogue, mutant, castle_reveal | 6 | 600 |
| S4 Tiefe | cave_diamonds, tech_workshop, quarry | 3 | 390 |
| S5 Nether und End | nether_portal, nether_jungle, ember_pup, end_islands, dragon, elytra | 6 | 705 |
| S6 Meer | raft_sail, sharks, lighthouse, dive_city, leviathan | 5 | 700 |
| S7 Finale | dream_star, Ersatz-Takes nach dem Kontaktbogen | 1+ | 230+ |

Danach ohne Spiel-JVM: Footage als MP4 pro Shot nach `footage/dc3/` (CRF 16, mit `.sounds.jsonl`), Sprecher
(Kokoro in `$SP/tts`, jeder Absatz mit faster-whisper geprüft), Schnitt mit den Werkzeugen aus `tiktok/tools`
(erweitert um Fortschrittsbalken und Kapitel-Etiketten), echte Spielgeräusche wie im Beach-Craft-Review, Musik
etwa 14 dB unter der Stimme und in Pausen lauter, loudnorm auf ~−14 LUFS, Kontaktbogen und Flacker-Prüfung, dann
die vier Fassungen (mit/ohne Untertitel × mit/ohne Musik), SRT, Sprachspur, Post-Text mit Hashtags und
Musik-Credit. Abgabe in `dreamcraft/tiktok-v3/`.

## 9. Risiken

| Risiko | Folge | Gegenmittel |
| --- | --- | --- |
| Renderzeit bei Sichtweite 24 | lange Lock-Zeiten | RD 24 nur für drei Weitblicke, 20 für drei weitere; Welt behalten, damit nichts zweimal erzeugt wird; Bilder nur so lang wie nötig (+10 Vor-/Nachlauf) |
| Speicher (Client mit Shadern ~9–11 GB RSS, Maschine 15 GB, geteilt) | Absturz oder Abbruch fremder Tests | Immer nur eine Spiel-JVM (Lock), Heap 6 GB, `VmHWM` im Protokoll beobachten |
| Lock wird für dringende Tests gebraucht | Pausen mitten im Dreh | Kleine Stapel (≤ 90 min, ≤ 7 Shots), Posen in `poses.json`, Welt behalten: jeder Stapel ist unabhängig wiederholbar |
| Nachladen beim Kameraflug (Sodium baut Abschnitte erst, wenn sie ins Bild kommen) | Lücken am Bildrand | Setzen mit der Startansicht, langsame Fahrten, Kontaktbogen; falls nötig ein ungespeicherter Probedurchlauf der Fahrt vor dem Filmen |
| Beach-Craft-Orte (Leuchtturm, Port Solace, Abyssal Sanctum) liegen im Dreamcraft-Meer woanders als in der Doku | Suche dauert | Scout-Lauf zuerst (Blocksuche nach Leuchtturm-Linse und Altar), Ersatz: Leviathan per `summon` vor einer Steinkulisse |
| KI von Leviathan, Drache und Mutant ist unberechenbar | Takes misslingen | Resistenz für den Spieler, mehrere kurze Takes, Ersatz mit `NoAI` und Kamera-Bewegung |
| Gleiter-Wind, Elytra-Start | Flug sieht zufällig aus | Wind im Test-Client aus, Start aus fester Höhe mit gesetzter Geschwindigkeit |
| Zauber bei angehaltener Welt (Spieler-Tick ruht beim Auslesen) | Zauber bricht ab | im Scout-Lauf testen; Ersatz: Zauber-Partikel per Befehl wie in v2 |
| End mit Shadern hing in v2 (Server verhungerte) | kein End-Shot | Jetzt rechnet der Server ohne Zwischenbilder; End-Stapel früh drehen; Ersatz: v1-Material |
| Questbuch-Shot zeigt nur die GUI | Regel „Spieler in jedem Bild“ verletzt | Im Schnitt schwebt das Buch als Feld über einer Aufnahme des lesenden Spielers |
| Sprecher spricht Namen falsch | Nacharbeit | bekannte Ersetzungen, jeder Absatz mit faster-whisper geprüft, Ziel > 99 % Wörter im Mix |
| Dateigrößen | Push abgelehnt | Footage je Shot als MP4 (CRF 16, ~15 MB für 4 s), Pushes ≤ 400 MB, Videos > 90 MB geteilt |

## 10. Offene Fragen an den Nutzer

1. **Länge:** etwa 2:05–2:15 wie geplant (280 Wörter Sprechertext), oder lieber unter 2:00 (bessere
   Zuschauerbindung auf TikTok) und die lange Fassung für YouTube?
2. **Hook:** Leviathan als allererstes Bild (stärkstes Bild, verrät aber das Endgame) oder Mutant Zombie mit
   Feuerzauber?
3. **Eigene Mods beim Namen nennen?** Vorschlag: nicht im Sprechertext, sondern als kleine Einblendung („Beach Craft –
   made for Dreamcraft“, „Tamacraft“, „Quest Icons“).
4. **Skin:** Standard-Alex („Dreamer“) oder ein eigener Skin? Ein eigener Skin bräuchte die Skin-Datei und einen Weg,
   ihn im Offline-Client zu laden.
5. **Musik:** ein durchgehender epischer Kevin-MacLeod-Track statt „Overworld“. Vorschläge (alle auf incompetech,
   CC BY 4.0): „Five Armies“, „Heroic Age“, „Achilles“.
6. **Shader-Hinweis** im Bild („Filmed with Complementary Reimagined – included, off by default“): ja?
7. **Sichtweite:** 24 nur für drei Weitblicke (wake_vista, glide, outro), 20 für Canyon, Himmelsinseln und Burg,
   sonst 16 oder weniger (Renderzeit) – einverstanden?
8. **Nur Hochkant?** Eine 16:9-Fassung hieße jeden Shot zweimal filmen. Vorschlag: nur 1080×1920.
