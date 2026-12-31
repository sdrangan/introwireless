"""The lab's checks. lab_build.py runs them after the steps that they look at.

They look at the variables of your classes, so keep the names in the files that you started from.
A check is a first look, and not a grade.
"""
import numpy as np

from llmgrader_lab.steps import Checks


class Part:
    """The checks of one part. Their names in the lab start with part1-, part2-, and so on"""
    def __init__(self, number):
        self.checks, self.number = Checks(), number

    def that(self, id, ok, note=""):
        return self.checks.that(f"part{self.number}-{id}", ok, note)


def shapes(part, id, hint="", **want):
    """Pass if each variable has its shape and holds finite numbers. want has name=(value, shape), and hint says what to do"""
    bad = []
    for name, (x, shape) in want.items():
        if x is None:
            bad.append(f"{name} is None")
            continue
        x = np.asarray(x)
        if x.shape != shape:
            bad.append(f"{name} has shape {x.shape}, not {shape}")
        elif not np.isfinite(x).all():
            bad.append(f"{name} has values that are not finite")
    return part.that(id, not bad, report("; ".join(bad), hint and f"Hint:       {hint}"))


RING = np.sin(np.linspace(0, np.pi, 91))        # the share of the sphere in each row of the table


def report(problem, *lines):
    """A note in short lines: what is wrong, then what you have, what it should be, and what to look at"""
    return "\n".join([problem, *("        " + line for line in lines if line)])


def theta_problem(theta):
    """What is wrong with theta, and what to do about it. Empty if it is right"""
    first, last = theta[0], theta[-1]
    look = ""
    if abs(last - first - np.pi) < .01 and abs(first) >= .01:
        look = "The range is right, but it starts at the wrong angle. What should you add to elevation, and in which units?"
    elif np.abs(theta).max() > 6.3:
        look = "These look like degrees. Convert them to radians"
    elif abs(first - np.pi) < .01 and abs(last) < .01:
        look = "It is upside down: in this file, the first row is straight up. Look at the sign of elevation"
    elif abs(first) >= .01 or abs(last - np.pi) >= .01:
        look = "Put elevation -90 and +90 into your formula by hand, and see what it gives"
    elif not np.allclose(np.diff(theta), np.pi/90, atol=1e-3):
        return report("theta starts and ends right, but its steps are not equal",
                      "Hint:       elevation goes up by 2 degrees from each row to the next, so theta should too, in radians")
    return look and report("theta is wrong",
                           f"You have:   {first:.2f} in the first row, {last:.2f} in the last",
                           "Should be:  0 in the first row (straight up), 3.14 in the last (straight down)",
                           f"Hint:       {look}")


def friis(pos):
    """The loss between isotropic antennas at 28 GHz, in dB"""
    return 20*np.log10(4*np.pi*np.linalg.norm(pos, axis=1)*28e9/3e8)


class DroneChecks:
    def __init__(self, antenna, path, up, track):
        self.antenna, self.path, self.up, self.track = antenna, path, up, track

    def read_check(self):
        """Look at the angles, and at the directions of the fields"""
        part, a = Part(1), self.antenna
        if not shapes(part, "grid", "theta needs one angle for each of the 91 rows, and phi one for each of the 180 columns. "
                      "Start from the given variable elevation, and leave the given lines as they are",
                      theta=(a.theta, (91,)), phi=(a.phi, (180,)), E_theta=(a.E_theta, (91, 180)), E_phi=(a.E_phi, (91, 180))):
            return part.checks
        theta, phi, Et, Ep = (np.asarray(x) for x in (a.theta, a.phi, a.E_theta, a.E_phi))
        wrong = theta_problem(theta)
        if not wrong and not 6.1 < phi[-1] - phi[0] < 6.3:
            wrong = report("phi is wrong", f"You have:   {phi[0]:.2f} to {phi[-1]:.2f}", "Should be:  0 to 6.25, once around the circle",
                           "Hint:       Look at the given line for phi. Put it back as it was")
        part.that("angles", not wrong, wrong)
        power = RING*(np.abs(Et)**2 + np.abs(Ep)**2).mean(axis=1)
        down = float(power[46:].sum()/power.sum())
        if not part.that("points-down", down > .9, report("the fields are upside down",
                         f"You have:   {down:.0%} of the power below the horizon", "Should be:  over 90%, since this antenna points down",
                         "Hint:       Look at the order of the rows. The last row of E_theta and E_phi should be elevation +90")):
            part.that("h-and-v", False, "fix points-down first")
            return part.checks
        # Straight down is one point, so the fields of the last row must describe one vector
        turn = np.exp(1j*np.radians(2*np.arange(180)))
        a, b = np.mean(Et[-1]*turn), np.mean(Et[-1]/turn)
        c, d = np.mean(Ep[-1]*turn), np.mean(Ep[-1]/turn)
        miss = (abs(c - 1j*a) + abs(d + 1j*b))/(abs(a) + abs(b) + 1e-30)
        part.that("h-and-v", miss < .05, report("E_theta and E_phi do not fit together straight down, where all azimuths are the "
                  "same direction", "Hint:       Look at the given lines for the fields: a sign, a conjugate, or V and H exchanged"))
        return part.checks

    def scale_check(self):
        """Look at the average of the directivity"""
        part, a = Part(1), self.antenna
        Ct, Cp = a.C_theta, a.C_phi
        if any(x is None or np.shape(x) != (91, 180) for x in (Ct, Cp)):
            part.that("average-one", False, report("C_theta and C_phi have the wrong shape",
                      f"You have:   {np.shape(Ct)} and {np.shape(Cp)}", "Should be:  (91, 180), as the fields",
                      "Hint:       scale should be one number for the whole table"))
            return part.checks
        # One number times both fields keeps every ratio between them
        E, C = np.stack([a.E_theta, a.E_phi]), np.stack([Ct, Cp])
        one = np.vdot(E, C)/np.vdot(E, E)
        if np.linalg.norm(C - one*E) > 1e-3*np.linalg.norm(C):
            part.that("average-one", False, report("C_theta and C_phi are not the fields times one number",
                      "Hint:       scale should be a single number, the same for both fields and all directions"))
            return part.checks
        D = np.abs(Ct)**2 + np.abs(Cp)**2
        mean = float(RING @ D.mean(axis=1)/RING.sum())
        power = float(RING @ (np.abs(a.E_theta)**2 + np.abs(a.E_phi)**2).mean(axis=1)/RING.sum())
        if abs(D.mean() - 1) < .002:
            hint = "The plain average of your table is 1, but its rows are not equal parts of the sphere"
        elif abs(mean*power - 1) < .0005:
            hint = "scale multiplies the fields, and the directivity goes as the field squared"
        else:
            hint = "Find the average of |E_theta|^2 + |E_phi|^2 over the sphere first. What does scale do to it?"
        # The file is close to directivity already, so a loose limit would pass scale = 1
        part.that("average-one", abs(mean - 1) < .002, report("the average total directivity over the sphere is wrong",
                  f"You have:   {mean:.4g}, when each direction counts by its solid angle", "Should be:  1", f"Hint:       {hint}"))
        return part.checks

    def direction_check(self):
        """Look at the distance and the direction"""
        part, p = Part(2), self.path
        pos, n = np.asarray(p.pos), len(p.pos)
        if not shapes(part, "one-per-time", dist=(p.dist, (n,)), theta_d=(p.theta_d, (n,)), phi_d=(p.phi_d, (n,))):
            return part.checks
        dist, th, ph = (np.asarray(x) for x in (p.dist, p.theta_d, p.phi_d))
        part.that("distance", np.allclose(dist**2, (pos**2).sum(axis=1), rtol=1e-3),
                  f"dist goes from {dist.min():.0f} to {dist.max():.0f} m, and does not match pos. Is the altitude in it?")
        if not part.that("in-range", th.min() >= -.01 and th.max() < 3.15 and np.abs(ph).max() < 6.3,
                         f"theta_d goes from {th.min():.1f} to {th.max():.1f}, and phi_d from {ph.min():.1f} to {ph.max():.1f}. "
                         "In radians, theta_d is between 0 and 3.14"):
            part.that("to-the-ground", False, "fix in-range first")
            return part.checks
        # Follow each direction for the distance, from the drone. It should end at the ground station
        ray = np.stack([np.sin(th)*np.cos(ph), np.sin(th)*np.sin(ph), np.cos(th)], axis=1)
        miss = np.linalg.norm(pos + p.R_drone.apply(ray)*np.linalg.norm(pos, axis=1)[:, None], axis=1)
        part.that("to-the-ground", miss.max() < 1, f"following your angles from the drone misses the ground station by up to "
                  f"{miss.max():.0f} m. Check which end the direction starts from, and which way the rotation goes")
        return part.checks

    def isotropic_check(self):
        """Compare the isotropic loss with the Friis formula"""
        part, pos = Part(3), np.asarray(self.path.pos)
        iso = self.up.loss_iso
        if iso is None or np.shape(iso) != (len(pos),):
            part.that("friis", False, f"loss_iso should have one number for each of the {len(pos)} times. "
                      + ("It is None" if iso is None else f"It has shape {np.shape(iso)}. Did you add the powers of V and H?"))
            return part.checks
        off = np.asarray(iso) - friis(pos)
        part.that("friis", np.abs(off).max() < .2, f"with isotropic antennas, Sionna should match the Friis formula at 28 GHz. "
                  f"loss_iso differs from it by up to {off[np.abs(off).argmax()]:.1f} dB. Did you add the powers of V and H?")
        return part.checks

    def simulate_check(self):
        """Look at the loss with the real antennas, and compare it with your gains"""
        part, u, pos = Part(3), self.up, np.asarray(self.path.pos)
        n = len(pos)
        if not shapes(part, "one-per-time", loss_iso=(u.loss_iso, (n,)), loss_up=(u.loss_up, (n, 2)),
                      gain_drone=(u.gain_drone, (n,)), gain_up=(u.gain_up, (n,))):
            return part.checks
        gain = np.asarray(u.gain_up)
        high = np.arcsin(pos[:, 2]/np.linalg.norm(pos, axis=1))
        part.that("points-up", abs(int(gain.argmax()) - int(high.argmax())) <= 2 and np.ptp(gain) > 5,
                  "an antenna that points up has its largest gain when the drone is highest in the sky. Yours has it at "
                  f"{self.path.t[gain.argmax()]:.0f} s. A negative pitch points up, and Sionna wants radians")
        self._link(part, "loss_up", u.loss_up, gain)
        return part.checks

    def track_check(self):
        """Look at the loss and the gain with tracking"""
        part, n = Part(4), len(self.path.pos)
        if not shapes(part, "one-per-time", loss_track=(self.track.loss_track, (n, 2)), gain_track=(self.track.gain_track, (n,))):
            return part.checks
        gain = np.asarray(self.track.gain_track)
        part.that("on-target", np.ptp(gain) < .2 and gain.min() > np.max(self.up.gain_up) - .2,
                  "an antenna that tracks the drone keeps its largest gain all the time. Yours goes from "
                  f"{gain.min():.1f} to {gain.max():.1f} dBi")
        self._link(part, "loss_track", self.track.loss_track, gain)
        return part.checks

    def _link(self, part, name, loss, gain):
        """Checks that parts 3 and 4 share"""
        loss, pos = np.asarray(loss), np.asarray(self.path.pos)
        apart = float(np.abs(np.diff(loss, axis=1)).max())
        if not part.that("v-and-h", apart > 3, f"the V and H columns of {name} differ by at most {apart:.1f} dB. The drone's "
                         "polarization turns as it flies, so they should differ by more. Are they two simulations?"):
            part.that("sionna-and-gains", False, "fix v-and-h first")
            return
        added = -10*np.log10(np.sum(10**(-loss/10), axis=1))
        off = added - (friis(pos) - np.asarray(self.up.gain_drone) - gain)
        k = np.abs(off).argmax()
        part.that("sionna-and-gains", abs(off[k]) < .3, f"with the powers of V and H added, polarization costs nothing, so "
                  f"Sionna's loss should follow from the distance and your two gains. They differ by up to {abs(off[k]):.1f} dB, "
                  f"at {self.path.t[k]:.0f} s. Compare the orientations you gave Sionna with those in your gains")
