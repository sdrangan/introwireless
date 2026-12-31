"""Part 2: the flight path, and the direction to the ground station."""
import matplotlib.pyplot as plt
import numpy as np

from drone import flight


def local_angles(R, v):
    """Turn directions v (n by 3, global frame) into the frame of an antenna with orientation R.
    Returns theta and phi, in radians."""
    # TODO
    raise NotImplementedError("write local_angles() in flightpath.py")


class FlightPath:
    def direction(self):
        """Find the distance and the direction to the ground station"""
        # Given: times, positions, and the drone's orientation. The ground station is at the origin
        self.t, self.pos, self.R_drone = flight()

        # TODO:  Find the distance from the ground station, dist[i], at each time t[i]
        self.dist = ...

        # TODO:  Find the direction from the drone to the ground station, in the drone's frame, at each
        #   time. Write local_angles() above, and use it here
        self.theta_d = ...
        self.phi_d = ...

    def show(self):
        """Print the closest point and the largest angle, and plot the flight"""
        # TODO:  Print the smallest distance, the largest angle between the ground station and the drone's
        #   own straight down, and when each happens. Print the drone's pitch and roll at the largest angle

        # TODO:  Plot the path from above, and against time: the distance, the drone's yaw, pitch and
        #   roll, and the angles theta_d and phi_d. Return the figure. The lab saves it as results/flight.png
        fig, ax = plt.subplots(2, 2, figsize=(12, 7), dpi=110, layout="constrained")
        for a in ax.flat:
            a.grid(alpha=.4)
