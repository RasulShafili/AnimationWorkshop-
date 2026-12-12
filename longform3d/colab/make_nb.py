import json
md = """# 3D render (Colab T4)
**Etməli olduğunuz yeganə iş:** yuxarıdakı menyudan **Runtime → Run all** (və ya `Ctrl+F9`) basın.
Google Drive icazəsi soruşsa: **Connect to Google Drive → hesabınızı seçin → Continue / Allow**.
Sonra bu sekməni **açıq saxlayın** (bağlamayın). Qalanını Claude edir."""
code = r'''
import os, subprocess, time, glob, shlex, datetime
def sh(c, **k): return subprocess.run(c, shell=True, text=True, capture_output=True, **k)
LOG = []
def say(*a):
    s = " ".join(str(x) for x in a); print(s, flush=True); LOG.append(s)
    try: open(f"{ROOT}/status.txt", "w").write("\n".join(LOG[-200:]))
    except Exception: pass
ROOT = "/content/drive/MyDrive/colab3d"
g = sh("nvidia-smi --query-gpu=name,memory.total,driver_version --format=csv,noheader")
if g.returncode:
    raise SystemExit("GPU YOXDUR!  Menyu: Runtime -> Change runtime type -> T4 GPU -> Save. Sonra yenə Runtime -> Run all.")
sh("pkill -f blender-4.5.16")                     # stop any old render left from a previous run
from google.colab import drive; drive.mount("/content/drive")
say("START", datetime.datetime.now().isoformat(timespec="seconds"), "| GPU:", g.stdout.strip())
JOBS = [l.split() for l in open(f"{ROOT}/JOBS.txt") if l.strip() and not l.startswith("#")]
# --- Blender
BL = "/content/blender-4.5.16-linux-x64/blender"
if not os.path.exists(BL):
    say("Blender yüklənir...")
    sh("cd /content && wget -q https://download.blender.org/release/Blender4.5/blender-4.5.16-linux-x64.tar.xz && tar xf blender-4.5.16-linux-x64.tar.xz")
sh("apt-get -qq install -y fonts-dejavu-core xvfb libegl1 libxkbcommon0 libsm6 libxi6 libxxf86vm1 libxfixes3 libxrender1 libgl1 > /dev/null 2>&1")
# our scripts use /home/rasul/... paths -> point them at the Drive copy
os.makedirs("/home/rasul/Desktop/Animations", exist_ok=True)
sh("ln -sfn /content/drive/MyDrive/colab3d/longform3d /home/rasul/Desktop/Animations/longform3d")
W = "/home/rasul/Desktop/Animations/longform3d/colab/run_job2.py"
def blender(prefix, job, frames=None, timeout=None):
    env = dict(os.environ, **({"ONLY_FRAMES": frames} if frames else {}))
    scene = "/home/rasul/Desktop/Animations/longform3d/" + job[0]
    cmd = f"{prefix} {BL} -b -P {W} -- {scene} {' '.join(job[1:])}"
    return subprocess.run(cmd, shell=True, text=True, capture_output=True, env=env, timeout=timeout)
# --- make EGL use the NVIDIA GPU instead of Mesa llvmpipe (CPU)
DRV = g.stdout.strip().split(",")[-1].strip()
def find_egl():
    r = sh("ldconfig -p | grep -o '/.*libEGL_nvidia.so[.0-9]*' | head -1; ls /usr/lib64-nvidia/libEGL_nvidia.so* /opt/nvegl/libEGL_nvidia.so* 2>/dev/null | head -1")
    return [l for l in r.stdout.split() if l][:1]
egl = find_egl()
if not egl:
    say("libEGL_nvidia yoxdur -> NVIDIA drayverindən çıxarılır", DRV)
    for url in (f"https://us.download.nvidia.com/tesla/{DRV}/NVIDIA-Linux-x86_64-{DRV}.run",
                f"https://us.download.nvidia.com/XFree86/Linux-x86_64/{DRV}/NVIDIA-Linux-x86_64-{DRV}.run"):
        if sh(f"cd /content && wget -q -O drv.run {url}").returncode == 0: break
    sh(f"cd /content && rm -rf drv && sh drv.run -x --target drv > /dev/null && mkdir -p /opt/nvegl && "
       f"cp drv/libEGL_nvidia.so.{DRV} drv/libnvidia-eglcore.so.{DRV} drv/libnvidia-glsi.so.{DRV} drv/libnvidia-glcore.so.{DRV} "
       f"drv/libnvidia-gpucomp.so.{DRV} drv/libGLESv2_nvidia.so.{DRV}* drv/libnvidia-tls.so.{DRV} /opt/nvegl/ 2>/dev/null; "
       f"cd /opt/nvegl && ln -sf libEGL_nvidia.so.{DRV} libEGL_nvidia.so.0")
    egl = find_egl()
say("EGL_NVIDIA", egl or "TAPILMADI")
EGLJSON = "/usr/share/glvnd/egl_vendor.d/10_nvidia.json"
os.makedirs(os.path.dirname(EGLJSON), exist_ok=True)
open(EGLJSON, "w").write('{"file_format_version":"1.0.0","ICD":{"library_path":"%s"}}' % (egl[0] if egl else "libEGL_nvidia.so.0"))
os.environ["__EGL_VENDOR_LIBRARY_FILENAMES"] = EGLJSON            # only NVIDIA, never Mesa
os.environ["LD_LIBRARY_PATH"] = "/usr/lib64-nvidia:/opt/nvegl:" + os.environ.get("LD_LIBRARY_PATH", "")
# --- 1-frame test: must report an NVIDIA renderer
METHODS = [("direct", "")]
job0 = JOBS[0]; chosen = None
for name, pre in METHODS:
    t = time.time()
    try: r = blender(pre, job0, frames="1-1", timeout=900)
    except subprocess.TimeoutExpired: say("TEST", name, "TIMEOUT"); continue
    out = r.stdout + r.stderr; ok = r.returncode == 0 and "Saved:" in out and "NVIDIA" in out.split("JOB_GL")[-1][:200]
    gl = [l for l in out.splitlines() if "JOB_GL" in l or "JOB_ENGINE" in l or "Error" in l or "error" in l][:8]
    say("TEST", name, "OK" if ok else f"FAIL rc={r.returncode}", f"{time.time()-t:.0f}s", *gl)
    open(f"{ROOT}/test_{name}.log", "w").write(out[-20000:])
    if ok: chosen = (name, pre); break
if not chosen: raise SystemExit("GPU ilə EEVEE alınmadı — Claude log-lara baxacaq (status.txt).")
say("METHOD", chosen[0])
# --- full renders (resumable: frames already on Drive are skipped)
for job in JOBS:
    gone = sh(f"find {ROOT}/longform3d -path '*/out/*' -name '*.jpg' -size 0 -print -delete").stdout.split()
    if gone: say("  boş kadr silindi:", len(gone))          # half-written frames from a killed run
    t = time.time(); say("RENDER", " ".join(job))
    p = subprocess.Popen(f"{chosen[1]} {BL} -b -P {W} -- /home/rasul/Desktop/Animations/longform3d/{job[0]} {' '.join(job[1:])}",
                         shell=True, text=True, stdout=subprocess.PIPE, stderr=subprocess.STDOUT)
    n = 0
    for line in p.stdout:
        if line.startswith("Saved:"):
            n += 1
            if n % 24 == 0: say(f"  {n} kadr, {(time.time()-t)/n:.2f} s/kadr")
    p.wait(); say("DONE", " ".join(job), f"rc={p.returncode}", f"{n} yeni kadr", f"{time.time()-t:.0f}s")
bad = sh(f"find {ROOT}/longform3d -path '*/out/*' -name '*.jpg' -size 0").stdout.split()
say("BOŞ KADR QALDI:", len(bad)) if bad else None
say("ALL_DONE", datetime.datetime.now().isoformat(timespec="seconds"))
'''
nb = {"nbformat": 4, "nbformat_minor": 0,
      "metadata": {"accelerator": "GPU", "colab": {"provenance": [], "gpuType": "T4"},
                   "kernelspec": {"name": "python3", "display_name": "Python 3"}},
      "cells": [{"cell_type": "markdown", "metadata": {}, "source": md},
                {"cell_type": "code", "metadata": {}, "execution_count": None, "outputs": [], "source": code.strip()}]}
json.dump(nb, open("render3d.ipynb", "w"), ensure_ascii=False, indent=1)
