# Dreamcraft V1.6.10 (16.12.2026): alle fertigen Fixes auf einmal

**Anlass:** Nach V1.6.9 (Kochtisch-Fix, siehe `../cooking-table-2026-12-16/`) fragte der Nutzer: „Ja ausblenden. Aber
warum hast du nicht direkt alles geupdated damit auch die quest rewardes und alles fixed sind??? Das ist ja dumm...“

Die fertigen Fixes waren für die Wochenrunde am 18.12. zurückgehalten worden. Sie kamen jetzt sofort mit V1.6.10:

- **Quest Icons 1.3.7:** Loot-Kisten behalten die Beute (`../quest-icons-crates-2026-12-15/`). Dazu das Farbschema
  (Theme) mit Sperre für Pack-Entwickler und „X or 1 other item“.
- **Beach Craft 3.4.12:** Die letzte Flaschenpost behält die leere Glasflasche.
- **Quests in „4. Paths of Power“:**
  - Das Zauberbuch gehört in den Spell-Book-Platz oben links im Inventar, nicht in die Nebenhand
    (`../spell-hotbar-2026-12-15/`).
  - Neu ist ein Hinweis auf die Tasten „Spell Hotbar Slot“.
  - Die Zauberleiste steht links neben der Hotbar, nicht darüber.
- **Rezeptbuch-Knopf im Inventar ausgeblendet** (`config/nerb-client.json5`: `buttonMode: "HIDDEN"`). Er hatte keine
  sichtbare Wirkung.

## Tests (alle im echten Pack, Modpack-Repo `26.3` = `eb24cf8`)

| Test | Ergebnis | Datei |
| --- | --- | --- |
| Quests im Spiel (`-Pscene=quests`, die drei geänderten Quests) | neue Texte, gut lesbar | `01`–`03_*.png` |
| `tools/qcheck.py --game` mit frischem Registry-Dump | 372 Quests in 16 Kapiteln, 0 Probleme | `test_qcheck.txt` |
| Loot-Kisten (`-Pscene=crates`) mit der Release-Jar 1.3.7 | 0 von 12 Öffnungen ohne Beute (1.3.6: 12 von 12), andere Fälle 0 von 8 | `test_crates_qi137.txt` |
| Rezeptbuch-Knopf (`-Pscene=recipebutton`) | an seiner Stelle ist nichts mehr, Drücken ändert nichts | `test_recipebutton_hidden.txt`, `04_*.png` |
| Kochtisch (`-Pscene=cooking`) | PASS: 2 Brot, aller Weizen aus Inventar und Kühlschrank verbraucht | `test_cooking.txt` |
| Server-Pack V1.6.10 auf der V1.6.9-Testwelt | oben, 372 Quests geladen, `/reload` und `list` gehen, 0 ERROR | `test_server.txt` |
| Probelauf `weekly_upload.py --dry-run` | alle 253 Manifest-Dateien laden; Unterschied zu V1.6.9 nur Manifest, Knopf-Config, Kapitel `power.snbt` (Server zusätzlich die zwei Jars und README) | – |

Quest Icons 1.3.7: 35/35 Unit-Tests beim Release-Build; der Selbsttest (198/198) lief am 15.12. auf demselben Code.
Beach Craft 3.4.12: `tools/bctest` Flaschenpost 11/11 am 15.12. auf demselben Code.

Der Knopf-Widget bleibt in der Widget-Liste des Inventars. NERB macht ihn im Modus HIDDEN nur unsichtbar und
wirkungslos. Im Bild `04` fehlt das grüne Buch unter dem Crafting-Feld.

## Dateien auf CurseForge (alle freigegeben)

- Quest Icons 1.3.7: 10350876 (08:02 UTC).
- Beach Craft 3.4.12: 10350877 (08:02 UTC).
- Dreamcraft V1.6.10: Client 10350978 (08:10 UTC), Server-Pack 10350999 (08:15 UTC).
