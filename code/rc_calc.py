#!/usr/bin/env python3
"""RC time-constant and filter calculator ("Pro Enough" Electronics guide).

Usage:
  python3 code/rc_calc.py 10k 100n          # tau, charge table, cutoff frequency
  python3 code/rc_calc.py 10k 100n --f 1k   # also the attenuation at 1 kHz

Values accept SI suffixes: p n u m k M (e.g. 4.7k, 100n, 10u).
Standard library only.
"""
import argparse
import math

SUFFIX = {"p": 1e-12, "n": 1e-9, "u": 1e-6, "m": 1e-3, "k": 1e3, "M": 1e6}


def parse(text):
    text = text.strip()
    if text and text[-1] in SUFFIX:
        return float(text[:-1]) * SUFFIX[text[-1]]
    return float(text)


def eng(x, unit):
    for p, s in (("M", 1e6), ("k", 1e3), ("", 1), ("m", 1e-3), ("u", 1e-6), ("n", 1e-9), ("p", 1e-12)):
        if abs(x) >= s:
            return f"{x / s:.3g} {p}{unit}"
    return f"{x:.3g} {unit}"


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("r")
    ap.add_argument("c")
    ap.add_argument("--f", help="signal frequency to evaluate, e.g. 1k")
    a = ap.parse_args()
    r, c = parse(a.r), parse(a.c)
    tau = r * c
    fc = 1 / (2 * math.pi * r * c)
    print(f"R = {eng(r, 'ohm')}, C = {eng(c, 'F')}")
    print(f"tau = RC = {eng(tau, 's')}")
    print("Charging toward the supply:")
    for n in range(1, 6):
        print(f"  after {n} tau ({eng(n * tau, 's')}): {100 * (1 - math.exp(-n)):.1f}%")
    print(f"Low-pass / high-pass cutoff fc = 1/(2*pi*R*C) = {eng(fc, 'Hz')}")
    if a.f:
        f = parse(a.f)
        mag = 1 / math.sqrt(1 + (f / fc) ** 2)
        print(f"At {eng(f, 'Hz')}: low-pass passes {mag:.3f} of the input "
              f"({20 * math.log10(mag):.1f} dB)")


if __name__ == "__main__":
    main()
