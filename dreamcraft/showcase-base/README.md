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

## Was dabei gelernt wurde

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
