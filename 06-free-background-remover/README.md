# Free Background Remover: Photo + Video

**Remove or replace the background of any photo or video for free, with two open-source AI tools: BiRefNet for photos and Robust Video Matting (RVM) for videos.**

Most background removers are paid apps or leave rough edges. These two models run on a normal laptop, no graphics card needed. BiRefNet gives the sharpest edges on still images, including hair. RVM is built for people on video: it remembers previous frames, so the edges stay steady instead of flickering.

![Before and after](guide/slide-01.png)

## What's in this folder

| File | What it is |
|---|---|
| [`guide/free-background-remover-guide.pdf`](guide/free-background-remover-guide.pdf) | The full 10-slide guide as one PDF: use it with Claude, or on your own |
| [`guide/`](guide/) | The same slides as separate images (`slide-01.png` to `slide-10.png`) |
| [`scripts/photo_bg.py`](scripts/photo_bg.py) | Photo: transparent cutout, or put yourself on a new background with colour matching |
| [`scripts/video_bg.py`](scripts/video_bg.py) | Video: replace the background with an image or video, or make a green screen |
| [`scripts/requirements.txt`](scripts/requirements.txt) | The Python packages the scripts need |

**To download a file:** click it, then click the download button (↓) at the top right.

## Which tool for what

| | BiRefNet | Robust Video Matting |
|---|---|---|
| Best for | Photos | Videos of people |
| How it works | Each image on its own | Remembers past frames |
| Result | Sharpest edges and hair | Smooth, steady edges, no flicker |
| Model download | 973 MB (lite: 224 MB) | 15 MB |
| Licence | MIT | GPL-3.0 |

## What you need

- Python 3.11, 3.12 or 3.13
- FFmpeg
- 8 GB RAM or more for the full BiRefNet model (the lite model needs less)
- No GPU needed. A GPU only makes it faster.

## Two ways to use it

### Option A: let Claude do it

Use Claude with access to your computer (for example Claude Code, or the Claude desktop app with your folder connected) and paste:

> Set up free background removal on my computer. Install Python 3.12 and FFmpeg if missing, then `pip install "rembg[cpu,cli]" onnxruntime opencv-python`. Download the BiRefNet model (birefnet-general) and the Robust Video Matting ONNX model. Test both on one sample and tell me if anything failed.

Then ask, for example:

> Remove the background from **photo.jpg** with BiRefNet (birefnet-general). Put me on **new-bg.jpg**. Match light, colour and camera angle. Keep the background sharp.

> Use Robust Video Matting on **talk.mp4**. Replace my background with **office.jpg**, keep the audio and the same resolution and frame rate.

More prompts are in the guide (slides 4 and 5).

### Option B: run it yourself

**1. Install once**

```bash
# Windows: install Python from python.org (tick "Add to PATH"), then:
winget install Gyan.FFmpeg

# Mac:
brew install python@3.12 ffmpeg

# Both:
pip install -r scripts/requirements.txt
```

**2. Photos (BiRefNet)**

```bash
# transparent cutout
rembg i -m birefnet-general photo.jpg cutout.png

# a whole folder
rembg p -m birefnet-general photos/ cutouts/

# put yourself on a new background, with colour matching
python scripts/photo_bg.py photo.jpg --bg new-bg.jpg
python scripts/photo_bg.py photo.jpg --bg new-bg.jpg --lite   # less memory
```

**3. Videos (Robust Video Matting)**

```bash
python scripts/video_bg.py talk.mp4 --bg office.jpg    # image background
python scripts/video_bg.py talk.mp4 --bg beach.mp4     # video background
python scripts/video_bg.py talk.mp4 --green            # green screen for your editor
```

The video script downloads the 15 MB RVM model on first run, keeps your audio, and picks the downsample ratio for you. To set it yourself, use `--ratio`:

| Video size | Portrait / talking | Full body |
|---|---|---|
| 720p | 0.375 | 0.6 |
| 1080p | 0.25 | 0.4 |
| 4K | 0.125 | 0.2 |
| ≤ 512 px | 1 | 1 |

## Tips for a clean, real-looking result

- **Nothing touching you.** A chair or wall right behind your head can get kept as part of you.
- **Calm hands.** Fast moves blur, and blurred hands turn see-through.
- **Light on your face**, a plain background behind you.
- **Match the new background:** same camera height, distance and sun direction. Outdoor photo → outdoor scene.
- **Use RVM's cleaned foreground** (`video_bg.py` does this), so no old-wall colour stays around your hair.

## Sources

- rembg (BiRefNet models, CLI): https://github.com/danielgatis/rembg
- BiRefNet: https://github.com/ZhengPeng7/BiRefNet
- Robust Video Matting: https://github.com/PeterL1n/RobustVideoMatting
- Lin et al., "Robust High-Resolution Video Matting with Temporal Guidance", WACV 2022, arXiv:2108.11515
