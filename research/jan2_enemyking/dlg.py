import sys,subprocess,os
sys.path[:0]=['longform25/enemyking']
from lines import L
ids=[l[1] for l in L if l[2]!='N']
subprocess.run(['longform25/pipeline/fk','longform25/enemyking','qa','--no-fail','--stride','3','--shots',*ids],env=dict(os.environ,FK_WORKERS='3',OPENBLAS_NUM_THREADS='1'))
