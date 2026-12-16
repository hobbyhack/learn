---
title: Meet the printer
track: 3d-printing
order: 1
idea: You can name the parts of the printer, read its temperatures, and you know when it is safe to reach in
status: written     # idea, written, modelled, printed, taught
print_minutes:
filament_grams:
needs: [the printer's manual, a timer, a pencil, the safety checklist]
builds_on: []
---
# Lesson 1: Meet the printer

A 3D printer melts plastic and draws with it, one thin layer on top of another. To melt
plastic it gets much hotter than an oven. In this lesson you learn what each part does, how
to read how hot it is, and when it is safe to put your hand in.

You do not print anything new in this lesson. You run an experiment on the printer itself.

**Do this lesson together with a grown-up.** Find things on the screen together and take
your time. This is not a race.

## You need

- The printer, with its manual close by
- A timer (a phone works)
- A pencil
- The safety checklist: `3d-printing/01-meet-the-printer/safety-checklist.md`, printed on paper

## Part 1: Find the parts

Do this with the printer **switched on but cold**. Look and point. Do not touch yet.

| Part | What it does | Found it? |
|---|---|---|
| **Filament** | The plastic, wound on a spool like thick thread | |
| **Extruder** | A motor with a gear that pushes the filament along | |
| **Hot end** | The heater that melts the filament | |
| **Nozzle** | The small metal tip the melted plastic comes out of. The hottest part | |
| **Bed** (or build plate) | The flat plate the print sits on. It is heated too | |
| **Fans** | One keeps the hot end from overheating. One cools the plastic after it comes out | |
| **Belts and rods** | They move the nozzle and the bed | |
| **End switches or sensors** | They tell the printer it has reached the end of its travel. Some are hidden inside | |
| **Screen** | Where the printer tells you what it is doing, and how hot it is | |
| **Power switch** | Turns everything off. Know where it is before you need it | |

Printers move in three directions. They are named **X** (left and right), **Y** (front and
back) and **Z** (up and down).

### Home it first

When a printer is switched on, it does not know where its nozzle is. Someone may have pushed
it by hand while it was off. So before it moves anywhere, it has to **home**.

To home, the printer moves slowly in each direction until it reaches the end and a switch or
sensor tells it "stop, you are here". That place is called **home**. It is the printer's
zero, like the 0 on a ruler. From then on the printer counts every move from home, so it
always knows where the nozzle is.

A printer that moves before it has homed is guessing. It can drive the nozzle into the bed or
bang into the end of a rail. Many printers will not let you move anything until they have
homed.

1. Check the bed is clear and all hands are out.
2. Find **Home** on the screen and pick it (it may be called **Home all** or **Auto home**,
   or show a little house).
3. Watch. Which direction does it home first? Can you see or hear the moment it finds the end?

A printer also homes by itself at the start of every print.

### Now move it

Find the move controls on the screen. Move each direction a little at a time and watch what
moves. On some printers the bed slides towards you. On others only the nozzle moves and the
bed goes down.

Write down what moves on your printer:

| Direction | What moves on my printer? |
|---|---|
| X | |
| Y | |
| Z | |

## Part 2: Read the temperatures

Find the temperatures on the screen. There are two you need: the **nozzle** and the **bed**.
Each one usually shows two numbers:

- what it **is** now
- what it is **trying to reach** (the target). A target of 0 means the heater is off.

Temperatures on a printer are in degrees Celsius, written **°C**. Here are some to compare:

| Thing | Temperature |
|---|---|
| A room | about 20 °C |
| Your body | 37 °C |
| A hot bath | about 40 °C |
| The bed, printing PLA | about 60 °C |
| Water boiling | 100 °C |
| The nozzle, printing PLA | about 200 °C to 220 °C |

The nozzle is twice as hot as boiling water. **It looks exactly the same hot or cold.** It
does not glow. It does not smoke. The only way to know is to read the screen.

Write down what your printer shows right now:

| | Is now | Target |
|---|---|---|
| Nozzle | °C | °C |
| Bed | °C | °C |

## The 40 rule

> **Hands stay out until the nozzle and the bed both read below 40 °C.**

Why 40? Your body is 37 °C, so something at 40 °C feels warm, like bath water. It cannot
burn you. A metal plate at 60 °C can burn skin in a few seconds. A nozzle at 200 °C burns
the moment you touch it.

So before you reach in, every time: **look at the screen, read both numbers, say them out
loud.**

## Part 3: The cooling experiment

How long does your printer take to become safe? Nobody can tell you. It is different for
every printer. You are going to measure it.

### Guess first

Write your guesses before you start.

| My guess | |
|---|---|
| Minutes for the nozzle to cool from 200 °C to below 40 °C | |
| Minutes for the bed to cool from 60 °C to below 40 °C | |
| Which gets below 40 °C first, the nozzle or the bed? | |

### Do it

1. Find the way to heat the printer for PLA on the screen (often called **Preheat PLA**):
   nozzle to 200 °C, bed to 60 °C. Nothing is printed.
2. Watch the numbers climb. Which gets to its target first?
3. When both are at their targets, turn the heaters off (often called
   **Cooldown**). Start the timer at the same moment.
4. Every minute, read both numbers and write them in the table. Keep your hands out.
5. Stop when both are below 40 °C.

| Minute | Nozzle °C | Bed °C |
|---|---|---|
| 0 | 200 | 60 |
| 1 | | |
| 2 | | |
| 3 | | |
| 4 | | |
| 5 | | |
| 6 | | |
| 8 | | |
| 10 | | |
| 12 | | |
| 15 | | |
| 20 | | |
| 25 | | |
| 30 | | |

Add rows if you need them.

### Look at your numbers

- How many minutes until the nozzle was below 40 °C? Until the bed was?
- Were your guesses close?
- How many degrees did the nozzle drop in the first minute? In the last minute you wrote
  down? Which was bigger?
- Draw a graph: minutes along the bottom, temperature up the side, one line for the nozzle
  and one for the bed.

## Why it happens

Heat moves from hot things to cooler things. The bigger the difference, the faster it moves.
A nozzle at 200 °C in a 20 °C room is 180 degrees hotter than the air, so it loses heat fast.
At 50 °C it is only 30 degrees hotter, so it loses heat slowly. That is why your line on the
graph is steep at the start and nearly flat at the end. The last few degrees take the longest.

Size matters too. The nozzle is a small piece of metal with a fan blowing on it. The bed is a
big plate that holds much more heat and has no fan. A big thing has more heat to get rid of.

This is why "it has been off for a while" is not good enough. The end of cooling is slow, and
you cannot see heat. Read the screen.

## Use it

1. Write your two cooling times on the safety checklist. Now it is the checklist for **your**
   printer.
2. Go through the checklist together, one line at a time.
3. Put it up next to the printer.
4. Now print the sample model that came with your printer, and use the checklist for the
   first time: before, during and after.

## Go further

- Do the experiment again with the door or lid open (if your printer has one), or with the
  room window open. Does it cool faster?
- If the printer is switched off at the wall while hot, the screen is dark and the fans stop.
  Will it cool faster or slower without the fan? Why can you not check?

## For the grown-up or teacher

- **Do it together.** The lesson does not say who presses what. Finding Home, Preheat and
  Cooldown on the screen is part of what is being learned, so let the learner find and press
  them. The bounds are the 40 rule and hands out while anything is hot or moving, and they
  hold for everyone at the printer, you included.
- **Check the manual first** for your printer's own warnings and for where Preheat and
  Cooldown are on the screen. The names differ between makers. If the manual gives a
  different safe temperature or a stricter rule, use the manual's.
- The temperatures here are typical for PLA. Other plastics run hotter: PETG at about
  230 °C to 250 °C with the bed at about 70 °C to 80 °C.
- Some printers show Fahrenheit. 40 °C is 104 °F, 60 °C is 140 °F, 200 °C is 392 °F.
- Many printers keep the hot end fan running after a print until the nozzle has cooled to a
  set point. A fan that is still running is a sign the nozzle is still hot. A fan that has
  stopped is not proof that it is cool.
- **Power off while hot** is the case the screen cannot help with. Agree on a waiting time for
  it and write it on the checklist. Use the longer of the two times the learner measured,
  doubled, because the fan is not running.
- The experiment takes 30 to 45 minutes, most of it waiting. The graph can be drawn while
  the bed finishes cooling.
- With a group: one reader calls the numbers, one keeps time, one writes. Swap every five
  minutes.

## Tested on

Not tested yet. Nobody has run this lesson with a learner.

| Date | Printer | Nozzle | Filament | Slicer and profile | Result |
|---|---|---|---|---|---|
