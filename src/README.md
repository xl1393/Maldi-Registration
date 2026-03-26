# src

Stores reusable project code that should remain independent of any single benchmark run.

Belongs here:
- dataset loaders
- preprocessing modules
- evaluation code
- shared registration utilities

Do not commit:
- experiment-specific outputs
- copied baseline repositories without integration work

Workflow role:
Use `src/` for stable code that supports multiple datasets, baselines, and experiments.
