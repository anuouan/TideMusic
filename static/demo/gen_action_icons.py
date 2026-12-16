"""生成播放页操作栏图标（白色，透明底，96x96）
用法: python gen_action_icons.py
"""
import os
import struct
import zlib

W = H = 96
WHITE = (255, 255, 255)


def write_png(path, pixels):
    raw = b''.join(b'\x00' + bytes(pixels[y]) for y in range(H))

    def chunk(tag, data):
        body = tag + data
        return struct.pack('>I', len(data)) + body + struct.pack('>I', zlib.crc32(body) & 0xffffffff)

    blob = (b'\x89PNG\r\n\x1a\n'
            + chunk(b'IHDR', struct.pack('>IIBBBBB', W, H, 8, 6, 0, 0, 0))
            + chunk(b'IDAT', zlib.compress(raw, 9))
            + chunk(b'IEND', b''))
    open(path, 'wb').write(blob)


def blank():
    return [[0] * (W * 4) for _ in range(H)]


def put(px, x, y, rgb=WHITE, a=255):
    if 0 <= x < W and 0 <= y < H:
        i = x * 4
        px[y][i:i + 4] = bytes([rgb[0], rgb[1], rgb[2], a])


def disc(px, cx, cy, r):
    for y in range(int(cy - r) - 1, int(cy + r) + 1):
        for x in range(int(cx - r) - 1, int(cx + r) + 1):
            if (x - cx) ** 2 + (y - cy) ** 2 <= r * r:
                put(px, x, y)


def ring(px, cx, cy, r, w):
    ri = (r - w) ** 2
    for y in range(int(cy - r) - 1, int(cy + r) + 1):
        for x in range(int(cx - r) - 1, int(cx + r) + 1):
            d = (x - cx) ** 2 + (y - cy) ** 2
            if ri <= d <= r * r:
                put(px, x, y)


def heart(px):
    # 两个圆 + 三角
    disc(px, 36, 36, 20)
    disc(px, 60, 36, 20)
    for y in range(30, 84):
        t = (y - 30) / 54.0
        half = 40 * (1 - t)
        for x in range(int(48 - half), int(48 + half) + 1):
            put(px, x, y)


def bubble(px):
    # 圆角气泡 + 小尾巴
    for y in range(20, 70):
        for x in range(14, 82):
            dx = max(14 + 18 - x, 0, x - (82 - 18))
            dy = max(20 + 18 - y, 0, y - (70 - 18))
            if dx * dx + dy * dy <= 18 * 18:
                put(px, x, y)
    # 尾巴
    for y in range(66, 84):
        w = max(0, 18 - (y - 66))
        for x in range(30, 30 + w):
            put(px, x, y)
    # 三个点（挖空为透明：写 alpha 0）
    for cx in (34, 48, 62):
        for y in range(38, 52):
            for x in range(cx - 5, cx + 6):
                if (x - cx) ** 2 + (y - 45) ** 2 <= 25:
                    i = x * 4
                    px[y][i:i + 4] = b'\x00\x00\x00\x00'


def share(px):
    # 向上的箭头 + 尾巴
    for y in range(20, 58):
        half = max(0, (y - 20) * 0.9)
        for x in range(int(48 - half), int(48 + half) + 1):
            put(px, x, y)
    # 竖杆
    for y in range(40, 78):
        for x in range(42, 55):
            put(px, x, y)
    # 底部横线
    for x in range(24, 73):
        for y in range(72, 82):
            put(px, x, y)


def more(px):
    for cy in (26, 48, 70):
        disc(px, 48, cy, 7)


if __name__ == '__main__':
    out = os.path.dirname(os.path.abspath(__file__))
    for name, fn in [('heart', heart), ('comment', bubble), ('share', share), ('more', more)]:
        px = blank()
        fn(px)
        write_png(os.path.join(out, f'act-{name}.png'), px)
        print('generated', name)
    print('done ->', out)
