#!/usr/bin/env python3
"""Plot a histogram of numbers in the terminal. Stdlib only."""
import sys

def histogram(values, bins=8, height=10):
    """Bin values and draw a vertical ASCII histogram."""
    if not values:
        return "No values given."
    lo, hi = min(values), max(values)
    if lo == hi:
        return f"All {len(values)} values are {lo:g} — nothing to spread into bins."
    width = (hi - lo) / bins
    counts = [0] * bins
    for v in values:
        idx = min(int((v - lo) / width), bins - 1)
        counts[idx] += 1
    peak = max(counts)
    lines = []
    for row in range(height, 0, -1):
        threshold = peak * row / height
        lines.append("  " + " ".join("##" if c >= threshold else "  " for c in counts))
    lines.append("  " + "--" * bins)
    labels = []
    for i in range(bins):
        labels.append(f"{lo + width * i:>4.0f}")
    lines.append("  " + " ".join(f"{lo + width * i:>4.0f}"[:4] for i in range(bins)))
    lines.append(f"\nn={len(values)}  min={lo:g}  max={hi:g}  bins={bins}")
    return "\n".join(lines)

DEMO = [12, 15, 18, 21, 22, 24, 25, 27, 29, 31, 33, 35, 38, 42, 47, 55, 61, 70]

def main():
    if "--demo" in sys.argv:
        print("Terminal Histogram — Score Distribution")
        print(histogram(DEMO))
        return
    print("Terminal Histogram Plotter")
    raw = input("Enter numbers separated by spaces or commas: ").strip()
    try:
        values = [float(x) for x in raw.replace(",", " ").split()]
    except ValueError:
        print("Error: please enter numbers only."); return
    bins_raw = input("Number of bins [8]: ").strip()
    bins = int(bins_raw) if bins_raw else 8
    print(histogram(values, bins=bins))

if __name__ == "__main__":
    main()
