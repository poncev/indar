# Indar

Indar (from the Basque word for *force*) is an open-source Python package for analyzing vibrations for manufacturing operations.

At the moment it provides:

- **`indar.ema`** — tools for Experimental Modal Analysis (EMA): IRF estimation, pole fitting, stabilization diagrams, and mode shape recovery.
- **`indar.dde`** — tools for eigenvalue problems of Delay Differential Equations (DDEs) with a single delay.

## Installation

```bash
pip install indar
```

We recommend installing inside a virtual environment (e.g. with [Mamba](https://mamba.readthedocs.io)).

## Documentation

Full documentation and a worked example are available at [indar.readthedocs.io](https://indar.readthedocs.io/en/).

## Contributing

Contributions, feedback, and bug reports are welcome — please open an issue in [GitHub](https://github.com/poncev/indar).

## Funding

This project has been supported by several research grants over time.
See [THANKS.md](THANKS.md) for the full list.

## Migration notice

The old package name `bcam-indar` is now legacy; see [old repository](https://github.com/CFAA-EHU/bcam-indar).
Active development continues here as `indar`.
