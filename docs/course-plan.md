---
title: Course Plan
nav_exclude: true
search_exclude: true
---

# Course plan

Working notes for whoever writes the material, not a syllabus.

## Shape of the course

- Students move inward from the antenna. A transceiver block appears when a unit
  needs it.
- Channel estimation comes right after OFDM. The OFDM unit simulates with a known
  channel; the next takes it away, because over the air nobody provides it.
- Coding, fading capacity and adaptation then run without a break.
- Fourteen weeks: two each for `txrx` and `multipath`, one for each other unit, one
  for a midterm or projects.
- Left for projects: MU-MIMO, sensing and localization, neural receivers.

## Units

### 1. Free Space Propagation (`free-space`)

- Compute reflected, transferred and consumed power from S-parameters
- Describe a plane wave: direction, wavenumber, frequency, polarization
- Identify the bands and power levels of common wireless products
- Calculate power and gain in dB, dBm and dBi
- Convert to and from spherical coordinates, and integrate over solid angle
- Compute the power radiated into an angular region
- Compute and plot directivity, gain and efficiency in Sionna
- Derive the Friis formula, and use it to compute path loss
- Find an antenna's gain in any orientation, with rotation matrices
- **Lab:** Import an antenna pattern simulated in HFSS into Sionna and compute the received power along a path.
- Draw on: wirelesscomm unit01_antennas

### 2. Upconversion and TX-RX Filtering (`txrx`)

- Draw a block diagram of a simple TX and RX, from the DAC, mixer and PA to the LNA and ADC
- Map bits to QAM symbols
- Specify and design TX and RX filters, and predict the PSD and ACLR
- Compute noise power, noise figure, SNR and a link budget
- **Lab:** Build a simple transmitter with a pulse-shaping filter on the Pluto and measure its PSD.
- Draw on: digitalcomm Units 1 to 3; wirelesscomm unit02_propagation (noise and link budget)

### 3. Multipath Channels (`multipath`)

- Describe and model reflection, transmission and diffraction
- Predict paths with ray tracing, and identify its approximations
- Compute the impulse and frequency response from a list of paths
- Relate bandwidth to delay resolution, and motion to Doppler
- Explain small-scale fading as unresolved paths, with Rayleigh and Rician models
- Describe path loss and shadowing with statistical models
- **Lab:** Build a channel sounder, first in Sionna with ray-traced channels, then on the Pluto.
- Draw on: wirelesscomm unit02_propagation; wirelesscomm unit03_fading

### 4. Synchronization and Matched Filtering (`sync`)

- Design a simple matched filter detector
- Compute the probabilities of false alarm and missed detection from the SNR
- Analyze the effects of timing error
- Estimate and correct a carrier frequency offset
- Describe initial synchronization in Wi-Fi and 5G NR
- **Lab:** Build a Wi-Fi preamble detector.
- Draw on: digitalcomm Unit 7

### 5. OFDM (`ofdm`)

- Compute the frequency-domain OFDM channel from a multipath profile
- Design and simulate QAM modulation on top of OFDM
- Compute uncoded BER on flat and fading channels with a known channel
- Draw on: digitalcomm Unit 8

### 6. Channel Estimation and Equalization (`chanest`)

- Implement simple OFDM channel estimators with kernel regression
- Compute the bias and variance error of simple estimators
- Estimate the noise, equalize, and measure the SNDR
- **Lab:** Send QAM over OFDM on the Pluto, and recover the constellation.
- Draw on: wirelesscomm unit07_chanest

### 7. Basics of Coding (`coding`)

- Describe the basic parameters of a code
- Compute LLRs and write the ML decoding rule under BICM
- Simulate standard codes, convolutional and LDPC
- Compute the Shannon capacity of an AWGN channel, and measure the gap of practical codes to it
- Draw on: wirelesscomm unit04_coding; digitalcomm coding units

### 8. Capacity on Fading Channels (`fading-capacity`)

- Distinguish frequency-selective and fast fading channels
- Compute ergodic and outage capacity analytically
- Explain how diversity reduces outage
- Draw on: wirelesscomm unit04_coding

### 9. Adaptive Modulation and HARQ (`adaptation`)

- Select an MCS from the SNR for a target BLER
- Analyze the effect of delayed or noisy CSI
- Compute throughput with HARQ and soft combining
- **Lab:** Simulate link adaptation along a ray-traced route.
- Draw on: wirelesscomm unit05_amc

### 10. Multiple Antennas and Beamforming (`beamforming`)

- Compute array responses and patterns
- Compute MRC and transmit beamforming gains
- Design a codebook and simulate a beam sweep
- **Lab:** Track a moving user with beams in Sionna RT.
- Draw on: wirelesscomm beamforming units

### 11. Introduction to MIMO (`mimo`)

- Compute MIMO capacity from the SVD
- Relate channel rank to the ray-traced paths
- Compare ZF and LMMSE receivers
- Draw on: wirelesscomm unit09_mimo

## Notes on particular labs

- **Channel sounder.** Run it at about 400 MHz in Sionna, where paths separate; again
  in Sionna at 20 MHz, where they merge; then on the Pluto at 20 MHz. Send a
  repeated sequence and divide FFTs, so unknown timing is only a circular shift and
  the lab does not depend on `sync`. Give the simulated channel a random delay,
  noise and gain, or code that works in simulation will fail on the radio.
- **One Pluto, then two.** A single Pluto shares a clock between TX and RX, which
  hides frequency offset. Two Plutos in `sync` reveal it.

## Open

- LLM Grader reads HTML decks only once its plan reaches phase 3. Write one unit,
  `multipath`, before the others: the slide conventions may still change.
- Which parts of `sionnautils`, in the old wirelesscomm repo, to port to current
  Sionna.
