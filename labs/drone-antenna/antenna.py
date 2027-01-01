"""Part 1: the antenna pattern. The data is described in DATA.md."""
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd

from drone import register_grid_antenna


class Antenna:
    def __init__(self, file="uav_patch_bottom.csv.gz"):
        self.file = file
        self.ntheta = 91            # elevations in the file, from -90 to 90 degrees
        self.nphi = 180             # azimuths, from 0 to 358 degrees. The file also has 360, which repeats 0

    def read(self):
        """Read the antenna's fields and their angles"""
        # Given: the file has a row for each direction. Azimuth 360 is the same direction as 0, so leave it out
        data = pd.read_csv(self.file)
        data = data[data["Azimuth"] < 360]

        # Given: the angles along each side of the grid
        self.phi = np.radians(data["Azimuth"].unique())
        elevation = data["Elevation"].unique()      # in degrees: ntheta values, from -90 to 90

        # Given: the fields, as tables of ntheta by nphi. E_theta[i, j] is for elevation i and azimuth j
        E_theta = data["TotVReal"] + 1j*data["TotVImag"]        # V
        E_phi = data["TotHReal"] + 1j*data["TotHImag"]          # H
        self.E_theta = E_theta.to_numpy().reshape(self.ntheta, self.nphi)
        self.E_phi = E_phi.to_numpy().reshape(self.ntheta, self.nphi)

        # TODO:  Convert elevation to the course's inclination theta, in radians, with one value for each row.
        #   Elevation -90 is straight up in this file, so theta = 0 there. Elevation +90 is straight down, so theta = pi
        self.theta = ...
        return      # a good line for a breakpoint: all the variables above are set here

    def scale(self):
        """Scale the fields to directivity"""
        # TODO:  Compute scale, one positive number, so that the average total directivity over the sphere is 1.
        #   The total directivity is |C_theta|^2 + |C_phi|^2, in linear scale, with C_theta and C_phi as below.
        #   The rows of the table are not equal parts of the sphere: weight each direction by its solid angle
        raise NotImplementedError("compute scale, in scale() in antenna.py")      # replace this line with your code for scale

        # Given: both fields use the same scale factor, so the polarization stays as it was
        self.C_theta = scale * self.E_theta
        self.C_phi = scale * self.E_phi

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
