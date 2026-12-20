"""Sound data for filmkit audio. Recordings: sfx_library/<film>/<category>/*.wav|mp3 (real-sfx skill, CC0)."""
CUES = {            # action: [(category, fraction of shot, [seconds]), ...]
    "hero_wakes": [("whoosh", .1, .6)],
}
BED = {             # stage: (ambience category, ...)
    "room": ("roomtone",),          # roomtone is synthesised, needs no file
}
BED_FILE = {}
