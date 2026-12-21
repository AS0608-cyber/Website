"""Modelling an Alternating Current electrical circuit containing a resistance (in form of a heater) and an inductive motor.

It calculates voltage and cumulative energy consumption over time.
"""

import math
import matplotlib.pyplot as plt

# Supply and circuit values
SUPPLY_V = 230.0       # Effective mains voltage. Voltage is the electrical potential between two points. 
                       # Take instantaneous voltage, square it, calculate mean over a period and then square root. 
                       # sqrt(mean((voltage(t))^2)))
FREQUENCY = 50.0       # mains frequency, i.e. complete oscillations per second [Hz]
R_GRID = 0.05          # source resistance, i.e. voltage on current [ohm]
R_LINE = 0.25          # cable resistance [ohm]
R_HEATER = 60.0        # heater resistance [ohm]
R_MOTOR = 100.0        # motor resistance [ohm]
L_MOTOR = 0.3          # motor inductance, i.e. how much a conductor opposes change in current, voltage/(current/time) or ohms per second [H]

# Simulation settings
DURATION = 30.0       # total simulation time [s]
DT = 0.05             # calculation time step [s]


def load_state(time_s):
    """Return whether the heater and motor are on at this time."""
    if time_s < 5.0:
        return False, False
    elif time_s < 12.5:
        return True, False
    elif time_s < 20.0:
        return True, True
    elif time_s < 26.0:
        return False, True
    else:
        return False, False

_max_kcl = _max_kvl = 0.0

def calculate_outlet_voltage_and_power(heater_on, motor_on):
    """Calculate outlet RMS voltage and appliance active power."""
    global _max_kcl, _max_kvl
    omega = 2 * math.pi * FREQUENCY

    # Alternating Current impedance of each appliance branch
    z_heater = complex(R_HEATER, 0)
    z_motor = complex(R_MOTOR, omega * L_MOTOR)

    # Combine the heater and motor, which are connected in parallel
    if heater_on and motor_on:
        z_load = z_heater * z_motor / (z_heater + z_motor)
    elif heater_on:
        z_load = z_heater
    elif motor_on:
        z_load = z_motor
    else:
        # No appliance is connected, so there is no current or voltage drop
        return SUPPLY_V, 0.0

    # The grid resistance and cable resistance are in series with the load
    z_total = R_GRID + R_LINE + z_load
    # With Ohm's Law we get
    current = SUPPLY_V / z_total
    outlet_voltage = current * z_load

    # Kirchhoff's Current Law (KCL)
    # Total current equals the sum of branch currents
    i_heater = outlet_voltage / z_heater if heater_on else 0
    i_motor = outlet_voltage / z_motor if motor_on else 0

    kcl_error = abs(current - i_heater - i_motor)

    # Kirchhoff's Voltage Law (KVL)
    # Supply voltage equals all voltage drops around the loop
    v_grid = current * R_GRID
    v_line = current * R_LINE

    kvl_error = abs(SUPPLY_V - v_grid - v_line - outlet_voltage)

    _max_kcl = max(_max_kcl, kcl_error)
    _max_kvl = max(_max_kvl, kvl_error)


    # Real part of complex power gives active power in watts
    power = (outlet_voltage * current.conjugate()).real
    return abs(outlet_voltage), power


# Run the simulation and accumulate energy
number_of_steps = int(DURATION / DT)
times = [step * DT for step in range(number_of_steps + 1)]
outlet_voltages = []
energy_wh = [0.0]
energy = 0.0

for step in range(number_of_steps):
    heater_on, motor_on = load_state(times[step])
    voltage, power = calculate_outlet_voltage_and_power(heater_on, motor_on)
    outlet_voltages.append(voltage)

    # Energy = power per time / 3600 [Wh=W*t/60*60=J/3600], normalizing because we want Watt-hours rather than Joules
    energy += power * DT / 3600.0
    energy_wh.append(energy)

# Repeat the last voltage so the step plot reaches the end of the simulation
outlet_voltages.append(outlet_voltages[-1])

print(f"Total energy used: {energy_wh[-1]:.3f} Wh")
print(f"Worst KCL residual: {_max_kcl:.2e} V")
print(f"Worst KVL residual: {_max_kvl:.2e} V")
# Plot only the two requested quantities
fig, axes = plt.subplots(2, 1, figsize=(9, 6), sharex=True)

axes[0].step(times, outlet_voltages, where="post")
axes[0].set_ylabel("Outlet voltage [V RMS]")
axes[0].set_title("Outlet voltage (zoomed vertical scale)")
axes[0].set_ylim(228.3, 230.2)
axes[0].grid(True)

axes[1].plot(times, energy_wh)
axes[1].set_xlabel("Time [s]")
axes[1].set_ylabel("Cumulative energy [Wh]")
axes[1].set_title("Cumulative energy consumption")
axes[1].grid(True)

fig.tight_layout()
fig.savefig("simple_energy_monitor.png", dpi=300, bbox_inches="tight")
plt.show()
