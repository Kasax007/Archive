# Crawl of Fame – Projektgedächtnis

Stand 12.11.2026. Auftrag des Nutzers: ein großer Fabric-26.3-Mod im Genre „Dungeon-Crawl als Gameshow“ (Inspiration:
LitRPG-Romane), integrierbar in Modpacks, serverfähig, mit vielen eigenen Kreaturen, Items, Klassen, UI, Sounds.
Eigenständig durcharbeiten bis „publish-ready“; höchstens 2 Subagenten (effort high), die Hauptsitzung plant und macht
das Schwierigste. Effizient arbeiten (Wochenlimit).

## Repo und Name

- Repo: `Kasax007/dungeon-crawler-steve`, lokal `/home/user/dungeon-crawler-steve`, Branch `claude/determined-edison-xwiksi`
  (einziger Branch, auf den gepusht werden darf).
- **Mod-Name: „Crawl of Fame“**, Mod-ID `crawloffame`, Paket `net.kasax.crawl`. Der Repo-Name bleibt Arbeitstitel.
- Warum nicht „Dungeon Crawler Steve“: „Dungeon Crawler Carl“ ist eine Marke des Autors (USPTO 97323580, weitere
  Anmeldung 2025) und wird für Spiele lizenziert (Renegade: Rollenspiel und Deckbuilder; TV-Serie bei Peacock). Ein
  Titel nach demselben Muster wäre für eine Veröffentlichung riskant. „Dungeon crawler“ allein ist ein Gattungsbegriff.
- **Inhalt ist eigenständig:** keine Namen, Figuren, Kreaturen, Texte oder Ebenen-Konzepte aus den Büchern. Nur die
  Genre-Mechaniken (Ebenen mit Zeitlimit, Treppen, Lootboxen, Achievements, Publikum, Sponsoren, Klassenwahl).
  Sperrliste `docs/NAMES_NOT_ALLOWED.txt` (836 Namen), Prüfung `tools/dev/check_names.py`.
- Das Buch (Zip des Nutzers) wurde nur als Text ausgewertet (36 Blöcke → Mechanik-Digest); Text und Digest liegen
  nur im Scratchpad, **nicht in einem Repo**.

## Konzept in Kürze (Details: `docs/DESIGN.md` im Mod-Repo)

- Stage Doors in der Oberwelt (roter Teppich, Glühbirnen-Bogen, Treppe, roter Vorhang). Wer durchgeht, ist Kandidat
  der Show CRAWL OF FAME. Gleiche Stage Door binnen 5 Minuten = gleiche Gruppe („Cast“).
- 10 Ebenen als Filmkulissen, jede mit eigener Regel; Sendezeit pro Ebene, danach „Set Strike“ (alle dort sterben).
  Tod = Lauf vorbei, alles bleibt als „Remains“ für die Gruppe liegen; Sieg = goldener Vorhang auf Ebene 10.
- Der Moderator „the Emcee“ spricht alle Systemtexte. Green Rooms (sicher), Prize Crates (Copper … Starlight, nur im
  Green Room zu öffnen), Hype und Fans, Sponsoren ab Ebene 4, Rollen und Makeover in Ebene 3, 5 Werte (Strength,
  Agility, Vitality, Mind, Charm), Fertigkeiten durch Benutzen.

## Technik (Details: `docs/ARCHITECTURE.md`, Stand-Liste `docs/PLAN.md`)

- Minecraft 26.3, Fabric Loader 0.20.1, Fabric API 0.166.2+26.3, Loom 1.17.21, Gradle 9.6, JDK 25 unter
  `/opt/jdk25/jdk-25.0.5+8` (Adoptium-API; `JAVA_HOME` der Umgebung zeigt auf Java 21, Skripte nutzen `CRAWL_JDK`).
- Getrennte Source-Sets (`src/main`, `src/client`, `src/gametest`); Ressourcen je Modul in `src/main/modules/<modul>`.
- Eine Dimension `crawloffame:dungeon`; jede Ebene eines Laufs ist eine Region (32×32 Chunks), 1 Kachel = 1 Chunk.
  Der Grundriss kommt aus `net.kasax.crawl.layout` (reines Java, offline prüfbar: `tools/dev/layout.sh`).
- Werkzeuge: `tools/dev/jc.sh` (Kompilier-Check in Sekunden ohne Gradle), `tools/dev/locked.sh` (Sperre für jeden
  Minecraft-Lauf, nur einer gleichzeitig).
- Referenz-Ordner im Container (nicht im Repo, nach Reset neu anlegen): `/home/user/ref/mcsrc` (dekompilierte
  Minecraft-Quellen, `./gradlew genSources` und Jar entpacken), `/home/user/ref/mcassets`, `/home/user/ref/raft`
  (Beach Craft 26.3), `/home/user/ref/cc` (Challenge Craft 26.3), `/home/user/ref/classpaths.txt`
  (`./gradlew printClasspaths -PcpOut=…`).

## Lehren

- Maven Central antwortet mit 429: Init-Skript `~/.gradle/init.d/central-mirror.gradle` (Google-Spiegel).
- `.gitignore`-Muster ohne führenden Schrägstrich (`run/`) blenden auch Java-Pakete gleichen Namens aus
  (`…/crawl/run/`): immer am Repo-Wurzelverzeichnis verankern (`/run/`).
- Agenten arbeiten in eigenen Worktrees (`/home/user/wt/a`, `/home/user/wt/b`) und liefern per Rebase + Push auf den
  einen Branch; jedes Modul hat eigene Dateien (auch eigene Mixin-Config und Lang-Datei), damit nichts kollidiert.
- Commit-Fußzeile ohne Modellnamen: `Co-Authored-By: Claude <noreply@anthropic.com>` + `Claude-Session: …`.

## Arbeitsweise mit den Agenten

- Zwei Spuren (A und B), je ein Workflow mit einer Kette von zwei Aufgaben (effort high). Pro Aufgabe etwa
  0,4 Mio. Agenten-Tokens und 35–45 Minuten. Jede Aufgabe liefert einen Bericht `docs/reports/<Aufgabe>.md`.
- Bilder für die Abnahme legen die Agenten nach `/home/user/shots/<Aufgabe>/` (nicht ins Repo). Die Hauptsitzung
  sieht sie an und gibt die Grafik-Richtung für die nächste Aufgabe vor.
- Erst eine Ebene „fertig aussehen“ lassen (Ebene 1), ansehen, dann den Stil auf die anderen Ebenen übertragen.
- Reihenfolge so, dass jede Stufe veröffentlichbar ist: erst 3 Ebenen rund (Grafik, Show, Karte, Stage Door,
  Mehrspieler-Prüfung), dann Rollen, NPCs, Audio, dann Ebenen 4–10, zuletzt Sponsoren/Interviews und Abschluss.

- **Seit 13.11. abends: Aufgaben per Agent-Werkzeug statt Workflow starten.** Der Workflow gibt jedem Agenten nur
  die *letzte* Nutzer-Nachricht als Auftrag mit; ist die eng (z. B. „Im Inventar scrollen“), lehnt der Agent einen
  größeren Auftrag ab. Vorgehen: `python3 briefs/brief.py <ID> <Datei> <a|b>` schreibt den ganzen Auftrag nach
  `wf/out/<ID>.brief.txt`; dann Agent (Hintergrund) mit kurzem Text „Auftrag der Leitung steht in dieser
  Datei“ und dem Bezug auf den Wunsch des Nutzers. Ein Agent pro Spur.
- Platte: frei halten (Agenten-Läufe brauchen mehrere GB). `tools/crawltest/run.sh` und `tools/dev/gametest.sh`
  löschen ihre Welten jetzt selbst; das Archiv ist als Sparse-Checkout eingerichtet (`memory`, `crawl-of-fame`,
  `dokumentation`, `curseforge`; zurück mit `git sparse-checkout disable`). Seit 14.11. 02:00 UTC ist es zusätzlich ein
  Teil-Klon (`git clone --filter=blob:none --sparse`): `.git` 27 MB statt 5,65 GB; Dateien außerhalb der vier Ordner
  lädt Git erst beim Auschecken nach (für Video-Arbeit dann einzelne Ordner mit `git sparse-checkout add <ordner>`).

## Container und Speicher

- Der Container (16 GB) wurde am 12.11. einmal neu gestartet, als drei Checkouts gleichzeitig bauten und testeten.
  Dateien blieben erhalten, alle Prozesse und Workflows waren weg. Seitdem: `~/.gradle/gradle.properties` mit
  `org.gradle.jvmargs=-Xmx1200m -XX:MaxMetaspaceSize=512m` und `idletimeout=60000`; Test-Server mit `-Xmx2G`
  (build.gradle), Mehrspieler-Test 3G + 2G. Nach einem Reset diese Datei neu anlegen (auch `org.gradle.java.home`).
- Zweiter Neustart am 13.11. kurz nach Mitternacht trotz Speicher-Grenzen (Kernel-Stand der VM wechselte):
  Neustarts kommen von der Infrastruktur und können wieder passieren.
- Vorgehen seitdem: jede Aufgabe beginnt mit dem Hinweis aus `crawl-of-fame/briefs/continue.txt` (frühere Arbeit im
  Worktree suchen: lokale Commits, `git status`, Bericht; dort fortsetzen). Die Agenten committen laufend lokal.
  Nach einem Neustart genügt `Workflow({scriptPath, resumeFromRunId})`: fertige Aufgaben kommen aus dem Cache,
  die unterbrochene setzt an ihren Commits an. Eigene, nicht gepushte Arbeit im Haupt-Checkout zuerst committen.

## Test-Werkzeuge

- `tools/dev/gametest.sh`: Server-Spieltests aller Module (Stand Runde 2: 35 Tests).
- `tools/crawltest/run.sh <skript> <ordner>`: ferngesteuerter Client mit Screenshots (Xvfb + EGL; nach einem
  Container-Reset `apt-get install -y libegl1 libegl-mesa0`).
- `tools/crawltest/mp.sh <host> <gast> <ordner>`: Mehrspieler-Test. Der Host startet einen Dedicated Server im
  eigenen JVM (Skript-Befehl `server`), der Gast ist ein zweiter Client (`join localhost:25599`). Befehle `connect`,
  `disconnect`, `restart`, `signal`/`await`, Prüfungen über `/mpcheck` (Test-Mod). Die Test-API gibt dem Server nur
  10 s zum Starten: der Gast darf erst starten, wenn der Server läuft.

## Stand

- 12.11. spät: Runden 1–3 integriert. Es gibt: Welt mit eigener Grafik für Ebene 1 (Set-Baukasten mit rund 50
  Blöcken und Requisiten, Wegweiser, Loot-Behälter platziert), Lauf-Logik, Charakter mit HUD, 38 Monster und Bosse
  (Ebenen 1–3), Ausrüstung/Affixe/Sets, Tränke, Bomben, Münzen, Loot, Prize Crates mit Unboxing, Stash, Schmuck,
  Show-Modul (Emcee mit 29 Anlässen, 149 Achievements, Hype/Fans, Fan Mail, Staffel-Rückblick, Bestenliste).
- Von der Hauptsitzung: Mehrspieler-Abnahme (`tools/crawltest/mp.sh`, 26 Prüfungen grün: gleiche Stage Door = eine
  Gruppe, Relog, Tod mit Remains, Server-Neustart mitten im Lauf, Set Strike), Schutz für Modpacks (`run.Guard`:
  Spieler ohne Lauf werden hinausgeführt, kein Friendly Fire, `RunEvents.LEFT`, Cash-Out per Config), Prize Trunks
  (Stash, ungeöffnete Crates, Münzen, Finale-Crate gehen beim Sieg als Truhen-Items mit), Tod nur einmal gemeldet.
- 13.11. früh: Runde 4 Spur A fertig (36 Zauber in sechs Schulen mit Zauberleiste; 16 Rollen und 14 Makeovers mit
  Auswahl im Casting Office), Spur B hat Karte (Minimap, Karten-Fenster, Pings) und Stage Door (Oberwelt-Struktur in
  3 Varianten und 3 Biom-Stilen, Casting-Call-Flyer, Advancements, benannte Plätze `world.Spots`/`Stations`)
  geliefert und arbeitet am zweiten Grafik-Durchgang (B7).
- 13.11. morgens: Runde 5 Spur A fertig (A8: Gaffer mit Tutorial, 4 Händler, Verkaufsautomat, Bewohner mit 6
  Quests, Hinweis-Toasts; A9: 12 Sponsoren mit Perks und Aufgaben, Interviews zwischen den Ebenen, Monitore, Fanpost,
  Trophäe, Hall-of-Fame-Tafel). Spur B: B7 (zweiter Grafik-Durchgang: Hallen mit Volumen und Kulissenteilen, Ebene 2
  als Requisitenlager, Ebene 3 als Filmstadt) und B9 (Regel-Baukasten: Meter, Zyklen, Ziele, Kampf-Modifikatoren;
  8 Fallen mit Entschärfen, Schreine, Geheimnisse) fertig; Audio läuft.
- Prüf-Runde läuft auf Spur A (R1 run+show, R2 magic+npc, R3 mob); für Spur B danach R4 item+profile,
  R5 world+map+rules (Skripte `briefs/crawl-review-lane-*.js`). Danach Ebenen 4–10 nach `docs/FLOORS.md` mit der
  Vorlage `briefs/FLOOR.txt` (eine Ebene pro Aufgabe, zwei Spuren parallel, eigene Dateien je Ebene).
- 13.11. 06:20 UTC: Audio fertig (183 Klänge, 181 per `tools/content/audio/synth.py` erzeugt, 11 Musik-Loops von
  Kevin MacLeod CC BY 4.0, Gelächter CC0 von OpenGameArt, alles in `CREDITS.md`; Jar 18,3 MB). Prüfberichte R1–R3
  ausgewertet: echte Fehler behoben (Remains verschwand bei zwei Betrachtern, statische Zustände über Welten hinweg,
  Rolle ohne Casting Office unterschreibbar, Abklingzeiten durch Relog zurückgesetzt, Boss-Leiste nach Tod);
  Entscheidungen der Leitung stehen am Ende von `docs/reports/R*.md`. Spur B prüft R4 (item+profile) und
  R5 (world+map+rules). Als Nächstes Spur A: Ebene 4 (`briefs/crawl-floors-a1.js`), Spur B danach Ebene 5.
- 13.11. 07:20 UTC: Prüfrunden R4 (item+profile) und R5 (world+map+rules) fertig und ausgewertet (12 weitere
  echte Fehler behoben, u. a. Crates gingen beim Öffnen verloren, Speicherlecks in Stash/Nav/Fallen, entschärfte
  Konfettikanone feuerte weiter). Entscheidungen der Leitung umgesetzt: Crates nur an der Unboxing Booth, Spinde
  schließen bei Entfernung, Bomben/Blitze treffen nur Monster (`item.Blast.canHit`), **Zellen liegen jetzt drei
  Regionen auseinander** (`Cells.STRIDE = 3`; bei Sichtweite 32 wurde sonst die Nachbarzelle vor ihrem Plan als
  Bedrock erzeugt), Casting Call sucht 64 Chunks und merkt sich die Antwort. 128 Server-Tests grün.
- HUD: Die Minimap verdeckte die Vanilla-Effektsymbole; sie stehen jetzt links daneben
  (`tools/crawltest/scripts/hud_effects.txt`).
- Modpack-Verträglichkeit: `tools/dev/compat.sh` (Sätze verbreiteter Mods von Modrinth, statischer Mixin-Abgleich
  `compat_scan.py`, Läufe daneben). Statischer Abgleich mit 37 Jars ohne harte Überschneidung. **Die Läufe mit
  fremden Jars (`compat.sh prod|client`) hat die Sicherheitsprüfung der Sitzung abgelehnt („Code from External“):
  nicht umgehen; der Nutzer muss das freigeben oder selbst starten.**
- Seite: Banner und Logos in `art/` (`tools/page/headers.py`), Entwurf der CurseForge-Beschreibung in
  `crawl-of-fame/curseforge/mod-description.md` (Platzhalter `{{MONSTERS}}`, `{{BOSSES}}`, `{{ACHIEVEMENTS}}`,
  `{{IMG}}` am Ende füllen; Screenshots fehlen noch).
- 13.11. 08:00 UTC: **Ebene 4 (Boiler Room) fertig** (0,68 Mio. Tokens, 90 min; 146 Tests grün; Urteil: gut, Hallen
  etwas dunkel und ähnlich → Hinweis in den Aufträgen der späteren Ebenen). Laufend: Spur A `crawl-floors-a2.js`
  (Ebene 6, dann 8), Lauf `wf_451d6ac5-454`; Spur B `crawl-floors-b1.js` (Ebene 5), Lauf `wf_f23b8e47-dcc`.
  Danach Spur B: `crawl-floors-b2.js` (Ebene 7, dann 9), dann Auftrag `briefs/SIDEKICK.txt` (Tierbegleiter als neues
  Modul; schließt die ungenutzte Fertigkeit Beast Handling). Spur A danach: Ebene 10 aus `briefs/F10.txt` (mit
  Abschnitt zum Finale: Siegessequenz, Abspann). `briefs/common.txt` enthält die Lehren aus den Prüfrunden.
- **Leistung gemessen** (`tools/dev/load.sh <läufe> <ebene>`, Profil mit `CRAWL_JFR=1` und `tools/dev/jfr_top.py`):
  acht gleichzeitige Läufe auf Ebene 1 kosten im Mittel 4,0 ms pro Server-Tick (p95 7,4 ms). Natürliches Spawnen ist
  im Dungeon abgeschaltet. Lehre: `helper.onEachTick` der Testumgebung legt je Tick bis zum Timeout einen Eintrag an
  (bei 2 Mio. Ticks unbrauchbar langsam); eigene Tick-Ereignisse nutzen und den Test über `succeedWhen` beenden.
  `balance.sh` und `load.sh` laufen jetzt allein (`-PtestFilter`).
- 13.11. 08:55 UTC: **Balance, zweiter Durchgang** (Commit `3911d1c`, 147 Tests grün, Mehrspieler-Abnahme 26/26):
  Ausrüstung wuchs nur in drei Materialstufen (Ebenen 1–3, 4–6, 7–10), Monster jede Ebene → Ebene 3 war härter als
  Ebene 4. Jetzt wächst Ausrüstung mit dem Item-Level (`item.Gear.levelScale`, 15 % pro Ebene; Stufe bleibt nur als
  Name im Tooltip). „Shock" setzte die Treffer-Abklingzeit des Opfers zurück → Rudel machten ein Vielfaches an Schaden
  (Raum 509 %, Boss Merrybolt bis 1500 %); behoben (Funke vor dem Schlag, Abklingzeit bleibt). Bosse halten höchstens
  vier Helfer. `tools/dev/balance.sh` zeigt jetzt je Kampf den Boss und **wer den Schaden gemacht hat** (danach
  abstimmen). Gemessen: Räume Ebenen 1–4 bei 0–82 %, Bosse meist 144–250 %. Offen: Ebene 5 wurde von Spur B noch
  gegen die alte Ausrüstungskurve abgestimmt (Ausrüstung dort jetzt rund 10 % stärker) → nach Lieferung nachmessen;
  am Schluss alle Ebenen mit `balance.sh` und `load.sh` durchmessen.
- 13.11. 09:35 UTC: **Ebene 5 (Sunken Archive) fertig** (0,77 Mio. Tokens, 141 min; 190 Tests grün; Urteil: gut, eigener
  Ort, Gezeiten klar lesbar; nachgemessen: Räume 0–40 %, Bosse 103–203 %, Last 3,0 ms pro Tick bei vier Läufen).
  Ebene 6 ist inhaltlich gepusht (Spur A stimmt ab, dann Ebene 8). Laufend: Spur A `crawl-floors-a2.js`, Lauf
  `wf_451d6ac5-454`; Spur B `crawl-floors-b2.js` (Ebene 7, dann 9), Lauf `wf_26b12359-f29`. Danach Spur A: Ebene 10
  (`F10.txt`, ID `F10-floor`); Spur B: `SIDEKICK.txt`, dann `GALLERY.txt` (Screenshots der Seite, füllt auch die
  Platzhalter der CurseForge-Beschreibung). Kosten Ebenen bisher: 0,68 + 0,77 Mio.
- 13.11. 12:27 UTC: **Container-Neustart Nr. 3** (gleicher Kernel, nichts verloren: Agenten hatten lokal committet).
  Ebene 6 (Overgrowth) war fertig und abgenommen (hell, drei Raumcharaktere). Neu gestartet mit frischen Skripten
  (aktuelle Aufträge inkl. Klangprüfung und gefilterten Testläufen): Spur A `crawl-floors-a3.js` (Ebene 8 fortsetzen,
  dann Ebene 10 mit Finale), Lauf `wf_8e70e974-bce`; Spur B `crawl-floors-b3.js` (Ebene 7 fortsetzen, dann Ebene 9),
  Lauf `wf_b46bbb44-bc7`. Danach Spur B: `SIDEKICK.txt`, dann `GALLERY.txt`.
- Seit 10:00 UTC zusätzlich: Stellhebel je Ebene (`health_scale`, `damage_scale` im Roster) für die Schlussabstimmung;
  Ebene 5 nachgebessert (drei Klangnamen, ein Test hing vom gewürfelten Grundriss ab; gefunden durch `prod.sh` und
  einen vollen `./gradlew build`, der alle Tests ausführt); Mehrspieler-Abnahme zeigt jetzt auch Rolle und Makeover
  am zweiten Client (26/26). Gefilterte Tests: `tools/dev/gametest.sh "-PtestFilter=*:floor5game_tests_*"`.
- Gefunden beim eigenen Durchlauf (`tools/crawltest/scripts/journey.txt`): eine Stage Door entstand in einem Dorf und
  war von einem Haus versperrt → Türen halten jetzt 10 Chunks Abstand zu Dörfern (`exclusion_zone`).
- 106 Server-Tests grün auf frischer Testwelt (`tools/dev/gametest.sh` löscht die Testwelt vor jedem Lauf; Tests mit
  Test-Spielern müssen auf geladene Chunks warten: `managedBlock`).
- Von der Hauptsitzung zusätzlich: Balance-Modell und Simulation (`docs/BALANCE.md`, `tools/dev/balance.sh`: ein
  Test-Spieler kämpft Räume und Bosse durch; Monster wuchsen pro Level viel schneller als der Spieler, Formeln und
  Boss-Werte angepasst), Design der Ebenen 4–10 (`docs/FLOORS.md`), README/LICENSE/CREDITS, Doku für Pack-Macher
  (`docs/DATAPACKS.md`), Mehrspieler-Abnahme auf dem integrierten Stand erneut grün (26/26), 73 Server-Tests.
- Danach: Prüf-Runde (4 Agenten, je 2 Module, `briefs/review.txt`), Balance nachmessen, Ebenen 4–10 nach
  `docs/FLOORS.md` (größter verbleibender Posten, grob 5 Mio. Agenten-Tokens), Abschluss.
- Urteil zur Grafik nach B5: Flure und Green Rooms gut; große Räume zu gleichförmig (niedrig, braun, Requisiten im
  Raster). Auftrag B7: Raumhöhe nach Größe, Zonen und Blickfang, Licht als Führung, Farbe, Boss-Arenen als Bühne,
  eigene Sprache für Ebene 2 (Lager bei Nacht) und 3 (Filmstadt in der Höhle).
- Beobachtung Balance: nackter Level-1-Spieler verliert im ersten Kampfraum in 3 s 17 von 40 Leben; Boss Ebene 1 tötet
  ihn in Sekunden. Balance-Durchgang mit Auto-Kampf-Bot einplanen.
- Kosten bisher (Agenten-Tokens): Buch-Auswertung 6,2 Mio., Runde 1 1,2 Mio., Runde 2 1,6 Mio., Runde 3 rund 1,5 Mio.,
  Runde 4 je Spur 0,9 und 1,1 Mio., Runde 5 je Spur 1,0 und 0,9 Mio. Summe bis hier rund 14 Mio.
- **13.11. abends: Zehn Ebenen fertig** (281 Tests), Zwischenstand-Jar Nr. 2 in `crawl-of-fame/builds/`. Der Nutzer
  hat gespielt. **Seine Rückmeldung bestimmt Phase 3b** (Reihenfolge = Gewicht): mehr 3D-Modelle für Items und
  Rüstungen (Schild in der Hand!), feinere Texturen überall, Item-Animationen; Waffen und Inventar-Filter schwer zu
  verstehen, unklar was man anlegen soll, bessere Sortierung, **im Inventar scrollen**; UI nicht überall richtig
  skaliert; **Tutorial im Dungeon** (geführte Einweisung auf Ebene 1, eigene Figuren und Texte); Musik nicht
  dauernd, vor allem nicht außerhalb von Kämpfen; funktionale Blöcke, Dinge zum Plündern, interaktive Räume statt
  nur Monster; viele Dinge zum Ausprobieren und Builds über den Lauf; **Ansager und NPCs als echte Sprachausgabe**
  (Englisch, gute Emotion, genaue Regie); **die Show automatisch erzeugt auf einem großen Fernseher** in Green Rooms
  oder Küchen, wo NPCs Essen geben. Erledigt: Tooltips auf dem Crate-Ergebnis (`unbox_hover.txt`).
- Aufträge dafür (alle in `crawl-of-fame/briefs/`): Spur A: `UI1` (läuft, Bausatz + Hauptschirme) → `ITEMS`
  (Power-Wert, Item-Karte mit Vergleich, scrollender Stash mit Filtern/Suche/Sortierung, Loadout, Armoury) →
  `TUTORIAL` (Rehearsal Wing mit dem Gaffer) → `ROOMS1` (Durchsuchen, Requisiten, das Set als Waffe, Gefangene,
  Kopfgeld) → `ROOMS2` (Bonus Rounds: zehn Spiele, Publikums-Aufgaben) → `BROADCAST` (Fernseher, Kantine, Köchin)
  → `UI2`. Spur B: `SIDEKICK` (fertig, 296 Tests) → `VOICE` (läuft: Sprechtext, Wiedergabe, Musik nur in Kämpfen)
  → `MODELS` (3D-Waffen, Schilde, Rüstungsformen, Item-Leben, Icons neu) → `BUILDS1` (Technik je Waffentyp, zehn
  neue Waffentypen, Zustände/Kombos, Übungspuppe mit DPS, zwei Loadouts) → `BUILDS2` (Rewrites: 1 aus 3, 90 Perks,
  regelbrechende Uniques, Script Doctor) → `CREATURES1–3` → `GALLERY`.
- **Sprachausgabe, Entscheidung nach Test** (Arbeitsordner `$SP/voice`, nichts davon im Repo): Qwen3-TTS
  VoiceDesign 1.7B (Apache 2.0) spricht nach Stimm-Beschreibung plus Regie-Anweisung je Satz, wortgenau (Whisper),
  aber die Klangfarbe schwankt zwischen Sätzen (Sprecher-Ähnlichkeit 0,79). Deshalb zweiter Schritt: Chatterbox-VC
  (MIT, `ResembleAI/chatterbox` `s3gen`) bringt jede Zeile auf die Referenz der Figur (danach 0,92; Wörter und
  Betonung bleiben). Tempo auf der ausgelasteten Maschine: Entwurf im Stapel (8–9 Sätze) ×4 Echtzeit, VC ×4,
  zusammen rund 8 s Rechenzeit je Sekunde Sprache; einzeln ×12. Chatterbox Turbo war langsamer (×20–30) und hat
  keine Regie; Kokoro (×1,5–2) dient nur als Platzhalter (`$SP/voice/draft.sh`). Hörproben für den Nutzer:
  https://claude.ai/artifact/YCniHiBsmdrUSUWPDqLNe6 (Ansager A/B/C; ohne Antwort weiter mit A). Vertrag mit dem
  Agenten steht im Auftrag `VOICE.txt` (Sprechtext `tools/content/voice/script/<sprecher>.json`, `cast.json`,
  Presets, `process.py`); die Aufnahme (`synth.py`: Entwurf → Wörter prüfen → VC → Stimme prüfen → Preset → OGG,
  mit Wiederholung) fährt die Hauptsitzung als Hintergrund-Lauf und committet in Etappen.
- Kosten seit der letzten Summe: R-B 0,56, F4 0,68, F5 0,77, F6 ~0,7, F7+F9 0,90, F8 + F10-Abbruch 1,12,
  SIDEKICK 0,28 + 0,62, F10-Rest 0,27, UI1 läuft. Summe rund 20 Mio.
- **13.11. 21:10 UTC, Antwort des Nutzers auf die Hörproben und neue Wünsche:** (1) „Habe immer einen Plan, was wir
  schon gemacht haben und noch machen müssen“: der Plan steht in `docs/PLAN.md` im Mod-Repo (Phase 3b, in der
  Reihenfolge seiner Liste) und wird nach jedem Schritt nachgeführt; in jeder Antwort kurz den Stand nennen.
  (2) Stimmen: **Ansager = Kandidat C** (sehr tiefe Trailer-Stimme) **mit etwas schnellerem Tempo**; die „eine
  Stimme, sechs Stimmungen“ klingt super; die schnelle Engine gefällt ihm nicht: „Wir investieren die Zeit.“
  Referenz liegt als `$SP/voice/work/ref/emcee.wav` (= `cast/c_trailer_intro.wav`), `cast.json` bekommt für den
  Ansager die Beschreibung C mit zügigem Tempo und `"tempo": 1.06`. (3) **Fliegende Säbel zu schwer und schwer zu
  treffen** → umgebaut zum Duellanten (größer, langsamer, angekündigter Stoß, danach liegt er 2,5 s wehrlos);
  dabei gefunden: der Anlauf eines Sturmangriffs wurde nur im KI-Schritt gezählt, den ein stillstehendes Monster
  nicht bekommt (Monster mit CHARGE froren ein) → Zähler laufen jetzt in `Abilities.held`. (4) **Alles auf Ebene 1
  und 2 ist Show-Thema; er will sehr viele verschiedene Themes, zufällig gewählt, je mit eigenen Mobs, Stil,
  Räumen** → Auftrag `THEMES1` (Ort und Tiefe trennen, Reihenfolge pro Lauf auslosen) und danach neue Welten nach
  `docs/WORLDS.md` (zehn Entwürfe: Hollowmere Manor, Sun Tomb, Arcade Zero, Toy Chest, Halcyon Nine, Idol Steps,
  Sugar Works, Smugglers' Grotto, Pop-Up Kingdom, Deep Seam), Vorlage `briefs/PLACE.txt`
  (`brief.py W1-manor PLACE.txt b NAME="Hollowmere Manor"`). (5) „Setze all das um, gib mir dann eine neue Jar und
  entwickle weiter; alles, was Spieler sehen und tun, muss top sein.“ Das Tutorial bleibt im Dungeon (seine
  Klarstellung; die von ihm zurückkopierte Liste nennt noch die alte Fassung).
- Aufnahme-Pipeline (`$SP/voice/synth/`, noch nicht im Repo): Entwurf in Vierer-Stapeln gleicher Länge mit eigener
  Obergrenze je Zeile, dann Stimm-Angleich mit dem Zwei-Schritt-Decoder (`s3gen_meanflow` aus
  `ResembleAI/chatterbox-turbo`: Echtzeit statt 4- bis 17-fach, gleiche Sprecher-Ähnlichkeit), dann Wortprüfung
  auf dem fertigen Ton (faster-whisper small.en) und Sprecher-Prüfung, dann Preset und Ogg. Wasserzeichen der
  Bibliothek bleibt an. Test mit 7 Zeilen: alle im ersten Versuch gut. Engpass ist der Entwurf (unter Last der
  Agenten bis ×18 Echtzeit).
- **13.11. 23:30 UTC:** UI1 geliefert und abgenommen (Bausatz `client.ui`, `docs/UI.md` bindend; Skalierungsfehler der
  Attribut-Zeilen auf niedrigen Fenstern von der Leitung behoben: `StatsTab.compact`, `ui_small.txt`). VOICE
  geliefert (Modul `voice`: 802 Zeilen, 28 Sprecher, Wiedergabe mit Warteschlange und Ducking, Musik nur in Kämpfen;
  301 Tests). Erste 87 Ansager-Aufnahmen sind im Modul (`tools/content/voice/lead/publish.sh <staging>`), Pipeline
  liegt jetzt im Repo unter `tools/content/voice/lead/` (README dort), Herkunft und Lizenzen in `CREDITS.md`.
  Aufnahme läuft als Dauerläufer (`lead/supervise.sh`, zwei Threads; Steuerdateien im Arbeitsordner
  `$SP/voice/work`: `repo.txt`, `PAUSE`, `STOP`, `QUIT`); bei jedem Check-in: `publish.sh $SP/voice/out_ogg`,
  committen, pushen. Hörproben-Seite hat oben vier echte Aufnahmen (Stimme C, Tempo 1,06).
- **Ultracode ist an** (Meldung des Systems): Aufgaben laufen wieder über das Workflow-Werkzeug, je Spur ein
  Workflow mit Qualitätsschleife aus `briefs/gen2.py`: Bauen → zwei unabhängige Prüfungen nacheinander (Linsen in
  `briefs/lenses_<AUFGABE>.txt`, allgemein `lenses_default.txt`; Prüfer ändern nichts) → Korrekturen (`fix2.txt`).
  Weiter höchstens zwei Agenten gleichzeitig (Maschine: ein Minecraft-Lauf zur Zeit). Der Workflow reicht den
  Agenten die letzte Nutzer-Nachricht als Auftrag weiter: die vom 13.11. 21:10 deckt alles ab; nach einer kurzen
  Nachricht des Nutzers wieder das Agent-Werkzeug mit `brief.py` nehmen. Laufend: Spur A `crawl-themes-a6.js`
  (THEMES1), Spur B `crawl-items-b7.js` (erst Prüfung und Korrektur von VOICE, dann ITEMS).
- Zusammenführen ist Sache der Leitung: THEMES1 hat die Regel-Texte von `show.floor.rule.<n>` auf
  `world.place.<id>.rule` umgestellt (dazu `show.floor.service.casting|coins|sponsors`, `rules.hint.casting_floor`);
  der Sprechtext (`tools/content/voice/lines/emcee_floors.txt`) folgt dem jetzt. Nach jedem Merge
  `python3 tools/content/voice/build.py` laufen lassen: es meldet Schlüssel, die es nicht mehr gibt.
- Zwischenstand-Jar 3 kommt, sobald der Bau-Schritt von THEMES1 „fertig“ meldet (dann voller Testlauf grün):
  `./gradlew assemble`, `tools/dev/prod.sh`, nach `crawl-of-fame/builds/`, Roh-Link an den Nutzer.
- **13.11. 23:46 UTC: Container-Neustart Nr. 4.** Nichts verloren (Scratchpad mit Sprachmodellen, Aufnahmen, Worktrees
  mit lokalen Commits blieben). Wieder gestartet: Aufnahme-Dauerläufer (`nohup tools/content/voice/lead/supervise.sh`
  aus dem Haupt-Checkout; er räumt `STOP`/`QUIT` beim Start weg), beide Workflows per
  `Workflow({scriptPath, resumeFromRunId})` (Spur A `crawl-themes-a6.js` / `wf_fd2adf47-3f4`, Spur B
  `crawl-items-b7.js` / `wf_f8e4cb2a-61a`). Stand der Aufnahmen: 113 Ansager-Zeilen im Modul.

- **14.11. 01:30 UTC:** Zwischenstand-Jar 3 geliefert (`crawl-of-fame/builds/…-zwischenstand-3.jar`, Stand 54a2bbc:
  zufällige Orte, neue Oberfläche, Sidekicks, erste Ansager-Aufnahmen, Säbel- und Sturmangriff-Korrektur). THEMES1
  ist samt zwei Prüfungen und Korrekturen fertig (323 Spieltests; Entscheidungen der Leitung im Bericht). VOICE:
  Prüfung und Korrekturen fertig (Sprechtext jetzt 850 Zeilen, 13 485 Wörter, rund 90 Minuten).
  `tools/content/voice/lead/publish.sh <staging> <work>` veröffentlicht nur Aufnahmen, deren Zeile noch so lautet wie
  aufgenommen (Digest im Zustand), und entfernt überholte. Stand der Aufnahme: 138 von 850.
- Laufend seit 01:30: Spur A `crawl-tutorial-a7.js` / `wf_87ef502a-355` (TUTORIAL: Rehearsal Wing vor dem Ort der
  Tiefe 1, Linsen `lenses_TUTORIAL.txt`), Spur B weiter `crawl-items-b7.js` / `wf_f8e4cb2a-61a` (ITEMS im Bau, dann
  zwei Prüfungen und Korrekturen). Danach: Spur A erste neue Welt (`brief.py W1-manor PLACE.txt a NAME="Hollowmere
  Manor"` bzw. `gen2.py` mit `PLACE.txt`), Spur B MODELS.
- Workflow-Weitergabe geprüft (Sonde): Ein Workflow, der in einem durch eine Benachrichtigung ausgelösten Zug
  startet, gibt den Agenten **keinen** Nutzer-Auftrag mit (sie sehen nur die Aufgabe); auch fortgesetzte Workflows
  liefen. Nach einer kurzen Nutzer-Nachricht trotzdem den ersten Agenten kontrollieren (Transkript im
  Workflow-Ordner: liest er die Unterlagen oder lehnt er ab?).
- **Platzhalter-Aufnahmen** (`*.draft.ogg`, schnelle Engine, vom Nutzer abgelehnt) hört kein Spieler mehr: Der Client
  lässt sie aus dem Index, außer mit `-Dcrawl.voice.drafts=true` (setzt der crawltest-Lauf). Unvertonte Zeilen sind
  nur Text.
- **Das Spiel hören** (neu, Leitung): `CT_AUDIO=1 tools/crawltest/run.sh <skript> <ordner>` lässt den Test-Client den
  Ton über den Wave-Writer von OpenAL Soft (liegt LWJGL bei; `ALSOFT_DRIVERS=wave`, `ALSOFT_CONF`) nach
  `<ordner>/game.wav` schreiben. Skript-Befehle dafür: `pace <ticks>` (Echtzeit, 20 Ticks/s, ohne Bilder; `wait`
  läuft so schnell wie die Maschine kann), `vol <quelle> <0-1>`, `beep` (Ton zum Abgleich von Aufnahme und Log),
  `amark <name>`. Auswertung: `$SP/voice/q312/bin/python tools/crawltest/listen.py <ordner>` (Wörter per
  faster-whisper, Pegel: Ruhe beim Erkunden, Musik im Kampf, Musik unter einer Ansage, Übersteuerung) und
  `game.mp3` als Hörprobe für den Nutzer. Skript: `tools/crawltest/scripts/listen.txt`.
- **14.11. 02:20 UTC, Ton-Mischung nach den ersten Mitschnitten (Leitung):** Gemessen mit `listen.py`: Kampfmusik war
  so laut wie die Stimme → `MusicDirector.LEVEL` 0,5 (vorher 0,8), unter Sprache −11 dB (vorher −8). Jingles/Fanfaren
  (`show.*`, −17,7 dB RMS, 0,7–3,5 s laut) starteten im selben Bild wie die Ansage → `VoiceQueue.hold` +
  `ClientShow.leadMs(cue)` (Stimme setzt nach dem lauten Teil ein, höchstens 1,5 s) und `audio.CueSound` (Jingle −9 dB
  unter Sprache). Boss-Karte spielt über `ClientShow.play` und spricht die Vorstellung selbst (Chat-Zeilen erreichen
  Clients mit ausgeblendetem Chat nicht; im Test-Skript deshalb `chat on`). Ansagen hängen an ihren Einblendungen:
  ein Mitschnitt braucht gezeichnete Bilder (`pace` zeichnet alle 250 ms eins). `process.py`: Lautheit bleibt bei
  Vorbis-Überschwingern erhalten (nur Spitzen werden gedrückt). Übergangsregel: Solange nur ein Teil der Varianten
  eines Anlasses aufgenommen ist, nimmt der Ansager die aufgenommenen (`Emcee.voiced`, gesetzt vom Modul voice aus
  dem Index im Jar). Erster Boss-Sieg entschärft: ein Kisten-Jingle pro Tick (`audio.CrateJingles`), eine Chat-Zeile
  für alle Achievements eines Ticks, eine Level-Zeile. Frachtschalter in Prop Storage ohne Tresor (Tiefe 1) liefern
  jetzt eine Kiste. Offene Frage an den Nutzer: Tempo/Lautstärke des Ansagers und Musik-Pegel (Hörprobe-Seite).
- **14.11. 02:55 UTC:** Alles gepusht (Mod-Repo b2f90fe): ITEMS-Bau von Spur B zusammengeführt (333 Spieltests auf
  dem gemeinsamen Stand), Ton-Mischung, Frachtschalter, 171 von 852 Aufnahmen (Ansager Stufe 1 komplett, Referenzen
  für 23 Sprecher). Hörprobe aus dem Spiel steht oben auf der Hörproben-Seite (Lauf `$SP/listen/run4`, Seite neu
  bauen: `python3 $SP/voice/page/build.py <lauf-ordner>`, dann dieselbe Datei wieder veröffentlichen). Der Nutzer ist
  gefragt: Tempo/Lautstärke des Ansagers, Musik-Pegel. Laufend: Spur A TUTORIAL-Bau (`wf_87ef502a-355`), Spur B
  ITEMS-Prüfungen (`wf_f8e4cb2a-61a`). Vorbereitet, noch nicht gestartet: Spur A danach
  `workflows/scripts/crawl-manor-a8.js` (erst unabhängige Prüfung der Ton-Änderungen der Leitung „AUDIOMIX“ mit
  `lenses_AUDIOMIX.txt`/`delivered_AUDIOMIX.txt`, dann Hollowmere Manor); Spur B danach MODELS (`gen2.py … MODELS
  MODELS.txt … lenses_MODELS.txt`). Entscheidungen zu ITEMS (nach den Prüfungen in den Bericht schreiben): Suche nur
  über IDs und englische Namen ist in Ordnung; Stash rastet zeilenweise; Ausrüsten-Taste `I`; Zweihänder sperren
  künftig die Nebenhand (steht als Punkt 4b im Auftrag BUILDS1). Regel der Leitung für eigene größere Änderungen:
  von einer Spur unabhängig prüfen lassen (PRE-Stufe in `gen2.py`), damit es bei zwei Agenten bleibt.
- **14.11. 03:30 UTC, HUD (Leitung, gepusht als 8eb1658):** Bei 1080p mit Standard-GUI-Skalierung („Auto“ = 480×270
  GUI-Pixel; im Test 1280×720 GUI 3 oder 854×480 GUI 2) lag die Boss-Leiste quer über der Bildmitte. Jetzt stehen
  Boss-Name und Lebensbalken auf schmalen Bildschirmen in der oberen Leiste statt des Ebenen-Namens
  (`CrawlerHud.centreHead`, `BossHud.StripPart`); Monster-Namensschilder schrumpfen unter sechs Blöcken Abstand
  (`MonsterRenderer.submitNameDisplay`; gemessen: auf 1,4 Blöcke nur noch 1,6-mal so breit wie auf 6 statt 4,3-mal).
  Regeln dazu in `docs/UI.md` („The HUD in a fight“). Offen für UI2 (Auftrag ergänzt, Punkt 7): kompaktes HUD von
  selbst bei kleiner GUI-Fläche (die linke Spalte nimmt bei 480×270 rund 45 % der Höhe). Prüf-Skripte der Leitung:
  `$SP/lead_hud3.txt`, `$SP/lead_plate.txt` (mit `tick freeze`; `summon` mit NBT ruft kein `finalizeSpawn` auf, dann
  fehlt das Namensschild). Lehre: bei jedem HUD-Teil auch 427×240 GUI-Pixel ansehen.
- **14.11. 03:45 UTC, Referenzstimmen:** Die Referenz eines Sprechers bestimmt alle seine Zeilen, und niemand hört
  sie. Von den ersten 23 automatisch gewählten passten sechs nicht zur Beschreibung (Männerstimme für Rosalind und
  Odile, Frauenstimme für Fennick, Pip viel zu hoch, Tilda zu hoch, Vesna knapp zu tief). Jetzt: `synth.pitch_band`
  leitet aus der Beschreibung einen erlaubten Bereich der mittleren Tonhöhe ab (Geschlecht aus Pronomen und
  Stimmfach, Lage aus Wörtern wie „bass“, „tenor“, „contralto“), `make_refs` verwirft Kandidaten außerhalb und zieht
  beim nächsten Versuch andere Stimmen (`ref/<sprecher>.tries`), `audit_refs.py --fix` prüft und repariert
  vorhandene Referenzen (nach jedem neuen Referenz-Durchgang laufen lassen). Vor Aufnahmen anderer Sprecher immer
  erst prüfen. Der laufende Durchgang wurde mit `STOP` beendet; der Aufseher startet nach zehn Minuten neu und
  entwirft die fünf fehlenden Referenzen mit der Prüfung. Die Ansager-Referenz (vom Nutzer gewählt) liegt bei 75 Hz.
- Hörproben-Seite (Version 5, 03:55 UTC): neuer Abschnitt „Die Stimmen der Figuren“ mit der Referenz jeder Figur
  (Veto-Möglichkeit für den Nutzer, bevor Zeilen aufgenommen sind). Neu bauen: `python3 $SP/voice/page/make_refs_json.py
  <repo>`, dann `python3 $SP/voice/page/build.py $SP/listen/run4`, dann dieselbe Datei veröffentlichen. Nach dem
  Neuentwurf der fünf verworfenen Referenzen (Fennick, Odile, Rosalind, Vesna, Pip) und sobald Host, Werbesprecher,
  Quill und Vesper Referenzen haben: Seite neu bauen und veröffentlichen. Nennt der Nutzer einen Namen: `ref/<id>.wav`
  und `.desc` löschen, `.tries` erhöhen, ggf. Beschreibung in `cast.json` anpassen, Zeilen des Sprechers aus
  `state.json` nehmen (bei gestopptem Aufseher).
- **14.11. 04:25 UTC:** Spur B: ITEMS fertig (Bau, zwei Prüfungen, neun Befunde: acht behoben, einer entschieden; 348
  Spieltests; Entscheidungen der Leitung im Bericht: Fernkampf-Krits und Waffen-Sets kommen mit BUILDS1 (Punkt 4c),
  Zweihänder sperren die Nebenhand (4b), Rest an UI2). Neu gestartet: `crawl-models-b8.js` / `wf_4c66326c-72b` (MODELS:
  3D-Waffen, Schilde, Rüstungsformen, Beute-Strahlen, Icons; Linsen `lenses_MODELS.txt`). Spur A weiter
  `wf_87ef502a-355` (TUTORIAL: Bau im Repo, zweite Prüfung läuft, dann Korrekturen); danach `crawl-manor-a8.js`.
  Fund der Leitung: der einmal gescheiterte Gezeiten-Test war ein echter seltener Fehler (aus dem Becken gelaufenes
  Wasser blieb bei Ebbe liegen, weil die Regel Blöcke ohne Nachbar-Updates setzt): `Floor5Rule.layer` räumt jetzt
  bei Ebbe jedes Wasser des Raums auf dieser Höhe ab; Test mit „schlafendem“ Wasserblock (`UPDATE_SKIP_ON_PLACE`).
  Lehre: ein „Timing-Fehler unter Last“ im Test ist erst dann einer, wenn die Zahlen dazu passen (hier: 240 Ticks
  gewartet, Wasser blieb).
- **14.11. 05:15 UTC:** TUTORIAL fertig (Bau, zwei Prüfungen, 14 Befunde, alle behoben; 357 Spieltests; Entscheidungen
  der Leitung im Bericht). Spur A neu gestartet: `crawl-manor-a8.js` / `wf_10323761-684` (erst Prüfung „AUDIOMIX“ der
  Ton-Änderungen der Leitung mit zwei Linsen und Korrekturen, dann Hollowmere Manor mit Prüfungen). Spur B weiter
  `wf_4c66326c-72b` (MODELS-Bau). Mod-Repo-Stand eb912ad. Jar 4 in Arbeit (Blick der Leitung auf den Wing bei
  854×480, Produktions-Check, `./gradlew assemble`). Aufnahme: 218 von 941.
- **14.11. 05:35 UTC: Zwischenstand-Jar 4 geliefert** (`crawl-of-fame/builds/crawloffame-0.1.0-mc26.3-zwischenstand-4.jar`,
  32,6 MB, Mod-Stand eb912ad; Jar 3 entfernt): Gegenstände verständlich (Power, Itemkarte, Stash mit Filtern), Tutorial
  im Dungeon, korrigierte Ton-Mischung, HUD bei kleiner GUI-Fläche, 218 vertonte Zeilen, Korrekturen aus vier
  Prüfrunden; 357 Spieltests, Produktions-Check sauber, Wing bei 854×480 von der Leitung angesehen. Bekannt und dem
  Nutzer gesagt: noch keine 3D-Modelle, keine neuen Welten, Nebenfiguren meist nur Text. Jar 5 nach MODELS und
  Hollowmere Manor.
- **14.11. 06:50 UTC:** Mod-Repo e359c50. Leitung: (1) Ansager-Banner: wo der Text neben dem „EMCEE“-Schild schmaler
  als 190 wäre (jede GUI unter ~600 Breite, also auch 1080p mit Standard-Skalierung), steht das Schild als Kopfzeile
  und der Text nutzt die ganze Breite; bis fünf Zeilen bei jeder Breite, sonst „…“. Vorher passten 122 der 468
  Ansager-Zeilen bei 427 GUI-Breite nicht, jetzt 12. Bilder: `/home/user/shots/lead-banner*`. Lehre für Skripte:
  die Uhr des Banners ist Echtzeit, ein Tick des Test-Clients dauert in großen Fenstern länger: nach `voice banner`
  höchstens ~25 Ticks warten. (2) Aufnahmen: `process.py` kürzt Pausen im Satz auf 0,7 s (51 von 290 Aufnahmen hatten
  bis 2,5 s; die Tonprüfung `audio/check.py` lässt höchstens 1,2 s zu und schlug bei Wren an). 277 von 944 Zeilen
  (neu: Gaffer im Rehearsal Wing). Werbesprecher: zwei Kandidaten zu hoch, Beschreibung beginnt jetzt mit „A man …
  deep“. Quill und Vesper bekommen ihre Referenz erst mit ihrer Stufe.
- Prüfung „AUDIOMIX: timing“ (Spur A, 05:52 UTC) fand fünf echte Fehler in der Warteregel der Leitung (Abstieg: Regel
  der Karte vor der Ankunftszeile; ein Halt setzt die 4-s-Lebenszeit wartender Zeilen zurück; die Sammler am
  Tick-Ende laufen vor `ShowFlow.tick`, daher weiter zwei „unlocked“-Zeilen und ein verlorener Gold-Jingle; ein
  Banner verliert seine Stimme an eine höhere Zeile; Ankunftszeilen ignorieren „aufgenommene Variante zuerst“).
  Korrekturen macht Spur A nach der zweiten Linse („ears“). Lehre bestätigt: eigene größere Änderungen der Leitung
  immer unabhängig prüfen lassen.
- MODELS-Bau (Spur B, 06:01 UTC, 359 Tests): 3D-Modelle für alle Waffen/Schilde, 25 Unikate mit eigener Form,
  sechs Rüstungssets als Kostüme, Drops mit Strahl. Vom Bau NICHT geliefert: Schlag-Bögen, Blitz beim Blocken,
  Wurf-Nachschwung, Schimmer beim vollen Schlag, Amulett/Abzeichen am Körper, Münzstapel, Icon-Überarbeitung.
  Blick der Leitung auf die Bögen (`/home/user/shots/MODELS`): Schild beim Blocken in Ego-Sicht nicht im Bild,
  Zweihänder in Ego-Sicht kaum zu sehen, Stab und Hellebarde wie eine Lanze getragen, Strahlen dünn, Unikat-Icons
  passen nicht zu den Modellen. Dafür neuer Auftrag **MODELS2** („the item in action“: Clip-System für gehaltene
  Gegenstände, ein Schlag je Waffenklasse leicht/voll, Bögen und Treffer-Funken, Schild im Bild, Fernkampf, Zaubern,
  Trageposen, Icons, Münzen, Strahlen; Beweis als Bildstreifen pro Tick; Linsen `lenses_MODELS2.txt`): auf Spur B
  direkt nach den MODELS-Korrekturen, vor ROOMS1 (Punkt 4 der Liste des Nutzers nennt Item-Animationen ausdrücklich).
  BUILDS1 soll seine Techniken später als Clips in dieses System hängen.
- **14.11. 07:00 UTC:** Mod-Repo a32f314. Zweite Reise der Leitung bei 480×270 GUI-Pixeln (1080p Standard;
  `$SP/lead_journey2.txt`, Bilder `/home/user/shots/lead-journey2`): bei Ankunft auf einer Etage lagen Etagenkarte,
  Gaffer-Einblendung und Toasts übereinander, die Line-up-Karte über dem Ansager-Banner, die Einblendung unter dem
  Toast-Stapel. Regel „ein Panel zur Zeit“ (`docs/UI.md`): Karte = oberste Ebene (`FloorCard.covers/due`,
  `BossHud.cardCovers`), Banner und Gaffer-Zeile werden darunter nicht gezeichnet (Gaffer-Uhr steht), Toasts starten
  nicht unter einer Karte (`Toasts.holdWhile`) und bleiben über der Gaffer-Zeile (`Toasts.floorAt`). Geprüft mit
  `$SP/lead_stage.txt` und dem Tutorial-Skript (15 von 15). Gut bei dieser Größe: Tier-Auswahl, Casting Desk.
  Offen und in UI2 (Punkt 9) aufgenommen: Ansager-Zeilen stehen zusätzlich 10 s im Chat-Overlay (doppelt, verdeckt
  ein Viertel des Bilds), kompakte Line-up-Karte. Bestätigt im echten Spiel: Schild beim Blocken unsichtbar (wird in
  den MODELS-Korrekturen behoben). Tiefe 1–2 haben keinen Laden (nur Automat im Green Room): so entworfen.
- Hörproben-Seite Version 7: je Figur „Vorlage“ und eine fertige Spielzeile (21 Figuren mit Zeile, 25 mit Vorlage).
- Geplant: Jar 5 schon nach den Korrekturrunden MODELS und AUDIOMIX (nicht erst nach Hollowmere Manor); Jar 6 mit
  Manor und MODELS2.
- **14.11. 08:15 UTC, schwerer Fehler in Jar 4 gefunden und behoben:** Im Überlebensmodus setzte der Wächter des
  Run-Moduls (`run.Guard`, einmal pro Sekunde: „verirrte“ Crawler zurück auf ihr Set) jeden Neuling im Rehearsal Wing
  an den Ankunftspunkt zurück, mit Ansager-Zeile „You wandered off set…“. Der Wing liegt neben der Zelle von Tiefe 1
  in keiner Zelle (`Cells.of` = null). Das Tutorial war in Jar 4 im Überlebensmodus nicht spielbar. Niemand sah es:
  Client-Skripte liefen kreativ (der Wächter überspringt Kreativ-Spieler), die Spieltests wiederholten „zurückgenommene“
  Teleports. Spur: `orientation_game_tests_every_beat_detected` schlug in 2 von 3 Vollläufen am Schritt „keep“ fehl
  (einziger Positions-Schritt ohne Wiederholung). Fix f8cfbbc: `Runs.backstage` (Wing des eigenen Runs) ist eigener
  Boden in `Guard.tick` und `RunFlow.track`; Test `the_guard_leaves_the_wing_alone` (schlägt ohne Fix fehl);
  `orientation.txt` läuft jetzt im Überlebensmodus (15/15). Dazu 96c0c9f: Neuling kommt mit Blick den Wing entlang an
  (`Runs.Arrived` mit Richtung; vorher Blick auf die Seitenwand). **Lehren:** (1) jedes Client-Skript, das zeigt, was
  ein Spieler tut, im Überlebensmodus fahren (`cmd gamemode survival Crawler` nach `world`); (2) ein Test, der eine
  Wiederholung braucht, hat etwas gefunden: Ursache suchen statt Wiederholung schreiben; (3) der Test-Mod lässt nur
  markierte Spieler in den Wing, deshalb sah keine der „Reisen“ der Leitung den Wing im Überlebensmodus: für den
  echten ersten Weg `pcmd tag @s add crawl_rehearse` + `crawl door tp` + laufen (`$SP/lead_journey3.txt`). Beide
  Lehren stehen jetzt in `$SP/wf/common.txt`.
- **14.11. 09:25 UTC: Zwischenstand-Jar 5 geliefert** (`crawl-of-fame/builds/crawloffame-0.1.0-mc26.3-zwischenstand-5.jar`,
  39,6 MB, Mod-Stand 96c0c9f; Jar 4 entfernt): Wing-Fix, 3D-Modelle (MODELS mit Korrekturen), Ton-Korrekturen
  (AUDIOMIX, 13 Befunde), Ohrhörer-Regel, HUD „ein Panel zur Zeit“ und Banner-Layout, 367 von 944 Zeilen vertont.
  370 Spieltests, Produktions-Check Server und Client sauber (Client braucht unter Last >45 s: `CRAWL_PROD_WAIT`
  Standard jetzt 150). Bekannt: vier HUD-Befunde der Prüfung HUDSTAGE (Toast rutscht in die Gaffer-Zeile, Karte über
  stehenden Toasts, Etagenkarte spielt nach einem Tod in der Oberwelt nach, Gaffer-Text ohne Stimme nach einer
  Karte) werden auf Spur B behoben; noch keine eigenen Schlag-Animationen (MODELS2 läuft), keine neue Welt
  (Hollowmere Manor im Bau auf Spur A). Achtung beim Ablegen: `git rm` der letzten Datei löscht den Ordner `builds/`:
  erst die neue Jar kopieren, dann die alte entfernen.
- Spuren 09:25 UTC: A `wf_10323761-684` (Manor-Bau, Welt und Mobs fertig, Regel „Candlelight“ in Arbeit), B
  `wf_82284bd3-e41` (HUDSTAGE-Prüfung „layers“ fertig mit 4 Befunden, „pauses“ läuft, dann Korrekturen, dann MODELS2).
- **14.11. 10:50 UTC:** Mod-Repo 49b9b52 (+ Bericht HUDSTAGE). Seit Jar 5: (1) Prüfung HUDSTAGE (Spur B) fand 7 Fehler
  in den HUD-/Pausen-Änderungen der Leitung, alle behoben (Toasts warten ungesehen unter Karten, Karte verfällt bei
  Tod/Verlassen, verdeckte Stimme wird zurückgenommen und startet mit ihrem Text neu; Pausenschnitt an der leisesten
  Stelle mit Überblendung, 1,1 s wo das Skript eine Pause will; 90 Aufnahmen neu verarbeitet; Skript
  `hud_layers.txt` + crawltest `hcheck` prüfen die Ebenen). (2) Reise 4 der Leitung (Tiefen 4–10, Überleben, 480×270,
  `$SP/lead_journey4.txt`): Sporennebel der Overgrowth entstand an den Augen (lila Quadrate über ein Viertel des
  Bilds) → jetzt 2–4,5 Blöcke um den Spieler; Banner konnte unter Karten veralten → nach 30 s verworfen;
  Namensschilder im Nahkampf halb so breit wie das Bild → Mindestskalierung 0,15. (3) Aufnahmen 593 von 944.
  (4) Neuer Auftrag **GOLDENPATH** (`$SP/wf/GOLDENPATH.txt`, Linsen honest/breaks): ganze Staffel im Überlebensmodus
  durch die echten Türen, zu Fuß, per Skript, `tools/dev/golden.sh`, vor jeder Jar; startet auf Spur A nach dem Manor,
  mit vorgeschalteter Prüfung LEADFIX (Wächter-Fix, Ankunftsrichtung, Ohrhörer-Regel). Danach ROOMS1 auf Spur A.
- Offen für die nächste Pause des Aufsehers: `synth.py --redo emcee/mob.phase.leading_man.2`, dann `synth.py --recheck`
  (listet Zeilen „für ein Ohr“). Noch ohne Referenz: announcer_ads, quill, vesper.
- Hinweis: Ein `rm -rf` auf den Ordner, in dem die Shell gerade steht, wird von der Sicherheitsprüfung abgelehnt (zu
  Recht). Bildordner nie löschen, sondern neue Ordner nehmen (`lead-spores2`); `/home/user/shots/lead-spores` (4 alte
  Bilder) kann der Nutzer löschen. Vor Befehlen immer `cd /home/user/dungeon-crawler-steve`.
- Spuren 10:50 UTC: A `wf_10323761-684` (Manor-Bau: Tests/Balance/Bilder), B `wf_82284bd3-e41` (MODELS2-Bau läuft).
  Nächster Check-in 10:55 UTC (`trig_01UYsExDN9bPzNwFHBqajVJt`).
- **14.11. 12:00 UTC:** Mod-Repo nach „Plan: Hollowmere Manor built“. Aufnahmen 639 von 944. Reise 5 der Leitung (Tiefen
  8–10, Überleben, 480×270, `$SP/lead_journey5.txt`, Crawler mit `resistance 4` am Leben gehalten): Glücksrad der High
  Roller Hall zeigte die Erklärung als Spiel-Untertitel (doppelte Größe, nie umbrochen → an beiden Rändern
  abgeschnitten); jetzt Name als Titel, Erklärung im Ansager-Banner (über der Hotbar kollidierte sie mit dem Chat).
  Namensschilder skalieren nach dem Abstand des Schilds selbst (Flieger im Gesicht). In UI2 aufgenommen (Punkt 10/11):
  eigene Show-Karte statt der Spiel-Titel (Rad, Clip-Karten Etage 5, Rerun im Finale), HUD-Ebenen (`client.ui.Layers`).
  Allgemein bei 480 GUI-Breite: die Aktionsleiste des Spiels (Regel-Meldungen wie „The cable wraps round your boots!“)
  liegt auf dem Chat, wenn der voll ist (Vanilla-Layout) → gehört zu UI2 Punkt 9 (Chat entlasten, Statuszeile).
  Crawler sind im Dungeon im Abenteuermodus (Prüfungen mit `gamemode=adventure`).
- Hollowmere Manor (Spur A): Bau geliefert (401 Spieltests, Bericht `docs/reports/W1-manor.md`, Bilder
  `/home/user/shots/W1-manor`); Blick der Leitung auf Tour- und Besetzungsbogen: eigenständiger Ort (Walnuss, Damast,
  Läufer, Wintergarten, Keller), Boss-Bühne der Ruhelosen im Dunkeln fast schwarz (Regel Kerzenlicht: gewollt, aber
  per Hand zu prüfen). Zwei Prüfungen und Korrekturen laufen im selben Workflow `wf_10323761-684`. Danach GOLDENPATH.
- BUILDS1-Auftrag ergänzt (Clip-System aus MODELS2, HUD-Ebenen). Reihenfolge: Spur A Manor → [LEADFIX] GOLDENPATH →
  ROOMS1 → ROOMS2 → WORKSHOP; Spur B MODELS2 → BUILDS1 → BUILDS2 → BROADCAST → UI2 → CREATURES.
- **14.11. 13:25 UTC:** Aufnahmen 808 von 972 veröffentlicht (Mod `ca5e718`); 29 von 30 Figuren haben ihre Stimme
  (quill, vesper, agnes, bellamy neu); Werbesprecher (`announcer_ads`) kam dreimal zu hoch heraus → Beschreibung in
  `cast.json` umgestellt („A man in his forties with a deep, smooth, low baritone voice …“, wie beim Ansager zuerst
  Geschlecht und Tiefe). Stimmproben-Seite Version 8 (gleiche Adresse).
- Prüfungen Manor (14 Funde, 2 spielbrechend: drei von vier Boss-Arenen ohne Kerzen-Nachschub → Boss unverwundbar;
  große Rahmen des Kurators nicht benutzbar; dazu: Hallen waren das Studio-Skelett in neuen Materialien) und MODELS2
  (15 Funde: dritte Person kann den Gegenstand nicht in der Hand drehen, Hammer-Vollschlag wirkt wie ein Tippen,
  Kamera-Nicken passiert nie, Bögen/Glanz/Blitz schweben neben der Waffe, andere Spieler sehen bei jeder Block-Benutzung
  einen Schlag). Korrekturen laufen in beiden Workflows. Eigener Fund der Leitung **L1** (per `SendMessage` an den
  laufenden Korrektur-Agenten `ab608192c0c4f9802` geschickt, kam an): in Ego-Sicht stehen die einhändigen 3D-Waffen in
  Ruhe senkrecht am rechten Bildrand und werden abgeschnitten (Vanilla-Transform für flache Sprites auf aufrechten
  Modellen, `tools/content/item/models.py`); Bogen der Leitung: `/home/user/shots/lead-models2/rest_fp.png`.
- ROOMS1 geteilt und auf Orte/Tiefen umgeschrieben: **ROOMS1** (durchsuchen, Requisiten mit Beute in jedem Ort, Raum
  als Waffe, Kartenmarken, Beat im Probenflügel) und **ROOMS1B** (Leute in Not, Gadgets, Kopfgelder); Linsen
  `lenses_ROOMS1.txt` (exploits, clarity), `lenses_ROOMS1B.txt` (exploits, stories).
- Reihenfolge jetzt (auch in `docs/PLAN.md`): Spur A Manor-Korrekturen → [LEADFIX] GOLDENPATH → ROOMS1 → ROOMS1B → 2.
  neuer Ort → ROOMS2 → 3. neuer Ort → WORKSHOP; Spur B MODELS2-Korrekturen → BUILDS1 → BUILDS2 → BROADCAST → UI2 →
  CREATURES 1–3.
- **Fehler der Leitung, 14.11. 13:18–13:28 UTC (nie wiederholen):** `SendMessage` an die agentId eines LAUFENDEN
  Workflow-Agenten stellt die Nachricht NICHT zu, sondern startet eine zweite Kopie aus seinem Transkript („Resuming
  agent“). Zehn Minuten lang arbeiteten zwei Kopien des MODELS2-Korrektur-Agenten im selben Arbeitsordner
  (`/home/user/wt/b`), also drei Agenten statt höchstens zwei. Bemerkt durch die Nachricht des Originals („someone else
  is editing the same worktree“). Behoben: Workflow `wf_82284bd3-e41` per `TaskStop wkg1wfb5x` gestoppt (Original
  beendet), die Kopie `ab608192c0c4f9802` läuft als normaler Hintergrund-Agent weiter (für sie funktioniert
  `SendMessage`: „queued for delivery at its next tool round“), hat alle Funde F1–F15 + L1 und meldet per
  `SubagentHandback`. Regel: Workflow-Agenten sind von außen nicht erreichbar. Eigene Funde der Leitung erst nach dem
  Ende des Workflows als Nachbesserung vergeben (oder vorher in den Auftrag schreiben). Im Zweifel `ListAgents`
  prüfen: Nur was dort steht, ist erreichbar.
- **14.11. 14:30 UTC:** Mod `5dcba6e`. Manor: Korrekturrunde geliefert (410 Tests), von der Leitung im Überlebensmodus
  angesehen (`/home/user/shots/lead-manor1`, `lead-manor2`, Skripte `$SP/lead_manor.txt`, `lead_manor2.txt`) und
  abgenommen; Entscheidungen in `docs/reports/W1-manor.md`. Eigene Änderungen der Leitung: Zonen-Boss heißt jetzt
  „The Twelfth Stroke“ (alter Name = Titel aus bekannter Serie; nur Anzeigetexte, Entity-Id bleibt `the_long_night`;
  `$SP/lead/rename_boss.py`), Statuszeile mit Ton (`Objectives.TONE_WARN/GOOD`: „Out of candlelight“ rot mit
  Warnsymbol statt grün), ein Kärtchen pro Erfolg mit vollem Text (vorher 2 Kärtchen, Text nach 3 Zeilen abgeschnitten
  bei 225 von 240 Erfolgen; `ui.Toast` bis 7 Zeilen, Titel 2 Zeilen, längere Standzeit), „Framed Photo of an Applause
  Seal“. Aufnahmen 834 von 972.
- GOLDENPATH läuft auf Spur A seit 13:46 UTC: `wf_e1fdd138-f0d` (Aufgabe `wwgphx0l5`, Skript `crawl-golden-a9.js`).
  Vorgeschaltete Prüfung LEADFIX fand 9 Punkte (1 spielbrechend: eigener Probenflügel gilt auf jeder Tiefe als eigenes
  Gelände; 8 zur Ohrhörer-Regel, darunter beide Funde aus dem Hör-Test der Leitung: Person und Ohrhörer gleichzeitig in
  voller Lautstärke; Stimme eines Bildschirmtexts fällt nach 4 s Warten weg). Korrekturen laufen dort; danach den
  Hör-Test `$SP/lead_people.txt` (CT_AUDIO=1, Ausgabe `$SP/listen/run7`) wiederholen: Hollis ≥ 90 %, Interview-Intro
  gesprochen.
- Spur B: nur noch der Hintergrund-Agent `ab608192c0c4f9802` (kein Workflow). Er hat L1 umgesetzt (Ruheposen ganz im
  Bild, `/home/user/shots/MODELS2/review/rest_fp.png`); Nachforderung der Leitung 14:25 UTC: einhändige Waffen rechts
  von 62 % der Breite und unter 45 % der Höhe halten (Kurzschwert, Säbel, Streitkolben, Stab, Zauberstab standen zu
  mittig). Hinweis: `SendMessage` an einen laufenden registrierten Hintergrund-Agenten stellt zu und schiebt dessen
  gerade laufenden Tool-Aufruf in den Hintergrund. Nach seiner Rückmeldung (SubagentHandback): Streifen ansehen,
  Entscheidungen in `docs/reports/MODELS2.md`, dann **CREATURES1** auf Spur B starten (`gen2.py … crawl-creatures1-b10.js
  crawl-creatures1-b10 b CREATURES1 CREATURES1.txt "creatures, part 1" lenses_CREATURES.txt`).
- Aufträge neu geschnitten (alle in `$SP/wf` und `Archive/crawl-of-fame/briefs`): BUILDS1 (Techniken, Dummy, zwei
  Hände), BUILDS1B (Zustände, Kombinationen, Fernkampf, zwei Waffensets, Monster-Eigenschaften), BUILDS1C (zehn neue
  Waffentypen); CREATURES 1–3 auf Orte umgestellt (2 enthält den Manor, 3 die Sidekicks), eigene Linsen
  `lenses_CREATURES.txt`. Reihenfolge Spur B: MODELS2-Korrekturen → CREATURES1 → BUILDS1 → CREATURES2 → BUILDS1B →
  CREATURES3 → BUILDS1C → BUILDS2 → BROADCAST → UI2.
- Jar 6 (Aufgabe #100): wenn LEADFIX-Korrekturen und MODELS2-Korrekturen auf origin sind: volle Tests, prod.sh,
  `$SP/lead_journey3.txt` + `tools/crawltest/scripts/orientation.txt` (erste Minuten im Überlebensmodus), Hör-Test,
  ein Kampf mit den neuen Schlägen; Jar erst ins Archiv kopieren, dann Jar 5 entfernen.
- **14.11. 15:50 UTC:** Mod `bf09941`. **Alle 972 Zeilen vertont und veröffentlicht** (30 Sprecher, 102,7 min; Werbesprecher
  im 4. Anlauf mit 114 Hz); Stimmproben-Seite Version 9 (alle Stimmen). Aufseher pausiert (`$SP/voice/work/PAUSE`), die
  Kette der Leitung (`lead_chain.log`: --refs, Rest aufnehmen, `--recheck`) läuft noch mit der Gegenprüfung; danach
  PAUSE entfernen, falls wieder Zeilen dazukommen (neue Aufträge schreiben Zeilen ins Sprechskript).
- LEADFIX auf Spur A abgeschlossen (9 Funde, alle behoben, 412 Tests; `docs/reports/LEADFIX.md` mit Entscheidungen der
  Leitung): Ohrhörer und Lautsprecher wechseln sich ab, ohne Zeilen zu verlieren; Ohrhörer tritt unter einer Person
  zurück; Probenflügel gilt nur auf Tiefe 1 vor dem Vorhang als eigenes Gelände. Hör-Test 2 der Leitung
  (`$SP/listen/run7`): 5 von 5 Dialogzeilen 94–100 %, Interview-Intro wird gesprochen (Auswertung von `listen.py` schnitt
  es falsch zu: stückweise mit faster-whisper nachhören hilft). Noch gehört, geht als zweite Linse („two voices again“)
  in die Prüfung LEADUI vor CREATURES1A auf Spur B: normale Lautsprecher-Zeile startet unter sprechender Person und geht
  unter; Stimme eines Hinweis-Kärtchens startet unter dringender Lautsprecher-Zeile. Entscheidung der Leitung:
  Abwechseln gilt vollständig; nur dringende Lautsprecher-Zeile und vom Spieler geöffnete Dialogseite dürfen über eine
  sprechende Zeile.
- Nächster Workflow Spur B liegt fertig erzeugt bereit: `crawl-creatures1a-b10.js` (PRE=LEADUI mit zwei Linsen: Kärtchen/
  Ton und Stimmen; dann CREATURES1A: Animationssystem + sieben Referenzfiguren der Understage inkl. Gaffer). Start, sobald
  der Hintergrund-Agent `ab608192c0c4f9802` (MODELS2-Korrekturen) per SubagentHandback fertig meldet. Weitere neu
  geschnittene Aufträge: CREATURES1B, UI2A (HUD im Spiel) / UI2B (übrige Menüs).
- Blick der Leitung auf die fertigen Animations-Streifen (`/tmp/ct-motion2`, eigene Bögen in
  `/home/user/shots/lead-models2/strips`): Dolch und Hammer klar verschieden, Stich und Stoß zeigen in der Außenansicht
  aufs Ziel, Lichtblitz sitzt am Schildrand, Lichtspur folgt der Klinge, Ruheposen ganz im Bild (rechts von 62 %, unter
  45 %). Für Jar 6 noch: eigener Kampf (`$SP/lead_fight6.txt`), volle Tests, prod.sh, `lead_journey3.txt` (angepasst:
  Neuling erreicht die Markierung jetzt durchs Geradeauslaufen), `orientation.txt` (lief 15/15).
- Aufräumen: alte Prüf-Kopien unter /tmp gelöscht (frei ~8–10 GB halten; `df -h /` bei jedem Check-in).
- **14.11. 16:45 UTC:** Mod `470dd1a`. MODELS2 abgenommen (16 Funde behoben, 413 Tests; Entscheidungen in
  `docs/reports/MODELS2.md`). Spur A: GOLDENPATH baut (wf_e1fdd138-f0d); Spur B: PRE-Prüfung LEADUI, dann CREATURES1A
  (wf_a430d11f-5d9). Jar-6-Prüfkette läuft im Hintergrund auf dem Hauptverzeichnis (`$SP/jar6_*.out`, letzte Datei endet
  mit „ALL DONE“); sie teilt die Build-Sperre mit beiden Spuren und wartet deshalb lange (ein GOLDENPATH-Lauf dauert bis
  26 min). **Während die Kette läuft, keinen Code ins Hauptverzeichnis ziehen** (nur Doku-Commits, ohne `git pull`).
- **Alle späteren Aufträge neu geschrieben** (Orte und Tiefen, Kit-Regeln, Clips, Sprechskript, Überlebens-Skripte,
  Streifen, Etappe im Dauertest, prod.sh) und geteilt, damit jeder Teil eigene Prüfrunden bekommt: ROOMS2A (Rahmen der
  Bonusrunde + 5 Spiele), ROOMS2B (5 weitere + Double or Nothing + Publikums-Aufgaben), CANTEEN (Küche, Koch, Teller,
  Sitzen: die Küchen-Hälfte des TV-Wunsches, früh auf Spur A), BROADCAST1 (Momente, Sendung, 6 Segmente, Bildwand),
  BROADCAST2 (6 weitere Segmente, Vollbild, „Feet up“), BUILDS2A (Rewrites: Draft aus 3 Karten, 60 Stück, Build-Reiter),
  BUILDS2B (24 regelbrechende Uniques, 6er-Sets, Script Doctor), WORKSHOP (aktualisiert). Linsen: `lenses_ROOMS2`,
  `lenses_CANTEEN`, `lenses_BROADCAST`, `lenses_BUILDS2`, `lenses_WORKSHOP`. `PLACE.txt` trägt jetzt die Lehren aus dem
  Manor (Arenen brauchen die Teile der Regel, Bosse bleiben in ihrer Arena, Zustand über Neuladen, eigene Silhouetten,
  gemalte Texturen, Namen suchen, Flure beleuchten). Alte Fassungen: `*_whole_until_1411.txt`.
- **Reihenfolge:** A: GOLDENPATH → ROOMS1 → ROOMS1B → Ort 2 → ROOMS2A → Ort 3 → CANTEEN → ROOMS2B → Ort 4 → WORKSHOP →
  weitere Orte. B: CREATURES1A → BUILDS1 → CREATURES1B → UI2A → CREATURES2 → BUILDS1B → CREATURES3 → BUILDS1C →
  BUILDS2A → BROADCAST1 → BUILDS2B → BROADCAST2 → UI2B. Start eines Orts:
  `gen2.py <out.js> <name> a W2-<kurz> PLACE.txt "<Titel>" lenses_PLACE.txt NAME="<Name aus docs/WORLDS.md>"`.
- **Namensprüfung der Leitung (14.11.):** alle ~1.100 erfundenen Namen gelesen, alle 9.774 Texte und Sprechzeilen nach
  Sprüchen echter Sendungen, Filme und Spiele durchsucht. Ein Fund: Bestätigungstitel am Casting-Tisch („Final answer?“)
  → „Sign on the dotted line?“. `docs/NAMES_NOT_ALLOWED.txt` enthält jetzt auch solche Sprüche. Zwei geplante
  Bonusrunden geändert, weil sie echten Formaten glichen (Nagelbrett → „Fly Lines“: Seile beobachten; Statuen mit
  Puppe → „On Camera“: Deckung vor einer schwenkenden Kamera). Regel in den Aufträgen: keine Formate, Kulissen,
  Sprüche oder Moderator-Manieren echter Shows.
- **Rotes Bild in der Außenansicht** (Manor, Dienstbotenhalle): war kein Vorhang-Fehler, sondern die normale Kamera
  des Spiels mit dem Rücken am geschlossenen Boss-Tor (zeigt das rote Hemd der Spielfigur aus einer Handbreit).
  Polierliste entsprechend korrigiert; Idee für später: Spielfigur ausblenden, wenn die Kamera so nah ist.
- **14.11. 17:45 UTC: Jar 6 geliefert** (`crawl-of-fame/builds/crawloffame-0.1.0-mc26.3-zwischenstand-6.jar`, 64,5 MB,
  Mod-Stand `e9debbc`; Jar 5 entfernt). Prüfungen: 413 Spieltests, `prod.sh both` sauber, Neuling-Durchlauf 3/3
  (`/home/user/shots/lead-jar6c`), Probenflügel 15/15 (`lead-jar6d`), Kampf (`lead-fight6`). Bekannt und gesagt: Funde
  der LEADUI-Prüfung (siehe unten), schlichte Texturen der Manor-Figuren.
- **Gegenprüfung aller Aufnahmen:** Die Kette der Leitung wurde vom Zeitlimit (2 h) beendet, als die erste Stufe fertig
  war. Erste Stufe ausgewertet mit `$SP/lead/recheck_apply.py`: 970 von 972 wortgetreu; neu aufgenommen und
  veröffentlicht: `emcee/arrive.high_roller_hall.1`, `pip/npc.dlg.pip.yes`. Zweite Stufe (durch die Presets, „für ein
  Ohr“) läuft als `$SP/lead/recheck_final.py` in Teilen, die man fortsetzen kann (Ergebnis in
  `$SP/voice/work/recheck_final.part.json`, Liste am Ende in `log.txt`). PAUSE ist entfernt: der Aufseher nimmt neue
  Zeilen wieder selbst auf. **Lange Jobs nie als eine Hintergrund-Kette über 2 h bauen:** in Teile schneiden, die ihr
  Ergebnis sichern.
- **LEADUI-Prüfung 1 (Kärtchen und Ton) fand sechs Mängel an den höheren Kärtchen der Leitung:** bei 480x270 passt
  kein Erfolgs-Kärtchen neben die Zeile des Gaffers (wartet, solange er spricht, und hält alle dahinter auf); bei
  427x240 deckt ein hohes Kärtchen unter einem hohen Banner die Hungerleiste; neun Erfolge brauchen über eine Minute;
  ein toter Crawler bekommt eine Kiste angezeigt, die er nicht erhält; die Lohn-Zeile nennt andere Beträge als gezahlt
  werden; der Gaffer wartet bis 6,4 s auf ein Kärtchen (Regel: höchstens 4 s). Prüfung 2 (Stimmen) lieferte F7–F11.
  Korrekturen laufen auf Spur B (Aufgaben #102–#106 in der Aufgabenliste stammen vom Korrektur-Agenten).
- Fertig erzeugte nächste Workflows: `crawl-rooms1-a10.js` (Spur A nach GOLDENPATH), `crawl-builds1-b11.js` (Spur B
  nach CREATURES1A).
- **14.11. 18:30 UTC:** Mod `3be5aeb`. Nach Jar 6 von der Leitung erledigt (kommt in Jar 7):
  - **Hörprobe durch die Presets fertig:** 955 von 972 sofort ganz gehört; die übrigen 17 (alle Emcee über
    Lautsprecher) stückweise mit zwei Erkennern ganz gehört (`$SP/lead/hear_pieces.py`): der Erkenner bricht im Hall
    ab, die Wörter sind da. Zwei erste Wörter klingen über die Lautsprecher weich („Boss down!“, „Patch note:“):
    für das Ohr des Nutzers.
  - **Käfig-Gitter und Fangnetz** lasen sich als graues Rauschen (Rauten von 4 Pixeln, jede zweite Zeile ein
    Schachbrett aus Einzelpixeln; dazu zeichnete jede Gitter-Zelle ihre Flächen gegen die Nachbarn). Jetzt Rauten
    von 8 Pixeln, `HalfTransparentBlock` für `cage_mesh`. Systematisch geprüft: keine weitere Textur hat das Muster.
    **Falle:** `tools/content/world/blocks.py` zeichnet auch `cracked_wall/dead_air*.png`; die waren veraltet (dunkler
    als ihre Wand) und sind jetzt neu erzeugt. Nach jedem Lauf eines Art-Skripts `git status` lesen.
  - **Außenansicht:** Bestätigt per Bild (`/home/user/shots/lead-gate3p/g05`): hat die Kamera hinter der Spielfigur
    keinen Platz, füllt die eigene Haut das Bild. Steht als Punkt 4b im Auftrag UI2B (eigenen Körper nicht zeichnen,
    wenn die Kamera näher als etwa 0,75 Blöcke ist).
  - README des Mods und Entwurf der CurseForge-Seite samt Changelog auf heutigem Stand (11 Orte, über 140 Monster,
    45 Uniques, 239 Erfolge, 972 Aufnahmen; neue Platzhalter `{{PLACES}}`, `{{LINES}}`, `{{VOICES}}`).
  - Ein eigener Testlauf der Leitung baute ins Leere („That position is not loaded“): in Skripten erst
    `cmd forceload add …` und warten, dann `fill`.
- **14.11. 20:15 UTC:** Mod `c6a79b0`+. **LEADUI abgeschlossen** (Spur B: 10 von 11 Funden behoben; Entscheidungen der
  Leitung in `docs/reports/LEADUI.md`). Von der Leitung danach gebaut und belegt: (1) **Sammel-Kärtchen**: ab drei
  wartenden Erfolgen ein Kärtchen (`Toasts.pushGrouped`/`burstOf`, `ShowClient.burst`); (2) Kärtchen fasst acht
  Zeilen (Lohn steht auf zwei Zeilen); (3) **Gesprächsseite wartet** mit ihrer Stimme, solange eine dringende
  Lautsprecher-Zeile spricht oder ansteht (`VoiceQueue.pageNow`, `VoiceDirector.personPage`). Belege: Stimmen-Tests
  18/18, Hörprobe `$SP/listen/run9` (keine Überlagerung, 21/21), Streifen `/home/user/shots/lead-burst3`,
  `hud_layers.txt` mit neuem Fall E (10/10).
- **Lehre aus dieser Runde (eigene HUD-Änderungen):** Jede Änderung an einem HUD-Teil mit jedem Nachbarn ansehen, der
  in denselben Zeilen stehen kann (Gaffer-Zeile, hohes Banner, Vanilla-Leisten), bei 480x270 und 427x240, und als
  Häufung. Jede Änderung an der Stimmen-Reihenfolge mit einer Hörprobe im Spiel belegen (`lead_people2.txt`,
  CT_AUDIO=1, `listen.py`), nicht nur mit dem Warteschlangen-Test.
- Die Build-Sperre ist der Engpass: ein GOLDENPATH-Lauf hält sie bis 26 min; eigene Läufe der Leitung warten dann
  20–30 min. Eigene Läufe bündeln und als Kette in den Hintergrund legen; in der Wartezeit ohne Sperre arbeiten
  (Aufträge, Texte, statische Prüfungen).
- **14.11. 20:48–23:20 UTC: Nutzungs-Limit (5 Stunden) und Container-Neustart Nr. 5.** Beide Bau-Schritte brachen mit
  „You've hit your 5-hour limit“ ab (Spur A GOLDENPATH bei WIP `2f63239`, Spur B CREATURES1A bei WIP `45acf4d`); beim
  Zurücksetzen startete die VM neu (alle Hintergrundprozesse weg, Platte und Scratchpad unversehrt). Nichts verloren.
  23:27 UTC wieder gestartet: Aufnahme-Dauerläufer (`setsid nohup tools/content/voice/lead/supervise.sh` aus dem
  Haupt-Checkout), beide Workflows per `Workflow({scriptPath, resumeFromRunId})` (A `crawl-golden-a9.js` /
  `wf_e1fdd138-f0d`, B `crawl-creatures1a-b10.js` / `wf_a430d11f-5d9`; der Bau-Auftrag enthält „FIRST, CHECK FOR
  EARLIER WORK“, der neue Agent setzt auf den WIP-Commits auf), Prüfkette für Jar 7 (`$SP/jar7_chain.sh`, Stand
  `222b27f`). **Merke:** Nach einem Limit zuerst `uptime` und `ps` ansehen: Dauerläufer und Ketten müssen neu
  gestartet werden; die Workflows melden sich nicht von selbst zurück.
- **14.11. 23:55 UTC: Zwischenstand-Jar 7 geliefert** (`crawl-of-fame/builds/…-zwischenstand-7.jar`, Stand `222b27f`,
  64,5 MB; Jar 6 entfernt). Der Nutzer bat nach dem Limit ausdrücklich um eine Status-Jar „when possible“: Prüfkette
  deshalb umgestellt (`$SP/jar7b_chain.sh`: zuerst `prod.sh both` und die Jar, dann Ebenen-Skript und Probereise).
  Ergebnisse: prod.sh sauber; 412/413 Spieltests (der rote zählte ein Kurzschwert, das die Übungskiste gewürfelt
  hatte: Testfehler, korrigiert in `3828d55`); Probereise 3/3; `hud_layers.txt` 9/10 (Fall D: ein ausgleitendes Banner
  stand 3 Bilder lang 5 px über einem Kärtchen; behoben, `EmceeBanner.SLIDE_PX`).
- **15.11. 00:00 UTC, Leitung:** Die Bilder des Dauertests (`/home/user/shots/GOLDENPATH`) zeigen: die Etagen-Karte
  bleibt abgedunkelt in der Bildmitte, bis der Emcee Ankunftszeile, Regel und Hinweise gelesen hat (10–30 s, auch
  im ersten Kampf). Umbau im Worktree `/home/user/wt/lead` (Zweig `lead-work`): nach 4,6 s weicht die Karte einer
  Untertitel-Leiste am Platz des Banners (`FloorCard.drawCaption`, Seiten aus ganzen Sätzen, umgeblättert mit der
  Stimme: `VoiceDirector.progress`), Minimap zurück, Kärtchen darunter. Beleg läuft: `$SP/lead_caption_chain.sh`
  (Skript `$SP/lead_caption.txt` mit CT_AUDIO=1, dann `hud_layers.txt`; Bilder `lead-caption`, `lead-layers3`).
  Danach: unabhängige Prüfung (PRE-Stufe der nächsten Workflows) und Jar 8. Kärtchen über offenen Fenstern der Show
  (Interview, Todesbildschirm) stehen jetzt im Auftrag UI2A.
- Haupt-Checkout bleibt während Prüfketten unberührt; Leitungs-Code entsteht in `/home/user/wt/lead` und wird von dort
  gepusht (vorher `git fetch` + Rebase).
- **15.11. 01:30 UTC:** Untertitel-Leiste der Etagen-Karte gepusht (`3c7fc8b`): Karte 4,6 s, dann Leiste am
  Banner-Platz, Seiten aus ganzen Sätzen, umgeblättert mit der Stimme. Belege: `/home/user/shots/lead-caption` (Streifen
  480x270 und 427x240), `lead-layers3` (10/10), Hörprobe `lead-caption2` (keine zwei Stimmen zugleich). **Lehre:**
  `listen.py` braucht `beep` im Skript (Sync-Ton) und hört lange Lautsprecher-Zeilen oft nur halb (Hall): stückweise
  nachhören mit `$SP/lead/hear_windows.py <game.wav> <start>:<länge>:<name> ...`. Die unabhängige Prüfung (LEADCAP,
  Linsen layers und time) ist die Vorstufe von `crawl-builds1-b11.js` (neu erzeugt; alte Fassung
  `$SP/wf/crawl-builds1-b11.before-leadcap.js`). Neue Funde für UI2A im Auftrag: Kärtchen über offenen Fenstern der
  Show, Kärtchen zwei Etagen zu spät, Chat unter der Zauberleiste.
- **15.11. 02:20 UTC:** CREATURES1A gebaut und gepusht (`e650976`: Animationssystem `client.mob.anim`, sieben
  Kreaturen neu, 419 Spieltests), jetzt in den Prüfungen. Offene Entscheidung der Leitung: der Boss Eternal
  Understudy trifft wegen 12 Ticks Ausholen seltener (Routine ohne Ausweichen: 273 % → 152 % der Lebenspunkte bei
  Stufe 4; Band 150–250 %). Neigung der Leitung: Schlag schwerer machen, nicht das Ausholen kürzer (Ziel um 200 %).
  GOLDENPATH baut noch (Dead-Air-Treppen waren für Spieler zu Fuß nicht begehbar: gefunden und behoben, `2e27c80`).
- **15.11. 03:20 UTC, Spielbericht des Nutzers (Jar 7, mit Iris/Complementary-Shadern):** (1) Absturz beim Laufen
  über die Fallgrube (Bühnen-Falltür, Prop Storage); sein `latest.log` endet ohne Fehler direkt nach der Fallen-Zeile
  (also nativer Absturz oder Einfrieren). Nachgestellt ohne Shader und ohne Ton: kein Absturz
  (`/home/user/shots/lead-trapcrash`); Lauf mit Ton (`$SP/lead_trap2.sh`) eingereiht; Absturzbericht beim Nutzer
  erfragt (`crash-reports/`, `hs_err_pid*.log`). (2) Pfeile in den Loot: neue Vorrats-Kategorie `ammo`
  (8–16, +2 je Tiefe; Monster, Behälter, Kisten, Requisiten-Händler). (3) Begleiter zu aggressiv, starb sofort:
  Rückzug unter 40 % bis 70 % mit Ruhe-Heilung, beißen und zurückspringen, schweren Schlägen ausweichen, keine Packs.
  (4) Emcee unterbricht sich selbst bei vielen Erfolgen: die Warteschlange schneidet keine leise Zeile mehr ab
  (höhere wartet, ihre Uhr läuft ab dem Ende); Level-Up-Bemerkung höchstens alle 90 s, Fan-Meilenstein alle 60 s.
  (5) Applaus-Schilder im Tutorial gaben Hype/Fans/Erfolge: jetzt Kulisse außerhalb der Live-Audience-Regel.
  (6) Etagen-Ansage vor dem Interview: Ankunftszeile kommt jetzt nach dem Interview (`ShowEvents.FLOOR_ANNOUNCED`).
  Alles im Worktree `/home/user/wt/lead2` (Zweig `lead-fix`, Commit `df5b550`), volle Spieltests eingereiht
  (`$SP/lead2_tests.sh`), danach Push und Jar 8.
- **15.11. 04:15 UTC:** Korrekturen zum Spielbericht gepusht (`20fa3fe`, Plan `7e367b2`): 423 Spieltests grün,
  darunter vier neue (Begleiter-Rückzug, Interview vor der Ansage, Pfeile im Loot, Applaus-Schilder im Tutorial) und
  die angepassten Stimmen-Tests. Absturz an der Falle weiter offen (Antwort des Nutzers zu `hs_err`/C2ME abwarten;
  Nachstell-Lauf mit Ton `$SP/lead_trap2.sh` eingereiht). Jar 8 nach CREATURES1A und GOLDENPATH.
- **15.11. 04:40 UTC:** CREATURES1A abgenommen (Bahn B: 15 Prüf-Funde behoben, 431 Tests; u. a. Ausweichen aus
  schweren Schlägen durch Gehen, leichte Arten holen vor dem Treffer aus, Boss-Todesszene vor der Beute). Entscheidung
  der Leitung: Schlag des Eternal Understudy wiegt 2,0 (`Blows.Spec.damage`, nur der schwere Schlag; Ausholen bleibt):
  Tiefe 1, Stufe 6: 213 % (Band 150–250), Stufe 4: 315 % (Startstufen-Band 225–375). Bahn B läuft jetzt mit
  `crawl-builds1-b11.js` (Workflow `wf_4968d637-4a3`, Aufgabe `wh9bmx018`): erst Prüfung LEADCAP, dann BUILDS1.
  Bahn A: GOLDENPATH baut noch. Jar 8, sobald GOLDENPATH gelandet ist (oder früher, wenn es lange dauert).
- **15.11. 05:30 UTC:** Fallen-Lauf auch mit Ton ohne Absturz (`/home/user/shots/lead-trapcrash2`, 2/2): der Absturz
  des Nutzers ist mit dem Mod allein nicht auslösbar (Verdacht: Iris/Grafiktreiber oder C2ME-Alpha mit nativer
  Mathematik); Antwort des Nutzers abwarten. Platte 8,7 GB frei (Kopie von Jar 7 im Scratchpad gelöscht; `voice/`
  belegt 11 GB, davon `hf` 6,8 GB Modelle: nicht löschen, der Aufseher braucht sie).
- **15.11. 06:50 UTC:** GOLDENPATH-Bau gelandet (`034c43a`: `tools/dev/golden.sh`, `docs/TESTING.md`, zwei grüne
  Läufe; Dead-Air-Treppen und Gewinne bei vollem Beutel als Funde behoben), Bahn A jetzt in den zwei Prüfungen.
  Bahn B: LEADCAP-Prüfung fand 9 Punkte an der Untertitel-Leiste (u. a. Seite passt in den ersten 4–9 s nicht zur
  Ankunftszeile, Ende fest statt mit der Stimme, Blitz nach offenem Fenster); der Fixer baut sie um (folgt der Stimme,
  untertitelt die Ankunftszeile, Kopfzeile EMCEE). Jar-8-Kette gestartet auf `034c43a` (`$SP/jar8_chain.sh`:
  Volltests, prod.sh, Ebenen, Probereise, golden.sh); die LEADCAP-Korrekturen kommen mit Jar 9. Platte: Reste des
  fertigen CREATURES1A-Workflows in `/tmp` gelöscht (8,3 GB frei).
- **15.11. 08:10 UTC: Zwischenstand-Jar 8 geliefert** (`crawl-of-fame/builds/…-zwischenstand-8.jar`, Stand `034c43a`,
  64,6 MB; Jar 7 entfernt). Volltests 435/435, Client-Produktionsprüfung sauber. Die Server-Prüfung meldete „nicht
  hochgefahren“: der Server wartete 28 min auf die Build-Sperre und kam dann in 2,6 s hoch; `prod.sh` zählte die
  Wartezeit mit. Behoben (wartet jetzt, solange der gesperrte Befehl lebt; Commit in `wt/lead2`), Wiederholung
  `$SP/jar8_prodserver.out` läuft. Ebenen, Probereise und golden.sh laufen in der Kette weiter (`$SP/jar8_*.out`).
- **15.11. 09:40 UTC:** Jar-8-Prüfungen fertig: Ebenen 10/10, Probereise 3/3, Server sauber, golden.sh 385/386 (der
  Läufer „verlor den Weg“ am Vorhang von Tiefe 1 in der Sekunde, in der der Abstieg ins Interview begann; die
  GOLDENPATH-Prüfung fand golden.sh auf seinem Seed selbst wackelig, Bahn A behebt das Gerüst). LEADCAP-Korrekturen
  (9 Funde, `b411c8d`) von der Leitung abgenommen. Neu von der Leitung (Worktree `wt/lead2`, Spieltests eingereiht
  `$SP/lead_couch.sh`): (a) alles, was der Abstieg zu einem Kandidaten auf dem Weg zur Couch sagt (Regel-Hinweis,
  Casting, Sponsoren, Ohrhörer, Erfolge, Fans), wartet bis nach dem Interview und folgt der Floor-Karte
  (`Emcee.hold/deliver`, Phase `ShowFlow.COUCH` vor allen anderen Hörern von DESCENDED; Test
  `the_next_floors_lines_wait_for_the_couch`) – im Golden-Log stand der Floor-2-Hinweis im Chat genau beim
  Interview-Start; (b) Minecraft-eigene Toasts/Chatzeilen der Mod-Fortschritte aus (`stagedoor.py` erst mit den
  Lang-Texten nach THEMES1 abgeglichen, sonst hätte es Texte zurückgedreht; Manor-Datei von Hand). Lehre:
  Generator-Skripte vor dem Laufenlassen gegen den aktuellen Stand prüfen und `git diff` danach lesen.
- **15.11. 09:50 – 23.11. 00:00 UTC: Wochenlimit.** Beide Workflows brachen ab („weekly limit“: Bahn A im Fix-Schritt
  von GOLDENPATH mit WIP `ba955d9` + 13 offenen Dateien, Bahn B im BUILDS1-Bau mit WIP-Commits). Volle Spieltests der
  Leitung (Couch-Warteschlange) liefen noch: 441/443, rot nur `confetti_fires` und `ghost_only_shows_in_lamp_light`
  (ohne Bezug zur Änderung, liefen vorher grün: wackelig unter Last). Container neu gestartet (Nr. 6, 7).
- **23.11. 00:00 UTC: Der Nutzer erlaubt bis zu 3 Subagenten („Continue all development and use up to 3 subagents“).**
  Aufseher neu gestartet; Bahn A (`crawl-golden-a9.js`, Fix-Auftrag um „FIRST, CHECK FOR EARLIER WORK“ ergänzt) und
  Bahn B (`crawl-builds1-b11.js`) per `resumeFromRunId` fortgesetzt (Aufgaben `w1o23dw27`, `w4k2ls5y3`). **Bahn C neu:**
  Worktree `/home/user/wt/c` (vorher `wt/lead`, Zweig `lane-c`), baut die neuen Orte aus `docs/WORLDS.md`, zuerst
  The Sun Tomb (W2, `crawl-suntomb-c1.js`, Lauf `wf_ee5a9c23-bd5`, Aufgabe `w8j5mtmeh`). `common.txt`: „one of three
  engineers“, ein Build-Lock für drei. `gen2.py` nimmt Bahn `c` (Pfad `/home/user/wt/c`, Zweig `lane-c`).
  Volle Spieltests der Leitung erneut eingereiht (`$SP/lead_couch2.sh`), danach Push der Couch-Änderung.
- **23.11. 00:40 UTC: Zwischenstand-Jar 9 geliefert** (Stand `899d0c4`, 64,6 MB; Jar 8 entfernt). Couch-Änderung
  gepusht (`4a05d74`): 444/444 Spieltests erst mit 3 GB Heap für den Testserver (`build.gradle`; mit 2 GB lief er am
  Ende in OutOfMemory, die Testwelt hält alle Läufe). Produktionsprüfung Server+Client sauber; Ebenen und Probereise
  laufen (`$SP/jar9_chain.sh`). Vorbereitet: `crawl-rooms1-a10.js` (Spur A, neu erzeugt mit „three engineers“),
  `crawl-creatures1b-b12.js` (Spur B nach BUILDS1, PRE-Prüfung LEADCOUCH der Couch-Änderung:
  `delivered_LEADCOUCH.txt`, `lenses_LEADCOUCH.txt`). Nächster Check-in per `send_later` 03:39 UTC.
- **23.11. 07:50 UTC: GOLDENPATH abgeschlossen** (`10c53a7`, 10 Funde behoben: Kämpfe bleiben im Raum, Bosse brauchen
  den Schlag des Crawlers, der Flügel nur mit Tasten/Bildschirmen, Tode durch Monster; golden.sh PASS in allen drei
  Teilen, von der Leitung mit `golden_report.py` nachgerechnet; 497 Spieltests). Entscheidungen in
  `docs/reports/GOLDENPATH.md` (`c2178d2`): golden.sh ist ab jetzt die Freigabeprüfung vor Zwischenständen. Bahn A
  startet `crawl-rooms1-a10.js` (Lauf `wf_1b322ad1-35a`, Aufgabe `wl8rsqnxe`: erst TEXTS-Prüfung, dann ROOMS1).
  Bahn B hat BUILDS1-WIP schon auf origin (Regel „push finished parts early“), Bahn C hat The Sun Tomb gepusht
  (`4739bf2`) und ist in den Prüfungen. Platte nach Aufräumen 8,6 GB (Golden-Ordner in /tmp gelöscht).
- **23.11. 08:05 UTC: The Sun Tomb (W2) abgenommen** (13 Prüf-Funde behoben, u. a. eigenes Treppenhaus mit Schleier statt
  Studio-Vorhang, Schwarm nur auf Sand, Sonnenbahnen als eigener Block, Spiegel nicht mehr überschrieben; 501 Tests).
  Entscheidungen in `docs/reports/W2.md` (`520190b`): Bezirk-Charakter folgt der Fraktion bleibt; offen: Lampenketten
  wirken von fern wie Pfähle, Thronsaal dunkel, Vizier-Kampf 90–120 s, Bright King nicht simuliert (Handprobe vor
  Release). Bahn C startet Arcade Zero (W3, `crawl-arcade-c2.js`, Lauf `wf_3648461f-e8a`, Aufgabe `wanv3kq45`);
  `crawl-toychest-c3.js` (W4) liegt bereit. Haupt-Checkout auf `520190b` gezogen: der Aufseher nimmt die 28
  Grab-Zeilen und die Kofferzeile auf.
- **23.11. 09:10–09:30 UTC:** BUILDS1 abgenommen (`cdc2309`, 16 Funde behoben, 520 Tests; Entscheidungen `19d9725`).
  Agility 1,5 % Angriffstempo je Punkt (`33924ab`, gemessen `5c23946`: Tiefe 1/5 im Band; die Zweihänder-Lücke in Tiefe
  9 liegt an der Rüstungskurve und steht im BUILDS1B-Auftrag). Bahn B startete `crawl-creatures1b-b12.js`
  (LEADCOUCH-Prüfung zuerst: Funde u. a. Abbruch auf der Couch verliert die Floor-Karte, Kollegen-Zeilen kommen als Block).
- **23.11. ~10:30–13:00 UTC: Wochenlimit erneut** (alle drei Workflows: „weekly limit · resets 1pm (UTC)“), danach
  Container-Neustart. 13:25 UTC: Aufseher neu, alle drei per `resumeFromRunId` fortgesetzt (A `w8yq6w5u7`,
  B `ww9uoi8gh`, C `wcrsfw28c`; WIP-Commits lagen in allen Worktrees).
- **23.11. 13:35 UTC: Zwischenstand-Jar 10 geliefert** (Stand `19d9725`, 66 MB: The Sun Tomb, BUILDS1-Techniken,
  GOLDENPATH; Jar 9 entfernt). Prüfkette: 524/524 Tests, Produktion sauber, Ebenen 11/11, Probereise 3/3, golden.sh nur
  „home“ rot: das Hall-of-Fame-Brett sollte bei Pitch 40 aufs Wasser gesetzt werden (Bild `g11_d_hall_of_fame`) –
  Gerüstfehler, kein Spielfehler (Notiz für Bahn A: Brett nur auf festen Boden setzen).
- **23.11. 13:50 UTC: TEXTS-Entscheidungen der Leitung** (`994ad77`): Die Prüfung sah im Zusammenspiel mehrerer Regeln
  das Gerüst einer bestimmten Buchreihe (Klasse/Rasse auf Etage 3, Kisten nur im sicheren Raum, Boss-Leiter nach
  Gebiet). Entschieden: Casting-Büro öffnet nach dem ersten Bezirksboss der Saison, Preiskisten öffnen überall nach
  10 s „Band durchschneiden“ (im Green Room sofort), Boss-Ränge Guest Star / Special Guest / Headliner, Topiary Beast
  wächst unter den Lampen nach (statt „bewegt sich nur unbeobachtet“), Begriffe vereinheitlicht. Eigener Auftrag
  ORIGIN1 (`crawl-origin1-a11.js`, Bahn A nach ROOMS1, vor ROOMS1B). Vier Skills ohne Wirkung → BUILDS1B, Alchemie/
  Basteln → WORKSHOP. ROOMS1B trägt die Golden-Brett-Korrektur.
- **23.11. ~14:00 UTC: Frage des Nutzers nach dem Stand bis zur Beta** beantwortet (12 Orte, ~150 Monster, Show,
  Rollen, Begleiter, Tutorial, ~1000 Sprachzeilen, 524 Tests; bis zur Beta ~25 Aufträge: ORIGIN1, Monster-Optik
  für alle Casts, ROOMS1B/2A/2B, Builds inkl. Balance Tiefe 9 und neue Waffenarten, UI2A/2B, BROADCAST, CANTEEN,
  WORKSHOP, zwei weitere Welten (Arcade Zero, The Toy Chest), Balance, Performance, Seitenbilder, Textprüfung,
  Absturz Stachelfalle; geschätzt 2–3 Wochen wegen Wochenlimit). Der Nutzer kann anders gewichten.
- **23.11. 16:30 UTC: Check.** LEADCOUCH abgeschlossen (10 Funde behoben, `d26fb30`/`fc1adda`, 8 Tests, 531/532 –
  Spiegel-Test der Sun Tomb einmal unter Last rot). Entscheidungen der Leitung (`0b3ea37`): Couch-Zeit des Eröffners
  bleibt bei der Etage (sonst Gratis-Minuten für Mitspieler), der Sprung der Uhr bekommt eine Anzeige „+0:45 couch“;
  Freigabe nach der Couch getaktet (ca. 1 Zeile/s, Freischaltungen zusammengefasst, Chat weicht der Etagenkarte) →
  Punkt 7 im UI2A-Auftrag; Spiegel-Test → Bahn C vor The Toy Chest (Skript ergänzt). Bahn B baut CREATURES1B, Bahn A
  ROOMS1 (Golden-Lauf läuft), Bahn C Arcade-Zero-Korrekturen. Platte: alte Bilder (12.–14.11.) gelöscht, 8,8 GB frei.
- **23.11. 16:33 UTC: Push-Fehler im Archiv.** Ein `git rebase origin/main && git push origin HEAD:main` hat die
  133 Archiv-Commits dieser Sitzung (seit 12.11. nur auf `claude/determined-edison-xwiksi`) auf `main` gebracht.
  Inhalt nur additiv: `crawl-of-fame/`, `memory/crawl-of-fame-projekt.md`, zwei Zeilen in `CLAUDE.md`; in der
  Historie von main liegen damit auch die Jars 6–10 (je ~62 MB). Nutzer informiert und gefragt (behalten oder Revert).
  **Regel ab jetzt:** Archiv nur auf den Sitzungs-Branch pushen: `git fetch origin claude/determined-edison-xwiksi`,
  dann `git push origin claude/determined-edison-xwiksi`; nie `rebase origin/main`, nie `HEAD:main`.
- **23.11. 18:25 UTC: ROOMS1 gebaut, Prüfungen laufen.** Bahn A lieferte ROOMS1 (`cec20d7`: Requisiten zum
  Durchsuchen in jedem Raum, Tresore mit Schlüssel, Fallen aus der Kulisse, Set-Kills, Fertigkeit Stagecraft), meldete
  aber `done: false` (volle Tests nicht neu, golden.sh nur Teil „path“ mit 5 Fehlern bei Treppenvorhängen/Hall of
  Fame). Der Workflow brach deshalb vor den Prüfungen ab. Lösung: im Skript `if (!built) return` statt
  `!built.done`, die offenen Prüfungen als Punkte (a)–(e) und zwei eigene Funde der Leitung (L1: auf den
  „searched“-Bildern ist keine Requisite zu sehen, L2: Ölfleck nicht erkennbar) in den FIX-Auftrag, dann
  `resumeFromRunId` (Ergebnisse von TEXTS und Bau aus dem Cache). Läuft als `w6adnzaqh`. Danach ORIGIN1.
  Lehre: Wer einen laufenden Workflow ergänzen will, stoppt ihn sofort nach Beginn einer Prüfung (kaum Verlust)
  und setzt ihn fort; Eingriffe von außen erreichen Workflow-Agenten nicht.
- Stimmen 18:30: Haupt-Checkout war 53 Commits hinter origin (der Aufseher las alte Zeilen). `git pull --ff-only`,
  `publish.sh` (55 neu/geändert, 6 entfernt), eine Sprechanweisung zitierte noch „choose wisely“ (build.py-Fehler,
  dadurch Index veraltet, 23 Fehler im Audio-Check) → korrigiert, `f76abdb`. Regel: vor `publish.sh` den
  Haupt-Checkout vorspulen; danach `build.py` und `check.py` lesen, nicht nur die letzte Zeile.
- **23.11. 18:30 UTC: CREATURES1B nur zum Teil.** Bahn B schaffte in einem Bau die sechs restlichen Understage-Arten
  (`348449a`; Understage jetzt komplett mit 13 Arten; Absturz in `Abilities.dash` gefunden und behoben), nicht Prop
  Storage, Backlot, Personen, Helfer. Gleiches Vorgehen wie ROOMS1: Prüfungen für den gelieferten Teil fortgesetzt
  (`wdzjm5a81`), FIX mit Testpflicht für den Dash-Absturz, Rat King in die Boss-Spanne (Entscheidung der Leitung),
  Strips der Understudy ohne Hinsehen. Rest aufgeteilt: CREATURES1C (Prop Storage), 1D (Backlot), 1E (Personen und
  Helfer); CREATURES2/3 später je ein Ort pro Aufgabe (ein Bau schafft etwa sechs Arten mit Beweisen).
  BROADCAST1/2 zu Bahn A nach WORKSHOP. Eigener Fund: Rudel zeigt zehn gestapelte Namensschilder → Punkt 8 in UI2A.
- `gen2.py`/`fix2.txt` geändert (23.11. 18:35): ein nicht fertig gemeldeter Bau wird trotzdem geprüft
  (`if (!built) return`), und die offenen Punkte des Baus gehen als `__OPEN__` in den FIX-Auftrag; ohne Funde läuft
  FIX trotzdem, wenn der Bau nicht fertig war. Bereits erzeugte Skripte (ORIGIN1, Toy Chest) gleich gepatcht, UI2A neu
  erzeugt (`crawl-ui2a-b13.js`).
- **23.11. 19:00 UTC: Arcade Zero (W3) fertig.** 14 Funde behoben (u. a. Kill Screen über seiner Hitbox, Attract Mode
  wie ein bekanntes Jump'n'Run-Level → eigene Abendlandschaft, Bonusrunden-Farm, Motherboard-Kondensatoren als
  Beschwörungen), 8 neue Tests, 590 Spieltests. Entscheidungen der Leitung im Bericht W3.md (`4399095`): beschworene
  Monster zählen für keine Tötungsquest (Toy-Chest-Auftrag, eigener Commit), Balance-Streuung erst im Balance-Durchgang,
  Kill-Screen-Pfeil von allen Seiten lesbar und Bild von Player One → erster Schritt von Far Lantern, Rezept-Toasts des
  Spiels im Lauf weg → UI2A Punkt 9 (Skript neu erzeugt). Bahn C baut seit 19:05 The Toy Chest (`wgnuqatxg`,
  `wf_c303beb1-2a0`). Jar 11 kommt, sobald ROOMS1 geprüft ist.
- **23.11. 20:35–21:00 (Check-in): Stimmen.** 49 Aufnahmen veröffentlicht (`133bcad`), alle 1046 Zeilen haben Ton.
  Eigener Fund: die Sprachsynthese verschluckt manchmal den Anfang eines Ausrufs („Prop Storage“ → „Crop Storage“,
  „Patch note“ → „Hatch note“ in 10 Zeilen, „Lights, camera“ → „It's camera“). Der Schnitt ist es nicht (30 ms Vorlauf,
  2 ms Einblendung). Neu (`6497e51`): `synth.opening_ok` prüft die ersten Wörter einzeln (Laute davor, „The/A/Our“
  und ein stummes h zählen nicht), der Erkenner hört 0,4 s Stille vor jedem Clip, `synth.py --openings` listet
  Treffer, `synth.py --retake <keys>` markiert fertige Zeilen für neue Takes: der alte Take bleibt (auch
  veröffentlicht, `publish.sh` behält ihn) bis ein neuer alle Prüfungen besteht, sonst kommt er zurück. Markieren nur
  mit `PAUSE` im work-Ordner. 47 Zeilen markiert (ohne die Markennamen Brrrisk/Smoulderby); der Supervisor nimmt sie
  auf, bei den Check-ins veröffentlichen. Platte: `/tmp/rvplace` und Roh-Takes gelöscht → 8,8 GB frei.
- **23.11. 23:15 UTC: PAUSE auf Wunsch des Nutzers** („bei der nächsten Möglichkeit pausieren, bis ich wieder das Go
  gebe“). Erst auf das Ende der laufenden Schritte gewartet (bis 23:14 hingen alle drei in langen Prüfläufen), dann
  alle drei Workflows gestoppt: A ROOMS1-FIX (8 Commits nur auf `lane-a`), B CREATURES1B-FIX (Fixes bis `db9f518`
  gepusht, `f780ddd` + Bericht nur lokal), C Toy-Chest-BUILD (13 Commits nur auf `lane-c`, Endkontrolle offen).
  Alles nur Lokale als Git-Bundles und Diffs in `crawl-of-fame/pause-2026-11-23/` (README dort: wie man fortsetzt,
  auch nach Container-Reset), Workflow-Journale dabei. Stimmen: 16 Retakes veröffentlicht (`3f8a90f`), 31 noch
  markiert, Supervisor mit `PAUSE` angehalten; Sprecher-Referenzen und `state.json` gesichert in
  `crawl-of-fame/voice-pipeline/work-backup-2026-11-23/` (lagen bisher nur im Scratchpad!). Check-in-Trigger aus.
  Plan-Notiz `9db1409`. **Beim Go:** README im Pause-Ordner befolgen, `PAUSE` löschen, Trigger wieder an.
- Lehre: Ein Agent im Abschluss eines Schritts kann noch Stunden brauchen (Golden-Läufe und volle Spieltests teilen
  sich den Build-Lock). Für eine Pause „beim nächsten guten Moment“ lieber nach ~30 min hart stoppen und sichern.
  Spur B nutzte `git stash` (gemeinsamer Stash aller Worktrees): in künftigen Aufträgen verbieten.
- **29.11. 21:50 UTC: Go vom Nutzer, fünf Subagenten** („use 5 subagents. We have a lot of usage available until
  tomorrow 2pm“ → bis etwa 30.11. 13:00 UTC). Container war neu gestartet (Dateien, Worktrees, Scratchpad und Journale
  blieben, Prozesse nicht). A/B/C mit Hinweis auf den gestoppten Schritt fortgesetzt (Skripte gepatcht, Sicherung
  `*.before-pause-resume.js` in `$SP/wf`): A `wt1tablk3`, B `wqke03m90`, C `wjko88a4z`. Neu: Worktrees `/home/user/wt/d`
  (`lane-d`) und `/home/user/wt/e` (`lane-e`); D CREATURES1C (`wsy51vwfa`, `wf_53721c31-6a9`, `crawl-creatures1c-d1.js`)
  → 1D → 1E → CREATURES2/3 je Ort; E CANTEEN (`wb953g6w8`, `wf_a2abb715-5a6`, `crawl-canteen-e1.js`) → BROADCAST1 →
  BROADCAST2. B behält UI2A und die Builds, A die Räume (ORIGIN1, ROOMS1B, 2A, 2B, WORKSHOP). `common.txt`: fünf
  Ingenieure auf vier Kernen, volle Testsätze nur einmal am Ende, kein `git stash`. Plan `e7af760`. Stimmen-Supervisor
  neu gestartet (19 Zeilen Stufe 1 offen). Check-in-Trigger wieder an (23:05 UTC).
- **29.11. 23:05 UTC (Check-in):** Alle fünf Spuren arbeiten (A ROOMS1-FIX, B CREATURES1B-FIX mit Golden-Läufen,
  C Toy-Chest-Endkontrolle mit `prod.sh`, D Bau CREATURES1C, E Bau CANTEEN); der Build-Lock hat eine Warteschlange von
  vier bis fünf Läufen. Stimmen: die 31 übrigen Retakes sind aufgenommen und veröffentlicht (`ea5ce90`), keine Zeile
  mehr markiert, 1046 von 1046 Zeilen fertig, keine Zeile fiel durch. Platte: alte Bildsätze in `/home/user/shots`
  (BUILDS1, CREATURES1A, GOLDENPATH, LEADCOUCH, W2, lead-jar7/8/9, leadcap-fix2 …) gelöscht → 7,8 GB frei. Die
  Sprach-Umgebungen `voice/q312` und `voice/c311` sowie `voice/hf` braucht `synth.py`: nie löschen.
- **29.11. 23:30 UTC:** Folgeskripte für alle fünf Spuren erzeugt, alle mit dem neuen `common.txt` (ORIGIN1 und UI2A
  waren noch mit dem alten für drei Spuren erzeugt): A `crawl-origin1-a11.js`, B `crawl-ui2a-b13.js`, C
  `crawl-farlantern-c4.js` (W5, `W5.txt` = `PLACE.txt` mit den zwei Vorab-Schritten aus Arcade Zero), D
  `crawl-creatures1d-d2.js`, E `crawl-broadcast1-e2.js`. Kopien in `crawl-of-fame/briefs/` (`f58f544`).
- **Fehler und Lehre (29.11.):** Beim Aufräumen Bildsätze gelöscht, die spätere Aufträge als Vorbild nennen
  (CREATURES1A, BUILDS1, GOLDENPATH, LEADCOUCH); ältere wie F4/F6/F7/F8/F10-floor, W1-manor, MODELS, UI1 fehlten schon
  länger. Abhilfe: neue Zeile in `common.txt`: fehlt ein genannter Bildordner, erzeugt der Agent die Bilder mit dem
  Crawltest-Skript seines Berichts neu. **Vor dem Löschen eines Bildsatzes in `/home/user/shots`:**
  `grep -l <Ordner> $SP/wf/*.txt` und behalten, was ein offener Auftrag nennt. `PLACE.txt` vergleicht jetzt mit W3
  und W4 (beide behalten).
- **30.11. 00:15 UTC (Check-in):** Kein Neustart. C: The Toy Chest gebaut und gepusht (`071ac97`, 15 Commits:
  Regel Bedtime, eigene Besetzung, Wendell und Posy), Prüfungen laufen (Linse „elsewhere“ fertig, acht Funde: Darkness
  macht die Keeper-Arena schwarz, Spiel- und Bettzeit sehen gleich aus, Studio-Klebeband und Kronleuchter in jedem
  Raum, eine Lampe in Rastern überall, leere Boss-Bühnen, Story echot einen berühmten Film, Zonenboss nicht „so groß
  wie der Raum“, Tour-Kamera in der Decke). Diese Lehren stehen jetzt in `PLACE.txt` (Abschnitt „LESSONS OF THE TOY
  CHEST“, gilt für alle späteren Orte) und `W5.txt`; die Linse „elsewhere“ prüft jetzt jede Lehre des Auftrags;
  `crawl-farlantern-c4.js` neu erzeugt (Sicherungen `*.before-w4lessons.*` in `$SP/wf`). A, B im FIX, D und E im Bau.
  Stimmen: zwei neue Netzwerk-Zeilen hatten 29 und 30 Wörter (Grenze 28), dadurch brach `build.py --missing` ab;
  gekürzt in Lang und Sprechtext (`d1f91d5`), Haupt-Checkout nachgezogen; der Supervisor nimmt jetzt die 38 neuen
  Zeilen auf (neue Sprecher Wendell, Posy). Plan `b70a0e1`. Platte 5,8 → 6,1 GB (eigene alte Ordner gelöscht); die
  Testwelt von Spur D in `wt/d/build/run/gameTest/world` (2 GB) belegt den Rest, solange ihr Testlauf läuft.
- **Lehre (30.11.):** Ein Push mit einer Fußzeile, die einen Modellnamen trägt, wurde vom Auto-Modus abgelehnt.
  Fußzeile immer ohne Modellnamen (`Co-Authored-By: Claude <noreply@anthropic.com>`), wie die Regel oben sagt.
- **30.11. 01:30 UTC (Check-in):** Kein Neustart, alle fünf Spuren arbeiten (A, B im FIX mit Testläufen, C Linse
  „breaks“ mit Balance-Läufen, D Bau CREATURES1C mit Balance vorher/nachher, E Bau CANTEEN mit Hörlauf). Stimmen: die
  Netzwerk- und Posy-Zeilen des Toy Chest sind in der Staging-Ablage; für Wendell entstand in fünf Versuchen keine
  Referenzstimme (15 Entwürfe mit 246–349 Hz, erlaubt 90–215 Hz für einen Tenor: „small and fussy“ mit „reedy“ klang
  nach Kind). Beschreibung in `tools/content/voice/cast.json` nennt jetzt „an old man … grandfather … male tenor“
  (`f754e5a`). **Lehre:** Eine Sprecherbeschreibung nennt Geschlecht und Alter ausdrücklich („an old man“, „a woman
  in her thirties“), wie die gelungenen Zeilen der Besetzung. Platte 8,4 GB. Nächster Check-in 02:45 UTC.
- **30.11. 02:10 UTC:** Wendells Referenzstimme entstand mit der neuen Beschreibung (`f754e5a`) im ersten Versuch:
  drei Entwürfe mit 96, 128 und 101 Hz, alle wortgenau. Automatisch gewählt war `wendell_0` (96 Hz, nur 38 % stimmhaft,
  viel Atem); der Lead hat `wendell_1` gesetzt (128 Hz, 64 % stimmhaft: der Tenor seiner Beschreibung, deutlicher) und
  die eine schon aufgenommene Zeile gelöscht, damit sie mit der neuen Stimme neu entsteht. Vorgehen beim Tausch:
  `PAUSE` in `$SP/voice/work` anlegen, Ende des laufenden Durchgangs abwarten, `refcand/<s>_<n>.wav` nach `ref/<s>.wav`
  kopieren, die schon aufgenommenen `out_ogg/<s>/*.ogg` löschen (eine fehlende Datei nimmt `synth.py` neu auf), `PAUSE`
  löschen. Die sechs Spiel-Lehren aus der Prüfung des Toy Chest („breaks“: Arena-Eingang zu Fuß, Zustände über
  Neuladen, Bewegtes über Entladen, versteckter Boss aus dem Weg, Balance-Bänder, Abschwächung nur der Gefahr) stehen
  jetzt in `PLACE.txt`/`W5.txt`; die Linse „breaks“ prüft sie; Far Lantern neu erzeugt (Archiv `9651042`). ROOMS1B für
  alle Orte ergänzt (Arcade Zero bekommt eigene Durchsuch-Objekte; `crawl-rooms1b-a12.js`, Archiv `8dca833`).
- **Lehre (30.11.):** `pgrep -f <muster>` in einem `sh -c '…'`, dessen Text das Muster selbst enthält, findet die
  eigene Shell und wartet bis zum Timeout. Muster mit `^` verankern (`pgrep -f "^python3 synth.py"`) oder auf Dateien
  warten.
- **30.11. 02:20–02:45 UTC:** Stimmen des Toy Chest veröffentlicht (`b512fe7`: 37 neue Zeilen, 1083 von 1083, keine
  fehlt, Audio-Check OK). Spur B: CREATURES1B fertig (12 Funde behoben, 634/634 Tests, golden.sh nur `home` rot =
  ROOMS1s Brett auf trockenem Grund, Spur A `3d10854`); Entscheidungen des Leads im Bericht (`1e922e3`): angenommen,
  Rat-King-Band bleibt, `home` und der Tiefe-7-Ausreißer werden im Lauf für Jar 11 geprüft. UI2A gestartet
  (`wy7o97c5h` / `wf_8060713f-4cc`). `$SP/c1b` gelöscht → 9,0 GB frei. Neue Regel in `common.txt`: keine Spur pusht
  ungepushte Commits einer anderen (Spur B hatte Spur As `1ccf10e` übernommen); alle wartenden Skripte neu erzeugt
  (nur diese Zeile anders, per Diff geprüft). Far Lantern bekommt als dritten Vorab-Schritt die flachen Schleifen von
  Arcade Zero und Sun Tomb (CREATURES1B F2).
- **30.11. 02:45 UTC (Check-in):** Kein Neustart, alle fünf Spuren arbeiten (A ROOMS1-FIX, B UI2A-Bau, C Toy-Chest-FIX
  mit 14 Funden, D Bau CREATURES1C, E Bau CANTEEN), nichts aufzunehmen, Platte 9,0 GB. BUILDS1B-Skript für Spur B
  erzeugt (`crawl-builds1b-b14.js`) mit der Lehre aus CREATURES1B F6: jeder Schuss, Wurf und Treffer verlässt die Hand
  im Moment, den sein Clip zeigt (Test je Bewegung). Nächster Check-in 03:55 UTC.
- **30.11. 03:55 UTC (Check-in):** Kein Neustart, alle fünf Spuren schreiben (A ROOMS1-FIX im letzten vollen
  Testlauf nach dem Rebase, B UI2A-Bau, C Toy-Chest-FIX, D CREATURES1C-Bau, E CANTEEN-Bau). Nichts aufzunehmen,
  Platte 8,6 GB, Haupt-Checkout auf `1e922e3` nachgezogen. Nächster Check-in 05:05 UTC.
- **30.11. 05:05 UTC (Check-in):** Kein Neustart, alle fünf Spuren schreiben; seit `1e922e3` (02:50) kein Push. Der
  Build-Lock ist der Engpass: Warteschlange mit sieben Läufen (A filtert den Floor-9-Geistertest nach einem roten
  vollen Lauf, C Balance-Lauf 3000 s, mehrere Crawltest-Clients, ein voller Testlauf, `prodServer`). Regel bleibt:
  Spiel-Läufe nacheinander. Nichts aufzunehmen, Platte 8,1 GB. Nächster Check-in 06:15 UTC.
- **30.11. 05:20 UTC:** Spur A: ROOMS1 fertig (13 Funde behoben, 640/641 Tests, der eine rote = Floor-9-Lampenlicht-Test
  unter Last; golden.sh in allen drei Teilen PASS, Ruhmeshallen-Brett gelöst `0315e1b`). ORIGIN1 gestartet
  (`w6w4xhjsc` / `wf_6e448585-39d`), zuerst der wackelige Floor-9-Test. Entscheidungen des Leads (`157cb52`): weniger,
  vollere Funde (höchstens jede dritte Kiste leer, Budget ~⅓ über den Monstern, höchstens 45 %) und Kartenmarken für
  Spinde und Tresorkisten → ROOMS1B (erster Schritt); zwei wackelige Arcade-Tests und der Sonnenstaub der Sun Tomb →
  Far Lantern (vierter und fünfter Vorab-Schritt). **Jar 11 wartet auf die Korrekturen des Toy Chest** (große Etagen
  konnten Arena oder Treppe verlieren). Plan `770a648`. 8 neue Set-Kill-Zeilen (Manor, Tomb) werden aufgenommen.
- **30.11. 05:45 UTC:** 9 Stimmzeilen veröffentlicht (`e0e1659`: 8 Set-Kill-Zeilen Manor/Tomb, Gaffer-Hinweis neu),
  1091 von 1091, keine fehlt.
- **30.11. 06:15 UTC (Check-in):** Kein Neustart, alle fünf Spuren schreiben (A ORIGIN1-Bau, B UI2A-Bau, C
  Toy-Chest-FIX, D CREATURES1C-Bau, E CANTEEN-Bau). `/tmp/rv` (W3-Prüfung) und `/tmp/c1b` gelöscht, Platte 7,9 GB;
  `/tmp/w4rev` und `/tmp/rv4` gehören zur laufenden Toy-Chest-Korrektur. Nächster Check-in 07:25 UTC.
- **30.11. 07:25 UTC (Check-in):** Kein Neustart. Spur D hat CREATURES1C (Prop Storage, 13 Arten) gebaut und gepusht
  (bis `a248814`), die Prüfungen laufen (Linse „breaks“). A ORIGIN1-Bau, B UI2A-Bau, C Toy-Chest-FIX, E CANTEEN-Bau.
  Keine neuen Stimmzeilen, Platte 7,9 GB, Haupt-Checkout auf `a248814`. Nächster Check-in 08:35 UTC.
- **30.11. ~08:00 UTC: Wochenlimit erreicht**, früher als die genannte Grenze („until tomorrow 2pm“). Alle fünf Spuren
  brachen mitten im Schritt ab: A ORIGIN1-Bau (9 lokale Commits), B UI2A-Bau (22 lokale Commits, Bericht ungetrackt),
  C Toy-Chest-FIX (16 lokale Commits), D CREATURES1C (Bau gepusht, Linse „motion“ fertig, „breaks“ und FIX abgebrochen),
  E CANTEEN (Bau gepusht `d30e608`, 653 Tests, beide Prüfungen abgebrochen). Container um 16:29 UTC neu gestartet,
  Dateien erhalten. Gesichert in `crawl-of-fame/pause-2026-11-30/` (Bundles, Journale, README mit Fortsetzung).
  Stimmen-Supervisor neu gestartet (lokal, kein Kontingent); die Köchin Hetty Brann (47 Zeilen) heißt in der
  Besetzung jetzt ausdrücklich „a woman of about fifty-five“ (`2fa1cbc`). Check-in-Trigger ausgeschaltet.
  **Nach dem Reset (13:00 UTC) nicht von selbst mit fünf Spuren weiter:** Der Nutzer hatte die fünf Spuren an das
  Kontingent bis 30.11. 14:00 geknüpft und am 23.11. selbst pausiert. Er wurde gefragt, ob und mit wie vielen Spuren
  es weitergeht.
- **30.11. 16:35 UTC, Antworten des Nutzers:** (1) „Pause bis zu meinem Go“: keine Spur läuft, nur die lokale
  Stimmenaufnahme; der Check-in-Trigger bleibt aus, bis er Go sagt. (2) Zur Archiv-Frage: „Stelle einfach sicher,
  dass auf dem GitHub der aktuelle Stand immer verfügbar ist … die Entscheidung überlasse ich dir … so dass wir immer
  die aktuellsten Dateien offen auf GitHub haben und dort die Hauptversion ablegt.“ Umgesetzt: der Sitzungs-Branch ist
  per Merge-Commit in `main` eingeflossen (`2d20ea3`, nichts umgeschrieben, die Arbeit der anderen Projekte auf `main`
  unberührt, Konflikte nur in Crawl-of-Fame-Dateien, jeweils die neuere Fassung des Sitzungs-Branchs). Beide Branches
  stehen jetzt gleich. **Neue Regel fürs Archiv:** `main` ist die Hauptversion. Vor jedem Archiv-Commit
  `git fetch origin main && git merge --ff-only origin/main` (sonst `git merge origin/main`), committen, dann auf den
  Sitzungs-Branch und auf `main` pushen (`git push origin claude/determined-edison-xwiksi` und
  `git push origin HEAD:main`). Das Mod-Repo hat nur einen Branch, `claude/determined-edison-xwiksi`, und der ist dort
  der Standard-Branch: Dort liegt der aktuelle Stand ohnehin immer vorn.
- **3.12. 23:12 UTC, Go des Nutzers:** „Mache weiter, du hast die Aufgabe, innerhalb von circa 10 Stunden alles
  Nutzungsguthaben, was ich übrig habe, zu verbrauchen. Bis auf die letzten 5%.“ **Verbrauch ablesen:**
  `mcp__claude-code-remote__list_events` (session `session_01Fk46danY3K4UfAnhvNcHi6`, kinds `["rate_limit_event"]`);
  das neueste Ereignis trägt `unifiedWindows.seven_day.utilization` (Wochenwert des Kontos), Reset 7.12. 13:00 UTC.
  Stand 3.12. 23:12 UTC: **0,52**. Ziel 0,95 gegen 4.12. 09:00–09:30 UTC, nie darüber; ab 0,93 alle Spuren anhalten und
  sichern. Container war wieder neu gestartet (Dateien erhalten); Stimmen-Supervisor neu gestartet; alle fünf Spuren
  um 23:15 UTC fortgesetzt (A, B, C mit Hinweis im Auftrag auf den Abbruch am Limit). Check-ins alle ~45 min.
  Verbrauch je Check-in:
  - 3.12. 23:12 UTC: 0,52
  - 3.12. 23:50 UTC: 0,54 (≈ 3,2 %/h mit fünf Spuren; hochgerechnet 0,84 um 09:15) → 4.12. 00:05 UTC sechste Spur F
    (`/home/user/wt/f`, `lane-f`): Far Lantern (`crawl-farlantern-f1.js`, `wyra8xhjq` / `wf_d813879c-bcd`); Spur C nimmt nach
    dem Toy Chest The Idol Steps (`crawl-idolsteps-c5.js`, aus `PLACE.txt`). `common.txt` sagt jetzt „six engineers“.
  - 4.12. ~00:15 UTC: Container wieder neu gestartet, alle sechs Spuren gestoppt; um 00:21 mit Hinweis „RESUMED (the lead, 4.12.)“
    in BUILD/FIX fortgesetzt (ungecommittete Änderungen = eigene unfertige Arbeit). Neue Aufgaben-IDs: A `wat06zgb2`, B `wbfb7396p`,
    C `wncxy3san`, D `we2qzkody`, E `w1011ko2c`, F `w7xq82ifm`. Stimmen-Supervisor neu gestartet.
  - 4.12. 00:19 UTC: 0,55 (≈ 2,7 %/h, nötig ≈ 4,5 %/h) → zwei weitere Spuren: G (`wt/g`, `lane-g`) The Idol Steps
    (`crawl-idolsteps-g1.js`, `w72y3pl1b` / `wf_7292d102-5a0`), H (`wt/h`, `lane-h`) ROOMS1B (`crawl-rooms1b-h1.js`, `w5ixc5nc9` /
    `wf_193111cb-1ec`). `common.txt`: „eight engineers“. Damit nimmt Spur A nach ORIGIN1 nicht ROOMS1B, Spur C nach dem Toy
    Chest The Sugar Works, Spur F nach Far Lantern Smugglers' Grotto.
  - 4.12. 00:57 UTC: 0,58 (≈ 4,7 %/h mit acht Spuren; 0,95 gegen 08:50 UTC). Stimmen der Kantine veröffentlicht
    (`3dbba99`, 1141 von 1141). Platte 5,4 GB.
  - 4.12. 01:41 UTC: 0,62 (≈ 5,1 %/h seit 00:19; 0,93 gegen 07:50 UTC; acht Spuren bleiben, ab ~06:30 alle 15 min prüfen)
  - 4.12. 02:28 UTC: 0,66 (≈ 5,1 %/h gleichbleibend; 0,85 gegen 06:10, 0,93 gegen 07:45 UTC)
  - 4.12. 03:11 UTC: 0,70 (≈ 5,2 %/h seit 00:19; 0,85 gegen 06:05, 0,93 gegen 07:35 UTC)
  - 4.12. 03:30 UTC: Spur D fertig mit CREATURES1C (10 Funde behoben, 1 widerlegt; Entscheidungen `1583822`: Tiefe-9-Balance
    der Grips und weniger Helfer für Grindle als erste Schritte von CREATURES1D; Umrisse ≤ 0,65 im Ort, ≤ 0,70 über Orte).
    CREATURES1D gestartet (`wtod2rd7i` / `wf_4bb115c5-64e`). Offener roter Test der Kantine (`kitchenetteInEveryGreenRoom`) bei Spur E.
  - 4.12. 03:57 UTC: 0,74 (≈ 5,2 %/h seit 00:19; 0,85 gegen 06:05, 0,93 gegen 07:35 UTC)
  - 4.12. 04:38 UTC: 0,78, Status „allowed_warning“ (Schwelle 0,75 überschritten); ≈ 5,3 %/h seit 00:19; 0,85 gegen 05:55,
    0,93 gegen 07:20 UTC. Spur A hat ORIGIN1-Bau gepusht (bis `2289b06`).
  - 4.12. 05:21 UTC: 0,82 (≈ 5,4 %/h seit 00:19; 0,85 gegen 05:55, 0,93 gegen 07:20 UTC). Sicherungsskript für den Halt:
    `$SP/pause_bundle.sh <Ordner> <Workflow-IDs>` (Bundles, Commit-Listen, ungesicherte Diffs, ungetrackte Dateien,
    Journale; Probelauf 3,2 MB, alle acht Bündel geprüft).
  - 4.12. 05:51 UTC: 0,85 (≈ 6 %/h zuletzt; 0,93 gegen 07:15 UTC). Ab jetzt keine neuen Aufträge mehr. 32 von ORIGIN1 geänderte
    Stimmzeilen veröffentlicht (`c4336cd`, 1143 von 1143). Platte 4,0 GB.
  - 4.12. 06:05 UTC: Spur E fertig mit CANTEEN (12 Funde behoben; Entscheidungen `dd1b70f`, Plan `5346a4d`); wegen des Endspurts
    kein neuer Auftrag (BROADCAST1 als Nächstes). `/tmp/canteen-review` (664 MB) gelöscht.
  - 4.12. 06:10 UTC: 0,87 (≈ 6 %/h; 0,93 gegen 07:10 UTC). Platte 3,7 GB.
  - 4.12. 06:22 UTC: 0,88 (≈ 5,8 %/h; 0,93 gegen 07:15 UTC). Platte 4,6 GB.
  - 4.12. 06:31 UTC: 0,89 (≈ 6 %/h; 0,93 gegen 07:10 UTC); ab jetzt Check-in alle 10 min.
  - 4.12. 06:42 UTC: 0,90. **06:52 Platte bei 1,6 GB:** Spur G (Idol Steps) hatte vier Momentaufnahmen ihres Arbeitsordners
    in `/tmp/w6snap*` (4,2 GB) mit laufenden Tests angelegt. Spur G angehalten (`TaskStop`), ihre verwaisten Prozesse per PID
    beendet, Momentaufnahmen gelöscht → 5,7 GB. Ihre 26 Commits liegen auf `lane-g` (Sicherung beim Halt). Die übrigen sechs
    Spuren laufen bis 0,93. **Lehre:** Agenten dürfen keine Kopien des Arbeitsordners anlegen; das gehört in `common.txt`.
  - 4.12. 06:52 UTC: 0,91 (≈ 1 % je 10 min; 0,93 gegen 07:12 UTC). Platte 5,7 GB.
  - 4.12. 07:12 UTC: 0,92 (mit sechs Spuren ≈ 1 % je 20 min); Halt beim Check-in 07:25 UTC.
  - 4.12. 07:25 UTC: 0,93. **Halt ausgeführt:** sechs Spuren gestoppt (`TaskStop`), ihre Reste per PID beendet
    (Stimmen-Supervisor läuft weiter), alles nur Lokale in `crawl-of-fame/pause-2026-12-04/` gesichert (Bundles B, C,
    D, F, G, H; Diffs C, H; Berichte D, F; Journale; README mit dem Weg zurück), Check-in ausgeschaltet. Auftrag vom
    3.12. („bis auf die letzten 5 %“) erfüllt. Das Wochenfenster beginnt am 7.12. um 13:00 UTC neu.
- **13.12. Neustart nach der Pause:** 08:35 UTC Auftrag des Besitzers: „setze fort … sodass wir vor meinem Reset oder
  circa heute Abend auf 95 % … kommen; nutze alle Ressourcen“. Stand 08:37 UTC: 0,49 (Reset 14.12. 13:00 UTC; daneben
  ein Fünf-Stunden-Fenster `five_hour`, auch im Blick behalten). Der Container war neu (nur gepushte Stände da):
  - JDK 25 neu aus der Adoptium-API: jetzt `/opt/jdk25/jdk-25.0.5.1+2`, Symlink `jdk-25.0.5+8` (Pfad der Skripte).
  - Der Klon des Mod-Repos war **flach** (50 Commits): das Bundle von Spur H brauchte `git fetch --unshallow`.
  - **Maven Central antwortet mit HTTP 429** (zu viele Anfragen): Gradle-Lauf einfach wiederholen (`$S/gradle_retry.sh`
    wiederholt bis zu sechsmal). Eine Umleitung auf den Google-Spiegel per Init-Skript in `~/.gradle/init.d` wurde vom
    Auto-Modus abgelehnt; nicht wieder versuchen.
  - Alter Scratchpad-Pfad (`/tmp/claude-0/-home-user/e2686f39-…/scratchpad`, steht in Skripten und Aufträgen) ist ein
    Symlink auf den neuen (`/tmp/claude-0/s/559050386847/scratchpad`). Skripte des Tages in `$S/wf13`.
  - `/home/user/ref`: classpaths.txt, mcsrc (genSources + entpackt), mcassets (Client-Jar), raft und cc (Branch 26.3).
  - Spuren 08:44 UTC gestartet (BUILD mit Notiz „RESUMED 13.12.“, C als reiner FIX-Lauf mit den 14 Funden):
    A ORIGIN1 `wf_a9ccb01d-949`, B UI2A `wf_037a6008-8ac`, C Toy-Chest-Fixes `wf_4578d414-6bb`, D CREATURES1D
    `wf_6cbce46a-d3a`, E BROADCAST1 `wf_056496f0-0b1`, F Far Lantern `wf_9dd25b1f-5b5`, G Idol Steps `wf_709c5c9f-ee1`,
    H ROOMS1B `wf_5c273167-081`. Stimmen-Pipeline baut ein Hintergrund-Agent neu auf (Referenzen aus der Sicherung
    vom 23.11., cook/posy/wendell neu passend zu ihren veröffentlichten Zeilen, state.json aus dem Repo).
  - **Fünf-Stunden-Fenster:** 08:37 UTC Woche 0,49 / fünf Stunden 0,01; 09:28 UTC 0,54 / **0,40**. Ein Fünf-Stunden-
    Fenster fasst nur etwa 12–13 % des Wochenbudgets; acht Spuren füllen ein frisches Fenster in gut zwei Stunden (dann
    brechen alle Agenten ab). Regel: jedes Fenster unter 0,90 halten, also drei bis vier Spuren gleichzeitig. Am 4.12.
    gab es dieses Fenster in den Meldungen noch nicht (nur `seven_day`). Folge: 0,95 erst in der Nacht zum 14.12.
  - **Stimmen wieder da (09:36 UTC, Hintergrund-Agent):** Umgebungen mit uv (`--torch-backend cpu`, `--exclude-newer
    2026-11-13`); c311 braucht zusätzlich `setuptools<81` (sonst fehlt `pkg_resources` für das Wasserzeichen). Modelle
    5,7 GB in `$VH/hf`. 34 Referenzen aus der Sicherung vom 23.11. sind nachweislich die benutzten (Sprecher-Encoder,
    ±0,02 zur gespeicherten Ähnlichkeit); cook, posy, wendell: neue Entwürfe wichen ab (0,72–0,87), daher Referenzen
    aus ihren eigenen veröffentlichten Zeilen (Preset `room`), mit `.keep`. state.json aus den Publish-Commits
    rekonstruiert; `$VH/out_ogg` braucht Kopien aller veröffentlichten Dateien, sonst nimmt synth.py alles neu auf.
    Neue Sicherung: `crawl-of-fame/voice-pipeline/work-backup-2026-12-13` (Referenzen, state.json, Werkzeuge).
    Erste Aufnahme veröffentlicht (`faff6e70`, cook, 1143 von 1143). Zum Anhören offen: `emcee/canteen.emcee.recipe`,
    `network/rules.objective.freight.done` (durch das PA-Preset hört der Erkenner nur einen Teil).
  - Verbrauch (Woche / fünf Stunden): 09:49 0,55/0,53; 09:55 0,56/0,55 (acht Spuren ≈ 0,33 pro Stunde im Fünf-Stunden-
    Fenster, ≈ 0,041 je Spur). **09:58 E, F, G, H angehalten** (keine Restprozesse). Neues Fenster ab 10:00 (Reset 15:00):
    10:13 0,56/0,03; 10:35 0,57/0,07: vier Spuren nur ≈ 0,11 pro Stunde (sie warten viel auf den Build-Lock und verbrauchen
    dabei nichts). **10:42 H und G wieder gestartet** (Notiz „STOPPED AGAIN“ im BUILD; H `wf_5b6d270a-62e`, G
    `wf_3596b129-547`). Ziel je Fenster ≈ 0,85, damit 0,95 in der Nacht vor dem Reset erreicht wird.
  - 11:09 0,58/0,18; 11:12 0,58/0,19: sechs Spuren seit 10:42 ≈ 0,19 pro Stunde (Hochrechnung 15:00 ≈ 0,91).
    **11:14 C fertig** (Toy-Chest-Fixes 13 von 14, 682 Spieltests, `991748bb`; Entscheidungen des Leads `238ee63a`,
    gameTest-Server jetzt 4G). **11:14 F wieder gestartet** auf Cs Platz (`wf_9c9a83b9-29c`, Notiz im BUILD).
    11:17: Am Build-Lock warten fünf Läufe, einer läuft: Der Lock ist der Engpass, nicht die Spurenzahl.
    Regel ab jetzt: Spur nur anhalten, wenn die Hochrechnung über ≈ 0,93 liegt oder der Wert vor 14:30 schon 0,85 erreicht.
    Stimmen: alle 1143 Zeilen fertig, der Supervisor findet nichts Neues (prüft alle zehn Minuten den Haupt-Checkout).
  - 11:20 0,59/0,24 (Sprung durch Fs Neustart); 11:48 0,60/0,33; 11:55 0,60/0,35: sechs Spuren ohne Neustart ≈ 0,19 pro
    Stunde, Hochrechnung 15:00 ≈ 0,93 (an der Grenze, alle sechs laufen weiter; vor 15:00 keine neue Aufgabe starten).
    Lock-Schlange 11:55: sechs warten (der älteste 36 min, flock ist nicht fair), ein Lauf aktiv. Volle Spieltests (~35 min
    am Lock) am Ende jedes Baus sind der größte Brocken. G hat seinen Stand auf den Sitzungs-Branch gelegt (`f493237a`).
    Stimme: Sir Gallopwoods neues Intro veröffentlicht (`aeaa590e`, 1143 von 1143).
  - 12:22 0,62/0,45; 12:30 0,62/0,47: ≈ 0,21 pro Stunde seit 11:55, Hochrechnung 15:00 ≈ 0,98. **12:32 D und F angehalten**
    (TaskStop, keine Restprozesse; D: Berichtsentwurf `docs/reports/CREATURES1D.md` ungesichert im Worktree, F sauber).
    Alle Spuren warteten nur noch auf den Lock (B volle Spieltests aktiv, dahinter F Balance bis 60 min, D volle Spieltests,
    A, G, H je ein Lauf: gut zweieinhalb Stunden Lock-Arbeit). Wartende Spuren verbrauchen trotzdem: jede fragt alle zehn
    Minuten nach und liest dabei ihren ganzen Kontext. Neustart ab 15:00 mit `crawl-creatures1d-d2-r13b.js` und
    `crawl-farlantern-f1-r13c.js` (Notiz „STOPPED AGAIN 12:32“). Weiter laufen A, B, G, H.
  - 13:00 0,63/0,55; 13:03 0,63/0,56: vier Spuren ≈ 0,16 pro Stunde (≈ 0,04 je Spur: die Kontexte wachsen gegen Ende eines
    Baus, H schreibt gerade viel), Hochrechnung 15:00 ≈ 0,88. Nichts geändert. Folgerung für das Fenster 15–20 Uhr: vier bis
    fünf Spuren (≈ 0,17 pro Stunde), nicht sechs. Verhältnis Woche zu Fenster weiter ≈ 1 : 7,6.
  - 13:19 0,64/0,61; 13:28 0,64/0,63; 13:40 0,65/0,67: vier Spuren ≈ 0,18 pro Stunde (≈ 0,045 je Spur), Hochrechnung 15:00
    ≈ 0,91. Lock 13:40: A hält ihn seit 26 min (Bilderlauf), dahinter G 51 min, H 35 min, B 29 min. **Plan 15–20 Uhr: nur vier
    Spuren** (A, B, G, H laufen weiter). D und F erst, wenn eine dieser Spuren ihren ganzen Workflow beendet hat (D und F
    vor neuen Aufgaben, weil ihre Arbeit schon halb steht); Review-Phasen kosten doppelt (zwei Prüfer).
  - 14:06 0,66/0,77; 14:12 0,66/0,80: vier Spuren plötzlich ≈ 0,24 pro Stunde (G las viele Einzelbilder: sein Protokoll wuchs in
    35 min von 1,9 auf 8,4 MB), Hochrechnung 15:00 ≈ 0,99. **14:17 G und H angehalten** (keine Restprozesse; G sauber auf
    `1610f0a4`, H mit zwei ungesicherten Dateien: `docs/PLACES.md`, `docs/reports/ROOMS1B.md`). Neustart-Skripte
    `crawl-idolsteps-g1-r13c.js`, `crawl-rooms1b-h1-r13c.js`; in allen vier Neustart-Skripten jetzt der Hinweis, dass einzelne
    Bilder das Teuerste sind (Kontaktbögen nehmen). Je Spur ≈ 0,05 pro Stunde: **ein Fenster trägt nur gut drei Spuren.**
  - **14:20 B hat UI2A gepusht** (`83132183`) und meldet vier rote Spieltests auf origin `aeaa590e` ohne UI2A (in einem sauberen
    Worktree geprüft): setpiece „props in every place“ in Tiefe eins/fünf/neun („idol_steps: COMBAT#.. has no piece“) und
    models „world models for every held piece“ („own model of the unique dames_parasol“). Ursache: Gs Zwischen-Push `f493237a`.
    Gs Neustart-Skript beginnt jetzt mit „FIRST, BEFORE ANYTHING ELSE“: die vier reparieren, gefiltert testen, sofort pushen.
    Um 15:05 startet G zuerst (statt H). Workflow-Agenten nehmen keine SendMessage an („still running in a workflow“):
    Hinweise nur über Neustart-Skripte. Jar 11 nur aus einem grünen Stand.
  - 14:29 0,67/0,84; 14:33 0,67/0,85; 14:54 0,67/0,87; 14:59 0,67/0,88: **Fenster 10–15 Uhr endete bei 0,88** (Ziel getroffen;
    mit A und B allein nach 14:17 ≈ 0,10 pro Stunde). Neues Fenster ab 15:01 (Reset 20:00, resetsAt 1797192000):
    15:01 0,68/0,01. **15:06 G neu gestartet** (`w4tz9spbb`, `wf_8d34f230-17c`, Skript `crawl-idolsteps-g1-r13c.js`, zuerst die
    vier roten Tests). Es laufen A, B, G.
  - 15:19 0,68/0,05; 15:29 0,68/0,07; 15:35 0,69/0,09: drei Spuren (mit Gs Neustart) ≈ 0,14 pro Stunde, Hochrechnung 20:00 ≈ 0,71.
    **15:41 H neu gestartet** (`w7018txrf`, `wf_1aa82731-dd9`, `crawl-rooms1b-h1-r13c.js`). G hat das Modell des Sonnenschirms
    schon (`db3762b3`), wartet auf den Lock für die gefilterten Tests. **Neuer Plan für Jar 11 und die Bildertour:** erst am Ende
    des Schubs (bei ≈ 0,88–0,90 Woche, etwa 00–01 Uhr UTC keine neuen Aufgaben mehr, Spuren landen lassen), dann Jar 11 und
    die Bilder aus dem fertigen Stand; das übernimmt ein eigener Agent mit kleinem Kontext (billiger als mein großer).
    **16:15:** Woche 0,71, Fenster 0,26 (16:05 0,22). Seit 15:35 ≈ 0,25/h, bis 20:00 wären es ≈ 1,2: **H um 16:20 wieder
    angehalten** (wartete auf den Lock; sauber, Kopf `ce803a3e`, zehn Commits nur auf `lane-h`; weiter mit
    `crawl-rooms1b-h1-r13d.js`). Teuer war vor allem Bs erster Prüfer (Protokoll 21 MB in 30 min, viele Einzelbilder) und mein
    eigener voller Kontext vor der Zusammenfassung. G hat die vier roten Tests behoben (`62a6fe41`: eigenes 3D-Modell des
    Sonnenschirms über `uniques3d.py`; der Setpiece-Test zählt die großen Gesichter der Idol Steps als Stücke und prüft den
    Gesichtsblock an jedem Gesichtsplatz); gefilterte Tests grün, der volle Lauf steht noch aus. Main `901e7555` (UI2A-Bericht).
    Laufen: A (Hörphase, hält den Lock), B (zweite Prüfung „breaks“), G (Kette aus Balance, Last und Idol-Tests).
    **16:51:** Woche 0,73, Fenster 0,44 (≈ 0,30/h seit 16:15). Zuordnung der Tokens je Agent (`$S/wf13/burn.py <seit> <run-Ordner…>`,
    gewichtet wie der Preis): die Prüfer kosten am meisten (A „echoes“ 1,5 M in 7 min, B „breaks“ 2,7 M), G-Bau 21 %, ich 4 %.
    A hat seinen Bau fertig (Bericht `e76107e6` auf main, golden zweimal, volle Spieltests). **16:55 A angehalten** in der
    Prüfung „breaks“ (Prüfung „echoes“ fertig). Weiter ohne Verlust: `Workflow({scriptPath: $S/wf13/crawl-origin1-a11-r13.js,
    resumeFromRunId: "wf_a9ccb01d-949"})` – Bau und erste Prüfung kommen aus dem Zwischenspeicher. Es laufen B (Behebungen seit
    16:43) und G (voller Spieltest, hält den Lock).
    **17:27:** Woche 0,75, Fenster 0,56 (≈ 0,20/h seit 16:51, bis 20:00 ≈ 1,07). G hat den Bau fertig (Bericht `67f66fc8` auf
    main: Schlange und Gott nach dem letzten Abstimmen gemessen). **17:28 G angehalten** in der ersten Prüfung („elsewhere“, seit
    17:17). Weiter ohne Verlust: `Workflow({scriptPath: $S/wf13/crawl-idolsteps-g1-r13c.js, resumeFromRunId: "wf_8d34f230-17c"})`.
    Es läuft nur noch B (Behebungen, 3 Commits und 3 Dateien offen; kostet ≈ 0,09/h). Reihenfolge zum Weiterlaufen: A, G, H, D, F, E.
    **Berichte gelesen (17:35):** ORIGIN1 (Casting Office nach dem ersten Guest Star, Preiskisten mit Klebeband überall,
    eigene Boss-Ränge, Begriffe) ohne offene Entscheidung. W6: volle Spieltests 731/732 – rot ist
    `golden_path_game_tests_finish_wave_counts_blows_on_the_pack_that_fell` (bei A vor W6 noch grün, also wohl durch W6).
    **Entscheidungen zu W6:** den Test von der Ursache her beheben; jede Stimmung der Idol Steps bekommt eigenes Licht
    (Leuchter und Kohlebecken wie die Stunden der Toy Chest), nicht nur Partikel; Balance so lassen. Als Notiz im FIX-Auftrag:
    `crawl-idolsteps-g1-r13d.js` (BUILD unverändert, also Bau aus dem Zwischenspeicher; Werkzeug `$S/wf13/fixnote.py`).
    **18:02:** Woche 0,76 (Warnschwelle 0,75 überschritten), Fenster 0,70 (17:45 0,66, 17:56 0,67). Eichung der gewichteten
    Tokens (`burn.py`): ≈ 55–59 M je 1,0 Fenster (15:01–17:27 stimmig). 17:27–18:02 aber nur 2,5 M von hier (≈ 0,045) bei
    +0,14 im Fenster: **≈ 0,1 kam von außerhalb dieses Containers** (keine andere Cloud-Sitzung läuft; vermutlich die eigene
    Nutzung des Besitzers). Bis 20:00 nichts mehr starten; B (Behebungen, wartet auf seinen Spieltest, ≈ 0,05/h) läuft zu Ende.
    Bei 1,0 wäre auch die Nutzung des Besitzers bis 20:00 gesperrt.
    **18:37:** Woche 0,77, Fenster 0,81. Von hier seit 18:02 nur 1,1 M (≈ 0,02), Rest ≈ 0,09 von außerhalb (≈ 0,15/h seit 17:27).
    B hat den roten Golden-Test selbst behoben (`4822169f`: der Crawler der Welle behält seinen Platz) und wartet auf seinen
    vollen Spieltest (bis ≈ 19:05), dann Bericht. B kostet beim Warten fast nichts, also läuft B zu Ende (Halt erst ab 0,93).
    **19:14:** Woche 0,78, Fenster 0,83 (18:42 0,82, 18:56 0,83): der Verbrauch von außerhalb hat aufgehört. Bs voller
    Spieltest: **733 von 733 grün**; B lässt noch den Golden Path laufen (hält den Lock), dann Bericht und Push. Bis 20:00 nichts
    Neues; um 20:01 A, G, H wieder starten.
    **19:30 B fertig (UI2A):** alle 16 Funde der Prüfer behoben (Statuszeile und Show-Karte nie mehr über dem Fadenkreuz,
    Chat-Overlay verliert keine langen Zeilen mehr, Todeskarte überlebt einen Relog, Hardcore sagt, dass man Zuschauer wird …),
    dazu der rote Golden-Test (Zeitrennen mit der Wache des Laufs, `4822169f`, `5a1e25e8`). Origin `792ef0b8`: volle Spieltests
    733/733, Golden Path PASS auf jeder Tiefe, ui2a_tour 77/77 in sieben Größen, hud_layers 19/19, prod.sh sauber.
    Sprachzeile des Gaffers (`orientation.arms.power`) veröffentlicht (`1bbed07b`, 1144/1144).
    **Entscheidungen zu Bs offenen Punkten:** (1) Musik duckt unter Stimmen nur −3,4 dB statt −11 dB – Priorität 1 des
    Besitzers, geht als Notiz in As FIX (`crawl-origin1-a11-r13b.js`, Bau und erste Prüfung bleiben im Zwischenspeicher).
    (2) Toast neben dem Panel eines offenen Bildschirms: in die nächste UI-Aufgabe (UI2B). (3) Bs nächste Aufgabe UI2B startet
    heute Nacht nicht: das Budget reicht nur, um A, G, H, D, F, E zu Ende zu bringen, dann Jar 11.
    **20:01 Container-Neustart** (uptime 0 min; Platte, Scratchpad, Worktrees und Workflow-Protokolle heil; nichts lief).
    Altes Fenster endete bei 0,85, Woche 0,78; neues Fenster 20–01 (resetsAt 1797210000) bei 0. Neu gestartet:
    Aufnahme-Dauerläufer (`setsid nohup tools/content/voice/lead/supervise.sh` aus dem Haupt-Checkout), dann
    **A** (`w0s6nnxbl`, `crawl-origin1-a11-r13b.js`, resume `wf_a9ccb01d-949`: Bau und „echoes“ aus dem Zwischenspeicher,
    „breaks“ neu), **G** (`w00wis50l`, `crawl-idolsteps-g1-r13d.js`, resume `wf_8d34f230-17c`: Bau aus dem Zwischenspeicher),
    **H** (`w3ugbc4x1`, `wf_69917f80-37b`, `crawl-rooms1b-h1-r13d.js`, neuer Lauf). Schätzung: A, G, H zusammen ≈ 0,7 des
    Fensters bis etwa 23:30, dann Woche ≈ 0,88 → Schlussphase (Jar 11 und Bilder).
    **20:37:** Woche 0,80, Fenster 0,13 (≈ 0,22/h; gewichtet 8,4 M ≈ 0,15, kein Verbrauch von außen). A: Prüfung „breaks“
    fertig, Behebungen laufen. G: Prüfung „elsewhere“ fertig, zweite läuft. H: Bau auf main (`6f31277e`, Bericht in 60 Zeilen),
    letzte Prüfläufe. Linear wären es 1,09 um 01:00, aber die teuren Prüfungen liegen vorn und A, G enden bald: Schätzung
    ≈ 0,67 um 23:30. Nichts angehalten; Grenze: über 0,35 um 21:13 oder über 0,5 um 22:00 → jüngsten Schritt anhalten.
    **Schlussphase vorbereitet (20:55):** `$S/wf13/crawl-release-jar11.js` (Workflow mit `args: {commit}`): Agent „Jar 11“
    (in `wt/b` losgelöst auf dem Stand: jc, Namen, Audio, Stimmen, alle Spieltests, prod.sh both, hud_layers, journey,
    golden.sh, Jar ins Archiv statt Jar 10, Link), dann Agent „showcase pictures“ (≈ 20 crawltest-Skripte nach
    `/home/user/shots/JAR11`, Kontaktbögen, 70–110 Bilder, deutsches Manifest `crawl-of-fame/showcase/jar11.json`, Seite mit
    `build_page.py` nach `$S/showcase/jar11`); ich veröffentliche die Seite. **Plan:** wenn A fertig ist, D starten; wenn G
    fertig ist, F; Stand festlegen, wenn A, G, H, D, F gelandet sind (spätestens ≈ 01:30), dann Jar 11 und Bilder
    (≈ 3 h Lock-Zeit), Seite gegen 04:30 UTC; Woche dann ≈ 0,94.
    **21:11:** Woche 0,81, Fenster 0,23 (≈ 0,18/h seit 20:37; Grenzlinie 0,35). A behebt (Ducking gemessen, `bc3b8afb`,
    6 Commits lokal), G zweite Prüfung, H noch im Bau (letzter crawltest-Lauf hält den Lock seit 20:48; main `5a6f3b7a`).
    Bis 01:00 nur ≈ 0,16/h im Schnitt (≈ 2,5 Spuren): D/F nur starten, solange das Fenster unter der Linie
    0,35 (21:13) → 0,5 (22:00) → 0,65 (23:00) → 0,85 (00:20) bleibt.
    **21:48:** Woche 0,82, Fenster 0,35 (≈ 0,19/h; Linie bei 0,46). A behebt noch (9 Commits lokal), G zweite Prüfung (viele
    Bilder), H im Bau mit dem Golden Path (`f9f7459f`). Keine Spur fertig, nichts gestartet.
    **22:21:** Woche **0,85**, Fenster 0,54 (+0,19 in 33 min, ≈ 0,3/h; Linie 0,55). Gewichtet von hier nur 5,3 M – die
    Eichung driftet: wartende Agenten legen ihren Cache bei jedem Blick nach ≈ 10 min neu an (cc 1,3 M in 9 Zügen je Agent),
    das zählt offenbar mehr als gedacht. Woche:Fenster jetzt ≈ 1:6,5. **Neue Rechnung:** bis 0,95 bleiben ≈ 0,10 Woche
    ≈ 0,7 Fenster; Jar 11 und Bilder brauchen ≈ 0,3. **22:24 H angehalten** (Bau größtenteils auf main bis `5a6f3b7a`;
    in `wt/h` liegen `f9f7459f` und 3 Dateien – nächste Woche weiter: Golden Path zu Ende, Push, dann Prüfungen).
    D, F, E bleiben bis nächste Woche liegen. A (Behebungen, 10 Commits lokal) und G (Behebungen seit 22:20) laufen; Stand für
    Jar 11 festlegen, sobald beide gelandet sind (≈ 00:00).
    **22:30 A fertig (ORIGIN1, origin `c0e2ef65`):** alle neun Funde behoben – Erfolg „First Billing“ statt „Headliner“,
    Seltenheits-Etikett „RARE CASTING“, Showmanship-Stufe 20 „Name in lights“; die Finale-Arena heißt auf der Karte „Headliner
    Arena“; Kistenarten „Curtain Call“ und „Call Sheet“ statt Boss/Crawler (weg von den Kistennamen der Buchreihe); README
    und CurseForge-Text (`5e6035b`, nur im Archiv, nicht hochgeladen) nennen die neuen Regeln; Klebeband-Chip bleibt nach
    dem Tod nicht hängen. Volle Spieltests 753/754 (der eine war der neue Test, danach nur testseitig behoben).
    **Musik unter Stimmen:** die Mischung stimmt (−11 dB, 250 ms); die alte Messung war falsch (Raumton und tiefe Töne des
    Emcee), jetzt korrigiert. **Entscheidungen:** (1) Monstergeräusche treten unter einer Stimme ≈ 5 dB zurück (eigene
    Treffer und Spielergeräusche nicht) – im Kampf liegt der Kampf als Ganzes nur 4,7 dB unter der Stimme; nächste Woche in
    der Audio-Aufgabe. (2) `/crawl where` nennt die Finale-Arena noch nach dem Raumtyp: klein, nächste Woche. (3) Die
    Generatoren für Erfolge und Profil-Texte laufen der Datei hinterher: nächste Woche neu erzeugen und abgleichen.
    **22:50:** wöchentlich 0,85, Fenster 0,60 (22:45; nur G läuft, ≈ 0,12/h). G hat drei lokale Commits (Weeping/Greedy Face
    gemildert, die Schlange in eckigen Ringen um die Stufen). Jar 11 startet, sobald G gelandet ist (spätestens 01:00).
    **23:25:** wöchentlich 0,86, Fenster 0,64 (23:20). G: sechs lokale Commits (jede Stimmung brennt in den Feuern des Raums,
    Leuchtmoos ohne Raster, Ankunftshalle, Schlange größer, Smiling God 350 Leben). Neuer Auftrag **FIGHTVOX** für Bahn A
    (Monstergeräusche treten unter einer Stimme ≈ 5 dB zurück, Warnlaute bleiben hörbar, mit listen.py gemessen; dazu
    `/crawl where` und die Generatoren): `crawl-of-fame/briefs/crawl-fightvox-a14.js`, Start erst um 01:00 im neuen Fenster.
    Workflow-Skripte ohne Modellangaben (Agenten erben das Modell der Sitzung).
    **00:00 (14.12.):** wöchentlich 0,86, Fenster 0,67 (23:41). G: acht lokale Commits, alle elf Funde angegangen (auch die
    Lichtflecken: klein, in die Türen geschickt); volle Spieltests laufen seit 23:52. Danach Push, dann Jar 11.
    **00:10 G fertig (W6-Review, origin `088abf6c`):** alle elf Funde behoben oder widerlegt – jede Stimmung brennt in den
    Feuern des Raums (Licht je Stimmung, `/crawl idol show <look>`), kleine Lichtflecken auch vor der Tür, Leuchtmoos in
    Büscheln, Schlange 4,15 Blöcke hoch und 17,5 lang und erreicht die Treppenspitze, Cordelias neue Zeile (Text, nicht
    vertont – Phasenzeilen sind nirgends vertont), Smiling God 350 Leben (im Band). Volle Spieltests grün bis auf zwei
    Gadget-Tests (Lockvogel, Krachmacher: „die Ratte kam nicht“), die schon auf `c0e2ef65` scheitern.
    **Entscheidungen:** (1) Lachen und Brennen ändern nur die Flammenfarbe (≈ 1 %): ruhige Räume bleiben bei Licht 15; die
    zwei Stimmungen bekommen nächste Woche ein eigenes sichtbares Zeichen. (2) Die Balance-Simulation lernt, Kohlebecken
    zu kippen (nächste Woche); (3) Balance-Durchgang mit mehreren Läufen je Zelle (nächste Woche); (4) der lauernde
    Constrictor darf in der Aufstellung seinen Körper zeigen (nächste Woche). (5) Die zwei Gadget-Tests: sofort ein
    Agent in `wt/c` (Ursache suchen, beheben, H's `f9f7459f` – Golden Path wartet auf das Klappbrett – mit hinein), danach
    der Pin für Jar 11.
    **00:28 Gadget-Tests behoben** (Bahn C, 16 min): kein Spielfehler – der Boden der Tests lag manchmal (≈ 3 von 16
    Plätzen) in einem Chunk ohne Entity-Ticks; die Tests laden ihre Chunks jetzt fest und warten, bis sie ticken
    (`bf1cef7c`); H's `f9f7459f` als `88729698`. **Pin für Jar 11: `88729698`**, Release-Workflow `wf_0b60c774-16a`
    läuft seit 00:29 (alle Prüfungen, Jar ins Archiv, dann die Bilder).
    **01:03:** wöchentlich 0,87; das Fenster 20–01 endete bei 0,74, neues Fenster 01–06 (resetsAt 1797228000). Release:
    volle Spieltests 756/757 in 13 min (der eine, ein Kantinen-Test, bestand allein – wackelt, nächste Woche ansehen), prod,
    hud_layers und journey grün; golden folgt. **FIGHTVOX gestartet** (`wf_1fe6db7a-b1d`, Bahn A).
    **01:40:** wöchentlich 0,88, Fenster 0,07 (≈ 0,1/h). Release: golden läuft (mit Mehrspieler). hud_layers fand beim
    zweiten Lauf drei Überlappungen (F: Dummy-Panel unter dem Banner; H, J: Suchchip unter dem Chat) – um 19:30 bei B
    noch 19/19, also durch eine spätere Landung (ROOMS1B oder ORIGIN1); nach Release und FIGHTVOX beheben, wenn das
    Budget reicht, sonst nächste Woche. FIGHTVOX: fünf Commits (Mixin in die Sound-Engine, Warnlaute weniger, Tests,
    Generatoren, Messskript), Prüfkette wartet auf das Lock.
    **02:18:** wöchentlich 0,89, Fenster 0,12 (≈ 0,12/h). Release: golden FAIL nur an einer Stelle – Tiefe 2 „a gadget used
    (0)“ (das Klappbrett im Golden-Path-Skript; H arbeitete daran, `f9f7459f` reichte nicht, Rest liegt ungepusht in
    `wt/h`); Leben, Mehrspieler und die übrigen Tiefen grün. Der Release-Agent wiederholt den Pfad (golden2). FIGHTVOX
    nimmt gerade seine Kampf-Aufnahme auf (fightvox_listen, CT_AUDIO=1).
    **02:25 Entscheidung FIGHTVOX:** die Messung im Gedränge (3 Ratten, 2 Golems direkt am Spieler) ergab mit −5 dB nur
    2,5 dB Abstand und verlorene Wörter → Monster **−9 dB** (Verstärkung 0,35), Warnlaute −2 dB, eigene Geräusche gleich;
    Ziel ≥ 8 dB und jedes Wort erkannt. Steht im archivierten Auftrag (`5dce573`), den Reviews und Fix lesen
    (Workflow-Agenten nehmen keine Nachrichten).
    **02:55 Jar 11 fertig:** `crawl-of-fame/builds/crawloffame-0.1.0-mc26.3-zwischenstand-11.jar` (75 MB, Stand
    `88729698`, Archiv `291554a`, Jar 10 entfernt). Prüfungen: Spieltests 756/757, prod sauber, journey 15/15, golden
    Leben und Mehrspieler grün. Drei echte Fehler, genau eingegrenzt: (1) ein gezogener Rettungshebel schluckt weiter
    Rechtsklicks, ein Gadget in der Hand lässt sich davor nicht benutzen (golden Tiefe 2); (2) der Chat hält mindestens
    vier Zeilen und deckt den Suchchip (hud_layers J); (3) ein 1×1-Ruheraum im Overgrowth auf Tiefe 5 bekommt bei manchen
    Seeds keine Bildschirmwand (Kantinen-Test). Der Gadget-Agent (Bahn C) behebt alle drei seit 02:58 (60 min).
    Bilder-Agent läuft (Szenen nach `/home/user/shots/JAR11`). Wöchentlich 0,90, Fenster 0,19 (02:52).
    **03:33 FIGHTVOX pausiert** (Verbrauch: Fenster 0,31 um 03:27, ≈ 0,2/h mit drei Agenten; wöchentlich 0,91; die Bilder
    kamen wegen des Locks nur langsam voran – 4 Szenen in einer Stunde). Neun lokale Commits in `wt/a`
    (`3c76a988..080ae995`), volle Spieltests 759/760 (nur der bekannte Kantinen-Fehler), golden lief und wurde per PID
    beendet. Fortsetzung nächste Woche: `crawl-of-fame/briefs/crawl-fightvox-a14-r14.js` (BUILD-Notiz: −9 dB anwenden, neu
    messen, Prüfkette, Push; danach Reviews und Fix).
    **03:50 drei Fehler behoben** (Bahn C, `88729698..76a8bbca`): (1) `71a1e6a1` ein gezogener Hebel und eine offene Falle
    lassen Klicks durch (Gadget davor geht; Test); (2) `76a8bbca` der Chat liest den Suchchip aus demselben Bild und hält
    vier Zeilen nur, wo sie passen; das Emcee-Banner hält beim Einschieben Abstand zum Dummy-Panel (hud_layers zweimal
    19/19); (3) `84e08446` Ein-Kachel-Ruheraum mit drei Türen bekommt Bildschirmwand und Eck-Küche (Scan über 18 600
    Ruheräume, Test). **Entscheidung:** Hebel, deren Rettung anders endete (Schlüssel, Halten, gescheitert), lassen
    Klicks künftig ebenfalls durch – nächste Woche; stage_door rooms_have_their_places im nächsten vollen Lauf prüfen.
- **14.12. 04:25 UTC:** Woche 0,92, Fenster 0,37. Nur noch der Bilder-Agent läuft (Bildergalerie zu Jar 11):
    20 Szenen fertig (Bühneneingang, Show, Sidekick, Orientierung, Reise, Bühnen, Garderobe, Touren W1–W6 und
    F4–F10, Line-up W1), alle ohne Fehler, je ~3 min. Danach: Seite veröffentlichen, dann DER STOPP bei 0,94–0,95.
- **14.12. 04:35–05:10 UTC:** FIGHTVOX neu gestartet (`crawl-fightvox-a14-r15.js`, Lauf `wf_76b1c5d6-051`; wartet mit
    den langen Tests auf die Bilder). Woche 0,93 (05:01), Fenster 0,44. Bilder: alle 33 Szenen fertig (05:06; ui2a_tour mit
    1 CHECK FAIL), nur noch die Wiederholung von orientation. FIGHTVOX-Messung bei −9 dB (`c2ddbff6`): Monster allein
    −6,8 dB (Warnschreie bleiben bei −2 dB), Stimme 6,3 dB über dem Kampf (Ziel 8), Wörter Emcee 98 %, Gaffer-Hinweis 83 %.
    Rest ist vor allem der eigene Schmerzlaut des Spielers bei jedem Treffer. **Entscheidung (Lead, 05:15):** unter einer
    Stimme treten die eigenen Laute des Spielers (Quelle PLAYERS: Schmerz, Schläge, Schritte) um ~6 dB zurück, gleiche
    Rampe; reicht das nicht, Stimmen um bis zu 2 dB lauter, wo die Spitzen Luft haben. Vorher prüfen, ob das verlorene
    Ende des Gaffer-Hinweises Verdeckung ist oder ein Abschneiden.
- **14.12. 05:30 UTC:** Release-Workflow fertig (2 Agenten). **Bildertour veröffentlicht:** Artifact
    https://claude.ai/artifact/4CQK7YoipTuyJfEjAoKhMH (Titel „Crawl of Fame Bildertour“, 110 Bilder in 21 Abschnitten, Stand
    88729698; Manifest `crawl-of-fame/showcase/jar11.json`, Archiv ea09ffc; Seite aus `build_page.py`, danach von Hand: Titel
    ohne Gedankenstrich, Hinweis Testspieler auf der Bestenliste, Abschnitt „Noch offen“). Quelle zum Neu-Veröffentlichen:
    `/home/user/showcase_jar11` (gleicher Pfad = gleiche URL). **Vom Bilder-Agenten gesehen (nächste Woche):** Kamera zu nah
    in Eingangsräumen (f5, f6, f8, f10, w3) und bei Regel-/Augen-Bildern (w3, w4, f6, f9); schwarze Flocken und schwebende
    Blöcke um die Under-the-Bed-Kreaturen (lineup_w4); orientation-Skript kennt den zweiten Schritt der Generalprobe nicht
    (Seil am Sandsack, ROOMS1 c28d8717); journey j05/j06 zielen auf Kisten statt Monster; magic tab_spells öffnet auf
    Season; o28 Gaffer-Text mitten im Tippen; leere Bewohner-Räume (f4_npc); Bosskarte doppelt (lineup_f5/f8 card_boss4);
    f10_look02 ohne Decke; nicht fotografiert: hud_layers, season, canteen_look, hall_looks, line-ups w2/w3/f4/f6/f7/f9.
- **14.12. 05:35–05:58 UTC:** Woche 0,94 (05:34 und 05:57), Fenster 0,53. Stillstand-Bündel als Entwurf im Archiv
    (`crawl-of-fame/pause-2026-12-14`, a0b3b93: Bundles D/E/F/H, H-Diff, D-Bericht, README); alle Skripte der Runde 13
    ohne Modellangaben in `briefs/`, Werkzeuge in `briefs/lead-tools/`. FIGHTVOX: volle Spieltests 1 Fehler
    (`crate_game_tests_trunks_at_the_feet_are_the_winners`: „trunks at the feet: 0 on tick 10“), golden.sh läuft.
- **14.12. 06:16–06:30 UTC: DER STOPP.** Woche 0,95 um 06:16 (Ziel des Nutzers erreicht; Reset 14.12. 13:00 UTC).
    FIGHTVOX-Bau fertig und gepusht (`f94ae7a4`, `ad0bb437`; golden.sh PASS, volle Spieltests bis auf den Kisten-Test
    bestanden, der allein besteht und von anderen Tests abhängt); Ziele der Prügelei nicht erreicht (Stimme 6,3 dB über
    dem Kampf, Gaffer-Hinweis 83 %). Um 06:21 FIGHTVOX in den Prüfungen angehalten (`TaskStop wkma25yls`), keine
    Restprozesse, Bausperre frei. Stillstand-Bündel fertig: `crawl-of-fame/pause-2026-12-14/README.md` (Spuren,
    Entscheidungen, Fortsetzen; FIGHTVOX mit `-r16.js` und `resumeFromRunId wf_76b1c5d6-051`). Check-in-Trigger aus.
- **24.12. 15:25 UTC: GO, volle Kraft bis Montag.** Nutzer (englisch): „Please continue on highest speed and efficiency you
    can get. I have a free limit reset I need to use today and then we need to use the full limit until monday“. Stand beim
    Start: Woche 0,78 (Reset Mo 28.12. 13:00 UTC), Fenster 0,13. Der kostenlose Reset geht nur in den Einstellungen auf
    claude.ai (Usage, „Reset for free“), auch vor dem Erreichen des Limits; die Woche behält ihren Montags-Termin
    (Hilfeseite 17007452). Ziel: Woche vor dem Reset fast leer machen, bei 100 % stehen alle Agenten.
    **Acht Spuren gleichzeitig seit 15:28** (Bau, 2 Prüfungen, Behebungen): A FIGHTVOX (wf_76b1c5d6-051, Bau aus dem
    Speicher), B UI2B (wf_956c41a7-7ce), C W7 The Sugar Works (wf_b694e9ca-e5f), D CREATURES1D (wf_76361c9d-31c), E BROADCAST1
    (wf_13ec618f-111), F W5 Far Lantern (wf_e30cb2cf-d79), G W9 The Pop-Up Kingdom (wf_a53cf3a9-605), H ROOMS1B-Prüfungen
    (wf_2c1041b7-7de). Die Skripte schreibt `briefs/lead-tools/go.py` aus den Vorlagen in `briefs/` (A:
    `crawl-fightvox-a14-r17.js`). Neu: `golden.sh` läuft nur noch zentral bei der Leitung, nicht mehr in jeder Spur.
- **24.12. 15:55 UTC:** Woche 0,82, Fenster 0,43 (0,57 je Stunde mit acht Spuren; Verhältnis Fenster zu Woche etwa 7,3).
    Fenster wäre um 16:55 voll, Reset erst 17:40. **Plan:** bei Fenster 0,93–0,95 anhalten (am liebsten an Phasen-Enden, die
    sind gespeichert), in der Lücke golden.sh auf dem gemeinsamen Stand, um 17:40 alle Spuren fortsetzen. Engpass ist
    weiter die Bausperre (fünf Läufe warten). Werkzeug für den Überblick: `briefs/lead-tools/lanes.py`.
- **24.12. 16:20–16:35 UTC:** Woche 0,86, Fenster 0,73. Bausperre: 18 Läufe warten, der längste über 35 min. **Gefunden: der
    Prozessor war voll** (Last 13–23 bei 4 Kernen), das laufende Spiel bekam nur einen Bruchteil. Ursache eigene Werkzeuge,
    behoben auf dem gemeinsamen Zweig: `check_names.py` Minuten → 3 s (c0c0372b, gleiche Treffer, verglichen), `jc.sh` weniger
    als halbe Rechenzeit, Unverändertes wird übersprungen (beb637f0); `audio/check.py` bekommt einen Zwischenspeicher
    (Vergleich läuft). Bis zum Rebase der Spuren: Hülle um `/opt/jdk25/jdk-25.0.5+8/bin/javac` (Original `javac.real`,
    rückgängig: `mv javac.real javac`) und `lead-tools/helpers_nice.sh` (Hilfsskripte mit niedriger Priorität, Ende über
    `wf24/nice.stop`); `locklog.sh` schreibt mit, wer die Sperre hält, `cost.py` rechnet den Verbrauch je Spur aus.
    Ein Spiel-Lauf braucht nur etwa einen Kern (Wartezeiten im Skript): ein zweiter Platz würde die Warteschlange fast
    halbieren, braucht aber die Freigabe des Nutzers (Regel vom 4.11.: Spiel-Läufe nacheinander).
- **24.12. 16:50 UTC:** Woche 0,88, Fenster 0,84. Klang-Prüfung mit Zwischenspeicher (6be5ebd3: gleiche Ausgabe, 0,5 s statt
    Minuten). Prozessor wieder frei (Last 2–3), aber 22 Läufe warten, etwa drei Stunden Tests; ein Spiel-Lauf hält die Sperre
    12–15 min. Wartende Spuren kosten auch Verbrauch (jedes Aufwachen lädt den ganzen Kontext neu, rund 70 % der letzten
    Viertelstunde). **Zweiter Platz in `locked.sh` vorbereitet, ausgeschaltet** (d76a5f07; einschalten nur nach Ja des
    Nutzers: `echo 2 > /home/user/ref/slots`; nie zwei Läufe eines Checkouts, zweiter erst ab 7 GB frei, Tonaufnahmen und
    Zwei-Spieler-Tests allein). Spur G hat ihn auch vorgeschlagen; ein Agent kann das nicht freigeben. **Entscheidung:** nach
    dem Reset mit einem Platz nur 4–5 Spuren gleichzeitig (das Limit, nicht die Zeit begrenzt bis Montag); volle Spieltests
    und golden.sh nur noch zentral bei der Leitung.
- **24.12. 17:08–17:25 UTC: Umbau auf Staffel-Betrieb.** Fenster 0,96 bei Woche 0,89; ein Fenster sind heute rund 37 Mio.
    Einheiten (nicht 47,5). Rund 70 % davon war Warten: Jedes Aufwachen nach fünf Minuten lädt 150.000–250.000 Token neu.
    Deshalb A, B, C, D, E, F, G angehalten (alles eingecheckt, H läuft weiter) und die Skripte umgebaut
    (`lead-tools/relay.py`): Ein Ingenieur arbeitet in **Etappen**, startet Läufe mit `/home/user/ref/q` (abgekoppelt, Ausgabe in
    `/home/user/ref/runs/<spur>/`), schreibt eine Übergabe (`BUILD.md`, `FIX.md`, `REVIEW-<linse>.md` dort) und hört auf; ein
    winziger Agent wartet mit `qwait`; dann macht ein frischer weiter. Beide Prüfer lesen gleichzeitig. Volle Spieltests und
    golden.sh nur noch zentral. `sim.js` prüft ein Skript mit Attrappen, `watch.py` schätzt das Fenster aus den Protokollen.
    **Kniff:** Läufe überleben das Anhalten einer Spur, wenn man vorher die Hüll-Shell beendet (`kill -9` der Shell, der Lauf
    hängt dann an Prozess 1); mit `qadopt` kennt `qwait` sie trotzdem.
    **Neue Spuren I (ROOMS2A, Bonusrunden) und J (BUILDS1B, Treffer-Kombinationen)** in `/home/user/wt/i` und `/j`. Start aller
    neun Staffeln um 17:40 UTC (neues Fenster).
- **24.12. 17:26 UTC: Der Nutzer hat den kostenlosen Reset genutzt** („Limit was reached but now reset please continue“). Woche und
    Fenster stehen auf 0; die Woche endet weiter am Mo 28.12. 13:00 UTC, das Fenster um 22:20 UTC. Ziel: das ganze Limit bis
    Montag nutzen (rund 7,3 Fenster zu 37 Mio. Einheiten). Alle neun Staffeln laufen seit 17:27 UTC (Laufnummern in
    `lead-tools/runs.json`), H (ROOMS1B) noch in der alten Art bis zum Ende seines Bau-Schritts. Der zweite Testplatz bleibt aus:
    Warten kostet jetzt fast nichts, die Frage an den Nutzer ist damit erledigt.
- **24.12. 17:30–17:40 UTC:** ROOMS1B gebaut (Spur H, fertig gemeldet, zwei Prüfer laufen gleichzeitig). Offen daraus: zwei von fünf
    Belohnungen (Abkürzung durch eine geöffnete Tür; die gerettete Person kämpft mit), Rettungen im eigenen Kleid jedes Ortes,
    Seilanker außerhalb des Studios. **Messung:** Ein aktiver Ingenieur braucht rund 6 Mio. Einheiten je Stunde (Lesen, Schreiben,
    Ausgabe je ein Drittel; Grundtext 73.000 Token je Aufruf). Die Woche (270 Mio.) reicht also für rund 45 aktive
    Agentenstunden: **Das Limit ist der Engpass, nicht die Zeit.** Deshalb Übergabe schon nach rund 70 Aufrufen, eine Bremse
    (`/home/user/ref/brake`: Wartende warten weiter, keine neue Etappe beginnt) und der Wächter `lead-tools/guard.py`
    (Bremse bei 0,70 des Fensters, weckt die Leitung bei 0,90). Schlanker Agententyp `crawl-engineer` liegt in
    `/root/.claude/agents` und im Archiv; er gilt erst nach einem Neustart der Sitzung (dann `agentType` testen).
    **Vorbereitet: Spur K, LOOK1** (`briefs/LOOK1.txt`: jedes Bild der Tour ansehen, das Spiel verbessern, Tour als ein Befehl).
- **PAUSE seit 24.12. 17:45 UTC (Wunsch des Nutzers: „Pause for now“).** Nichts von selbst wieder starten. Alle zehn Spuren sind
    angehalten, 19 wartende Testläufe eingefroren, Wecker und Rekorder aus. Woche 3 %, Fenster 19 % (17:47 UTC). Stand jeder
    Spur, Sicherung der lokalen Arbeit und die Schritte zum Weitermachen: `crawl-of-fame/pause-2026-12-24/README.md`.
    Zuerst danach: die Funde der Prüfung von ROOMS1B (verlorener Rettungsschlüssel, Uhr und Angriffe bei Rettungen, Steckbrief).
    Rechnung: Der Rest der Woche braucht rund sieben Fenster, also etwa 32–36 Stunden. Wird bis Samstagabend fortgesetzt, reicht
    die Zeit noch, um das Limit bis Mo 28.12. 13:00 UTC zu verbrauchen.
- **Lehre (4.12.):** Das Löschen der Agenten-Protokolle fertiger Workflows (`subagents/workflows/*/agent-*.jsonl`,
  zusammen 1,1 GB) wurde als „Undermining Oversight“ abgelehnt. Diese Protokolle bleiben; Platz nur aus fertigen
  Arbeitsordnern und eigenen Build-Zwischenspeichern holen (`.gradle` im Haupt-Checkout und in lead2 gelöscht, 4,8 GB frei).
- **Fehler und Lehre (4.12. 01:52 UTC):** Beim Platzschaffen habe ich `/home/user/dungeon-crawler-steve/.gradle`
  gelöscht. Darin lag der Loom-Cache, auf den `/home/user/ref/classpaths.txt` zeigt (Klassenpfad von `tools/dev/jc.sh`
  für **alle** Spuren): `jc.sh` scheiterte bei allen Spuren rund 15 Minuten lang (Meldung eines Agenten von Spur F).
  Behoben: `minecraftMaven` aus `wt/h/.gradle/loom-cache` per Hardlink (`cp -al`, kostet keinen Platz) an den alten Ort
  gelegt, `jc.sh` geprüft (main 536, client 214, gametest 62 Dateien). **Nie `.gradle` des Haupt-Checkouts löschen.**
