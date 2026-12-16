"""生成顶部栏小图标：搜索 / 金币（96x96，白色）"""
import os
import struct
import zlib

W = H = 96


def write_png(path, pixels):
    raw = b''.join(b'\x00' + bytes(pixels[y]) for y in range(H))

    def chunk(tag, data):
        body = tag + data
        return struct.pack('>I', len(data)) + body + struct.pack('>I', zlib.crc32(body) & 0xffffffff)

    open(path, 'wb').write(
        b'\x89PNG\r\n\x1a\n'
        + chunk(b'IHDR', struct.pack('>IIBBBBB', W, H, 8, 6, 0, 0, 0))
        + chunk(b'IDAT', zlib.compress(raw, 9))
        + chunk(b'IEND', b'')
    )


def blank():
    return [[0] * (W * 4) for _ in range(H)]


def put(px, x, y, rgb, a=255):
    if 0 <= x < W and 0 <= y < H:
        i = x * 4
        px[y][i:i + 4] = bytes([rgb[0], rgb[1], rgb[2], a])


def ring(px, cx, cy, r, w, rgb):
    ri = (r - w) ** 2
    for y in range(int(cy - r) - 1, int(cy + r) + 1):
        for x in range(int(cx - r) - 1, int(cx + r) + 1):
            d = (x - cx) ** 2 + (y - cy) ** 2
            if ri <= d <= r * r:
                put(px, x, y, rgb)


def disc(px, cx, cy, r, rgb):
    for y in range(int(cy - r) - 1, int(cy + r) + 1):
        for x in range(int(cx - r) - 1, int(cx + r) + 1):
            if (x - cx) ** 2 + (y - cy) ** 2 <= r * r:
                put(px, x, y, rgb)


def line(px, x0, y0, x1, y1, w, rgb):
    steps = max(abs(x1 - x0), abs(y1 - y0)) * 2 + 1
    for i in range(steps + 1):
        t = i / steps
        disc(px, x0 + (x1 - x0) * t, y0 + (y1 - y0) * t, w / 2, rgb)


def search_icon():
    px = blank()
    c = (255, 255, 255)
    ring(px, 42, 40, 24, 7, c)
    line(px, 60, 58, 82, 80, 9, c)
    return px


def coin_icon():
    px = blank()
    c = (232, 194, 122)
    ring(px, 48, 48, 30, 6, c)
    disc(px, 48, 48, 9, c)
    return px


if __name__ == '__main__':
    out = os.path.dirname(os.path.abspath(__file__))
    write_png(os.path.join(out, 'ic-search.png'), search_icon())
    write_png(os.path.join(out, 'ic-coin.png'), coin_icon())
    print('done ->', out)
