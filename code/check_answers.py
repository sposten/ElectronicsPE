#!/usr/bin/env python3
"""Recompute every numeric answer in Appendix D of the Electronics guide.

Run:  python3 code/check_answers.py   (standard library only)
"""
import math


def par(*r):
    return 1 / sum(1 / x for x in r)


def p(label, value):
    print(f"{label}: {value}")


# §3
p("§3a coulombs", 2 * 30 * 60)
p("§3b mAh", 2000 * 0.5)
# §4
i = 9 / 470
p("§4 I mA", round(i * 1e3, 2)); p("§4 P mW", round(9 * i * 1e3, 1)); p("§4d W", 5 * 2.4)
# §7
p("§7 red LED mA", round((5 - 2.0) / 330 * 1e3, 2))
# §8
vo = 12 * 3.3 / 13.3
vl = 12 * par(3.3, 10) / (10 + par(3.3, 10))
p("§8 unloaded", round(vo, 3)); p("§8 loaded", round(vl, 3)); p("§8 drop %", round((vo - vl) / vo * 100, 1))
# §9
rth = par(10, 3.3)
p("§9 Rth k", round(rth, 3)); p("§9 loaded via Thevenin", round(vo * 10 / (rth + 10), 3))
# 9 - Vx: (9-V)/1 + (0-V)/3 = V/2 -> 9 = V(1 + 1/3 + 1/2)
p("§9c Vx", round(9 / (1 + 1 / 3 + 1 / 2), 3))
# §11
p("§11d P W", 5**2 / 100)
# §13
tau = 47e3 * 22e-6
p("§13 tau", round(tau, 3)); p("§13 5tau", round(5 * tau, 2)); p("§13c J", round(0.5 * 470e-6 * 12**2, 4))
# §14
p("§14a uJ", 0.5 * 10e-3 * 0.2**2 * 1e6); p("§14b V", 10e-3 * 0.2 / 5e-6)
# §15
p("§15a R", (9 - 3.3) / 0.005)
# §16
p("§16a exact", (5 - 3.1) / 0.010); p("§16a with 220 mA", round((5 - 3.1) / 220 * 1e3, 2))
r = (9 - 4.0) / 0.015
p("§16b exact R", round(r, 1)); p("§16b 330 mA", round(5 / 330 * 1e3, 2)); p("§16b P mW", round(5 * 5 / 330 * 1e3, 1))
# §17
p("§17 Rb exact", (3.3 - 0.7) / 0.010); p("§17 with 240 mA", round(2.6 / 240 * 1e3, 2))
# §18
p("§18a W", 3**2 * 0.035); p("§18b V", 0.040 * 5.3); p("§18b mW", round(0.04**2 * 5.3 * 1e3, 2))
# §19
for rf, rg in ((39, 10), (47, 12), (33, 8.2)):
    p(f"§19 gain {rf}/{rg}", round(1 + rf / rg, 3))
# §20
p("§20a mA", 12 / 400 * 1e3); p("§20a W", 12**2 / 400)
p("§20b exact", (5 - 1.2) / 0.010); p("§20b 390 mA", round(3.8 / 390 * 1e3, 2))
# §21
p("§21a ms", 1 / 2000 * 1e3); p("§21b rms", round(1.65 / math.sqrt(2), 3))
p("§21c avg", 12 * 0.25); p("§21c rms", round(12 * math.sqrt(0.25), 2))
# §22
p("§22 Wh", 7.4 * 3); p("§22 h", 3000 / 500); p("§22 0.5C mA", 1500)
# §23
p("§23 lin W", (9 - 3.3) * 0.05); p("§23 eff", round(3.3 / 9, 3))
p("§23 buck mA", round(3.3 * 0.05 / 0.85 / 9 * 1e3, 1)); p("§23 dT", (9 - 3.3) * 0.05 * 60)
# §24
p("§24a W", 60); p("§24b A", 65 / 20)
# §25
p("§25a fc", round(1 / (2 * math.pi * 4.7e3 * 10e-9), 0))
c = 1 / (2 * math.pi * 1e3 * 10e3)
p("§25b C exact nF", round(c * 1e9, 2)); p("§25b fc with 15nF", round(1 / (2 * math.pi * 10e3 * 15e-9), 0))
p("§25c fraction", round(1061 / 10000, 3))
# §26
p("§26a V", 3.3); p("§26b Hz", 1 / (2.5 * 0.2e-3)); p("§26c V", 5)
# §27
f = 1.44 / ((1e3 + 2 * 4.7e3) * 100e-9)
p("§27a f", round(f, 0)); p("§27a duty %", round((1 + 4.7) / (1 + 2 * 4.7) * 100, 1))
p("§27b C uF", round(5 / (1.1 * 470e3) * 1e6, 2)); p("§27b t with 10uF", round(1.1 * 470e3 * 10e-6, 2))
# §32
p("§32a C", round(1000 / 3500, 2)); p("§32b days", round(2000 / 0.3 / 24, 0))
# §33
vlo470 = 5 * par(100, 470) / (100 + par(100, 470))
vhi470 = (5 / 100 + 5 / (470 + 47)) / (1 / 100 + 1 / 100 + 1 / (470 + 47))
p("§33a lower", round(vlo470, 3)); p("§33a upper", round(vhi470, 3)); p("§33a window mV", round((vhi470 - vlo470) * 1e3))
p("§33b VA", round(5 * 29.7 / (10 + 29.7), 3))
# §34
c = 1 / (5e3 * 0.693 * 101e3)
p("§34a C nF", round(c * 1e9, 2)); p("§34a f with 2.2nF", round(1 / (0.693 * 101e3 * 2.2e-9)))
p("§34b extra mA", round(5 * (3e-3 - 0.18e-3) / (0.85 * 3.7) * 1e3, 2))
# §35
day = 8 * 20.1 + 16 * 1.9
p("§35a mAh/day", round(day, 1)); p("§35a days", round(2000 / day, 1))
rail = 0.040 * 0.6 + 0.00061
cell = 5 * rail / (0.85 * 3.7)
p("§35b rail mA", round(rail * 1e3, 1)); p("§35b cell mA", round(cell * 1e3, 1)); p("§35b h", round(2 / cell, 0))
