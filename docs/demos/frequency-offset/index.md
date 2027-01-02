---
title: Estimate a Carrier Frequency Offset
parent: Demos
grand_parent: Introduction to Wireless
nav_order: 4
---

# Estimate a Carrier Frequency Offset

Two radios are set to the same carrier, but no two crystals agree. Simulate the offset, estimate it, and see how good the estimate
is. Then try the same code on a pair of radios.

[Open in Google Colab](https://colab.research.google.com/github/sdrangan/introwireless/blob/main/demos/frequency-offset/frequency_offset.ipynb){: .btn .btn-purple }
[Read the notebook](./notebook.html){: .btn }
[Source on GitHub](https://github.com/sdrangan/introwireless/blob/main/demos/frequency-offset/frequency_offset.ipynb){: .btn }

This demo goes with [Unit 2](../../units/txrx/).

## What you will do

* Simulate a carrier frequency offset (CFO) in NumPy
* Write three estimators: the phase step between samples, the peak of an FFT, and gradient descent with a PyTorch optimizer
* Measure their error against the SNR, and compare it with the Cramér-Rao bound
* Run the same estimators on a pair of radios, with [labportal](https://sdrangan.github.io/labportal/docs/student/)
* Change the carrier, and see what stays the same

The radios are simulated for now, so you need no hardware. Running it on the ADALM-Plutos in our lab is *planned*. The code stays
the same.

## What an offset does

Divide what arrives by what was sent. Without an offset, the result is one number: the gain of the channel.

<img src="images/turning.png" alt="Left: the phase of the gain grows steadily with time when there is an offset, and is flat once it is removed. Right: in the complex plane, the gain with an offset goes around a circle, and the corrected gain stays at one point." width="760">

With an offset, the gain turns in a circle, and a larger offset turns it faster. A receiver must find the offset and remove it.

## Three estimators

| Method | Good at | Weakness |
|---|---|---|
| Phase step from one sample to the next | Simple | Poor at a low SNR |
| Peak of an FFT | Works far below 0 dB | Rounds to a whole bin, 1 kHz for 1 ms of signal |
| Gradient descent, with PyTorch's Adam | As accurate as possible | Needs a good start, which the FFT gives |

<img src="images/descent.png" alt="Left: how well each frequency explains the signal has one high peak and many low ones. From the FFT peak, the optimizer reaches the top of the high one. From 2 kHz away, it stops on a low one. Right: from the FFT peak, the error falls from 400 Hz to about 1 Hz in about 150 steps, swinging past the answer on the way." width="760">

The third method is the general way to optimize in PyTorch: write a cost, choose an optimizer, and repeat. Neural networks are trained the
same way. Here there is one unknown, so you can plot the whole curve and see what the optimizer does.

## How good is the estimate?

<img src="images/error_snr.png" alt="RMS error in Hz against the SNR from minus 24 to 30 dB, for 1 ms of signal. Gradient descent follows the Cramér-Rao bound down to about minus 15 dB, then jumps to a very large error, together with the FFT. The coarse FFT is flat at about 290 Hz. The phase step is above the bound everywhere, and beats the coarse FFT above about 10 dB. Circles from the simulated radios fall on the curves." width="620">

Gradient descent follows the best possible accuracy, the Cramér-Rao bound, until the noise makes a higher FFT peak somewhere else. Then it
starts on the wrong peak, and fails suddenly. The circles come from the simulated radios.

## Hz or ppm?

<img src="images/carriers.png" alt="The measured offset in kHz at four carriers from 0.6 to 3.6 GHz. The points lie on a straight line through zero." width="560">

The offset in Hz grows with the carrier. In parts per million (ppm), it is the same at every carrier, because it belongs to the two
crystals.
