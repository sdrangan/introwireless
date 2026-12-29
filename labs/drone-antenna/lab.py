"""Lab: a drone antenna, from HFSS to a link. Run it from this folder: python lab.py

A drone transmits at 28 GHz to a ground station at the origin. The antenna data is described
in DATA.md, and drone.py has code to use as it is.
"""
import os

import matplotlib.pyplot as plt
import numpy as np
import sionna.rt as rt
from scipy.spatial.transform import Rotation

from drone import evaluate, flight, register_grid_antenna

os.makedirs("results", exist_ok=True)     # copy_results copies from here to results_final

fc = 28e9                                 # frequency, in Hz
limit = 115.                              # the link works if the net loss is below this, in dB

# ==== Part 1: the antenna pattern ====

# TODO:  Read uav_patch_bottom.csv.gz into two complex tables, 91 inclinations by 180 azimuths.
#   theta[i] and phi[j] are the angles of row i and column j, in radians
#   E_theta[i,j] and E_phi[i,j] are the fields there. See DATA.md for the columns. NumPy
#   and pandas read the compressed file as it is
# theta = ...
# phi = ...
# E_theta = ...
# E_phi = ...

# TODO:  Scale the fields so that |C_theta|^2 + |C_phi|^2 is the directivity, in linear scale
# C_theta = ...
# C_phi = ...

# Now Sionna can use the antenna by its name, "drone"
register_grid_antenna("drone", C_theta, C_phi)

# TODO:  Print the peak directivity and its direction, the directivity straight down, and the
#   average directivity around the horizon, in dBi. Then average the directivity around the circle at
#   each inclination, and print the smallest theta where that average is 0 dBi or more

# TODO:  Plot |C_theta|^2 (V) and |C_phi|^2 (H) in dBi, against theta and phi
pattern_file = "results/patterns.png"
fig, ax = plt.subplots(1, 2, figsize=(12, 4.2), layout="constrained")
fig.savefig(pattern_file, dpi=110)

# ==== Part 2: the flight ====

t, pos, R_drone = flight()                # times, positions, and the drone's orientation

# TODO:  Find the distance from the ground station, dist[i], at each time t[i]
# dist = ...


def local_angles(R, v):
    """Turn directions v (n by 3, global frame) into the frame of an antenna with orientation R.
    Returns theta and phi, in radians."""
    # TODO
    return None, None


# TODO:  Find the direction from the drone to the ground station, in the drone's frame, at each time
# theta_d, phi_d = local_angles(...)

# TODO:  Print the smallest distance, the largest angle between the ground station and the drone's
#   own straight down, and when each happens. Print the drone's pitch and roll at the largest angle

# TODO:  Plot the path from above, and against time: the distance, the drone's yaw, pitch and
#   roll, and the angles theta_d and phi_d
flight_file = "results/flight.png"
fig, ax = plt.subplots(2, 2, figsize=(12, 7), layout="constrained")
for a in ax.flat:
    a.grid(alpha=.4)
fig.savefig(flight_file, dpi=110)

# ==== Part 3: the link, with the ground antenna pointing up ====


def net_loss(tx_pattern, rx_pattern, ypr_ground):
    """Simulate the link in Sionna along the flight. ypr_ground (n by 3) is the yaw, pitch and roll
    of the ground antenna at each time, in radians. Returns the net loss in dB, a positive number,
    n by 2: column 0 is a V ground antenna, and column 1 an H ground antenna."""
    # TODO:  In an empty scene, make the drone the transmitter and the ground station the receiver.
    #   At each time, set the position and orientation, and find the path with max_depth=0.
    #   polarization="VH" puts both ground antennas in one array
    return None


# The ground antenna points straight up: yaw 0, pitch -90 degrees, roll 0
ypr_up = np.radians([0., -90., 0.])*np.ones((len(t), 1))

# TODO:  Simulate isotropic antennas at both ends, and then the real antennas: "drone" and "tr38901".
#   loss_iso has n numbers: with "iso", add the powers of the V and H columns
#   loss_up is n by 2: V and H
# loss_iso = ...
# loss_up = ...

# TODO:  Find each antenna's gain toward the other one along the flight, in dBi. Use evaluate()
#   gain_drone[i] is for the drone, and gain_up[i] for the ground antenna
# gain_drone = ...
# gain_up = ...

# TODO:  For V and for H, print the largest net loss, when it happens, and the part of the time that
#   the loss is above the limit. At the worst time for V, also print loss_iso, both gains, and the
#   polarization loss, which is what remains: loss_up - (loss_iso - gain_drone - gain_up)

# TODO:  Plot the net loss against time: isotropic, V and H, with a line at the limit.
#   Below it, plot what changes the loss for V: both gains, and minus the polarization loss
up_file = "results/link_up.png"
fig, ax = plt.subplots(2, 1, figsize=(9, 7), sharex=True, layout="constrained")
ax[0].set_title("Ground antenna pointing up")
for a in ax:
    a.grid(alpha=.4)
    a.legend(ncol=4)
fig.savefig(up_file, dpi=110)

# ==== Part 4: the link, with the ground antenna tracking the drone ====

# TODO:  Point the ground antenna at the drone at each time, with no roll, and repeat part 3.
#   loss_track is n by 2, for V and H, and gain_track[i] is the gain of the ground antenna
# loss_track = ...
# gain_track = ...

# TODO:  Make the same two plots as in part 3, and print the same numbers
track_file = "results/link_track.png"
fig, ax = plt.subplots(2, 1, figsize=(9, 7), sharex=True, layout="constrained")
ax[0].set_title("Ground antenna tracking the drone")
for a in ax:
    a.grid(alpha=.4)
    a.legend(ncol=4)
fig.savefig(track_file, dpi=110)
