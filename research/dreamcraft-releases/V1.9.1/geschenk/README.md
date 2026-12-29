# Prüfpläne zum Weihnachtsgeschenk (V1.9.1)

Der Inhalt selbst steht im Pack-Repo in `pack/overrides/config/questsicons/pack_options.json` (`presents`). Hier liegt, wie er entstanden und geprüft worden ist. Die Pfade
zeigen auf den Arbeitsordner der Sitzung vom 23.12.2026 und müssen für eine neue Sitzung angepasst werden.

| Datei | Zweck |
| --- | --- |
| `present.py` | baut den Block aus Texten, Buch und Item-Liste; `CHECK` prüft Item-Namen und Seitenlängen des Buchs, `WRITE --from … --to …` schreibt eine Testfassung mit einem anderen Datum |
| `plans.py` | Prüfpläne für den Test-Client: Einzelspieler (`px_sp`) und Server (`px_s1`, `px_s2`) |
| `second.py` | zweites Geschenk für die Prüfung „neues Geschenk, wenn die Welt wieder geöffnet wird“ |
| `px.sh` | startet die Läufe; der Server bekommt eine Zeitzone, in der Mitternacht wenige Minuten entfernt ist |

Ergebnis am 23.12.2026: Einzelspieler 15 von 15, Server 3 von 3 und 3 von 3.
