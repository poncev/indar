# Indar – Copilot Instructions

## Project

**Indar** is an open-source Python package for analysis of vibrations and stability
of manufacturing operations (EMA, DDE eigenvalue problems).

- Install: `pip install indar`
- Docs: https://indar.readthedocs.io
- Repo: https://github.com/poncev/indar

The role of this agentic architecture is to assist in the developement, testing, and publishing of the open-source Python package `indar`.
This is an academic effort with high standards of quality, reproducibility, and rigor.

## Repository layout

```
src/indar/
  core/        # Shared mathematical primitives (Rational, ExpSum, Kernel, …)
  ema/         # Experimental Modal Analysis (LTIKernel, StablePoles, VF, AAA, …)
  dde/         # Delay Differential Equations eigenvalue solvers
docs/          # Sphinx documentation (numpydoc style)
requirements/  # Pinned dependency files (.in sources + .txt lockfiles)
.github/
  workflows/   # CI: test-pypi (branch test-pypi) and pypi (tag v*.*.*)
  agents/      # Agent team definitions (see below)
```

## Coding conventions

- Python ≥ 3.11; use type hints where practical.
- **Docstrings**: NumPy style throughout.
- **Estimators**: follow the scikit-learn API (`fit` / `predict` / `transform`),
  inheriting from `sklearn.base.BaseEstimator` where appropriate.
- **Dependencies**: numpy, scipy, scikit-learn, pandas, matplotlib, attrs, sympy,
  symengine, jitcode, matplotlib.
- **Tests**: pytest under `src/indar/*/tests/`. Run with `pytest -q`.
- Do not edit generated build artefacts (`dist/`, `docs/build/`).
- Keep `__all__` up to date in every public `__init__.py`.
- Use PEP 8 hanging indents for multi-line function calls: opening parenthesis at end
  of line, arguments indented one level (4 spaces), closing parenthesis on its own line.
  ```python
  result = func(
      arg1, arg2,
      arg3,
  )
  ```

## Agent team

Use the agents in `.github/agents/` as described below.
Prefer cheaper agents for routine work; escalate only when complexity demands it.

| Agent        | Purpose                                     | Cost tier |
|--------------|---------------------------------------------|-----------|
| **leader**   | Planning, delegation, task breakdown        | $$        |
| **coder**    | Implementation, refactoring, debugging      | $         |
| **intern**   | Boilerplate, copy-paste, test execution     | ¢         |
| **thinker**  | Moderate mathematical derivations           | $$        |
| **auditor**  | Code review, correctness, style             | $$        |
| **deepmind** | Deep / complex mathematical reasoning       | $$$       |

> **Rule**: never spawn deepmind for tasks thinker can handle.
> Never spawn thinker or coder for tasks intern can handle.

## Skills

There are two globally available skills for github agents: PDF and DOCX file handling.

## Relevant documents

Essential literature that supports this code can be found in the `ref-docs.md` file.

## Rules

- Do not commit to `main`.
- Do not install Python packages directly; use the `indar-dev` mamba environment.
  If a package is missing, provide the line to add to the environment YAML.
  Channels: `conda-forge`, `defaults`.

### Critical

- You **CANNOT** edit, create, or delete files or directories outside the Workspace.
