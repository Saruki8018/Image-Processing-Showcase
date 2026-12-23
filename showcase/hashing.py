# Excerpt from the private Image Processing project.
# Copyright (c) 2026 Saruki8018. All rights reserved.
"""Perceptual hashes (pHash, dHash, aHash) and the distance between them."""
from __future__ import annotations

from typing import Literal, Sequence

import numpy as np
from PIL import Image, ImageOps
from scipy import fft as scipy_fft

GeometricMode = Literal["off", "mirror", "dihedral"]

HASH_LAYOUT_DIGEST = "b6ad8c377dad020d04ed6bf056f2ad04ddfb32c3d436e38e6f3ebe186d963190"


def _bits_to_int(bits: np.ndarray) -> int:
    flat = np.asarray(bits, dtype=np.uint8).ravel(order="C")
    if flat.size == 0:
        return 0
    packed = np.packbits(flat, bitorder="big").tobytes()
    value = int.from_bytes(packed, byteorder="big", signed=False)
    remainder = int(flat.size % 8)
    return value >> (8 - remainder) if remainder else value


def _phash_gray(gray: Image.Image, hash_size: int = 16, highfreq_factor: int = 4) -> int:
    arr = np.asarray(
        gray.resize((hash_size * highfreq_factor, hash_size * highfreq_factor), Image.Resampling.LANCZOS),
        dtype=np.float32,
    )
    low = scipy_fft.dctn(arr, type=2, norm="ortho")[:hash_size, :hash_size].ravel()
    median = float(np.median(low))
    return _bits_to_int(low >= median)


def _dhash_gray(gray: Image.Image, hash_size: int = 16) -> int:
    arr = np.asarray(gray.resize((hash_size + 1, hash_size), Image.Resampling.LANCZOS), dtype=np.float32)
    return _bits_to_int(arr[:, 1:] >= arr[:, :-1])


def _ahash_gray(gray: Image.Image, hash_size: int = 16) -> int:
    arr = np.asarray(gray.resize((hash_size, hash_size), Image.Resampling.LANCZOS), dtype=np.float32)
    return _bits_to_int(arr >= float(arr.mean()))


def _transforms(image: Image.Image, mode: GeometricMode) -> list[Image.Image]:
    if mode == "off":
        return [image]
    variants = [image, ImageOps.mirror(image), ImageOps.flip(image)]
    if mode == "dihedral":
        r90 = image.transpose(Image.Transpose.ROTATE_90)
        r180 = image.transpose(Image.Transpose.ROTATE_180)
        r270 = image.transpose(Image.Transpose.ROTATE_270)
        variants.extend([r90, r180, r270, ImageOps.mirror(r90), ImageOps.mirror(r270)])
    return variants


def _hamming(a: int, b: int) -> int:
    return (a ^ b).bit_count()


def _normalized_min_distance(left: Sequence[int], right: Sequence[int], bits: int = 256) -> float:
    return min(_hamming(a, b) for a in left for b in right) / bits
