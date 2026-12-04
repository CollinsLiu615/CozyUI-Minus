#!/usr/bin/env python3
"""把 fmt 1-3 的包的 GUI 纹理压回原版尺寸（1 倍）。

1.8 - 1.12 的 `Gui.drawTexturedModalRect` 用硬编码的 1/256 作为 UV 缩放因子：
纹理一旦放大到 4 倍，每个按钮、滑块、容器面板取的 UV 都落在错误的区域上，
表现为"整个图集被压进一个按钮"或"面板与槽位对不上"。
1.13 起改用 blit(..., texWidth) 传入真实宽度，才支持放大图集。

因此 fmt 1-3 必须先 build（4 倍），再跑本脚本压回 1 倍，最后跑 animate.py
注入渐变（此时帧尺寸是 256x256，8 帧共 256x2048）。

用法：
    python3 tools/flatten_gui.py            # 处理 dist/ 下 fmt 1-3 的包
    python3 tools/flatten_gui.py 1.8.9      # 只处理某个 jar 对应的段
"""

from __future__ import annotations

import io
import os
import sys
import zipfile

from PIL import Image

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DIST = os.path.join(ROOT, "dist")
VANILLA = os.path.join(ROOT, "vanilla")

# 只有这些段的客户端把 1/256 写死在 GUI 绘制里。
BANDS = {
    "1.6.1-1.8.9": "1.8.9",
    "1.9-1.10.2": "1.10.2",
    "1.11-1.12.2": "1.12.2",
}

GUI_PREFIX = "assets/minecraft/textures/gui/"


def flatten(zip_path: str, jar_path: str) -> int:
    van = zipfile.ZipFile(jar_path)
    tmp = zip_path + ".tmp"
    changed = 0
    with zipfile.ZipFile(zip_path) as src, \
            zipfile.ZipFile(tmp, "w", zipfile.ZIP_DEFLATED) as dst:
        for item in src.infolist():
            data = src.read(item.filename)
            if item.filename.startswith(GUI_PREFIX) and item.filename.endswith(".png"):
                im = Image.open(io.BytesIO(data)).convert("RGBA")
                if item.filename in van.namelist():
                    tw, th = Image.open(io.BytesIO(van.read(item.filename))).size
                else:
                    tw, th = im.width // 4, im.height // 4
                if (im.width, im.height) != (tw, th):
                    im = im.resize((tw, th), Image.LANCZOS)
                    buf = io.BytesIO()
                    im.save(buf, format="PNG", optimize=True)
                    data = buf.getvalue()
                    changed += 1
            dst.writestr(item, data)
    os.replace(tmp, zip_path)
    van.close()
    return changed


def main() -> int:
    want = set(sys.argv[1:])
    total = 0
    for band, jarver in BANDS.items():
        if want and jarver not in want and band not in want:
            continue
        zip_path = os.path.join(DIST, f"CozyUI-_{band}.zip")
        jar_path = os.path.join(VANILLA, f"client-{jarver}.jar")
        if not os.path.exists(zip_path):
            print(f"缺少 {os.path.basename(zip_path)}")
            continue
        if not os.path.exists(jar_path):
            print(f"缺少 {os.path.basename(jar_path)}")
            continue
        n = flatten(zip_path, jar_path)
        total += n
        print(f"{band:14s} 压回 1x：{n} 张")
    print(f"共 {total} 张")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
