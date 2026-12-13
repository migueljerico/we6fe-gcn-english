import struct, sys, bisect
sys.stdout.reconfigure(encoding='utf-8', errors='replace')

ppf = open('patch.ppf', 'rb').read()
pos = 57
blocks = []
while pos + 9 <= len(ppf):
    off = struct.unpack_from('<Q', ppf, pos)[0]
    ln = ppf[pos + 8]
    if off == 0 and ln == 0:
        break
    if off < 0x60000000:
        blocks.append((off, ln))
    pos += 9 + ln

f = open('clean.iso', 'rb')
base = 0x18E860
f.seek(base + 4)
count = struct.unpack('<I', f.read(4))[0]
f.seek(base + 8)
tbl = f.read(count * 8)
ents = []
for i in range(count):
    off, size = struct.unpack_from('<II', tbl, i * 8)
    if size:
        ents.append((base + off, size, i))
ents.sort()
starts = [e[0] for e in ents]

def find(a):
    j = bisect.bisect_right(starts, a) - 1
    if j < 0:
        return None
    s, size, i = ents[j]
    if s <= a < s + size:
        return i, a - s
    return None

TEXT = {16260: 'select.rel', 16259: 'parameter.rel', 16261: 'select1.rel',
        16255: 'leagcup.rel', 16256: 'main.rel', 16257: 'memorycard.rel',
        16263: 'training.rel', 16253: 'formation.rel'}

en = open(r'D:\PES Gamecube\game.en.qa153_2026-12-01.iso', 'rb')

for idx, name in TEXT.items():
    sel = []
    for off, ln in blocks:
        r = find(off)
        if r and r[0] == idx:
            sel.append((off, ln))
    if not sel:
        continue
    sel.sort()
    # merge
    merged = []
    for off, ln in sel:
        if merged and off - merged[-1][1] < 0x200:
            merged[-1][1] = max(merged[-1][1], off + ln)
        else:
            merged.append([off, off + ln])
    print('== entry %d %s: %d blocks, %d ranges' % (idx, name, len(sel), len(merged)))
    for a, b in merged:
        en.seek(a)
        s = en.read(min(70, b - a + 30))
        try:
            txt = s.decode('shift_jis', 'replace')
        except Exception:
            txt = repr(s)
        txt = txt.replace('\n', '\\n').replace('\x00', '.')
        print('   %08x-%08x (%5d) %s' % (a, b, b - a, txt[:60]))
    print()
