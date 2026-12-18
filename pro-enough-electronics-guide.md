# The "Pro Enough" Guide to Electronics Fundamentals

**By Sam Posten, ProEnough LLC** · [proenough.com](https://proenough.com) · Edition 1.0 (December 2026) · Free under [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/)

Welcome! If you're a student or an early-career engineer, electronics has probably shown up in your life as either a mysterious kit of colorful parts that never quite worked, or a wall of equations from a physics class that never told you what to *build*. This guide is here to close that gap. By the end you'll be able to look at a small circuit, say what it does, work out its numbers on a napkin, build it on a breadboard, measure it, solder it, and fix it when it misbehaves.

Here's the good news: the core of hobby and early-professional electronics is small. Voltage, current, resistance and power; a dozen kinds of components; two instruments (a multimeter and an oscilloscope); one hand skill (soldering); and the habit of checking a datasheet before you trust a guess. Engineers who design phone chargers and motor controllers for a living still lean on Ohm's law every single day. You don't need a degree in electromagnetic theory to get there. You need to be **Pro Enough**: confident enough to design a simple circuit, sure enough of the safety rules that you never hurt yourself or burn down the garage, and calm enough to debug instead of panic when the LED stays dark.

The layout follows how you'll actually learn it. **Part 1** covers the foundations: what charge, voltage and current really are, Ohm's law, safety, a sensible starter bench, the multimeter and the breadboard. **Part 2** teaches you to read and reason about circuits: series and parallel, dividers, Kirchhoff's laws, schematics, resistors, and simulating before you build. **Part 3** is the component zoo: capacitors, inductors, diodes, LEDs, transistors, op-amps, relays and optocouplers. **Part 4** is power and signals, plus building for real: AC, batteries, regulators, USB-C power, filters, the oscilloscope, the 555 timer, datasheets, soldering and your first printed circuit board. **Part 5** is one running project, the **Bench Buddy**: a battery-powered, rechargeable, dimmable LED night-light that switches itself on when the room goes dark. You'll take it from a block diagram through a breadboard, measurements and battery math to a soldered perfboard and a simple PCB layout. **Part 6** is the "My circuit doesn't work, now what?" playbook and a map of where to go next. The appendices are a cheat sheet, a glossary, a reading list, and worked answers to every exercise.

**Prerequisites:** high-school algebra. That's it. Where calculus or trigonometry would deepen an idea, this guide gives you the engineer's version and points to the sibling guides. When you're ready to put a microcontroller in charge, *The "Pro Enough" Guide to Embedded Electronics: ESP32, Raspberry Pi & Arduino* picks up exactly where this one stops.

*Last updated: December 2026. The physics here doesn't change, but part numbers, module designs, tool versions (KiCad, LTspice, ngspice), PCB prices and USB-C power rules do, so double-check anything that names a version or a price.*

---

## Part 1: Foundations: Charge, Safety and Your Bench

### 1. Why Electronics? (And the 90-Second History Lesson)

#### Why You'll Actually Want to Know It

Every interesting thing you own is a pile of electronics wrapped around a purpose. Your phone, the car's key fob, a smart thermostat, a drone, a heart monitor, a guitar pedal, the power brick for your laptop. Even if you write software for a living, your code eventually wiggles a pin, reads a sensor, or drains a battery. Knowing the electronics underneath turns "the hardware is flaky" into "the regulator is dropping out when the motor starts, so let's add a bulk capacitor."

As an engineer, basic electronics gives you:

- **Independence:** you can build the test fixture, the sensor rig, or the prototype yourself instead of waiting for someone else.
- **Better debugging:** half of all "software bugs" on embedded projects are a loose ground, a floating input, or a sagging supply. You'll learn to spot them.
- **Taste:** you'll know when a design is reasonable, when it's risky, and when a \$2 module beats a week of your time.
- **Fun:** making a thing light up, buzz, spin or measure the world is genuinely satisfying, and it never gets old.

#### The 90-Second Origin Story

1. **1800, the first steady current:** Alessandro Volta stacked zinc and copper discs separated by brine-soaked cloth and got the first battery, the *voltaic pile*. For the first time, electricity could flow continuously instead of in one spark. The unit of voltage carries his name.
2. **1820s–1830s, the rules appear:** André-Marie Ampère tied current to magnetism, and Georg Ohm published the relationship between voltage, current and resistance that you'll use daily. Michael Faraday then showed that a changing magnetic field makes a current, which is the basis of every generator, transformer and inductor.
3. **1840s–1880s, networks and power:** Gustav Kirchhoff wrote down the two laws that let you analyze any circuit. Telegraphs, then telephones, then electric light turned electricity into an industry.
4. **1904–1950s, the vacuum tube era:** tubes could amplify and switch signals, giving us radio, television and the first electronic computers, which filled rooms and ate kilowatts.
5. **1947, the transistor:** at Bell Labs, John Bardeen, Walter Brattain and William Shockley demonstrated a solid-state amplifier. Small, cool and reliable, it replaced the tube.
6. **1958–1959, the integrated circuit:** Jack Kilby at Texas Instruments and Robert Noyce at Fairchild independently put multiple components on one piece of semiconductor. Every chip you'll ever use descends from that idea.
7. **1971–1972, the hobbyist's favorite chip:** Hans Camenzind designed the 555 timer for Signetics, which brought it to market in 1972. It's still made today, and you'll build with it in Section 27.

#### What "Pro Enough" Means Here

Being pro enough at electronics means you can:

- Explain a circuit in plain words ("this resistor sets the LED current to about 13 mA").
- Do the core math (Ohm's law, power, dividers, RC timing) without a calculator panic.
- Measure safely with a multimeter and read an oscilloscope screen.
- Pick parts from a datasheet and respect their limits.
- Solder a clean joint and build on perfboard, then lay out a simple PCB.
- Debug methodically: power, ground, signal, then assumptions.

That's the whole target. Everything in this guide serves one of those six skills.

> **Try It Yourself (5 mins):** Pick one gadget near you that runs on a battery or a USB cable. Write down (a) where its energy comes from, (b) one thing it senses or reads, and (c) one thing it drives (light, sound, motion, a screen). By Part 5 you'll be able to sketch a block diagram for something like it.

### 2. Safety First: What Can Actually Hurt You

Electronics at the level of this guide is a safe hobby, as long as you respect a short list of real hazards. None of them are exotic. All of them have hurt people who were in a hurry.

#### The Firm Rule: Mains Stays Out of Scope

Wall power (120 V in North America, 230 V in much of the world) can kill you, and it can do it through a mistake as small as a stray probe. This guide never works on mains. The rules:

- **Don't open mains-powered equipment.** Power supplies, microwaves, old CRT televisions and monitors, and camera flashes contain high-voltage capacitors that can hold a dangerous charge **even after they're unplugged**, sometimes for a long time. Leave them closed.
- **Use certified power supplies.** Power your projects from a listed wall adapter, a USB charger, a bench supply, or batteries. A certified adapter keeps the dangerous voltage on its side of the insulation.
- **Switching mains loads is a job for pre-built, certified modules or an electrician.** Section 20 explains relays, but the mains side of a relay is out of scope.

> [!WARNING]
> **Low voltage is not the same as no hazard.** A 12 V car battery or a lithium pack can't push a dangerous current through dry skin, but it can deliver hundreds of amps into a short circuit. That's enough to weld a ring or watch strap to a terminal, set wires on fire, or make a cell vent flames. Remove metal jewelry when working on big batteries.

#### Batteries, Especially Lithium

Lithium-ion and lithium-polymer (LiPo) cells pack a lot of energy into a small space. Treated well, they're fine. Abused, they can overheat into *thermal runaway*: a self-feeding reaction that vents hot gas and flame and is very hard to put out. The habits that prevent it:

- **Charge with a proper charger** made for that chemistry and cell count, on a hard, non-flammable surface, where you can see it. Don't charge overnight on a bed or couch.
- **Never puncture, crush or bend a cell.** Don't solder directly to cylindrical cells unless they have welded tabs.
- **Use a protection circuit** (Section 22) that cuts off on overcharge, overdischarge and short circuit.
- **Retire damaged cells.** Swollen, dented, leaking, unusually hot or smelly cells go out of service now. US safety agencies (the CPSC and the EPA) say the same.
- **Store** cells at partial charge in a cool, dry place, terminals covered.
- **Dispose** of lithium batteries at a battery recycler or household hazardous waste site, never in household trash or curbside recycling. Tape the terminals with non-conductive tape first.

#### Heat, Eyes and Fumes

- **Soldering irons run at 300–400 °C.** Always return the iron to its stand. Assume every iron is hot. If you burn yourself, cool the burn under cool running water and seek care for anything serious (the Pro Enough Guide to First Aid covers burns).
- **Hot parts:** linear regulators, resistors run near their rating, and shorted components can get hot enough to burn. Touch-test with the back of a finger, briefly, or better, don't touch-test.
- **Eye protection** whenever you clip leads (they fly), solder (flux can spit), or work with batteries and charged capacitors. Cheap safety glasses are enough.
- **Fumes:** the visible smoke from soldering is mostly flux, and flux fumes irritate the lungs and can cause asthma with long exposure. Use a fume extractor or a fan that pulls the smoke away from your face, and ventilate the room.
- **Lead:** leaded solder is easier to use, but lead is toxic if ingested. Wash your hands after soldering, don't eat or drink at the bench, and keep it away from kids. Lead-free solder avoids the lead but needs a hotter iron.

#### Shorts and the Things That Pop

Electrolytic capacitors installed backward or run above their voltage rating can bulge, vent, or pop loudly. Chips wired backward can get hot enough to crack. That's why we power new circuits from a current-limited supply (Section 5) and check polarity before plugging in.

> **Try It Yourself (5 mins):** Walk to your intended workspace and write a five-line safety checklist for it: where the iron's stand goes, where a fire extinguisher or fire blanket is, how you'll ventilate, where you'll put batteries to charge, and where safety glasses live. Tape it to the wall.

### 3. Charge, Voltage, Current and Resistance

Every circuit is a story about four quantities. Get these mental models right and the rest of the guide is detail.

#### Charge: The Stuff That Moves

Matter is full of electric **charge**: electrons carry a negative charge, protons a positive one. In a metal wire, some electrons are loosely held and can drift from atom to atom. Charge is measured in **coulombs (C)**. One coulomb is a lot of electrons: about $6.24 \times 10^{18}$ of them.

#### Current: How Fast Charge Flows

**Current** is the rate at which charge passes a point, measured in **amperes (A)**, or amps. One amp is one coulomb per second:

$$
I = \frac{Q}{t}
$$

Small circuits live in **milliamps (mA)**: an indicator LED takes 2–20 mA, a microcontroller 10–100 mA, a phone charging 1–3 A.

A historical quirk: **conventional current** flows from + to −, because the convention was set before anyone knew electrons existed. Electrons actually drift the other way. Every schematic, datasheet and textbook uses conventional current, and so will we. It never changes the math.

#### Voltage: The Push

**Voltage** is the difference in electrical "pressure" between two points: how much energy each coulomb gains or loses moving between them. It's measured in **volts (V)**. A voltage is *always* between two points. When someone says "this pin is at 3.3 V," they mean "3.3 V relative to ground," the circuit's agreed zero point.

#### Resistance: The Restriction

**Resistance** is how hard it is for current to flow through something, measured in **ohms (Ω)**. Copper wire has very little; a resistor has a chosen amount; air has a huge amount (until lightning).

#### The Water Analogy (and Where It Leaks)

The classic picture is plumbing: voltage is water pressure, current is the flow rate, resistance is a narrow section of pipe, and a battery is a pump. It's genuinely useful:

- More pressure through the same pipe means more flow (more voltage, more current).
- A narrower pipe passes less flow at the same pressure (more resistance, less current).
- Pipes in series add restriction; parallel pipes give the water more paths.

But know its limits:

- **Electricity needs a complete loop.** A pump can spray water onto the ground; a battery can't push current into a wire that goes nowhere. No loop, no current.
- **Current isn't "used up."** The current leaving a lamp equals the current entering it. What gets used is *energy*.
- **The analogy breaks for capacitors, inductors and fields.** Energy actually travels in the electromagnetic field around the wires, which the Pro Enough Guide to Physics explains. For circuit work, though, the "pressure and flow" picture plus a complete loop gets you remarkably far.

![A simple loop: a 5 V battery, a 150 ohm resistor and an LED in series](figures/fig01_led_resistor.svg)

*Figure 1. The smallest useful circuit: a source, a resistor that sets the current, and a load, in one complete loop. You'll calculate this current in the next section.*

> **Try It Yourself (3 mins):** A USB charger delivers 2 A into a phone for 30 minutes. (a) How many coulombs of charge flowed? (b) Battery capacity is often quoted in milliamp-hours (mAh). How many mAh is that?

### 4. Ohm's Law and Power

If electronics had a single sentence to memorize, this would be it.

#### Ohm's Law

For a resistor, voltage, current and resistance are tied together:

$$
V = I \times R
$$

Rearranged, $I = V/R$ and $R = V/I$. In words: *the current through a resistor equals the voltage across it divided by its resistance.*

Worked example: 12 V across a 1 kΩ resistor.

$$
I = \frac{12\ \text{V}}{1000\ \Omega} = 0.012\ \text{A} = 12\ \text{mA}
$$

A handy shortcut: **volts divided by kilohms gives milliamps**. 5 V across 2.2 kΩ is about 2.3 mA.

> [!TIP]
> **Ohm's law applies to resistors, not everything.** An LED, a diode or a battery doesn't have a fixed resistance. The trick you'll use constantly is to apply Ohm's law to *the resistor in series with* the nonlinear part, using the voltage left over for that resistor.

That's exactly how Figure 1 works. A white LED drops about 3.0 V when lit. From a 5 V source, the resistor sees the remaining 2.0 V, so the current is $2.0\ \text{V} / 150\ \Omega \approx 13\ \text{mA}$.

#### Power: Where the Heat Comes From

**Power** is the rate of energy use, measured in **watts (W)**:

$$
P = V \times I
$$

Combine with Ohm's law and you get two more forms that are useful for resistors:

$$
P = I^2 R = \frac{V^2}{R}
$$

The 12 V across 1 kΩ example dissipates $12 \times 0.012 = 0.144\ \text{W}$, or 144 mW. Every resistor has a **power rating**; the common through-hole size is ¼ W (250 mW). A good engineering habit is to stay under about half of a part's rating so it runs cool and lasts. At 144 mW, a ¼ W resistor works but runs warm; a ½ W part would be comfortable.

#### Energy

Energy is power times time. Batteries are rated in **watt-hours (Wh)** or, more often, in amp-hours at a nominal voltage: a 2.5 Ah cell at 3.6 V stores about $2.5 \times 3.6 = 9\ \text{Wh}$. That tells you how long it can run a load, which is the battery math we'll do for real in Section 35.

#### The Engineer's Sanity Checks

- **Units first.** Convert milliamps to amps or keep everything in mA and kΩ consistently. Most wrong answers are unit slips.
- **Order of magnitude.** An LED in tens of milliamps, a resistor in hundreds of milliwatts, a phone in watts. If your answer says an LED draws 13 A, something went wrong.
- **Power is heat.** Whatever power a resistor or regulator dissipates turns into heat in that part. If the number is over a watt, plan for it.

> **Try It Yourself (5 mins):** A 9 V battery is connected across a 470 Ω resistor. (a) What current flows? (b) How much power does the resistor dissipate? (c) Is a ¼ W resistor a comfortable choice by the half-the-rating rule? (d) A USB port supplies 5 V at 2.4 A. How many watts is that?

### 5. Your Bench: A Sensible Starter Kit

You don't need a lab. You need a clear table, decent light, and a modest set of tools. Here's what's worth buying, in priority order, with rough price ranges (they change; shop around).

#### The Essentials

| Item | What to look for | Rough cost |
|---|---|---|
| Digital multimeter | Auto-ranging, continuity beep, a CAT II or CAT III safety rating, fused current inputs | \$25–\$80 |
| Solderless breadboard + jumper wires | Full-size (830 tie points), solid-core 22 AWG jumpers | \$10–\$20 |
| Component starter kit | Resistor assortment (E12 values), ceramic and electrolytic caps, LEDs, diodes, a few transistors | \$20–\$40 |
| Power source | A USB-C breakout or a 5 V USB supply for low-voltage work, plus AA holders | \$5–\$20 |
| Temperature-controlled soldering station | Adjustable temperature, replaceable tips, a stand and sponge or brass wool | \$40–\$120 |
| Hand tools | Flush cutters, small needle-nose pliers, wire strippers, tweezers | \$20–\$40 |
| Safety | Safety glasses, a fume extractor fan, a heat-resistant mat | \$20–\$60 |

#### The Upgrades That Pay Off

- **A bench power supply** with adjustable voltage and an adjustable **current limit**. This is the single best upgrade for a beginner: you set the limit to, say, 100 mA before you power a new circuit, and a wiring mistake makes the supply's "CC" light come on instead of making smoke. Basic single-output linear or switching supplies cost about \$50–\$150.
- **An oscilloscope** (Section 26). Entry-level digital scopes cost a few hundred dollars and let you *see* signals. Wait on this until you've built a few circuits; then it becomes a superpower.
- **A helping-hands holder** or PCB vise, a solder sucker and desoldering braid, flux pen, and spare tips.
- **An assortment box** with labeled compartments. Disorganized parts cost more time than any other bench problem.

> [!TIP]
> **Buy the multimeter and soldering iron from a reputable maker or seller.** The cheapest meters sometimes skip the input fuses and protection that matter if you ever measure something you shouldn't. The cheapest irons don't regulate temperature, which makes soldering much harder than it needs to be.

#### Software You'll Want (All Free)

- **A circuit simulator:** Falstad's CircuitJS in the browser, or LTspice or ngspice on your computer (Section 12).
- **KiCad** for drawing schematics and laying out PCBs (Section 30).
- **Python 3** for quick calculations. This guide's `code/` folder includes a resistor picker and an RC calculator that need nothing but the standard library. To run them:

```bash
python3 --version          # any Python 3.9 or newer works
python3 code/eseries.py --led 5 3.0 0.015
python3 code/rc_calc.py 10k 100n
```

If you don't have Python yet, the Pro Enough Guide to Python walks through installing it properly.

> **Try It Yourself (10 mins):** Write a shopping list for your own bench with three columns: item, "have it already?", and budget. Total it. If you're over budget, cut the oscilloscope first and the bench supply second, and use AA battery packs and a 5 V USB supply until you're ready.

### 6. The Multimeter: Your First Instrument

A multimeter turns invisible electricity into numbers. It's the tool you'll reach for in every debugging session, so learn its modes until they're reflexes.

#### The Dial and the Jacks

Most meters have:

- A **COM** jack (black lead): the common, or reference.
- A **VΩ** jack (red lead) for voltage, resistance, continuity and diode tests.
- One or two **current jacks** (often labeled **mA** and **10A** or **A**), each protected by a fuse.

Keep the black lead in COM forever. Move the red lead only when you measure current, and **move it back** immediately afterward.

#### Measuring Voltage (In Parallel)

To measure voltage, touch the probes **across** the thing you're measuring, in parallel, with the circuit powered. Black on the lower-potential point (usually ground), red on the point of interest. The meter's input has a very high resistance (typically around 10 MΩ), so it barely disturbs the circuit.

- **DC volts (V⎓):** batteries, logic supplies, most of this guide.
- **AC volts (V~):** sine-wave signals. Most meters read an *average-responding* value scaled to show RMS for a pure sine; "True RMS" meters handle non-sine waveforms correctly (Section 21).

#### Measuring Current (In Series) and the Fuse Trap

Current has to flow *through* the meter, so you **break the circuit** and put the meter in the gap, in series. The current input is nearly a short circuit: a tiny shunt resistor inside the meter.

That creates the classic beginner disaster: you measure current, forget to move the red lead back, then try to measure the voltage of a battery or supply. The meter puts a near-short across it. Best case, you blow the meter's internal fuse. Worst case, with a big battery and a cheap meter with no proper fuse, you get a flash and a burned meter.

> [!CAUTION]
> **The current jacks are a short circuit.** Never touch the probes across a voltage source while the red lead is in a current jack. Make "red lead back to VΩ" the last step of every current measurement. If a meter suddenly reads zero current on every range, check its fuse.

#### Resistance, Continuity and Diode Test

- **Resistance (Ω):** measure parts **with the power off**, and ideally with one leg out of the circuit, since other parts in parallel change the reading. The meter supplies its own small test current.
- **Continuity (beep):** a quick "are these two points connected?" test. Use it to find broken wires, check breadboard rows, and confirm solder joints. Power off.
- **Diode test (the diode symbol):** the meter pushes a small current and shows the forward voltage. A good silicon diode reads roughly 0.5–0.7 V one way and "OL" (open) the other. Many meters light an LED dimly in this mode, which is a handy way to find an LED's polarity and color.

```mermaid
flowchart LR
  Q{"What do you want to know?"} -->|"Voltage at a point"| V["V mode, probes in parallel, power ON"]
  Q -->|"Current in a wire"| I["Move red lead to mA or A jack, break circuit, meter in series"]
  Q -->|"Value of a part"| R["Ohms mode, power OFF, one leg lifted"]
  Q -->|"Are two points connected?"| C["Continuity beep, power OFF"]
  Q -->|"Diode or LED direction"| D["Diode test, power OFF"]
  I --> B["Afterward: red lead back to V jack"]
```

#### Safety Ratings in One Paragraph

Meters carry **CAT** ratings (CAT I through CAT IV) under the IEC 61010 safety standard. They describe how well the meter survives voltage spikes in different locations, from protected electronics (CAT I and II) up to a building's service entrance (CAT IV). For the low-voltage work in this guide any decent meter is fine, but a CAT II or CAT III rating is a good sign the maker took input protection seriously.

> **Try It Yourself (10 mins):** (a) Measure the voltage of a fresh AA battery and a used one. (b) Measure three resistors from your kit and compare with their color codes (Section 11 teaches you to read them). (c) Put the meter in continuity mode and touch the probes together, then use it to find which holes of your breadboard are connected. Write down what you learn about the breadboard; you'll check it against the next section.

### 7. The Breadboard: How It's Wired Inside

A solderless breadboard lets you build and rebuild circuits in minutes. Under the plastic are rows of spring clips that grip component leads and connect them in a fixed pattern. Knowing that pattern is the difference between "it works" and an hour of confusion.

![Breadboard internal connections: power rails along the long edges, five-hole terminal strips, and a center channel](figures/fig04_breadboard.svg)

*Figure 2. Inside a typical breadboard. Each five-hole column in the terminal area is one connected strip; the strips on either side of the center channel are separate. The power rails run the long way.*

#### The Rules

- **Terminal strips:** each short column of five holes (usually lettered a–e and f–j) is one electrical node. Anything plugged into the same five-hole strip is connected.
- **The center channel** separates the two halves. A dual in-line package (DIP) chip straddles it so each pin gets its own strip.
- **Power rails** run along the long edges, usually a red (+) and a blue (−) line on each side. On some boards the rails are split in the middle; check with your meter's continuity mode, or add a jumper.
- **Nothing connects the top rails to the bottom rails** unless you add jumpers. Most people wire + to + and − to − across the board first thing.

#### Good Breadboard Habits

1. **Wire the power rails first** and label them in your head: top red is +5 V, blue is ground.
2. **Keep leads short and flat.** Long loops of wire act like antennas and make circuits noisy and confusing.
3. **Use colors consistently:** red for supply, black for ground, other colors for signals.
4. **Build one stage at a time** and test it before adding the next.
5. **Know the limits.** Breadboards have significant stray capacitance between strips and the clips are rated for modest currents (well under an amp is a sensible limit). They're great below a few megahertz and a few hundred milliamps. For power stages, high frequency, or anything that moves, solder it (Section 29).

> [!NOTE]
> **Breadboard contacts wear out.** If a circuit works when you press on a part and fails when you let go, the clip is loose or the lead is too thin. Move to a different strip. Thick leads (like big diodes and some trimmers) can stretch clips permanently, so give them their own corner of the board.

#### Your First Circuit

Build Figure 1 on the breadboard with a red LED instead of a white one:

1. Connect a 5 V supply to the + rail and its ground to the − rail. (Three AA alkaline cells in a holder give about 4.5 V, which works too.)
2. Put a 330 Ω resistor from the + rail to an empty strip.
3. Put the LED's **anode** (the longer leg) in that strip and its **cathode** (shorter leg, flat side of the rim) in another strip.
4. Jumper the cathode strip to the − rail.

The LED lights. If it doesn't, it's almost always backward; flip it (an LED can survive a few volts of reverse bias at this current, though it's not something to make a habit of).

> **Try It Yourself (10 mins):** Build the red LED circuit above from 5 V with a 330 Ω resistor. Measure the voltage across the LED and across the resistor, then (a) calculate the current from the resistor's voltage, and (b) check that the two voltages add up to the supply. Assume a red LED drops about 2.0 V if you don't have a meter yet: what current do you expect?

---

## Part 2: Circuits and How to Read Them

### 8. Series, Parallel and the Voltage Divider

Real circuits combine parts in two basic ways. Learn to see them and you can simplify almost any resistor network by eye.

#### Series: One Path

Parts in **series** sit end to end with no branches between them, so **the same current flows through all of them**. Their resistances add:

$$
R_{\text{total}} = R_1 + R_2 + R_3 + \cdots
$$

And the supply voltage is shared among them in proportion to their resistance.

#### Parallel: Several Paths

Parts in **parallel** connect across the same two nodes, so **they all see the same voltage**. Currents add, and the combined resistance is *smaller* than the smallest one:

$$
\frac{1}{R_{\text{total}}} = \frac{1}{R_1} + \frac{1}{R_2} + \cdots
\qquad
R_1 \parallel R_2 = \frac{R_1 R_2}{R_1 + R_2}
$$

![Series and parallel circuits with 1 kΩ and 2 kΩ resistors on a 9 V source](figures/fig02_series_parallel.svg)

*Figure 3. The same two resistors two ways. In series: 3 kΩ total and 3 mA through both. In parallel: 667 Ω total, 9 mA through the 1 kΩ and 4.5 mA through the 2 kΩ.*

Two quick facts make mental math fast:

- **Two equal resistors in parallel** give half the value (two 10 kΩ make 5 kΩ).
- **A big resistor in parallel with a small one** is barely smaller than the small one (100 Ω in parallel with 1 MΩ is still about 100 Ω).

#### The Voltage Divider

Two resistors in series across a supply, with an output taken from the middle, make a **voltage divider**: the most common little circuit in electronics. Because the current is the same through both, the output is a fixed fraction of the input:

$$
V_{\text{out}} = V_{\text{in}} \cdot \frac{R_2}{R_1 + R_2}
$$

![A voltage divider: 9 V across 10 kΩ over 4.7 kΩ gives 2.88 V at the tap](figures/fig03_divider.svg)

*Figure 4. A voltage divider. With 9 V in, 10 kΩ on top and 4.7 kΩ on the bottom, the tap sits at about 2.88 V.*

Dividers show up everywhere: scaling a battery voltage down so a microcontroller's analog input can read it, setting a reference voltage for a comparator, biasing a transistor, and reading resistive sensors like light-dependent resistors and thermistors. The Bench Buddy uses two of them.

#### The Catch: Loading

The divider formula assumes **nothing draws current from the tap**. Connect a load and it sits in parallel with $R_2$, pulling the output down. The rule of thumb: a divider is only stiff if the load resistance is at least ten times $R_2$, or better a hundred. That's why you **never power anything from a divider**. Use it for signals and references; use a regulator (Section 23) for power.

Section 9 gives you a one-line tool (Thevenin) that makes loading easy to calculate.

> **Try It Yourself (5 mins):** A divider has $V_{\text{in}} = 12\ \text{V}$, $R_1 = 10\ \text{k}\Omega$ and $R_2 = 3.3\ \text{k}\Omega$. (a) What's the unloaded output? (b) Now connect a 10 kΩ load from the tap to ground. What's the output? (c) By what percentage did it drop?

### 9. Kirchhoff's Laws (and Thevenin in a Line)

Series-and-parallel shortcuts handle most circuits. When they don't (two sources, bridges, loops within loops), Kirchhoff's two laws always work.

#### The Two Laws

- **Kirchhoff's Current Law (KCL):** the total current flowing into a node equals the total current flowing out. Charge doesn't pile up in a wire. It's the plumbing rule that what flows into a tee must flow out of it.
- **Kirchhoff's Voltage Law (KVL):** around any closed loop, the voltage rises and drops add up to zero. If you walk around a loop and come back to where you started, you're at the same "height."

You've already used both. In Figure 1, KVL says $5\ \text{V} = V_R + V_{\text{LED}}$, which is how we got 2.0 V across the resistor. In Figure 3's parallel circuit, KCL says the 13.5 mA from the source splits into 9 mA and 4.5 mA.

#### Nodal Analysis: KCL as a Recipe

For any circuit with unknown node voltages:

1. Pick a ground node.
2. Label each unknown node voltage.
3. At each unknown node, write KCL using Ohm's law for each branch current: current from node A to node B through $R$ is $(V_A - V_B)/R$.
4. Solve the equations.

**Worked example.** A 9 V source connects through $R_1 = 1\ \text{k}\Omega$ to node X. A 5 V source connects through $R_3 = 3\ \text{k}\Omega$ to the same node. $R_2 = 2\ \text{k}\Omega$ runs from X to ground. What's $V_X$?

Currents into X equal currents out:

$$
\frac{9 - V_X}{1} + \frac{5 - V_X}{3} = \frac{V_X}{2}
\quad (\text{currents in mA, resistances in k}\Omega)
$$

Multiply through by 6: $54 - 6V_X + 10 - 2V_X = 3V_X$, so $64 = 11 V_X$ and $V_X \approx 5.82\ \text{V}$.

Check it: 3.18 mA flows in from the 9 V source, 0.27 mA flows *out* toward the 5 V source (because $V_X$ is above 5 V), and 2.91 mA flows to ground. In: 3.18. Out: 0.27 + 2.91 = 3.18. KCL is happy.

With more nodes, you get a system of linear equations, which is exactly what the Pro Enough Guide to Linear Algebra teaches you to solve with a matrix in one line of NumPy. Circuit simulators (Section 12) do the same thing under the hood.

#### Thevenin in a Line

**Thevenin's theorem** says any network of sources and resistors, seen from two terminals, behaves exactly like *one voltage source in series with one resistor*. For a divider:

$$
V_{\text{th}} = V_{\text{in}} \frac{R_2}{R_1 + R_2}, \qquad R_{\text{th}} = R_1 \parallel R_2
$$

Now loading is just another divider: the load $R_L$ sees $V_{\text{th}} \cdot R_L / (R_{\text{th}} + R_L)$. That's the fastest way to answer "what happens when I connect this?"

> **Try It Yourself (10 mins):** (a) Find the Thevenin equivalent of the divider from Section 8's exercise (12 V, 10 kΩ over 3.3 kΩ). (b) Use it to recompute the output with a 10 kΩ load and confirm you get the same answer as before. (c) In the nodal example above, change the 5 V source to 0 V (a wire to ground). What is $V_X$ now?

### 10. Reading Schematics

A **schematic** is a circuit's map. It shows what connects to what, not where parts physically sit. Reading one fluently is the skill that unlocks datasheets, forum posts, kits and other people's designs.

#### The Symbols You'll Meet First

| Part | Symbol in words | Reference designator |
|---|---|---|
| Resistor | Zigzag (US) or rectangle (IEC) | R1, R2 |
| Capacitor | Two parallel plates; curved or marked "+" plate if polarized | C1 |
| Inductor | Series of bumps | L1 |
| Diode | Triangle pointing at a bar (the bar is the cathode) | D1 |
| LED | Diode with two outward arrows | D2 or LED1 |
| NPN transistor | Arrow on the emitter pointing *out* | Q1 |
| N-channel MOSFET | Gate line separate from the channel; arrow pointing in | Q2 |
| Op-amp or comparator | Triangle with − and + inputs | U1 |
| Integrated circuit | Rectangle with numbered pins | U2 |
| Battery | Long and short plates; long is + | BT1 |
| Switch | A break with a lever | SW1 |
| Ground | Downward stack of shrinking lines | (none) |

Figures in this guide use the US-style zigzag resistor. European and IEC drawings use a rectangle. Both are fine; recognize both.

#### Nets, Dots and Crossings

- A **net** is everything that's electrically connected. All wires in one net are at the same voltage (ignoring their tiny resistance).
- A **dot** where lines meet means they're connected. Lines that **cross without a dot** are *not* connected.
- **Net labels** and **power symbols** connect things without drawing a wire. Every "+5 V" symbol on a page is the same net; every ground symbol is the same ground. That keeps schematics readable: you'll see this in Figures 13 and 14.

#### Ground Isn't Magic

**Ground** is simply the node we've agreed to call 0 V and measure everything from. In a battery project it's usually the battery's negative terminal. Different symbols sometimes mark signal ground, chassis ground and earth ground, which matter in bigger systems. For now: all the grounds in one circuit must be connected, and "I forgot to connect the grounds" is one of the most common reasons two boards won't talk.

#### How to Read an Unfamiliar Schematic

1. **Find the power:** where does it come in, what voltage, and where's ground?
2. **Find the active parts** (chips, transistors) and look up what each does.
3. **Follow the signal** from input to output, stage by stage.
4. **Ask what each passive part is for:** pull-up? current limit? timing? decoupling? Most have one of a handful of jobs.

Signals usually flow left to right and power top to bottom, though not every drawing follows the convention.

> **Try It Yourself (5 mins):** Look ahead at Figure 14 (the Bench Buddy timer and driver). Without reading Part 5: (a) Which parts connect to pin 7 of the 555? (b) What does the 2N7000's drain connect to? (c) Find the part that keeps the MOSFET off if the 555's output is disconnected.

### 11. Resistors: Color Codes, Tolerance and Power Ratings

Resistors are the most common component on any board. They're simple, but three numbers matter on every one: value, tolerance and power rating.

#### Reading the Color Code

Through-hole resistors are marked with colored bands. Each color is a digit:

| Color | Digit | Multiplier | Tolerance |
|---|---|---|---|
| Black | 0 | ×1 | |
| Brown | 1 | ×10 | ±1% |
| Red | 2 | ×100 | ±2% |
| Orange | 3 | ×1k | |
| Yellow | 4 | ×10k | |
| Green | 5 | ×100k | ±0.5% |
| Blue | 6 | ×1M | ±0.25% |
| Violet | 7 | ×10M | ±0.1% |
| Grey | 8 | | |
| White | 9 | | |
| Gold | | ×0.1 | ±5% |
| Silver | | ×0.01 | ±10% |

- **Four bands:** digit, digit, multiplier, tolerance. Yellow-violet-red-gold is $47 \times 100 = 4.7\ \text{k}\Omega$, ±5%.
- **Five bands** (precision parts): digit, digit, digit, multiplier, tolerance. Brown-black-black-red-brown is $100 \times 100 = 10\ \text{k}\Omega$, ±1%.
- **Which end is first?** The tolerance band is usually set apart or is gold/silver. When in doubt, measure with your multimeter. Honestly, many engineers measure every time; brown, red and orange look alike under warm light.

A memory aid that works: the colors run through the rainbow in order from red (2) to violet (7), with black (0) and brown (1) before it and grey (8) and white (9) after.

Surface-mount resistors use printed codes instead: **472** means 47 followed by two zeros (4.7 kΩ), **103** is 10 kΩ, and an **R** marks the decimal point (**4R7** is 4.7 Ω). Precision parts may use a 4-digit code or the EIA-96 letter code, which you look up in a table.

#### Standard Values: The E-Series

You can't buy every value. Resistors come in **preferred number series** defined by the IEC 60063 standard: **E12** (12 values per decade, historically for 10% parts), **E24** (24 values, 5%) and **E96** (96 values, 1%). The E12 values are:

1.0, 1.2, 1.5, 1.8, 2.2, 2.7, 3.3, 3.9, 4.7, 5.6, 6.8, 8.2

...times any power of ten. Each step is about 20% bigger than the last, so with 10% tolerance the ranges just touch. When your calculation says 133 Ω, you pick a neighbor: 120 Ω or 150 Ω in E12, 130 Ω in E24. For an LED resistor, round **up** (less current, safer).

The guide's `code/eseries.py` does the lookup:

```bash
python3 code/eseries.py 133
```

```text
E24    130 ohm  (-2.3% from target)
E24    150 ohm  (+12.8% from target)
```

#### Tolerance and Temperature

A ±5% 1 kΩ resistor can be anywhere from 950 to 1050 Ω. Design so your circuit works at both ends. Modern metal-film resistors are usually ±1% and drift little with temperature; carbon-film parts are cheaper and noisier. For hobby circuits, 1% metal film is the default choice and costs almost nothing extra.

#### Power Ratings

Through-hole resistors come in ¼ W (the default), ½ W, 1 W and up. Surface-mount sizes have their own ratings (larger packages handle more). Calculate $P = I^2 R$ or $V^2/R$ and stay under about half the rating. Above a watt or so, look at bigger wirewound or metal-oxide parts, and remember they get hot.

> **Try It Yourself (5 mins):** (a) Decode these four-band resistors: orange-orange-brown-gold, red-red-orange-gold, brown-black-yellow-gold. (b) Decode the five-band green-blue-black-black-brown. (c) What do the SMD codes 222 and 1R0 mean? (d) You put 5 V across a 100 Ω, ¼ W resistor. How much power does it dissipate, and is that OK?

### 12. Simulating Before You Solder

A circuit simulator lets you try ideas, watch voltages move and break things for free. It doesn't replace building, because real parts have tolerances, leakage and parasitic effects that simple models leave out. But it catches wrong math and wrong wiring in seconds.

#### The Three Worth Knowing

- **Falstad's CircuitJS** runs in a web browser with nothing to install (falstad.com/circuit). Current is drawn as moving dots and voltages as colors, which makes it the best way to build intuition. It's free and open source (GPL). Its parts are idealized, so it's a teaching tool more than a design tool.
- **LTspice** from Analog Devices is a free, full SPICE simulator for Windows and macOS, with a large library of real part models. It's the industry's everyday workhorse for analog and power circuits. On Linux, people run it under Wine.
- **ngspice** is the open-source SPICE engine. It runs from the command line, and KiCad uses it for the simulator built into its schematic editor, so you can simulate the same schematic you'll later turn into a PCB.

**SPICE** ("Simulation Program with Integrated Circuit Emphasis") came out of UC Berkeley in the 1970s, and its netlist format is still the common language of circuit simulation.

#### The Analyses You'll Use

- **Operating point (.op):** the DC voltage at every node and current in every branch. This checks dividers, bias and LED currents.
- **Transient (.tran):** voltages over time. This shows capacitor charging, 555 timers and switching.
- **AC sweep (.ac):** gain versus frequency. This draws filter curves like Figure 9.

#### A Tiny ngspice Netlist

Here is Section 9's nodal example as a SPICE netlist. Each line names a part, the two nodes it connects, and its value:

```text
* nodal example from Section 9
V1 a 0 9
V2 b 0 5
R1 a x 1k
R3 b x 3k
R2 x 0 2k
.op
.end
```

Save it as `nodal.cir` and run `ngspice -b nodal.cir`. Among the output you'll find `x` at about 5.818 V, matching the hand calculation. In CircuitJS, you'd draw the same circuit and hover over node X.

#### Quick Calculators in Python

For napkin math, a few lines of Python beat clicking. The guide's `code/rc_calc.py` prints a time constant, a charging table and a filter's cutoff (you'll meet these in Sections 13 and 25):

```bash
python3 code/rc_calc.py 10k 100n --f 1k
```

```text
R = 10 kohm, C = 100 nF
tau = RC = 1 ms
Charging toward the supply:
  after 1 tau (1 ms): 63.2%
  after 2 tau (2 ms): 86.5%
  after 3 tau (3 ms): 95.0%
  after 4 tau (4 ms): 98.2%
  after 5 tau (5 ms): 99.3%
Low-pass / high-pass cutoff fc = 1/(2*pi*R*C) = 159 Hz
At 1 kHz: low-pass passes 0.157 of the input (-16.1 dB)
```

> **Try It Yourself (10 mins):** (a) Open CircuitJS in a browser, delete the default circuit, and build Figure 4's divider. Check the tap voltage, then add a 10 kΩ load and watch it drop. (b) Run `python3 code/eseries.py --led 5 2.0 0.010` to size a resistor for a red LED at 10 mA from 5 V. What value does it pick, and what current results?

---

## Part 3: The Component Zoo

### 13. Capacitors: Types, Polarity, ESR and the RC Time Constant

If resistors set currents, **capacitors** store charge and smooth, time and filter. Nearly every board you'll see is sprinkled with them.

#### What a Capacitor Is

Two conductive plates separated by an insulator (the **dielectric**). Push current in and charge builds up on the plates, raising the voltage between them. The relationship is

$$
Q = C V
$$

where **capacitance** $C$ is measured in **farads (F)**. A farad is enormous, so real parts are in microfarads (µF), nanofarads (nF) and picofarads (pF). The water picture: a tank with a rubber membrane across the middle. Water can't pass through, but pushing it in one side stretches the membrane and pushes water out the other side, until the membrane's back-pressure equals the pump's.

Two consequences matter every day:

- **A capacitor's voltage can't change instantly.** It takes time (and current) to charge. That makes capacitors great at smoothing out bumps in a supply.
- **DC is blocked, changes pass.** Once charged, no steady current flows. Changing signals (AC) get through, more easily the faster they change.

A charged capacitor stores energy $E = \tfrac{1}{2} C V^2$. A 1000 µF capacitor at 25 V holds about 0.31 J: not much, but enough to make a big spark if shorted, and large high-voltage capacitors hold enough to injure. That's the root of the "don't open power supplies" rule.

#### The Types You'll Buy

| Type | Typical range | Polarized? | Good for |
|---|---|---|---|
| Ceramic (MLCC, disc) | 1 pF – 100 µF | No | Decoupling, timing, filtering; cheap and tiny |
| Aluminum electrolytic | 1 µF – 10,000+ µF | **Yes** | Bulk storage on power rails |
| Tantalum and polymer | 1 µF – 1000 µF | **Yes** | Compact bulk capacitance, low ESR (polymer) |
| Film | 1 nF – 10 µF | No | Audio, precise timing, stable values |

Reading markings: ceramic caps often say **104**, meaning 10 followed by four zeros, in picofarads: 100,000 pF = 100 nF = 0.1 µF. **103** is 10 nF, **105** is 1 µF. Electrolytics print their value and voltage outright, like "470 µF 16 V".

> [!WARNING]
> **Polarized capacitors have a right way round.** On an aluminum electrolytic, the stripe marks the **negative** lead, which is also the shorter one. Installed backward or run above its voltage rating, it can bulge, vent or burst. Pick a voltage rating comfortably above the circuit's highest voltage (a common rule is at least 1.5 to 2 times).

#### Real-World Imperfections

- **ESR (equivalent series resistance):** every capacitor behaves as if a small resistor sat in series with it. ESR heats the part when ripple current flows and limits how well it smooths fast spikes. Switching regulators often specify an ESR range for their output capacitors.
- **Voltage and temperature coefficients:** many small ceramic caps (dielectrics labeled X5R, X7R) lose a big chunk of their capacitance when a DC voltage is applied. A "10 µF" part on a 5 V rail may act like a few µF. Check the maker's curves for anything that matters. C0G (also written NP0) ceramics are stable but only come in small values.
- **Leakage:** electrolytics leak a little current; fine for power, bad for long timing.

#### The RC Time Constant

Charge a capacitor through a resistor and the voltage rises along an exponential curve. The speed is set by the **time constant**:

$$
\tau = R C
$$

With R in ohms and C in farads, τ is in seconds. The landmarks are worth memorizing:

- After **1τ**, the capacitor reaches **63%** of the way to the supply.
- After **5τ**, it's above **99%**: call it done.

Discharging runs the same curve in reverse: after 1τ, 37% remains. The exact formulas are $V(t) = V_s(1 - e^{-t/RC})$ charging and $V(t) = V_0 e^{-t/RC}$ discharging. Where they come from is a first-order differential equation, which the Pro Enough Guide to Differential Equations derives; for circuit work, the 63% and 5τ landmarks get you through.

![Charging and discharging curves of an RC circuit, marked in time constants](figures/fig05_rc_curve.svg)

*Figure 5. RC charging and discharging, plotted in units of τ = RC. The same two curves describe every RC delay, debounce, filter and timer in this guide.*

Worked example: 10 kΩ and 100 µF give $\tau = 10^4 \times 10^{-4} = 1\ \text{s}$. A capacitor charged through that pair reaches 63% in a second and is essentially full in five.

> **Try It Yourself (5 mins):** (a) What's the time constant of 47 kΩ and 22 µF? How long until it's about 99% charged? (b) What value is a ceramic capacitor marked 473? (c) How much energy does a 470 µF capacitor store at 12 V?

### 14. Inductors and Magnetics (in Outline)

You'll handle inductors less often than capacitors, but you need to understand them for two reasons: they're inside every switching regulator, and every coil (relay, motor, solenoid) acts like one, with consequences that destroy transistors.

#### What an Inductor Does

An inductor is a coil of wire, often around a magnetic core. Current through it builds a magnetic field, and that field stores energy. Where a capacitor resists changes in *voltage*, an inductor resists changes in *current*:

$$
V = L \frac{dI}{dt}
$$

Inductance $L$ is measured in **henries (H)**; real parts run from nanohenries to millihenries. The water picture is a heavy water wheel in the pipe: it takes effort to spin it up, and once spinning it keeps pushing water even when you try to stop the flow.

#### The Kick: Why Coils Need Flyback Diodes

The equation has a sharp edge. If you switch off the current through a coil suddenly, $dI/dt$ is huge, so the voltage is huge. Example: a 100 mH relay coil carrying 50 mA, switched off in 10 µs:

$$
V = 0.1 \times \frac{0.05}{10 \times 10^{-6}} = 500\ \text{V}
$$

That spike appears across the transistor that just turned off, and it will kill a part rated for 30 or 40 V. The fix is a **flyback diode** across the coil (Section 15), which gives the current a gentle path to circulate and die out. Every relay, motor and solenoid you drive from a transistor gets one.

#### Where Inductors Show Up

- **Switching regulators** (Section 23): the inductor is the energy bucket that lets a buck or boost converter change voltage efficiently.
- **Filters:** paired with capacitors to block high-frequency noise on power lines. **Ferrite beads** are tiny lossy inductors used the same way.
- **Transformers:** two coupled coils that change AC voltages (mains adapters, isolated supplies). Out of scope beyond knowing they exist.
- **Radio:** tuned LC circuits, which the Pro Enough Guide to Ham Radio & Emergency Communications covers.

When you pick an inductor for a regulator, the datasheet will ask for three numbers: inductance, **saturation current** (above which the core stops working and inductance collapses) and **DC resistance**. Use the regulator maker's recommended part list when one exists.

> **Try It Yourself (3 mins):** A 10 mH coil carries 200 mA. (a) How much energy does it store ($E = \tfrac{1}{2} L I^2$)? (b) If the current were interrupted in 5 µs with no flyback diode, roughly what voltage spike would appear?

### 15. Diodes: Rectifier, Schottky, Zener and Flyback

A **diode** is a one-way valve for current. Current flows easily from **anode** to **cathode** (in the direction of the symbol's arrow) and is blocked the other way, up to the diode's reverse voltage rating. On the part, a band marks the cathode.

#### Forward Voltage

A diode doesn't conduct until the forward voltage reaches a threshold, and then it holds roughly that drop:

- **Silicon diodes:** about 0.6–0.7 V at small currents, closer to 1 V at their rated current.
- **Schottky diodes:** about 0.2–0.45 V, depending on current. Less voltage lost means less heat.
- **LEDs:** 1.8 V to over 3 V depending on color (Section 16).

#### The Family

| Type | Common examples | What it's for | Watch out for |
|---|---|---|---|
| Rectifier | 1N4001–1N4007 (1 A; 50 V to 1000 V reverse) | Reverse-polarity protection, rectifying AC, flyback | Slow to switch off: fine at low frequencies |
| Small-signal | 1N4148 | Logic, clamps, steering signals | Low current rating |
| Schottky | 1N5819 class | Low-loss power paths, fast switching, reverse protection | Higher leakage, lower reverse voltage ratings |
| Zener | 1N47xx series (e.g., 5.1 V, 1 W) | Voltage references, clamps | Needs a series resistor; wastes current |

#### Common Jobs

**Reverse-polarity protection.** A diode in series with your supply input blocks current if someone connects the battery backward. A silicon diode costs you 0.7 V; a Schottky costs about 0.3 V. (A P-channel MOSFET does it with almost no loss, a trick worth looking up later.)

**Flyback (freewheeling).** Put a diode across a relay coil or motor, **reverse-biased** during normal operation: cathode to the positive supply, anode to the transistor side. When the transistor turns off, the coil's current flows around through the diode instead of spiking. You'll see this in Figure 6.

**Rectification.** Diodes turn AC into pulsating DC: one diode for half-wave, a bridge of four for full-wave. This is how every AC adapter starts, inside its certified enclosure.

**Zener regulation.** A Zener diode is designed to conduct in reverse at a specific voltage. With a series resistor it makes a simple reference:

$$
R = \frac{V_{\text{in}} - V_Z}{I_Z}
$$

From 12 V with a 5.1 V Zener at about 10 mA: $R = (12 - 5.1)/0.01 = 690\ \Omega$, so pick 680 Ω. The Zener dissipates $5.1\ \text{V} \times 10\ \text{mA} \approx 51\ \text{mW}$. Zeners are fine for references and clamps; for powering anything, use a regulator.

> **Try It Yourself (5 mins):** (a) Design a Zener reference: 9 V in, a 3.3 V Zener, about 5 mA. Calculate the exact resistor and pick an E24 value. (b) You protect a 5 V circuit from reverse polarity with a silicon diode. What voltage does the circuit actually get? With a Schottky? (c) Use your meter's diode test on a 1N4148 or 1N4001 in both directions and write down the readings.

### 16. LEDs and the Current-Limiting Resistor

LEDs are the "hello, world" of electronics and the main event of the Bench Buddy. They're diodes that emit light, so everything in Section 15 applies, plus one critical rule.

#### The Rule: Control the Current

An LED's brightness depends on **current**, not voltage, and above its forward voltage its current rises very steeply with tiny voltage changes. Connect an LED straight across a battery and it draws whatever the battery can deliver, which usually means a brief bright flash and a dead LED. **Always limit the current**, usually with a series resistor:

$$
R = \frac{V_{\text{supply}} - V_f}{I_{\text{LED}}}
$$

Typical forward voltages (check the datasheet for your part):

| Color | Typical $V_f$ |
|---|---|
| Infrared | about 1.2–1.5 V |
| Red, orange, yellow | about 1.8–2.2 V |
| Green (modern InGaN), blue, white | about 2.7–3.4 V |

A standard 5 mm indicator LED is typically rated around 20 mA continuous, and modern ones are plenty bright at 2–10 mA. Indicator LEDs at 20 mA can be uncomfortably bright.

#### Worked Examples

- **Red LED on a 3.3 V logic pin, 8 mA:** $R = (3.3 - 2.0)/0.008 = 162.5\ \Omega$. Round up to 180 Ω, giving about 7.2 mA. (Check the pin's current limit too: the Embedded guide covers GPIO current budgets.)
- **Three white LEDs in series from 12 V, 20 mA:** the string drops $3 \times 3.0 = 9.0\ \text{V}$, leaving 3.0 V for the resistor. $R = 3.0/0.02 = 150\ \Omega$, dissipating 60 mW. One resistor per *series string* is fine.
- **LEDs in parallel:** give **each LED its own resistor**. LEDs from the same bag have slightly different forward voltages, and if they share one resistor, the lowest-$V_f$ one hogs the current. The Bench Buddy uses one resistor per LED for this reason.

#### Polarity

The **anode** (+) has the longer leg; the **cathode** (−) has the shorter leg and sits next to a flat spot on the rim. Inside a clear LED, the cathode is usually the bigger, flag-shaped piece of metal (but that convention isn't universal). Your meter's diode test settles it.

#### Beyond Resistors

For high-power LEDs (hundreds of milliamps and up) a resistor wastes too much power and can't hold the current steady as the battery drains. Those use **constant-current drivers**, which are specialized switching regulators. Addressable RGB LED strips have their own driver chips and a data line, which the Embedded guide covers.

> **Try It Yourself (5 mins):** (a) Pick a resistor (E12, round up) for a green LED with $V_f = 3.1\ \text{V}$ at 10 mA from a 5 V supply. What current results? (b) Two red LEDs ($V_f = 2.0\ \text{V}$ each) in series from a 9 V battery at 15 mA: what resistor, and how much power does it dissipate?

### 17. BJTs as Switches

A logic pin can supply a few milliamps. A motor, a relay or a strip of LEDs needs far more. A **transistor** lets a small control current switch a big load current. We'll treat transistors as switches here, which covers most of what you'll build. Amplifier design is a deeper subject (see Appendix C).

#### The Bipolar Junction Transistor

A **BJT** has three legs: **base**, **collector** and **emitter**. In an **NPN** transistor, a small current flowing into the base (and out the emitter) allows a much larger current to flow from collector to emitter. The ratio is the current gain, $\beta$ or $h_{FE}$, often 100 or more for small transistors, but it varies widely between parts and with temperature.

The base-emitter junction is a diode, so the base sits about 0.7 V above the emitter when the transistor is on.

#### The Low-Side Switch

The standard way to switch a load with an NPN is **low-side**: the load connects from the positive supply to the collector, and the emitter connects to ground. When the base is driven, the transistor connects the load's bottom end to ground.

![Two low-side switches: an NPN transistor switching an LED, and a logic-level N-MOSFET switching a motor with a flyback diode](figures/fig06_transistor_switches.svg)

*Figure 6. Low-side switches. Left: an NPN BJT turns on an LED when its input goes high. Right: a logic-level N-channel MOSFET switches a 12 V motor; the flyback diode catches the coil's turn-off spike and the 100 kΩ resistor holds the gate low when nothing drives it.*

#### Designing It: Saturate on Purpose

As a switch, you want the transistor fully on, or **saturated**, so the collector-emitter voltage drops to about 0.1–0.3 V and the transistor wastes little power. The rule of thumb is to supply far more base current than the gain strictly needs, using a "forced beta" of about 10:

$$
I_B \approx \frac{I_C}{10}, \qquad R_B = \frac{V_{\text{drive}} - 0.7}{I_B}
$$

Example (Figure 6, left): the LED branch takes about 8.5 mA. Forced beta of 10 asks for 0.85 mA of base current from a 5 V logic signal: $R_B = (5 - 0.7)/0.00085 \approx 5.1\ \text{k}\Omega$. The figure uses 4.7 kΩ, which gives about 0.9 mA: comfortably saturated.

Common small NPNs like the 2N2222 and 2N3904 handle a few hundred milliamps at most (the 2N2222 family is typically rated around 600 mA). For anything bigger, use a MOSFET.

#### Why BJTs Are Fading for Switching

BJTs need a continuous base current to stay on, and the 0.1–0.3 V saturation voltage times the load current turns into heat. MOSFETs (next section) need almost no steady gate current and can have far lower losses. BJTs remain great for small signals, cheap indicator drivers, and amplifiers.

> **Try It Yourself (5 mins):** A relay coil needs 100 mA and you want to switch it with an NPN from a 3.3 V pin. (a) Using a forced beta of 10, what base current and base resistor do you need? Pick an E24 value. (b) What else must you add across the relay coil, and which way round?

### 18. MOSFETs and Low-Side Switching

The **MOSFET** (metal-oxide-semiconductor field-effect transistor) is the workhorse switch of modern electronics. Your laptop charger, phone and every motor driver are full of them.

#### How It Differs from a BJT

A MOSFET has a **gate**, a **drain** and a **source**. The gate is insulated from the rest, so it's controlled by **voltage**, not current: apply enough voltage from gate to source and a channel opens between drain and source. Once the gate is charged, essentially no current flows into it (it draws a short burst while switching, because the gate behaves like a small capacitor).

When on, the channel acts like a small resistor, $R_{DS(on)}$. Power lost in the switch is

$$
P = I^2 R_{DS(on)}
$$

#### The Two Numbers That Trip Everyone Up

- **$V_{GS(th)}$, the threshold voltage**, is where the MOSFET *barely starts* to conduct (the datasheet tests it at a tiny current like 250 µA). It is **not** the voltage at which the MOSFET is fully on. A part with a 2 V threshold may still be a poor switch at 3 V.
- **$R_{DS(on)}$ is specified at a particular $V_{GS}$.** That's the number to read. A **logic-level MOSFET** has its $R_{DS(on)}$ specified at a gate voltage your logic can supply, like 4.5 V, 4 V or even 2.5 V.

Real numbers make it concrete. The **IRLZ44N** (a popular logic-level TO-220 part, 55 V) lists a maximum $R_{DS(on)}$ of 0.022 Ω at $V_{GS} = 10\ \text{V}$, 0.025 Ω at 5 V and 0.035 Ω at 4 V, with a threshold between 1 and 2 V. The tiny **2N7000** (TO-92, 60 V, 200 mA) is around 5 Ω at 4.5 V. The popular **IRFZ44N** (no "L") is specified only at 10 V: driven from 3.3 V or 5 V logic it may only half turn on and get hot. That one letter matters.

#### Low-Side Switching a Load

The MOSFET in Figure 6 (right) shows the recipe:

1. **Load from + supply to drain; source to ground.** The load can run at a higher voltage (12 V here) than the logic, as long as the grounds are shared.
2. **Gate resistor** (about 100 Ω) between the logic pin and the gate, to tame the current spike as the gate charges and to damp ringing.
3. **Pull-down resistor** (10–100 kΩ) from gate to ground, so the MOSFET stays off when the logic pin is floating during reset or power-up.
4. **Flyback diode** across any inductive load (motor, relay, solenoid). LED strips don't need one.

Worked example: a 12 V LED strip drawing 2 A through an IRLZ44N driven at 5 V. $P = 2^2 \times 0.025 = 0.1\ \text{W}$: it barely gets warm, no heatsink needed. The same 2 A through a 2N7000 is impossible: it's rated for 200 mA.

#### High-Side Switching in One Paragraph

Sometimes the load must keep its ground connection and you need to switch the positive side instead. That's a **high-side switch**, usually a P-channel MOSFET (whose gate must be pulled *below* its source to turn on) or a dedicated load-switch chip. It's a little trickier; start with low-side unless you have a reason.

> **Try It Yourself (5 mins):** (a) An IRLZ44N switches 3 A with a 4 V gate drive. Using the datasheet's 0.035 Ω maximum, how much power does it dissipate? (b) The 2N7000 in the Bench Buddy switches 40 mA with a worst-case $R_{DS(on)}$ of 5.3 Ω. How much voltage does it drop and how much power does it waste? (c) Why does Figure 6 include the 100 kΩ resistor?

### 19. Op-Amps and Comparators in Outline

An **operational amplifier** (op-amp) is a high-gain amplifier in a chip with two inputs, inverting (−) and non-inverting (+), and one output. It amplifies the *difference* between the inputs by an enormous factor (often 100,000 or more). That sounds unusable until you add feedback, and then it becomes the most versatile building block in analog electronics.

#### Three Configurations Worth Knowing

![Three op-amp circuits: comparator, unity-gain buffer and non-inverting amplifier](figures/fig07_opamps.svg)

*Figure 7. Three circuits that cover most beginner needs. Left: a comparator. Middle: a buffer. Right: a non-inverting amplifier with gain set by two resistors.*

**Comparator (no feedback).** With no feedback, the huge gain slams the output to one rail or the other: high when $V_+ > V_-$, low otherwise. It answers "is this voltage above that one?" Use a dedicated **comparator** chip like the LM393 for this job: it switches faster and cleaner than an op-amp, and many comparators (including the LM393) have an **open-collector output** that can only pull low, so you add a **pull-up resistor** to get a high level. The Bench Buddy's light detector is exactly this.

**Buffer (voltage follower).** Connect the output straight back to the − input. The output copies the input voltage but can supply current, while the input draws almost none. It's the fix for the divider-loading problem from Section 8.

**Non-inverting amplifier.** Feed back a fraction of the output through a divider ($R_f$ and $R_g$). The gain is

$$
G = 1 + \frac{R_f}{R_g}
$$

With $R_f = 10\ \text{k}\Omega$ and $R_g = 1\ \text{k}\Omega$ the gain is 11: a 0.2 V sensor signal becomes 2.2 V.

The two "golden rules" for op-amps with negative feedback: the inputs draw no current, and the output does whatever it takes to make the two inputs equal. Those two sentences let you analyze most op-amp circuits by hand.

#### Hysteresis: Making Comparators Decisive

A slowly changing input (like dusk falling) wobbles across the threshold, and noise makes a plain comparator chatter on and off rapidly. The fix is **hysteresis**: a resistor from the output back to the + input (positive feedback). When the output goes high, it nudges the threshold up; when it goes low, it nudges it down. The input must cross a small *window* to flip the output, so it switches once, cleanly. Section 33 calculates the window for the Bench Buddy.

#### Real-Op-Amp Gotchas

- **Rail-to-rail or not:** many older op-amps can't swing their output (or accept inputs) all the way to the supply rails. On a single 5 V or 3.3 V supply, choose a part labeled rail-to-rail input/output.
- **Supply range:** check that it runs at your voltage. Some classics need ±12 V or more.
- **Decoupling:** a 100 nF capacitor from each supply pin to ground, close to the chip (Section 25).
- **Unused sections:** dual and quad parts have spare amplifiers. Tie their inputs to a defined voltage so they don't oscillate and waste power.

> **Try It Yourself (5 mins):** (a) Design a non-inverting amplifier with a gain of about 5 using E12 resistors. What's the exact gain of your choice? (b) A comparator has 2.5 V on its − input. What does the output do as the + input rises from 2.0 V to 3.0 V? (c) Why does an LM393's output need a pull-up resistor?

### 20. Relays and Optocouplers

Sometimes you need to switch something that must stay *electrically separate* from your circuit: a different supply, a noisy motor system, or (handled by certified modules or an electrician) a mains-powered appliance. Two parts provide that isolation.

#### Relays

A **relay** is an electrically operated switch: current through a coil pulls a metal armature that opens or closes contacts. The contacts are completely isolated from the coil. Terms you'll see:

- **COM, NO, NC:** the common contact, normally-open (connects to COM when energized) and normally-closed (connects when *not* energized).
- **Coil voltage and resistance:** a 5 V relay with a 70 Ω coil draws $5/70 \approx 71\ \text{mA}$, about 0.36 W. That's too much for a logic pin, so drive it with a transistor (Section 17 or 18).
- **Contact rating:** the maximum voltage and current the contacts can switch, which can differ for AC and DC. DC is harder to switch because the arc doesn't extinguish itself.

Relays are slow (milliseconds), click, wear out mechanically, and **need a flyback diode** across the coil. Ready-made relay modules include the transistor and diode. For switching DC loads silently and fast, a MOSFET is usually better.

#### Optocouplers

An **optocoupler** (opto-isolator) puts an LED and a phototransistor in one sealed package. Current through the LED makes light that turns on the phototransistor on the other side, with no electrical connection between the two. Optocouplers isolate signals between circuits with different grounds and protect a microcontroller from a noisy or high-voltage side.

The key spec is **current transfer ratio (CTR)**: output current divided by LED current. The common PC817, for example, is specified with a CTR between 50% and 600% depending on grade, so 5 mA into the LED gives somewhere from 2.5 mA to 30 mA of available output current. Design for the low end.

Driving the LED side is the same LED-resistor math. An opto LED typically drops about 1.2 V, so from a 3.3 V pin at 5 mA: $R = (3.3 - 1.2)/0.005 = 420\ \Omega$; pick 390 or 470 Ω.

#### Solid-State Relays in a Line

A **solid-state relay** (SSR) combines an optocoupler with a power semiconductor: silent, fast, no wear. They're made specifically for AC or DC loads, need heatsinking at higher currents, and leak a little current when "off."

> **Try It Yourself (5 mins):** (a) A 12 V relay has a 400 Ω coil. What coil current and power does it need? Could a 2N7000 switch it? (b) Size the LED resistor for an optocoupler (LED $V_f = 1.2\ \text{V}$) driven from a 5 V pin at about 10 mA, using an E12 value.

---

## Part 4: Power, Signals and Building for Real

### 21. AC vs DC: Frequency, Peak and RMS

So far everything has been **DC** (direct current): a steady voltage, like a battery. Many signals and all wall power are **AC** (alternating current): the voltage swings back and forth. Even inside a "DC" gadget, the signals you'll look at on an oscilloscope (clocks, PWM, audio, ripple) are changing voltages, so you need the vocabulary.

#### Describing a Wave

![A 10 V peak sine wave showing peak, peak-to-peak, RMS and the period](figures/fig08_sine_rms.svg)

*Figure 8. Four ways to describe one sine wave: peak (10 V), peak-to-peak (20 V), RMS (7.07 V) and period. Always say which one you mean.*

- **Frequency** $f$ is cycles per second, in **hertz (Hz)**. **Period** $T = 1/f$. Mains power is 60 Hz in North America and 50 Hz in much of the rest of the world; a 1 kHz tone repeats every millisecond.
- **Peak** ($V_p$): the maximum, measured from zero.
- **Peak-to-peak** ($V_{pp}$): from the lowest point to the highest. For a symmetric sine, $V_{pp} = 2V_p$.
- **RMS** (root mean square): the DC voltage that would heat a resistor equally. For a sine wave:

$$
V_{\text{RMS}} = \frac{V_p}{\sqrt{2}} \approx 0.707\, V_p
$$

When people quote mains as "120 V," they mean RMS. Its peak is $120 \times \sqrt{2} \approx 170\ \text{V}$, which is one more reason mains stays out of scope.

RMS matters because power calculations use it: $P = V_{\text{RMS}}^2/R$. For non-sine waves the $\sqrt{2}$ shortcut doesn't apply. A square wave switching between 0 and 5 V with a 50% duty cycle averages 2.5 V but has an RMS of $5 \times \sqrt{0.5} \approx 3.54\ \text{V}$. That's why "True RMS" meters exist: cheaper meters assume a sine and misread anything else.

#### DC Offset and Coupling

Many real signals are AC riding on DC: a 1 V audio wiggle sitting on 2.5 V, or ripple on a 5 V supply. A series capacitor **blocks the DC and passes the AC** ("AC coupling"). Your oscilloscope has a switch for exactly that (Section 26).

#### Where the Math Lives

Sine waves, phase and frequency are trigonometry: $v(t) = V_p \sin(2\pi f t)$. The Pro Enough Guide to Trigonometry covers the sine function and phase; capacitors and inductors in AC circuits lead to *impedance*, which is where electronics meets complex numbers. You won't need impedance for this guide beyond the filter formula in Section 25.

> **Try It Yourself (5 mins):** (a) What's the period of a 2 kHz signal? (b) A signal generator outputs a 3.3 V peak-to-peak sine centered on 0 V. What are its peak and RMS values? (c) A PWM signal switches between 0 V and 12 V at 25% duty. What's its average, and what's its RMS?

### 22. Batteries: Chemistry, Capacity, C-Rate and Lithium Safety

Batteries free a project from the wall. They also bring the most energetic hazard on your bench. Understand both sides.

#### The Chemistries You'll Meet

| Chemistry | Nominal cell voltage | Full / empty (approx.) | Rechargeable? | Notes |
|---|---|---|---|---|
| Alkaline (AA, AAA, 9 V) | 1.5 V | 1.6 V / about 0.9–1.0 V | No | Cheap, safe, voltage sags steadily |
| NiMH | 1.2 V | about 1.4 V / 1.0 V | Yes | Safe, rechargeable AA replacements |
| Lithium-ion (18650, pouch "LiPo") | 3.6–3.7 V | 4.2 V / about 2.5–3.0 V | Yes | High energy; **needs protection** |
| Lithium iron phosphate (LiFePO4) | 3.2 V | 3.6 V / about 2.5 V | Yes | Safer chemistry, long cycle life, less energy |
| Sealed lead-acid | 2.0 V per cell (12 V = 6 cells) | | Yes | Heavy, cheap, used for backup power |
| Lithium coin (CR2032) | 3.0 V | | No | Tiny currents only; keep away from children |

Always check the specific cell's datasheet: cutoff voltages vary between makers.

#### Capacity, Energy and C-Rate

- **Capacity** is in **mAh** or **Ah**: a 2500 mAh cell can, in principle, deliver 2500 mA for one hour or 250 mA for ten. In practice, capacity shrinks at high currents and in the cold.
- **Energy** is capacity times nominal voltage: $2.5\ \text{Ah} \times 3.6\ \text{V} = 9\ \text{Wh}$.
- **C-rate** expresses current relative to capacity: **1C** for a 2500 mAh cell is 2.5 A; **0.5C** is 1.25 A. Datasheets give maximum charge and discharge rates in C. Many cylindrical Li-ion cells are charged at 0.5C or less for long life.

**Runtime estimate:** usable capacity divided by average current. Use maybe 80% of rated capacity, since you won't fully drain the cell, and account for converter efficiency (Section 35 does this carefully).

#### Series and Parallel Packs

- **Series** adds voltage: two 3.7 V cells make a "2S" 7.4 V pack with the same mAh.
- **Parallel** adds capacity: two 2500 mAh cells make 5000 mAh at the same voltage.
- Cells in a pack must match (same model, age and charge state), and series packs need **balancing** so no single cell is overcharged. Never connect cells in parallel at different voltages: the high one dumps current into the low one.

#### Lithium Protection and Charging

A bare lithium-ion cell must never be overcharged, overdischarged or shorted. That's the job of a **protection circuit module (PCM)**: a small board (often a DW01A-style protection chip plus a dual MOSFET) that disconnects the cell on:

- **Overcharge** (typically around 4.3 V),
- **Overdischarge** (often around 2.4–2.5 V on cheap modules: that's a last-ditch limit, not a healthy cutoff),
- **Overcurrent and short circuit.**

**Charging** lithium cells uses a **CC/CV** profile: constant current until the cell reaches 4.2 V, then constant voltage while the current tapers, ending when it falls to a fraction (often one-tenth) of the set current. Charger chips like the TP4056 do this for a single cell. Popular hobby modules combine a TP4056 charger with a protection circuit on one board; its programming resistor sets the charge current (1.2 kΩ gives about 1 A).

> [!WARNING]
> **Lithium cells are the most dangerous thing in this guide.** Use cells from reputable sources (counterfeit "9900 mAh" 18650s are common and unsafe), protected cells or a protection board, and a charger made for the chemistry. Charge on a non-flammable surface where you can see it, never unattended overnight. Stop using any cell that is swollen, dented, punctured, leaking, hot or smells odd. Store cells partly charged, terminals covered, away from metal. Recycle them at a battery drop-off or household hazardous waste site with the terminals taped. If a cell vents or catches fire, get away from it and call emergency services.

> **Try It Yourself (5 mins):** You build a 2S pack from two 3000 mAh, 3.7 V cells. (a) What are its nominal voltage, fully charged voltage, capacity and energy in Wh? (b) At a steady 500 mA, how long would it ideally run? (c) What's 0.5C for this pack?

### 23. Voltage Regulators: Linear vs Switching

Batteries sag as they discharge, wall adapters vary, and chips want a steady 5 V or 3.3 V. A **voltage regulator** turns a messy input into a stable output. There are two families, and choosing between them is mostly about heat.

#### Linear Regulators

A **linear regulator** is a smart, self-adjusting resistor in series with the load: it drops whatever voltage is needed to keep the output fixed. Classics: the 7805 (5 V, needs about 2 V of headroom) and the LM317 (adjustable). **LDOs** (low-dropout regulators) do the same with much less headroom, often a few hundred millivolts.

The catch is that the dropped voltage times the current becomes heat:

$$
P_{\text{loss}} = (V_{\text{in}} - V_{\text{out}}) \times I_{\text{load}}, \qquad
\eta = \frac{V_{\text{out}}}{V_{\text{in}}}
$$

Example: 12 V in, 5 V out at 500 mA loses $7 \times 0.5 = 3.5\ \text{W}$, for an efficiency of 42%. A TO-220 regulator with no heatsink has a junction-to-ambient thermal resistance of roughly 50–65 °C/W, so 3.5 W would heat it by around 200 °C above room temperature. It would hit its thermal shutdown long before. With a 9 V input at 100 mA, the loss is only 0.4 W (about a 25 °C rise): fine.

**Temperature rise** estimates are just $\Delta T = P \times \theta_{JA}$. Learn that one; it applies to every part that gets warm.

Linear regulators shine when the voltage difference is small or the current is low, and when you want a clean, quiet output for analog circuits or sensors.

#### Switching Regulators

A **switching regulator** (switch-mode, or SMPS) chops the input with a transistor switching at hundreds of kilohertz to a few megahertz, stores energy in an inductor, and smooths the result with capacitors. Because the switch is either fully on or fully off, little power is wasted: 80–95% efficiency is typical.

- **Buck** converters step **down** (12 V to 5 V).
- **Boost** converters step **up** (a 3.7 V lithium cell to 5 V).
- **Buck-boost** converters do either, useful when a battery's voltage crosses the output voltage as it drains.

For the 12 V to 5 V at 500 mA example, a 90%-efficient buck draws only about $2.5\ \text{W} / 0.9 \div 12\ \text{V} \approx 0.23\ \text{A}$ from the input and wastes about 0.28 W.

The costs: switching noise (ripple and radio-frequency emissions), more parts, and layout sensitivity. Beginners should start with **pre-built modules** (common boost modules built on chips like the MT3608, and buck modules) or a regulator maker's reference design followed exactly.

```mermaid
flowchart TD
  A{"Is the input always above the output?"} -->|"No, it crosses or is below"| B["Boost or buck-boost (switching)"]
  A -->|"Yes"| C{"Loss = (Vin - Vout) x I. Over about 0.5 W?"}
  C -->|"Yes"| D["Buck (switching)"]
  C -->|"No"| E{"Is the headroom under about 2 V?"}
  E -->|"Yes"| F["LDO linear regulator"]
  E -->|"No"| G["Any linear regulator"]
```

#### Things Every Regulator Needs

- **Input and output capacitors** of the type and value its datasheet specifies. Some LDOs oscillate with the wrong capacitor ESR.
- **Respect for dropout:** below the minimum input voltage, the output sags with the input.
- **A thermal check** using the formula above.

> **Try It Yourself (5 mins):** A 9 V battery powers a 3.3 V circuit drawing 50 mA. (a) With a linear regulator, how much power is wasted and what is the efficiency? What current does the battery supply? (b) With an 85%-efficient buck converter, what current does the battery supply? (c) If the linear regulator's $\theta_{JA}$ is 60 °C/W, how much does it heat up?

### 24. Power Supplies and USB-C Power

Where does a project's power come from? For learning and prototypes, nearly always from one of three safe sources: batteries, a bench supply or a certified adapter, increasingly over USB-C.

#### The Bench Supply: Constant Voltage and Constant Current

A lab bench supply has two knobs. **Voltage** sets the output; **current limit** sets the most it will deliver. In normal use it runs in **constant-voltage (CV)** mode. If your circuit tries to draw more than the limit, the supply switches to **constant-current (CC)** mode and lowers its voltage to hold the current at the limit. A CC light coming on when you power a new circuit is a wiring mistake caught before it became smoke.

The habit: **set the current limit just above what the circuit should draw**, then power up and watch.

#### Wall Adapters

"Wall warts" and laptop bricks are fine for projects as long as they're **certified** (look for a recognized safety mark from a testing lab) and you respect their ratings: voltage, maximum current and connector polarity. Barrel jacks have center-positive and center-negative versions; the label shows which. A 12 V, 2 A adapter can supply up to 2 A: your circuit takes what it needs.

#### USB Power, Briefly

USB is the most convenient 5 V source in the world, with rules about how much you can take:

- **Legacy USB ports** supply 5 V and are specified for modest currents (500 mA for USB 2.0, 900 mA for USB 3.x) unless the device negotiates more. Chargers often supply more without asking.
- **USB-C without negotiation** supplies 5 V, and the source advertises whether it can deliver default USB current, 1.5 A or 3 A, through resistors on the **CC** (configuration channel) pins.
- **USB Power Delivery (USB PD)** lets a device negotiate higher voltages. In the **Standard Power Range**, fixed voltages are 5, 9, 15 and 20 V, up to 3 A with ordinary cables and up to 5 A (100 W at 20 V) with a 5 A-rated, electronically marked cable. **Extended Power Range** (USB PD 3.1) adds 28, 36 and 48 V for up to 240 W with EPR-rated cables. **PPS** (programmable power supply) lets the device request voltage in fine steps, which fast phone charging uses.

> [!IMPORTANT]
> **A bare USB-C socket gives you nothing from a USB-C charger.** A USB-C source only turns on its 5 V output when it sees a device's pull-down resistors on the CC pins: a **5.1 kΩ resistor from each of CC1 and CC2 to ground**. Good breakout boards include them. If your homemade USB-C input works with a USB-A-to-C cable but stays dead with a C-to-C cable, the missing 5.1 kΩ resistors are why.

Small **USB PD "trigger" boards** negotiate a chosen voltage (say 12 V or 20 V) from a PD charger and present it on two pads: a handy, safe bench power source for projects.

#### Grounds, Noise and Shared Supplies

When two powered things connect (a USB-powered microcontroller and a 12 V motor supply), **connect their grounds**. Without a common reference, a signal from one means nothing to the other. And keep heavy load currents off the ground path your sensitive signals use: a motor's return current flowing through a thin shared wire can make a sensor reading jump.

> **Try It Yourself (5 mins):** (a) A USB PD charger offers 20 V at 3 A. How many watts is that? (b) A laptop wants 65 W at 20 V. What current is that, and why might it need a 5 A cable? (c) Your bench supply is set to 5 V with a 50 mA limit, and the CC light comes on when you connect your circuit. List two things to check.

### 25. Filters and Decoupling

Electronics is noisy: switching regulators ripple, motors spark, PWM signals are square. Two tiny circuits tame most of it.

#### The RC Low-Pass Filter

Put a resistor in series and a capacitor to ground, and take the output across the capacitor. Slow signals pass; fast ones get shunted to ground through the capacitor. The **cutoff frequency**, where the output has dropped to about 70.7% (−3 dB), is

$$
f_c = \frac{1}{2\pi R C}
$$

Swap the parts (capacitor in series, resistor to ground) and you get a **high-pass** filter that blocks slow changes and DC and passes fast ones: that's AC coupling from Section 21.

![Frequency response of RC low-pass and high-pass filters with a 159 Hz cutoff](figures/fig09_rc_filter_bode.svg)

*Figure 9. Gain versus frequency for an RC filter with R = 10 kΩ and C = 100 nF ($f_c \approx 159\ \text{Hz}$). Above the cutoff, the low-pass output falls by 20 dB (a factor of 10) for every tenfold rise in frequency.*

Decibels, briefly: a voltage ratio in dB is $20\log_{10}(V_{\text{out}}/V_{\text{in}})$. −3 dB is 0.707×, −20 dB is 0.1×, −40 dB is 0.01×. Far above the cutoff, a single RC low-pass passes roughly $f_c/f$ of the input.

**Classic use: turning PWM into a steady voltage.** A 1 kHz PWM signal averaged by a low-pass with $f_c = 10\ \text{Hz}$ becomes a DC level proportional to the duty cycle, with the 1 kHz ripple cut to about 1%. Choose R = 10 kΩ, and $C = 1/(2\pi \times 10 \times 10^4) \approx 1.6\ \mu\text{F}$; a 1.5 µF part gives $f_c \approx 10.6\ \text{Hz}$. The trade-off is speed: the output takes several time constants (here $\tau = 15\ \text{ms}$) to settle after the duty changes.

#### Decoupling (Bypass) Capacitors

Every digital chip draws current in sharp spikes as its transistors switch. The supply wire's inductance can't deliver those spikes instantly, so the voltage at the chip's pin dips and rings, and the noise spreads to everything else on the rail. A **decoupling capacitor** next to the chip supplies the spikes locally.

The rule that never fails a beginner:

- **One 100 nF ceramic capacitor per IC power pin**, placed as close to the pin as possible, with a short path to ground.
- **One bulk capacitor** (10–100 µF electrolytic or ceramic) where power enters the board or near a heavy load.

Short leads matter more than exact values: a decoupling capacitor at the end of 10 cm of wire does very little. Many mystery resets and flaky readings disappear when the decoupling is fixed.

> **Try It Yourself (5 mins):** (a) What's the cutoff of an RC low-pass with 4.7 kΩ and 10 nF? (b) Design a low-pass with $f_c \approx 1\ \text{kHz}$ using a 10 kΩ resistor: which capacitor (E12 value) do you need, and what's the actual cutoff? (c) Using the far-above-cutoff rule, roughly what fraction of a 10 kHz signal passes your filter from (b)?

### 26. The Oscilloscope

A multimeter gives you one number. An **oscilloscope** draws voltage against time, so you can *see* a PWM signal's duty cycle, a switch bouncing, a regulator rippling, or a 555 running at the wrong speed. Once you've used one, debugging without it feels like working in the dark.

#### Reading the Screen

![An oscilloscope screen showing a 5 V, 1 kHz, 30% duty square wave at 1 V/div and 0.2 ms/div](figures/fig11_scope_screen.svg)

*Figure 10. A typical scope display. The grid is divided into divisions; the vertical scale (V/div) and horizontal scale (time/div) turn divisions into volts and seconds. This trace is a 5 V square wave with a 1 ms period (1 kHz), high for 30% of each cycle.*

- **Volts per division (V/div):** the vertical scale. At 1 V/div, a trace five divisions tall is 5 V.
- **Time per division (s/div):** the horizontal scale. At 0.2 ms/div, five divisions span 1 ms.
- **Position knobs** slide the trace up, down, left and right.
- **Coupling:** **DC** shows the true voltage including any offset; **AC** removes the DC part so you can magnify small ripple riding on a supply.
- **Measurements menu:** modern digital scopes compute frequency, period, duty cycle, peak-to-peak, RMS and more. Use them, but check they make sense against the grid.

#### Triggering: Making the Picture Stand Still

A repeating signal only looks steady if each sweep starts at the same point in the wave. The **trigger** sets that point: "start drawing when the signal crosses 2.5 V going up" (rising-edge trigger at 2.5 V). If your trace is a smeared blur, the trigger level is probably outside the signal's range. Hit **Auto set** to get started, then adjust.

**Single-shot** mode captures one event and freezes it: perfect for a button press, a power-up glitch, or the first moments after a reset.

#### Probes and the 10× Setting

Most scope probes have a **1×/10× switch**. At **10×** the probe divides the signal by ten and loads your circuit far less (about 10 MΩ and a few picofarads, versus much more capacitance at 1×). It also has much more bandwidth. **Use 10× by default**, and make sure the scope's channel setting matches the probe switch, or every reading will be off by a factor of ten.

New probes need **compensating**: clip it to the scope's square-wave calibration terminal and adjust the small screw on the probe until the square corners look square, without overshoot or rounding.

#### The Ground Clip Hazard

On a typical bench scope powered from the wall, **every probe's ground clip is connected to earth ground** through the scope's power cord. Clip it to anything that isn't at earth potential and you've created a short circuit through the scope. For battery and USB-powered circuits referenced to their own ground, this is usually harmless, but on circuits connected to anything else it can blow traces, damage the scope, or worse. Rules:

- Only clip ground leads to the circuit's ground.
- All ground clips on a scope are connected to each other. Never put two ground clips on different points.
- Never probe mains circuits. (Professionals use differential probes and isolated instruments for that; it's out of scope.)

#### Bandwidth and Choosing One

A scope's **bandwidth** is the frequency where it reads a sine wave about 30% low (−3 dB). A rough guide to the fastest edge it can show is a rise time of about $0.35/\text{bandwidth}$: a 100 MHz scope shows edges down to about 3.5 ns. For audio, PWM, 555 timers and microcontroller signals, 50–100 MHz is plenty. A two- or four-channel entry-level digital scope costs a few hundred dollars; USB scopes and handheld units are cheaper alternatives, with smaller screens and fewer features.

> **Try It Yourself (5 mins):** Using Figure 10's settings (1 V/div, 0.2 ms/div): (a) a trace spans 3.3 divisions vertically; what's its amplitude? (b) Another trace repeats every 2.5 divisions; what's its frequency? (c) You measure 0.5 V on a 5 V rail with the probe set to 10× but the scope channel set to 1×. What's really there?

### 27. The 555 Timer: A Classic First Chip

The **555** is a timer chip from 1972 that's still in production, in enormous numbers, because it does one thing simply: turn resistors and a capacitor into precise delays and oscillations. It's the perfect first integrated circuit to understand, and the Bench Buddy uses one.

#### What's Inside, in Plain Words

Two comparators watch the voltage on the timing capacitor: one trips at **two-thirds** of the supply (the THRESHOLD pin, pin 6), the other at **one-third** (the TRIGGER pin, pin 2). They set and reset an internal flip-flop, which drives the OUTPUT (pin 3) and a DISCHARGE transistor (pin 7) that empties the capacitor. RESET (pin 4) forces the output low whenever it's pulled low; CONTROL (pin 5) gives access to the internal two-thirds reference and usually gets a 10 nF capacitor to ground for stability.

#### Astable Mode: A Free-Running Oscillator

![Classic 555 astable circuit driving an LED](figures/fig10_555_astable.svg)

*Figure 11. The classic 555 astable. The capacitor charges through RA and RB and discharges through RB alone, so the output is high a little longer than it's low.*

The capacitor charges through $R_A + R_B$ until it reaches ⅔ of the supply, then the discharge pin empties it through $R_B$ until it falls to ⅓, and the cycle repeats:

$$
\begin{aligned}
t_{\text{high}} &= 0.693\,(R_A + R_B)\,C \\
t_{\text{low}} &= 0.693\,R_B\,C \\
f &= \frac{1.44}{(R_A + 2R_B)\,C}
\end{aligned}
$$

The 0.693 is $\ln 2$, from the RC curve between the ⅓ and ⅔ points. Notice the frequency doesn't depend on the supply voltage: that's the 555's charm.

**Worked example (an LED blinker):** $R_A = 10\ \text{k}\Omega$, $R_B = 68\ \text{k}\Omega$, $C = 10\ \mu\text{F}$. Then $t_{\text{high}} = 0.693 \times 78\text{k} \times 10\mu \approx 0.54\ \text{s}$, $t_{\text{low}} \approx 0.47\ \text{s}$, and $f \approx 0.99\ \text{Hz}$: about one blink a second.

**Duty cycle** in this basic circuit is always above 50%, because the high time includes $R_A$. The Bench Buddy uses a common modification, with two diodes and a potentiometer, that separates the charge and discharge paths so the duty can sweep from nearly 0% to nearly 100% at a nearly constant frequency. That's how you dim an LED.

#### Monostable Mode: A One-Shot

In monostable mode, a low pulse on TRIGGER makes the output go high for a fixed time $t = 1.1\,R C$, then return low. With 100 kΩ and 10 µF that's 1.1 s: a "keep the light on a moment after the button is released" timer.

#### Bipolar vs CMOS

- The original bipolar **NE555** runs from about 4.5 V to 16 V, draws a few milliamps even when idle, and its output can source or sink up to about 200 mA. It also puts noisy current spikes on the supply when it switches, so decouple it well.
- **CMOS versions** like the **TLC555** (and similar parts from other makers) run down to about 2 V and draw well under a milliamp, making them the right choice for battery projects. Their output can't drive as much current, which is fine when it drives a MOSFET gate.

> **Try It Yourself (10 mins):** (a) For a 555 astable with $R_A = 1\ \text{k}\Omega$, $R_B = 4.7\ \text{k}\Omega$ and $C = 100\ \text{nF}$, compute the frequency and the duty cycle. (b) In monostable mode, what capacitor gives about a 5-second pulse with a 470 kΩ resistor? Pick a standard value. (c) Build Figure 11 on your breadboard with the blinker values above and time ten blinks with your phone's stopwatch.

### 28. Reading Datasheets

Every part's truth lives in its **datasheet**, the manufacturer's document of what the part does, what it can survive, and how to use it. Datasheets are long and dense, but you rarely need all of it. Here's how to read one like an engineer.

#### The Reading Order

```mermaid
flowchart TD
  A["Page 1: features and description"] --> B["Absolute maximum ratings"]
  B --> C["Recommended operating conditions"]
  C --> D["Electrical characteristics: min, typ, max"]
  D --> E["Typical performance graphs"]
  E --> F["Pinout and package"]
  F --> G["Application circuit and layout notes"]
```

1. **Page one** tells you what the part is for and its headline specs. Decide here whether it's even the right part.
2. **Absolute maximum ratings** are the limits beyond which the part *may be damaged*. They are **not** operating conditions. A MOSFET rated "VDS 60 V absolute maximum" should never see 60 V in normal use.
3. **Recommended operating conditions** are where the part is guaranteed to work as specified. **Design inside these.**
4. **Electrical characteristics** list parameters with **min, typ and max** columns and the **test conditions** for each. Design for min and max. "Typical" is what an average part does on a good day at 25 °C.
5. **Graphs** show how things change with temperature, voltage and current. Read the axes and conditions carefully.
6. **Pinout and package drawings**: pin 1 marking, which view (top or bottom), physical dimensions. Many "it doesn't work" stories end with "the pinout was the bottom view."
7. **Application information**: reference circuits and layout advice. For regulators and anything switching, follow it closely; the people who designed the chip wrote it.

#### Absolute Max vs Recommended: An Example

A logic-level MOSFET might list $V_{GS}$ absolute maximum as ±20 V, and specify its $R_{DS(on)}$ at $V_{GS}$ = 4.5 V and 10 V. Reading this correctly: you may drive the gate anywhere from 4.5 V to 10 V and get the stated on-resistance; you must never exceed 20 V on the gate, even briefly; and the datasheet makes *no promise* about $R_{DS(on)}$ at 3.3 V. If your microcontroller runs at 3.3 V, find a part specified at 2.5 V or 3.3 V.

#### Derating

Engineers keep parts well inside their ratings to improve reliability: running a capacitor at no more than half to two-thirds of its voltage rating, a resistor at half its power rating, a semiconductor well below its maximum temperature. Heat is the great shortener of component lives.

#### Where to Get Them

Always download datasheets from the **manufacturer** or a major distributor. Datasheet aggregator sites sometimes host old revisions. When many companies make the "same" part (2N7000, LM393, 555), their datasheets differ slightly, so read the one for the part you actually bought.

> **Try It Yourself (10 mins):** Download the 2N7000 datasheet from onsemi's site. Find (a) the absolute maximum drain-source voltage, (b) the maximum continuous drain current, (c) the maximum $R_{DS(on)}$ at $V_{GS} = 4.5\ \text{V}$ and its test current, and (d) the range of $V_{GS(th)}$. Then decide: is the 2N7000 a sensible choice to switch 40 mA of LEDs from a 5 V signal?

### 29. Soldering: Iron, Joints and Desoldering

Soldering joins metal parts with a molten alloy that wets both surfaces and freezes into a conductive, mechanical bond. It's a hand skill, and like any hand skill it takes an evening of practice to stop being awkward and a few weeks to become automatic.

#### The Gear

- **A temperature-controlled iron** with a chisel or conical tip. Chisel tips transfer heat better and suit most through-hole work.
- **Solder:** thin (0.5–0.8 mm) rosin-core wire. Two families:
  - **Leaded (Sn63/Pb37):** melts at 183 °C, flows beautifully and forgives beginners. Wash your hands afterward and keep it away from food.
  - **Lead-free (often SAC305, tin-silver-copper):** melts around 217–220 °C, needs a hotter iron and good flux, and leaves duller joints. It's required in commercial products in many markets.
- **Flux:** the solder's core contains some; a flux pen helps for rework and surface-mount work.
- **Tip cleaner:** brass wool (better for tips) or a damp sponge.
- **Fume extraction** and **safety glasses** (Section 2).

**Temperature:** common starting points are around 330–350 °C for leaded solder and 350–370 °C for lead-free, adjusting for tip size and the part's thermal mass. Hotter isn't better: it burns flux and oxidizes tips.

#### Tinning: The Habit That Saves Tips

Keep a thin coat of fresh solder on the tip at all times. A shiny, tinned tip transfers heat; a dull black one doesn't. Wipe and re-tin whenever it looks dull, and leave a blob of solder on the tip when you put it away.

#### The Through-Hole Joint, Step by Step

1. **Insert the part**, bend the leads slightly outward to hold it, and flip the board.
2. **Heat both the pad and the lead** with the tip touching both, for one to two seconds.
3. **Feed solder into the joint** (not onto the tip). It should flow around the lead and across the pad.
4. **Remove the solder, then the iron.** Hold still while it freezes.
5. **Clip the lead** just above the joint, with your eyes protected and a finger over the lead so it doesn't fly.

The whole joint takes about three to five seconds.

**A good joint** is smooth, shiny (or satin with lead-free), and shaped like a small volcano or tent around the lead, with the solder wetting the pad completely. **A cold joint** is lumpy, grainy, or balled up and not wetting the pad; reheat it with a touch of fresh solder or flux. **A bridge** is solder joining neighboring pads; drag it apart with a clean tip or wick it away.

#### Desoldering

- **Desoldering braid (wick):** copper braid soaked with flux. Lay it on the joint, press the iron on top, and capillary action pulls the solder in. Cut off the used part.
- **Solder sucker:** a spring-loaded vacuum pump. Melt the joint, put the nozzle on it, press the button.
- **Add fresh solder first:** counterintuitive but true. Old joints melt more easily when you add a little fresh solder and flux.
- For parts with many pins, cut the leads off and remove them one at a time rather than cooking the board.

> [!CAUTION]
> **Lift the iron, not the board.** Reaching across a hot iron, catching the cord, or setting the iron down anywhere except its stand causes most soldering burns. And clipping leads sends sharp bits flying: wear glasses.

> **Try It Yourself (30 mins):** Buy a cheap "learn to solder" practice kit or a piece of perfboard and some spare resistors. Solder ten resistors in a row, then inspect every joint with a magnifier and classify it as good, cold or bridged. Desolder three of them with braid and three with a solder sucker, and note which you prefer.

### 30. From Perfboard to Your First PCB in KiCad

A breadboard is for experiments. For a circuit you want to keep, you have two next steps: **perfboard** (fast, by hand) and a **printed circuit board** (professional, repeatable, and now cheap).

#### Perfboard and Stripboard

**Perfboard** is a board drilled on a 0.1-inch (2.54 mm) grid, usually with a copper pad on each hole. You solder the parts in, then connect them on the back with bent leads, solder bridges along a row, or thin wire. **Stripboard** has long copper strips connecting each row; you cut the strips where you need a break.

Tips:

- **Plan the layout on paper** (or in a drawing like Figure 15) before you solder anything. Put power and ground buses along the edges.
- **Use sockets for chips**, so you can replace a dead one and so the iron never heats the chip.
- **Check continuity** between every pair of adjacent rows when you're done to catch accidental bridges.

#### Why a PCB

A PCB replaces hand wiring with copper traces etched onto a fiberglass board. It's reliable, compact, and you can order five identical copies. The software is free, and prototype boards from online fabs cost a few dollars (a couple of dollars for small two-layer boards at the cheapest fabs, plus shipping; OSH Park, a US fab, charges by area, about \$5 per square inch for three copies). Check current prices: they change.

#### The KiCad Workflow

**KiCad** is the free, open-source PCB design suite used by hobbyists and professionals alike. Version 10 was released in March 2026, with point releases since. The workflow:

```mermaid
flowchart TD
  A["Draw the schematic (symbols and wires)"] --> B["Run ERC: electrical rules check"]
  B --> C["Assign footprints to every symbol"]
  C --> D["Update PCB from schematic"]
  D --> E["Place parts and draw the board outline"]
  E --> F["Route traces; add ground fill"]
  F --> G["Run DRC: design rules check"]
  G --> H["3D view and printed 1:1 check"]
  H --> I["Plot Gerbers and drill files"]
  I --> J["Upload to a fab and order"]
```

1. **Schematic editor:** place symbols, connect them, add power symbols and net labels. Run the **electrical rules check (ERC)** to catch unconnected pins and missing power.
2. **Footprints:** each symbol needs a **footprint**, the physical copper pattern for its package (a "0.4-inch axial resistor," "TO-92," "DIP-8 with 7.62 mm row spacing"). Choosing the wrong footprint is the number-one first-PCB mistake. Measure your real parts or check their datasheets.
3. **PCB editor:** pull the parts in, place them thoughtfully (connectors at edges, decoupling capacitors close to chips, power parts together), draw the board outline, and route traces. Wider traces for power. A **ground fill** (a copper pour connected to ground) on one or both sides simplifies routing and reduces noise.
4. **Design rules check (DRC):** set the fab's minimum trace width, spacing and drill sizes (most publish a KiCad rules file or a table) and fix every error.
5. **Check physically:** use the 3D viewer, then print the layout at 1:1 scale and lay your real parts on the paper. It catches footprint mistakes before you spend money.
6. **Plot fabrication files:** **Gerber** files (one per copper, mask and silkscreen layer) plus a **drill** file, zipped and uploaded to the fab's website.

Most fabs also offer assembly, placing surface-mount parts for you from a bill of materials (BOM) and a placement file. That's a great next step once your first bare board works.

> [!TIP]
> **Your first board will have a mistake.** Everyone's does. Add test points on important nets, label everything on the silkscreen (part values, polarity, pin 1, input voltage), and leave room to cut a trace and solder a wire. A board you can fix is a board that teaches.

> **Try It Yourself (30 mins):** Install KiCad from kicad.org. Draw Figure 1 (a battery connector, a resistor and an LED) in the schematic editor, assign through-hole footprints, lay it out on a 25 × 20 mm board, route it, and run DRC until it's clean. Then open the 3D viewer. You don't need to order it.

---

## Part 5: Build the Bench Buddy

Time to put it all together. Over the next seven sections you'll design and build the **Bench Buddy**: a rechargeable, battery-powered LED light for a desk, workbench or hallway that turns itself on when the room gets dark, with a knob to set how bright it glows. It's small enough to finish in a few evenings and uses almost every idea in Parts 1–4: dividers, a comparator with hysteresis, a 555 timer, a MOSFET switch, LED resistors, a lithium cell with protection, a boost converter, decoupling, measurement, soldering and PCB layout.

Every calculation in this part is collected in `code/bench_buddy_calcs.py`, which you can run and modify for your own parts:

```bash
python3 code/bench_buddy_calcs.py
```

### 31. The Plan: Requirements, Block Diagram and Parts

Good projects start with a few sentences of requirements, written down *before* you pick parts. They keep you honest when you're tempted to add features.

#### Requirements

1. Light: three white LEDs, bright enough to read by up close, with adjustable brightness.
2. Automatic: on when the room is dark, off in daylight, with no flicker or chatter at dusk.
3. Portable: runs from one rechargeable lithium-ion cell, charged from a USB-C charger.
4. Runtime: at least a week of nightly use (8 hours at medium brightness) per charge.
5. Safe: the cell is protected against overcharge, overdischarge and shorts; nothing gets hot.
6. Buildable: through-hole parts and common modules, breadboard first, then perfboard, then a PCB.

#### The Architecture

```mermaid
flowchart TD
  USB["USB-C charger"] --> CHG["Charger + protection module"]
  CELL["18650 Li-ion cell"] <--> CHG
  CHG --> SW["Power switch SW1"]
  SW --> BOOST["Boost module: 5.0 V rail"]
  BOOST --> SENSE["Light sensor divider"]
  SENSE --> COMP["Comparator with hysteresis"]
  BOOST --> TIMER["555 PWM timer"]
  COMP -->|"RESET: dark = run"| TIMER
  TIMER --> FET["2N7000 MOSFET switch"]
  FET --> LEDS["3 white LEDs + resistors"]
```

Read it as four stages, which are also the order you'll build and test them in:

- **Power (Section 32):** the cell, its charger and protection module, a switch, and a boost converter that makes a steady 5.0 V rail no matter whether the cell is at 4.2 V or 3.3 V. A steady rail keeps the LED brightness and the light threshold constant as the battery drains.
- **Sensing (Section 33):** a light-dependent resistor in a divider, compared against a reference by an LM393 comparator with hysteresis. Its output decides "dark" or "light."
- **Dimming and driving (Section 34):** a CMOS 555 makes a variable-duty PWM signal; the comparator holds the 555 in reset in daylight. The 555 drives a small logic-level MOSFET that switches the LEDs.
- **Integration (Sections 35–37):** measure, calculate battery life, then move from breadboard to perfboard to a PCB.

#### Design Choices, Explained

- **Why one 18650 cell and a boost converter?** A single lithium cell is cheap, common and has lots of energy, but its voltage wanders from 4.2 V to about 3.0 V. White LEDs need about 3 V, so running them straight from the cell with a resistor would make the brightness fall dramatically as the battery drains. Boosting to 5 V fixes that. A linear regulator can't do it: it can only step down.
- **Why a CMOS 555 (TLC555) and not an NE555?** The bipolar NE555 draws a few milliamps all the time and wants at least 4.5 V. The TLC555 draws about 0.2 mA, a large saving over a week of standby.
- **Why an LM393?** A dual comparator with an open-collector output, a tiny supply current, and a wide supply range. Its output can pull the 555's RESET pin low directly.
- **Why a 2N7000?** 40 mA of LEDs is far below its 200 mA rating, it's cheap, it's in a breadboard-friendly TO-92 package, and its on-resistance is specified at 4.5 V gate drive.
- **Why an LDR?** A cadmium-sulfide light-dependent resistor is the simplest light sensor to understand: its resistance falls as light rises. It's fine for a learning build. CdS cells contain cadmium and are restricted in some markets (including the EU), so a product version would use a phototransistor or an ambient light sensor chip in the same divider position.

#### Parts List

| Ref | Part | Notes |
|---|---|---|
| BT1 | 18650 Li-ion cell, about 2500 mAh, from a reputable brand | Plus a holder with wire leads |
| U1 | Single-cell charger + protection module (TP4056-type with protection, USB-C input) | B+/B− to the cell, OUT+/OUT− to the load |
| SW1 | Slide switch | Disconnects the load |
| U2 | Boost converter module, adjustable (MT3608-type) | Set to 5.0 V **before** connecting the circuit |
| U3 | LM393 dual comparator, DIP-8 | Second half unused, inputs tied off |
| U4 | TLC555 CMOS timer, DIP-8 | Not an NE555 |
| Q1 | 2N7000 N-channel MOSFET, TO-92 | |
| D1, D2 | 1N4148 small-signal diodes | Steer the 555's charge and discharge paths |
| LED1–3 | 5 mm white LEDs | About 3.0 V at 15 mA (check yours) |
| LDR1 | GL5528-class CdS photoresistor | Or a phototransistor (see above) |
| R1 | 1 kΩ | 555 charge resistor |
| R2–R4 | 150 Ω | One per LED |
| R5, R6 | 100 kΩ | Comparator reference divider |
| R7 | 1 MΩ | Hysteresis |
| R8 | 47 kΩ | Comparator output pull-up |
| R9 | 4.7 kΩ | Light divider, fixed part |
| R10 | 100 Ω | MOSFET gate resistor |
| R11 | 100 kΩ | MOSFET gate pull-down |
| RV1 | 50 kΩ trimmer | Light threshold adjustment |
| RV2 | 100 kΩ potentiometer, panel mount | Brightness knob |
| C1 | 100 µF, 10 V or higher, electrolytic | Bulk capacitor on the 5 V rail |
| C2–C4 | 100 nF ceramic | Decoupling: rail, U3, U4 |
| C5, C6 | 10 nF ceramic | 555 timing and CONTROL pin |

All of it, cell included, costs roughly \$15–\$30 depending on where you buy and what you already own. A starter kit from Section 5 covers most of the passives.

> **Try It Yourself (10 mins):** Before reading on, sketch your own block diagram for a variation: a light that turns on when it's dark **and** a button is pressed, staying on for 30 seconds. Which stages from the Bench Buddy would you reuse, and which part from Section 27 would you add?

### 32. Stage 1: Power: Cell, Protection and the 5 V Rail

Build and test power first, alone, with nothing else connected. Every other stage depends on it, and a power mistake is the one most likely to damage parts.

![Bench Buddy power stage: 18650 cell, charger and protection module, switch, boost module, and output capacitors](figures/fig12_bb_power.svg)

*Figure 12. The power stage. The protection module sits between the cell and everything else; SW1 disconnects the load; the boost module makes the 5 V rail, smoothed by a 100 µF bulk capacitor and a 100 nF ceramic.*

#### The Charger and Protection Module

The module has three pairs of connections:

- **IN (USB-C):** power from any USB charger.
- **B+ and B−:** **only the cell** connects here.
- **OUT+ and OUT−:** **the load** connects here, *through the protection circuit*.

On a module with protection, OUT− is not the same as B−: the protection MOSFETs sit between them, which is how the module disconnects the load when the cell runs low or something shorts. Connecting your load to B+/B− bypasses the protection, so don't.

The charger chip on these modules (a TP4056 or equivalent) charges at about 1 A with its usual 1.2 kΩ programming resistor. For a 2500 mAh cell that's $1000 / 2500 = 0.4\text{C}$: gentle, and a full charge takes roughly 2.5–3 hours. Smaller cells (for example a 500 mAh pouch cell) need the programming resistor changed to lower the current; the module's datasheet has the table.

> [!NOTE]
> **These simple modules don't separate the charging current from the load current.** With a small load like the Bench Buddy that's fine, but the charger sees the load as part of the cell's current and may end charging a little early or late. Turning SW1 off while charging avoids the question entirely.

#### Setting the Boost Converter

Adjustable boost modules usually arrive set to some random voltage, and many have a multi-turn trimmer that takes a dozen or more turns to move noticeably.

1. Connect the cell through the protection module and SW1 to the boost module's input. **Nothing on the output yet.**
2. Put your meter on DC volts across the output.
3. Turn SW1 on and adjust the trimmer until the output reads **5.0 V**. (On common modules, turning the screw counterclockwise lowers the voltage, but check: it varies.)
4. Turn SW1 off and add C1 (100 µF, stripe to ground) and C2 (100 nF) across the output.

> [!CAUTION]
> **A boost converter can't switch itself off.** When its switch is idle, current still flows from input to output through its inductor and diode, so the output never drops below the cell voltage minus a diode drop. That's why SW1 exists. It also means a short on the 5 V rail is a short on the protection module: the module should cut off, but don't test that deliberately.

#### Measure Before You Move On

With SW1 on and no load, record:

| Measurement | Expected | Your reading |
|---|---|---|
| Cell voltage (B+ to B−) | 3.0–4.2 V depending on charge | |
| Module output (OUT+ to OUT−) | Same as cell, within a few mV | |
| 5 V rail, no load | 5.0 V | |
| 5 V rail with a 100 Ω, ½ W test resistor (50 mA) | Still close to 5.0 V | |
| Battery current at no load (meter in series with SW1) | A fraction of a milliamp (the boost module's own draw) | |

The test resistor dissipates $5^2/100 = 0.25\ \text{W}$, which is why it's a ½ W part. The no-load battery current is the boost converter's own standby draw; write it down, because it matters for battery life in Section 35, and it varies a lot between modules.

> **Try It Yourself (10 mins):** (a) Your cell is a 3500 mAh model and you keep the 1 A charge current. What C-rate is that? (b) Measure your boost module's no-load input current. If it's 0.3 mA, how many days would it take to drain 2000 mAh on its own? (c) Why must the load connect to OUT+/OUT− rather than B+/B−?

### 33. Stage 2: The Light Sensor and Comparator

The second stage decides whether it's dark. It turns a slowly changing light level into a clean digital decision with no chatter at dusk.

![Bench Buddy sensor stage: LDR divider into the comparator's inverting input, a 100k/100k reference with 1 M hysteresis on the non-inverting input, and a 47k pull-up on the output](figures/fig13_bb_sensor.svg)

*Figure 13. The light sensor and comparator. Node A rises in light and falls in darkness. The comparator's output is pulled up (LEDs allowed) when A is below the reference, and pulled low (LEDs held off) when A is above it. The 1 MΩ resistor adds hysteresis.*

#### The Light Divider

The LDR sits on top of a divider whose bottom leg is a 4.7 kΩ resistor in series with a 50 kΩ trimmer. A typical GL5528-class LDR measures roughly ten to twenty kilohms in dim room light, well under that in bright light, and around a megohm in darkness (they vary a lot; measure yours with your meter under your own lighting). So:

- **Bright:** LDR resistance is low, node A is high.
- **Dark:** LDR resistance is high, node A is low.

#### Which Input Gets What

The LM393 output pulls **low** when its − input is above its + input, and lets go (pulled **high** by R8) otherwise. We want "light" to force the 555 into reset (low) and "dark" to let it run (high). So node A goes to the **− input**, and the reference goes to the **+ input**. In light, A is above the reference and the output goes low: LEDs off. In the dark, A falls below the reference, the output is released and pulled high: LEDs on.

#### The Reference and Hysteresis

Two 100 kΩ resistors make a 2.5 V reference, and R7 (1 MΩ) feeds the output back to the + input. Because the output's level changes the reference, there are two thresholds. Running `code/bench_buddy_calcs.py` gives:

```text
== 2. Comparator thresholds with hysteresis ==
upper threshold (LED on, waiting for daylight) = 2.614 V
lower threshold (LED off, waiting for dark)    = 2.381 V
hysteresis window = 233 mV
comparator output when high = 4.89 V (pull-up shares current with R_HYST)
```

Where those numbers come from:

- **Output low (daylight, LEDs off):** R7 is effectively in parallel with the bottom 100 kΩ, making $100\text{k} \parallel 1\text{M} = 90.9\ \text{k}\Omega$. The reference becomes $5 \times 90.9/(100 + 90.9) \approx 2.38\ \text{V}$. Node A has to fall *below 2.38 V* (darker) to turn the LEDs on.
- **Output high (dark, LEDs on):** R7 (plus R8 in series, 1.047 MΩ total) now connects to about 5 V, pulling the reference up. Solving the node gives about 2.61 V. Node A has to rise *above 2.61 V* (lighter) to turn the LEDs off again.

That 233 mV gap means the flicker of a passing shadow, or electrical noise, can't make the light chatter. It's the same idea as a thermostat that heats to 21 °C and doesn't restart until 20 °C.

#### Setting the Threshold

Since the reference sits near half the supply, the comparator flips when the LDR's resistance roughly equals the bottom leg's resistance. The script works out the exact LDR resistance for each trimmer setting:

```text
== 3. Light sensor divider ==
lower leg   4.7k: LED turns ON when LDR rises above    5.2k, OFF when it falls below    4.3k
lower leg  29.7k: LED turns ON when LDR rises above   32.7k, OFF when it falls below   27.1k
lower leg  54.7k: LED turns ON when LDR rises above   60.2k, OFF when it falls below   49.9k
```

So the trimmer lets you choose to switch on anywhere from "quite light" to "fairly dark." Start mid-range and adjust in the room where the light will live.

#### Tie Off the Unused Half

The LM393 contains two comparators. Connect the unused one's + input to ground and its − input to the 2.5 V reference (or to 5 V), so its output sits in a defined state and it doesn't oscillate. Add C3 (100 nF) from pin 8 (V+) to pin 4 (GND), right at the chip.

#### Test This Stage Alone

Build it on the breadboard from the 5 V rail, with an LED and 1 kΩ resistor from +5 V to the comparator output as a temporary indicator (it lights when the output is low, so it's a "daylight" light). Then:

| Measurement | Expected | Your reading |
|---|---|---|
| Reference (+ input), output low | about 2.38 V | |
| Reference (+ input), output high | about 2.61 V | |
| Node A, room lights on | above the reference | |
| Node A, LDR covered | well below the reference | |
| Output, LDR covered | close to 5 V (about 4.9 V) | |

Cover the LDR slowly with your hand and watch the output switch exactly once.

> **Try It Yourself (10 mins):** (a) Change R7 to 470 kΩ. Calculate the new lower threshold (output low) and describe what happens to the hysteresis window. (b) With the trimmer at mid-scale (lower leg 29.7 kΩ), what is node A's voltage when the LDR measures 10 kΩ? Is it day or night by the comparator's standard? (c) Why can't you swap the comparator's inputs without changing anything else?

### 34. Stage 3: PWM Dimming and the MOSFET Driver

The third stage makes light. A CMOS 555 generates a fast on-off signal whose duty cycle you set with a knob; a MOSFET switches the LEDs on and off with it. Your eye averages the flashing into a steady brightness.

![Bench Buddy timer and driver: TLC555 with diode-steered potentiometer for variable duty, driving a 2N7000 that switches three LED branches](figures/fig14_bb_pwm_driver.svg)

*Figure 14. The PWM timer and LED driver. D1 and D2 split the potentiometer into separate charge and discharge paths, so turning the knob changes the duty cycle while the frequency stays nearly constant. RESET comes from the comparator.*

#### How the Variable-Duty 555 Works

Compare Figure 14 with the classic astable in Figure 11. Here the timing capacitor (10 nF) charges along one path and discharges along another:

- **Charging (output high):** from +5 V through R1 (1 kΩ), into the potentiometer's wiper, through the upper part of the track, and through D1 into the capacitor.
- **Discharging (output low):** from the capacitor through D2, through the lower part of the track, back to the wiper and into pin 7, which the 555 pulls to ground.

Moving the wiper shifts resistance from one path to the other, but the total stays at about $R_1 + R_{\text{pot}}$, so:

$$
T \approx 0.693\,(R_1 + R_{\text{pot}})\,C = 0.693 \times 101\ \text{k}\Omega \times 10\ \text{nF} \approx 0.70\ \text{ms}
$$

That's about **1.4 kHz**, far above the rate your eye can see, and high enough to avoid visible flicker even when you move your eyes quickly. The duty cycle runs from about 1% (wiper at the D1 end) to nearly 100% in principle; the diodes' forward drop trims both ends a little, which you'll see on the scope. The script prints the same numbers:

```text
== 4. PWM timer ==
period ~ 0.693*(R1 + Rpot)*C = 0.700 ms -> 1429 Hz
ideal duty range about 1% to 99% (diode drops trim both ends)
```

**RESET** (pin 4) comes from the comparator. When it's low (daylight), the 555 stops with its output low, so the MOSFET is off. When it's high (dark), the 555 runs.

#### The LED Branches

Each LED gets its own 150 Ω resistor from +5 V, and all three cathodes join at the MOSFET's drain. From the script:

```text
== 1. LED resistor ==
exact R = (5.0 - 3.0) / 0.015 = 133.3 ohm -> pick 150 ohm
current per LED = 13.3 mA, resistor power = 26.7 mW
all 3 LEDs = 40.0 mA through the MOSFET
MOSFET drop (typ 1.8 ohm): 72 mV, 2.9 mW
MOSFET drop (max 5.3 ohm): 212 mV, 8.5 mW
LED current with worst-case MOSFET: 12.1 mA each
```

The design target was 15 mA per LED; 133 Ω isn't a standard value, and rounding *up* to 150 Ω gives 13.3 mA (Section 11's rule). Even with a worst-case 2N7000, each LED still gets about 12 mA, and the MOSFET wastes under 10 mW. Each resistor dissipates 27 mW, comfortable for ¼ W parts.

#### The Gate Details

- **R10 (100 Ω)** between the 555 output and the gate limits the gate-charging current spike and damps ringing.
- **R11 (100 kΩ)** from gate to ground keeps the MOSFET off if the 555 is missing, not yet powered, or its output is floating.
- **C4 (100 nF)** decouples the TLC555 (pin 8 to pin 1), and **C6 (10 nF)** goes from the CONTROL pin to ground.

#### Test This Stage

Build it on the breadboard, temporarily tying RESET to +5 V so the 555 runs regardless of the light. Then:

| Measurement | Expected | Your reading |
|---|---|---|
| 555 output frequency (scope or meter's Hz mode) | about 1.4 kHz, roughly constant as you turn the knob | |
| Duty cycle, knob at each end | a few percent and the high nineties | |
| Average LED current at full duty (meter in series with the 5 V supply to the LEDs) | about 40 mA | |
| MOSFET drain voltage when on (scope low level) | a fraction of a volt | |
| Rail current, knob at minimum | about 5.6 mA (logic + ~5 mA via R1 into pin 7) | |

Then connect RESET to the comparator output from Stage 2, remove the temporary indicator, and cover the LDR: the LEDs come on at the brightness the knob sets, and go off when you uncover it.

> **Try It Yourself (10 mins):** (a) You want the PWM at about 5 kHz with the same 100 kΩ pot and 1 kΩ R1. What capacitor do you need? Pick a standard value and compute the resulting frequency. (b) If you swapped the TLC555 for an NE555 drawing about 3 mA, how much more daytime battery current would that cost at the cell (use Section 35's method: 5 V, 85% efficiency, 3.7 V cell)? (c) Why does each LED have its own resistor instead of one shared 50 Ω resistor?

### 35. Stage 4: Measure Everything and Do the Battery Math

With all three stages working together on the breadboard, it's time to answer the question every battery project faces: **how long will it run?** First calculate, then measure, then compare. Where they disagree, you'll learn something.

#### The Current Budget

At the 5 V rail, the circuit's current has two parts: the LEDs (only at night, scaled by the duty cycle) and the always-on logic. The script tallies the logic from datasheet typical values and Ohm's law:

```text
== 5. Power budget at the 5 V rail ==
daytime standby: 5.86 mA (timer 0.18, comparator 0.40, ref 0.025, pull-up 0.106, LDR divider 0.144, R1->DISCH 5.00)
night logic:     0.61 mA (+ (1 - duty) * 5.00 mA via R1->DISCH)
```

> [!WARNING]
> **Watch pin 7 (`DISCH`) during RESET.** Per TI's TLC555 datasheet function table, holding `RESET` (pin 4) low forces the open-drain `DISCH` transistor (pin 7) **ON** (conducting to ground). Because `R1` (1 kΩ) ties pin 7 straight to +5 V, it sinks $5\ \text{V} / 1\ \text{k}\Omega = 5.0\ \text{mA}$ all day—and $(1 - D) \times 5.0\ \text{mA}$ at night while the output is low. That single resistor dominates standby current! Two easy fixes once you see it on the meter: raise `R1` to 10 kΩ (cuts the pin-7 drain tenfold to 0.50 mA, trading minimum duty cycle up from ~1% to ~9%), or take advantage of the CMOS TLC555's rail-to-rail `OUT` (pin 3) to drive the diode-steered potentiometer instead of pin 7, leaving pin 7 unconnected and dropping daytime standby all the way back to **0.86 mA** (1.36 mA at the cell, ~11 days per charge).

#### From the Rail Back to the Cell

The boost converter isn't free. If it's 85% efficient (an assumption: measure yours) and the cell averages 3.7 V, a current $I_{\text{rail}}$ at 5 V costs the cell

$$
I_{\text{cell}} = \frac{5\ \text{V} \times I_{\text{rail}}}{\eta \times 3.7\ \text{V}}
$$

That's about 1.6 times the rail current. Applying it to the breadboard circuit as drawn (`R1 = 1 kΩ` on pin 7), and planning to use 80% of a 2500 mAh cell (2000 mAh):

```text
== 6. Battery life ==
LEDs at 100% duty: rail 40.6 mA -> battery 64.6 mA -> 31 h
LEDs at 30% duty: rail 16.1 mA -> battery 25.6 mA -> 78 h
standby: battery 9.31 mA -> 215 h = 9.0 days (plus boost quiescent current: measure it)
8 h at 30% + 16 h standby = 354 mAh/day -> 5.7 days per charge
```

With `R1 = 1 kΩ` on pin 7, daytime standby pulls the runtime down to **5.7 days per charge**—missing requirement 4's one-week target until you apply one of the two pin-7 fixes above (driving the pot from CMOS pin 3 restores the full **11.0 days per charge**; raising `R1` to 10 kΩ reaches **~9.9 days**).

#### Now Measure

Put your meter (mA range) in series with SW1, so it reads the true cell current, and fill in:

| Condition | Calculated (with R1 = 1 kΩ on pin 7) | Your reading |
|---|---|---|
| Daylight, LEDs off | 9.31 mA + boost standby (1.36 mA with pin-3 PWM fix) | |
| Dark, knob at minimum | about 9 mA + boost standby (about 1 mA with pin-3 PWM fix) | |
| Dark, knob at about 30% | about 26 mA (about 20 mA with pin-3 PWM fix) | |
| Dark, knob at maximum | about 65 mA | |
| 5 V rail at full brightness | 5.0 V | |
| Cell voltage at full brightness vs. idle | a small sag under load | |

Then redo the "days per charge" math with your measured currents. Common surprises:

- **The boost module's standby current** can be several tenths of a milliamp or more, and in daylight it may dominate the budget. Some modules also have a power LED that alone draws a milliamp or two: removing it (carefully, with the iron) is a legitimate battery-life fix.
- **Efficiency at light load** is usually much worse than at full load: a converter that's 85–90% efficient at 50 mA may be far less efficient at 1 mA.
- **The LEDs' real forward voltage** may differ from 3.0 V. If yours drop 3.2 V, the current falls to 12 mA.

If your measured standby current kills the battery life, design options include a boost converter with a low quiescent current or an enable pin, larger pull-up and divider resistors, or letting the comparator switch the boost converter off entirely in daylight. Which one you choose is the fun part of engineering.

#### The Low-Battery Question

The protection module only cuts off around 2.4–2.5 V, which is deeper than is healthy for a lithium cell. The simplest habit is to recharge when the cell measures about 3.3–3.5 V at rest, or when you notice the boost converter struggling. A better design adds a second comparator (the LM393's spare half is sitting right there) to watch the cell voltage and shut things down near 3.0–3.2 V. That's a good exercise for after the build.

> **Try It Yourself (10 mins):** (a) Your measured daylight cell current is 1.9 mA instead of 1.36 mA. Recompute days per charge for the 8-hours-at-30% pattern, keeping the night figure at 20.1 mA. (b) Brightness at 60% duty: what's the rail current, the cell current and the runtime from 2000 mAh? (c) Run `code/bench_buddy_calcs.py` after changing `CELL_MAH` to 3000. How many days per charge now?

### 36. Stage 5: Moving to Perfboard

The breadboard version works and you've measured it. Now make it permanent and pocketable on perfboard. The goal isn't beauty; it's a layout that's easy to solder, easy to check, and easy to fix.

![A perfboard layout plan for the Bench Buddy with modules on headers, the two DIP chips in sockets, the sensor and timing parts below them, and the LED driver on the right](figures/fig15_perfboard_plan.svg)

*Figure 15. A layout plan on a 24 × 14-hole board. The +5 V bus runs along the top edge and ground along the bottom, the modules sit on pin headers at the left, and the signal flows left to right: power, sensing and timing, then the driver and LEDs.*

#### Plan First

1. **Print or draw the board grid** and place the big parts: modules, chip sockets, the potentiometer and trimmer, the LEDs.
2. **Put power buses on the edges.** A bare tinned wire along the top as +5 V and one along the bottom as ground makes every connection short.
3. **Follow the signal flow** left to right like the schematic. Short connections are fewer chances to go wrong.
4. **Mark every wire on your plan** as you solder it. Your plan becomes your checklist.

#### Build Order

1. **Chip sockets** (8-pin DIP) for U3 and U4, notch facing the same way. Solder two diagonal corner pins first, check it sits flat, then the rest.
2. **Power buses and the decoupling capacitors** (C2–C4), each right next to its chip's power pins.
3. **Low parts next, tall parts last:** resistors and diodes (watch D1 and D2's bands), then capacitors, the MOSFET (check the pinout against the datasheet drawing: TO-92 pin orders vary from part to part), the trimmer, and headers.
4. **Off-board parts on wires:** the cell holder, the slide switch, the panel potentiometer, the LDR (where it can see the room but not the LEDs' own light) and the LEDs.
5. **Modules last**, on female headers if you can, so they're replaceable.

#### Check Before You Power

- **Visual:** every joint shiny and wetted, no bridges, no stray clipped leads lodged between pads.
- **Continuity:** +5 V bus to ground should **not** beep (some meters chirp briefly as C1 charges; a steady beep is a short). Check every chip pin against the schematic.
- **First power-up without chips:** sockets empty, turn on, check 5 V at pin 8 of each socket and 0 V at the ground pins.
- **Then insert the chips** (power off!), notch the right way, and power up from the bench supply at 3.7 V with a 100 mA limit before trusting the cell.

> [!TIP]
> **Light leaks fool light sensors.** If the Bench Buddy turns on, then off, then on again in a slow cycle, the LDR is seeing the LEDs' own light: once lit, the room "looks" bright and it switches off. Shield the LDR or point it away from the LEDs. Hysteresis handles noise, not a feedback loop through the air.

> **Try It Yourself (10 mins):** On graph paper (or a copy of Figure 15), plan where the eight pins of the TLC555 socket go and draw the connections to D1, D2, the pot wires, C5 and C6. Count how many wire links you need. Can you reduce it by moving a part?

### 37. Stage 6: Laying Out a Simple PCB

The perfboard works. If you'd like five tidy copies (for gifts, for the hallway, for showing off), it's time for KiCad. This is a gentle first board: two layers, all through-hole, low current.

#### Schematic and Footprints

Draw the full schematic from Figures 12–14 in KiCad's schematic editor, using its built-in symbols. For the modules, use generic **pin header** connectors (1×2 or 1×4) labeled with their signals; that's the honest way to put a module on a board you didn't design the inside of. Then assign footprints:

| Part | Footprint choice to check |
|---|---|
| Resistors (¼ W) | Axial, 0.4-inch (10.16 mm) or 0.3-inch pitch, matching how you'll bend leads |
| LM393, TLC555 | DIP-8, 7.62 mm (0.3-inch) row spacing, with sockets |
| 2N7000 | TO-92 inline; **match the pin order** to the datasheet |
| 1N4148 | Axial, DO-35 |
| Ceramic caps | Radial, 2.54 or 5.08 mm pitch: measure yours |
| 100 µF electrolytic | Radial, matching your part's diameter and lead pitch |
| Trimmer, pot | The exact footprint for your model, or wire pads for a panel pot |
| LEDs | 5 mm, or wire pads if they mount elsewhere |
| Modules, battery, switch, LDR | Pin headers or wire pads |

Run ERC and fix everything it flags.

#### Layout Choices

- **Board size:** about 50 × 35 mm holds everything comfortably. Add **mounting holes** in the corners.
- **Placement:** connectors and wire pads on the edges; each 100 nF capacitor right beside its chip's power pin; the LEDs and LDR on opposite edges if they're on the board.
- **Traces:** current is small here (under 100 mA), so 0.4–0.5 mm signal traces and 0.8–1 mm for the 5 V and battery paths are generous.
- **Ground:** pour a ground fill on the bottom layer and stitch the top ground to it with vias. It makes routing easy and keeps the boost converter's noise in check.
- **Silkscreen:** label part values, LED polarity, pin 1 of each socket, the "B+ / B−" and "5 V" pads, the board name and version. Future you will be grateful.

#### Before You Order

Run DRC with your fab's rules, look at the 3D view, and **print the layout at 1:1** and press your real parts through the paper to check every footprint. Then plot Gerbers and the drill file, zip them, and upload to your fab of choice. Most show a rendered preview: check it matches what you expect, especially the board outline and drill holes.

When the boards arrive, build one exactly like the perfboard: sockets first, power check with no chips, then the chips. If something's wrong, it's a learning opportunity: note it, fix it with a cut trace and a wire, and record the fix for version 1.1.

> **Try It Yourself (30 mins):** In KiCad, draw just the Stage 3 schematic (Figure 14), assign footprints from the table, place the parts on a 40 × 30 mm board, route it, add a bottom ground fill, and get DRC to zero errors. Export a 3D render and compare it with your perfboard.

---

## Part 6: Real-World Electronics

### 38. My Circuit Doesn't Work, Now What?

Every circuit fails the first time sometimes. The difference between a beginner and someone who's pro enough isn't fewer mistakes; it's a calm, repeatable way to find them. Here's the playbook. Work through it in order, because the early steps find most problems and the later ones are slower.

```mermaid
flowchart TD
  A["It doesn't work"] --> B{"Anything hot, smoking or smelly?"}
  B -->|"Yes"| C["Power off now. Find the short or reversed part"]
  B -->|"No"| D["Measure the supply at the source"]
  D --> E["Measure supply and ground AT each chip's pins"]
  E --> F["Check polarity and pinout of every part"]
  F --> G["Follow the signal stage by stage"]
  G --> H["Compare each node with the expected value"]
  H --> I["Question your assumptions: datasheet, values, math"]
```

#### Step 0: Stop the Smoke

If anything is hot, smells or smokes, **power off first**, then investigate. Feel nothing with your fingers until it cools. Common causes: an electrolytic capacitor or chip in backward, a short between power and ground, an LED without a resistor, a transistor switching a coil without a flyback diode.

#### Step 1: Power, Measured at the Point of Use

Measure the supply voltage at the source, then **at each chip's power and ground pins**, with the meter's black lead on the chip's ground pin. Most "dead" circuits are actually unpowered: a breadboard rail split in the middle, a loose jumper, a switch off, a protection module tripped (many re-enable only when a charger is connected), a battery that's flat. If your bench supply's CC light is on, something is drawing too much: look for a short.

#### Step 2: Ground

Is every ground connected to every other ground? Two boards, two supplies, a scope: all need a common reference. A missing ground makes signals look random.

#### Step 3: Orientation and Pinout

Check every polarized or multi-pin part against its datasheet: electrolytic capacitors, diodes, LEDs, chips (pin 1 notch or dot), transistors (TO-92 pin orders vary), modules (pins labeled on the wrong side happen). A MOSFET in backward conducts through its body diode and acts permanently "on."

#### Step 4: Follow the Signal

Start at the input and work forward one stage at a time, comparing each node with the value you expected. In the Bench Buddy: is node A changing with light? Does the comparator output switch? Is RESET high in the dark? Is the 555 output toggling? Is the MOSFET gate seeing it? Are the LED cathodes pulled low? The first node that disagrees with your expectation is where the problem lives.

Your tools, from quickest to most powerful:

- **Eyes and a magnifier:** bridges, cold joints, missing parts, wrong values.
- **Multimeter:** DC levels, continuity, resistor values (power off).
- **Oscilloscope:** anything that changes: PWM, oscillation, ripple, glitches.
- **Substitution:** swap in a known-good chip, module or LED.
- **Simulation:** does the circuit work in CircuitJS or LTspice with ideal parts? If not, the design is wrong; if yes, the build is.

#### Step 5: Question Your Assumptions

When everything "should" work: re-read the datasheet. Is the MOSFET really specified at your gate voltage? Is that comparator's output open-collector and missing its pull-up? Is the regulator's input above its dropout? Did you calculate in milliamps and order kilohms? Recheck the math out loud, or explain the circuit to a friend (or a rubber duck). Saying it step by step uncovers the wrong assumption more often than staring does.

#### The Symptom Table

| Symptom | Likely causes | First check |
|---|---|---|
| Nothing at all happens | No power, broken ground, switch off, protection tripped | Supply at the chip's pins |
| LED never lights | LED backward, no current path, MOSFET not switching | Diode test the LED; measure drain voltage |
| LED dim | Resistor too big, supply sagging, MOSFET half-on (gate voltage too low) | Measure $V_{GS}$ and the rail under load |
| Supply goes into CC or drops when connected | Short, reversed part, big inrush | Power off; check continuity rail to ground |
| Part gets hot | Overloaded, wrong value, linear regulator with too much drop | Compute $P = I^2R$ or $(V_{in} - V_{out})I$ |
| Works on the bench, fails on battery | Battery sagging under load, boost converter limits | Measure the rail and cell during the failure |
| Random resets or flaky readings | Missing decoupling, long wires, noisy shared ground | Add 100 nF at each chip; shorten leads |
| Output chatters at a threshold | No hysteresis, light or signal feedback | Add hysteresis; shield the sensor |
| Works when pressed, fails when released | Loose breadboard clip, cold solder joint | Reseat or reheat |
| Readings off by exactly ×10 | Scope probe and channel 1×/10× settings mismatch | Match the settings |
| Current measurement reads zero | Meter's fuse blown, wrong jack | Check the fuse with the continuity mode of another meter |

#### Bench Buddy Specifics

- **LEDs on all the time:** RESET tied high (the temporary test link from Section 34 still in place), comparator inputs swapped, or the trimmer at one extreme.
- **LEDs never on:** comparator output stuck low (missing pull-up R8, or node A never below the threshold: adjust RV1), or the 555 not oscillating (check C5, D1 and D2's direction).
- **Slow on-off cycling at night:** the LDR is seeing the LEDs (Section 36's tip).
- **Brightness knob does little:** a diode backward or missing makes both paths go through one side of the pot.
- **Runs much shorter than calculated:** measure the standby current; a power LED on the boost module is the usual culprit.

> **Try It Yourself (10 mins):** A friend's Bench Buddy lights at full brightness in daylight and the knob does nothing. Write the first four measurements you'd make, in order, and what each would tell you.

### 39. Where to Go Next

You can now read a schematic, size resistors for LEDs and transistors, pick and drive a MOSFET, use a comparator, time things with a 555, power a project safely from a lithium cell, measure with a meter and scope, solder, and lay out a board. That's genuinely pro enough to build most hobby circuits and to hold your own on an engineering team. Here's where the paths lead.

#### Add a Brain

The natural next step is a **microcontroller**. Replace the comparator and 555 with an Arduino, an ESP32 or a Raspberry Pi Pico, and the Bench Buddy gains a schedule, a fade-in, Wi-Fi control and a battery gauge, with the same MOSFET, LEDs and power stage you've already built. *The "Pro Enough" Guide to Embedded Electronics: ESP32, Raspberry Pi & Arduino* picks up exactly there: GPIO, ADCs, PWM in code, I²C and SPI sensors, and firmware.

#### Go Deeper in Analog

Op-amp design, transistor amplifiers, filters beyond one RC stage, and noise are a lifetime of fascinating work. *The Art of Electronics* and its lab companion (Appendix C) are the classic route.

#### Sense the World

Sensors are where electronics meets physics: light, distance, temperature, sound, motion. *The "Pro Enough" Guide to Building Lasers, Sonar & Sensing Devices* builds real sensing projects on top of what you know now.

#### Radio and RF

Antennas, tuned circuits, transmitters and receivers, and the measurement tools that go with them: *The "Pro Enough" Guide to Ham Radio & Emergency Communications* covers the licensing and the practice.

#### Power Electronics

Switching converters, motor drives and battery management systems are some of the most in-demand skills in engineering, thanks to electric vehicles, solar and data centers. Start by reading regulator application notes from the big chip makers; they're free, practical and excellent.

#### The Math and Physics Underneath

- *The "Pro Enough" Guide to Physics* for electric and magnetic fields.
- *The "Pro Enough" Guide to Trigonometry* for AC, phase and sine waves.
- *The "Pro Enough" Guide to Calculus* and *The "Pro Enough" Guide to Differential Equations* for where $e^{-t/RC}$ comes from and how RLC circuits ring.
- *The "Pro Enough" Guide to Linear Algebra* for solving big circuits with matrices.

#### Keep Building

The best teacher is a pile of small finished projects. Some ideas that use only this guide's parts: a 555 metronome with a speaker; a battery voltage indicator with the LM393's spare half; a soil-dryness alarm using two nails as a resistive sensor in a divider; a USB-C PD trigger bench supply with a voltmeter module; a dimmer for a 12 V LED strip using an IRLZ44N. Finish each one, measure it, and write down what surprised you.

> **Try It Yourself (5 mins):** Pick one project from the list above (or your own), and write a three-line requirements list and a five-block diagram for it, as in Section 31. Then go build it.

---

## Appendix A: The "Pro Enough" Electronics Cheat Sheet

### Core formulas

| What | Formula | Note |
|---|---|---|
| Ohm's law | $V = IR$ | V ÷ kΩ = mA |
| Power | $P = VI = I^2R = V^2/R$ | Keep parts under about half their rating |
| Energy | $E = P \cdot t$; battery Wh ≈ Ah × V | |
| Series resistors | $R = R_1 + R_2 + \cdots$ | Same current |
| Parallel resistors | $1/R = 1/R_1 + 1/R_2 + \cdots$ | Same voltage |
| Voltage divider | $V_{out} = V_{in} R_2/(R_1 + R_2)$ | Never power a load from it |
| Thevenin of a divider | $V_{th} = V_{out}$, $R_{th} = R_1 \parallel R_2$ | For loading |
| KCL / KVL | currents in = out; loop voltages sum to 0 | |
| LED resistor | $R = (V_s - V_f)/I$ | Round up; one resistor per parallel LED |
| BJT switch base resistor | $R_B = (V_{drive} - 0.7)/(I_C/10)$ | Forced beta 10 |
| MOSFET loss | $P = I^2 R_{DS(on)}$ | At your actual $V_{GS}$ |
| Capacitor | $Q = CV$, $E = \tfrac12 CV^2$ | |
| RC time constant | $\tau = RC$ | 63% at 1τ, over 99% at 5τ |
| Inductor | $V = L\,dI/dt$, $E = \tfrac12 LI^2$ | Coils need flyback diodes |
| RC filter cutoff | $f_c = 1/(2\pi RC)$ | −3 dB point; 20 dB/decade beyond |
| Decibels (voltage) | $20\log_{10}(V_{out}/V_{in})$ | −3 dB ≈ 0.707, −20 dB = 0.1 |
| Sine RMS | $V_{RMS} = V_p/\sqrt2$ | $V_{pp} = 2V_p$ |
| Square wave RMS (0 to $V$, duty $D$) | $V\sqrt{D}$ | Average is $VD$ |
| Non-inverting op-amp | $G = 1 + R_f/R_g$ | |
| 555 astable | $f = 1.44/((R_A + 2R_B)C)$ | $t_H = 0.693(R_A+R_B)C$, $t_L = 0.693R_BC$ |
| 555 monostable | $t = 1.1RC$ | |
| Linear regulator loss | $P = (V_{in} - V_{out})I$ | Efficiency $V_{out}/V_{in}$ |
| Temperature rise | $\Delta T = P\,\theta_{JA}$ | TO-220 free air: roughly 50–65 °C/W |
| Battery runtime | usable mAh ÷ average mA | Use about 80%; include converter efficiency |
| Scope rise time | $t_r \approx 0.35/\text{BW}$ | |

### Component quick facts

| Part | Remember |
|---|---|
| Resistor color code | Black 0, brown 1, red 2, orange 3, yellow 4, green 5, blue 6, violet 7, grey 8, white 9; gold ±5%, brown ±1% |
| SMD codes | 472 = 4.7 kΩ; 4R7 = 4.7 Ω |
| E12 series | 1.0 1.2 1.5 1.8 2.2 2.7 3.3 3.9 4.7 5.6 6.8 8.2 |
| Ceramic cap code | 104 = 100 nF, 103 = 10 nF, 105 = 1 µF |
| Electrolytic | Stripe = negative; rating 1.5–2× working voltage |
| Diode drop | Silicon 0.6–0.7 V; Schottky 0.2–0.45 V |
| LED $V_f$ | Red about 2.0 V; white/blue about 3.0 V |
| Logic-level MOSFET | $R_{DS(on)}$ specified at your gate voltage, not just $V_{GS(th)}$ |
| Li-ion cell | 3.6–3.7 V nominal, 4.2 V full, protect it |
| USB-C sink | 5.1 kΩ from CC1 and CC2 to ground |

### Multimeter

| To measure | Mode | Connection | Power |
|---|---|---|---|
| Voltage | V⎓ or V~ | Across (parallel) | On |
| Current | mA or A, red lead moved | In series, circuit broken | On; move lead back after |
| Resistance | Ω | Across the part, one leg lifted | Off |
| Connection | Continuity | Across | Off |
| Diode / LED | Diode test | Anode red, cathode black | Off |

### Oscilloscope

| Task | Setting |
|---|---|
| Start | Auto set, then adjust |
| Probe | 10× on probe and channel |
| Steady picture | Edge trigger, level inside the signal |
| Ripple on a rail | AC coupling, small V/div |
| One-off event | Single-shot trigger |
| Safety | Ground clip on circuit ground only |

### Soldering

| Step | Note |
|---|---|
| Temperature | About 330–350 °C leaded; 350–370 °C lead-free |
| Joint | Heat pad and lead, feed solder to the joint, solder off, iron off |
| Good joint | Shiny, concave, wets the pad |
| Fix a cold joint | Reheat with fresh solder or flux |
| Desolder | Add fresh solder, then braid or sucker |
| Safety | Glasses, fume extraction, wash hands |

### Bench Buddy key values (Part 5)

| Item | Value |
|---|---|
| Rail | 5.0 V from a boost module |
| LED current | 13.3 mA each (150 Ω), 40 mA total |
| Comparator thresholds | 2.38 V and 2.61 V (233 mV hysteresis) |
| PWM | about 1.4 kHz, duty about 1–99% |
| Standby | about 1.4 mA at the cell plus the boost module's own draw |
| Runtime | about 11 days at 8 h/night, 30% brightness (2500 mAh cell) |

### First checks when it doesn't work (Section 38)

| Order | Check |
|---|---|
| 0 | Anything hot? Power off |
| 1 | Supply at each chip's pins |
| 2 | Grounds connected |
| 3 | Polarity and pinout |
| 4 | Follow the signal, stage by stage |
| 5 | Datasheet and math assumptions |

---

## Appendix B: The "Pro Enough" Glossary

### 0–9

- **18650:** a cylindrical lithium-ion cell 18 mm in diameter and 65 mm long; the Bench Buddy's battery.
- **1N4001–1N4007:** a family of 1 A silicon rectifier diodes rated from 50 V to 1000 V reverse.
- **1N4148:** a common small-signal silicon diode.
- **1N5819:** a common 1 A Schottky diode.
- **2N2222 / 2N3904:** common small NPN bipolar transistors.
- **2N7000:** a small N-channel MOSFET in a TO-92 package (60 V, 200 mA).
- **555 timer:** a timer IC introduced in 1972 that makes delays and oscillations from resistors and a capacitor.
- **7805:** a classic 5 V linear regulator needing about 2 V of headroom.

### A

- **Absolute maximum ratings:** the limits in a datasheet beyond which a part may be damaged; not operating conditions.
- **AC (Alternating Current):** current or voltage that periodically reverses direction, like mains power or audio.
- **AC coupling:** passing a signal through a series capacitor (or a scope setting) to remove its DC part.
- **Ampere (A):** the unit of current; one coulomb per second.
- **Anode:** the positive terminal of a diode or LED, where conventional current enters.
- **Arduino:** a family of beginner-friendly microcontroller boards and their programming environment; see the Embedded guide.
- **Astable:** a 555 mode that oscillates continuously.
- **AWG (American Wire Gauge):** a wire-size standard; larger numbers are thinner wires.

### B

- **Bandwidth:** for an oscilloscope, the frequency at which a sine wave reads about 30% low (−3 dB).
- **Base:** the control terminal of a bipolar transistor.
- **Bench power supply:** an adjustable lab supply with voltage and current-limit controls.
- **BJT (Bipolar Junction Transistor):** a transistor controlled by base current; NPN and PNP types.
- **Body diode:** the diode built into every power MOSFET between source and drain, which conducts if the MOSFET is reversed.
- **BOM (Bill of Materials):** the list of parts for a board or product.
- **Boost converter:** a switching regulator that steps voltage up.
- **Breadboard:** a solderless board with spring clips for building temporary circuits.
- **Buck converter:** a switching regulator that steps voltage down.
- **Buck-boost converter:** a switching regulator that can step up or down.
- **Bulk capacitor:** a larger capacitor that stores energy where power enters a board or near a heavy load.
- **Bypass capacitor:** another name for a decoupling capacitor.

### C

- **Capacitance:** the ability to store charge per volt, measured in farads.
- **Capacitor:** a component that stores charge on two plates separated by a dielectric.
- **CAT rating (Measurement Category):** an IEC 61010 rating for how well a meter withstands voltage transients in different locations.
- **Cathode:** the negative terminal of a diode or LED, marked by a band or flat.
- **CC / CV (Constant Current / Constant Voltage):** power-supply modes; also the lithium charging profile.
- **CC pins (Configuration Channel):** USB-C pins used to detect connections, orientation and available current.
- **CdS (Cadmium Sulfide):** the light-sensitive material in common photoresistors.
- **Charge:** the property of electrons and protons that makes electrical forces; measured in coulombs.
- **CircuitJS:** Paul Falstad's free, open-source circuit simulator that runs in a browser.
- **CMOS (Complementary Metal-Oxide-Semiconductor):** a low-power chip technology; CMOS 555s like the TLC555 draw little current.
- **Cold joint:** a dull, poorly wetted solder joint that conducts unreliably.
- **Collector:** the terminal of a BJT through which the switched current enters (NPN).
- **Comparator:** a circuit or chip whose output shows which of two input voltages is higher.
- **Continuity test:** a meter mode that beeps when two points are connected.
- **Conventional current:** current imagined as flowing from + to −, the convention all schematics use.
- **Coulomb (C):** the unit of charge, about $6.24 \times 10^{18}$ electrons.
- **CPSC (Consumer Product Safety Commission):** the US agency that publishes product and battery safety guidance.
- **C-rate:** current expressed relative to battery capacity; 1C on a 2500 mAh cell is 2.5 A.
- **CTR (Current Transfer Ratio):** an optocoupler's output current divided by its LED current.
- **Current:** the rate of flow of charge, measured in amperes.
- **Current limit:** a bench-supply setting that caps output current.

### D

- **Datasheet:** a manufacturer's document specifying a part's behavior, limits and use.
- **dB (decibel):** a logarithmic ratio; for voltage, $20\log_{10}$ of the ratio.
- **DC (Direct Current):** steady current or voltage in one direction.
- **Decoupling capacitor:** a capacitor (often 100 nF) placed next to a chip's power pin to supply current spikes locally.
- **Derating:** running parts well below their ratings for reliability.
- **Desoldering braid (wick):** flux-coated copper braid that soaks up molten solder.
- **Dielectric:** the insulator between a capacitor's plates.
- **Diode:** a component that lets current flow one way.
- **Diode test:** a meter mode that shows a diode's forward voltage.
- **DIP (Dual In-line Package):** a through-hole chip package with two rows of pins.
- **Drain:** the terminal of a MOSFET through which switched current enters (N-channel).
- **DRC (Design Rules Check):** KiCad's check of a PCB layout against manufacturing rules.
- **Dropout voltage:** the minimum difference between input and output a linear regulator needs.
- **Duty cycle:** the fraction of each period a signal spends high.
- **DW01A:** a common single-cell lithium protection IC.

### E

- **Efficiency (η):** output power divided by input power.
- **Electrolytic capacitor:** a polarized capacitor with large capacitance, used for bulk storage.
- **Emitter:** the BJT terminal through which current leaves (NPN).
- **EPA (Environmental Protection Agency):** the US agency whose guidance covers battery recycling.
- **EPR (Extended Power Range):** the USB PD 3.1 range adding 28, 36 and 48 V for up to 240 W.
- **ERC (Electrical Rules Check):** KiCad's check of a schematic for wiring errors.
- **E-series (E12, E24, E96):** standard sets of preferred resistor (and capacitor) values per decade, defined by IEC 60063.
- **ESP32:** a popular Wi-Fi and Bluetooth microcontroller family; see the Embedded guide.
- **ESR (Equivalent Series Resistance):** the small internal resistance of a capacitor.

### F

- **Fab:** a PCB manufacturer.
- **Farad (F):** the unit of capacitance.
- **Ferrite bead:** a small lossy inductor used to suppress high-frequency noise.
- **Film capacitor:** a stable, non-polarized capacitor type using plastic film.
- **Filter:** a circuit that passes some frequencies and attenuates others.
- **Flux:** a chemical that cleans metal surfaces so solder can wet them.
- **Flyback diode:** a diode across an inductive load that absorbs the turn-off voltage spike.
- **Footprint:** the copper pad pattern on a PCB for a component's package.
- **Forced beta:** a deliberately low ratio of collector to base current (about 10) used to saturate a BJT switch.
- **Forward voltage ($V_f$):** the voltage across a conducting diode or LED.
- **Frequency:** cycles per second, measured in hertz.
- **Fuse:** a part that melts to open a circuit on overcurrent; multimeters have them on current inputs.

### G

- **Gate:** the control terminal of a MOSFET.
- **Gerber files:** the standard file format for PCB layers sent to a fab.
- **GL5528:** a common photoresistor (LDR) model.
- **GPIO (General-Purpose Input/Output):** a microcontroller pin; see the Embedded guide.
- **GPL (GNU General Public License):** an open-source software license; CircuitJS uses it.
- **Ground:** the reference node defined as 0 V.
- **Ground clip:** an oscilloscope probe's ground lead, usually connected to earth through the scope.
- **Ground fill (pour):** a copper area on a PCB connected to ground.

### H

- **Henry (H):** the unit of inductance.
- **Hertz (Hz):** the unit of frequency, cycles per second.
- **hFE (β):** a BJT's current gain.
- **High-pass filter:** a filter that passes high frequencies and blocks low ones and DC.
- **High-side switch:** a switch between the positive supply and the load.
- **Hysteresis:** two different switching thresholds that prevent chatter near the switching point.

### I

- **I²C and SPI:** common serial buses that connect chips and sensors to microcontrollers; see the Embedded guide.
- **IC (Integrated Circuit):** many components fabricated on one piece of semiconductor.
- **IEC (International Electrotechnical Commission):** the international standards body for electrical technology.
- **Impedance:** the AC generalization of resistance, including capacitors and inductors.
- **Inductor:** a coil that stores energy in a magnetic field and resists changes in current.
- **Inrush current:** the brief surge when a circuit is first powered, mostly from charging capacitors.
- **IRFZ44N:** a standard (not logic-level) power MOSFET specified at 10 V gate drive.
- **IRLZ44N:** a logic-level N-channel power MOSFET in a TO-220 package.

### K

- **KCL (Kirchhoff's Current Law):** current into a node equals current out.
- **KiCad:** a free, open-source schematic and PCB design suite.
- **KVL (Kirchhoff's Voltage Law):** voltages around a closed loop sum to zero.

### L

- **LDO (Low-Dropout regulator):** a linear regulator that works with little headroom.
- **LDR (Light-Dependent Resistor):** a photoresistor whose resistance falls as light increases.
- **Leaded solder:** tin-lead solder, commonly Sn63/Pb37, melting at 183 °C.
- **Lead-free solder:** solder without lead, often SAC305, melting around 217–220 °C.
- **LED (Light-Emitting Diode):** a diode that emits light when forward-biased.
- **LiFePO4 (Lithium Iron Phosphate):** a safer, lower-voltage lithium chemistry.
- **Li-ion (Lithium-Ion):** a high-energy rechargeable chemistry, 3.6–3.7 V nominal per cell.
- **Linear regulator:** a regulator that drops excess voltage as heat.
- **LiPo (Lithium Polymer):** lithium-ion cells in a soft pouch.
- **LM317:** a classic adjustable linear regulator.
- **LM393:** a dual comparator with open-collector outputs.
- **Load:** whatever a circuit powers or drives.
- **Loading:** the change in a source's output when a load draws current from it.
- **Logic-level MOSFET:** a MOSFET whose on-resistance is specified at logic gate voltages.
- **Low-pass filter:** a filter that passes low frequencies and blocks high ones.
- **Low-side switch:** a switch between the load and ground.
- **LTspice:** Analog Devices' free SPICE simulator for Windows and macOS.

### M

- **mAh (milliamp-hour):** a unit of battery capacity.
- **Mains:** wall power (120 V or 230 V AC); out of scope for this guide.
- **MLCC (Multilayer Ceramic Capacitor):** the common small ceramic capacitor.
- **Monostable:** a 555 mode that produces one pulse per trigger.
- **MOSFET (Metal-Oxide-Semiconductor Field-Effect Transistor):** a voltage-controlled transistor.
- **MT3608:** a small boost-converter chip used on many adjustable modules.
- **Multimeter:** an instrument that measures voltage, current, resistance and more.

### N

- **NC (Normally Closed):** a relay contact closed when the coil is off.
- **NE555:** the original bipolar 555 timer.
- **Net:** a set of points connected together in a circuit.
- **Net label:** a name on a schematic that connects points without a drawn wire.
- **ngspice:** an open-source SPICE simulator, used inside KiCad.
- **NiMH (Nickel-Metal Hydride):** a rechargeable 1.2 V chemistry.
- **NO (Normally Open):** a relay contact closed only when the coil is energized.
- **Node:** a point where components connect.
- **Non-inverting amplifier:** an op-amp circuit with gain $1 + R_f/R_g$.
- **NPN:** a BJT type switched by current into the base.

### O

- **Ohm (Ω):** the unit of resistance.
- **Ohm's law:** $V = IR$.
- **Op-amp (Operational Amplifier):** a high-gain differential amplifier used with feedback.
- **Open-collector output:** an output that can only pull low and needs a pull-up resistor.
- **Optocoupler (opto-isolator):** an LED and phototransistor in one package for electrical isolation.
- **Oscilloscope:** an instrument that plots voltage against time.
- **OSH Park:** a US PCB fab that prices by board area.

### P

- **Parallel:** components connected across the same two nodes, sharing a voltage.
- **PC817:** a common optocoupler.
- **PCB (Printed Circuit Board):** a board with etched copper traces connecting components.
- **PCM (Protection Circuit Module):** a lithium battery protection board.
- **Peak / peak-to-peak:** a wave's maximum from zero, and from minimum to maximum.
- **Perfboard:** pre-drilled board for soldered prototypes.
- **Period:** the time for one cycle, $T = 1/f$.
- **Photoresistor:** see LDR.
- **Phototransistor:** a transistor switched by light.
- **Polarized:** having a required orientation (electrolytic capacitors, diodes).
- **Potentiometer (pot):** a variable resistor with three terminals and a wiper.
- **Power:** the rate of energy use, measured in watts.
- **PPS (Programmable Power Supply):** a USB PD feature for fine-step voltage requests.
- **Probe compensation:** adjusting a scope probe so square waves display correctly.
- **Pull-down / pull-up resistor:** a resistor that holds a node low or high by default.
- **PWM (Pulse-Width Modulation):** switching a signal on and off with varying duty to control average power.

### R

- **Rail:** a power supply line, like the 5 V rail; also a breadboard's long power strips.
- **Rail-to-rail:** an op-amp whose inputs or outputs reach its supply voltages.
- **Raspberry Pi Pico:** a low-cost microcontroller board; see the Embedded guide.
- **RC circuit:** a resistor and capacitor together, setting a time constant or filter cutoff.
- **$R_{DS(on)}$:** a MOSFET's on-resistance at a stated gate voltage.
- **Rectifier:** a diode or diode bridge that converts AC to DC.
- **Reference designator:** a part's label on a schematic and PCB (R1, C3, U2).
- **Relay:** an electrically operated mechanical switch.
- **Resistance:** opposition to current, measured in ohms.
- **Resistor:** a component with a chosen resistance.
- **Reverse-polarity protection:** a circuit that prevents damage when a supply is connected backward.
- **RMS (Root Mean Square):** the DC-equivalent heating value of a varying voltage.
- **RoHS (Restriction of Hazardous Substances):** an EU directive limiting lead, cadmium and other substances in electronics.

### S

- **SAC305:** a common lead-free solder alloy of tin, silver and copper.
- **Saturation:** a BJT fully on, with minimal collector-emitter voltage.
- **Schematic:** a diagram of a circuit's connections using symbols.
- **Schottky diode:** a diode with low forward voltage and fast switching.
- **Series:** components connected end to end, sharing a current.
- **Short circuit:** an unintended low-resistance path, usually across a supply.
- **Silkscreen:** the printed labels on a PCB.
- **SMD (Surface-Mount Device):** a component soldered onto pads rather than through holes.
- **Solder:** a low-melting alloy used to join electrical connections.
- **Solder sucker:** a spring-loaded vacuum pump for removing solder.
- **Source:** the MOSFET terminal connected to ground in a low-side switch (N-channel); also any supply of power.
- **SPICE (Simulation Program with Integrated Circuit Emphasis):** the standard circuit simulation engine and netlist format.
- **SPR (Standard Power Range):** USB PD at 5, 9, 15 and 20 V up to 100 W.
- **SSR (Solid-State Relay):** an optocoupler-driven semiconductor switch.
- **Stripboard:** perfboard with copper strips along rows.

### T

- **Tantalum capacitor:** a compact polarized capacitor.
- **Test point:** a pad or pin on a board placed for easy probing.
- **Thermal resistance ($\theta_{JA}$):** temperature rise per watt from junction to ambient air.
- **Thermal runaway:** a self-accelerating overheating reaction, especially in lithium cells.
- **Thevenin equivalent:** a single voltage source and series resistor that represent a network.
- **Threshold voltage ($V_{GS(th)}$):** the gate voltage at which a MOSFET barely begins to conduct.
- **Through-hole:** components with leads that pass through holes in the board.
- **Time constant (τ):** $RC$; the time to reach 63% of a step.
- **Tinning:** coating a tip or wire with fresh solder.
- **TLC555:** a low-power CMOS 555 timer.
- **TO-92 / TO-220:** small plastic and larger tab-mounted transistor and regulator packages.
- **Tolerance:** the allowed variation of a part's value, such as ±5%.
- **TP4056:** a single-cell lithium-ion charger IC common on hobby modules.
- **Trace:** a copper connection on a PCB.
- **Transformer:** coupled coils that change AC voltage levels.
- **Transistor:** a semiconductor device that switches or amplifies.
- **Trigger:** the oscilloscope setting that starts each sweep at the same point in a signal.
- **Trigger board (USB PD):** a small board that negotiates a chosen voltage from a USB PD charger.
- **Trimmer:** a small adjustable potentiometer set once during calibration.
- **True RMS:** a meter that computes RMS correctly for non-sine waveforms.

### U

- **USB PD (USB Power Delivery):** the USB protocol for negotiating higher voltages and power.
- **USB-C:** the reversible USB connector, with CC pins for power detection.

### V

- **Via:** a plated hole connecting PCB layers.
- **Volt (V):** the unit of voltage.
- **Voltage:** the electrical potential difference between two points.
- **Voltage divider:** two resistors producing a fraction of a voltage.
- **Voltage regulator:** a circuit that holds an output voltage steady.

### W

- **Watt (W):** the unit of power.
- **Watt-hour (Wh):** a unit of energy; one watt for one hour.
- **Wine:** a compatibility layer that runs Windows programs, such as LTspice, on Linux.
- **Wiper:** the moving contact of a potentiometer.

### Z

- **Zener diode:** a diode designed to conduct in reverse at a set voltage.

---

## Appendix C: Where to Learn More

### Books

- ***The Art of Electronics*** (Paul Horowitz and Winfield Hill, Cambridge University Press): the classic practical reference. Dense, opinionated and full of real circuits; grow into it.
- ***Learning the Art of Electronics*** (Thomas Hayes and Paul Horowitz, Cambridge): the lab-course companion, built around hands-on exercises.
- ***Practical Electronics for Inventors*** (Paul Scherz and Simon Monk, McGraw-Hill): broad and friendly, with lots of formulas and practical circuits.
- ***Make: Electronics*** (Charles Platt, Make Community): learn by discovery, one experiment at a time; a great first book.
- ***Encyclopedia of Electronic Components*** (Charles Platt, Make): what each part does and how to use it.
- ***Getting Started in Electronics*** (Forrest M. Mims III): the beloved hand-drawn notebook that started many engineers.
- ***Practical Electronics: Components and Techniques*** (John M. Hughes, O'Reilly): a solid tour of parts, tools and bench practice.
- ***Electronics for Kids*** (Øyvind Nydal Dahl, No Starch Press): simple projects; good for anyone starting from zero, not just kids.
- ***Hacking Electronics*** (Simon Monk, McGraw-Hill): practical recipes for modules, Arduino and repairs.

### Official docs and tools

- **KiCad documentation and Getting Started guide** (docs.kicad.org): the official route through schematic, layout and fabrication.
- **LTspice** (analog.com/ltspice): downloads, examples and model libraries.
- **ngspice manual** (ngspice.sourceforge.io): the SPICE reference.
- **Falstad CircuitJS** (falstad.com/circuit): the browser simulator, with dozens of built-in example circuits.
- **Manufacturer application notes** from Texas Instruments, Analog Devices, onsemi, Infineon and others: free, practical design guides for regulators, op-amps and MOSFETs.
- **EPA and CPSC lithium battery pages** (epa.gov, cpsc.gov): safe use, charging and recycling.

### Websites

- **All About Circuits** (allaboutcircuits.com): a free online textbook from DC through semiconductors.
- **SparkFun Learn** and **Adafruit Learning System**: clear tutorials on parts, soldering and tools.
- **Electronics Tutorials** (electronics-tutorials.ws): concise explanations of components and circuits.

### YouTube channels

- **EEVblog** (Dave Jones): test gear, teardowns and the occasional rant; great on multimeters and safety.
- **w2aew** (Alan Wolke): excellent oscilloscope and RF fundamentals.
- **GreatScott!**: approachable project builds with the "why" explained.
- **Ben Eater**: builds computers from basic chips on breadboards; a masterclass in clean breadboarding.
- **Phil's Lab**: PCB design and KiCad, from beginner to advanced.
- **Afrotechmods**: short, clear explanations of components.

### Communities

- **r/AskElectronics** and **r/electronics** on Reddit: friendly help if you post a schematic and clear photos.
- **Electrical Engineering Stack Exchange**: precise answers to precise questions.
- **EEVblog forum**: test gear, design and repair discussions.
- **KiCad forum** (forum.kicad.info): layout and tool help.
- **Local makerspaces and hackerspaces**: tools, classes and people who've already made your mistake.

### Hands-on practice

- **Learn-to-solder kits:** cheap kits with a PCB and parts; build several.
- **Falstad CircuitJS example circuits:** open, modify and break them.
- **Your own Bench Buddy variations** (Section 39's list).

### Sibling Pro Enough guides

- *The "Pro Enough" Guide to Embedded Electronics: ESP32, Raspberry Pi & Arduino*: microcontrollers, buses and firmware.
- *The "Pro Enough" Guide to Building Lasers, Sonar & Sensing Devices*: sensors and measurement.
- *The "Pro Enough" Guide to Physics*: electricity and magnetism.
- *The "Pro Enough" Guide to Ham Radio & Emergency Communications*: RF, antennas and radio measurement.
- *The "Pro Enough" Guide to Trigonometry*, *Calculus*, *Differential Equations* and *Linear Algebra*: the math behind AC, RC circuits and circuit equations.
- *The "Pro Enough" Guide to Python*: for the calculation scripts.

---

## Appendix D: Answers to the Try It Yourself Problems

Numeric answers were computed with `code/check_answers.py` and `code/bench_buddy_calcs.py`.

**§1.** Open-ended. Example (a wireless mouse): energy from an AA cell; senses motion with an optical sensor and button presses; drives a radio link and an LED.

**§2.** Open-ended: the checklist should name the iron's stand, a fire extinguisher or fire blanket, ventilation, a non-flammable charging spot, and glasses.

**§3.** (a) $Q = It = 2 \times 1800 = 3600\ \text{C}$. (b) $2000\ \text{mA} \times 0.5\ \text{h} = 1000\ \text{mAh}$.

**§4.** (a) $9/470 \approx 19.1\ \text{mA}$. (b) $9 \times 0.0191 \approx 172\ \text{mW}$. (c) No: 172 mW is about 69% of 250 mW; it works but runs warm, so use ½ W. (d) $5 \times 2.4 = 12\ \text{W}$.

**§5.** Open-ended.

**§6.** Typical results: a fresh alkaline AA reads about 1.5–1.6 V, a used one less (often 1.2–1.4 V). Resistors should read within their tolerance. In continuity mode, each five-hole column beeps to its neighbors in the same column and the rails beep along their length (unless split).

**§7.** Expected current $(5 - 2.0)/330 \approx 9.1\ \text{mA}$. The LED and resistor voltages add up to the supply (KVL).

**§8.** (a) $12 \times 3.3/13.3 \approx 2.98\ \text{V}$. (b) $3.3\text{k} \parallel 10\text{k} = 2.48\ \text{k}\Omega$, so $12 \times 2.48/12.48 \approx 2.39\ \text{V}$. (c) A drop of about 20%.

**§9.** (a) $V_{th} \approx 2.98\ \text{V}$, $R_{th} = 10\text{k}\parallel3.3\text{k} \approx 2.48\ \text{k}\Omega$. (b) $2.98 \times 10/(2.48 + 10) \approx 2.39\ \text{V}$: the same. (c) $9 - V_X = V_X/2 + V_X/3$, so $V_X = 9/(1 + \tfrac12 + \tfrac13) \approx 4.91\ \text{V}$.

**§10.** (a) R1 (to +5 V) and the potentiometer's wiper. (b) The cathodes of the three LEDs (each through the LED to its 150 Ω resistor and +5 V). (c) The 100 kΩ gate pull-down resistor.

**§11.** (a) 330 Ω ±5%; 22 kΩ ±5%; 100 kΩ ±5%. (b) 560 Ω ±1%. (c) 222 = 2.2 kΩ; 1R0 = 1.0 Ω. (d) $5^2/100 = 0.25\ \text{W}$: exactly the rating, so too hot; use a ½ W or 1 W part.

**§12.** (a) The tap reads about 2.88 V unloaded and drops to about 2.18 V with a 10 kΩ load. (b) It picks 300 Ω (an E24 value) for exactly 10.0 mA; with `--series E12` it picks 330 Ω for 9.1 mA.

**§13.** (a) $\tau = 47\text{k} \times 22\mu \approx 1.03\ \text{s}$; about 99% after $5\tau \approx 5.2\ \text{s}$. (b) 473 = 47 nF. (c) $\tfrac12 \times 470\mu \times 12^2 \approx 0.034\ \text{J}$.

**§14.** (a) $\tfrac12 \times 0.01 \times 0.2^2 = 200\ \mu\text{J}$. (b) $0.01 \times 0.2/(5 \times 10^{-6}) = 400\ \text{V}$.

**§15.** (a) $(9 - 3.3)/0.005 = 1140\ \Omega$; use 1.1 kΩ (E24), about 5.2 mA. (b) About 4.3 V with silicon (0.7 V drop); about 4.6–4.8 V with a Schottky. (c) About 0.5–0.7 V forward and "OL" in reverse.

**§16.** (a) $(5 - 3.1)/0.010 = 190\ \Omega$; round up to 220 Ω, giving about 8.6 mA. (b) The LEDs drop 4.0 V, leaving 5.0 V: $5.0/0.015 \approx 333\ \Omega$. 330 Ω gives 15.2 mA and dissipates about 76 mW (fine on ¼ W); rounding up to 390 Ω gives about 12.8 mA.

**§17.** (a) $I_B = 100/10 = 10\ \text{mA}$; $R_B = (3.3 - 0.7)/0.01 = 260\ \Omega$; use 240 Ω (about 10.8 mA). Check that the pin can source that much; many can't, which is a good reason to use a logic-level MOSFET instead. (b) A flyback diode across the coil, cathode to the positive supply, anode to the collector.

**§18.** (a) $3^2 \times 0.035 \approx 0.32\ \text{W}$. (b) $0.040 \times 5.3 \approx 0.21\ \text{V}$ and $0.040^2 \times 5.3 \approx 8.5\ \text{mW}$. (c) It holds the gate at 0 V, keeping the MOSFET off when the driving pin is floating or unpowered.

**§19.** (a) Need $R_f/R_g = 4$. With E12 parts, $R_f = 39\ \text{k}\Omega$ and $R_g = 10\ \text{k}\Omega$ give 4.9; $33\ \text{k}\Omega$ and $8.2\ \text{k}\Omega$ give about 5.02. (b) The output is low until the + input passes 2.5 V, then snaps high. (c) The open-collector output can only pull low; the resistor supplies the high level.

**§20.** (a) $12/400 = 30\ \text{mA}$ and $12^2/400 = 0.36\ \text{W}$; yes, 30 mA is well within a 2N7000's 200 mA (add a flyback diode). (b) $(5 - 1.2)/0.010 = 380\ \Omega$; 390 Ω gives about 9.7 mA.

**§21.** (a) 0.5 ms. (b) Peak 1.65 V; RMS $1.65/\sqrt2 \approx 1.17\ \text{V}$. (c) Average $12 \times 0.25 = 3\ \text{V}$; RMS $12\sqrt{0.25} = 6\ \text{V}$.

**§22.** (a) 7.4 V nominal, 8.4 V full, 3000 mAh, $7.4 \times 3 = 22.2\ \text{Wh}$. (b) $3000/500 = 6\ \text{h}$. (c) 1.5 A.

**§23.** (a) $(9 - 3.3) \times 0.05 \approx 0.29\ \text{W}$ wasted; efficiency $3.3/9 \approx 37\%$; the battery supplies 50 mA. (b) $3.3 \times 0.05/0.85 \div 9 \approx 21.6\ \text{mA}$. (c) $0.285 \times 60 \approx 17\ ^\circ\text{C}$.

**§24.** (a) 60 W. (b) $65/20 = 3.25\ \text{A}$, above the 3 A limit of ordinary USB-C cables, so it needs a 5 A-rated (e-marked) cable. (c) A short or reversed part (power off, check continuity rail to ground), and whether 50 mA is simply too low for the circuit's normal draw or a large capacitor's inrush.

**§25.** (a) $1/(2\pi \times 4.7\text{k} \times 10\text{n}) \approx 3.4\ \text{kHz}$. (b) $C = 1/(2\pi \times 1000 \times 10^4) \approx 15.9\ \text{nF}$; 15 nF gives about 1.06 kHz. (c) About $1.06/10 \approx 0.11$, or roughly 11%.

**§26.** (a) 3.3 V. (b) $2.5 \times 0.2\ \text{ms} = 0.5\ \text{ms}$, so 2 kHz. (c) 5 V: the reading is ten times too low.

**§27.** (a) $f = 1.44/((1\text{k} + 9.4\text{k}) \times 100\text{n}) \approx 1.38\ \text{kHz}$; duty $= 5.7/10.4 \approx 55\%$. (b) $C = 5/(1.1 \times 470\text{k}) \approx 9.7\ \mu\text{F}$; a 10 µF part gives about 5.2 s. (c) About ten seconds for ten blinks (each about 1.0 s).

**§28.** From the onsemi datasheet: (a) 60 V; (b) 200 mA; (c) 5.3 Ω maximum at $V_{GS} = 4.5\ \text{V}$, $I_D = 75\ \text{mA}$ (some older revisions list a slightly higher figure); (d) roughly 0.8 V to 3 V. Yes: 40 mA is well under the rating, and even at the worst-case $R_{DS(on)}$ it drops only about 0.2 V.

**§29.** Open-ended practice.

**§30.** Open-ended practice: DRC should report zero errors and zero unconnected items.

**§31.** Reuse power, sensing and driving; add a button and a 555 in monostable mode (Section 27) set to about 30 s (for example 1.1 × 270 kΩ × 100 µF ≈ 30 s), with the comparator gating it.

**§32.** (a) $1000/3500 \approx 0.29\text{C}$. (b) $2000/0.3 \approx 6700\ \text{h}$, about 278 days. (c) B+/B− bypass the protection MOSFETs, so the load wouldn't be disconnected on overdischarge or a short.

**§33.** (a) Lower threshold: $100\text{k}\parallel470\text{k} \approx 82.5\ \text{k}\Omega$, giving about 2.26 V; the upper threshold rises to about 2.72 V, so the window widens to about 460 mV (more hysteresis). (b) $5 \times 29.7/(10 + 29.7) \approx 3.74\ \text{V}$, above both thresholds: daylight, LEDs off. (c) The output would then go high in light, so the LEDs would run in daylight and stay off in the dark.

**§34.** (a) $C = 1/(5000 \times 0.693 \times 101\text{k}) \approx 2.9\ \text{nF}$; a standard 2.7 nF gives about 5.3 kHz. (b) An extra 2.82 mA at 5 V costs about $5 \times 2.82/(0.85 \times 3.7) \approx 4.5\ \text{mA}$ more from the cell, all day: more than four times the original standby drain. (c) LEDs' forward voltages differ slightly, so with one shared resistor the lowest-$V_f$ LED would hog the current and the brightness would be uneven.

**§35.** (a) $8 \times 20.1 + 16 \times 1.9 \approx 191\ \text{mAh/day}$, so $2000/191 \approx 10.5$ days. (b) Including the $(1 - 0.6) \times 5.0 = 2.0\ \text{mA}$ pin-7 `R1` drain, rail $0.6 \times 40 + 0.61 + 2.0 \approx 26.6\ \text{mA}$; cell $5 \times 26.6/(0.85 \times 3.7) \approx 42.3\ \text{mA}$; about 47 hours (or 24.6 mA rail / 39 mA cell / 51 h with the pin-3 PWM fix). (c) About 6.8 days per charge as drawn (or 13.2 days with the pin-3 PWM fix).

**§36.** Open-ended: a good plan puts the socket so D1, D2 and C5 sit beside pins 2, 6 and 7, with C6 beside pin 5.

**§37.** Open-ended practice.

**§38.** (1) Check the RESET pin (pin 4): high in daylight means the comparator isn't pulling it low or the test link is still in place. (2) Measure the comparator's inputs: is node A above the reference in daylight? (3) Measure the 555 output: steady high means it isn't oscillating, so check C5, D1, D2 and the pot wiring. (4) Measure the MOSFET gate and drain: if the gate is low but the drain is low too, the MOSFET is damaged or in backward.

**§39.** Open-ended.
