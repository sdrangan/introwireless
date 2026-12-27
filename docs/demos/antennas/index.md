---
title: Antenna Patterns in Sionna
parent: Demos
grand_parent: Introduction to Wireless
nav_order: 1
---

# Antenna Patterns in Sionna

Make an antenna, place a base station and a phone, and see what happens to the link when the phone
turns.

[Open in Google Colab](https://colab.research.google.com/github/sdrangan/introwireless/blob/main/demos/antennas/antenna_patterns.ipynb){: .btn .btn-purple }
[Read the notebook](./notebook.html){: .btn }
[Source on GitHub](https://github.com/sdrangan/introwireless/blob/main/demos/antennas/antenna_patterns.ipynb){: .btn }

This demo goes with the [antennas section](../../../units/free-space/#/section-antennas) of Unit 1.

## What you will do

* Display an antenna pattern and its cuts
* Write a class for the 3GPP handset antenna, and check it against a pattern you can trust
* Place a transmitter and a receiver, and measure the path gain
* Compare the path gain with theory, for every orientation of the phone

## Running it

**In a browser.** Google Colab needs a Google account and nothing else. No GPU is needed.

**On your computer.** Use Python 3.10 or later:

```bash
pip install sionna-rt jupyterlab
jupyter lab antenna_patterns.ipynb
```

Without an NVIDIA GPU, Sionna RT also needs the LLVM library. If the import fails with a message about
LLVM, follow the [Dr.Jit instructions](https://drjit.readthedocs.io/en/latest/what.html#backends), or use
Colab.

The whole notebook takes less than a minute.

## The handset pattern

The 3GPP model of one antenna on a phone: a peak of 5.3 dBi, and a beam 125 degrees wide.

<img src="images/handset_3d.png" alt="The handset pattern in 3D: a wide lobe along x, with a dent behind" width="420">

## The result

The phone is 100 m from the base station, at 3 GHz. With one antenna, turning the phone away costs
22.5 dB. A phone that uses the best of four corner antennas loses about 3 dB at most.

<img src="images/turn_the_phone.png" alt="Path gain against how far the phone is turned. The dots from Sionna lie on the theory curve." width="640">
