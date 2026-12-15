# Inventory Profiles Next: Werkzeug wird vor dem Bruch getauscht (Test 15.12.2026)

Discord-Frage von ehue: „the notification when your item is low durability and it replaces it with another … i wouldnt
want it to replace before it breaks basically / is that possible as a player to change?“

Getestet in Dreamcraft V1.6.8 (26.3) mit dctest `-Pscene=refill` (Modpack-Repo `tools/dctest`, `Refill.java`,
Commit `32598b3`). Die Szene baut eine Spitzhacke im Überlebensmodus an Stein ab, mit einer frischen Ersatz-Spitzhacke im
ersten Inventarplatz, und protokolliert jeden Tick die Haltbarkeit in der Hand, die Meldungen in der Aktionsleiste und
ob getauscht oder nach dem Bruch nachgelegt wurde. Ergebnisse und Antwort: `memory/dreamcraft-projekt.md`, Abschnitt
„Stand 15.12.2026 – Discord ehue: Werkzeug wird vor dem Bruch getauscht“.

## Ergebnis

Das ist die Funktion **Auto Refill** von Inventory Profiles Next 2.3.8 (Client-Mod). Dreamcraft lässt sie auf den
Standardwerten von IPN; die Pack-Config schaltet nur die Nachfüll-Symbole ab. Jeder Spieler kann es selbst ändern.

| Lauf | Einstellung | Was passiert (Eisenspitzhacke, 250 Haltbarkeit) |
| --- | --- | --- |
| A | wie ausgeliefert | Warnung bei 25, 20, 15 („Durability is: 25 Replacing at: 10“, dazu ein Ton). Bei 10 getauscht („replaced with“), die alte Spitzhacke (10 übrig) liegt im Inventar. |
| B | „Replace Tools Before They Break“ aus | Keine Warnung. Bis 1 benutzt, bricht, im nächsten Tick liegt die Ersatz-Spitzhacke in der Hand („replaced with“). |
| E | wie B, dazu „Notifications Without Tool Protection“ an | Warnung bei 15, 10, 5 (ohne „Replacing at“), bricht, Ersatz kommt in die Hand. |
| C1 | „Allow Some Non Enchanted Gear to Break“ an | Unverzauberte Eisenspitzhacke (Haltbarkeit unter 500) bricht, Ersatz kommt in die Hand. |
| C2 | wie C1, Spitzhacke mit Effizienz I | Wird weiter bei 10 getauscht. |
| D | Linke Alt gehalten („Disable Refill for Tools While Holding“) | Geht im Pack nicht: Linke Alt öffnet das Radialmenü von Effortless Building. Es wird nicht abgebaut, IPN tauscht nicht und legt nach dem Bruch nichts nach (Test: der Server nutzte das Werkzeug ab). |

Wege zu den Einstellungen (beide im Spiel geprüft):
- Esc → kleines Listen-Symbol „Mods“ (fünftes Symbol in der Reihe unter Advancements/Statistics) → „Inventory
  Profiles“ suchen → anklicken → Einstellungs-Symbol oben rechts. IPNs Zahnrad im Inventar ist im Pack ausgeblendet
  (seit V1.4.3).
- Im Spiel R halten und C drücken. R ist im Pack auch Combat Roll, Walkers-Fähigkeit, JEI-Rezept, Tech-Reborn-Sprint und
  Iris-Shader-Neuladen; C ist auch Zoomify.

Im Reiter „Auto Refill“ steht „Replace Tools Before They Break“ auf der ersten Seite (Bild 02).

## Dateien

| Datei | Inhalt |
| --- | --- |
| `01_uebersicht_test.png` | Vier Bilder: Warnung bei 20, Tausch bei 10, Bruch und Ersatz mit der Einstellung aus, die Einstellung. |
| `02_einstellung_fuer_discord.png` | Englisch, zum Posten: Weg zu den Einstellungen und die markierte Option. |
| `03_pausenmenue_mods_symbol.png` | Pausenmenü: Die Symbol-Reihe, ganz rechts das Listen-Symbol von Mod Menu („Mods“). |
| `04_linke_alt_oeffnet_effortless_menue.png` | Lauf D: Linke Alt gehalten öffnet das Radialmenü von Effortless Building. |
| `05_auto_refill_weiter_unten.png` | Reiter „Auto Refill“ weiter unten: „Disable Refill for Tools While Holding“ = Alt, „Allow Some Non Enchanted Gear to Break“, „Max Durability Threshold“ 500. |
| `06_r_plus_c_oeffnet_einstellungen.png` | Nach R halten + C im Spiel: IPN-Einstellungen offen. |
| `test_refill1.txt` | Protokoll Lauf 1 (A, B ab 14, C1, C2, D, Menüs, Tastenbelegung R/C/Linke Alt). |
| `test_refill2_A_B_E.txt` | Protokoll Lauf 2 (A, B ab 27, E; Chat ausgeblendet für saubere Bilder). |
| `make_images.py` | Baut 01 und 02 aus den Bildschirmfotos (`python3 make_images.py $SP fonts/Inter-SemiBold.otf`). |
