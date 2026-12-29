"""Heights for the checks. People live in we_people."""
from we_kit import P
from filmkit.lib import K
LEADS=("BEN","ROSIE","OMAR","MAYOR","PIP","LUND","CHAMPION","DRIVER")
HEIGHT={who:K.height(who) for who in K.CAST}
