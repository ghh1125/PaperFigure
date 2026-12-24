"""Fit latent semantic analysis on the aligned English/Chinese visual descriptions."""

import base64
import json
import sys
from pathlib import Path

import numpy as np

sys.path.insert(
    0, str(Path(__file__).resolve().parents[1] / "skills/paper-figure/scripts")
)
from features import ASSETS, features


def encode(vector):
    return base64.b64encode(np.rint(vector * 127).clip(-127, 127).astype("i1")).decode(
        "ascii"
    )


def main():
    rows = json.loads((ASSETS / "visual-index.json").read_text(encoding="utf-8"))
    docs = [features(x) for x in rows]
    words = sorted(set().union(*docs))
    mat = np.array([[d.get(w, 0) for w in words] for d in docs])
    mat *= 1 + np.log((1 + len(rows)) / (1 + np.count_nonzero(mat, axis=0)))
    mat /= np.linalg.norm(mat, axis=1, keepdims=True)
    values, u = np.linalg.eigh(np.einsum("ik,jk->ij", mat, mat))
    u = u[:, -96:]
    u *= np.sign(u[np.argmax(np.abs(u), axis=0), np.arange(u.shape[1])])
    docs = u * np.sqrt(values[-96:])
    terms = np.einsum("ik,ij->kj", mat, u)
    assert np.isfinite(terms).all() and np.isfinite(docs).all()

    def vectors(names, vals):
        return {
            k: encode(x / max(1e-9, np.linalg.norm(x))) for k, x in zip(names, vals)
        }

    data = dict(
        terms=vectors(words, terms), figures=vectors([r["id"] for r in rows], docs)
    )
    (ASSETS / "lsa.json").write_text(
        json.dumps(data, ensure_ascii=False, separators=(",", ":")) + "\n",
        encoding="utf-8",
    )
    print("Vectors", len(data["terms"]), len(data["figures"]))


if __name__ == "__main__":
    main()
