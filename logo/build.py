"""由 square.svg 生成其他格式的 logo。square.svg 是原版，只改它。

用法：uv run --with resvg-py --with pillow python build.py
"""
import io
import re
from pathlib import Path

import resvg_py
from PIL import Image

HERE = Path(__file__).parent
SIZES = [16, 20, 24, 32, 40, 48, 64, 128, 256]
GLYPH = re.search(r' d="(M[^"]+)"', (HERE / "square.svg").read_text("utf-8")).group(1)


def rounded(zoom=1.0, border=8):
    """圆角版，四周透明。描边让白色底板在浅色背景上也有边界。"""
    return (
        '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1024 1024"><defs>'
        '<linearGradient id="plate" x1="0" y1="0" x2="0" y2="1"><stop stop-color="#fff"/><stop offset="1" stop-color="#ebebeb"/></linearGradient>'
        f'</defs><rect x="32" y="32" width="960" height="960" rx="216" fill="url(#plate)" stroke="#c4c4c4" stroke-width="{border}"/>'
        f'<path fill="#1c1c1c" transform="translate(512 512) scale({zoom}) translate(-512 -512)" d="{GLYPH}"/></svg>\n'
    )


def render(svg, size):
    return Image.open(io.BytesIO(bytes(resvg_py.svg_to_bytes(svg_string=svg, width=size, height=size)))).convert("RGBA")


def icon(size):
    # 小尺寸放大文字，笔画才不会挤在一起；描边保持约 1 像素。
    return render(rounded(1.18 if size <= 24 else 1.08 if size <= 48 else 1.0, max(8, 1024 / size * 0.8)), size)


if __name__ == "__main__":
    (HERE / "logo.svg").write_text(rounded(), "utf-8")
    render(rounded(), 1024).save(HERE / "logo.png")
    render((HERE / "square.svg").read_text("utf-8"), 1024).convert("RGB").save(HERE / "square.png")
    images = [icon(size) for size in SIZES]
    images[-1].save(HERE / "logo.ico", sizes=[(s, s) for s in SIZES], append_images=images[:-1])
