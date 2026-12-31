"""Part 1: the antenna pattern. The data is described in DATA.md."""
import matplotlib.pyplot as plt
import numpy as np

from drone import register_grid_antenna


class Antenna:
    def __init__(self, file="uav_patch_bottom.csv.gz"):
        self.file = file

    def read(self):
        """Read the antenna's fields and their angles"""
        # TODO:  Read self.file into two complex tables, 91 inclinations by 180 azimuths.
        #   self.theta[i] and self.phi[j] are the angles of row i and column j, in radians
        #   self.E_theta[i,j] and self.E_phi[i,j] are the fields there. See DATA.md for the columns.
        #   NumPy and pandas read the compressed file as it is
        self.theta = ...
        self.phi = ...
        self.E_theta = ...
        self.E_phi = ...

    def scale(self):
        """Scale the fields to directivity"""
        # TODO:  Scale the fields E_theta and E_phi so that |C_theta|^2 + |C_phi|^2 is the directivity, in linear scale
        self.C_theta = ...
        self.C_phi = ...

    def show(self):
        """Print the directivity in a few directions, and plot V and H"""
        # TODO:  Print the peak directivity and its direction, the directivity straight down, and the
        #   average directivity around the horizon, in dBi. Then average the directivity around the circle
        #   at each inclination, and print the smallest theta where that average is 0 dBi or more

        # TODO:  Plot |C_theta|^2 (V) and |C_phi|^2 (H) in dBi, against theta and phi, and return the figure.
        #   The lab saves it as results/patterns.png
        fig, ax = plt.subplots(1, 2, figsize=(12, 4.2), dpi=110, layout="constrained")

    def register(self):
        """Given: let Sionna use the antenna by its name, "drone". Parts 3 and 4 call this"""
        register_grid_antenna("drone", self.C_theta, self.C_phi)
