"""Designs reference candidates for the given speakers with the pipeline's own make_refs, in a scratch work folder
(the real work folder is not touched): three candidates per speaker from the cast description, words and pitch
checked, the most typical one chosen. Usage: design_cands.py <scratch work> speaker..."""
import argparse, os, sys
sys.path.insert(0, '/home/user/dungeon-crawler-steve/tools/content/voice/lead')
import synth
repo = '/home/user/dungeon-crawler-steve'
cast, lines = synth.load_cast(repo), synth.load_script(repo)
synth.make_refs(argparse.Namespace(batch=4), sys.argv[1], cast, lines, sys.argv[2:])
