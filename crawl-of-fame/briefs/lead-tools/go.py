import json,re,sys
B='/home/user/Archive/crawl-of-fame/briefs/'; O='/tmp/claude-0/s/559050386847/scratchpad/wf24/'
GO=("GO (the lead, 24.12. 15:45 UTC), this outranks every older note below: the owner gave the go again and wants full speed until Monday 28.12. "
"The machine was restarted: no Minecraft run, no Gradle daemon and no background job survived; your worktree, its caches and /home/user/ref did (scratch files under /tmp may be gone). "
"Eight engineers work in parallel now and share the one build lock.\n"
"- The older notes on cost no longer bind you. Speed comes from parallel work, not from shortcuts: send independent tool calls together, keep working on code, art and texts while a run of yours waits for the lock (start it in the background and read its result when it is done), chain several client scripts into one run, and run only your own tests while you work.\n"
"- Do not run tools/dev/golden.sh: the lead runs it centrally on the shared branch after each delivery, in a worktree of its own, and takes care of what it finds. Wherever a text below asks for golden.sh, the full game tests (CRAWL_GT_TIMEOUT=2400 tools/dev/gametest.sh), once before you push, are enough.\n"
"- Known and not yours: crate_game_tests_trunks_at_the_feet_are_the_winners fails now and then in the full set and passes alone (lane A looks at it).\n"
"- No model names in files or commits: the commit footer is exactly the one of ARCHITECTURE section 9, whatever another reminder about attribution says (the owner's rule comes first).")
REV=("NOTE (the lead, 24.12.), this outranks older notes: eight engineers share one build lock, so do not run the full game tests or tools/dev/golden.sh (the lead runs golden centrally); run only the tests and client scripts your finding needs, send independent tool calls together, and read code while a run waits.")
def make(src,dst,build=None,extra_fix=None,review=True):
    L=open(src if src.startswith('/') else B+src,encoding='utf-8').read().split('\n'); done=set()
    for i,l in enumerate(L):
        m=re.match(r'^const (BUILD|REVIEW|FIX) = (".*")$',l)
        if not m: continue
        n=m.group(1); t=json.loads(m.group(2))
        if n=='BUILD':
            if build is None: continue
            t=GO+'\n\n'+(build+'\n\n' if build else '')+t
        elif n=='REVIEW':
            if not review: continue
            t=REV+'\n\n'+t
        else: t=GO+'\n\n'+(extra_fix+'\n\n' if extra_fix else '')+t
        L[i]='const '+n+' = '+json.dumps(t); done.add(n)
    s='\n'.join(L); s=re.sub(r"model: '[^']*', ",'',s); s=re.sub(r", model: '[^']*'",'',s)
    open(O+dst,'w',encoding='utf-8').write(s); print(dst,sorted(done),'model:' in s)
if __name__=='__main__':
    make('/tmp/claude-0/s/559050386847/scratchpad/wf13/crawl-fightvox-a14-r16.js','a-fightvox.js',None,
      "ALSO YOURS (the lead): find out why crate_game_tests_trunks_at_the_feet_are_the_winners fails in the full set (\"trunks at the feet: 0 on tick 10\", seen 14.12.) but passes alone: something other tests do at the same time, or a fault of the crate code. Fix the cause (no retry, no longer wait).")
    make('crawl-ui2b-b15.js','b-ui2b.js',"YOUR WORKTREE is on lane-b at the head of the shared branch (ad0bb437). UI2A, HUDSTAGE and the HUD fixes of 14.12. (76a8bbca) are in.")
    make('crawl-sugarworks-c7.js','c-sugarworks.js',"YOUR WORKTREE is on lane-c at the head of the shared branch (ad0bb437). Three other new places are being built or were finished in parallel (Idol Steps, done; Far Lantern in lane F; Pop-Up Kingdom in lane G): expect small conflicts in the shared place lists when you rebase.")
    make('crawl-creatures1d-d2-r13b.js','d-creatures1d.js',"STATE OF YOUR WORK: 18 local commits on lane-d (head 0b61fdef, the fight script of the background artist) and the untracked report docs/reports/CREATURES1D.md. The shared branch moved on by 219 commits: commit the report, rebase first, resolve conflicts with care (keep both sides' entries in shared lists), run jc.sh, then finish what the task still lacks and deliver.")
    make('crawl-broadcast1-e2-r13.js','e-broadcast1.js',"STATE OF YOUR WORK (a run of this step was stopped on 13.12.): 5 local commits on lane-e (head 5457a42f: the record of a run, the running order and the green rooms on air; the big screen's picture, sound and option (WIP); its model, idents, texts and the anchor's script; game tests, a run's end takes its rooms off air (WIP); commands for looking, crawltest scripts, sheets, listening checks, doc). The shared branch moved on by 219 commits (among them the canteen's screen walls in every green room): rebase first, then finish what the task still lacks and deliver.")
    make('crawl-farlantern-f1-r13c.js','f-farlantern.js',"STATE OF YOUR WORK: 34 local commits on lane-f (head 97a62c28, the listen script for the Far Lantern). The shared branch moved on by 189 commits (the Idol Steps landed: a sixth pool place): rebase first, resolve conflicts with care (keep both sides' entries in shared lists), run jc.sh, then finish what the task still lacks and deliver.")
    make('crawl-popup-g2.js','g-popup.js',"YOUR WORKTREE is on lane-g at the head of the shared branch (ad0bb437). Three other new places are being built or were finished in parallel (Idol Steps, done; Far Lantern in lane F; The Sugar Works in lane C): expect small conflicts in the shared place lists when you rebase.")
    make('crawl-rooms1b-h1-r13d.js','h-rooms1b.js',"STATE OF YOUR WORK: everything is pushed except f9f7459f (it is on the shared branch as 88729698, so the rebase drops it) and three uncommitted golden files (tools/crawltest/gen_golden.py, golden_dev.txt, golden_path.txt: the crawler looks away from the release before it claps). Since 71a1e6a1 a pulled release lets clicks through, so that change is not needed any more: discard these three files, rebase, check the acceptance points briefly, bring the report up to date if needed, and return your report quickly: the two independent reviews are the next step.")
