"""Heights for the checks. People live in be_people."""
from be_kit import P
from filmkit.lib import K
LEADS=("BEN","ROSIE","OMAR","COLE","VIC","HANK","BAKER")
HEIGHT={who:K.height(who) for who in K.CAST}
