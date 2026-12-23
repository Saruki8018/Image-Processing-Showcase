# Excerpt from the private Image Processing project.
# Copyright (c) 2026 Saruki8018. All rights reserved.
"""Turn three hash distances into a confidence level, and pairs into groups."""
from __future__ import annotations


def _classify_near(phash: float, dhash: float, ahash: float, same_dimensions: bool) -> tuple[float, str, tuple[str, ...]] | None:
    # PHash is the retrieval signal. DHash/AHash are independent confirmations that
    # reduce false positives from smooth/low-information images.
    p_sim = max(0.0, 1.0 - phash / 0.30)
    d_sim = max(0.0, 1.0 - dhash / 0.34)
    a_sim = max(0.0, 1.0 - ahash / 0.28)
    score = 0.68 * p_sim + 0.22 * d_sim + 0.10 * a_sim
    if same_dimensions:
        score = min(1.0, score + 0.025)

    confirms = 0
    evidence: list[str] = [f"pHash distance={phash:.4f}"]
    if dhash <= 0.20:
        confirms += 1
        evidence.append(f"dHash confirms ({dhash:.4f})")
    if ahash <= 0.16:
        confirms += 1
        evidence.append(f"aHash confirms ({ahash:.4f})")
    if same_dimensions:
        evidence.append("same dimensions")

    # Very strong PHash can stand alone; weaker retrievals need a second signal.
    if phash <= 0.09:
        confidence = "high" if confirms else "medium"
    elif phash <= 0.14 and confirms >= 1:
        confidence = "high" if confirms == 2 else "medium"
    elif confirms >= 1 and score >= 0.60:
        confidence = "medium"
    elif confirms >= 2 and score >= 0.54:
        confidence = "review"
    elif confirms >= 1 and phash <= 0.20 and score >= 0.50:
        # Keep a deliberately weaker review-only band so Similar has useful
        # coverage without promoting these pairs to duplicate-grade confidence.
        confidence = "review"
    elif phash <= 0.12 and score >= 0.50:
        confidence = "review"
    else:
        return None
    return round(score, 6), confidence, tuple(evidence)


class _UnionFind:
    def __init__(self) -> None:
        self.parent: dict[str, str] = {}

    def find(self, item: str) -> str:
        self.parent.setdefault(item, item)
        if self.parent[item] != item:
            self.parent[item] = self.find(self.parent[item])
        return self.parent[item]

    def union(self, left: str, right: str) -> None:
        a, b = self.find(left), self.find(right)
        if a != b:
            if a < b:
                self.parent[b] = a
            else:
                self.parent[a] = b
