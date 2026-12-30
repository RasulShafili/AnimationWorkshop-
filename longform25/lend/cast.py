"""Heights for the checks. People live in ld_people."""
from ld_kit import P
from filmkit.lib import K
LEADS=("BEN","ROSIE","OMAR","FINN","BLOOM","PIA","BAKER")
HEIGHT={who:K.height(who) for who in K.CAST}
