"""Heights for the checks. People live in ts_people."""
from ts_kit import P
from filmkit.lib import K
LEADS=("BEN","ROSIE","OMAR","BELL","IDA","SPANNER")
HEIGHT={who:K.height(who) for who in K.CAST}
