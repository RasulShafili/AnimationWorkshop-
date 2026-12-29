"""Register Snowford before taking the motion QA height snapshot."""
from filmkit.lib import K
try:
    import wk_people
except ModuleNotFoundError as e:
    if e.name!='wk_people':raise
LEADS=('BEN','ROSIE','OMAR','MOM','DAD','GRANDMA','WALTER','HOST')
HEIGHT={who:K.height(who) for who in K.CAST}
