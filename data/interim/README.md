# interim

Stores temporary or transitional artifacts created during preprocessing.

Belongs here:
- resampled volumes
- temporary conversions
- cached intermediate files used to build processed datasets

Do not commit:
- files that can be cheaply regenerated if they are large or machine-specific
- final benchmark-ready outputs that belong in `../processed/`

Workflow role:
This area makes preprocessing stages inspectable without mixing temporary artifacts into final datasets.
