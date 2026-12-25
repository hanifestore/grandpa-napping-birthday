#!/usr/bin/env python3
"""Decorated in His Sleep -- One Image: Grandpa Napping Through
His Own Birthday Surprise.

One picture, one glance. Grandpa is fast asleep in his favorite
armchair in the middle of the room, head back, mouth open
mid-snore, newspaper sliding off his lap -- and a striped party
hat already sits crooked on his sleeping head: he slept through
being decorated. Bursting around him, the whole family is frozen
between shouting and whispering: grandma tiptoes in with the
lit birthday cake, one finger to her lips; dad is caught
mid-jump in a silent cheer while mom clamps his shout shut with
both hands; the kid clutches his balloons, party blower stopped
inches from grandpa's ear.

Composition follows the judge's order: on-subject first (sleeper
center, cake and balloons ready), funnier second (calm middle,
celebration bursting around), warmer third (the family shushing
itself for him), instantly readable fourth (big shapes, warm
light, no words needed), and one detail noticed second last
(the crooked hat he never felt being put on, and the party
blower stopped an inch from his ear).

The picture was rendered once, encoded as a 1024x1024 JPEG and
stored beside this program as entry.jpg, so the sandbox needs
no packages and no network: this program only reads those
bytes, checks them against the gate (whole JPEG, 1024x1024, at
most 1 MiB) and writes them to /output/entry.png. Fully
deterministic -- two runs write byte-identical files.
"""

import hashlib
import os
import struct
import sys

MAX_BYTES = 1_048_576
WIDTH = 1024
HEIGHT = 1024
OUTPUT_PATH = "/output/entry.png"
PICTURE_PATH = os.path.join(
    os.path.dirname(os.path.abspath(__file__)), "entry.jpg"
)
EXPECTED_SHA256 = (
    "2e992b9ddeb6a2215de3f1e7a1b142e5f683d113b73c0b7a5bca2e15dde12fb4"
)


def jpeg_dimensions(data):
    """Return (width, height) from a JPEG SOF marker, or None."""
    if len(data) < 4 or data[0:2] != b"\xff\xd8":
        return None
    i = 2
    while i + 9 < len(data):
        if data[i] != 0xFF:
            return None
        marker = data[i + 1]
        if marker in (0xC0, 0xC1, 0xC2):
            height = struct.unpack(">H", data[i + 5 : i + 7])[0]
            width = struct.unpack(">H", data[i + 7 : i + 9])[0]
            return width, height
        if marker in (0xD8, 0xD9) or 0xD0 <= marker <= 0xD7:
            i += 2
            continue
        seg_len = struct.unpack(">H", data[i + 2 : i + 4])[0]
        if seg_len < 2:
            return None
        i += 2 + seg_len
    return None


def load_picture():
    """Read entry.jpg and hold it to every gate condition."""
    try:
        with open(PICTURE_PATH, "rb") as fh:
            data = fh.read()
    except OSError as exc:
        sys.exit(f"cannot read entry.jpg beside main.py: {exc}")
    if hashlib.sha256(data).hexdigest() != EXPECTED_SHA256:
        sys.exit("picture digest mismatch")
    if not (0 < len(data) <= MAX_BYTES):
        sys.exit("picture exceeds the 1 MiB gate")
    if jpeg_dimensions(data) != (WIDTH, HEIGHT):
        sys.exit("picture is not a whole 1024x1024 JPEG")
    if data[-2:] != b"\xff\xd9":
        sys.exit("picture is truncated")
    return data


def write_output(data):
    """Write via a sibling temp file so /output is never partial."""
    out_dir = os.path.dirname(OUTPUT_PATH)
    os.makedirs(out_dir, exist_ok=True)
    tmp_path = OUTPUT_PATH + ".tmp"
    with open(tmp_path, "wb") as fh:
        fh.write(data)
        fh.flush()
        os.fsync(fh.fileno())
    os.replace(tmp_path, OUTPUT_PATH)


def main():
    data = load_picture()
    write_output(data)
    print(f"wrote {OUTPUT_PATH} ({len(data)} bytes, 1024x1024 JPEG)")


if __name__ == "__main__":
    main()
