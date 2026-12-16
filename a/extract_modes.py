"""从汽水模式选择截图里提取模式图标 -> 透明 PNG
输入：docs/screenshots/07_mode_fresh.png, 08_mode_more.png
输出：static/modes/*.png
"""
import os
from PIL import Image

COLS = [130, 306, 482]
BOX = 62  # 裁剪边长

# (行index, 列index, key)   行索引按检测到的图标行从上到下
FRESH = [
    (0, 0, 'focus'), (0, 1, 'moyu'), (0, 2, 'emo'),
    (1, 0, 'dj'), (1, 1, 'sleep'), (1, 2, 'fitness'),
    (2, 0, 'douyin'), (2, 1, 'bath'), (2, 2, 'chill'),
    (3, 0, 'happy'), (3, 1, 'electronic'), (3, 2, 'lucky'),
    (4, 0, 'library'), (4, 1, 'cantonese'), (4, 2, 'commute'),
    (5, 0, 'breakup'), (5, 1, 'flat'), (5, 2, 'western'),
    (6, 0, 'clean'), (6, 1, 'guofeng'), (6, 2, 'game'),
    (7, 0, 'drive'), (7, 1, 'rap'), (7, 2, 'immersive'),
]

MORE = [
    # 第一行是 scroll 时被截断的 驾车/说唱/沉浸，跳过
    (1, 0, 'heal'), (1, 1, 'lightmusic'), (1, 2, 'tavern'),
    (2, 0, 'ktv'), (2, 1, 'wakeup'), (2, 2, 'romantic'),
    (3, 0, 'rock'), (3, 1, 'rnb'), (3, 2, 'buddha'),
    (4, 0, 'oldies'), (4, 1, 'folk'), (4, 2, 'sweetfemale'),
    (5, 0, 'kpop'), (5, 1, 'japanese'), (5, 2, 'travel'),
    (6, 0, 'children'), (6, 1, 'rain'), (6, 2, 'beach'),
    (7, 0, 'country'), (7, 1, 'classical'),
]
# 08 第二行是「夜晚」，单独补
MORE_NIGHT = (1, 2, 'night')

# 08 的行：0=截断行(驾车/说唱/沉浸) 1=夜晚行...
MORE_ROWS = [
    (1, 0, 'night_at'),  # 占位，实际夜晚在上方单独处理
]


def detect_rows(img, x0, x1, thresh=140, min_count=3):
    """在 x0..x1 区域内扫描，返回亮块的行中心"""
    px = img.load()
    profile = []
    for y in range(img.height):
        c = 0
        for x in range(x0, x1):
            r, g, b = px[x, y][:3]
            if max(r, g, b) > thresh:
                c += 1
        profile.append(c)

    bands = []
    start = None
    for y, c in enumerate(profile):
        if c >= min_count:
            if start is None:
                start = y
        else:
            if start is not None:
                if y - start >= 20:  # 图标块最小高度
                    bands.append((start, y))
                start = None
    if start is not None:
        bands.append((start, len(profile)))

    centers = [(a + b) // 2 for a, b in bands]
    # 合并间距过近的块（同一图标被切开）
    merged = []
    for c in centers:
        if merged and c - merged[-1] < 30:
            merged[-1] = (merged[-1] + c) // 2
        else:
            merged.append(c)
    return merged


def to_rgba(box):
    """亮度转 alpha：深色背景透明，保留彩色图标"""
    out = Image.new('RGBA', box.size)
    src = box.load()
    dst = out.load()
    w, h = box.size
    for y in range(h):
        for x in range(w):
            r, g, b = src[x, y][:3]
            m = max(r, g, b)
            if m < 95:
                dst[x, y] = (0, 0, 0, 0)
                continue
            a = min(255, int((m - 95) * 255 / (255 - 95)))
            # 归一化颜色，保持色相
            dst[x, y] = (min(255, int(r * 255 / m)),
                         min(255, int(g * 255 / m)),
                         min(255, int(b * 255 / m)),
                         a)
    return out


def extract(img, rows, specs, outdir):
    for ridx, cidx, key in specs:
        cy = rows[ridx]
        cx = COLS[cidx]
        box = img.crop((cx - BOX // 2, cy - BOX // 2, cx + BOX // 2, cy + BOX // 2))
        to_rgba(box).save(os.path.join(outdir, key + '.png'))
    print('ok')


if __name__ == '__main__':
    root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    outdir = os.path.join(root, 'static', 'modes')
    os.makedirs(outdir, exist_ok=True)

    f1 = Image.open(os.path.join(root, 'docs', 'screenshots', '07_mode_fresh.png')).convert('RGB')
    cols_x = [(COLS[0] - 30, COLS[0] + 30), (COLS[1] - 30, COLS[1] + 30), (COLS[2] - 30, COLS[2] + 30)]
    rows1 = [250, 415, 583, 751, 915, 1080, 1247, 1413]

    f2 = Image.open(os.path.join(root, 'docs', 'screenshots', '08_mode_more.png')).convert('RGB')
    rows2 = [88, 254, 420, 586, 752, 918, 1083, 1249]

    extract(f1, rows1, FRESH, outdir)
    # 08: rows2[0] 是截断行，夜晚在 rows2[1] 的第三列
    night_key = (0, 2, 'night')  # 08 第一行：说唱/沉浸/夜晚，取夜晚
    extract(f2, rows2, [night_key], outdir)
    extract(f2, rows2, MORE[0:], outdir)

    print('total files:', len(os.listdir(outdir)))
