import sys
from pathlib import Path
here=Path(__file__).resolve().parent
sys.path[:0]=[str(here.parent),str(here.parent/'island')]
from island.cast import draw, HEIGHT, QA_NAME, K
sys.path.insert(0,str(here))
