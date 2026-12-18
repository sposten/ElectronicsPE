#!/usr/bin/env python3
"""Every number in the Bench Buddy scenario (Part 5), worked in one place.

Run:  python3 code/bench_buddy_calcs.py
Standard library only. Change the constants at the top to match your parts.
"""
import math

V_RAIL = 5.0          # boost converter output, volts
V_F = 3.0             # white LED forward voltage at ~15 mA (check your datasheet)
N_LEDS = 3            # LEDs in parallel, each with its own resistor
I_TARGET = 0.015      # target LED current, amps
R_LED = 150           # chosen E12 value, ohms
RDS_ON_TYP = 1.8      # 2N7000 typical RDS(on) at VGS = 4.5 V, ohms
RDS_ON_MAX = 5.3      # 2N7000 max RDS(on) at VGS = 4.5 V, ohms

R_REF_TOP = R_REF_BOT = 100e3   # comparator reference divider
R_HYST = 1e6                    # positive-feedback resistor, output to V+
R_PULLUP = 47e3                 # comparator open-collector pull-up

R_LOW_FIXED = 4.7e3   # LDR divider lower leg: fixed part
R_TRIM = 50e3         # ... plus a 50k trimmer

R1_555, R_POT_555, C_555 = 1e3, 100e3, 10e-9   # PWM timer

I_555 = 0.18e-3       # TLC555 typical supply current at 5 V
I_393 = 0.4e-3        # LM393 typical supply current (both comparators)
CELL_MAH = 2500       # 18650 nominal capacity (cells vary 2000-3500 mAh)
USABLE = 0.8          # fraction we plan to use
V_CELL = 3.7          # average cell voltage while discharging
ETA = 0.85            # assumed boost efficiency (measure yours)


def par(*rs):
    return 1 / sum(1 / r for r in rs)


def section(title):
    print(f"\n== {title} ==")


section("1. LED resistor")
r_exact = (V_RAIL - V_F) / I_TARGET
i_led = (V_RAIL - V_F) / R_LED
print(f"exact R = ({V_RAIL} - {V_F}) / {I_TARGET} = {r_exact:.1f} ohm -> pick {R_LED} ohm")
print(f"current per LED = {i_led*1e3:.1f} mA, resistor power = {(V_RAIL-V_F)*i_led*1e3:.1f} mW")
i_total = N_LEDS * i_led
print(f"all {N_LEDS} LEDs = {i_total*1e3:.1f} mA through the MOSFET")
for name, rds in (("typ", RDS_ON_TYP), ("max", RDS_ON_MAX)):
    v_ds = i_total * rds
    print(f"MOSFET drop ({name} {rds} ohm): {v_ds*1e3:.0f} mV, {i_total**2*rds*1e3:.1f} mW")
# With the max RDS(on), solve the LED current including the shared drop.
# Each LED: (V_RAIL - V_F - 3*I*Rds) / R_LED = I  ->  I = (V_RAIL - V_F)/(R_LED + 3*Rds)
i_worst = (V_RAIL - V_F) / (R_LED + N_LEDS * RDS_ON_MAX)
print(f"LED current with worst-case MOSFET: {i_worst*1e3:.1f} mA each")

section("2. Comparator thresholds with hysteresis")
# Output high: open collector off, pull-up and R_HYST in series feed V+ node.
v_hi = (V_RAIL / R_REF_TOP + V_RAIL / (R_HYST + R_PULLUP)) / (
    1 / R_REF_TOP + 1 / R_REF_BOT + 1 / (R_HYST + R_PULLUP))
# Output low (~0 V): R_HYST is in parallel with the bottom resistor.
v_lo = V_RAIL * par(R_REF_BOT, R_HYST) / (R_REF_TOP + par(R_REF_BOT, R_HYST))
print(f"upper threshold (LED on, waiting for daylight) = {v_hi:.3f} V")
print(f"lower threshold (LED off, waiting for dark)    = {v_lo:.3f} V")
print(f"hysteresis window = {(v_hi - v_lo)*1e3:.0f} mV")
v_out_high = V_RAIL - R_PULLUP * (V_RAIL - v_hi) / (R_HYST + R_PULLUP)
print(f"comparator output when high = {v_out_high:.2f} V (pull-up shares current with R_HYST)")

section("3. Light sensor divider")
for trim in (0, R_TRIM / 2, R_TRIM):
    r_low = R_LOW_FIXED + trim
    # V_ldr = V_RAIL * r_low / (r_ldr + r_low); solve for r_ldr at each threshold
    on = r_low * (V_RAIL / v_lo - 1)
    off = r_low * (V_RAIL / v_hi - 1)
    print(f"lower leg {r_low/1e3:5.1f}k: LED turns ON when LDR rises above {on/1e3:6.1f}k, "
          f"OFF when it falls below {off/1e3:6.1f}k")

section("4. PWM timer")
period = 0.693 * (R1_555 + R_POT_555) * C_555
print(f"period ~ 0.693*(R1 + Rpot)*C = {period*1e3:.3f} ms -> {1/period:.0f} Hz")
d_min = R1_555 / (R1_555 + R_POT_555)
print(f"ideal duty range about {d_min*100:.0f}% to {100 - d_min*100:.0f}% (diode drops trim both ends)")

section("5. Power budget at the 5 V rail")
i_ref = V_RAIL / (R_REF_TOP + R_REF_BOT)
i_pull = V_RAIL / R_PULLUP           # when the comparator output is low (daytime)
r_ldr_day, r_low_mid = 5e3, R_LOW_FIXED + R_TRIM / 2
i_ldr_day = V_RAIL / (r_ldr_day + r_low_mid)
# Per the TI TLC555 datasheet function table, RESET=LOW turns DISCH (pin 7) ON,
# sinking V_RAIL / R1_555 continuously in daylight (and (1 - duty) of the time at night).
i_r1_disch = V_RAIL / R1_555
i_logic_day = I_555 + I_393 + i_ref + i_pull + i_ldr_day + i_r1_disch
i_logic_night = I_555 + I_393 + i_ref + V_RAIL / (500e3 + r_low_mid)
print(f"daytime standby: {i_logic_day*1e3:.2f} mA "
      f"(timer {I_555*1e3:.2f}, comparator {I_393*1e3:.2f}, ref {i_ref*1e3:.3f}, "
      f"pull-up {i_pull*1e3:.3f}, LDR divider {i_ldr_day*1e3:.3f}, "
      f"R1->DISCH {i_r1_disch*1e3:.2f})")
print(f"night logic:     {i_logic_night*1e3:.2f} mA (+ (1 - duty) * {i_r1_disch*1e3:.2f} mA via R1->DISCH)")


def battery_ma(i_rail):
    return V_RAIL * i_rail / (ETA * V_CELL) * 1e3


usable = CELL_MAH * USABLE
section("6. Battery life")
for duty in (1.0, 0.3):
    i_rail = i_total * duty + i_logic_night + (1 - duty) * i_r1_disch
    ib = battery_ma(i_rail)
    print(f"LEDs at {duty*100:.0f}% duty: rail {i_rail*1e3:.1f} mA -> battery {ib:.1f} mA "
          f"-> {usable/ib:.0f} h")
ib_stby = battery_ma(i_logic_day)
print(f"standby: battery {ib_stby:.2f} mA -> {usable/ib_stby:.0f} h "
      f"= {usable/ib_stby/24:.1f} days (plus boost quiescent current: measure it)")
ib_night = battery_ma(i_total * 0.3 + i_logic_night + 0.7 * i_r1_disch)
per_day = 8 * ib_night + 16 * ib_stby
print(f"8 h at 30% + 16 h standby = {per_day:.0f} mAh/day -> {usable/per_day:.1f} days per charge")

section("7. Charging")
print(f"TP4056 with RPROG = 1.2k -> about 1000 mA; empty to full ~ "
      f"{CELL_MAH/1000:.1f} h plus the constant-voltage tail")
print(f"C-rate of a 1 A charge on a {CELL_MAH} mAh cell = {1000/CELL_MAH:.1f}C")
