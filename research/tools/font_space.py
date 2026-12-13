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

raw = get(16233)
cnt = struct.unpack_from('>H', raw, 0)[0]
pages = []
for i in range(16):
    code, off = struct.unpack_from('>II', raw, 0x20 + i * 8)
    if off:
        pages.append((code >> 16, off))
offs = sorted(o for c, o in pages)

entries = []
for c, o in pages:
    end = min([x for x in offs if x > o] + [len(raw)])
    n = (end - o) // 16
    for j in range(n):
        code = struct.unpack_from('>H', raw, o + j * 16)[0]
        goff = struct.unpack_from('>I', raw, o + j * 16 + 12)[0]
        entries.append((c, code, goff))
nonz = [g for c, code, g in entries if g]
print('total entries', len(entries), 'non-zero offsets', len(nonz))
print('empty (offset 0):', len(entries) - len(nonz))
print('min non-zero', hex(min(nonz)))
print('page entries:', [(hex(c), sum(1 for e in entries if e[0] == c)) for c in sorted(set(e[0] for e in entries))])

# free glyph slots (offset 0) codes
free = [(hex(c), hex(code)) for c, code, g in entries if not g]
print('free codes:', free[:40])

total = 0
maxend = 0
for c, code, goff in entries:
    if not goff:
        continue
    z = zlib.decompressobj()
    out = z.decompress(raw[goff:])
    clen = len(raw[goff:]) - len(z.unused_data)
    total += clen
    maxend = max(maxend, goff + clen)
print('compressed glyph bytes', total)
print('max end', hex(maxend), 'size', len(raw), 'free tail', len(raw) - maxend)
