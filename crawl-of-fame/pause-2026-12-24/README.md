# Pause vom 24.12.2026 (17:45 UTC, auf Wunsch des Nutzers: „Pause for now“)

Alle zehn Spuren sind angehalten, kein Agent läuft, der Wecker (`trig_01YEwa3HuMn2UhjCf6N5bkJV`) ist aus.
Verbrauch um 17:47 UTC: Woche 3 %, Fünf-Stunden-Fenster 19 %. Die Woche endet am Mo 28.12. um 13:00 UTC.
Weiter geht es erst, wenn der Nutzer es sagt.

Hier liegt, was nur lokal war, damit ein zurückgesetzter Container nichts verliert. Der gemeinsame Branch steht auf
`d76a5f07` und ist auf GitHub.

## Stand der Spuren

| Spur | Aufgabe (Lauf-ID) | Stand | Lokal, nicht auf dem gemeinsamen Branch |
| --- | --- | --- | --- |
| A | FIGHTVOX (`wf_76b1c5d6-051`) | Bau und beide Prüfungen fertig, die FIX-Etappe wartet auf `listen` und `full` | 3 Commits |
| B | UI2B (`wf_b92d75e2-780`) | Bau; Bilder fertig, `full` lief beim Anhalten noch zu Ende | 7 Commits |
| C | W7 The Sugar Works (`wf_7fca2570-7f5`) | Bau, Etappe 1 übergeben; wartet auf `gt1`, `pics1`, `load1`, `bal1` | 7 Commits |
| D | CREATURES1D (`wf_8848e5ab-120`) | Bau fertig, wartet auf `tests`, `deaths`, `prod`, `balance` | 23 Commits |
| E | BROADCAST1 (`wf_62bfa03e-d3b`) | Bau; Bilder und Ton fertig, wartet auf `tests` | 11 Commits |
| F | W5 Far Lantern (`wf_b033dda1-af4`) | Bau; Balance fertig (`run-scripts/f_bal.log`), wartet auf `listen`, `retake`, `full` | 8 Commits |
| G | W9 The Pop-Up Kingdom (`wf_e6a50d5f-121`) | Bau, wartet auf `first` | 6 Commits |
| H | ROOMS1B (`wf_2c1041b7-7de`) | Bau fertig und auf dem Branch; Prüfung „stories“ fertig, „exploits“ wartet auf `scratch-exploits` | nichts (Testklasse des Prüfers: `lane-h.review-scratch.tgz`) |
| I | ROOMS2A Bonus Round (`wf_4b5b026d-84f`) | mitten in Etappe 1 angehalten | 1 Commit, 6 geänderte und 17 neue Dateien |
| J | BUILDS1B (`wf_f8e1c1ba-fb0`) | mitten in Etappe 1 angehalten | 1 Commit, geänderte Dateien und 6 neue |
| K | LOOK1 | vorbereitet, nicht gestartet (`relay/k-relay.js`) | nichts |

- `lane-x.bundle` und `lane-x.commits.txt`: die Commits jeder Spur. `lane-i.*`, `lane-j.*`: dazu `uncommitted.diff` und `untracked.tgz`.
- `runs/<spur>/`: Übergaben (`BUILD.md`, `FIX.md`, `REVIEW-*.md`) und die Befehle der Testläufe (`.cmd`, fertige haben `.done`).
  Für I und J habe ich die Übergabe aus den letzten Schritten der Ingenieure geschrieben.
- `run-scripts/`: Skripte aus `/tmp`, die diese Läufe brauchen. `relay/`: Workflow-Skripte, Lauf-IDs, `queue_pause.py`.
- `reviews.md`: die fertigen Prüfergebnisse (A: 3 + 4, H: 8 und vorläufig 8 weitere). `journals/`: Rückgaben aller Schritte.

## Zuerst nach der Pause

**H, Prüfung der Rettungen (Code-Lesung, noch nicht im Spiel nachgestellt):**
1. Trägt ein Monster den Tresor- und den Rettungsschlüssel, fällt nur einer: Die Person ist dann nicht mehr zu retten.
2. Uhr und Zustand „verletzt“ erscheinen fast nie, und die Meute greift die Person fast nie an (zwei verschiedene Zähler).
3. Der Steckbrief nennt immer „District 1“.
4. Die Person ruft beim Betreten zweimal; im Studio wiederholen sich Ferdie und Juno; Befreite verschwinden sichtbar vor der Tür;
   Junos Worte passen nicht zum Bild; Tastenhinweise falsch („Pull the lever“ am roten Knopf) oder fehlend (Idol Steps).

## Weiter im selben Container

`W=/tmp/claude-0/s/559050386847/scratchpad/wf24`

1. `python3 $W/queue_pause.py thaw`: Die 19 eingefrorenen Testläufe warten in alter Reihenfolge weiter auf die Bausperre.
2. `$W/nice.stop` und `$W/lock.stop` löschen, dann `helpers_nice.sh` und `locklog.sh` neu starten. Den Rekorder startet
   `tools/content/voice/lead/supervise.sh` (er hatte nichts aufzunehmen).
3. Je Spur `Workflow({scriptPath: "$W/<spur>-relay.js", resumeFromRunId: "<Lauf-ID>"})`. Fertige Schritte kommen aus dem Cache.
4. Verbrauch ablesen und `python3 $W/guard.py <Uhrzeit> <Fensterstand> <Fensterende>` im Hintergrund starten.
5. Den Wecker mit den neuen Task-IDs wieder scharf stellen.

## Weiter in einem neuen Container

1. Mod-Repo klonen, je Spur `git fetch <bundle> lane-x:lane-x` und `git worktree add /home/user/wt/x lane-x`. Bei I und J danach
   `git apply lane-x.uncommitted.diff` und `tar -xzf lane-x.untracked.tgz`.
2. `../briefs/lead-tools/` (`q`, `qwait`, `qadopt`, `relay.py`, `guard.py`) und `runs/` nach `/home/user/ref` legen. Läufe ohne `.done`
   mit den Befehlen aus den `.cmd`-Dateien neu einreihen; die Pfade darin stammen aus dem alten Container.
3. Der Workflow-Cache ist dann weg: mit `relay.make(…, start=…)` hinter den fertigen Schritten einsteigen, ihre Ergebnisse stehen in `journals/`.
