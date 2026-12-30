"""Part 3: the link, with the ground antenna pointing up. Part 4 uses net_loss() and show_link() too."""
import matplotlib.pyplot as plt
import numpy as np
import sionna.rt as rt
from scipy.spatial.transform import Rotation

from drone import evaluate
from flightpath import local_angles

fc = 28e9                                 # frequency, in Hz
limit = 115.                              # the link works if the net loss is below this, in dB


def net_loss(path, tx_pattern, rx_pattern, ypr_ground):
    """Simulate the link in Sionna along the flight. path has path.t, path.pos and path.R_drone, from
    Part 2. ypr_ground (n by 3) is the yaw, pitch and roll of the ground antenna at each time, in radians.
    Returns the net loss in dB, a positive number, n by 2: column 0 is a V ground antenna, and column 1
    an H ground antenna."""
    # TODO:  In an empty scene, make the drone the transmitter and the ground station the receiver.
    #   At each time, set the position and orientation, and find the path with max_depth=0.
    #   polarization="VH" puts both ground antennas in one array
    raise NotImplementedError("write net_loss() in link.py")


def show_link(t, loss_iso, loss, gain_drone, gain_ground, title):
    """Print where the link is worst, and plot the loss and what changes it. loss is n by 2: V and H.
    Parts 3 and 4 both call this, each with its own loss and gain_ground."""
    # TODO:  For isotropic antennas, for V and for H, print the largest net loss, when it happens, and the
    #   part of the time that the loss is above the limit. At the worst time for V and for H, also print
    #   loss_iso, both gains, and the polarization loss, which is what remains:
    #   the loss of that column - (loss_iso - gain_drone - gain_ground)

    # TODO:  Plot the net loss against time in ax[0]: isotropic, V and H, with a line at the limit.
    #   In ax[1], plot what changes the loss for V: both gains, and minus the polarization loss.
    #   Label the curves and the axes, and return the figure
    fig, ax = plt.subplots(2, 1, figsize=(9, 7), dpi=110, sharex=True, layout="constrained")
    ax[0].set_title(title)
    for a in ax:
        a.grid(alpha=.4)


class LinkUp:
    def __init__(self, antenna, path):
        self.antenna, self.path = antenna, path     # your objects from Parts 1 and 2

    def isotropic(self):
        """Simulate isotropic antennas at both ends"""
        # Given: the ground antenna points straight up, with yaw 0, pitch -90 degrees and roll 0
        self.ypr_up = np.radians([0., -90., 0.])*np.ones((len(self.path.t), 1))

        # TODO:  Write net_loss() above. Then set loss_iso, with n numbers, from net_loss with "iso" at
        #   both ends: add the powers of the V and H columns
        self.loss_iso = ...

    def simulate(self):
        """Simulate the real antennas, and find the gain of each"""
        self.antenna.register()                     # now Sionna knows your antenna by its name, "drone"

        # TODO:  Set loss_up, n by 2, from net_loss with the real antennas: "drone" and "tr38901"
        self.loss_up = ...

        # TODO:  Find each antenna's gain toward the other one along the flight, in dBi. Use evaluate()
        #   gain_drone[i] is for the drone, and gain_up[i] for the ground antenna
        self.gain_drone = ...
        self.gain_up = ...

    def show(self):
        """Print the worst times, and plot the loss and the gains"""
        # Given. You write show_link() above
        return show_link(self.path.t, self.loss_iso, self.loss_up, self.gain_drone, self.gain_up, "Ground antenna pointing up")
