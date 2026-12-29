---
title: Labs
parent: Introduction to Wireless
nav_order: 4
has_children: true
---

# Labs

You write the code in simulation first. In the labs that use the Pluto, the same
code then runs on the radio.

* [Lab 1: A Drone Antenna](./drone-antenna/), for [Unit 1](../units/free-space/): Import an antenna pattern simulated in HFSS into Sionna, and find where the link to a drone fails, and why.

*Planned:*

* [Unit 2: Upconversion and TX-RX Filtering](../units/txrx/): Build a simple transmitter with a pulse-shaping filter on the Pluto and measure its PSD.
* [Unit 3: Multipath Channels](../units/multipath/): Build a channel sounder, first in Sionna with ray-traced channels, then on the Pluto.
* [Unit 4: Synchronization and Matched Filtering](../units/sync/): Build a Wi-Fi preamble detector.
* [Unit 6: Channel Estimation and Equalization](../units/chanest/): Send QAM over OFDM on the Pluto, and recover the constellation.
* [Unit 9: Adaptive Modulation and HARQ](../units/adaptation/): Simulate link adaptation along a ray-traced route.
* [Unit 10: Multiple Antennas and Beamforming](../units/beamforming/): Track a moving user with beams in Sionna RT.
