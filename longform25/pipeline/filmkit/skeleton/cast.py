"""People of this film, all from lib_anime (26 named people + extras "X7:adult:f:police", see README_CAST.md).
New clothes: outfit= / wear= in the shot. Only BEN and LBEN wear blue."""
from filmkit.lib import K

LEADS = ("BEN", "ROSIE", "OMAR", "MOM")
HEIGHT = {who: K.height(who) for who in K.CAST}
