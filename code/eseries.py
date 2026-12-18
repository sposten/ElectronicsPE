#!/usr/bin/env python3
"""E-series resistor picker for "The Pro Enough Guide to Electronics Fundamentals".

Usage:
  python3 code/eseries.py 133            # nearest E12/E24 values to 133 ohms
  python3 code/eseries.py 133 --series E96
  python3 code/eseries.py --led 5.0 3.0 0.015   # supply, LED Vf, target current

Standard library only (Python 3.9+).
"""
import argparse
import math

# IEC 60063 preferred numbers (one decade). E96 is generated from the formula,
# which matches the published table for every value.
E12 = [1.0, 1.2, 1.5, 1.8, 2.2, 2.7, 3.3, 3.9, 4.7, 5.6, 6.8, 8.2]
E24 = [1.0, 1.1, 1.2, 1.3, 1.5, 1.6, 1.8, 2.0, 2.2, 2.4, 2.7, 3.0,
       3.3, 3.6, 3.9, 4.3, 4.7, 5.1, 5.6, 6.2, 6.8, 7.5, 8.2, 9.1]
E96 = [round(10 ** (i / 96), 2) for i in range(96)]
SERIES = {"E12": E12, "E24": E24, "E96": E96}


def neighbors(value, series="E24"):
    """Return the standard values just below and just above `value`."""
    decade = 10 ** math.floor(math.log10(value))
    table = [m * decade for m in SERIES[series]] + [10 * decade]
    below = max(v for v in table if v <= value * (1 + 1e-9))
    above = min(v for v in table if v >= value * (1 - 1e-9))
    return below, above


def pretty(ohms):
    for unit, scale in (("M", 1e6), ("k", 1e3)):
        if ohms >= scale:
            return f"{ohms / scale:g}{unit}"
    return f"{ohms:g}"


def main():
    p = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    p.add_argument("ohms", nargs="?", type=float, help="target resistance")
    p.add_argument("--series", default="E24", choices=SERIES)
    p.add_argument("--led", nargs=3, type=float, metavar=("VS", "VF", "I"),
                   help="size an LED resistor: supply volts, LED Vf, current in amps")
    a = p.parse_args()
    if a.led:
        vs, vf, i = a.led
        if vs <= vf:
            p.error("supply voltage VS must be greater than LED forward voltage VF")
        if i <= 0:
            p.error("target LED current I must be positive")
        target = (vs - vf) / i
        print(f"Exact resistor: ({vs:g} - {vf:g}) / {i:g} = {target:.1f} ohm")
        _, up = neighbors(target, a.series)
        i_real = (vs - vf) / up
        print(f"Next {a.series} value up: {pretty(up)} -> {i_real*1000:.1f} mA, "
              f"resistor dissipates {(vs - vf) * i_real * 1000:.1f} mW")
        return
    if a.ohms is None:
        p.error("give a resistance or --led")
    if a.ohms <= 0:
        p.error("target resistance must be positive")
    lo, hi = neighbors(a.ohms, a.series)
    for v in (lo, hi):
        err = (v - a.ohms) / a.ohms * 100
        print(f"{a.series} {pretty(v):>6} ohm  ({err:+.1f}% from target)")


if __name__ == "__main__":
    main()
