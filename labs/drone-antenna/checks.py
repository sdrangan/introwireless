"""The lab's checks. llmgrader_work runs them on your code:

    llmgrader_work check labs/drone-antenna

They look at the variables that lab.py leaves, so keep the names in the instructions. The checks of a
part that you have not written yet fail, and the others still count.
A check is a first look, and not a grade.
"""
import numpy as np


class Part:
    """The checks of one part. Their names in the lab start with part1-, part2-, and so on"""
    def __init__(self, checks, number, ids, v):
        self.checks, self.number, self.left, self.v = checks, number, list(ids), v

    def that(self, id, ok, note=""):
        self.left.remove(id)
        return self.checks.that(f"part{self.number}-{id}", ok, note)


def lab(checks):
    """Run lab.py once, and check each part with what it left"""
    v = checks.run("lab.py")
    for number, (function, ids) in enumerate(PARTS, 1):
        part, why = Part(checks, number, ids, v), "fix the part's first failed check"
        try:
            function(part)
        except Exception as e:              # such as a variable that is not there yet
            why = str(e)
        for id in list(part.left):
            part.that(id, False, why)


def shapes(checks, id, v, want):
    """Pass if each variable has its shape and holds finite numbers"""
    bad = []
    for name, shape in want.items():
        x = v[name]
        if x is None:
            bad.append(f"{name} is None")
            continue
        x = np.asarray(x)
        if x.shape != shape:
            bad.append(f"{name} has shape {x.shape}, not {shape}")
        elif not np.isfinite(x).all():
            bad.append(f"{name} has values that are not finite")
    return checks.that(id, not bad, "; ".join(bad))


def pattern(checks):
    """Part 1: theta, phi, C_theta and C_phi"""
    v = checks.v
    if not shapes(checks, "grid", v, dict(theta=(91,), phi=(180,), C_theta=(91, 180), C_phi=(91, 180))):
        return
    theta, phi = np.asarray(v["theta"]), np.asarray(v["phi"])
    Ct, Cp = np.asarray(v["C_theta"]), np.asarray(v["C_phi"])
    checks.that("angles", abs(theta[0]) < .01 and abs(theta[-1] - np.pi) < .01 and 6.1 < phi[-1] - phi[0] < 6.3,
                f"theta goes from {theta[0]:.2f} to {theta[-1]:.2f}, and phi from {phi[0]:.2f} to {phi[-1]:.2f}. "
                "In radians, theta should go from 0 to 3.14, and phi should cover the whole circle once")
    total = np.abs(Ct)**2 + np.abs(Cp)**2
    ring = np.sin(np.linspace(0, np.pi, 91))
    mean = float(ring @ total.mean(axis=1)/ring.sum())
    checks.that("average-one", abs(mean - 1) < .02, "the directivity should have an average of 1 over the sphere, where "
                f"each direction counts by its solid angle. Yours has an average of {mean:.2f}")
    down = float(ring[46:] @ total[46:].mean(axis=1)/(ring @ total.mean(axis=1)))
    if not checks.that("points-down", down > .9, f"{down:.0%} of your antenna's power goes below the horizon, and this "
                       "antenna points down. Which row of the table is straight down?"):
        checks.that("h-and-v", False, "fix points-down first")
        return
    # Straight down is one point, so the fields of the last row must describe one vector
    turn = np.exp(1j*np.radians(2*np.arange(180)))
    a, b = np.mean(Ct[-1]*turn), np.mean(Ct[-1]/turn)
    c, d = np.mean(Cp[-1]*turn), np.mean(Cp[-1]/turn)
    miss = (abs(c - 1j*a) + abs(d + 1j*b))/(abs(a) + abs(b) + 1e-12)
    checks.that("h-and-v", miss < .05, "C_theta and C_phi do not fit together straight down, where all azimuths are the "
                "same direction. Look for a sign, a conjugate, or V and H exchanged")


def flight(checks):
    """Part 2: dist, theta_d and phi_d"""
    v = checks.v
    pos, R = np.asarray(v["pos"]), v["R_drone"]
    n = len(pos)
    if not shapes(checks, "one-per-time", v, dict(dist=(n,), theta_d=(n,), phi_d=(n,))):
        return
    dist, th, ph = (np.asarray(v[k]) for k in ("dist", "theta_d", "phi_d"))
    checks.that("distance", np.allclose(dist**2, (pos**2).sum(axis=1), rtol=1e-3),
                f"dist goes from {dist.min():.0f} to {dist.max():.0f} m, and does not match pos. Is the altitude in it?")
    if not checks.that("in-range", th.min() >= -.01 and th.max() < 3.15 and np.abs(ph).max() < 6.3,
                       f"theta_d goes from {th.min():.1f} to {th.max():.1f}, and phi_d from {ph.min():.1f} to {ph.max():.1f}. "
                       "In radians, theta_d is between 0 and 3.14"):
        checks.that("to-the-ground", False, "fix in-range first")
        return
    # Follow each direction for the distance, from the drone. It should end at the ground station
    ray = np.stack([np.sin(th)*np.cos(ph), np.sin(th)*np.sin(ph), np.cos(th)], axis=1)
    miss = np.linalg.norm(pos + R.apply(ray)*np.linalg.norm(pos, axis=1)[:, None], axis=1)
    checks.that("to-the-ground", miss.max() < 1, f"following your angles from the drone misses the ground station by up to "
                f"{miss.max():.0f} m. Check which end the direction starts from, and which way the rotation goes")


def _add(loss):
    """The net loss if the powers of the V and H antennas are added"""
    return -10*np.log10(np.sum(10**(-np.asarray(loss)/10), axis=1))


def _link(checks, v, loss, gain):
    """Checks that parts 3 and 4 share"""
    apart = float(np.abs(np.diff(np.asarray(v[loss]), axis=1)).max())
    if not checks.that("v-and-h", apart > 3, f"the V and H columns of {loss} differ by at most {apart:.1f} dB. The drone's "
                       "polarization turns as it flies, so they should differ by more. Are they two simulations?"):
        checks.that("sionna-and-gains", False, "fix v-and-h first")
        return
    pos = np.asarray(v["pos"])
    expected = 20*np.log10(4*np.pi*np.linalg.norm(pos, axis=1)*28e9/3e8) - np.asarray(v["gain_drone"]) - np.asarray(v[gain])
    off = _add(v[loss]) - expected
    k = np.abs(off).argmax()
    checks.that("sionna-and-gains", abs(off[k]) < .3, f"with the powers of V and H added, polarization costs nothing, so "
                f"Sionna's loss should follow from the distance and your two gains. They differ by up to {abs(off[k]):.1f} dB, "
                f"at {np.asarray(v['t'])[k]:.0f} s. Compare the orientations you gave Sionna with those in your gains")


def link_up(checks):
    """Part 3: loss_iso, loss_up, gain_drone and gain_up"""
    v = checks.v
    pos = np.asarray(v["pos"])
    n = len(pos)
    if not shapes(checks, "one-per-time", v, dict(loss_iso=(n,), loss_up=(n, 2), gain_drone=(n,), gain_up=(n,))):
        return
    iso = np.asarray(v["loss_iso"])
    off = iso - 20*np.log10(4*np.pi*np.linalg.norm(pos, axis=1)*28e9/3e8)
    checks.that("friis", np.abs(off).max() < .2, f"with isotropic antennas, Sionna should match the Friis formula at 28 GHz. "
                f"loss_iso differs from it by up to {off[np.abs(off).argmax()]:.1f} dB. Did you add the powers of V and H?")
    gain = np.asarray(v["gain_up"])
    high = np.arcsin(pos[:, 2]/np.linalg.norm(pos, axis=1))
    checks.that("points-up", abs(int(gain.argmax()) - int(high.argmax())) <= 2 and np.ptp(gain) > 5,
                "an antenna that points up has its largest gain when the drone is highest in the sky. Yours has it at "
                f"{np.asarray(v['t'])[gain.argmax()]:.0f} s. A negative pitch points up, and Sionna wants radians")
    _link(checks, v, "loss_up", "gain_up")


def link_track(checks):
    """Part 4: loss_track and gain_track"""
    v = checks.v
    n = len(np.asarray(v["pos"]))
    if not shapes(checks, "one-per-time", v, dict(loss_track=(n, 2), gain_track=(n,))):
        return
    gain = np.asarray(v["gain_track"])
    checks.that("on-target", np.ptp(gain) < .2 and gain.min() > np.max(v["gain_up"]) - .2,
                "an antenna that tracks the drone keeps its largest gain all the time. Yours goes from "
                f"{gain.min():.1f} to {gain.max():.1f} dBi")
    _link(checks, v, "loss_track", "gain_track")


PARTS = [
    (pattern, ["grid", "angles", "average-one", "points-down", "h-and-v"]),
    (flight, ["one-per-time", "distance", "in-range", "to-the-ground"]),
    (link_up, ["one-per-time", "friis", "points-up", "v-and-h", "sionna-and-gains"]),
    (link_track, ["one-per-time", "on-target", "v-and-h", "sionna-and-gains"]),
]
