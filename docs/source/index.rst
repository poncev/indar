.. Indar documentation master file, created by
   sphinx-quickstart on Thu May  7 08:41:42 2026.
   You can adapt this file completely to your liking, but it should at least
   contain the root `toctree` directive.

Indar Documentation
===================

**Version:** |version|

**Date:** |today|

**Links:**
`Source repository <https://github.com/poncev/indar>`_ \|
`Issues <https://github.com/poncev/indar/issues>`_

Indar (from the Basque word for *force*) is an open-source Python package
that for the analysis of machine tool vibrations, and
monitoring of machining processes.

To install Indar, you can use pip:

.. code-block:: bash

   pip install indar

As usual, we recommend installing Indar in a virtual environment using tools such as
`Mamba <https://mamba.readthedocs.io/en/latest/index.html>`_.

**Indar** is a successor to the `bcam-indar <https://github.com/CFAA-EHU/bcam-indar>`_ package.

Key features
------------

- **Leakage-free IRF estimation** — computes Impulse Response Functions corrected for spectral leakage using a weighted least-squares formulation.
- **Experimental Modal Analysis** — includes capabilities for spectral estimation (:class:`indar.ema.VF`, :class:`indar.ema.AAA`), and extracts complex or real mode shapes (:class:`indar.ema.ComplexModes`, :class:`indar.ema.RealModes`).
- **Non-proportional damping** — handles the case when all modes are closely spaced and strongly coupled.
- **DDE eigenvalue solver** — computes stability of systems with a single delay and constant coefficients.

.. toctree::
   :maxdepth: 1
   :caption: Contents:
   
   Getting started <getting_started>
   API Reference <api_reference>

