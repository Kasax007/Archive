# Schaubasis „Dream Citadel“ – Bauwerkzeug und Entwürfe

Die große Schaubasis für den Community-Server wird als Code gebaut: Python setzt die Blöcke in ein Volumen mit
**lokalen** Koordinaten (0/0 = Mitte des Grundstücks), ein eigener Raytracer (`render.cpp`) zeichnet Bilder mit den
Texturen und Modellen des Packs. Lage, Gelände, Seed, Spielernamen und Kennungen stehen bewusst **nicht** hier
(öffentliches Repo). Sie liegen nur in `private.json` auf der Arbeitsmaschine, und jede Datei wird vor dem Kopieren
ins Archiv darauf geprüft.

## Was die Basis ist

14 Themenbereiche in der Luft und auf dem Meer, alle mit Portalen am „Hof der Welten“ verbunden:

| Bereich | Inhalt |
| --- | --- |
| Zitadelle (Mitte) | Hof der Welten mit 12 Portalen, Türme mit Aufzügen, Sternenkammer, darunter der Lagertresor (Tom's Simple Storage + Storage Drawers), die Maschinenhalle „The Great Works“ und die Bergbauebene „The Deep“ mit Portal in die Bergbau-Dimension |
| Technikinsel | Fusionsreaktor, drei Hallen (Tech Reborn, Energized Power, RFTools), Kernkraftwerk, Umspannwerk, Förderbänder und Rohrwerk, Windkraft, Gummihain |
| Farminsel | Gewächshäuser, Stall mit sieben Easy-Mob-Farm-Blöcken, Windmühle mit Müllerstube |
| Nether-Schmiede | Vulkan, Hochofen, Eisenöfen, Nether-Farmen |
| End-Turm | End-Farmen, Chorus-Gärten, BetterEnd |
| Beach-Craft-Bucht | Floß mit Solarstrom, Galeone (Kapitänskajüte, Mannschaftsraum, Schatzkammer), Leuchtturm mit Windrädern, versunkenes Heiligtum, Portal in die Endlose See |
| Sakura-Garten | Teehaus mit Küche, Pagode mit fünf eingerichteten Stockwerken |
| Zauberturm, Friedhof, Winterinsel, wilde Insel, Marktdorf, Villa, Luftschiff | Magie, Krypta mit Mob-Farmen, Schneelandschaft, Dschungel, 33 Händler, Wohnhaus, fliegendes Schiff mit Kabinen |

Alle Farmen und Maschinen speisen ein gemeinsames Lager. 14 Terminals zeigen den ganzen Bestand, eines ist mit dem
Leuchtfeuer für das kabellose Terminal verbunden.

## Dateien

| Datei | Zweck |
| --- | --- |
| `design/kit.py` | Volumen, Blockzustände, Rauschen, Malen, Verbindungen (Zäune, Mauern, Treppen), Bilder |
| `design/land.py`, `arch.py`, `props.py`, `house.py`, `sculpt.py`, `rooms.py` | Inseln, Bäume, Wege / Dächer, Türme, Brücken / Gartenmöbel / Häuser / Figuren / Räume |
| `design/tech.py`, `farms.py`, `supply.py`, `stock.py` | Maschinen mit Inhalt, Kabel, Lagerregale, Farmreihen |
| `design/d_*.py` | die einzelnen Bereiche; `d_settle`, `d_glow` (Gebäude, die nachts leuchten), `d_lamp`, `d_night`, `d_signs`, `d_clime` (Klima je Insel) sind Durchgänge über das fertige Bild |
| `design/fixkit.py`, `fixrun.py`, `d_fix.py`, `d_feed.py`, `d_dock.py`, `d_caps.py` | Änderungen an der fertigen Basis: jede Zelle mit dem erwarteten alten und dem neuen Zustand, dazu das Datenpaket mit Probelauf, Bau und Rücknahme |
| `design/d_auto.py`, `d_forge.py`, `d_fg*.py` | Fabrikinsel „Autoforge“: Insel und Halle, Maschinen mit Rezepten und Schubladen, 32 Mob-Farmen im Keller |
| `design/d_deep.py` mit `d_hoard.py`, `d_tanks.py`, `d_frost.py` | Erweiterung unter der Fabrikinsel (26.12.): Schatzkammer mit 145 Waren ohne Obergrenze samt Rotunde und Gängen, Tankhalle mit 61 Tanks und 19 Tesserakten, Frostmühle (aus Schnee wird Materie), Materie-Schmiede, Steinwerk |
| `design/d_suite.py` | „Skylight Suite“: Schlafturm mit Glaskuppel, Brücke, Rüstkammer, das „Tor der Morgenröte“ (zieht einem die Ausrüstung an), Studierzimmer mit einem Buch über alle Lagerorte |
| `design/d_crown.py`, `d_coal.py`, `d_limit.py` | Sonnenkrone (Stromquelle auf dem Fabrikdach), Kohle-Wächter für das Stahlwerk, Austausch der Obergrenzen von 509 Schubladen |
| `design/main.py` | baut alles (~2 min) und schreibt `full.npz` (Blöcke), `full.pkl` (Block-Daten, Figuren, Schilder) und `full.clime.npz` (Biome in Zellen von 4 × 4 × 4) |
| `design/vin.py`, `rc.py`, `camfr.py` | Bilder aus Kameras, Räume von innen |
| `tools/mkbase.py` | schreibt das Datenpaket (nur Funktionen), das die Basis in die Welt malt |
| `tools/mkscan.py`, `merge.py`, `scanread.py` | lesen, was auf dem Grundstück wirklich steht, und schützen es |
| `tools/stor.py`, `pwr.py`, `leaks.py`, `dark.py`, `texts.py`, `cmdcheck.py`, `cover.py` | Prüfungen am Entwurf: Lagernetz, Strom, Lecks, Dunkelstellen, Schilder, Befehle, gezeigte Mods |
| `tools/srvrun.py`, `cmp.py`, `lost.py`, `nets.py`, `mach.py`, `fluids.py`, `ents.py`, `sprof*.py` | Probebau auf dem Testserver und Auswertung |
| `design/d_feet.py`, `tools/walk.py`, `t_net.py` | Fußwege: Gehmodell (halbe Stufen, Aufzüge, Leitern), schließt Lücken an Brückenenden, prüft 33 Orte vom Hof aus |
| `tools/envs.py`, `mobsum.py`, `livewatch.py` | Energie der Schutzfelder und des gemeinsamen Speichers / Monster im Nachttest / Beobachtung des Servers (liest nur) |
| `tools/act.py`, `tour.py`, `nightadd.py`, `picsadd.py`, `duo.sh` | Rundgang und Funktionstests mit dem echten Spiel-Client |
| `tools/force.py` | sucht die kleinste Menge dauerhaft geladener Chunks, mit der alle Farmen und das Lager weiterlaufen, und die besten Stellen für die Brücken zwischen den Lagernetzen |
| `tools/tomnets.py`, `trnets.py`, `machlist.py`, `bein.py`, `chunkcost.py`, `costplan.py` | Lagernetze, Stromnetze, Maschinen und Rechenzeit nach Insel und Chunk |
| `tools/sprint.py`, `tickq.py` | Rechenzeit des echten Servers: leer im Zeitraffer / dreimal `tick query` |
| `tools/shut.py`, `empty.py`, `burn.py`, `keepcheck.py`, `look3.py` | überdachte Räume ohne Zugang, leere Räume, Brandgefahr durch Lava und Feuer, geschützte Blöcke von Spielern, Grundrisse als Text |
| `tools/wardpick.py`, `wardcheck.py`, `wardmove.py`, `gaps.py`, `wardask.py`, `wardlive.py`, `pool.py` | Schutzfelder gegen Monster: Standorte suchen, Lücken finden, Zustand auf dem Test- und dem Live-Server, gemeinsamer Energievorrat |
| `tools/where.py`, `labels.py`, `ways.py`, `modnames.py`, `mklang.py`, `design/overmap.py`, `pageshot.js` | Zutaten der Übersichtsseite: welche Mod wo steht, Schilder, Wege, Namen, Karte |
| `tools/online.py`, `online2.py`, `biglog.py`, `logscan.py`, `flq.py` | Live-Server beobachten (nur lesend): Spielerzahl mit und ohne Log, Warnungen nach Art, geladene Chunks |
| `tools/flightplan.py` | Flugtest: 45 Sekunden über der Basis fliegen und zählen, wie oft der Flug von selbst endet |
| `tools/live_design.sh`, `rehearse2.sh` | Entwurf auf dem echten Gelände rechnen und prüfen / Generalprobe des ganzen Einbaus |
| `tools/lim.sh` | führt eine Nebenrechnung mit Speichergrenze aus, wenn Server und Client laufen |
| `design/addon.py`, `d_bounce.py`, `d_life.py`, `d_home.py` | Nachträge zur stehenden Basis: Jeder ist ein eigenes Modul und bekommt den eingebauten Stand als Grundlage. Bounce Bay (Schleim-Schießstand), 156 Tiere und Bewohner, Einrichtung von Taverne, Winterhäusern, Turm, Baumhäusern und den vier runden Kellerräumen unter der Zitadelle (Weinkeller, Spielzimmer, Kristallgrotte, Expeditionsraum) |
| `design/homeplan.py`, `catalog.py`, `cat2.py`, `tools/towerplan.py`, `roommap.py`, `bsprops.py` | Hilfen fürs Einrichten: Grundrisse als Text, Bildtafeln der Möbelblöcke mit Blickrichtung, Eigenschaften eines Blocks |
| `design/stuff.py` | Inhalte der Behälter: Welcher Ort bekommt welchen Vorrat (Küche, Werkstatt, Kajüte, Labor …), dazu Briefe und Notizen der Bewohner, kleine Bücher für die Regale, Namen für die Tierporträts. Fester Zufallswert je Position, damit jeder Bau gleich ausfällt |
| `design/d_spawn.py`, `d_spawnst.py`, `addspawn.py` | Der neue Spawn des Community-Servers („First Light“): Gelände, Platz mit Leuchtfeuer, sieben Stationen mit Tafeln, das Buch für neue Spieler. Eigener Ursprung (Weltspawn = 0/0). `addspawn.py` nimmt alles zurück, was außerhalb des Server-Claims läge. Nicht hier: das Datenpaket mit den Regeln und die Bestandsaufnahme der Umgebung |
| `tools/proto/ct1.gen.py`, `ct1b.gen.py`, `ct1eval.py`, `ctx*.py`, `stackask.py`, `nodata.py` | Vorarbeit dazu: Welche Blöcke des Packs sind wirklich Behälter, wie viele Fächer haben sie, in welcher Form speichern sie, wie hoch stapelt jedes Item, welche Behälter der Basis sind noch leer |
| `tools/proto/st1.gen.py`, `run_st1.sh`, `be1eval.py` | Test dazu: jede Behälterart im Spiel öffnen, Bücher aus dem Regal nehmen, Notizen lesen, danach jeden Inhalt vom Server zurücklesen und mit dem Plan vergleichen |
| `tools/addpack.py`, `golive181.py`, `diffstate.py`, `guardtest.py`, `rehearse4.sh` | Nachtrag als kleines Datenpaket (`NAME:go`, `NAME:undo`), Einbau mit Warnung und Prüfung, Vergleich Welt gegen Plan, Probe, dass Verändertes unangetastet bleibt |
| `tools/homewalk.py`, `treewalk.py`, `roomcheck.py`, `emptyareas.py`, `empty_all.sh`, `topmap.py`, `oldcells.py` | Ist jede Etage zu Fuß erreichbar? Wo ist es noch leer? Welche Zellen eines Nachtrags stehen wieder im alten Zustand? |
| `tools/entcount.py`, `lifeeval.py`, `lf4eval.py`, `lf4path.py`, `lifewho.py`, `near.py`, `whocell.py`, `design/lifeprobe*.py` | Tiere und Bewohner: Zählung, Dauertest über mehrere Tage, Weg eines einzelnen Tiers, Lebensraum, wer steht in welchem Block |
| `tools/bounce_test.py`, `shotsheet.sh`, `sayq.py`, `chain_*.sh` | Funktionstest am Schießstand, Kontaktbogen aus dem laufenden Test, Befehle an den Testserver, Abläufe |
| `client/` | Szenen des Test-Clients dazu (`NewMods`: Rundgang, Schritte, Bilder; `CullCheck`: fehlende Blockseiten suchen); der Client selbst liegt im Modpack-Repo unter `tools/dctest` |
| `helper/` | kleine Mod nur für den Testserver: Volumen speichern, Haltbarkeit prüfen, Monster zählen |

## Ablauf

1. `design/main.py` bauen, dann die Prüfungen am Entwurf.
2. `mkbase.py OUT` schreibt das Datenpaket (~250.000 Befehle, 14 MB, 16 Kacheln). Reihenfolge je Kachel: Blöcke
   (`strict`, also ohne Nachbar-Updates), Block-Daten, Updates, Figuren. Alle Kabel kommen am Ende in **einem** Tick,
   sonst berechnen Tech Reborn und Energized Power ihre Verbindungen gegen halb fertige Nachbarn.
3. Probebau auf dem Testserver mit der echten Welt-Kopie, 12.000 Ticks Zeitraffer, Vergleich mit dem Entwurf.
4. Rundgang mit dem echten Client (Portale, Flugzonen, Hallen, Aufzüge, Terminals, Händler, Bilder bei Tag und Nacht).
5. Einbau: Sicherung, `function base:scan` (kopiert das Gelände des Grundstücks in eine leere Ecke der Endlosen See),
   Dateien lesen, `merge.py`, Entwurf mit `BASE_TERRAIN=live` neu bauen (von Spielern Gebautes bleibt stehen),
   Datenpaket schreiben, `/reload` (2 Sekunden Aussetzer, geht auch mit Spielern nach einer Warnung), `function base:go`, warten auf `BASE DONE`, Dateien entfernen.

### Nachträge

1. Modul in `design/` schreiben und mit `addon.py MODUL --npz` gegen den eingebauten Stand rechnen (`in the way` muss 0 sein).
2. `GUARD=1 addpack.py MODUL OUT` schreibt das Datenpaket. Mit `GUARD` wird jede Zelle nur gesetzt, wenn dort noch Luft oder
   genau der Block aus dem Entwurf steht. Was der Besitzer inzwischen umgebaut hat, bleibt.
3. Probe in einer Weltkopie (`rehearse4.sh`), Bilder mit dem echten Client, ein Dauertest mit `tick sprint`.
4. Paket beim nächsten Update mit hochladen (kein zusätzliches `/reload`), danach `golive181.py probe`, `place`, `clean`.

## Was dabei gelernt wurde

- **Geflügelte TamaCraft-Tiere** (drei Drachen) heben ab und zu für einen kurzen Flug ab und achten dabei nicht auf `home_radius`. Im
  Dauertest landete einer im Meer. Wilde Drachen deshalb sitzen lassen (`Sitting:1b`) oder in einen geschlossenen Raum setzen.
- **Schachfiguren in Textanzeigen:** Die Zeichen kommen aus der Unicode-Schrift und sind nur 4 Pixel breit. Mit einem Leerzeichen
  dazwischen (8 Pixel) und x-Maßstab × 9/8 steht jede Figur auf ihrem Feld.
- **Ledger** protokolliert jeden Block von `/setblock` und `/fill`. Vor einem Großbau in `config/ledger.toml`
  `sourceBlacklist = ["command"]` setzen, danach zurück.
- `execute positioned X 0 Z` mit ganzen Zahlen zentriert auf den Block (+0,5). Figuren deshalb mit `X.0 0 Z.0` setzen.
- **Dauerhaft geladene Chunks kosten mehr, als man sieht.** Regeln des Spiels: Im geladenen Chunk selbst läuft alles, auch das
  Wachstum. In seinen acht Nachbarn laufen Maschinen, Trichter und Kabel mit. Im Ring danach sind die Blöcke nur geladen und lesbar.
  Mit allen Kabelwegen als geladenen Chunks (204) blieb deshalb fast jede Maschine wach. `force.py` lädt nur noch Felder, Farmen und
  Lagerknoten; für reine Kabelstrecken reicht der äußere Ring. Tom's Simple Storage merkt sich sein Netz nach dem ersten Durchlauf:
  Fehlt dabei ein Chunk mit Kabeln, fehlt der Teil in den Terminals, bis sich am Netz etwas ändert.
- **Schallplattenspieler nicht neben andere Blöcke mit Daten stellen:** Wird ein Chunk neu gesendet (zum Beispiel nach
  Tod und Wiedereinstieg in der Nähe), fliegt der Client mit „Network Protocol Error“ raus (Cooking for Blockheads sucht
  beim Entfernen des Plattenspielers nach Nachbarn). Korrektur vorbereitet in Quest Icons (`chunk_refresh_kick`).
- **Tech Reborn:** Eine arbeitende Maschine sucht in jedem Tick alle ~13.000 Rezepte durch (1,7–2,8 ms). Maschinenreihen
  laufen deshalb nur, wenn jemand da ist (`player_detector`). Übertakter nur an Maschinen mit Hebel: Bleibt ein Rest
  Energie, sucht die Maschine sonst für immer. Korrektur vorbereitet (`techreborn_recipe_lookup`).
- **Tom's Simple Storage:** Jedes Netz braucht einen `inventory_connector`. Er findet Lager auch durch `trim`-Blöcke. Ein
  Kabelanschluss, der auf den Verteiler eines anderen Netzes zeigt, macht dessen ganzen Bestand sichtbar (Brücke).
- **Bilderrahmen** als Block setzen (`fastitemframes:item_frame`), die Mod wandelt Rahmen-Figuren beim Laden um.
- **Endlose See:** Himmel bis y 255, Wasser bis y 99. Kopien müssen darüber hängen, sonst laufen sie voll.
- **Startrampe (Tech Reborn):** wirft Tiere und Figuren, Spieler nicht (Minecraft 26.3 schickt den Stoß nur an andere).
- **Kernreaktor (Tech Reborn):** Brennstäbe arbeiten nur mit Redstone-Signal am Reaktor. Der Bauplan im Kraftwerk bleibt
  bei Hitze 0 und liefert 260 E/t.
- **RFTools-Umgebungsregler** mit dem Friedlich-Modul halten Monster fern (Reichweite bis 100 Blöcke, 0,001 E je Block
  und Tick). Neun davon stehen verborgen im Fels.
- **Energie der Schutzfelder:** Kosten je Tick = Summe der Modulwerte × π × Radius² × Höhe × 0,75 (Flug 0,004, Federfall
  und Sättigung 0,001, Friedlich 0,0015, Glück 0,002). Eine Seite eines Dimensionsspeichers (Tech Reborn, IDSU) liefert
  höchstens 8.192 E/t; braucht ein Feld mehr, schaltet es ständig aus und an. `RF.environment` senkt die Höhe
  deshalb selbst. Alle 26 Felder zusammen brauchen ~150.000 E/t. Der Fusionsreaktor (613.580 E/t) speist über acht
  Dimensionsspeicher ein; mit vier lief der gemeinsame Speicher leer.
- **Wendeltreppen und Brücken:** Halbe Stufen, je Umdrehung höchstens 6–9 Blöcke Höhe, sonst fehlt Kopffreiheit
  (`arch.helix`). Brücken steiler als 0,5 sind zu Fuß nicht begehbar, dort hängen Wendeltreppen (`skystair`).
- **Aufzüge und Tests:** Die Aufzug-Mod liest die Sprungtaste einmal je Tick und nie bei Zuschauern. Ein Testklick muss
  deshalb länger als einen Tick dauern.
- **Regionsdateien:** Halbfertige Nachbar-Chunks belegen je 4 KiB. Kopien in die Mitte einer Region legen, damit die Datei
  unter der Lesegrenze des Panels (4 MiB) bleibt.
- **Speicher (16 GB):** Server und Client zusammen brauchen ~13 GB. Nebenrechnungen nur mit `lim.sh`, und ohne eigene
  Arbeitsprozesse (die Grenze gilt je Prozess).
- **Zombie-Belagerung im Dorf:** Minecraft lost jede Nacht eine Belagerung aus (1:10), sobald ein Spieler in einem Dorf ist.
  Diese Zombies umgehen das Friedlich-Modul, weil sie geprüft werden, bevor sie an ihren Platz kommen. Nur im Biom
  `mushroom_fields` gibt es keine Belagerung (Tag `without_zombie_sieges`), deshalb liegt das Dorf im Pilzland.
- **Klima je Insel:** `/fillbiome` rundet auf Zellen von 4 × 4 × 4 Blöcken und nimmt höchstens 32 × 32 × 32 Blöcke je Befehl.
  Das Spiel verwischt die Grenzen, Prüfpunkte (`execute unless biome`) deshalb nur dort setzen, wo ringsum dasselbe Biom
  liegt. Himmel, Nebel, Musik, Gras und Laub wechseln mit; Schnee fällt nur bei weniger als Lichtstufe 10.
- **Maschinen mit Gedächtnis:** Der Umweltcontroller liest seine Module nur beim ersten Tick. Wird er erst gesetzt und einen Tick
  später gefüllt, bleibt er für immer leer. Mod-Blöcke deshalb mit ihren Daten in einem Befehl setzen (`setblock block{…} strict`).
- **Essential Commands und Flugfelder:** PlayerAbilityLib beendet jeden Flug, sobald ein Feld sich erneuert (alle 180 Ticks je
  Controller). Behoben in Quest Icons 1.3.15 (`flight_cut_off`). Der Rundgang hatte nur geprüft, ob Fliegen erlaubt ist.
- **Live-Server beobachten:** Über 4 MiB liest das Panel das Log nicht mehr, und ein gepacktes Log ist nicht kleiner (Zip ohne
  Kompression). Dann zeigen Netzwerkverkehr und das Alter der Spielerdateien, ob jemand da ist (`online2.py`).
- **Laternen** stehen nicht auf Stufen oder unteren halben Stufen, hängen aber unter ihnen.
- **Leerer Server:** Nach 60 Sekunden ohne Spieler hält Minecraft die Welt an. Geplante Funktionen (`schedule`) laufen dann erst weiter,
  wenn jemand kommt oder `tick sprint` läuft. `golive181.py` lässt den Server deshalb im leeren Zustand vorspulen.
- **Tiere bleiben, wo sie hingehören:** `home_radius` und `home_pos` (Weltkoordinaten) halten jedes Tier in seinem Bereich,
  `PersistenceRequired` verhindert das Verschwinden, `Invulnerable` schützt vor Füchsen, Wölfen und Stürzen. Verspielte Pandas rollen
  trotzdem von der Insel, deshalb nur braune und träge. Otter brauchen freies Wasser über sich.
- **Dorfbewohner gehen zu ihrem Arbeitsplatz**, egal wo sie stehen sollten: die Wirtin an den Kochtopf, der Magier an den Zaubertisch zwei
  Etagen höher. Arbeitsblöcke also dorthin stellen, wo man die Figur sehen will.
- **Möwen und Krähen** haben ihr eigenes Zuhause (den Ort, an dem sie entstanden sind). Vogelscheuchen halten Möwen von den Feldern fern.
- **Blickrichtung von Deko:** Je Mod zeigt `facing` in den Raum, zur Wand oder an ihr entlang. Vor dem Einrichten je ein Stück im Spiel ansehen.
- **Nicht alles, was nach Schrank aussieht, ist einer.** Von 315 möbelartigen Blöcken des Packs haben 117 Fächer. Bücherregale von Minecraft,
  Schreibtische, Körbe zur Deko, Geschenke und das Treibholzregal haben keine. Deshalb erst messen (`item replace block … container.0`),
  dann füllen.
- **Behälter speichern verschieden:** Minecraft-Form `Items:[…]`; Cooking for Blockheads `ItemHandler:{Items:[…]}`; Schneidebrett und Kochtopf
  `Inventory:{…}`; Servierplatte `food`; Ton-Krug `item`. DecoCraft legt den Inhalt weltweit nach Position ab, dort hilft nur
  `item replace block`. Falsche Schlüssel nimmt das Spiel ohne Meldung an, der Behälter bleibt leer. Also immer zurücklesen.
- **Behälter nur füllen, wenn sie noch leer sind** (`execute unless items block … container.* *`), und ein Pult nur, wenn noch kein Buch liegt.
- **Bücher:** Eine Seite fasst 14 Zeilen zu 114 Pixeln, ein Titel 32 Zeichen. Zeilenumbrüche vorher mit den echten Zeichenbreiten rechnen.
- **Einrichten heißt nicht zustellen:** Nach jedem Raum prüfen, ob noch jede Ecke zu Fuß erreichbar ist (`homewalk.py`).
- **Wer in ein Lagernetz baut, muss wissen, in welches.** In einer Insel liegen oft fünf getrennte Netze nebeneinander. Vor dem Anschließen das Netz vom Kabel aus
  ablaufen und für jede neue Ware nachsehen, ob dort eine Schublade sie kennt. Zwei Leitungen landeten sonst im kleinen Vorratsnetz der Maschinen.
- **Brücke zwischen zwei Lagernetzen in einer Richtung:** Ein Kabelanschluss von Netz A schaut auf einen Verteiler (`inventory_interface`) von Netz B. Mit einem Filter
  gehen nur die gewünschten Waren hinüber.
- **Tanks brauchen eine Spur ihrer Flüssigkeit.** Ein leerer Tank nimmt alles, was zuerst kommt. Mit 1 mB der richtigen Sorte (81 Einheiten) ist er festgelegt. Die
  Menge heißt in Tech Reborn `amount:{value:81L}`; eine falsche Schreibweise nimmt das Spiel ohne Meldung an, der Tank bleibt leer.
- **Takt statt Dauerlauf:** Eine Uhr je Regal (`rftoolsutility:timer`) gibt Rüstungen alle zwei Stunden frei und billige Waren mehrmals in der Stunde. So reicht die Materie für alles,
  und die Stundenmenge jeder Ware ist vorher bekannt.
- **Verbrauch je Halle lässt sich nicht addieren.** Maschinen teilen sich Vorräte und halten sich gegenseitig an. Nur der Gesamtwert über Stunden zählt.
- **Ein Test, in dem ein Vorrat unter seiner Schwelle liegt, beweist nichts über das, was dahinter steht.** Erst mit vollen Schubladen liefen Schatzkammer und Steinwerk in der Probe.
- **Spender ziehen Spieler an** (Minecraft 26.3): nur, wenn der Platz am Körper frei ist, sonst fällt das Teil heraus. Der Block vor dem Spender ist der, in dem man steht.
