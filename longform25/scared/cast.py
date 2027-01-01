"""Heights for the checks. People live in sc_people."""
from sc_kit import P
from filmkit.lib import K
LEADS=("BEN","MILO","JUNO","MAYOR","MOM","IVY","DRIVER")
HEIGHT={who:K.height(who) for who in K.CAST}
