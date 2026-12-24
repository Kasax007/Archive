"""dry run of the factory core alone (full)"""
import os; os.environ['FORGE']='full'
import d_forge as A
def build(): A.build(); A.expo('../out/forge_dry.json')
