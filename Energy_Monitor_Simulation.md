---
layout: single
title: "AC circuit simulation"
permalink: /ac_circuit/
author_profile: false
---
A small simulation of an alternating current circuit with a heater and an inductive motor. 
Easy toy model for a future energy monitor I will build with a small computer
and actual data fed from an analog-digital converter.

As a self-consistency check, Kirchhoff's current and voltage laws are checked numerically at each time
step; the worst residuals are at machine precision, which shows the code solves the circuit equations
correctly. It is just an a priori numerical sanity check, not an experimental verification.

![Outlet voltage and cumulative energy for the AC circuit simulation](/Website/scripts_folder/simple_energy_monitor.png)

*Top:* 
Effective voltage. Small (hence the plot is zoomed in vertically)
drops in voltage are cause by the switching on of the motor because of the following: 
By Kirchhoff's current law, the total current increases with a switching on of the motor, adding to the current of the heater and the total impedance gets lowered. 
By Ohm's law, the Δ in current and the line resistance produce an extra voltage drop. By Kirchhoff's voltage law the extra voltage
needs to come from the outlet, thus the drop.


*Bottom:* cumulative energy, power integrated over time: E=∫Pdt. Thanks to the fundamental theorem of calculus, 
the slope corresponds to the instantaneous power at each moment. So it is flat when everything is switched off, steepest when 
both heater and motor are on, and positive but less steep when only the motor is on. changes at each
switching. The cumulative energy over the simulated 30 s is
approximately 4.67 Wh.

- [View the code on GitHub](https://github.com/AS0608-cyber/Energy-Monitor/blob/main/code-simulation.py)
- [Download the code](/Website/scripts_folder/simple_energy_monitor.py)
