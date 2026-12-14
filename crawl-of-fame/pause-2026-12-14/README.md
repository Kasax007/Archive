# Stillstand vom 14.12.2026 (Wochenkontingent bei 95 %)

Am 13.12. um 08:35 UTC kam der Auftrag, bis zum Reset am 14.12. um 13:00 UTC auf 95 % Wochenverbrauch zu kommen.
STOPP-ZEILE (wird beim Stopp ergänzt). Die Stimmenaufnahme (PID 492) läuft weiter; sie rechnet lokal und hatte zuletzt
nichts aufzunehmen.

Hier liegt, was nur lokal war, damit ein zurückgesetzter Container nichts verliert.

## Fertig in dieser Runde (13./14.12.)

- **Jar 11** (Stand `88729698`): `../builds/crawloffame-0.1.0-mc26.3-zwischenstand-11.jar`. Die Prüfungen stehen in
  `memory/crawl-of-fame-projekt.md` (Abschnitt 13.12.).
- **Bildertour:** https://claude.ai/artifact/4CQK7YoipTuyJfEjAoKhMH (110 Bilder in 21 Abschnitten, Manifest
  `../showcase/jar11.json`).
- **Nach Jar 11 behoben:**
  - `bf1cef7c`: Die Gadget-Tests laden ihre Chunks.
  - `71a1e6a1`: Ein gezogener Rettungshebel lässt Klicks durch.
  - `76a8bbca`: Chat und Suchchip überlappen nicht mehr, ebenso Banner und Dummy-Panel.
  - `84e08446`: Ein-Kachel-Ruheräume mit drei Türen bekommen eine Bildschirmwand und eine Eck-Küche.
- **ORIGIN1** (Spur A, `c0e2ef65`) und die **Prüfung von W6** (Spur G, `088abf6c`).
- **FIGHTVOX** (Spur A): Monster werden unter Sprache 9 dB leiser (`c3e2c6a4..c2ddbff6`). FIGHTVOX-ZEILE (wird beim
  Stopp ergänzt).

## Stand der Spuren

| Spur | Aufgabe, letzter Workflow-Lauf | Angehalten in | Lokal, nicht gepusht |
| --- | --- | --- | --- |
| A | FIGHTVOX (`wf_76b1c5d6-051`, `crawl-fightvox-a14-r15.js`, FIX-Notiz in `-r16.js`) | SPUR-A (wird beim Stopp ergänzt) | SPUR-A-LOKAL |
| B | – | frei | nichts |
| C | – | frei | nichts |
| D | CREATURES1D (`wf_6cbce46a-d3a`) | BUILD, seit 13.12. 12:32 UTC | 18 Commits (`lane-d.bundle`), dazu der ungetrackte Bericht `docs/reports/CREATURES1D.md` in `lane-d.untracked.tgz` |
| E | BROADCAST1 (`wf_056496f0-0b1`, `crawl-broadcast1-e2-r13.js`) | BUILD, seit 13.12. | 5 Commits, zwei davon „WIP“ (`lane-e.bundle`) |
| F | W5 Far Lantern (`wf_9c9a83b9-29c`) | BUILD, seit 13.12. 12:32 UTC | 34 Commits (`lane-f.bundle`) |
| G | W6 Idol Steps | fertig (`088abf6c`) | nichts |
| H | ROOMS1B (`wf_69917f80-37b`, `crawl-rooms1b-h1-r13d.js`) | BUILD, seit 13.12. abends | 1 Commit (`f9f7459f`, schon als `88729698` auf dem Branch), dazu 3 geänderte Golden-Dateien in `lane-h.uncommitted.diff` |

- `lane-x.bundle` enthält die Commits jeder Spur, `lane-x.commits.txt` listet sie.
- **H, nicht committet:** Das Golden-Skript dreht den Blick vor dem Klatschen vom Hebel weg (`pitch -60`), mit neu
  erzeugten `golden_path.txt` und `golden_dev.txt`. Seit `71a1e6a1` lässt der gezogene Hebel Klicks ohnehin durch.
  Vor dem Übernehmen entscheiden, ob beides bleibt.
- **Fortsetzungs-Skripte mit Notiz:**
  - D: `crawl-creatures1d-d2-r13b.js`
  - F: `crawl-farlantern-f1-r13c.js`
  - H: `crawl-rooms1b-h1-r13d.js`. Die Notiz ist von 16:20 UTC; H lief danach noch einmal.
  - E braucht noch eine Notiz (`../briefs/lead-tools/resume.py`).
- Alle Skripte liegen in `../briefs/`, ohne Modellnamen. Die Werkzeuge des Leads liegen in `../briefs/lead-tools/`:
  `resume.py` setzt eine Notiz vor BUILD, `fixnote.py` vor FIX, `gen_next.py` erzeugt die nächsten Aufträge.
- **Vorbereitet, noch nicht gestartet:** `crawl-broadcast2-e3.js`, `crawl-builds1b-h2.js`, `crawl-creatures1e-d3.js`,
  `crawl-popup-g2.js`, `crawl-rooms2a-a13.js`, `crawl-smugglers-f2.js`, `crawl-sugarworks-c7.js`,
  `crawl-toychest-fix-c6.js`, `crawl-ui2b-b15.js`.

## Entscheidungen für die nächste Runde

1. **Kampf-Ton (FIGHTVOX, 14.12. 05:15 UTC):** Die Messung bei −9 dB ergab: Die Stimme liegt 6,3 dB über der Prügelei
   (Ziel 8). Der Gaffer-Hinweis wird zu 83 % erkannt.
   - Erst prüfen, ob das verlorene Ende des Hinweises verdeckt oder abgeschnitten wird.
   - Dann treten unter einer Stimme auch die eigenen Laute des Spielers (Quelle PLAYERS: Schmerz, Schläge, Schritte)
     um etwa 6 dB zurück, mit gleicher Rampe.
   - Reicht das nicht, werden die Stimmen um bis zu 2 dB lauter, wo die Spitzen Luft haben.
2. **Rettungshebel:** Auch Hebel, deren Rettung anders endete (Schlüssel, Halten, gescheitert), lassen Klicks durch.
3. **Volle Läufe:**
   - `stage_door rooms_have_their_places` im nächsten vollen Lauf prüfen.
   - Den Kantinen-Scan über viele Seeds beibehalten.
4. **W6 Idol Steps:**
   - Laughing und Burning bekommen ein eigenes sichtbares Zeichen.
   - Die Balance-Simulation lernt, Kohlebecken zu kippen.
   - Ein Balance-Durchgang mit mehreren Läufen pro Zelle.
   - Der Constrictor darf im Line-up seinen Körper zeigen.
5. **Aus der Bildertour:**
   - Kamera der Tour-Skripte zu nah an Wänden: Eingangsräume f5, f6, f8, f10 und w3; Regel- und Augen-Bilder w3, w4,
     f6 und f9.
   - Schwarze Flocken und schwebende Blöcke um die Under-the-Bed-Kreaturen.
   - Das Orientierungs-Skript muss die zweistufige Generalprobe kennen (Seil am Sandsack, `c28d8717`).
   - journey j05/j06 auf die Monster richten.
   - Der Magie-Reiter öffnet auf „Season“.
   - Bewohner-Räume wirken leer.
   - Die Bosskarte ist doppelt (lineup_f5/f8).
   - Noch nicht fotografiert: hud_layers, season, canteen_look, hall_looks, Line-ups w2, w3, f4, f6, f7, f9.

## Fortsetzen nach dem Go

1. **Container noch derselbe** (Worktrees `/home/user/wt/a..h`):
   1. In BUILD bzw. FIX jedes Fortsetzungs-Skripts eine Zeile setzen: wann angehalten, was lokal liegt.
   2. Dann `Workflow({scriptPath, resumeFromRunId})`. Der angehaltene Schritt läuft neu, alles davor kommt aus dem Cache.
   3. FIGHTVOX: FORTSETZEN-A (wird beim Stopp ergänzt).
2. **Container zurückgesetzt:**
   1. `git fetch <dieser Ordner>/lane-x.bundle lane-x:lane-x`, dann `git worktree add /home/user/wt/x lane-x`. Die
      Bundles setzen nur Commits voraus, die auf `claude/determined-edison-xwiksi` liegen.
   2. Für H im Worktree `git apply <dieser Ordner>/lane-h.uncommitted.diff` ausführen.
   3. Für D `tar -xzf <dieser Ordner>/lane-d.untracked.tgz` ausführen.
   4. Die Skripte aus `../briefs/` nach `$S/wf13` kopieren. Ihre Pfade zeigen auf `/tmp/claude-0/s/559050386847/scratchpad`.
      Einen Cache gibt es dann nicht mehr; jeder Schritt läuft neu.
