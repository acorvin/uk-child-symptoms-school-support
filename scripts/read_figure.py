"""Read lines and labels from the vector plots in the article's supplement.

The supplement stores its model plots as EMF drawings, so each fitted curve can be
read from its coordinates. Run: python3 -I scripts/read_figure.py
"""
import csv
import struct
import zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
# Overall plots for the model the authors selected (linear and squared terms).
PLOTS = {"Emotional problems": "image5", "Hyperactivity": "image9", "Conduct problems": "image13"}
IDENTITY = (1, 0, 0, 1, 0, 0)


def mul(a, b):
    """Apply a, then b."""
    return (a[0] * b[0] + a[1] * b[2], a[0] * b[1] + a[1] * b[3],
            a[2] * b[0] + a[3] * b[2], a[2] * b[1] + a[3] * b[3],
            a[4] * b[0] + a[5] * b[2] + b[4], a[4] * b[1] + a[5] * b[3] + b[5])


def draw(blob):
    """Return (lines, texts) in device coordinates."""
    i, m, stack, lines, texts = 0, IDENTITY, [], [], []

    def at(x, y):
        return (m[0] * x + m[2] * y + m[4], m[1] * x + m[3] * y + m[5])

    while i + 8 <= len(blob):
        kind, size = struct.unpack_from("<II", blob, i)
        if size < 8:
            break
        r = blob[i:i + size]
        i += size
        if kind == 33:
            stack.append(m)
        elif kind == 34:
            m = stack.pop()
        elif kind == 35:
            m = struct.unpack_from("<6f", r, 8)
        elif kind == 36:
            x = struct.unpack_from("<6f", r, 8)
            mode = struct.unpack_from("<I", r, 32)[0]
            m = {1: IDENTITY, 2: mul(x, m), 3: mul(m, x), 4: x}[mode]
        elif kind in (86, 87):
            n = struct.unpack_from("<I", r, 24)[0]
            lines.append((kind, [at(*struct.unpack_from("<hh", r, 28 + 4 * k)) for k in range(n)]))
        elif kind == 84:
            x, y, n, off = struct.unpack_from("<iiII", r, 36)
            texts.append((r[off:off + 2 * n].decode("utf-16le"), at(x, y)))
    return lines, texts


def fitted(blob):
    """Yearly fitted percentages, 2009 to 2024, calibrated on the y-axis tick marks."""
    lines, texts = draw(blob)
    ticks = sorted({round(p[0][1], 1) for _, p in lines
                    if len(p) == 2 and abs(p[0][1] - p[1][1]) < 0.5
                    and 3 < abs(p[0][0] - p[1][0]) < 20 and min(p[0][0], p[1][0]) < 70})
    # Axis labels are rotated, so their characters arrive in order along one x position.
    labels, run = [], ""
    for t, (x, y) in texts:
        if round(x) != 41:
            continue
        if t == "." and run:
            labels.append(float(run))
            run = ""
        run += t
    labels.append(float(run))
    labels.sort()
    assert len(ticks) == len(labels)
    # Ticks are listed top to bottom; labels low to high.
    bottom, top = ticks[-1], ticks[0]
    scale = (labels[-1] - labels[0]) / (bottom - top)
    # Of the two 16-point lines, the smoother one is the fitted curve.
    curves = [[y for _, y in p] for _, p in lines if len(p) == 16]
    assert len(curves) == 2
    smooth = min(curves, key=lambda c: sum(abs(c[i - 1] - 2 * c[i] + c[i + 1]) for i in range(1, 15)))
    return {2009 + i: 100 * (labels[0] + (bottom - y) * scale) for i, y in enumerate(smooth)}


if __name__ == "__main__":
    z = zipfile.ZipFile(ROOT / "data/raw/article/supplement.docx")
    with open(ROOT / "data/symptoms_fitted_from_supplement.csv", "w", newline="") as f:
        out = csv.writer(f)
        out.writerow(["measure", "year", "percent"])
        for measure, name in PLOTS.items():
            series = fitted(z.read(f"word/media/{name}.emf"))
            out.writerows((measure, year, f"{v:.2f}") for year, v in series.items())
            print(measure, {y: round(series[y], 2) for y in (2009, 2015, 2017, 2024)})
