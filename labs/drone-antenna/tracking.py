"""Part 4: the link, with the ground antenna tracking the drone."""
import numpy as np
from scipy.spatial.transform import Rotation

from drone import evaluate
from flightpath import local_angles
from link import net_loss, show_link


class LinkTrack:
    def __init__(self, antenna, path, up):
        self.antenna, self.path, self.up = antenna, path, up    # your objects from Parts 1 to 3

    def track(self):
        """Point the ground antenna at the drone, and simulate again"""
        self.antenna.register()                     # Sionna knows your antenna by its name, "drone"

        # TODO:  Point the ground antenna at the drone at each time, with no roll, and repeat Part 3.
        #   loss_track is n by 2, for V and H, and gain_track[i] is the gain of the ground antenna
        self.loss_track = ...
        self.gain_track = ...

    def show(self):
        """Print the same numbers, and make the same plots, as in Part 3"""
        # Given. It uses your show_link(), from link.py
        return show_link(self.path.t, self.up.loss_iso, self.loss_track, self.up.gain_drone, self.gain_track,
                         "Ground antenna tracking the drone")
