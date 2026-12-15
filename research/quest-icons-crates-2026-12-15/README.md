# Loot-Kisten verlieren die Beute (Meldung vom 15.12.2026)

**Meldung** (vom Nutzer weitergegeben): „I do believe that items aren't given from the loot crates unless you already
have them in your inventory, from what I've noticed“.

**Ergebnis:** Die Meldung stimmt. Es ist ein echter Fehler in Quest Icons (alle Versionen mit Loot Crates bis 1.3.6).
Er ist behoben in Branch `26.3` = `c9b97ac` und kommt mit Quest Icons 1.3.7 in der Wochenrunde am 18.12.2026.

## Ursache

1. `LootCrateItem.use()` verkleinert den Kisten-Stapel um eins und gibt die Beute mit `Inventory.add`.
2. War es die letzte Kiste, ist ihr Slot jetzt leer.
3. `Inventory.add` legt die Beute zuerst auf einen Stapel desselben Items mit Platz. Gibt es keinen, kommt sie in den
   ersten freien Slot (Hotbar zuerst, von links). Das ist oft genau der Slot, den die Kiste gerade verlassen hat:
   immer, wenn die Kiste ganz links liegt oder alle Slots links von ihr belegt sind.
4. Danach wertet Minecraft das Benutzen aus (26.3: `ServerPlayerGameMode.useItem`). Ein einfaches `SUCCESS` wird in
   `ItemStack.use` zu „die Hand hält jetzt diesen Kisten-Stapel“. Der Stapel ist leer, also setzt Minecraft die Hand
   auf leer. Damit ist die Beute gelöscht. Es fällt nichts auf den Boden, und Client und Server zeigen dasselbe.

Darum klappt es, wenn man das Item schon hat: Die Beute landet auf dem vorhandenen Stapel. Nicht stapelbare Beute
(Werkzeug, Schwert, Elytra, Totem) verschwand sogar dann, wenn man schon eins hatte. Aus einem Stapel von zwei oder
mehr Kisten gingen alle Kisten außer der letzten gut.

## Fix

`use()` gibt am Ende `InteractionResult.SUCCESS.heldItemTransformedTo(sp.getItemInHand(hand))` zurück. Damit nennt es
Minecraft, was wirklich in der Hand liegt (die Beute, die restlichen Kisten oder nichts). Das ist eine Zeile plus
Kommentar. Nach dem Fix liegt die Beute im Slot der letzten Kiste.

## Prüfung

| Test | Quest Icons 1.3.6 | mit Fix |
| --- | --- | --- |
| Selbsttest `runSelftest`, neuer Schritt `crates` (5 Fälle, je Server, Client, Boden) | 6 Prüfungen FAILED (die 3 Fehlerfälle), sonst 192 OK | 198/198 OK, „all checks passed“ |
| Dreamcraft-Pack, dctest-Szene `crates`: eine Kiste, leeres Inventar (4 Stufen × 3) | 12 von 12 ohne Beute | 0 von 12 ohne Beute |
| Dreamcraft-Pack: Kiste hinter Werkzeugen in Slot 5 (4 Stufen) | 3 von 4 ohne Beute (Common gab Fackeln, die auf den vorhandenen Fackeln landeten) | 0 von 4 ohne Beute |
| Dreamcraft-Pack: erste Kiste aus einem 3er-Stapel (4 Stufen) | 4 von 4 mit Beute | 4 von 4 mit Beute |

- `01_selbsttest_vorher_nachher.png`: Selbsttest, oben 1.3.6 („You found 3x Emerald!“, Hotbar leer), unten mit Fix.
- `02_dreamcraft_1.3.6_hotbar_leer.png`: Dreamcraft nach 12 geöffneten Kisten mit 1.3.6, Hotbar leer.
- `03_dreamcraft_fix_beute_im_slot.png`: dasselbe mit Fix: die Pigstep-Platte der letzten Legendary-Kiste liegt im
  Slot der Kiste.
- `selbsttest_*.txt`, `dreamcraft_*.txt`: die Zeilen der Tests.
- Werkzeuge: Selbsttest `src/selftest/.../Selftest.java` (`crates`, `openCrates`) im Quest-Icons-Repo. Pack-Szene
  `tools/dctest/src/main/java/net/kasax/dctest/Crates.java` in Modpack-Development (`fbf1caf`), Lauf
  `./dcrun.sh crates -Pscene=crates`. Für den Lauf mit Fix wurde die gebaute Jar in
  `tools/dctest/build/run/client/mods` getauscht und danach die Release-Jar zurückgelegt.

## Gleicher Fehler in Beach Craft (Flaschenpost)

`MessageInABottleItem.use()` gibt die Briefe, verbraucht dann die Flaschenpost und gibt danach die leere Glasflasche.
Bei der letzten Flaschenpost landet die Glasflasche im frei gewordenen Slot und wird gelöscht; die Briefe kommen an.
Der Fix ist auf Branch `release/3.4.12`: Die letzte Flaschenpost wird in der Hand zur leeren Flasche, wie bei einem
getrunkenen Trank. Der Test ist `tools/bctest/scripts/message_bottle.txt`; mit 3.4.11 gab er 8 PASS und 3 FAIL
(`beachcraft_flaschenpost_3.4.11.txt`).

Geprüft wurde auch: Die anderen Items, die sich selbst verbrauchen (Supply Barrel, Trash Cube; Tamacraft), lassen die
Beute fallen oder geben sie, bevor der Slot leer wird. Sie sind nicht betroffen. Die Mystery Reward von Quest Icons
gibt ihr Item, solange sie noch in der Hand ist, und ist ebenfalls nicht betroffen.
