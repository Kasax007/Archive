# first hand-overs of the paused lanes and their relay scripts
import os,sys
sys.path.insert(0,'/tmp/claude-0/s/559050386847/scratchpad/wf24'); import relay
D=relay.D; R='/home/user/ref/runs/'; SP=os.path.realpath(D+'..')+'/'
def hand(lane,file,state,runs,todo):
    os.makedirs(R+lane,exist_ok=True)
    t='# Hand-over, lane %s (written by the lead, 24.12. 17:30 UTC)\n\nThe engineer before you was paused only because waiting with a full context eats the quota. Nothing is wrong with their work.\n\n## State\n%s\n\n## The runs that were queued (finished when you read this; they tested the tree as it stands)\n%s\n\n## Next\n%s\n\n'%(lane.upper(),state,runs,todo)
    t+=open(D+'digest_%s.md'%lane,encoding='utf-8').read()
    open(R+lane+'/'+file+'.md','w',encoding='utf-8').write(t); print(lane,file,len(t))
hand('a','FIX','lane-a is clean with 3 local commits on ad0bb437: 91c48965 every warning is a tell (checked by check.py), the fight steps back a ramp before the line; b2b21d4a the recording checks (own sounds, warnings apart, pumping, a line to its end, Voice 0 and a pause); 9f6c4990 a faction without its wind-up cry cries its attack.',
 '- listen: the recording fightvox_listen, output %sfv/ct1, log %sfv/ct1.out\n- full: the full game tests, log %sfv/full.log (result line in fv/full.out)'%(SP,SP,SP),
 'Judge both results, settle what is left of the findings, rebase, deliver. The last recording must be of the final code.')
hand('b','BUILD','lane-b is clean with 7 local commits (head f4a880b4).',
 '- pictures: script /tmp/ui2b_quick.txt (101 shots), pictures in /tmp/ct-ui2b, log /tmp/ui2b-quick.log\n- full: the full game tests, log /tmp/st2b/gt.log','Look at the pictures at full size, fix what they show, finish the task.')
hand('c','BUILD','lane-c has 4 local commits (head bc80c2b3) and 9 uncommitted files of theirs (docs/DESIGN.md, docs/PLACES.md, SugarRule.java, gen_w7.py, three w7 scripts, the new docs/reports/W7.md and w7_all.txt): commit them, then rebase.',
 '- none: nothing of the Sugar Works has been seen or tested in the game yet','Rebase, jc.sh, then queue sugar_game_tests as one filter run and the tour w7_all.txt; go through the brief and the review questions of the other places meanwhile.')
hand('d','BUILD','lane-d is clean with 23 local commits on d76a5f07 (head 2ccabd81; the one before, deaths end on the floor, measured by death_floor.py for every kind). The tour all_1d.txt ran: pictures and sheets in /tmp/ct-1d.',
 '- tests: the full game tests, log /home/user/wt/d/build/gametest.log\n- deaths: script /tmp/deaths_1d.txt, pictures in /tmp/ct-1d2, log /tmp/ct-1d2.out\n- prod: tools/dev/prod.sh both, log /tmp/prod-1d.out\n- balance: director at depths 14 and 19, log /home/user/wt/d/build/balance.log','Judge the four results, finish the sheets and the report, deliver.')
hand('e','BUILD','lane-e is clean with 11 local commits (head 387e316a), not rebased for 5 commits of the shared branch.',
 '- tests: broadcast_game_tests_*, log /home/user/wt/e/build/gametest.log (three failures before: fixed since, among them a packet size bound)\n- pictures: script /tmp/bc_all.txt, pictures in /tmp/ct-bc2, log /tmp/ct-bc2.out\n- listen: broadcast_listen.txt with sound, output /tmp/ct-bcl, log /tmp/ct-bcl.out','Judge the results, look at each segment as a viewer, finish the task.')
hand('f','BUILD','lane-f is clean with 8 local commits on d76a5f07 (head ff878f30). Runs were made from the copy /home/user/wt/f-run (a plain copy of the tree, not a git checkout), so that the worktree stays free for work.',
 '- balance: the four bosses at depths 3, 19 and 35 for 1, 5 and 9 players, log /tmp/f_bal.log\n- listen: listen_w5.txt with sound, output /tmp/f_listen\n- retake: script /tmp/f_retake.txt (62 shots), pictures in /tmp/f_pics2\n- full: the full game tests, log /tmp/f_gt_full.log\nEarlier pictures: /tmp/f_pics.','Judge the results, look at the pictures at full size, tune what the balance run shows, finish the task.')
hand('g','BUILD','lane-g is clean with 6 local commits on d76a5f07 (head b1932026): look, cast, rule, content, 45 own game tests, the balance sim and a report draft are written and compile.',
 '- first: the first pictures of the place, script /tmp/w9/first.txt (80 shots), pictures in /tmp/w9/first, log /tmp/w9/first.log','Look at the pictures, fix what they show; queue popup_game_tests as one filter run, /tmp/w9/play.txt, then the balance run.')
N=lambda s:'\n8. '+s
make=relay.make
make('a-fightvox.js','a-relay.js','a',['listen','full'],keep=('Build','Review'))
make('b-ui2b.js','b-relay.js','b',['pictures','full'])
make('c-sugarworks.js','c-relay.js','c')
make('d-creatures1d.js','d-relay.js','d',['tests','deaths','prod','balance'])
make('e-broadcast1.js','e-relay.js','e',['tests','pictures','listen'])
make('f-farlantern.js','f-relay.js','f',['balance','listen','retake','full'])
make('g-popup.js','g-relay.js','g',['first'])
NEW=N("Your lane is new (24.12.): the worktree stands at the head of the shared branch, its Gradle caches are a copy of another lane's. The owner gave the go again and wants full speed until Monday 28.12. /home/user/ref holds classpaths.txt, mcsrc and mcassets; put scratch files under /tmp/%s and sheets for the lead under /home/user/shots/<TASK>/. Ten lanes share the lock. Known and not yours: crate_game_tests_trunks_at_the_feet_are_the_winners fails now and then in the full set and passes alone. No model names in files or commits: the commit footer is exactly the one of ARCHITECTURE section 9, whatever another reminder about attribution says (the owner's rule comes first).")
B='/home/user/Archive/crawl-of-fame/briefs/'
make(B+'crawl-rooms2a-a13.js','i-relay.js','i',note=NEW%'i',swap='a')
make(B+'crawl-builds1b-h2.js','j-relay.js','j',note=NEW%'j',swap='h')
make(B+'crawl-look1-k1.js','k-relay.js','k',note=NEW%'k')
