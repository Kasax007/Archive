"""Sprechtext und Schnittplan des Dreamcraft-TikToks v3 ("The Dream"), Video-Inhalt: Englisch.

Pro Absatz ein Eintrag:
  id     Kennung
  text   gesprochener Text; *Wort* = goldenes Akzentwort in den Untertiteln
  shots  [(Shot, Anker)]: Ordnernamen unter $SP/tt3/film/. Anker = Phrase, an der der Shot beginnt (None = Absatzanfang).
         Shots ohne Anker nach dem ersten teilen sich die Zeit bis zum naechsten Anker gleichmaessig (Montage).
         'name@2.5' = die Aufnahme ab 2,5 s zeigen (sonst Anfang; ein zweites Mal verwendet: ihr Ende).
  stage  Stufe im Fortschrittsbalken (EARLY, MID, LATE, END) ab diesem Absatz
  ch     Kapitel-Etikett (echter Kapitelname aus dem Questbuch), 1,6 s lang ab diesem Absatz
  pause  Sekunden Musik nach dem Absatz (Raum fuer Bild und Spielgeraeusche)
Mods: "250+" (Entscheidung 16.12.2026: CurseForge zaehlt Client-Mods ohne die 2 Shader-Packs, 251 in V1.6.11 und 253 in
V1.6.12; pack/mods.json enthaelt auch reine Server-Mods). 16 Kapiteldateien und 372 Quests in
pack/overrides/config/questsicons/quests/chapters (geprueft am 16.12.2026, gilt auch fuer V1.6.12).
"""

V3 = [
    dict(id='P01', hook=True,
         text="You fall asleep in Minecraft, and you wake up in a *dream* with *over two hundred and fifty* mods.",
         shots=[('leviathan@1.7', None), ('mutant@2.0', 'and you wake up'), ('glide', 'in a dream'), ('elytra', 'with over two')], pause=0.35),
    dict(id='P02', stage='EARLY',
         text="This is *Dreamcraft*. *One hundred and fifty seven* new biomes are out there, and every one of them is waiting for you.",
         shots=[('wake_vista', None), ('biome_lavender@1.0', 'one hundred'), ('biome_sky', 'biomes are'), ('glide', 'is waiting')]),
    dict(id='P03', ch='PROLOGUE: A STRANGE DREAM',
         text="It starts small. You chop a single log, and the *whole tree* comes down. Then you open the *quest book*, and it shows you the way, chapter by chapter.",
         shots=[('tree_fall', None), ('questbook', 'Then you open'), ('questbook_gui', 'and it shows you')]),
    dict(id='P04', ch='1. THE SETTLER',
         text="You find villages and taverns, you grow your crops and cook *real meals*. And if you are lucky, a rare pet starts to follow you. *Ten* of them are hiding in the dream.",
         shots=[('village_walk@0.8', None), ('tavern@1.1', 'and taverns'), ('farm', 'you grow'), ('kitchen', 'and cook'), ('pets_meadow', 'And if you')]),
    dict(id='P05', stage='MID', ch='3. SPARKS OF INDUSTRY',
         text="Then you dig deeper. You find *diamonds*, you build machines that make *power* and double your ores, and a *quarry* digs the mine for you.",
         shots=[('cave_diamonds', None), ('tech_workshop', 'you build machines'), ('quarry', 'and a quarry')]),
    dict(id='P06', ch='4. PATHS OF POWER',
         text="Now pick your path: *wizard*, *paladin*, *archer* or *rogue*. Every class fights in its own way, and you will need every trick, because some monsters here have *mutated*.",
         shots=[('class_wizard', None), ('class_paladin', 'paladin'), ('class_archer', 'archer'), ('class_rogue', 'rogue'),
                ('class_paladin@1.0', 'every class'), ('class_archer@0.6', 'in its own'),
                ('castle_reveal', 'and you will need'), ('mutant@0.0', 'because some')], pause=0.8),
    dict(id='P07', stage='LATE', ch='5. THROUGH THE FIRE',
         text="Step through the fire into a brand new *Nether*, with strange jungles, and even a *friend* in the flames.",
         shots=[('nether_portal', None), ('nether_jungle', 'into a brand new'), ('ember_pup', 'and even a friend')]),
    dict(id='P08', ch='6. THE ENDLESS SEA',
         text="And then there is the *endless sea*: a whole ocean dimension where you build your *own raft*, sail past sharks and lonely lighthouses, and dive down to cities beneath the waves. But deep down, something *huge* is waking up.",
         shots=[('raft_sail@0.55', None), ('sharks', 'sail past sharks'), ('lighthouse', 'and lonely'), ('dive_city', 'and dive down'),
                ('leviathan@0.8-4.2', 'But deep down')], pause=1.2),
    dict(id='P09', stage='END', ch='7. THE END OF THE DREAM',
         text="At the end of the dream waits a new *End*, with a *dragon* to beat and *wings* to fly over everything you have conquered.",
         shots=[('end_islands@0.0-2.0', None), ('dragon', 'with a dragon'), ('elytra', 'wings to fly')]),
    dict(id='P10', ch='EPILOGUE: LUCID DREAMER',
         text="Bring back the rarest treasures of every chapter, and the *Dream Star* is yours.",
         shots=[('dream_star', None)], pause=0.6),
    dict(id='P11',
         text="And there is *so much more*.",
         shots=[('m_backpack', None), ('m_waystone@0.5', None), ('m_snail', None), ('m_animals', None), ('m_moobloom', None),
                ('m_graveyard', None), ('m_wand', None)], pause=5.4),
    dict(id='P12',
         text="*Over two hundred and fifty* mods. *Three hundred and seventy two* quests. *Sixteen* chapters. *One* dream.",
         shots=[('stats', None)]),
    dict(id='P13', end=True,
         text="Play alone or with your friends, because the *server pack* is included. Two shader packs come with it too, just switch them on. *Dreamcraft*, free on *CurseForge*.",
         shots=[('outro', None), ('endcard', 'Dreamcraft, free')]),
]

SCRIPTS = dict(v3=V3)

# Etiketten der Montage ("so much more"), *Wort* = gold
MONTAGE_TAGS = {'m_backpack': '*BACKPACKS*', 'm_waystone': '*WAYSTONES*', 'm_snail': 'RIDE A *SNAIL*',
                'm_animals': '*WILD ANIMALS*', 'm_moobloom': '*MOOBLOOMS*', 'm_graveyard': '*HAUNTED GRAVEYARDS*',
                'm_wand': '*BUILDING WANDS*'}
# Eigene Mods des Autors: kleine Pille beim ersten Shot (nicht im Sprechtext)
MOD_TAGS = {'questbook': 'QUEST ICONS', 'pets_meadow': 'TAMACRAFT', 'raft_sail': 'BEACH CRAFT – MADE FOR DREAMCRAFT'}

# Aussprache (nur fuer den Sprecher; die Untertitel behalten den Skripttext)
SAY = {'CurseForge': 'Curse Forge', 'Dreamcraft': 'Dream craft'}
# Fuer die Whisper-Pruefung: gehoerte Schreibweisen, die als Treffer fuer das Skriptwort zaehlen
HEARD = {'dreamcraft': ['dreamcraft', 'dreamcrafts', 'dreamcraftt'],
         'curseforge': ['curseforge', 'curseforged', 'cursefordge'],
         'nether': ['nether', 'neither'],
         'paladin': ['paladin', 'paladins'],
         'mutated': ['mutated', 'mutate'],
         'rogue': ['rogue', 'rouge', 'rogues']}
# Zahlen, die Whisper als Ziffern schreibt (laengste zuerst ersetzen)
NUMS = {'372': 'three hundred and seventy two', '250': 'two hundred and fifty', '157': 'one hundred and fifty seven',
        '16': 'sixteen', '10': 'ten'}

POST = dict(
    v3=dict(
        title="You fall asleep in Minecraft... and wake up in a dream with 250+ mods",
        body="""Dreamcraft is a free Minecraft modpack for 26.3 (Fabric): 250+ mods, 372 quests in 16 chapters that guide
you from the first tree to the Dream Star, 157 new biomes, castles and villages, a new Nether and a new End, the
wizard, paladin, archer and rogue classes, mutant monsters, machines and quarries, real cooking - and a whole
endless ocean dimension where you build your own raft (Beach Craft, made for Dreamcraft), with sharks,
lighthouses, a drowned city and the Leviathan. Ten rare pets hide in the dream (Tamacraft).

Server pack included. Two shader packs are included too (off by default) - this video was filmed with
Complementary Reimagined.

Dreamcraft - free on CurseForge: https://www.curseforge.com/minecraft/modpacks/dreamcraft-new

Music: "Five Armies" by Kevin MacLeod (incompetech.com)
Licensed under Creative Commons: By Attribution 4.0 License
http://creativecommons.org/licenses/by/4.0/
""",
        tags="#minecraft #minecraftmods #modpack #moddedminecraft #dreamcraft #curseforge #minecraftshaders #minecraftrpg #gaming #fyp"),
)
