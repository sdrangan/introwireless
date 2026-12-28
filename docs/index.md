---
title: Introduction to Wireless
nav_order: 1
has_children: true
has_toc: false
---

# Introduction to Wireless Communications

How does a phone get data from a tower it cannot see? This course follows a
signal from the antenna, through walls and reflections, to decoded bits.

This is the website for ECE-GY 6023, a graduate class at NYU taught by
[Sundeep Rangan](https://wireless.engineering.nyu.edu/sundeep-rangan/). However, all of
the material is open, and anyone is welcome to use it.

{: .note }
> This site is being written for spring 2027. Pages marked *planned* are not
> ready yet.

## Where to go

* [Getting started](./getting_started/): what you need, and how to use this class
* [Units](./units/): objectives, slides and problems, in the order taught
* [Demos](./demos/) and [labs](./labs/)
* [Conventions](./conventions/): signs, units and angles
* [Support](./support/): software and radio setup

## Learning objectives

By the end of the course, you will be able to:

* **Model and simulate wireless propagation**
  * Antennas and electromagnetic waves
  * Multipath channels, statistical models and multi-antenna systems
* **Simulate and build simple wireless transceivers**
  * Filtering, synchronization, OFDM, equalization and coding
  * Simulation with ray-traced channels in [Sionna](https://nvlabs.github.io/sionna/), then
    some of the same code over the air, on a software radio
* **Analyze and optimize a wireless system**
  * Define and measure the key performance metrics
  * Model impairments in the channel and in the devices
* **Describe and analyze commercial systems in use today**
  * 4G and 5G cellular, Wi-Fi and others

Each [unit](./units/) has its own, more detailed objectives.

## Prerequisites

An undergraduate degree in electrical and computer engineering, or equivalent. Specifically:

* **Signals and systems:** the basics of the time and frequency domains
* **Probability:** basic random variables and Gaussian distributions
* **Programming:** the basics, in any language. The class uses Python.

Undergraduate digital communications is helpful but not essential. We review most of the
concepts quickly.
