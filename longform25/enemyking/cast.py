"""Heights for the checks. People live in ek_people."""
from ek_kit import P
from filmkit.lib import K
LEADS=("BEN","RUFUS","RUFUS_YOUNG","MUM","BO","RUBY","BERTRAM","GIRL","ADVISER","BAKER","TEACHER")
HEIGHT={who:K.height(who) for who in K.CAST}
