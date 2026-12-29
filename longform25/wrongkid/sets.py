from filmkit.lib import SL
from importlib import import_module

def optional(name):
    try:return import_module(name)
    except ModuleNotFoundError as e:
        if e.name!=name:raise
A,B=optional('wk_placesA'),optional('wk_placesB')
def bake(stage):return SL.bake(stage)
