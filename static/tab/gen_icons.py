"""生成 tabBar 图标（纯 Python，无第三方依赖）
用法: python gen_icons.py
输出: 当前目录下的 *.png（96x96 RGBA）
"""
import os
import struct
import zlib

W = H = 96
OFF_RGB = (138, 138, 138)   # #8A8A8A 未选中
ON_RGB = (255, 255, 255)    # #FFFFFF 选中


def write_png(path, pixels):
    raw = b''.join(b'\x00' + bytes(pixels[y]) for y in range(H))

    def chunk(tag, data):
        body = tag + data
        return struct.pack('>I', len(data)) + body + struct.pack('>I', zlib.crc32(body) & 0xffffffff)

    blob = (b'\x89PNG\r\n\x1a\n'
            + chunk(b'IHDR', struct.pack('>IIBBBBB', W, H, 8, 6, 0, 0, 0))
            + chunk(b'IDAT', zlib.compress(raw, 9))
            + chunk(b'IEND', b''))
    with open(path, 'wb') as f:
        f.write(blob)


def blank():
    return [[0] * (W * 4) for _ in range(H)]


def put(px, x, y, rgb, a=255):
    if 0 <= x < W and 0 <= y < H:
        i = x * 4
        px[y][i:i + 4] = bytes([rgb[0], rgb[1], rgb[2], a])


def disc(px, cx, cy, r, rgb):
    for y in range(int(cy - r) - 1, int(cy + r) + 1):
        for x in range(int(cx - r) - 1, int(cx + r) + 1):
            if (x - cx) ** 2 + (y - cy) ** 2 <= r * r:
                put(px, x, y, rgb)


def ring(px, cx, cy, r, width, rgb):
    inner = (r - width) ** 2
    outer = r * r
    for y in range(int(cy - r) - 1, int(cy + r) + 1):
        for x in range(int(cx - r) - 1, int(cx + r) + 1):
            d = (x - cx) ** 2 + (y - cy) ** 2
            if inner <= d <= outer:
                put(px, x, y, rgb)


def rrect(px, x0, y0, x1, y1, radius, rgb):
    for y in range(y0, y1):
        for x in range(x0, x1):
            dx = max(x0 + radius - x, 0, x - (x1 - 1 - radius))
            dy = max(y0 + radius - y, 0, y - (y1 - 1 - radius))
            if dx * dx + dy * dy <= radius * radius:
                put(px, x, y, rgb)


def line(px, x0, y0, x1, y1, width, rgb):
    steps = max(abs(x1 - x0), abs(y1 - y0)) * 2 + 1
    for i in range(steps + 1):
        t = i / steps
        disc(px, x0 + (x1 - x0) * t, y0 + (y1 - y0) * t, width / 2, rgb)


def icon_discovery(rgb):
    """发现：罗盘（外环 + 菱形指针）"""
    px = blank()
    ring(px, 48, 48, 30, 7, rgb)
    # 菱形指针：上左半段实心、下右半段空心感的斜菱形
    cx, cy = 48, 48
    top = (cx, cy - 20)
    left = (cx - 13, cy)
    bottom = (cx, cy + 20)
    right = (cx + 13, cy)
    # 填充三角 上-左-右 与 下-左-右，形成菱形
    for y in range(int(cy - 20), int(cy + 20) + 1):
        for x in range(int(cx - 13), int(cx + 13) + 1):
            # 菱形内部
            if abs(x - cx) / 13.0 + abs(y - cy) / 20.0 <= 0.72:
                put(px, x, y, rgb)
    return px


def icon_square(rgb):
    """广场：四宫格"""
    px = blank()
    for ox, oy in [(20, 20), (54, 20), (20, 54), (54, 54)]:
        rrect(px, ox, oy, ox + 22, oy + 22, 6, rgb)
    return px


def icon_library(rgb):
    """歌单：列表 + 音符"""
    px = blank()
    for y in (26, 48, 70):
        line(px, 22, y, 50, y, 7, rgb)
    disc(px, 70, 66, 11, rgb)
    line(px, 79, 24, 79, 66, 6, rgb)
    return px


def icon_me(rgb):
    """我的：人像"""
    px = blank()
    disc(px, 48, 34, 15, rgb)
    for y in range(56, 84):
        for x in range(16, 80):
            dx = (x - 48) / 31.0
            dy = (y - 86) / 31.0
            d = dx * dx + dy * dy
            if 0.52 <= d <= 1.0:
                put(px, x, y, rgb)
    return px


ICONS = {
    'discovery': icon_discovery,
    'square': icon_square,
    'library': icon_library,
    'me': icon_me,
}

if __name__ == '__main__':
    out = os.path.dirname(os.path.abspath(__file__))
    for name, fn in ICONS.items():
        write_png(os.path.join(out, name + '.png'), fn(OFF_RGB))
        write_png(os.path.join(out, name + '-on.png'), fn(ON_RGB))
        print('generated', name)
    print('done ->', out)
