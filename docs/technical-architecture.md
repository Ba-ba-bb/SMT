# Technical Architecture - SMT First-Article Verification Tool

## Overview

The SMT first-article verification tool provides an extensible platform for automating
verification of surface-mount technology (SMT) production against engineering
specifications. The system orchestrates data ingestion, image processing,
comparison logic, and reporting into a repeatable workflow that can evolve with
future production lines and inspection techniques.

The initial release focuses on establishing the foundational architecture rather
than implementing domain-specific algorithms. The structure defined here allows
specialized teams to plug in concrete implementations in subsequent iterations
without refactoring the scaffolding.

## Architectural Principles

- **Modularity** – Each domain concern (ingestion, image processing, comparison,
  reporting) lives in its own package with clear contracts.
- **Composability** – The `VerificationPipeline` composes domain services through
  lightweight dependency-injection to enable swapping implementations.
- **Configuration driven** – Runtime behaviour is curated by strongly typed
  settings objects backed by environment variables and YAML overrides.
- **Observability first** – Centralised logging configuration and structured
  domain results make it straightforward to surface telemetry and diagnostics.
- **Extendability** – Explicit extension points are documented so future tickets
  can add new providers, strategies, or integrations with minimal coupling.

## Component Overview

| Domain | Responsibility | Extension Points |
| --- | --- | --- |
| `data_ingestion` | Acquire reference and production artefacts (design files, placement data, BOM exports) from file systems, PLM APIs, or manual uploads. | Implement `DataSource` providers for new connectors (e.g. SFTP feeds, REST APIs, message queues). |
| `image_processing` | Normalise and interpret imagery associated with PCB assemblies (AOI captures, X-ray scans, microscope photos). | Implement `ImageProcessor` subclasses for new algorithms or libraries (OpenCV, scikit-image, ML models). |
| `comparison` | Compare expected versus actual artefacts and produce structured deviations. | Implement `Comparator` strategies (geometric, attribute-driven, ML-based anomaly detection). |
| `reporting` | Transform comparison insights into consumable outputs such as PDFs, dashboards, or data exports. | Implement `ReportGenerator` subclasses for distribution channels (email digests, MES integrations, BI connectors). |
| `config` | Provide typed application settings and logging utilities. | Extend `AppSettings` with new sections, or supply environment-specific YAML overrides. |
| `di` | Manage dependency wiring for the pipeline. | Register or replace providers at runtime for testing and composability. |
| `pipeline` | Coordinate high-level execution from ingestion through reporting. | Override orchestration logic or supply custom callbacks for pre/post processing. |

## Data Flow

1. **Configuration Loading** – `config.load_settings()` hydrates `AppSettings`
   from defaults, environment variables, and optional YAML overrides. The DI
   container registers the resolved settings instance for downstream consumers.
2. **Data Ingestion** – A concrete `DataSource` retrieves design master data,
   machine programs, and production measurement sets. The resulting artefacts are
   normalised into transport objects defined in `models` (TBD) ready for
   processing.
3. **Image Processing** – One or more `ImageProcessor` stages perform
   pre-processing (alignment, denoising), feature extraction, and segmentation to
   create comparable measurements or feature maps.
4. **Comparison** – A `Comparator` implementation receives machine data, design
   intent, and processed imagery to calculate deviations, tolerance breaches, and
   highlight suspect regions.
5. **Reporting** – `ReportGenerator` transforms comparison results into export
   formats aligned with quality workflows (e.g., engineer reviews, traceability
   archives).
6. **Publication** – Future integrations can deliver reports to MES systems,
   ticketing platforms, or analytics dashboards via additional adapters.

## Data Contracts and Formats

- **Design intent** – CAD neutral formats (IPC-2581, ODB++), BOM CSV exports,
  and pick-and-place programming sheets.
- **Production records** – Machine logs (CSV), AOI inspection images (`.png`,
  `.jpeg`, `.tiff`), and optional metrology readings (`.xlsx`, JSON payloads).
- **Reports** – User-facing outputs initially rendered as PDF/HTML. Subsequent
  iterations may add CSV or API responses for automated ingestion.

## Extension Strategy

- **Pluggable providers** – Each domain exposes abstract base classes (ABCs)
  documenting required methods. Implementations register with the DI container
  or pipeline configuration.
- **Pipeline hooks** – The `VerificationPipeline` class exposes method-level
  extension points (`prepare`, `ingest`, `process_images`, `compare`,
  `report`). Subclasses may override a subset while reusing the remainder of the
  orchestration logic.
- **Configuration overlays** – Environment-specific YAML files layered on top of
  `AppSettings` defaults allow deployments to customise behaviour without code
  changes.
- **Observability integration** – Logging configuration is centralised so new
  modules can emit structured logs with consistent formatting and correlation
  identifiers.

## Future Considerations

- **Scalability** – Introduce asynchronous execution or distributed processing
  for high-throughput image workloads.
- **Persistence** – Define repositories for storing intermediate artefacts and
  audit trails.
- **Security** – Harden credentials management (secret stores, rotating keys)
  and enforce access controls over ingested design data.
- **Machine learning** – Expand comparison logic with ML-driven anomaly
  detection and integrate model lifecycle management.
- **UI integration** – Provide APIs or UI modules for human triage and sign-off
  workflows.
