#!/usr/bin/env python3
"""Smooth sun movement from a recording of the app's flat view.

The flat view moves its sun in 15 minute steps, so a straight recording jerks.
This takes the app's own frame at each quarter hour and dissolves between them.
Every sun position shown is the app's; only the dissolve in between is added.

  flat_sun.py OUT.mp4 FRAMES START END TAKE.mp4:START:END [TAKE.mp4:START:END ...]
Hours are decimal (7.5 is 7:30 AM). Takes must cover START to END and run evenly in time."""
import subprocess, sys
import numpy as np
W, H, FPS = 1080, 1920, 24
def load(path, wanted):
    r = subprocess.run(["ffmpeg", "-v", "error", "-i", path, "-vf", "select='" + "+".join(f"eq(n,{i})" for i in sorted(set(wanted))) + "'",
                        "-fps_mode", "passthrough", "-pix_fmt", "rgb24", "-f", "rawvideo", "-"], capture_output=True, check=True).stdout
    return dict(zip(sorted(set(wanted)), np.frombuffer(r, np.uint8).reshape(-1, H, W, 3)))
def count(path):
    return int(subprocess.run(["ffprobe", "-v", "error", "-count_frames", "-select_streams", "v", "-show_entries", "stream=nb_read_frames", "-of", "csv=p=0", path], capture_output=True, text=True, check=True).stdout.strip().strip(","))
def main(out, n, t0, t1, takes):
    need = [q / 4 for q in range(int(np.floor(t0 * 4)), int(np.ceil(t1 * 4)) + 1)]; keys = {}
    for spec in takes:
        p, a, b = spec.rsplit(":", 2); a, b = float(a), float(b); k = count(p)
        idx = {q: round((q - a) / (b - a) * (k - 1)) for q in need if a - 1e-9 <= q <= b + 1e-9 and q not in keys}
        if idx:
            fr = load(p, idx.values()); keys.update({q: fr[i].astype(np.float32) for q, i in idx.items()})
    missing = [q for q in need if q not in keys]
    if missing: sys.exit(f"STOP: no recorded frame for {missing}. Record them; do not guess.")
    enc = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-",
                            "-f", "lavfi", "-i", "anullsrc=r=48000:cl=stereo", "-shortest", "-c:v", "libx264", "-crf", "13", "-pix_fmt", "yuv420p", "-c:a", "aac", out], stdin=subprocess.PIPE)
    for i in range(n):
        t = t0 + (t1 - t0) * i / (n - 1); q = min(np.floor(t * 4) / 4, need[-2]); u = (t - q) * 4
        enc.stdin.write(((1 - u) * keys[q] + u * keys[q + .25] + .5).clip(0, 255).astype(np.uint8).tobytes())
    enc.stdin.close(); sys.exit(enc.wait())
if __name__ == "__main__":
    main(sys.argv[1], int(sys.argv[2]), float(sys.argv[3]), float(sys.argv[4]), sys.argv[5:])
