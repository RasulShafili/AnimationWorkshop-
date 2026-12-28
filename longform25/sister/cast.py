"""Heights for the checks. People live in si_people."""
import si_people
from filmkit.lib import K
LEADS=('BEN','ROSIE','OMAR','MAYOR','PIANO','BAKER','UNCLE','STRONG')
HEIGHT={who:K.height(who) for who in K.CAST}
