# 08 – Offen und zu testen (Checkliste)

**Stand 30.12.2026.** Dreamcraft V1.9.2 (Client 10726956, Server-Pack 10726960) und Quest Icons 1.3.18 (10725663) sind hochgeladen. Der Community-Server läuft seit 30.12.2026, 02:39 UTC mit V1.9.2. Niemand war online, deshalb ohne Countdown, ein Neustart von 94 Sekunden. Getauscht wurden nur vier Mods und fünf Textdateien; Welt, Einstellungen und Datenpakete sind unverändert, alle 35 Korrekturen sind eingeschaltet.
Das Server-Pack ist auf CurseForge als „Server Pack“ markiert (am 30.12. nachgesehen).

**Vorgemerkt für die nächste Dreamcraft-Version (30.12.2026, Wünsche aus der Community):**
- **Gemütliche Mods zum Kochen und Einrichten:** Kaleidoscope Cookery Refabricated (CurseForge 1394201, Datei 10711082, 5,4 MiB: Wok, Suppentopf, Dampfgarer, Teekanne, Tische,
  Stühle) und Cluttered als inoffizieller Fabric-Port (1545340, Datei 10633649, 5,5 MiB: rund 1.000 Möbel und Dekoteile). Beide liefen am 30.12. in einer Kopie mit dem ganzen Pack V1.9.2:
  im Spiel 8 von 8 Prüfungen, auf dem Server-Pack mit neuer Welt ohne Fehler der neuen Mods. JEI zeigt die Rezepte von Kaleidoscope Cookery; der Mod war früher nur wegen REI ausgeschieden.
  Kleine Ergänzungen, im selben Lauf dabei: Croptopia Delight (932098, 0,1 MiB), Brewing Tea Tales (1186509, 1,9 MiB), Cultural Delights (574622, 1,2 MiB).
  Vor der Aufnahme fehlen noch: Quests (jede neue Mod bekommt welche), alte Welt, Rezept-Überschneidungen, der ganze Release-Check.
- **Nicht möglich:** Die Mods von Mama_Michelle (Mama's Merrymaking, Cottage Comforts, Happy Hallows, Herbs and Harvest) gibt es nur für Forge und NeoForge, die neuesten Dateien für 1.21.1, nichts für Fabric 26.3.
- **Platz im Server-Pack:** 498,9 von 499,5 MiB sind belegt. Idee: Beach Craft trägt 22,5 MiB Musik und Klänge, die ein Server nicht braucht. Eine Server-Fassung des eigenen Jars ohne Klänge schafft genug Platz.
- **Questbuch merkt sich, was vor dem Freischalten geschafft wurde** (noch nicht entschieden, mit Quest Icons machbar): Heute zählen `QuestServer.tick`, `onKill` und `onAction` nur Quests, deren Voraussetzungen
  erfüllt sind (`ProgressView.canStart`). Nötig sind ein Schalter im Buch, das Zählen auch bei gesperrten Quests, der Abschluss beim Freischalten (auch mehrere hintereinander) und eine Anzeige „erledigt, wartet“.
  Haken und Abgaben bleiben von Hand. Es betrifft vor allem die 26 Kampf-, 28 Beobachtungs- und 30 Orts-Aufgaben sowie Gegenstände, die vor dem Freischalten schon verbraucht sind.
- **Ruhigere Fernsicht (Idee):** Zwei Texturen von Additional Lights sind 12×12 Pixel groß und senken damit die Mipmap-Stufe aller Blöcke von 4 auf 2. Dieselben Bilder in 48×48 würden das beheben. Kaleidoscope Cookery
  bringt fünf weitere kleine Texturen (4×4) mit; an der Stufe 2 ändert das nichts, für die Behebung müssten sie mit vergrößert werden.
- **Für die nächste Weihnachtszeit möglich:** DecorationX: Christmas (1769619, 4,6 MiB) lief im selben Test ohne Fehler. Weihnachtsdeko hat das Pack mit Macaw's Holidays schon.

**Stand 25.12.2026 (mittags).** Der Community-Server läuft mit V1.9.1. Der Quarry-Test mit drei Tesserakten ist bestanden, die Obergrenze der Kühlzellen im
Fusionslabor korrigiert (Einzelheiten in `01_dreamcraft.md`).
**Für dich offen,** zusätzlich zur Liste vom 24.12.:
- Obergrenze der Rüstungen und Werkzeuge in der Fabrik von 8 auf 64 anheben? In der Kopie getestet, auf dem Server nicht geändert.
**Vorbereitet, noch nicht auf dem Server:**
- Reihenfolge im Lager: Je nachdem, welcher Teil der Basis geladen ist, landet Ware ohne eigene Schublade in den Kisten für seltene Beute (Fabrikkeller,
  End-Farmen) statt im Lagerkeller. Die Umstellung von drei Anschlüssen auf `lowest` ist in der Kopie getestet, mit und ohne geladene Fabrik. Nötig wird sie,
  sobald die Fabrik dauerhaft geladen ist.

**Stand 24.12.2026 (abends).** Der Community-Server läuft mit V1.9.0 und Quest Icons 1.3.17. Der Absturz vom Nachmittag ist behoben. Die
Insel „The Mystic Fields“ steht (Einzelheiten in `01_dreamcraft.md`). Die alte 1.20.1-Installation ist ganz gelöscht. Quest Icons 1.3.17 (10584833)
und Dreamcraft V1.9.1 (Client 10584971, Server-Pack 10584972) sind hochgeladen.
**Für dich offen:**
- Den Server-Pack 10584972 auf CurseForge von Hand als „Server Pack“ markieren (geht nicht per Skript).
- Beschreibung auf CurseForge einfügen (Übergabeseite „CurseForge Beschreibungen“). Für V1.9.0 und V1.9.1 ist sie dieselbe.
- Soll die Fabrik der Schaubasis rund um die Uhr laufen? Dafür müssten 4 bis 6 weitere Chunks dauerhaft geladen bleiben, das kostet
  rund 5 ms je Tick. Heute läuft sie, solange jemand in der Nähe ist.
- Der Server-Pack ist rund 499 von 500 MB groß. Vor dem nächsten großen Mod muss etwas weichen oder kleiner werden.
- Ohne Eile: Quest Icons und Beach Craft auf Modrinth, Mod-Vorschlag „Best in Pack“ (Issue #122) testen, `"recommendedRam": 8192` im
  Manifest. Dafür spricht eine Messung vom 24.12.: Mit 4 GB blieb der Test-Client fast stehen, als er von einem Server in eine eigene Welt wechselte.

**Stand 23.12.2026 (12:26 UTC, Community-Server auf V1.8.1).** V1.8.1 ist veröffentlicht (Client 10548119, Server-Pack
10548121) und läuft seit 12:26 UTC auf dem Community-Server. Die Showcase-Basis steht seit dem 23.12., 03:02 UTC; dazu kamen
heute die Bounce Bay, die Tiere und Bewohner und viele eingerichtete Räume. Der Spawn ist seit 12:27 UTC neu gebaut und geschützt
(Einzelheiten in `01_dreamcraft.md`). Die Absturzschleife vom 22.12. ist im Pack behoben, die abgeschalteten Kabel laufen wieder.
**Für dich offen:**
- Beschreibung und Kurztext für V1.8.1 auf CurseForge einfügen (Übergabeseite „CurseForge Beschreibungen“), falls die Fassung
  für V1.8.0 noch nicht eingefügt ist.
- Entscheiden, welche alten Sicherungen vom Server dürfen: die Welt-Archive vor V1.6.12 bis V1.8.1 und die alte
  1.20.1-Welt (30,7 GB). Ohne dein OK bleibt alles liegen.
- Umgang mit Tieren und Bauten auf fremden Claims rund um den Spawn: Der eigene Claim ist geschützt, alles außerhalb bleibt, wie
  es ist, bis du entscheidest.
- `ledger.sqlite` ist 1,69 GB groß und wächst um 100 bis 250 MB am Tag (die Schaubasis ist nicht der Grund, im Test rund
  600 Einträge je Stunde mit Besucher). Rund 760 MB davon stammen vom Zählen der Blöcke am Spawn am 23.12.: Jeder mit `clone`
  kopierte Block ist ein Eintrag. Diese Einträge lassen sich gezielt löschen (`/ledger purge`), nur mit deinem OK. Vorschlag: `autoPurgeDays = 30` in `config/ledger.toml`, dann löscht Ledger beim Start
  alles, was älter als 30 Tage ist. Nur mit deinem OK.

Bisects Tagessicherungen laufen wieder jeden Morgen gegen 3 Uhr MEZ (19. bis 23.12. sind da, nur 16. bis 18.12. fehlen).

**Stand 22.12.2026 (21:45 UTC, Community-Server auf V1.8.0).** Der Server läuft seit 21:42 UTC mit V1.8.0 (269 Mods, 597 Quests,
27 von 27 Prüfungen bestanden, rund vier Minuten offline). Die Absturzschleife vom Abend ist behoben (Details in 01, „Absturzschleife
am 22.12.2026“). Quest Icons 1.3.15 ist gebaut und auf dem Testserver geprüft, aber nicht hochgeladen.
**Für dich offen:**
- Die Beschreibung und den neuen Kurztext für V1.8.0 auf CurseForge einfügen (Übergabeseite „CurseForge Beschreibungen“).
- Freigabe für Quest Icons 1.3.15 (drei Korrekturen: Absturz durch Steinbruch und Tesserakt, Tech-Reborn-Last, Rauswurf nach
  dem Wiedereinstieg neben einem Plattenspieler).
- Entscheiden, welche alten Sicherungen vom Server dürfen: Welt-Archive vor V1.6.12 bis V1.8.0 (zusammen 31 GB) und die alte
  1.20.1-Welt (30,7 GB). Ohne dein OK bleibt alles liegen.
- `ledger.sqlite` ist auf 750 MB gewachsen. Ledger kann alte Einträge löschen (`/ledger purge`); auch das nur mit deinem OK.

**Stand 18.12.2026 (02:40 UTC, Backup-Nachprüfung).** Seit dem 15.12. kommt weiter keine Tagessicherung. Sechs
Abfragen (12, 9, 12, 12, 8 und 13 Einträge) ergeben zusammen 13 Sicherungen vom 3.12. bis 15.12.; die neueste ist vom
15.12., 02:01 UTC. Für den 16., 17. und 18.12. gibt es keine. Von der 26.3-Welt hat Bisect damit noch gar keine
Sicherung. Die einzige Kopie ist das Welt-Zip, das das Update-Werkzeug vor V1.6.12 angelegt hat
(`/sicherung-vor-V1.6.12/`, 1,49 GB, 17.12. 00:19 UTC), und das liegt auf demselben Server. Der Server läuft (26,1 h,
7,0 GB RAM, 32,6 GB Platte). Die Datei `.pxarexclude` im Server-Ordner schließt nur `plugins/NMinimap/cache*` aus;
daran liegt es nicht. Der Spawn-Claim-Wächter ist fertig (17.12., 17:42 UTC, TNT-Prüfung 26/26) und läuft nicht mehr.
**Für dich offen:** den Bisect-Support zu den fehlenden Tagessicherungen fragen; vor dem Update auf V1.7.0 ist das
besonders wichtig (das Update-Werkzeug legt vorher selbst ein Welt-Zip an). Vermutung, nicht geprüft: Seit dem Umzug am
16.12. liegen alte und neue Welt auf dem Server (zusammen über 30 GB), und das überschreitet eine Grenze der Sicherung.

**Stand 18.12.2026 (00:40 UTC, Dreamcraft V1.7.0 gebaut und getestet).** Das große Update V1.7.0 ist fertig: 67 neue
Mods, 5 Updates, Quests 372 → 438, keine RPG-Rüstung mehr in Kisten, /rtp für alle (FastRTP), Admin-Werkzeuge im
Server-Pack (InvView, Vanish). Release-Check gegen V1.6.12: 119 von 121 PASS; die beiden offenen Punkte (Zimt-Stämme
ohne Bretter-Rezept, neue doppelt belegte Tasten) sind behoben, die Nachläufe sind grün (Tasten 24/24). Der
Admin-Test auf dem Test-Server prüft jeden Befehl der Server-README: 40/40. Er fand vorher falsche Befehle in der
README (`/sethome`, `/opac`, Death Backup ohne `confirm`); die sind korrigiert (Details in 01, „V1.7.0“). Die
Übergabeseite „Dreamcraft V1.7.0“ fasst alles zusammen. Noch nichts hochgeladen.
**Für dich offen:**
- Freigabe zum Hochladen (Client und Server-Pack) und zum Update des Community-Servers.
- Die Entscheidungen auf der Übergabeseite (End-Augen, Klassen-Rüstung in den Klassen-Gebäuden, Krypton/FastBoot).
- Den JEI-Screenshot noch einmal schicken (JEI hat keine eigene Item-Größe).
- Für Simple Discord Rich Presence eine eigene Discord-App anlegen; bis dahin bleibt CraftPresence.
- Weiter offen: Bisect-Tagessicherungen, alter 1.20.1-Server (siehe unten).

**Stand 17.12.2026 (17:45 UTC, Spawn-Claim gesetzt).** Der Spawn ist ein Server-Claim (Chunks 26–31 × 13–18): Dort
spawnen keine feindlichen Mobs, es gibt kein PvP, und Spieler können nichts abbauen oder bauen. Die TNT-Prüfung ergab
26 von 26 Steinen, PASS. `/spawn set` steht bei 476 / 110 / 253, im Claim. Am ersten Tag kamen 32 Spieler, ohne
Lag-Warnung (Details in 01, „Der erste Tag mit V1.6.12“). Für Spieler, die nach dem Tod ihre Items verlieren: Death
Backup ist im Pack (`/deathbackup list`, `/deathbackup load <Nummer>`, nur für OPs). Einen Grab-Mod für 26.3 Fabric
gibt es noch nicht.
**Für dich offen:** wie unter 03:00 UTC (Bisect-Support zu den Tagessicherungen, alter 1.20.1-Server).

**Stand 17.12.2026 (03:00 UTC, die erste Nacht mit V1.6.12).** In gut zwei Stunden kamen 14 Spieler auf den
Community-Server, ohne Lag-Warnung. Nachts starben vor allem neue Spieler, meist durch den Gelid (Schnee-Zombie aus
Variants & Ventures). Der Spawn-Claim wartet weiter auf iwaL. Seit dem 16.12. kommt keine Tagessicherung von Bisect
mehr; der Server belegt 34,9 GB, davon 30,7 GB der alte 1.20.1-Server (Details in 01, „Die erste Nacht mit V1.6.12“).
**Für dich offen:**
- Den Bisect-Support fragen, warum seit dem 16.12. keine Tagessicherung mehr kommt (die neueste ist vom 15.12.,
  02:01 UTC) und ob die Größe der Grund ist.
- Entscheiden, ob der alte 1.20.1-Server (`/alte-welt-1.20.1`, 30,7 GB) heruntergeladen und dann vom Server gelöscht
  wird. Ohne deine Zustimmung bleibt er liegen.

**Stand 17.12.2026 (00:35 UTC, Community-Server auf V1.6.12).** Bisects Katalog zog um 00:13 UTC nach. Seit 00:28 UTC
läuft der Server mit V1.6.12: 215 Mods, Quest-Buch mit 372 Quests, Open Parties and Claims, Essential Commands,
ServerCore. Der erste Versuch scheiterte an meinem Angleich-Skript; der Server war rund 10 Minuten offline (Details in
01, Lehren in 07). Für das nächste Update gibt es `tools/community-server/server_update.py` (Modpack `59837cf`).
**Für dich offen:**
- Einmal online kommen: Der Spawn-Claim läuft dann von selbst (Wächter seit 00:30 UTC). Danach am Spawn `/spawn set`.
- Die Dreamcraft-Beschreibung und die Kurzbeschreibung einfügen (Absatz unten).
- **TikTok v3 „The Dream“** ist fertig (`dreamcraft/tiktok-v3/`, siehe 06). Optional:
  - Spitzenpegel −1 dBTP: Die Ausgabe liegt bei +0,3 bis +0,6 dBFS, wie bei allen Videos mit +2 dB nach loudnorm.
  - In der Fassung mit Untertiteln verdeckt „Something huge is waking up.“ etwa 1,5 s lang einen Teil des Leviathans.
  - Die Inhaltstabelle in der `CLAUDE.md` des Archivs kennt `footage/dc3` und `dreamcraft/tiktok-v3/` noch nicht.

**Stand 16.12.2026 (22:45 UTC, Beschreibung korrigiert).** Auf der Dreamcraft-Seite standen das Bisect-Kopfbild als
`![Dreamcraft](…)` und die Überschrift mit `**`, dazu fehlten 7 Zeilenumbrüche: Diese Stellen waren im gespeicherten
Text Markdown mitten im HTML, das CurseForge dort nicht umsetzt (Details in 06). Neue Fassung: reines HTML, Bisect-Links
mit Modpack 27187, 255 Mods (Modpack `58c3e6b`, Übergabeseite Version 28).
**Für dich offen:**
- Beschreibung einfügen: Übergabeseite → Karte Dreamcraft → „HTML kopieren“ → CurseForge → Description bearbeiten →
  Source → alles ersetzen → speichern. Spätere kleine Änderungen auch in der Source-Ansicht.
- Kurzbeschreibung ersetzen: „255 mods, one story: 372 quests guide you through magic, machines, new worlds, an endless
  sea and rare pets. Minecraft 26.3 Fabric.“ (live steht noch die alte mit 251 Mods und 348 Quests).

**Stand 16.12.2026 (Beschreibung, ersetzt durch den Absatz oben).** Dreamcraft ist auf CurseForge gefeatured. Dafür gibt es eine neue, kürzere
Projektbeschreibung V16 („Less is more“, siehe 06): 14 statt 56 Bilder, davon 9 neue eigene, die meisten aus neuen
Shader-Aufnahmen. Die Seite ist halb so hoch. Die Bilder sind online (Modpack-Repo `26.3` = `7021b57`).
**Für dich offen:**
- Beschreibung einfügen: Übergabeseite → Karte Dreamcraft → „HTML kopieren“ → CurseForge → Description
  bearbeiten → Source → alles ersetzen → speichern.
- Kurzbeschreibung ersetzen: jetzt mit 255 Mods, siehe oben.
- Die Modrinth-Beschreibung ist unverändert (Stand 12.11.). Eine passende Fassung gibt es auf Wunsch.

Über dem Bisect-Banner steht jetzt fett der Rabatt („25% off your first month“, Code KASAX007; Modpack `af10706`).
Erledigt: Die Antworten an die Melder sind gepostet, der Server-Pack von V1.6.10 ist markiert. V1.6.9 ist nicht
markiert; das ist egal, weil V1.6.10 aktuell ist.

**Stand 16.12.2026 (später).** Gleich nach V1.6.9 kam **Dreamcraft V1.6.10** mit allen fertigen Fixes (Wunsch des
Nutzers, siehe 01, V1.6.10):
- Quest Icons 1.3.7 (10350876) mit dem Loot-Kisten-Fix und dem Farbschema.
- Beach Craft 3.4.12 (10350877) mit dem Flaschenpost-Fix.
- Die Zauberbuch-Quests.
- Der Rezeptbuch-Knopf ist ausgeblendet.

Dateien: Client 10350978, Server-Pack 10350999, alle freigegeben (08:15 UTC). Den Server-Pack markiert der Nutzer von
Hand. Die Wochenrunde am 18.12. bringt deshalb nur noch Tamacraft, Challenge Craft und das Challenge-Craft-Pack.

**Stand 16.12.2026.** Discord-DM eines Spielers: Der Kochtisch von Cooking for Blockheads geht nicht. Das stimmte
(schuld war Not Enough Recipe Book 0.5). Behoben mit neueren Fremd-Mods und gleich als Dreamcraft V1.6.9 hochgeladen
(Client 10348622, Server-Pack 10348623, beide freigegeben; siehe 01, V1.6.9).

**Stand 15.12.2026 (Abend).** Discord-Frage von ehue im Spiel getestet: Werkzeuge werden kurz vor dem Bruch getauscht.
Das ist Auto Refill von Inventory Profiles Next, kein Fehler. Jeder Spieler kann es selbst abschalten (Esc → Mods →
Inventory Profiles Next → Auto Refill → „Replace Tools Before They Break“). Antwort an den Nutzer gegeben, keine
Pack-Änderung. Offen nur, falls gewünscht: Ein Pack-Update setzt die IPN-Einstellungen der Spieler vermutlich zurück
(siehe Gedächtnis, Abschnitt IPN Auto Refill).

**Stand 15.12.2026 (später Nachmittag).** Gemeldet: „Loot-Kisten geben die Items nur, wenn man sie schon hat“. Das
stimmt, es war ein Fehler in Quest Icons. Die Beute der letzten Kiste wurde gelöscht. Er ist behoben und geprüft,
auch im Dreamcraft-Pack: mit 1.3.6 gaben 12 von 12 Kisten nichts, mit Fix 0 von 12. Der Fix kommt mit 1.3.7 am 18.12.
(unten in E). Derselbe Fehler bei der Flaschenpost von Beach Craft ist auf `release/3.4.12` behoben (unten in E).

**Stand 15.12.2026 (Nachmittag).** Quest Icons bekommt ein einstellbares Farbschema (Theme) für das Questbuch,
gewünscht von Darkfiend009 auf CurseForge. Es ist gebaut und getestet und kommt mit der Wochenrunde am 18.12. als 1.3.7
(unten in E).

**Stand 15.12.2026.** Discord-Frage von ehue (Waffen-Fähigkeiten auf den Zifferntasten) im Spiel getestet, Antwort an
den Nutzer gegeben. Dabei gefunden: Zwei Quests in „4. Paths of Power“ sagen, das Zauberbuch gehöre in die Nebenhand. In
26.3 wirkt es nur im Zauberbuch-Platz. Der Nutzer hat die Korrektur für die Wochenrunde am 18.12. freigegeben (unten in A).

**Stand 11.12.2026 (Abend).** Die Wochenrunde vom 11.12. ist hochgeladen und freigegeben. Aus dem Discord-Feedback
kamen abends Beach Craft 3.4.11 (10222767) und Dreamcraft V1.6.8 (10222901, Server-Pack 10222904) dazu, alle
freigegeben (siehe 01, V1.6.8). Den Server-Pack markiert der Nutzer.

**Stand 14.11.2026 (Wochenend-Update).** Alle sechs Projekte haben auf CurseForge eine neue Datei für 26.3 (Fabric):
Beach Craft 3.4.3, Tamacraft 1.3.1, Quest Icons 1.3.1, Challenge Craft 1.1.5, Dreamcraft V1.6.1 und das
Challenge-Craft-Modpack v4.3. Jede enthält mindestens eine echte kleine Korrektur. Noch offen: dieselben Versionen auf
Modrinth und für NeoForge 26.3 (nicht beauftragt), die Server-Packs von Hand als Server Pack markieren, und was mit den
Arbeitsdateien im Challenge-Craft-Pack geschehen soll (siehe 05).

**Stand 9.11.2026 (Testrunde-Erinnerung vom 5.11. abgearbeitet).** Alles, was am 5.11. zum Hochladen offen war, ist
online und von CurseForge freigegeben: Beach Craft 3.1.0 bis 3.4.0 (26.3 und 1.21.1), Dreamcraft V1.4 bis V1.6
(369 Quests in 16 Kapiteln), Quest Icons 1.3.0 mit allen Ports, Tamacraft 1.3.0 (26.3 und 1.21.1), Challenge-Craft-Modpack
v4.2. Das Challenge-Craft-Modpack v5 ist gestrichen (Pack bleibt Vanilla plus Challenge Craft, Wunsch vom 7.11.). Alle
sechs Projekte sind auch auf Modrinth (Challenge Craft freigegeben, der Rest in Prüfung).

**Getestet seit dem 5.11.:** Dreamcraft V1.5 (neue Quests im Spiel mit `qrun`, neue Welt mit Questbuch, Server-Pack-Start)
und V1.6 (Server aus dem Server-Pack + Client wie aus dem Launcher; neue 26.3-Server haben `white-list=true`, das README
des Server-Packs sagt es). Beach Craft 3.4.0: Look-Tests 11/11 im zusammengeführten Stand, 1.21.1-Port getestet.
Was unten noch offen ist, geht nur von Hand, braucht deine Entscheidung oder ist eine kleine Verbesserung für später.

**Testrunde 5.11. (automatisch im Spiel):** Alle 344 Dreamcraft-Quests lassen sich erfüllen und abholen (Szene `qrun`,
`tools/qrun_plan.py`; 317 im ersten Lauf, die 27 übrigen nach Harness-Fixes im zweiten). Die statische Quellen-Prüfung
(`tools/qsource.py`) findet für 292 von 298 Quest-Items eine Quelle im Überlebensmodus; die 6 übrigen kommen aus
Spielmechaniken oder per Code eingefügter Beute. Die Beach-Craft-Checks (Szene `bccheck`) stehen unten in D.

## Kurz: was jetzt noch bei dir liegt (9.11.)

1. **Von Hand auf CurseForge/Bisect:** Beschreibungen neu einfügen (Beach Craft, Dreamcraft, beide Challenge-Craft-Seiten;
   Übergabeseite), Server-Packs als Server Pack markieren, Bisect-Partnerkonsole (Challenge Craft RAM-Empfehlung 4 GB,
   Dreamcraft-Eintrag 19732 auf 26.3).
2. **Entscheidungen:** erledigt – Challenge Craft 1.1.4 veröffentlicht (9.11.; Korrektur vom 14.11.: nur auf GitHub und
   Modrinth, auf CurseForge kam erst 1.1.5 an), Beach-Craft-Fragen entschieden und als 3.4.2 hochgeladen (10.11.).
3. **Nur mit echten Spielern:** Quest-Buch mit echten Klicks, Server mit zwei Spielern (`/quests team`), Bosskampf mit
   Freunden, Teams und Edit-Modus von Quest Icons auf einem echten Server.
4. **Modrinth:** Prüfung abwarten; Autoren der 7 fehlenden Dreamcraft-Mods fragen (`curseforge/modrinth/AUTOREN-ANFRAGE.md`).
5. **Outreach:** 76 Entwürfe auf der Freigabeseite (Stand 9.11.), E-Mails in Portionen von 10–15 pro Tag senden.

## A. Deine Entscheidungen (blockieren die nächsten Schritte)

- [x] **Beach Craft 3.0.0 hochgeladen** (4.11., mit deiner Freigabe) – Datei 9431301, freigegeben.
- [x] **Tamagotchi 1.2.0 hochgeladen** (4.11.) – Datei 9431312 direkt über die CurseForge-API, freigegeben.
  - [ ] GitHub-Release/Tag `v1.2.0` fehlt noch (Tag-Push geht aus der Sitzung nicht), siehe [04](04_tamagotchi.md).
- [x] **Dreamcraft V1.3 gebaut, getestet und hochgeladen** (4.11.) – Client 9431378, Server-Pack 9431379.
  - [x] 9431379 ist als Server Pack markiert (geprüft am 16.12. über die Website-API, siehe 07).
- [ ] **Neue Beschreibungen einfügen** (Quellcode-Ansicht, siehe [06](06_videos_und_beschreibungen.md#4-die-curseforge-beschreibungen-finale-fassungen)):
  - [ ] Quest Icons: Seite für 1.2 (FTB-Import, 26.2) erst einfügen, wenn 1.2.0 freigegeben ist; dazu die neue
    Kurzbeschreibung von der Übergabeseite.
  - [ ] Beach Craft (3.0.0 ist veröffentlicht).
  - [ ] Dreamcraft (V1.3 ist hochgeladen).
  - [ ] Dreamcraft-Kurzbeschreibung (Summary) prüfen: stand am 2.11. noch „800+ quests“.
- [ ] **Challenge Craft: Crafter-Änderung** – der Crafter baut keine Infinite Chest und keine Casino-Geräte mehr
  (Branch `bugcheck-2026-11`). Behalten (dann 1.1.4 veröffentlichen) oder anders lösen? Siehe
  [05](05_challenge_craft.md#die-entscheidung-die-du-treffen-musst-der-crafter).

- [x] **BisectHosting-Partner-ID:** laut Nutzer (8.11.) immer 4395; beide Packs tragen sie (Dreamcraft ab V1.4.2,
  Challenge Craft ab v4.1), seit V1.5.1/v4.2 mit `pack_edit_mode=false`.
- [ ] **BisectHosting RAM-Empfehlung für Challenge Craft (Pack 27138)** steht auf 8 GB für 1–4 Spieler; die
  Beschreibung bestellt 4 GB. In der Partnerkonsole auf 4 GB senken, damit Bestellseite und Menü dasselbe empfehlen.
- [ ] Dreamcraft V1.4.2: Server-Pack 9499399 ist noch nicht als Server Pack markiert (Stand 16.12.). Optional, siehe
  den nächsten Punkt.

- [ ] **CurseForge-Beschreibungen neu einfügen** (Übergabeseite Version 20): Dreamcraft, Challenge-Craft-Modpack und
  -Mod haben Bisect-Links ohne eckige Klammern (CurseForge hatte den alten Link geleert).
- [ ] **Bisect-Partnerkonsole:** RAM-Empfehlung für Challenge Craft (Pack 27138) auf 4 GB senken (sonst „Insufficient RAM“
  auf der Bestellseite); Dreamcraft-Eintrag (19732) auf die 26.3-Version stellen (zeigt noch „Dreamcraft 1.20.1“).
- [ ] **Modrinth:** Prüfung abwarten (Stand 9.11.: Challenge Craft freigegeben; Beach Craft, Quest Icons, Tamacraft, Challenge-Craft-Pack, Dreamcraft in Prüfung); Autoren
  der 7 fehlenden Dreamcraft-Mods fragen (Vorlage `curseforge/modrinth/AUTOREN-ANFRAGE.md`).
- [x] **Beach Craft 3.4.0** fertig, 26.3 (9512111) und 1.21.1 (9518456) hochgeladen und freigegeben (8./9.11.).

- [x] **Questbuch „Paths of Power“ (freigegeben 15.12.: „Ja korrigieren wenn wir den Wochen Update machen“):** In „The
  Spell Binding Table“ und „A Book of Spells“ den Satz „hold the book in your offhand“ durch den Platz „Spell Book“
  oben links im Inventar ersetzen und einen Satz zu den Tasten ergänzen („Spell Hotbar Slot“ in den Controls belegen).
  Text in `tools/dc_quests.py`. **Erledigt in V1.6.10 (16.12.)**, dazu der Hinweis zu Schild oder Essen in der
  Nebenhand im Einstieg.

## B. Risiken und Aufräumen
- [ ] **Die Build-Werkzeuge hängen am flüchtigen Scratchpad.** `mkpack.py` hat den Scratchpad-Pfad dieser Sitzung fest
  eingetragen und braucht dort `packdb.json` (Modliste mit Datei-Pfaden), `jars/` (Mod-Cache), `ownjars/` (Quest Icons
  1.1.0, Beach Craft 3.0.0, Tamagotchi 1.2.0), `pack/overrides` (zurzeit identisch mit dem Repo), `client_only.json`
  und `srv/fabric-server-launch.jar`. Geht der Scratchpad verloren, muss das neu entstehen (`tools/pack.py fetch`,
  Overrides aus dem Repo kopieren, Jars bauen oder von CurseForge laden) und der Pfad `SP` angepasst werden.
- [ ] **Server-Packs früherer Versionen** (geprüft am 16.12., 23:55 UTC, über die Website-API, siehe 07):
  - Dreamcraft 26.3, markiert: V1, V1.2, V1.3, V1.4, V1.4.1, V1.4.3, V1.5, V1.5.1, V1.6, V1.6.3 bis V1.6.6,
    V1.6.8, V1.6.10, V1.6.11 und V1.6.12.
  - Dreamcraft 26.3, **nicht markiert:** V1.1, V1.2.1, V1.4.2, V1.6.1, V1.6.2, V1.6.7 und V1.6.9. Jede hat ihren
    Server-Pack als Zusatzdatei. Markieren ist optional: Der Bisect-Katalog und die CurseForge-App nehmen die
    neueste Version, und die ist markiert.
  - Challenge-Craft-Modpack: v3 bis v4.7 sind alle markiert; v1 und v2 (26.2) hatten keinen Server-Pack.

## C. Dreamcraft – zu testen
- [ ] **Release-Testliste ergänzen (deine Wahl, 16.12.):** Vorschläge sind Marktplatz, Quest-Check bei jedem Release,
  Update-Test mit einer Welt der Vorversion, Zauber-Tasten, alle Dimensionen, Beach-Craft-Checkliste, Shader und
  Leistung. Die Liste selbst steht in `tools/dctest/README.md` (Modpack-Repo).
- [x] **Spell-Hotbar-Tasten (V1.6.12):** Zauber 1–4 auf X, Z, Feststelltaste und Maustaste 4, eigene Belegungen
  bleiben (Quest Icons 1.3.8, `key_migrations`). Spieltest am 16.12. grün: Update 26/26, eigene Tasten 18/18, zweiter
  Start 12/12, Neuinstallation 20/20; Selbsttest Quest Icons 205/205. Veröffentlichung mit V1.6.12 am 18.12.
- [x] **Spawn-Claim auf dem Community-Server** (17.12., 17:41 UTC): `tools/community-server/spawn_claim.py cea4ac7f
  watch` schickte über die Konsole `execute as iwaL run oclaims server claim 416 208 511 303 anyway`, als iwaL online
  war (zweite 12-Stunden-Runde; die erste endete um 12:30 UTC ohne iwaL). OPAC: „Successfully claimed the chunk(s)!“
  TNT-Prüfung hoch über dem Spawn: 26 von 26 Steinen stehen, PASS. Zuvor im Test-Client geprüft (`SpawnClaim
  -Pconsole`, 7/7 PASS). PvP und feindliche Mobs sind in Server-Claims aus (Server-Claim-Config).
- [x] **`/spawn set` auf dem Community-Server** (Nutzer, 17.12., 17:42 UTC): steht bei x 476,1 / y 110 / z 253,0
  (aus `world/essentialcommands/world_data.dat`), im Claim und 12 Blöcke östlich vom Weltspawn.
- [x] **V1.6.12 hochgeladen und freigegeben** (16.12., 22:06 UTC; Client 10365462 um 22:11, Server-Pack 10365464 um 22:16).
  Release-Check 111/115 im ersten Lauf, nach den Fixes 65/65 PASS (RUN3).
- [x] Server-Pack 10365464 ist markiert (16.12., 22:26:50 UTC). Danach zieht der Bisect-Katalog „Dreamcraft 26.3
  Fabric“ nach: bei V1.6.10 nach 29 Minuten (markiert 08:28, Katalog 08:56), bei V1.6.11 nach 24 Minuten (15:27 →
  15:50). Bei V1.6.12 kam er erst um 00:13 UTC (nach 1 Stunde 46 Minuten). Der Community-Server läuft seit 00:28 UTC mit
  V1.6.12; die Panne beim ersten Versuch und die Behebung stehen in 01 („Update auf V1.6.12“).
- [x] **Bisect-Tagessicherung:** Läuft seit dem 19.12. wieder (geprüft am 23.12.: 19. bis 23.12. sind da). Damals: Seit dem 16.12. kam keine mehr; auch die vom 17.12. fehlt (geprüft um 02:58 UTC).
  Die API zeigt 13 Sicherungen (3.12. bis 15.12., je etwa 02:00 UTC), bei jedem Aufruf eine andere Teilmenge.
  Belegt sind 34,9 GB, davon 30,7 GB in `/alte-welt-1.20.1` (Tabelle in 01). Die Welt vor dem Update liegt als Zip in
  `/sicherung-vor-V1.6.12`, aber auf demselben Server. Nächster Blick: 18.12. nach 02:00 UTC.
- [ ] **Walkers 8.4.0:** 39-mal „PlayerAbilityLibIntegration couldn't succeed“ im Server-Log (NullPointerException in
  Player Ability Lib beim Login und Respawn, abgefangen). Dazu bei 10 Logins „Serialization errors … CurrentShape:
  Failed to decode value "minecraft:empty"“ (leere Tiergestalt, der Spieler lädt normal). In der nächsten Update-Runde
  eine neuere Version prüfen.
- [ ] **Grab-Mod für den Server:** Für 26.3 Fabric gibt es keinen (Stand 17.12.; Universal Graves nur für einen
  26.3-Snapshot, Corpse und GraveStone nur NeoForge). In der nächsten Update-Runde wieder nachsehen. Bis dahin kann
  ein OP verlorene Inventare mit Death Backup zurückholen.
- [x] **V1.6.11 hochgeladen und freigegeben** (16.12., Client 10356649, Server-Pack 10356652; Release-Check 46/46 PASS).
- [x] Server-Pack 10356652 ist markiert (16.12., 15:27 UTC).
- [ ] **Spieler mit dem Crafting-Problem:** Rückfrage, welches Holz es war (verbrannter Graveyard-Baum?), ob
  Einzelspieler oder Server und welche Pack-Version. Auf Servern muss `limited_crafting` aus sein.
- [x] **V1.6.8 und Beach Craft 3.4.11 hochgeladen** und freigegeben (11.12., 10222901/10222904 und 10222767).
- [x] Server-Pack 10222904 ist markiert.
- [ ] **Datenpaket `wover-packs` in Einzelspieler-Welten:** prüfen, ob es beim zweiten Öffnen einer neu erstellten Welt
  dazukommt. Der `surface_vent`-Fix von V1.6.5 wirkt sonst nur auf Servern (harmlos).
- [ ] Die drei neuen Industrie-Quests (Mixed Metal, Advanced Alloy, Advanced Machine Frame) einmal mit echten
  Maschinen durchspielen.
- [ ] **V1.3 wie ein Spieler installieren** (`tools/prodtest`): `cf_install.py <Client> <Server>`, Hauptmenü bei
  854×480, 1366×768 und 1920×1080, jeden Knopf klicken (Mods, Rent a Server, Quit), Welt laden, J drücken.
- [ ] **Quest-Buch mit echten Klicks:** erste Prolog-Quest abhaken, Belohnung abholen, „Claim all“, eine Auswahl-Belohnung
  („Awakened Power“: ein Ring nach Wahl), Pins, Escape, verschiedene GUI-Skalen.
- [ ] **Kapitel 6 in einer neuen Welt:** Portal-Quests, Story-Quests feuern mit den Advancements, Almanac-Lesezeichen
  öffnet die richtige Seite.
- [ ] **Tamagotchi-Pfad:** Pets in Strukturen anderer Mods finden (nur mit 1.2.0), Mod-Essen füttern.
- [ ] **Dream Star:** mit echten Zutaten herstellen, Advancement „Living the Dream“, Sockel mit der 3-Sekunden-Ansehen-
  Aufgabe, Ersatzrezept darf im Pack nicht erscheinen.
- [ ] **Update einer V1.2.1-Welt:** Fortschritt bleibt, „Master of Dreams“ bietet die zweite Krone an, alte Teile der
  Endless Sea bleiben alt (weiter hinausfahren), Journal-Karte per Schleichen + Benutzen.
- [ ] **Server:** V1.3-Server-Pack aus der Zip starten (EULA), Quest-Buch, ein zweiter Spieler, `/quests team`;
  Chunky in der neuen Raft-Dimension (die Welt-Generierung war in allen Tests langsam).
- [ ] Shader an (Iris): Endless Sea und Graben ansehen, ob die neue Dunkelheit gut aussieht.

## D. Beach Craft 3.0 – zu testen (aus den Modulberichten und der Spezifikation)
- [x] Deck trägt einen Mitfahrer auch in Kurven (BcCheck 5.11.). Mit einem echten zweiten Spieler noch offen.
- [x] Selbst gebautes Floß (3.1.0): Wer per Teleport, Login oder Dimensionswechsel auf ein fahrendes Floß kommt, steht
  jetzt auf dem Deck statt darunter (Merge e6b344b, Tests `tools/content/vessel/tests/raft_3.txt`, `raft_4.txt`).
- [x] Hängematte nachts schlafen: Nacht wird übersprungen, im Nether passiert nichts (BcCheck 5.11.).
- [x] Handkurbel des Air Compressor (im Sound-Test 5.11. bedient und gehört).
- [x] Bosskampf im Test durchgespielt (Sound-Test 5.11.).
- [x] Heilung nach 30 s ohne Spieler (bctest 5.11., `tools/content/boss/tests/boss_heal.txt`): mit einem Spieler im
  Überlebensmodus in der Arena bleibt der Leviathan bei 450 von 600, ohne Spieler ist er nach 35 s wieder voll.
- [ ] Bosskampf im Überlebensmodus mit Freunden; erneutes Rufen mit Schlüssel + Ancient Crystal.
- [x] Natürliche Piratenbucht, Castaway Camp, Sunken Plane und Fishing Boat Wreck in freier Natur: in der
  Strukturprüfung 6.11. an je 5 Orten geprüft (siehe unten). Offen bleibt nur der Leuchtturm-Steg (zeigt er oft ins Land?).
- [x] **Strukturprüfung 6.11.** (`bctest audit`, Klasse `src/gametest/.../StructAudit.java`, Skripte im Scratchpad
  `audit/gen.py`): alle 19 Strukturen an je 5 Orten in 2 Welten (Seeds `bcaudit1`, `tides2`) Block für Block mit ihren
  Vorlagen verglichen, dazu jede Person (Füße und Kopf frei, Boden darunter, nicht im Wasser, keine Doppelten) und
  herumliegende Items. Gefunden und behoben (Branch `fix/structure-features`, nach 26.3 gemergt):
  - **Ashen Forge:** Basaltsäulen füllten an allen 5 Orten die Räume (1.645–2.875 Blöcke je Forge). Voss stand zweimal
    im Basalt, die Glutkrabben der Vorlage erstickten (daher die Items am Boden). Asche-Dünen fraßen die Wände, ein
    Lavasee schnitt hinein. Ursache: Features laufen nach der Struktur im selben Schritt und auch aus Nachbar-Chunks.
    Fix: Platzierungsfilter `raft:clear_of_structures` an allen Gelände-Features (Vanilla-Features als `raft:`-Kopien;
    Features ohne Höhe wie Blasenquellen, Trümmer, Eisschollen mit `whole_column`).
  - **Überlappung:** Ein Rusted Rig stand auf dem Abyssal Sanctum (Beine durch die Wände, 615 Wasser im Sanctum),
    fremde Teile in Helix Station und Port Solace. Fix: `StructurePriority` mit Rängen (Story vor Orten mit Bewohner vor
    dem Rest, Tags `raft:priority/story` und `raft:priority/people`), geprüft in `findValidGenerationPoint`, also auch
    für `/locate` und die Karten.
  - **Bewuchs und Erze:** Dschungel- und Mangrovenbäume im Leuchtturm und in Saltmere, Erzflecken in Fundamenten und
    Böden, Seetang im Coral Temple, Blasenquellen im Sanctum. Fix: derselbe Filter.
  - **Strandbar:** scharfes Sand-Rechteck mit Stufe am Hang (die Geländeanpassung `beard_thin` ebnet die Grundfläche).
    Fix: Strandbar und Camp nur auf fast ebenem Boden (9 Punkte, höchstens 3 Blöcke Unterschied).
  - **Port Solace:** In etwa 1 von 6 Städten reichte ein Teil in einen 9. Chunk vom Startchunk. Das Spiel verteilt
    Teile aber nur bis 8 Chunks, der Teil wurde nie gebaut (Fuß eines umgestürzten Turms auf nacktem Kies). Fix:
    `max_distance_from_center` 112 → 104 (Layout-Simulation: 0 von 60 Städten jenseits von 8 Chunks, gleich viele
    Teile, Rathaus mit den Story-Truhen, Glas- und Deko-Turm weiter in jeder Stadt). Der Check meldet solche Teile jetzt.
  - **Sunken Plane** ragte aus flachem Wasser (Pflanzen der Vorlage im Trockenen). Fix: Mindesttiefe 14 Blöcke.
  - **Fischerboot:** Das Meer spülte die Spinnweben-Netze weg (bis 36 Schnüre). Jetzt `cargo_net` (wassergefüllt).
  - **Rusted Rig:** Der Amboss am Kran fiel beim ersten Block-Update. Jetzt ein Heavy Core.
  - **Kontrolle mit dem Fix** (dieselben Seeds und Orte, 95 Strukturen): 0 Fremdblöcke in Räumen, 0 Pflanzen in
    Räumen, alle 36 geprüften Personen frei und auf dem Boden, keine Spinnweben- oder Krabben-Items mehr. Übrig sind
    nur gewollte Effekte (Verwitterung, Magma in der Forge, Seegras auf Wasser der Vorlage, Gras unter Blöcken wird zu
    Erde) und bei der Sunken Plane eine geflutete Lufttasche (3 Blöcke).
  - **Geändert 6.11.:** Kai wohnt jetzt in allen drei Lagerarten (Zelt, Unterstand, Boots-Unterschlupf).
  - **Bewusst so:** Die Galeone kann unter Wasser 2
    Schädel verlieren. Gleichrangige Nebenstrukturen dürfen sich weiter berühren (Ruinen und Frachter).
- [ ] Büro-Etagen und Rathaus-Treppenhaus in Port Solace ohne Nachtsicht (seit der dunkleren Dimension).
- [x] Ton: Walgesang und Blasen (BcCheck 5.11., mit Ton-Protokoll).
- [x] Dedicated Server mit 3.1.0 allein (ohne Pack) gestartet (Smoke-Test 5.11., 15/15).
- [ ] Alte Welt: harte Kante zwischen altem und neuem Gelände, Almanac beim nächsten Betreten, keine Castaway-Truhe auf
  alter Plattform.
- [x] Anglerfische im Graben gegenüber Leuchttintenfischen beobachtet (BcCheck 5.11.): an einer Stelle 5 zu 2, an der
  anderen 1 zu 6. Beides kommt vor.
- [ ] Offene Design-Fragen aus 2.0.1 entscheiden: Titanofen verdoppelt alles, Energieverlust beim Abbauen, Chunk
  Destroyer kostet leere Säulen, ein Ausgabe-Slot im Item Catcher, seltener Treibholz-Setzling, Haken zieht durch Wände.
- [x] Video zu Beach Craft 3.0: Doku „Tides of the Deep“ (18:35, `beachcraft/documentary/`), fertig am 4.11.
- [ ] Beim Filmen aufgefallen (prüfen, ggf. beheben):
  - Der Tresor des Storm Sigil (−1072 89 207) liegt unter dem Meeresspiegel (100). Die Story sagt „high above the
    water line“ (Cranes Funkspruch, Radiozeile 13, Terminal solace_3).
  - Vulkaninsel bei (−400, −300) ohne Lava an der Oberfläche, nur tief unten. Prüfen, ob die Lava-Sperre um die Ashen
    Forge (CraterLavaFeature) zu viel wegnimmt.
  - [x] In der Raft-Dimension ist jetzt Tag und Nacht wie in der Oberwelt (3.1.0).
  - [x] Der alte Leuchtturm steckt in hohen Dschungelbäumen der Nachbarinsel: Bäume halten jetzt 6 Blöcke Abstand
    zu Strukturen (Strukturprüfung 6.11.).
  - [x] Der Coral Temple liegt jetzt immer ganz unter Wasser (3.1.0).
  - Neue Gebiete der Raft-Dimension: Der Server fällt 90–180 s zurück.
  - [x] Log: „Dev warning – Untranslated Item Tags“: in 3.4.1 (9.11.) haben alle 63 Item-Tags einen Namen; JEI zeigt
    keine rohen Tag-IDs mehr. Dreamcraft bekommt 3.4.1 beim nächsten größeren Update.

## E. Quest Icons – zu testen
- [x] **Quest Icons 1.3.7** (16.12., CurseForge 10350876, mit Dreamcraft V1.6.10): „X or 1 other item“ statt „… other
  items“ (`71081dd`) und das neue **Theme** als Feature für Pack-Entwickler (Theme in den Buch-Einstellungen, sperrbarer
  Theme-Knopf für Spieler; Wunsch von Darkfiend009 auf CurseForge; siehe 02, Abschnitte 17 und 18). Die Antwort an
  Darkfiend009 hat der Nutzer am 16.12. bekommen; er postet sie selbst.
- [x] **Loot-Kisten-Fix** (`c9b97ac`, in 1.3.7): Die letzte Kiste löschte die Beute, wenn man das Item noch nicht hatte.
  Geprüft im Selbsttest (198/198) und im Dreamcraft-Pack mit der Release-Jar (0 von 12 ohne Beute,
  `research/dreamcraft-v1610-2026-12-16/`). Seit Dreamcraft V1.6.10 bei den Spielern. Die Antwort an den Melder hat der
  Nutzer am 16.12. bekommen.
- [x] **Beach Craft 3.4.12** (10350877, `cd5177f4`) mit dem Flaschenpost-Fix hochgeladen, `26.3` vorgespult, in
  Dreamcraft V1.6.10.
- [x] Quest Icons 1.2.0 und 1.3.0 hochgeladen und freigegeben (1.3.0: 26.3 = 9501059, 26.2 = 9501060, dazu 6 Ports).
- [ ] FTB-Import mit einem eigenen oder freien FTB-Buch ausprobieren: `/quests import ftbquests` (Vorschau), Bericht
  `config/questsicons/ftbquests-import-report.txt` lesen, dann `run`.
- [ ] Teams auf einem echten Server: einladen per Klick im Chat, beitreten, Server neu starten – kein leeres Team mehr.
- [ ] Edit-Modus als OP auf einem Server: Quest ziehen, SNBT bearbeiten, „Reload files from disk“.
- [ ] Mystery Reward ein paarmal öffnen (keine Creative-Blöcke).

## F. Tamagotchi – nach dem Release (1.2.0 = 9431312)
- [x] CurseForge-Datei-ID von 1.2.0 (9431312) notiert und in Dreamcraft V1.3 verwendet.
- [x] Beschreibung: seit 1.3.0 (Tamacraft) mit Modpack-Abschnitt (Struktur- und Item-Tags).
- [x] Modrinth: Tamacraft ist eingerichtet (8.11.), wartet auf die Prüfung.

## G. Challenge Craft
- [ ] Crafter-Entscheidung (siehe A).
- [ ] Wenn 1.1.4 kommen soll: Branch `bugcheck-2026-11` übernehmen, `mod_version` auf 1.1.4 – das veröffentlicht
  automatisch (Changelog liegt bereit); danach evtl. ein neues Challenge-Craft-Modpack mit 1.1.4.
- [ ] Offene Punkte aus dem Bug-Check entscheiden: Infinite Chest und Trichter/Rohr-Mods (Transfer-API), Inhalt beim
  Abbauen behalten, Update-Tag, XP vom Client, wer Bob in die Lobby holen darf, Trivia-Antwort an den Client,
  `ROULETTE_LEAVE`.
- [ ] Bob: Zielen unter Lag (`sniper_duel`) ansehen.
- [x] Modrinth hat jetzt 1.1.2 und 1.1.3 (8.11., byte-gleich mit CurseForge).
