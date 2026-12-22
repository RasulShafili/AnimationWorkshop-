"""Small process runner shared by stale / render / qa: one forked process per task.

Why not multiprocessing.Pool: a Pool hangs for ever when the kernel kills a worker, and long-lived workers keep every
plate they baked. Here each task gets a fresh fork of the warm parent, so its memory returns to the system at the end.
    workers = auto_workers()                       # from free RAM and cores; FK_WORKERS=N is an upper bound
    for task, result, error in run(fn, tasks, workers): ...
A task that dies (OOM kill, ulimit) or raises is repeated once, alone, before it counts as an error: that heals races on
plate caches which films keep on disk. The traceback of the second try comes back as `error`.
"""
import contextlib
import ctypes
import fcntl
import os
import signal
import time
import traceback
from multiprocessing import connection, get_context
from pathlib import Path

NEED_MB = 650        # RAM one film process may take (rankzero: 385 MB peak at 1080p, motion QA about the same)
RESERVE_MB = 900     # always left free for the desktop and the parent


def free_mb():
    for line in Path("/proc/meminfo").read_text().splitlines():
        if line.startswith("MemAvailable:"):
            return int(line.split()[1]) // 1024
    return 2048


def auto_workers(requested=None, need_mb=NEED_MB):
    """Worker count: `requested`, else what free RAM and cores allow; never above $FK_WORKERS."""
    n = requested or max(1, min((free_mb() - RESERVE_MB) // need_mb, (os.cpu_count() or 2) - 1))
    cap = os.environ.get("FK_WORKERS")
    return max(1, min(n, int(cap)) if cap else n)


def _die_with_parent(parent):
    """Linux: the kernel stops this process when its parent ends, however that happens (kill, timeout, OOM)."""
    ctypes.CDLL(None).prctl(1, signal.SIGKILL)                  # PR_SET_PDEATHSIG
    if os.getppid() != parent:
        os._exit(1)


def _child(fn, task, conn, parent):
    _die_with_parent(parent)
    try:
        conn.send((fn(task), None))
    except BaseException:                       # SystemExit too: the parent decides what to do with it
        conn.send((None, traceback.format_exc(limit=6)))
    finally:
        conn.close()


def run(fn, tasks, workers=None, need_mb=NEED_MB):
    """Yield (task, result, error) as tasks finish. A new process starts only while RAM is free (one always runs)."""
    ctx = get_context("fork")
    workers = auto_workers(workers, need_mb)
    todo, live, retried, alone = list(tasks)[::-1], {}, set(), []
    try:
        while todo or live or alone:
            while todo and len(live) < workers and (not live or free_mb() > need_mb + RESERVE_MB // 2):
                _start(ctx, fn, todo.pop(), live)
            if not live and alone:
                _start(ctx, fn, alone.pop(), live)
            for conn in connection.wait(list(live), timeout=1):
                proc, task = live.pop(conn)
                try:
                    result, error = conn.recv()
                except EOFError:                # died without a word: killed
                    result, error = None, "killed"
                conn.close()
                proc.join()
                if error and repr(task) not in retried:
                    retried.add(repr(task))
                    alone.append(task)
                    continue
                if error == "killed":
                    error = f"process killed twice (exit {proc.exitcode}) - not enough memory?"
                yield task, result, error
    finally:
        for proc, _ in live.values():           # Ctrl-C or an error in the caller: leave nothing running
            proc.terminate()
        for proc, _ in live.values():
            proc.join()


def _start(ctx, fn, task, live):
    a, b = ctx.Pipe(duplex=False)
    proc = ctx.Process(target=_child, args=(fn, task, b, os.getpid()), daemon=True)
    proc.start()
    b.close()
    live[a] = proc, task
    time.sleep(.01)


@contextlib.contextmanager
def lock(folder, name):
    """Exclusive lock <folder>/<name>.lock (one per shot; also around shared json files). Freed when a process dies."""
    folder = Path(folder)
    folder.mkdir(parents=True, exist_ok=True)
    with open(folder / f"{name}.lock", "w") as f:
        fcntl.flock(f, fcntl.LOCK_EX)
        yield
