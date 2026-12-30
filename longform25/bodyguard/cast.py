"""Heights for the checks. People live in bg_people."""
from bg_kit import P
from filmkit.lib import K
LEADS=("BEN","GRETA","TOBY","ZADIE","BROCK","OTIS","GRANDPA")
HEIGHT={who:K.height(who) for who in K.CAST}
