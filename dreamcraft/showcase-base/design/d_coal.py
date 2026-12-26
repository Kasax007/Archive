"""The old steelworks of the Ember Forge turns only surplus coal into steel.  Its hall is always awake, four pieces of coal go into every ingot and nothing brings new coal there, so with a base that
never sleeps it would eat its whole stock.  A level emitter on the great storage now stops the grinder in front of the furnace while the storage holds less than LIMIT pieces of coal."""
import kit
from kit import *
import fixkit, tech
LIMIT=80000
def build():
    assert name(get(213,145,17))=='techreborn:grinder' and name(get(213,145,16))=='toms_storage:inventory_cable'
    fixkit.tom([(214,146,16),(214,145,16),(214,144,16)])                      # a way round for the cable that stood beside the grinder
    tech.emitter(213,145,16,'up','minecraft:coal',LIMIT,less=True)            # its back is the cable below, its signal reaches the grinder
    fixkit.tom([(214,146,16),(214,145,16),(214,144,16)])                      # once more, now with the emitter in place
    fixkit.merge(213,145,17,'{redstoneConfig:{elements:{recipe_processing:"ENABLED_OFF"}}}')
