"""mkplan_admin.py OUT.json: the admin-tool test on the test server (dctest newmods scene with -Pserver).

The test player DcTester joins as an operator (ops.json of the test server), uses spark, InvView, Vanish and the death
log, (in creative mode, so no mob gets in the way), then takes its own operator rights away and checks what a normal player can and cannot do (/rtp yes; /vanish and
/view no).
/rtp is FastRTP's (Essential Commands' own /rtp is for operators only, so it is switched off)."""
import json, sys

U = 'DcTester'
tests = []


def T(mod, steps):
    tests.append({'mod': mod, 'steps': steps})


NO = r'(?i)unknown|incorrect|permission|not allowed'
# A positive check never passes on a command error: the answer must not contain the parse error of an unknown
# command (the error text echoes the typed command, so a bare word like the home name would match it).
OK = r'^(?!.*(?:Unknown or incomplete command|Unknown command|Incorrect argument|<--\[HERE\]))'
T('spark (server ticks)', [
    {'p': 'spark tps', 't': 40, 'expect': r'(?i)TPS from last', 'name': '/spark tps shows the server ticks per second'}])
# (no /spark health: it uploads a report to spark's web service)
T('InvView', [
    {'p': f'give {U} minecraft:diamond 3', 't': 10},
    {'p': f'view inv {U}', 't': 30}, {'screen': r'(?i)ContainerScreen', 'name': '/view inv opens the inventory of a player'},
    {'shot': 'inv'}, {'esc': 1},
    {'p': f'view echest {U}', 't': 30}, {'screen': r'(?i)ContainerScreen', 'name': '/view echest opens the ender chest of a player'},
    {'shot': 'echest'}, {'esc': 1}])
T('Vanish', [
    {'p': 'vanish', 't': 20, 'expect': r'(?i)now vanished', 'name': '/vanish hides the admin'},
    {'shot': 'vanished'},
    {'p': 'vanish', 't': 20, 'expect': 'no longer vanished', 'name': '/vanish again shows the admin again'}])
T('Ledger', [
    {'p': 'ledger status', 't': 40, 'expect': OK + r'.*(ledger|database|version)', 'name': '/ledger status answers'}])
T('Death Log (server)', [
    {'p': 'gamemode survival', 't': 10}, {'p': f'kill {U}', 't': 40}, {'respawn': 1, 't': 40}, {'p': 'gamemode creative', 't': 10},
    {'p': 'kill @e[type=item]', 't': 10}, {'p': f'clear {U}', 't': 10},
    {'p': f'clear {U} minecraft:diamond 0', 't': 20, 'expect': r'No items were found', 'name': 'the 3 diamonds are gone after the death'},
    {'p': 'deathlog', 't': 20, 'expect': OK + r'.*#1', 'name': '/deathlog lists the death on the server'},
    {'p': f'deathbackup list {U}', 't': 20, 'expect': OK + r'.*Last Death Backups.*0: ', 'name': '/deathbackup list shows the backup on the server'},
    # load replaces the current inventory (that one becomes a new backup first), so it asks to confirm
    {'p': f'deathbackup load 0 {U}', 't': 40, 'expect': OK + r'.*replaces the current inventory.*confirm', 'name': '/deathbackup load 0 <player> asks to confirm first'},
    {'p': f'deathbackup load 0 {U} confirm', 't': 40, 'expect': OK + r'.', 'name': '/deathbackup load 0 <player> confirm loads the backup'},
    {'p': f'clear {U} minecraft:diamond 0', 't': 20, 'expect': r'Found 3 matching', 'name': '/deathbackup load gives the 3 diamonds back'}])
T('Normal player', [
    {'p': f'deop {U}', 't': 40, 'expect': r'(?i)no longer', 'name': 'the test player is a normal player now'},
    {'w': 40},
    # Essential Commands: homes are /home set|tp|delete|list (there is no /sethome); /home <name> is the short tp
    {'p': 'home set h1', 't': 40, 'expect': OK + r".*Home 'h1' set", 'name': 'a normal player can set a home (/home set h1)'},
    {'p': 'home list', 't': 40, 'expect': OK + r'.*h1', 'name': '/home list shows it'},
    {'p': 'warp list', 't': 40, 'expect': OK + r'.*w1', 'name': 'a normal player sees the warps (/warp list)'},
    {'p': f'tpa {U}', 't': 40, 'expect': OK + r'.*requested to teleport', 'name': 'a normal player can send /tpa (here to themselves)'},
    {'p': f'tpaccept {U}', 't': 80, 'expect': OK + r'.*Teleport request accepted', 'name': 'a normal player can answer with /tpaccept'},
    {'p': 'vanish', 't': 20, 'expect': NO, 'name': 'a normal player cannot use /vanish'},
    {'p': f'view inv {U}', 't': 20, 'expect': NO, 'name': 'a normal player cannot open inventories'},
    {'p': 'deathlog', 't': 20, 'expect': OK + r'.*#1', 'name': 'a normal player sees their own death log'},
    {'p': f'deathbackup list {U}', 't': 20, 'expect': NO, 'name': 'a normal player cannot use /deathbackup'},
    {'p': 'ledger status', 't': 20, 'expect': NO, 'name': 'a normal player cannot use /ledger'},
    # FastRTP (config/fast-rtp.json, PositionLocator): one axis 300 to 2000 blocks from the world border centre 0/0,
    # the other -2000 to 2000, in whole chunks (so 272.5 to 2015.5 along the farther axis); every 180 s
    {'p': 'rtp', 't': 400, 'expect': OK + r'.*Teleported to', 'name': 'a normal player can use /rtp (FastRTP)'},
    {'dist': [0, 0, 270, 2020], 'metric': 'square', 'name': '/rtp lands 300 to 2000 blocks from 0/0 along x or z'},
    {'p': 'rtp', 't': 60, 'expect': r'Please wait', 'name': 'a second /rtp right after waits for the cooldown (action bar)'},
    # Open Parties and Claims, out in the wild where nobody has claimed
    {'p': 'oclaims claim', 't': 40, 'expect': OK + r'.*Successfully claimed', 'name': 'a normal player can claim a chunk (/oclaims claim)'},
    {'p': 'oparties create', 't': 40, 'expect': OK + r'.*successfully created a new party', 'name': 'a normal player can create a party (/oparties create)'},
    # the teleports, each checked by where the player ends up (Essential Commands waits 3 s before it teleports)
    {'p': 'home h1', 't': 40, 'expect': OK + r'.*home: h1', 'name': '/home h1 teleports home'},
    {'w': 120},
    {'dist': [0, 0, 0, 260], 'metric': 'square', 'name': '/home brings the player back near the spawn'},
    {'p': 'rtpback', 't': 40, 'expect': OK + r'.*random teleport', 'name': 'a normal player can use /rtpback (FastRTP)'},
    {'w': 120},
    {'dist': [0, 0, 270, 2020], 'metric': 'square', 'name': '/rtpback brings the player back to the random place'},
    {'p': 'warp tp w1', 't': 40, 'expect': OK + r'.*warp: w1', 'name': '/warp tp w1 teleports to the warp'},
    {'w': 120},
    {'dist': [0, 0, 0, 260], 'metric': 'square', 'name': '/warp tp brings the player to the warp near the spawn'},
    {'p': 'back', 't': 40, 'expect': OK + r'.*previous location', 'name': '/back teleports back'},
    {'w': 120},
    {'dist': [0, 0, 270, 2020], 'metric': 'square', 'name': '/back brings the player back to the random place'},
    {'p': 'spawn', 't': 40, 'expect': OK + r'.*Teleporting to spawn', 'name': '/spawn teleports to the spawn'},
    {'w': 120},
    {'dist': [0, 0, 0, 260], 'metric': 'square', 'name': '/spawn brings the player to the spawn'},
    {'p': 'home delete h1', 't': 40, 'expect': OK + r".*Home 'h1' has been deleted", 'name': '/home delete h1 deletes the home'},
    {'shot': 'after_teleports'}])
json.dump({'setup': ['gamemode creative', 'spawn set', 'warp set w1'], 'tests': tests}, open(sys.argv[1], 'w'), indent=1)
print(len(tests), 'tests', sum(len(t['steps']) for t in tests), 'steps')
