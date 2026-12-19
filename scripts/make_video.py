#!/usr/bin/env python3
"""Turn a screen recording into the Raga Clock pixel-art card video."""

import argparse
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

W, H = 192, 108
COUNT = 144
FPS = 12
SECONDS = 12


def parse_crop(text):
    parts = text.split(",")
    if len(parts) != 4:
        raise argparse.ArgumentTypeError("crop must be X,Y,W,H")
    try:
        x, y, w, h = (int(p) for p in parts)
    except ValueError:
        raise argparse.ArgumentTypeError("crop must be X,Y,W,H")
    if w <= 0 or h <= 0:
        raise argparse.ArgumentTypeError("crop width and height must be positive")
    return x, y, w, h


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("recording")
    parser.add_argument("--start", type=float, required=True)
    parser.add_argument("--crop", type=parse_crop)
    parser.add_argument("--out", default="assets/raga-clock.png")
    args = parser.parse_args()

    if shutil.which("ffmpeg") is None:
        print("ffmpeg not found: install it with  brew install ffmpeg")
        return 1

    import numpy as np
    from PIL import Image, ImageEnhance

    B = np.array([[0,8,2,10],[12,4,14,6],[3,11,1,9],[15,7,13,5]]) / 16 - 0.47

    def palette(frames, n):
        big = np.concatenate([f.reshape(-1, 3) for f in frames[::2]])
        img = Image.fromarray((big.reshape(1, -1, 3) * 255).astype(np.uint8))
        q = img.quantize(colors=n, method=Image.MEDIANCUT, dither=Image.NONE)
        return np.array(q.getpalette()[:n * 3]).reshape(n, 3) / 255

    def dither(a, pal, spread):
        t = np.tile(B, (H // 4 + 1, W // 4 + 1))[:H, :W][..., None]
        b = a + t * spread
        d = ((b[:, :, None, :] - pal[None, None, :, :]) ** 2).sum(-1)
        return pal[d.argmin(-1)]

    out = Path(args.out)
    out.parent.mkdir(parents=True, exist_ok=True)
    preview = out.with_name(out.stem + "-preview.png")

    with tempfile.TemporaryDirectory() as tmp:
        pattern = str(Path(tmp) / "f_%04d.png")
        cmd = [
            "ffmpeg",
            "-ss", f"{args.start:g}",
            "-i", args.recording,
            "-t", str(SECONDS),
            "-vf", f"fps={FPS}",
            pattern,
        ]
        result = subprocess.run(cmd)
        if result.returncode != 0:
            print("ffmpeg failed to extract frames")
            return 1

        files = sorted(Path(tmp).glob("f_*.png"))
        if len(files) < COUNT:
            total = args.start + SECONDS
            print(
                f"only {len(files)} frames extracted: the recording needs at least "
                f"{args.start:g} + 12 seconds ({total:g} seconds)"
            )
            return 1
        files = files[:COUNT]

        processed = []
        for path in files:
            with Image.open(path) as src:
                im = src.convert("RGB")
            if args.crop:
                x, y, w, h = args.crop
                im = im.crop((x, y, x + w, y + h))
            w, h = im.size
            if w * 9 > h * 16:
                new_w = max(1, round(h * 16 / 9))
                left = (w - new_w) // 2
                im = im.crop((left, 0, left + new_w, h))
            elif w * 9 < h * 16:
                new_h = max(1, round(w * 9 / 16))
                top = (h - new_h) // 2
                im = im.crop((0, top, w, top + new_h))
            im = im.resize((W, H), Image.LANCZOS)
            im = ImageEnhance.Contrast(im).enhance(1.15)
            a = np.asarray(im.convert("RGB")).astype(np.float32) / 255
            processed.append(a)

    pal = palette(processed, 16)
    pixelated = [dither(f, pal, 0.11) for f in processed]
    sheet = np.concatenate(pixelated, 0)
    (
        Image.fromarray((sheet * 255).astype(np.uint8))
        .quantize(colors=16, dither=Image.NONE)
        .save(out, optimize=True)
    )

    with Image.open(out) as check:
        if check.size != (W, COUNT * H):
            print(f"output is {check.size[0]}x{check.size[1]}, expected {W}x{COUNT * H}")
            return 1

    scale = 3
    tw, th = W * scale, H * scale
    cols, rows = 4, 3
    board = Image.new("RGB", (cols * tw, rows * th))
    for i, frame in enumerate(pixelated[::12][:cols * rows]):
        img = Image.fromarray((frame * 255).astype(np.uint8))
        img = img.resize((tw, th), Image.NEAREST)
        board.paste(img, ((i % cols) * tw, (i // cols) * th))
    board.save(preview)

    size_kb = out.stat().st_size / 1024
    print(f"output: {out} ({size_kb:.1f} KB)")
    print("144 frames")
    print(f"preview: {preview}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
