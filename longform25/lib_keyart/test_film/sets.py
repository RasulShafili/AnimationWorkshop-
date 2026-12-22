import ka_filmkit
import sets_lib as SL


def bake(stage):
    return ka_filmkit.blank() if stage == ka_filmkit.STAGE else SL.bake(stage)
