# SMT First-Article Verification Tool

## Overview

The SMT first-article verification tool provides an extensible Python platform
for validating surface-mount technology (SMT) production runs against
engineering intent. The repository currently focuses on project scaffolding,
core abstractions, and documentation that will enable rapid development of
subsequent domain features.

Key objectives of the system include:

- Automating the ingestion of design masters, machine programs, and inspection
  artefacts.
- Normalising imagery and measurement data for downstream comparison logic.
- Comparing production output with reference expectations to highlight
  deviations and tolerance breaches.
- Generating actionable reports tailored to manufacturing quality workflows.

## Project Structure

```
.
├── config/                   # Sample configuration and logging definitions
├── docs/                     # Project documentation and technical architecture
├── src/smt_verification/     # Source package (src/ layout)
│   ├── comparison/           # Abstract comparison interfaces
│   ├── config/               # Settings management and logging helpers
│   ├── data_ingestion/       # Data source abstractions
│   ├── di/                   # Dependency injection scaffolding
│   ├── image_processing/     # Image processing pipelines
│   ├── reporting/            # Reporting interfaces
│   └── pipeline.py           # High-level orchestration logic
├── tests/                    # Placeholder tests to validate tooling
├── pyproject.toml            # Poetry project configuration & tooling
└── poetry.lock               # Locked dependency versions
```

## Getting Started

1. **Install Poetry** (if not already available):
   ```bash
   curl -sSL https://install.python-poetry.org | python3 -
   ```
2. **Install dependencies**:
   ```bash
   poetry install
   ```
3. **Activate the virtual environment** (optional):
   ```bash
   poetry shell
   ```
4. **Run the test suite**:
   ```bash
   poetry run pytest
   ```

## Development Workflow

- **Linting & Formatting**: Formatting is enforced with Black, while Ruff
  provides linting. Both run automatically via `pre-commit` hooks.
- **Static Typing**: Mypy is configured to run through `pre-commit`.
- **Pre-commit Hooks**: Install hooks locally to mirror CI checks:
  ```bash
  poetry run pre-commit install
  ```

## Configuration

- `config/sample_settings.yaml` illustrates how to define runtime settings for a
  deployment.
- `config/logging.yaml` centralises logging configuration using `dictConfig`.
- Application code loads configuration via `smt_verification.config.load_settings`.

## Technical Documentation

A detailed architectural overview, extension points, and data flow are captured
in [`docs/technical-architecture.md`](docs/technical-architecture.md).

## Roadmap

The following milestones will be elaborated in upcoming tickets:

1. Implement concrete data ingestion adapters for CAD, BOM, and machine logs.
2. Integrate image processing algorithms (OpenCV, ML-based feature extraction).
3. Deliver comparison strategies that support tolerance evaluation and anomaly
   detection.
4. Generate PDF/HTML reports with role-specific insights and distribution.
5. Introduce persistence, observability, and deployment automation.

## License

The license will be defined in a future iteration.
