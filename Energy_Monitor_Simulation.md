---
layout: default
title: "AC circuit simulation"
permalink: /ac_circuit/
author_profile: false
---
A small simulation of an alternating current circuit with a heater and an inductive motor. 
Easy toy model for a future energy monitor I will build with a small computer
and actual data fed from an analog-digital converter.

Kirchhoff's current and voltage laws are checked numerically at each time
step; the worst residuals are at machine precision, confirming the solution
is self-consistent.

![Outlet voltage and cumulative energy for the AC circuit simulation](/Website/scripts_folder/simple_energy_monitor.png)

*Top:* outlet RMS voltage, zoomed vertically — the drop when the motor
switches on reflects the extra current through the grid and line
resistances. *Bottom:* cumulative energy; the slope changes at each
switching event. Total consumption over the simulated 30 s is
approximately 4.67 Wh.

[View the simulation code](/Website/scripts_folder/ac_circuit_simulation.py)
