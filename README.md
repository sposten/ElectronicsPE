# ElectronicsPE — The "Pro Enough" Guide to Electronics Fundamentals

A friendly, practical, zero-gatekeeping introduction to electronics for students and young engineers: from Ohm's law and the multimeter to soldering, a first PCB, and a complete battery-powered build.

## Files in This Repository

- **[`pro-enough-electronics-guide.md`](pro-enough-electronics-guide.md)** — Full Markdown source (with Mermaid diagrams, math, tables and exercises).
- **[`pro-enough-electronics-guide.html`](pro-enough-electronics-guide.html)** — Standalone, offline, print-ready HTML handout.
- **[`pro-enough-electronics-guide.pdf`](pro-enough-electronics-guide.pdf)** — Ready-to-share PDF version.
- **[`figures/`](figures/)** — Every schematic and plot as SVG, plus `make_figures.py` (schemdraw + matplotlib) to rebuild them.
- **[`code/`](code/)** — Small standard-library Python tools: an E-series resistor picker, an RC/filter calculator, the Bench Buddy design calculations, and a script that recomputes every numeric answer in Appendix D.

## What's Inside

1. **Part 1: Foundations: Charge, Safety and Your Bench** — Why electronics (90-second history from Volta to the 555), firm safety rules (mains out of scope, lithium cells, heat, eyes, fumes, lead), charge, voltage, current and resistance (the water analogy and its limits), Ohm's law and power, a starter bench with budget ranges, the multimeter (and the current-jack fuse trap), and how a breadboard is wired inside.
2. **Part 2: Circuits and How to Read Them** — Series, parallel and voltage dividers (and loading), Kirchhoff's laws with nodal analysis and Thevenin in a line, reading schematics, resistor color codes, E-series and power ratings, and simulating with Falstad CircuitJS, LTspice and ngspice.
3. **Part 3: The Component Zoo** — Capacitors and the RC time constant, inductors and flyback, diodes (rectifier, Schottky, Zener), LEDs and current-limiting resistors, BJTs and logic-level MOSFETs as low-side switches, op-amps and comparators with hysteresis, relays and optocouplers.
4. **Part 4: Power, Signals and Building for Real** — AC, RMS and frequency; batteries, C-rate and lithium protection; linear vs switching regulators; bench supplies and USB-C power (CC resistors, PD); RC filters and decoupling; the oscilloscope (triggering, 10× probes, the ground-clip hazard); the 555 timer; reading datasheets; soldering and desoldering; perfboard and a first PCB in KiCad.
5. **Part 5: Build the Bench Buddy** — One project across seven sections: a rechargeable, self-switching, dimmable LED night-light with an 18650 cell and protection module, a boost converter, an LDR and LM393 comparator with hysteresis, a TLC555 PWM dimmer and a 2N7000 driver, taken from requirements through measurements and battery-life math to perfboard and a PCB layout.
6. **Part 6: Real-World Electronics** — "My circuit doesn't work, now what?" playbook with a symptom table, and where to go next.
7. **Appendix A:** The "Pro Enough" Electronics Cheat Sheet (formulas, component facts, meter, scope, soldering, Bench Buddy values).
8. **Appendix B:** A–Z Glossary.
9. **Appendix C:** Where to Learn More (books, docs, sites, YouTube, communities).
10. **Appendix D:** Worked answers to every Try It Yourself exercise.

## Try the Code

```bash
python3 code/bench_buddy_calcs.py
python3 code/eseries.py --led 5 3.0 0.015
python3 code/rc_calc.py 10k 100n --f 1k
python3 code/check_answers.py
uv run --no-project --with schemdraw --with matplotlib --with numpy python figures/make_figures.py
```

## Build

```bash
~/Claude/pe-guides-kit/.venv/bin/python ~/Claude/pe-guides-kit/build_guide.py pro-enough-electronics-guide.md
```

This writes the standalone HTML (diagrams, math and figures inlined) and the Letter-size PDF next to the Markdown.

## Read It Online

The latest edition of every guide in the series is at **[proenough.com/guides](https://proenough.com/guides/)**.

## Suggest a Change

Corrections and improvements are welcome. [Open an issue](../../issues/new/choose) to flag a mistake, or send a pull request that edits `pro-enough-electronics-guide.md` (the HTML and PDF are rebuilt after merging). See [`CONTRIBUTING.md`](CONTRIBUTING.md) for the details.

## License

© 2026 Sam Posten, ProEnough LLC. Licensed under [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/) (see [`LICENSE`](LICENSE)). You're free to read, print, share, and adapt it, including for classes and workshops, as long as you credit "Sam Posten, ProEnough LLC (proenough.com)" and share adapted versions under the same license.
