#!/usr/bin/env python3
"""Entry for news-image-20261203.

The front-page image was rendered at build time and committed as
entry.png next to this file. The grader image is bare Python 3.13
with no third-party libraries, so this program only validates the
committed PNG with the standard library and copies it, byte for
byte, to /output/entry.png. Both runs therefore write identical
bytes and need no network.
"""
import os
import struct
import sys
import zlib

PNG_SIGNATURE = b"\x89PNG\r\n\x1a\n"
MAX_BYTES = 1024 * 1024
MAX_SIDE = 1024


def fail(message):
    print(f"invalid entry image: {message}", file=sys.stderr)
    return 1


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    source = os.path.join(here, "entry.png")
    with open(source, "rb") as handle:
        data = handle.read()
    if len(data) > MAX_BYTES:
        return fail(f"{len(data)} bytes exceeds the 1 MiB limit")
    if not data.startswith(PNG_SIGNATURE):
        return fail("missing PNG signature")
    width, height = struct.unpack(">II", data[16:24])
    if width == 0 or height == 0 or width > MAX_SIDE or height > MAX_SIDE:
        return fail(f"dimensions {width}x{height} out of range")
    # Walk every chunk: the gate wants a whole PNG, so each chunk
    # must fit in the file, carry a matching CRC, and end at IEND.
    offset = len(PNG_SIGNATURE)
    seen_iend = False
    while offset + 8 <= len(data):
        (length,) = struct.unpack(">I", data[offset:offset + 4])
        kind = data[offset + 4:offset + 8]
        end = offset + 8 + length
        if end + 4 > len(data):
            return fail(f"chunk {kind!r} runs past end of file")
        (stored_crc,) = struct.unpack(">I", data[end:end + 4])
        if zlib.crc32(data[offset + 4:end]) & 0xFFFFFFFF != stored_crc:
            return fail(f"chunk {kind!r} has a bad CRC")
        offset = end + 4
        if kind == b"IEND":
            seen_iend = True
            break
    if not seen_iend or offset != len(data):
        return fail("no IEND chunk at end of file")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.png", "wb") as handle:
        handle.write(data)
    print(f"wrote /output/entry.png ({width}x{height}, {len(data)} bytes)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
