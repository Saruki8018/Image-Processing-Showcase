"""Compare two images:  python -m showcase.demo a.jpg b.jpg"""
from __future__ import annotations

import sys

from PIL import Image

from .classify import _classify_near
from .hashing import _ahash_gray, _dhash_gray, _normalized_min_distance, _phash_gray


def compare(path_a: str, path_b: str):
    sizes, hashes = [], []
    for path in (path_a, path_b):
        with Image.open(path) as image:
            sizes.append(image.size)
            gray = image.convert("L")
            hashes.append([fn(gray) for fn in (_phash_gray, _dhash_gray, _ahash_gray)])
    distances = [_normalized_min_distance([a], [b]) for a, b in zip(*hashes)]
    return _classify_near(*distances, same_dimensions=sizes[0] == sizes[1])


if __name__ == "__main__":
    if len(sys.argv) != 3:
        sys.exit(__doc__)
    result = compare(sys.argv[1], sys.argv[2])
    print("different" if result is None else f"score={result[0]} confidence={result[1]} {result[2]}")
