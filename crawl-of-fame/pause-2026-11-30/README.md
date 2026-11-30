# Stillstand vom 30.11.2026 (Wochenlimit)

Gegen 08:00 UTC war das Wochenkontingent aufgebraucht („You've hit your weekly limit · resets 1pm (UTC)“). Alle
fünf Spuren brachen mitten in ihrem Schritt ab. Danach startete der Container neu (16:29 UTC). Die Dateien blieben
erhalten, die Prozesse nicht. Die Stimmenaufnahme läuft wieder (16:31 UTC). Hier liegt, was nur lokal war, damit ein
zurückgesetzter Container nichts verliert.

## Stand der Spuren

| Spur | Aufgabe, Workflow-Lauf | Abgebrochen in | Lokal, nicht gepusht |
| --- | --- | --- | --- |
| A | ORIGIN1 (`wf_6e448585-39d`, Skript `crawl-origin1-a11.js`) | BUILD | 9 Commits auf `lane-a` (`lane-a.commits.txt`), Worktree sauber |
| B | UI2A (`wf_8060713f-4cc`, `crawl-ui2a-b13.js`) | BUILD | 22 Commits auf `lane-b`, Bericht `docs/reports/UI2A.md` ungetrackt (`lane-b.untracked/`) |
| C | The Toy Chest, FIX der 14 Funde (`wf_c303beb1-2a0`, `crawl-toychest-c3.js`) | FIX | 16 Commits auf `lane-c` |
| D | CREATURES1C (`wf_53721c31-6a9`, `crawl-creatures1c-d1.js`) | Bau fertig und gepusht (`a248814`); Linse „motion“ fertig (Funde im Journal); Linse „breaks“ und FIX abgebrochen | nichts |
| E | CANTEEN (`wf_a2abb715-5a6`, `crawl-canteen-e1.js`) | Bau fertig und gepusht (`d30e608`, 653 Tests); beide Prüfungen abgebrochen | nichts |

`journals/` hält die Workflow-Journale (Ergebnisse der fertigen Schritte).

## Fortsetzen nach dem Go

1. **Container noch derselbe** (Worktrees `/home/user/wt/a..e` mit diesen Commits): Jede Spur mit
   `Workflow({scriptPath, resumeFromRunId})` fortsetzen. Der abgebrochene Schritt läuft neu, alles davor kommt aus
   dem Cache. Vorher in den BUILD- bzw. FIX-Auftrag einen Satz einfügen: „Ein früherer Lauf dieses Schritts brach am
   30.11. gegen 08:00 UTC am Wochenlimit ab; seine Commits liegen auf dem Branch der Spur: erst ansehen, Richtiges
   behalten, dann weiter mit dem, was fehlt.“
2. **Container zurückgesetzt:**
   1. Worktree vom Branch `claude/determined-edison-xwiksi` anlegen.
   2. `git fetch <dieser Ordner>/lane-x.bundle lane-x:lane-x` und `git checkout lane-x`. Die Bundles setzen nur
      Commits voraus, die auf dem Remote-Branch liegen.
   3. Für Spur B `lane-b.untracked/docs/reports/UI2A.md` zurückkopieren.

   Die Workflow-Caches sind dann weg: Spur A und B den Bau mit diesen Commits als Ausgangspunkt beenden lassen. Spur C
   mit einem reinen FIX-Lauf fortsetzen (Funde in `journals/wf_c303beb1-2a0.journal.jsonl`). Spur D die Linse
   „breaks“ und den FIX neu starten, Spur E beide Prüfungen und den FIX.
3. **Danach wie geplant:**
   - A → ROOMS1B (`crawl-rooms1b-a12.js`)
   - B → BUILDS1B (`crawl-builds1b-b14.js`)
   - C → Far Lantern (`crawl-farlantern-c4.js`)
   - D → CREATURES1D (`crawl-creatures1d-d2.js`)
   - E → BROADCAST1 (`crawl-broadcast1-e2.js`)
   - Jar 11, sobald die Korrekturen des Toy Chest gelandet sind.
4. **Check-in** `trig_01YEwa3HuMn2UhjCf6N5bkJV` ist ausgeschaltet. Beim Go mit neuem `run_once_at` und `enabled`
   wieder einschalten.
