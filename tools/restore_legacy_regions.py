#!/usr/bin/env python3
"""把老版本仍在使用、但 1.20.1 已经搬走的图集区域还原成原版。

1.20.1 把不少 GUI 内容拆成了独立文件（状态效果图标搬到 textures/mob_effect/），
原来的位置就留空了。1.8 - 1.12 仍然从 inventory.png 的 (0,198) 取那 24 个效果
图标，于是被上游的空白盖掉，buff/debuff 图标整个不显示。

这里按版本把"上游为空、原版有内容"的固定区域贴回原版。
"""

from __future__ import annotations

import io
import os
import sys
import zipfile

import numpy as np
from PIL import Image

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DIST = os.path.join(ROOT, "dist")
VANILLA = os.path.join(ROOT, "vanilla")

INV = "assets/minecraft/textures/gui/container/inventory.png"

# (band, jar version, [(path, (x0, y0, x1, y1)), ...])
JOBS = [
    ("1.9-1.10.2", "1.10.2", [(INV, (0, 198, 192, 256))]),
    ("1.11-1.12.2", "1.12.2", [(INV, (0, 198, 192, 256))]),
]


def region_is_empty(im: Image.Image, box) -> bool:
    a = np.array(im.crop(box))[:, :, 3]
    return int((a > 0).sum()) == 0


def run() -> int:
    for band, jarver, patches in JOBS:
        zip_path = os.path.join(DIST, f"CozyUI-_{band}.zip")
        jar_path = os.path.join(VANILLA, f"client-{jarver}.jar")
        if not (os.path.exists(zip_path) and os.path.exists(jar_path)):
            print(f"跳过 {band}（缺包或 jar）")
            continue
        van = zipfile.ZipFile(jar_path)
        tmp = zip_path + ".tmp"
        touched = 0
        with zipfile.ZipFile(zip_path) as src, \
                zipfile.ZipFile(tmp, "w", zipfile.ZIP_DEFLATED) as dst:
            for item in src.infolist():
                data = src.read(item.filename)
                for path, box in patches:
                    if item.filename != path or path not in van.namelist():
                        continue
                    ours = Image.open(io.BytesIO(data)).convert("RGBA")
                    if ours.size != (256, 256):
                        # 4x 包：区域坐标按比例放大
                        f = ours.width // 256
                        sbox = tuple(v * f for v in box)
                    else:
                        sbox = box
                    ref = Image.open(io.BytesIO(van.read(path))).convert("RGBA")
                    ref = ref.resize(ours.size, Image.NEAREST)
                    ours.paste(ref.crop(sbox), sbox)
                    buf = io.BytesIO()
                    ours.save(buf, format="PNG", optimize=True)
                    data = buf.getvalue()
                    touched += 1
                dst.writestr(item, data)
        os.replace(tmp, zip_path)
        van.close()
        print(f"{band:14s} 还原 {touched} 块区域")
    return 0


if __name__ == "__main__":
    raise SystemExit(run())
