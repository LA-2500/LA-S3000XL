#!/usr/bin/env python3
"""Builds the LA S3000XL patcher page: the user's own S3000XL OS 2.00 -> HD50.img.

usage: build_patcher.py ROM_2.00.bin SAVED_OS_2.00.bin RELEASE_HD50.img OUT.html

ROM = 512 KB ROM image, SAVED = the 256 KB OS file as a 2.00 unit saves it to disk. The saved file holds RAM
areas that differ from unit to unit, so only bytes that are equal in both are used as the source.

The disk image is reduced to its used blocks, then encoded as operations against the OS:
  copy (offset, length)   bytes taken from the user's own OS
  data (length, bytes)    LA S3000XL data, disk structures, start values of RAM areas
Any run of MIN bytes or more (zeros excepted) that exists in the stable part of the OS is a copy.
"""
import base64, hashlib, json, os, sys, zlib

MIN, VERSION, BS, OSLEN = 8, '2.10', 0x2000, 0x40000
MARK = b'AKAI EMIS3000XL SAMPLER'
HERE = os.path.dirname(os.path.abspath(__file__))


def varint(n):
    o = bytearray()
    while n > 127:
        o.append(n & 127 | 128); n >>= 7
    o.append(n)
    return bytes(o)


def encode(base, ok, new):
    """ops: varint(len << 1 | copy), copy: varint(offset), data: the bytes."""
    index = {}
    for i in range(len(base) - MIN + 1):
        k = base[i:i + MIN]
        if any(k) and all(ok[i:i + MIN]):
            c = index.setdefault(k, [])
            if len(c) < 24: c.append(i)
    out, lit, i, n, copied = bytearray(), bytearray(), 0, len(new), 0

    def flush():
        if lit:
            out.extend(varint(len(lit) << 1)); out.extend(lit); lit.clear()
    while i < n:
        best = at = 0
        for c in index.get(new[i:i + MIN], ()):
            k = MIN
            while i + k < n and c + k < len(base) and ok[c + k] and new[i + k] == base[c + k]: k += 1
            if k > best: best, at = k, c
        if best:
            while not new[i + best - 1]: best -= 1          # zeros at the end: data
            flush(); out.extend(varint(best << 1 | 1)); out.extend(varint(at)); i += best; copied += best
        else:
            lit.append(new[i]); i += 1
    flush()
    return bytes(out), copied


def decode(base, ops):
    out, p = bytearray(), 0

    def rd():
        nonlocal p
        v = s = 0
        while True:
            b = ops[p]; p += 1
            v |= (b & 127) << s; s += 7
            if b < 128: return v
    while p < len(ops):
        h = rd()
        if h & 1:
            a = rd(); out += base[a:a + (h >> 1)]
        else:
            out += ops[p:p + (h >> 1)]; p += h >> 1
    return bytes(out)


def main():
    if len(sys.argv) != 5: sys.exit(__doc__)
    rom, saved, img = (open(p, 'rb').read() for p in sys.argv[1:4])
    rom = rom[OSLEN:]
    assert len(rom) == len(saved) == OSLEN and len(img) % BS == 0
    ok = bytes(a == b for a, b in zip(rom, saved))
    # blocks of the image -> runs [first block, count, index of the block in the list]
    uniq, where, runs = [], {}, []
    for n in range(len(img) // BS):
        b = img[n * BS:(n + 1) * BS]
        if not any(b): continue
        k = where.setdefault(b, len(uniq))
        if k == len(uniq): uniq.append(b)
        if runs and runs[-1][0] + runs[-1][1] == n and runs[-1][2] == k: runs[-1][1] += 1
        else: runs.append([n, 1, k])
    new = b''.join(uniq)
    ops, copied = encode(rom, ok, new)
    assert decode(rom, ops) == decode(saved, ops) == new
    lit = decode(b'\xff' * OSLEN, ops).count(0)
    z = zlib.compress(ops, 9)
    p = {'version': VERSION, 'mark': MARK.decode(), 'markAt': rom.index(MARK), 'osSize': OSLEN, 'block': BS, 'runs': runs,
         'packed': len(new), 'packedCrc': zlib.crc32(new), 'opsSize': len(ops), 'ops': base64.b64encode(z).decode(),
         'out': {'name': 'HD50.img', 'size': len(img), 'crc32': zlib.crc32(img), 'sha256': hashlib.sha256(img).hexdigest()}}
    page = open(os.path.join(HERE, 'patcher.template.html'), encoding='utf-8').read()
    html = page.replace('@@VERSION@@', VERSION).replace('@@PATCH@@', json.dumps(p))
    open(sys.argv[4], 'w', encoding='utf-8', newline='\n').write(html)
    print('%d blocks, %d bytes: %d copied from the OS, %d data (%d of them zeros); page %d KB; SHA-256 %s' % (
        len(uniq), len(new), copied, len(new) - copied, lit, len(html) // 1024, p['out']['sha256']))


if __name__ == '__main__':
    main()
