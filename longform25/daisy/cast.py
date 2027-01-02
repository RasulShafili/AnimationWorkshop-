"""Heights for the checks. People live in dy_people."""
from dy_kit import P
from filmkit.lib import K
LEADS=("BEN","CROW","REMY","DOT","PLUM","LENA","FOREMAN")
HEIGHT={who:K.height(who) for who in K.CAST}
