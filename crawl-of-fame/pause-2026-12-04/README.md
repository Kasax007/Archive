# Stillstand vom 4.12.2026 (Kontingent bis auf 5 % genutzt)

Am 3.12. um 23:12 UTC kam der Auftrag, das Wochenkontingent in etwa zehn Stunden bis auf die letzten 5 % zu nutzen.
Am 4.12. um 07:25 UTC stand der Verbrauch bei 93 % (`seven_day.utilization` 0,93). Das Fenster beginnt am 7.12. um
13:00 UTC neu. Daraufhin habe ich alle Spuren angehalten (`TaskStop`) und ihre übrigen Prozesse per PID beendet.

Die Stimmenaufnahme läuft weiter. Sie rechnet lokal und verbraucht kein Kontingent.

Hier liegt, was nur lokal war, damit ein zurückgesetzter Container nichts verliert.

## Stand der Spuren

| Spur | Aufgabe, Workflow-Lauf, Skript | Angehalten in | Lokal, nicht gepusht |
| --- | --- | --- | --- |
| A | ORIGIN1 (`wf_6e448585-39d`, `crawl-origin1-a11.js`) | BUILD, im Nachweis (Golden-Lauf lief) | nichts: alles gepusht (Kopf `eeafcb9`), Bericht `docs/reports/ORIGIN1.md` liegt auf dem Branch |
| B | UI2A (`wf_8060713f-4cc`, `crawl-ui2a-b13.js`) | BUILD, im Nachweis; Push fehlt | 42 Commits auf `lane-b` |
| C | The Toy Chest, FIX der Funde (`wf_c303beb1-2a0`, `crawl-toychest-c3.js`) | FIX, Spieltests liefen | 24 Commits auf `lane-c`, dazu 2 geänderte Dateien in `lane-c.uncommitted.diff` (`docs/reports/W4.md`, `ToyReviewGameTests.java`) |
| D | CREATURES1D (`wf_4bb115c5-64e`, `crawl-creatures1d-d2.js`) | BUILD, Bilderlauf | 13 Commits, dazu der ungetrackte Bericht `docs/reports/CREATURES1D.md` in `lane-d.untracked.tgz` |
| E | CANTEEN (`wf_a2abb715-5a6`, `crawl-canteen-e1.js`) | fertig: Bau, zwei Prüfungen, FIX, Entscheidungen (`dd1b70f`) | nichts |
| F | W5 Far Lantern (`wf_d813879c-bcd`, `crawl-farlantern-f1.js`) | BUILD, Spieltests liefen | 29 Commits (einige „WIP“), dazu der ungetrackte Bericht `docs/reports/W5.md` in `lane-f.untracked.tgz` |
| G | W6 Idol Steps (`wf_7292d102-5a0`, `crawl-idolsteps-g1.js`) | BUILD; schon um 06:53 UTC angehalten, weil ihre Kopien des Arbeitsordners die Platte füllten | 26 Commits |
| H | ROOMS1B (`wf_193111cb-1ec`, `crawl-rooms1b-h1.js`) | BUILD | 15 Commits, dazu 7 geänderte Dateien in `lane-h.uncommitted.diff` |

- `lane-x.bundle` enthält die Commits jeder Spur, `lane-x.commits.txt` listet sie.
- `journals/` hält die Workflow-Journale. Bei C und E stehen dort die Ergebnisse der fertigen Schritte, darunter die
  Funde der Prüfungen.
- Alle Skripte und Aufträge liegen in `../briefs/`.

## Fortsetzen nach dem Go

1. **Container noch derselbe** (Worktrees `/home/user/wt/a..h` mit diesen Commits und Änderungen):
   1. In den BUILD- bzw. FIX-Auftrag jedes Skripts einen Satz einfügen: „Ein früherer Lauf dieses Schritts wurde am
      4.12. um 07:25 UTC angehalten (Kontingent). Seine Commits liegen auf dem Branch der Spur, nicht Committetes im
      Worktree. Erst ansehen, Richtiges behalten, dann weiter mit dem, was fehlt.“
   2. Dann jede Spur mit `Workflow({scriptPath, resumeFromRunId})` fortsetzen. Der angehaltene Schritt läuft neu,
      alles davor kommt aus dem Cache.
2. **Container zurückgesetzt:**
   1. `git fetch <dieser Ordner>/lane-x.bundle lane-x:lane-x`, dann `git worktree add /home/user/wt/x lane-x`. Die
      Bundles setzen nur Commits voraus, die auf `claude/determined-edison-xwiksi` liegen.
   2. Für Spur C und H im Worktree `git apply <dieser Ordner>/lane-x.uncommitted.diff` ausführen.
   3. Für Spur D und F im Worktree `tar xzf <dieser Ordner>/lane-x.untracked.tgz` ausführen.
   4. Die Workflow-Caches sind dann weg. So geht es weiter:
      - Spur A bringt nur den Nachweis von ORIGIN1 zu Ende.
      - Spuren B, D, F, G und H beenden den Bau mit diesen Commits als Ausgangspunkt.
      - Spur C setzt mit einem reinen FIX-Lauf fort. Die Funde stehen in `journals/wf_c303beb1-2a0.journal.jsonl`.
      - Danach folgen bei A, B, D, F, G und H wie im Skript die zwei Prüfungen und der FIX.
3. **Danach wie geplant** (`docs/PLAN.md`):
   - B → BUILDS1B (`crawl-builds1b-b14.js`)
   - E → BROADCAST1 (`crawl-broadcast1-e2.js`)
   - Jar 11, sobald die Korrekturen des Toy Chest gelandet sind.
4. **Stimmen:**
   - Stand 1143 von 1143 Zeilen.
   - Der Supervisor `tools/content/voice/lead/supervise.sh` nimmt neue Zeilen auf, sobald sie auf dem Branch landen.
   - Nach einem Neustart des Containers muss er im Hintergrund neu gestartet werden.
5. **Check-in** `trig_01YEwa3HuMn2UhjCf6N5bkJV` ist ausgeschaltet. Beim Go mit neuem `run_once_at` und `enabled`
   wieder einschalten.
6. **Offen beim Besitzer:** der Absturzbericht zur Stachelgrube (Spielbericht vom 15.11.).
