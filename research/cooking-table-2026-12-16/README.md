# Cooking for Blockheads: Kochtisch geht nicht (Discord, 16.12.2026)

**Meldung (ein Spieler per Discord-DM, 16.12.2026 04:00):** „Hey ive been playing the dreamcraft pack and the cooking for
blockheads mod seem to be broken the kitchen table wont work“. Auftrag des Nutzers: „Fix das noch und lad dann
selbstständig die nächste Version hoch.“

## Ursache

- **Not Enough Recipe Book (NERB) 0.5** (Optimierungs-Mod, entfernt das Vanilla-Rezeptbuch) umhüllt
  `RecipeManager.finalizeRecipeLoading → unpackRecipeInfo` und gibt außer im Modus DISCOVERED eine leere Liste zurück.
  Der Server hat dadurch keine Rezept-Displays.
  - Im Test: 17131 Rezepte, nur 121 mit Display. Das sind die Market-Angebote von Farming for Blockheads, die Beach
    Craft seit 3.4.8 selbst wiederherstellt (`MarketDisplaysMixin`). `minecraft:bread` hat 0.
- **Cooking for Blockheads** (`KitchenMenu.broadcastRecipesForResultItem`) schickt die Rezepte des gewählten Essens als
  Displays (`listDisplaysForRecipe`). Gekocht wird über die Display-ID (`getRecipeFromDisplay`).
  - Folge: Der Kochtisch zeigt die Liste der kochbaren Sachen (die kommt ohne Displays aus). Ein Klick auf ein Essen
    bringt aber kein Rezept („Select an item on the right to see its recipe.“), und nichts lässt sich kochen.
- **NERB 0.6.2** (11.11.2026) ruft das Original auf und behält die Displays (16168 von 17131). Rezeptbuch-Pakete blockt
  es weiter, jetzt über eigene Regeln (`RecipeBookRules`, Server-Config `recipeBookMode` DISABLED).

## Lösung: Dreamcraft V1.6.9 (16.12.2026)

- Not Enough Recipe Book 0.5 → **0.6.2** (Datei 9563287).
- ShatterLib 0.7.0-beta.1 → **0.7.0-beta.5** (9573422). NERB 0.6.2 braucht mindestens beta.3. Nur NERB hängt im Pack
  an ShatterLib. Projekt 916747 („shatterbyte-lib“); das Projekt 649993 „ShatterLib“ ist ein anderes (1.16.5).
- Cooking for Blockheads 26.3.0.2 → **26.3.0.4** (10031261). Kleine Fixes des Autors:
  - Das Menü schließt, wenn man weggeht (`stillValid`).
  - Spüle und Milchkrug rechnen auf Fabric in Tropfen (81000 pro Eimer). Alte Füllstände werden beim Laden umgerechnet.
  - Braucht Balm ≥ 26.3.0.3, das Pack hat 26.3.0.3.
- **`config/nerb-client.json5` mit `buttonMode: "TOGGLE"`**, neu in den Overrides.
  - NERB 0.5 hatte TOGGLE als Standard (Datei `nerb-common.json5`, nicht im Pack).
  - 0.6.2 liest `nerb-client.json5` und `nerb-server.json5` und hat HIDDEN als Standard.
  - Ohne die Datei wäre der Rezeptbuch-Knopf im Inventar verschwunden.
- Server: Der Fix wirkt auf dem Server. Server-Pack mit den drei neuen Jars; Server-Admins müssen die drei Jars tauschen.

## Tests

dctest-Szene `-Pscene=cooking` (Modpack-Repo `26.3`, `tools/dctest/.../Cooking.java`).

- **Aufbau:** Plattform, Theke, Kochtisch und Kühlschrank (`white_fridge`) in einer Reihe. 3 Weizen im Kühlschrank, 3
  im Inventar, Überlebensmodus. Rechtsklick öffnet den Kochtisch.
- **Ablauf:** Klick auf Brot in der Liste (`handleContainerInput` PICKUP), danach Shift-Klick (QUICK_MOVE).
- **`cook_before`** (V1.6.8-Jars): Brot steht in der Liste, `recipesForSelection=null` → **FAIL**. Ergebnis: 0 Brot, 3
  Weizen im Inventar, 3 im Kühlschrank.
- **`cook_after` und `cook_after2`** (NERB 0.6.2, ShatterLib beta.5, CfB 26.3.0.4): Rezept kommt
  (`recipesForSelection=1`) → **PASS**. Ergebnis: 2 Brot, 0 Weizen im Inventar, 0 im Kühlschrank.
  - Der Kühlschrank wird also mitbenutzt.
- **Market von Farming for Blockheads** (Gegenprobe, `-Pscene=market`, Log `test_market.txt`): 109 Market-Rezepte,
  alle 109 mit Display (wie in den guten Läufen nach dem Market-Fix in V1.6.6), Kauf von Weizensamen für einen Smaragd
  klappt.
  - Beach Craft muss nichts mehr wiederherstellen: Die Zeile „Farming for Blockheads compatibility: kept …“ fehlt im
    Log. Mit V1.6.8 stand dort „kept 121 Market offers“.
  - `MarketDisplaysMixin` bricht bei vorhandenen Displays sofort ab und bleibt als Schutz für Packs mit NERB 0.5.
- **Server-Pack V1.6.9:** startet in 40 s, `/reload` läuft durch, keine Fehler. Nur die drei üblichen „Error loading
  class“-Warnungen für Client-Klassen.
- **Probelauf** `weekly_upload.py --dry-run`:
  - 253 Manifest-Dateien laden.
  - Im Server-Pack sind genau die drei Jars getauscht (211 Mods).
  - Im Client-Zip ist nur `overrides/config/nerb-client.json5` neu.

Bilder: `01_vorher_nachher.png` (deutsch), `02_before_after_for_discord.png` (englisch). Logs:
`test_cook_before.txt`, `test_cook_after.txt`, `test_cook_after2.txt`, `test_market.txt`. Bilder neu bauen mit
`python3 make_images.py $SP fonts/Inter-SemiBold.otf .`.

## Nebenbefund: Rezeptbuch-Knopf (TOGGLE) ohne sichtbare Wirkung

Szene `-Pscene=recipebutton`, Log `test_recipebutton.txt`.

- **Echter Mausklick:** Der Cursor steht auf dem Knopf (`getChildAt` = ImageButton, Sprites = Rezeptbuch). JEIs
  Overlay-Schalter bleibt aber `true`, beim Halten wie beim Loslassen.
  - Der Klick kommt also nicht bei `Button.onPress` an; ein anderer Handler im Pack fängt ihn vorher ab.
- **Direktes `onPress`:** NERBs Umschalter läuft (`isOverlayEnabled` false, beim zweiten Mal wieder true). JEIs Liste
  bleibt im Bild trotzdem sichtbar.
- **Bewertung:** Das war in V1.6.8 genauso, NERBs Knopf-Code ist in 0.5 und 0.6.2 gleich. Die Änderung in V1.6.9 ist
  also neutral.
- **Erledigt in V1.6.10 (Wunsch des Nutzers):** `buttonMode: "HIDDEN"`, der wirkungslose Knopf ist weg. JEIs Liste
  blendet man mit JEIs eigener Taste aus: Standard ist Strg+O (Strg oder Cmd plus Scancode 18, laut
  `InternalKeyMappings` in JEI 31.14; im Pack nicht per Test geprüft).
