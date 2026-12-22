"""People of this film. PIKE and the runner are library extras under their own names."""
from filmkit.lib import K

K.add("PIKE", "X45:elder:m")
K.add("RUNNER", "X32:adult:m", "track", top="d9622e", shoes="f0ede6")
LEADS = ("BEN", "ROSIE", "OMAR", "PIKE", "RUNNER")
HEIGHT = {who: K.height(who) for who in K.CAST}
