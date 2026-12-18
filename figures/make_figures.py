#!/usr/bin/env python3
"""Rebuild every SVG figure in "The Pro Enough Guide to Electronics Fundamentals".

Schematics are drawn with schemdraw; plots and sketches with matplotlib.
Run from the repo root:
  uv run --no-project --with schemdraw --with matplotlib --with numpy \
      python figures/make_figures.py
"""
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
import schemdraw
import schemdraw.elements as elm

HERE = Path(__file__).resolve().parent
BLUE, RED, GREEN, INK, GREY = "#2563eb", "#dc2626", "#16a34a", "#0f172a", "#94a3b8"
plt.rcParams.update({
    "svg.fonttype": "none", "font.size": 11, "axes.labelsize": 11,
    "axes.edgecolor": INK, "axes.labelcolor": INK, "xtick.color": INK, "ytick.color": INK,
    "axes.spines.top": False, "axes.spines.right": False, "figure.facecolor": "white",
    "legend.frameon": False, "lines.linewidth": 2,
})
schemdraw.use("svg")
OHM = "Ω"
MU = "µ"


def save(fig, name):
    fig.tight_layout()
    fig.savefig(HERE / f"{name}.svg", format="svg")
    plt.close(fig)
    print("wrote", name)


def drawing():
    d = schemdraw.Drawing(show=False)
    d.config(fontsize=13, color=INK, lw=1.6)
    return d


def finish(d, name):
    d.save(str(HERE / f"{name}.svg"))
    print("wrote", name)


# 1. LED with a current-limiting resistor ---------------------------------------
def fig_led():
    d = drawing()
    b = d.add(elm.Battery().up().label("5 V", loc="top").reverse())
    d.add(elm.Line().right(1))
    d.add(elm.Resistor().right().label(f"R = 150 {OHM}  (2.0 V across it)"))
    d.add(elm.Line().right(1))
    d.add(elm.LED().down().label("LED\nVf = 3.0 V", loc="bottom"))
    d.add(elm.Line().tox(b.start))
    d.add(elm.Label().at((2.7, 0.6)).label("I = 2.0 V / 150 " + OHM + " = 13 mA"))
    finish(d, "fig01_led_resistor")


# 2. Series and parallel -----------------------------------------------------------
def fig_series_parallel():
    d = drawing()
    s = d.add(elm.SourceV().up().label("9 V"))
    d.add(elm.Resistor().right().label(f"1 k{OHM}"))
    d.add(elm.Resistor().down().label(f"2 k{OHM}", loc="bottom"))
    d.add(elm.Line().tox(s.start))
    d.add(elm.Label().at((1.5, -1.0)).label(f"Series: 3 k{OHM}, I = 3 mA everywhere"))
    p = d.add(elm.SourceV().up().at((7.5, 0)).label("9 V"))
    d.add(elm.Line().right(2))
    top = d.add(elm.Dot())
    d.add(elm.Resistor().down().label(f"1 k{OHM}"))
    bot = d.add(elm.Dot())
    d.add(elm.Line().tox(p.start))
    d.add(elm.Line().right(2.5).at(top.center))
    d.add(elm.Resistor().down().label(f"2 k{OHM}", loc="bottom"))
    d.add(elm.Line().tox(bot.center))
    d.add(elm.Label().at((9.5, -1.0)).label(f"Parallel: 667 {OHM}, 9 V across each"))
    finish(d, "fig02_series_parallel")


# 3. Voltage divider ---------------------------------------------------------------
def fig_divider():
    d = drawing()
    d.add(elm.Vdd().label("Vin = 9 V"))
    d.add(elm.Resistor().down().label(f"R1 = 10 k{OHM}"))
    tap = d.add(elm.Dot())
    d.add(elm.Resistor().down().label(f"R2 = 4.7 k{OHM}"))
    d.add(elm.Ground())
    d.add(elm.Line().right(2.5).at(tap.center))
    d.add(elm.Dot(open=True).label("Vout = 9 x 4.7/(10+4.7) = 2.88 V", loc="right"))
    finish(d, "fig03_divider")


# 4. Breadboard internal connections ------------------------------------------------
def fig_breadboard():
    fig, ax = plt.subplots(figsize=(6.5, 3.6))
    cols = 30
    ax.add_patch(plt.Rectangle((-1, -0.8), cols + 1, 17.6, fc="#f8fafc", ec=INK, lw=1))
    # power rails top and bottom
    for y0, lab in ((15.5, "top"), (0.5, "bottom")):
        for k, (dy, col, sign) in enumerate(((0.5, RED, "+"), (-0.5, BLUE, "−"))):
            y = y0 + dy
            ax.plot([0, cols - 1], [y, y], color=col, lw=4, alpha=0.25, solid_capstyle="round")
            ax.scatter(np.arange(cols), np.full(cols, y), s=8, color=INK, zorder=3)
            ax.text(-0.6, y, sign, color=col, ha="right", va="center", fontsize=12, weight="bold")
    # terminal strips: rows a-e and f-j
    rows_top = np.arange(9.0, 14.0)
    rows_bot = np.arange(2.5, 7.5)
    for x in range(cols):
        for rows in (rows_top, rows_bot):
            ax.scatter(np.full(5, x), rows, s=8, color=INK, zorder=3)
    for x in (4, 5, 6):
        ax.plot([x, x], [rows_top[0], rows_top[-1]], color=GREEN, lw=5, alpha=0.35)
        ax.plot([x, x], [rows_bot[0], rows_bot[-1]], color=GREEN, lw=5, alpha=0.35)
    ax.add_patch(plt.Rectangle((-0.5, 7.6), cols, 1.2, fc="#e2e8f0", ec="none"))
    ax.text(cols / 2, 8.2, "center channel (no connection across it): DIP chips straddle it",
            ha="center", va="center", fontsize=9.5)
    ax.annotate("each column of 5 holes\nis one connected strip", xy=(6, 11), xytext=(10, 11.2),
                fontsize=9.5, va="center", bbox=dict(fc="white", ec=GREY, pad=2), arrowprops=dict(arrowstyle="->", color=GREEN))
    ax.annotate("rails run the long way;\non some boards they split\nhalfway, so check",
                xy=(22, 16), xytext=(19.5, 11.5), fontsize=9.5, va="center",
                bbox=dict(fc="white", ec=GREY, pad=2),
                arrowprops=dict(arrowstyle="->", color=RED))
    ax.set_xlim(-2, cols + 0.5)
    ax.set_ylim(-1, 17.2)
    ax.axis("off")
    save(fig, "fig04_breadboard")


# 5. RC charge and discharge --------------------------------------------------------
def fig_rc():
    t = np.linspace(0, 5, 400)
    fig, ax = plt.subplots(figsize=(6.5, 3.4))
    ax.plot(t, 1 - np.exp(-t), color=BLUE, label="charging: $1 - e^{-t/RC}$")
    ax.plot(t, np.exp(-t), color=RED, label="discharging: $e^{-t/RC}$")
    for n in range(1, 6):
        ax.axvline(n, color=GREY, lw=0.8, ls=":")
    ax.plot([1], [0.632], "o", color=BLUE)
    ax.annotate("63.2% after one $\\tau$", (1, 0.632), (1.4, 0.5), fontsize=10,
                arrowprops=dict(arrowstyle="->", color=BLUE))
    ax.plot([1], [0.368], "o", color=RED)
    ax.annotate("99.3% charged after 5$\\tau$", (5, 0.993), (2.9, 0.82), fontsize=10,
                arrowprops=dict(arrowstyle="->", color=BLUE))
    ax.set_xlabel("time, in time constants $\\tau = RC$")
    ax.set_ylabel("fraction of supply voltage")
    ax.set_xlim(0, 5); ax.set_ylim(0, 1.05)
    ax.legend(loc="center right")
    save(fig, "fig05_rc_curve")


# 6. Transistor switches -------------------------------------------------------------
def fig_switches():
    d = drawing()
    # BJT driving an LED
    d.add(elm.Vdd().label("+5 V"))
    d.add(elm.Resistor().down().label(f"330 {OHM}"))
    d.add(elm.LED().down())
    q = d.add(elm.BjtNpn(circle=True).theta(0).anchor("collector").label("NPN\n2N2222", loc="right"))
    d.add(elm.Ground().at(q.emitter))
    d.add(elm.Resistor().left().at(q.base).label(f"4.7 k{OHM}"))
    d.add(elm.Dot(open=True).label("logic\n0 / 5 V", loc="left"))
    # MOSFET driving a motor with a flyback diode
    x0 = 8.0
    d.add(elm.Vdd().at((x0, 0)).label("+12 V"))
    d.add(elm.Line().down(0.5).at((x0, 0)))
    top = d.add(elm.Dot())
    m = d.add(elm.Motor().down().label("motor", loc="bottom"))
    bot = d.add(elm.Dot())
    d.add(elm.Line().right(1.8).at(top.center))
    d.add(elm.Diode().down().reverse().label("flyback\n1N4007", loc="bottom"))
    d.add(elm.Line().tox(bot.center))
    d.add(elm.Line().down(0.5).at(bot.center))
    f = d.add(elm.NFet().theta(0).reverse().anchor("drain").label("logic-level\nN-MOSFET", loc="right"))
    d.add(elm.Ground().at(f.source))
    d.add(elm.Resistor().left().at(f.gate).label(f"100 {OHM}"))
    g = d.add(elm.Dot())
    d.add(elm.Line().left(0.8))
    d.add(elm.Dot(open=True).label("logic", loc="left"))
    d.add(elm.Resistor().down().at(g.center).label(f"100 k{OHM}", loc="bottom"))
    d.add(elm.Ground())
    finish(d, "fig06_transistor_switches")


# 7. Op-amp circuits -----------------------------------------------------------------
def fig_opamps():
    d = drawing()
    # Comparator
    o = d.add(elm.Opamp(leads=True))
    d.add(elm.Line().left(0.6).at(o.in1))
    d.add(elm.Dot(open=True).label("Vref", loc="left"))
    d.add(elm.Line().left(0.6).at(o.in2))
    d.add(elm.Dot(open=True).label("Vin", loc="left"))
    d.add(elm.Line().right(0.6).at(o.out))
    d.add(elm.Dot(open=True).label("high if\nVin > Vref", loc="right"))
    d.add(elm.Label().at((1.5, -2.6)).label("comparator"))
    # Buffer
    b = d.add(elm.Opamp(leads=True).at((7.5, 0)).anchor("in2"))
    d.add(elm.Line().left(0.6).at(b.in2))
    d.add(elm.Dot(open=True).label("Vin", loc="left"))
    d.add(elm.Line().right(0.6).at(b.out))
    ob = d.add(elm.Dot())
    d.add(elm.Line().up(1.4))
    d.add(elm.Line().tox(b.in1).to((b.in1.x - 0.4, ob.center.y + 1.4)))
    d.add(elm.Line().toy(b.in1))
    d.add(elm.Line().tox(b.in1))
    d.add(elm.Line().right(0.6).at(ob.center))
    d.add(elm.Dot(open=True).label("Vout = Vin", loc="bottom"))
    d.add(elm.Label().at((9.5, -2.6)).label("buffer (follower)"))
    # Non-inverting amplifier
    n = d.add(elm.Opamp(leads=True).at((16, 0)).anchor("in2"))
    d.add(elm.Line().left(0.6).at(n.in2))
    d.add(elm.Dot(open=True).label("Vin", loc="left"))
    d.add(elm.Line().right(0.6).at(n.out))
    on = d.add(elm.Dot())
    d.add(elm.Line().up(1.6))
    d.add(elm.Resistor().left().tox(n.in1.x - 2.6).label("Rf"))
    fb = d.add(elm.Line().toy(n.in1))
    d.add(elm.Line().tox(n.in1))
    d.add(elm.Resistor().down().at((n.in1.x - 2.6, n.in1.y)).label("Rg", loc="top"))
    d.add(elm.Ground())
    d.add(elm.Line().right(0.6).at(on.center))
    d.add(elm.Dot(open=True).label("Vout", loc="right"))
    d.add(elm.Label().at((18.5, -3.4)).label("gain = 1 + Rf/Rg"))
    finish(d, "fig07_opamps")


# 8. Sine wave: peak, peak-to-peak, RMS ---------------------------------------------
def fig_sine():
    t = np.linspace(0, 2, 800)
    v = 10 * np.sin(2 * np.pi * t)
    fig, ax = plt.subplots(figsize=(6.5, 3.3))
    ax.plot(t, v, color=BLUE)
    ax.axhline(0, color=INK, lw=0.8)
    ax.axhline(10 / np.sqrt(2), color=GREEN, lw=1.2, ls="--")
    ax.text(2.03, 9.6, "RMS =\n7.07 V", color=GREEN, va="center", fontsize=10)
    ax.annotate("", (0.25, 0), (0.25, 10), arrowprops=dict(arrowstyle="<->", color=RED))
    ax.text(0.27, 2.2, "peak\n10 V", color=RED, va="center", fontsize=9.5)
    ax.annotate("", (1.25, -10), (1.75, 10), arrowprops=dict(arrowstyle="-", color="white"))
    ax.annotate("", (1.62, -10), (1.62, 10), arrowprops=dict(arrowstyle="<->", color=INK))
    ax.text(1.65, -3, "peak-to-peak\n20 V", fontsize=10)
    ax.annotate("", (0, -12.5), (1, -12.5), arrowprops=dict(arrowstyle="<->", color=INK))
    ax.text(0.5, -14.5, "period T = 1/f", ha="center", fontsize=10)
    ax.set_xlabel("time (periods)")
    ax.set_ylabel("volts")
    ax.set_xlim(0, 2.45); ax.set_ylim(-16, 12)
    save(fig, "fig08_sine_rms")


# 9. RC low-pass frequency response ------------------------------------------------
def fig_bode():
    f = np.logspace(0, 5, 400)
    fc = 159.0
    mag = 1 / np.sqrt(1 + (f / fc) ** 2)
    fig, ax = plt.subplots(figsize=(6.5, 3.4))
    ax.semilogx(f, 20 * np.log10(mag), color=BLUE, label="low-pass (R = 10 k, C = 100 nF)")
    ax.semilogx(f, 20 * np.log10((f / fc) / np.sqrt(1 + (f / fc) ** 2)), color=RED,
                label="high-pass (same R and C)")
    ax.axvline(fc, color=GREY, ls=":")
    ax.axhline(-3, color=GREY, ls=":")
    ax.text(fc * 1.15, -45, "fc = 159 Hz", fontsize=10)
    ax.text(1.2, -1.5, "-3 dB", fontsize=9.5, va="top", color=GREY)
    ax.text(3000, -20, "falls 20 dB\nper decade", fontsize=10, color=BLUE)
    ax.set_xlabel("frequency (Hz)")
    ax.set_ylabel("gain (dB)")
    ax.set_ylim(-50, 5)
    ax.legend(loc="lower left", fontsize=9.5)
    save(fig, "fig09_rc_filter_bode")


# 10. Classic 555 astable --------------------------------------------------------
def fig_555():
    d = drawing()
    t = d.add(elm.Ic555())
    bot = d.add(elm.Ground().at(t.GND))
    d.add(elm.Dot())
    d.add(elm.Resistor().endpoints(t.DIS, t.THR).label("RB", loc="bottom").idot())
    d.add(elm.Resistor().up().at(t.DIS).label("RA", loc="bottom").label("+V", loc="right"))
    d.add(elm.Line().endpoints(t.THR, t.TRG))
    d.add(elm.Capacitor().at(t.TRG).toy(bot.start).label("C", loc="bottom").dot())
    d.add(elm.Line().tox(bot.start))
    d.add(elm.Capacitor().at(t.CTL).toy(bot.start).label("10 nF", loc="bottom").dot())
    d.add(elm.Dot().at(t.DIS))
    d.add(elm.Dot().at(t.THR))
    d.add(elm.Dot().at(t.TRG))
    d.add(elm.Line().endpoints(t.RST, t.Vcc))
    d.add(elm.Dot().at(t.Vcc))
    d.add(elm.Line().up(0.75).at(t.Vcc).label("+V", loc="right"))
    d.add(elm.Resistor().right().at(t.OUT).label(f"330 {OHM}"))
    d.add(elm.LED().down().toy(bot.start))
    d.add(elm.Line().tox(bot.start))
    finish(d, "fig10_555_astable")


# 11. Oscilloscope screen ----------------------------------------------------------
def fig_scope():
    fig, ax = plt.subplots(figsize=(6.5, 3.8))
    ax.set_facecolor("#0b1220")
    for x in range(11):
        ax.axvline(x, color="#334155", lw=0.6)
    for y in range(-4, 5):
        ax.axhline(y, color="#334155", lw=0.6)
    ax.axhline(0, color="#64748b", lw=0.9); ax.axvline(5, color="#64748b", lw=0.9)
    # a 1 kHz square-ish PWM at 1 V/div, 0.2 ms/div, 30% duty, 5 V high
    t = np.linspace(0, 10, 4000)
    period = 5.0  # divisions = 1 ms at 0.2 ms/div
    duty = 0.3
    v = np.where(((t - 0.5) % period) < duty * period, 5.0, 0.0) / 1.0 - 2.5
    ax.plot(t, v, color="#facc15", lw=1.6)
    ax.annotate("", (0.5, 3.1), (5.5, 3.1), arrowprops=dict(arrowstyle="<->", color="white"))
    ax.text(3.0, 3.35, "period: 5 div x 0.2 ms = 1 ms (1 kHz)", color="white", ha="center", fontsize=9.5)
    ax.annotate("", (8.2, -2.5), (8.2, 2.5), arrowprops=dict(arrowstyle="<->", color="white"))
    ax.text(8.35, 0.3, "5 div x 1 V\n= 5 V", color="white", fontsize=9.5)
    ax.annotate("trigger level", (0, 0), (0.2, -3.6), color="#f472b6", fontsize=9.5)
    ax.plot([0, 0.15], [0, 0], color="#f472b6", lw=3)
    ax.text(0.1, -4.6, "CH1  1 V/div   0.2 ms/div   DC coupling   probe 10x", color="#cbd5e1",
            fontsize=9.5, va="bottom")
    ax.set_xlim(0, 10); ax.set_ylim(-4.7, 4)
    ax.set_xticks([]); ax.set_yticks([])
    for s in ax.spines.values():
        s.set_visible(True); s.set_color(INK)
    save(fig, "fig11_scope_screen")


# 12. Bench Buddy power stage --------------------------------------------------------
def fig_bb_power():
    d = drawing()
    pins = [elm.IcPin(name="B+", side="left", slot="2/2"),
            elm.IcPin(name="B\u2212", side="left", slot="1/2"),
            elm.IcPin(name="OUT+", side="right", slot="2/2"),
            elm.IcPin(name="OUT\u2212", side="right", slot="1/2")]
    c = d.add(elm.Ic(pins=pins, size=(4.4, 2.8)).right().at((0, 0)).anchor("B\u2212")
              .label("charger +\nprotection\n(USB-C in)", loc="center", ofst=(0, -0.2)))
    # the cell, + plate on top, wired to B+ and B-
    d.add(elm.Line().left(1.4).at(c["B\u2212"]))
    cell = d.add(elm.BatteryCell().up().toy(c["B+"]).reverse().label("18650\n3.0-4.2 V", loc="top"))
    d.add(elm.Line().tox(c["B+"]))
    # switch to the boost module
    d.add(elm.Line().right(0.6).at(c["OUT+"]))
    d.add(elm.Switch().right().label("SW1"))
    bpins = [elm.IcPin(name="VIN+", side="left", slot="2/2"),
             elm.IcPin(name="VIN\u2212", side="left", slot="1/2"),
             elm.IcPin(name="VOUT+", side="right", slot="2/2"),
             elm.IcPin(name="VOUT\u2212", side="right", slot="1/2")]
    b = d.add(elm.Ic(pins=bpins, size=(4.4, 2.8)).right().anchor("VIN+")
              .label("boost\nset to 5.0 V", loc="center", ofst=(0, -0.2)))
    d.add(elm.Line().at(c["OUT\u2212"]).to(b["VIN\u2212"]))
    d.add(elm.Line().right(1.2).at(b["VOUT+"]))
    p1 = d.add(elm.Dot())
    d.add(elm.Line().right(1.6))
    p2 = d.add(elm.Dot())
    d.add(elm.Line().right(1.0))
    d.add(elm.Dot(open=True).label("+5 V", loc="right"))
    d.add(elm.Capacitor(polar=True).down().at(p1.center).toy(b["VOUT\u2212"]).label(f"100 {MU}F", loc="top"))
    d.add(elm.Dot())
    d.add(elm.Capacitor().down().at(p2.center).toy(b["VOUT\u2212"]).label("100 nF", loc="bottom"))
    d.add(elm.Line().at(b["VOUT\u2212"]).tox(p2.center.x + 1.0))
    d.add(elm.Ground())
    finish(d, "fig12_bb_power")


# 13. Bench Buddy light sensor and comparator ----------------------------------------
def fig_bb_sensor():
    d = drawing()
    # LDR divider, node A at (0, 0)
    a = d.add(elm.Dot().at((0, 0)).label("A", loc="left"))
    d.add(elm.Photoresistor().up().at((0, 0)).label("LDR", loc="bottom"))
    d.add(elm.Vdd().label("+5 V"))
    d.add(elm.Resistor().down().at((0, 0)).label(f"4.7 k{OHM}", loc="bottom"))
    d.add(elm.ResistorVar().down().label(f"50 k{OHM}\ntrimmer", loc="bottom"))
    d.add(elm.Ground())
    op = d.add(elm.Opamp(leads=True).right().at((7.0, 0)).anchor("in1")
               .label("\u00bd LM393", loc="center", ofst=(-0.2, 0), fontsize=11))
    d.add(elm.Line().at(a.center).to(op.in1))
    # reference divider on the + input
    d.add(elm.Line().left(0.7).at(op.in2))
    h = d.add(elm.Dot())
    d.add(elm.Line().left(1.0))
    r = d.add(elm.Dot())
    d.add(elm.Resistor().left(2.6).label(f"100 k{OHM}"))
    d.add(elm.Dot(open=True).label("+5 V", loc="left"))
    d.add(elm.Resistor().down().at(r.center).label(f"100 k{OHM}", loc="top"))
    d.add(elm.Ground())
    # output, pull-up, hysteresis
    d.add(elm.Line().right(1.0).at(op.out))
    o = d.add(elm.Dot())
    d.add(elm.Resistor().up().label(f"47 k{OHM}", loc="bottom"))
    d.add(elm.Vdd().label("+5 V"))
    d.add(elm.Line().right(1.4).at(o.center))
    d.add(elm.Dot(open=True).label("to 555 RESET\n(low = LEDs off)", loc="right"))
    d.add(elm.Line().down(2.4).at(o.center))
    d.add(elm.Resistor().left().tox(h.center).label(f"1 M{OHM} (hysteresis)", loc="bottom"))
    d.add(elm.Line().toy(h.center))
    finish(d, "fig13_bb_sensor")


# 14. Bench Buddy PWM timer and LED driver -----------------------------------------
def fig_bb_pwm():
    d = drawing()
    t = d.add(elm.Ic555().label("TLC555", loc="center", ofst=(0, -1.2), fontsize=11))
    rail_y = -2.0
    d.add(elm.Line().down(1.0).at(t.GND))
    gnd = d.add(elm.Dot())
    d.add(elm.Ground())
    # pin 7 (DIS) stays unconnected; R1 feeds the pot wiper from OUT (pin 3)
    d.add(elm.Label().at(t.DIS).label("NC", loc="left", fontsize=9))
    x_w = t.DIS.x - 1.0
    pot = d.add(elm.Potentiometer().down().at((-4.0, 5.0))
                .label(f"100 k{OHM}\nbrightness", loc="top"))
    d.add(elm.Line().at(pot.tap).tox(x_w))
    wip = d.add(elm.Dot())
    y_top = t.Vcc.y + 2.6
    d.add(elm.Resistor().up().at(wip.center).toy(y_top).label(f"R1\n1 k{OHM}", loc="bottom"))
    d.add(elm.Line().right().tox(t.OUT.x + 0.6))
    d.add(elm.Line().down().toy(t.OUT.y))
    o = d.add(elm.Dot())
    d.add(elm.Line().left().at(o.center).tox(t.OUT))
    # D1: pot end A -> timing node (charging path)
    d.add(elm.Line().left(3.0).at(pot.start))
    d.add(elm.Diode().down().label("D1", loc="top"))
    d.add(elm.Line().toy(0.0))
    d.add(elm.Line().tox(-4.0))
    j = d.add(elm.Dot())
    # D2: timing node -> pot end B (discharge path), drawn pointing up
    d.add(elm.Diode().up().at(j.center).toy(pot.end).label("D2", loc="top"))
    # timing node to THR and TRG
    d.add(elm.Line().right().at(j.center).tox(-1.7))
    n = d.add(elm.Dot())
    d.add(elm.Line().toy(t.THR))
    d.add(elm.Line().tox(t.THR))
    d.add(elm.Line().at((-1.7, t.TRG.y)).tox(t.TRG))
    d.add(elm.Dot().at((-1.7, t.TRG.y)))
    d.add(elm.Capacitor().down().at(n.center).toy(rail_y).label("10 nF", loc="bottom"))
    d.add(elm.Line().tox(gnd.center))
    d.add(elm.Capacitor().down().at(t.CTL).toy(rail_y).label("10 nF", loc="bottom"))
    d.add(elm.Line().tox(gnd.center))
    # supply and reset
    d.add(elm.Line().up(0.8).at(t.Vcc))
    d.add(elm.Vdd().label("+5 V"))
    d.add(elm.Line().up(0.8).at(t.RST))
    d.add(elm.Dot(open=True).label("RESET from\ncomparator", loc="left"))
    # output to the MOSFET and LEDs
    d.add(elm.Resistor().right().at(o.center).label(f"100 {OHM}"))
    g = d.add(elm.Dot())
    d.add(elm.Line().right(0.6))
    f = d.add(elm.NFet().theta(0).reverse().anchor("gate").label("2N7000", loc="right"))
    d.add(elm.Ground().at(f.source))
    d.add(elm.Resistor().down().at(g.center).label(f"100 k{OHM}", loc="bottom"))
    d.add(elm.Ground())
    d.add(elm.LED().up().at(f.drain).reverse().label("white LED\n(3 branches)", loc="bottom"))
    d.add(elm.Resistor().up().label(f"150 {OHM}\neach", loc="bottom"))
    d.add(elm.Vdd().label("+5 V"))
    finish(d, "fig14_bb_pwm_driver")


# 15. Perfboard layout sketch -----------------------------------------------------
def fig_perfboard():
    fig, ax = plt.subplots(figsize=(6.5, 3.8))
    nx, ny = 24, 14
    xs, ys = np.meshgrid(np.arange(nx), np.arange(ny))
    ax.scatter(xs, ys, s=6, color=GREY)
    ax.add_patch(plt.Rectangle((-0.6, -0.6), nx - 0.2, ny - 0.2, fc="none", ec=INK, lw=1.2))

    def block(x, y, w, h, label, color):
        ax.add_patch(plt.Rectangle((x - 0.35, y - 0.35), w - 0.3, h - 0.3, fc=color, ec=INK, lw=1, alpha=0.22))
        ax.text(x + (w - 1) / 2, y + (h - 1) / 2, label, ha="center", va="center", fontsize=9)

    block(0, 10, 5, 4, "charger +\nprotection\n(header)", BLUE)
    block(0, 5, 5, 4, "boost\nmodule\n(header)", BLUE)
    block(7, 8, 4, 4, "LM393\n(DIP-8)", GREEN)
    block(13, 8, 4, 4, "TLC555\n(DIP-8)", GREEN)
    block(7, 1, 4, 5, "LDR +\ntrimmer\n+ divider", "#f59e0b")
    block(13, 1, 4, 5, "pot (panel)\nD1 D2\n10 nF x2", "#f59e0b")
    block(19, 7, 4, 7, "2N7000\n3 x 150 Ω\n3 LEDs", RED)
    block(19, 0, 4, 6, "bulk 100 µF\nSW1\nbattery\nwires", GREY)
    ax.plot([5.5, 18.5], [13.4, 13.4], color=RED, lw=2.5)
    ax.text(12, 13.7, "+5 V bus along the top edge", ha="center", fontsize=9, color=RED)
    ax.plot([5.5, 18.5], [-0.4, -0.4], color=INK, lw=2.5)
    ax.text(12, -1.25, "ground bus along the bottom edge", ha="center", fontsize=9)
    ax.set_xlim(-1, nx); ax.set_ylim(-1.8, ny + 0.6)
    ax.set_aspect("equal"); ax.axis("off")
    save(fig, "fig15_perfboard_plan")


if __name__ == "__main__":
    fig_led(); fig_series_parallel(); fig_divider(); fig_breadboard(); fig_rc()
    fig_switches(); fig_opamps(); fig_sine(); fig_bode(); fig_555(); fig_scope()
    fig_bb_power(); fig_bb_sensor(); fig_bb_pwm(); fig_perfboard()
