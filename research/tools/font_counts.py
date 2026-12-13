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

names = {16212: 'aa_m', 16213: 'ac_m', 16214: 'ar_s', 16215: 'at_l', 16216: 'br_i',
         16217: 'br_m', 16218: 'ch_i', 16219: 'ch_m', 16220: 'fr_i', 16221: 'fr_m',
         16222: 'hb_l', 16223: 'hg_l', 16224: 'ne_i', 16225: 'ne_m', 16226: 'os_s',
         16227: 'se_i', 16228: 'se_m', 16229: 'wk_l', 16230: 'wk_m', 16231: 'wk_s',
         16232: 'ws_m', 16233: 'menu'}

TARGETS = {0x91CE: '対', 0x90ED: '戦', 0x834A: 'カ', 0x82A0: 'あ', 0x815B: 'ー'}

for idx, nm in names.items():
    raw = get(idx)
    cnt = struct.unpack_from('>H', raw, 0)[0]
    gw, gh = raw[2], raw[3]
    codes = []
    for i in range(cnt):
        o = 0xA0 + i * 16
        if o + 16 > len(raw):
            break
        code = struct.unpack_from('>H', raw, o)[0]
        codes.append(code)
    hit = {TARGETS[t]: (t in codes) for t in TARGETS}
    # find offset of 対 and 戦
    o_tai = o_sen = None
    for i, c in enumerate(codes):
        if c == 0x91CE:
            o_tai = struct.unpack_from('>I', raw, 0xA0 + i * 16 + 12)[0]
        if c == 0x90ED:
            o_sen = struct.unpack_from('>I', raw, 0xA0 + i * 16 + 12)[0]
    print('%-5s cnt %4d %2dx%-2d raw %7d hit=%s  対@%s 戦@%s' % (
        nm, cnt, gw, gh, len(raw), hit,
        hex(o_tai) if o_tai else '-', hex(o_sen) if o_sen else '-'))
