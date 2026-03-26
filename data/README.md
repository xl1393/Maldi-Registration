# data

Stores benchmark datasets and data assets used by the registration workflow.

Belongs here:
- raw public datasets
- interim preprocessing artifacts
- processed benchmark-ready data
- external reference assets such as atlases

Do not commit:
- large downloaded datasets unless intentionally versioned
- machine-specific caches or temporary exports

Workflow role:
Public benchmarks should enter through `raw/`, move through `interim/` if needed, and end in `processed/` for reproducible experiments.
