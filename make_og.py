#!/usr/bin/env python3
# OG 이미지(1200x630) 생성 — 카카오톡 링크 미리보기 카드용
from PIL import Image, ImageDraw, ImageFont
import os

W, H = 1200, 630
FONTS = os.path.join(os.path.dirname(__file__), "..", "vibe_coding_ebook", "fonts")

def f(name, size):
    return ImageFont.truetype(os.path.join(FONTS, name), size)

def serif(size): return f("serif700.ttf", size)
def sans(size): return f("sans400.ttf", size)
def sans_b(size): return f("sans700.ttf", size)
def sans_k(size): return f("sans900.ttf", size)

# --- 배경 (위에서 아래로 짙은 남색) ---
img = Image.new("RGB", (W, H), (11, 20, 36))
top, bot = (17, 28, 48), (7, 12, 22)
d = ImageDraw.Draw(img)
for y in range(H):
    t = y / (H - 1)
    d.line([(0, y), (W, y)], fill=tuple(int(a + (b - a) * t) for a, b in zip(top, bot)))

# --- (광원 없이 담백한 남색 바탕) ---
d = ImageDraw.Draw(img)
d.rectangle([36, 36, W - 37, H - 37], outline=(190, 156, 70), width=2)
d.rectangle([48, 48, W - 49, H - 49], outline=(40, 55, 80), width=1)

GOLD = (228, 191, 100)
WHITE = (250, 247, 240)
MUTED = (178, 190, 208)

def tracked(draw, xy, text, font, fill, tracking=0):
    x, y = xy
    for ch in text:
        draw.text((x, y), ch, font=font, fill=fill)
        x += font.getlength(ch) + tracking

def put(draw, xy, s, font, fill):
    draw.text(xy, s, font=font, fill=fill)

# 눈썹
tracked(d, (94, 92), "크랩독서회 12월 북클럽 특강", sans(27), GOLD, tracking=4)

# 제목
put(d, (88, 150), "아이디어가 돈이 되는", sans_b(84), WHITE)
put(d, (86, 246), "AI 코딩", sans_k(112), GOLD)

# 부제
put(d, (92, 404), "무자본 창업 길라잡이", sans(48), (226, 232, 241))

# 한 줄 요약
put(d, (94, 470), "코딩을 모르는 사람이 말로 시켜서 내 앱을 갖는 두 시간", sans(25), (150, 164, 184))

# 구분선
d.rectangle([94, 522, 214, 525], fill=GOLD)

# 일시·강사
put(d, (92, 548), "2026. 12. 09 (수) 22:00  ·  온라인 줌  ·  박종익", sans(28), MUTED)

out = os.path.join(os.path.dirname(__file__), "og.png")
img.save(out, "PNG", optimize=True)
print("saved", out, img.size, os.path.getsize(out), "bytes")
