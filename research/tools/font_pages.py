import struct, zlib, sys
sys.stdout.reconfigure(encoding='utf-8', errors='replace')

f = open('game.iso', 'rb')
base = 0x18E860
f.seek(base + 4)
count = struct.unpack('<I', f.read(4))[0]
f.seek(base + 8)
tbl = f.read(count * 8)

def get(idx):
    off, size = struct.unpack_from('<II', tbl, idx * 8)
    a = base + off
    f.seek(a)
    d = f.read(size)
    return zlib.decompressobj().decompress(d[0x20:])

for idx, nm in ((16233, 'menu'), (16213, 'ac_m'), (16227, 'se_i')):
    raw = get(idx)
    cnt = struct.unpack_from('>H', raw, 0)[0]
    gw, gh = raw[2], raw[3]
    pages = []
    for i in range(16):
        code, off = struct.unpack_from('>II', raw, 0x20 + i * 8)
        pages.append((code, off))
    used = [p for p in pages if p[1] != 0]
    print('== %s: count %d, %dx%d, size %d' % (nm, cnt, gw, gh, len(raw)))
    print('   pages:', [(hex(c), hex(o)) for c, o in pages])
    offs = sorted(set(o for c, o in used))
    total = 0
    for k, (c, o) in enumerate(used):
        end = min([x for x in offs if x > o] + [0x7FFFFFFF])
        n = (end - o) // 16
        total += n
        codes = [struct.unpack_from('>H', raw, o + j * 16)[0] for j in range(min(n, 4))]
        print('   page %02x at %06x: %d entries, first %s' % (c, o, n, [hex(x) for x in codes]))
    print('   total entries in pages:', total)
    # min glyph offset
    mn = None
    for c, o in used:
        end = min([x for x in offs if x > o] + [0x7FFFFFFF])
        n = (end - o) // 16
        for j in range(n):
            g = struct.unpack_from('>I', raw, o + j * 16 + 12)[0]
            if mn is None or g < mn:
                mn = g
    print('   first glyph offset', hex(mn) if mn else None, 'free tail', len(raw) - (mn or 0))
