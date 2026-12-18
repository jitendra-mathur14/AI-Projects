"""
Remove (or replace) the background of a video with Robust Video Matting (RVM).
Runs on a normal CPU, no graphics card needed.

  python video_bg.py talk.mp4 --bg office.jpg          -> talk_on_office.mp4
  python video_bg.py talk.mp4 --bg beach.mp4           -> background can be a video too
  python video_bg.py talk.mp4 --green                  -> green screen version
  python video_bg.py talk.mp4 --bg office.jpg --ratio 0.375   (720p sources)

Needs:  pip install onnxruntime numpy opencv-python   and FFmpeg installed
The model (15 MB) downloads automatically the first time.
"""
import argparse, os, subprocess, json, urllib.request
import numpy as np, cv2, onnxruntime as ort

URL = "https://github.com/PeterL1n/RobustVideoMatting/releases/download/v1.0.0/rvm_mobilenetv3_fp32.onnx"
p = argparse.ArgumentParser()
p.add_argument("video")
p.add_argument("--bg", help="background image or video")
p.add_argument("--green", action="store_true", help="output a green screen instead")
p.add_argument("--ratio", type=float, default=None, help="downsample ratio (auto if not set)")
p.add_argument("--out")
a = p.parse_args()

model = os.path.join(os.path.dirname(os.path.abspath(__file__)), "rvm_mobilenetv3_fp32.onnx")
if not os.path.exists(model):
    print("downloading RVM model (15 MB) ..."); urllib.request.urlretrieve(URL, model)

info = json.loads(subprocess.run(["ffprobe", "-v", "error", "-select_streams", "v:0", "-show_entries",
        "stream=width,height,r_frame_rate:stream_side_data=rotation", "-of", "json", a.video], capture_output=True, text=True).stdout)
st = info["streams"][0]; W, H = st["width"], st["height"]
rot = next((abs(int(d.get("rotation", 0))) for d in st.get("side_data_list", [])), 0)
if rot in (90, 270): W, H = H, W
fps = st["r_frame_rate"]
# keep the matting resolution between 256 and 512 px, as the RVM authors recommend
ratio = a.ratio or min(1.0, 448 / max(W, H))

sess = ort.InferenceSession(model, providers=["CPUExecutionProvider"])
rec = [np.zeros([1, 1, 1, 1], np.float32)] * 4
dr = np.array([ratio], np.float32)

if a.green:
    bg_frame = lambda i: np.full((H, W, 3), (0, 177, 64), np.uint8)
    tag = "green"
elif a.bg and a.bg.lower().endswith((".jpg", ".jpeg", ".png", ".webp")):
    im = cv2.cvtColor(cv2.imread(a.bg), cv2.COLOR_BGR2RGB)
    s = max(W / im.shape[1], H / im.shape[0]); im = cv2.resize(im, (int(im.shape[1] * s) + 1, int(im.shape[0] * s) + 1))
    y, x = (im.shape[0] - H) // 2, (im.shape[1] - W) // 2; im = im[y:y + H, x:x + W]
    bg_frame = lambda i: im
    tag = os.path.splitext(os.path.basename(a.bg))[0]
elif a.bg:
    bgr = subprocess.Popen(["ffmpeg", "-v", "error", "-stream_loop", "-1", "-i", a.bg, "-vf",
        f"scale={W}:{H}:force_original_aspect_ratio=increase,crop={W}:{H},fps={fps}", "-f", "rawvideo", "-pix_fmt", "rgb24", "-"], stdout=subprocess.PIPE)
    bg_frame = lambda i: np.frombuffer(bgr.stdout.read(W * H * 3), np.uint8).reshape(H, W, 3)
    tag = os.path.splitext(os.path.basename(a.bg))[0]
else:
    raise SystemExit("give --bg <image/video> or --green")

out = a.out or os.path.splitext(a.video)[0] + f"_on_{tag}.mp4"
rd = subprocess.Popen(["ffmpeg", "-v", "error", "-i", a.video, "-f", "rawvideo", "-pix_fmt", "rgb24", "-"], stdout=subprocess.PIPE)
wr = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", fps, "-i", "-",
        "-i", a.video, "-map", "0:v", "-map", "1:a?", "-c:v", "libx264", "-crf", "16", "-preset", "medium", "-pix_fmt", "yuv420p",
        "-c:a", "aac", "-b:a", "192k", "-shortest", out], stdin=subprocess.PIPE)
i = 0
while True:
    buf = rd.stdout.read(W * H * 3)
    if len(buf) < W * H * 3: break
    frame = np.frombuffer(buf, np.uint8).reshape(H, W, 3)
    src = frame.transpose(2, 0, 1)[None].astype(np.float32) / 255
    fgr, pha, *rec = sess.run(None, {"src": src, "r1i": rec[0], "r2i": rec[1], "r3i": rec[2], "r4i": rec[3], "downsample_ratio": dr})
    al = pha[0, 0][..., None]
    fg = fgr[0].transpose(1, 2, 0) * 255          # RVM's cleaned foreground: no old-background colour on the edges
    comp = fg * al + bg_frame(i).astype(np.float32) * (1 - al)
    wr.stdin.write(np.clip(comp, 0, 255).astype(np.uint8).tobytes())
    i += 1
    if i % 30 == 0: print(f"{i} frames done", end="\r")
wr.stdin.close(); wr.wait()
print(f"\nsaved {out}  ({i} frames)")
