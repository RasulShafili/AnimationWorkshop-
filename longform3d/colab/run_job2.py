# Colab wrapper: blender -b -P run_job.py -- <scene.py> <scene args...>
# env ONLY_FRAMES=a-b limits the frame range (used for the 1-frame engine test).
import sys, os, runpy
sys.path.insert(0, "/home/rasul/Desktop/Animations/longform3d")
import bpy, lib3d as L
_orig = L.setup
def setup(*a, **k):
    _orig(*a, **k); sc = bpy.context.scene
    if os.environ.get("ONLY_FRAMES"):
        s, e = map(int, os.environ["ONLY_FRAMES"].split("-")); sc.frame_start, sc.frame_end = s, e; sc.render.use_overwrite = True; sc.render.use_placeholder = False
    print("JOB_ENGINE", sc.render.engine, sc.frame_start, sc.frame_end, flush=True)
L.setup = setup
i = sys.argv.index("--"); script = sys.argv[i + 1]
sys.argv = [sys.argv[0], "--"] + sys.argv[i + 2:]
runpy.run_path(script, run_name="__main__")
try:
    import gpu; print("JOB_GL", gpu.platform.vendor_get(), gpu.platform.renderer_get(), flush=True)
except Exception as e: print("JOB_GL ?", e)
