"""Given code for the drone antenna lab. Use it as it is.

    register_grid_antenna(name, c_theta, c_phi)   make a Sionna antenna from fields on a grid
    evaluate(name, theta, phi)                    the fields of a Sionna antenna, in NumPy
    flight()                                      the drone's position and orientation over time
"""
import drjit as dr
import mitsuba as mi
import numpy as np
import sionna.rt as rt
from scipy.spatial.transform import Rotation


class GridPattern(rt.AntennaPattern):
    """An antenna pattern from complex fields on a grid, with linear interpolation.

    Rows: theta from 0 to 180 degrees, both ends included.
    Columns: phi from 0 up to, but not including, 360 degrees."""

    def __init__(self, c_theta, c_phi):
        c_theta, c_phi = np.asarray(c_theta), np.asarray(c_phi)
        if c_theta.ndim != 2 or c_theta.shape != c_phi.shape:
            raise ValueError("c_theta and c_phi must be tables of the same shape")
        if np.allclose(c_theta[:, 0], c_theta[:, -1]) and np.allclose(c_phi[:, 0], c_phi[:, -1]):
            raise ValueError("The first and last columns are the same direction. Drop one of them")
        self.n_theta, self.n_phi = c_theta.shape
        self.tables = [mi.Float(x.ravel().astype(np.float32))
                       for x in (c_theta.real, c_theta.imag, c_phi.real, c_phi.imag)]
        self.patterns = [self.field]

    def field(self, theta, phi):
        t = dr.clip(theta/dr.pi*(self.n_theta - 1), 0, self.n_theta - 1)
        p = phi/(2*dr.pi)*self.n_phi
        p = p - self.n_phi*dr.floor(p/self.n_phi)                     # wrap the azimuth
        i = dr.minimum(mi.UInt32(t), self.n_theta - 2)
        j = dr.minimum(mi.UInt32(p), self.n_phi - 1)
        a, b = t - mi.Float(i), p - mi.Float(j)
        j1 = dr.select(j + 1 == self.n_phi, 0, j + 1)
        x = [(1-a)*(1-b)*dr.gather(mi.Float, c, i*self.n_phi + j)
             + (1-a)*b*dr.gather(mi.Float, c, i*self.n_phi + j1)
             + a*(1-b)*dr.gather(mi.Float, c, (i+1)*self.n_phi + j)
             + a*b*dr.gather(mi.Float, c, (i+1)*self.n_phi + j1) for c in self.tables]
        return mi.Complex2f(x[0], x[1]), mi.Complex2f(x[2], x[3])


def register_grid_antenna(name, c_theta, c_phi):
    """Give Sionna an antenna. Then use it by name: PlanarArray(..., pattern=name).

    Scale the fields so that |c_theta|^2 + |c_phi|^2 is the directivity, in linear scale."""
    pattern = GridPattern(c_theta, c_phi)
    rt.register_antenna_pattern(name, lambda **kw: pattern)


def evaluate(name, theta, phi):
    """C_theta and C_phi of a Sionna antenna, at angles in radians in the antenna's own frame.

    name is "tr38901", "iso", or one that you registered. The gain is |C_theta|^2 + |C_phi|^2."""
    theta, phi = np.broadcast_arrays(theta, phi)
    array = rt.PlanarArray(num_rows=1, num_cols=1, pattern=name, polarization="V")
    c = array.antenna_pattern.patterns[0](mi.Float(theta.ravel().astype(np.float32)),
                                          mi.Float(phi.ravel().astype(np.float32)))
    return [np.broadcast_to(np.array(x.real) + 1j*np.array(x.imag), theta.size).reshape(theta.shape)
            for x in c]


def flight(dt=0.25, v_max=15., altitude=60., radius=50., x_turn=100.):
    """The drone speeds up, flies along +x past the ground station at the origin, turns back,
    and brakes to a stop.

    Returns
        t      times in seconds, n of them
        pos    positions in meters, n by 3
        R      the drone's orientation: a SciPy Rotation that holds n rotations.
               R.apply(v) takes vectors from the drone's frame to the global frame.

    Why a drone tilts: its propellers push only along its own z axis. To speed up, to turn, or
    to overcome drag, it must lean that push sideways. The sum of forces gives the direction of
    its z axis: acceleration + drag*velocity + g*(0, 0, 1). You don't need this for the lab. To
    compute it yourself, see

        R. Mahony, V. Kumar and P. Corke, "Multirotor Aerial Vehicles: Modeling, Estimation, and
        Control of Quadrotor," IEEE Robotics & Automation Magazine, 2012.
        https://doi.org/10.1109/MRA.2012.2206474
    """
    # The path, from the speed and the rate of turn
    n = 40                                              # small steps for the integrals
    h = dt/n
    def smooth(x):
        x = np.clip(x, 0, 1)
        return x**2*(3 - 2*x)
    ramp, ease, x0, y0 = 6., 2., -250., 20.
    t_turn = ramp/2 + (x_turn - x0)/v_max
    rate = v_max/radius
    t_hold = np.pi/rate
    t_end = t_turn + t_hold + ease + (x_turn - x0)/v_max + ramp/2
    t = np.arange(0, t_end + dt, h)
    speed = v_max*(smooth(t/ramp) - smooth((t - t_end + ramp)/ramp))
    turn = -np.cumsum(rate*(smooth((t - t_turn)/ease) - smooth((t - t_turn - t_hold)/ease)))*h
    vel = np.stack([speed*np.cos(turn), speed*np.sin(turn), 0*t], axis=1)
    pos = np.array([x0, y0, altitude]) + np.cumsum(vel, axis=0)*h
    t, turn, vel, pos = t[::n], turn[::n], vel[::n], pos[::n]

    # The tilt, from the sum of forces
    g, drag = 9.8, 0.15                                 # m/s^2, and 1/s
    z = np.gradient(vel, t, axis=0) + drag*vel + [0, 0, g]
    z /= np.linalg.norm(z, axis=1, keepdims=True)
    ahead = np.stack([np.cos(turn), np.sin(turn), 0*t], axis=1)
    y = np.cross(z, ahead)
    y /= np.linalg.norm(y, axis=1, keepdims=True)
    return t, pos, Rotation.from_matrix(np.stack([np.cross(y, z), y, z], axis=2))
