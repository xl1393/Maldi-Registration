# processed

Stores benchmark-ready derivatives prepared from raw datasets.

Belongs here:
- normalized or resampled data used by experiments
- train/val/test-ready dataset layouts
- evaluation-ready labels or metadata derived from raw inputs

Do not commit:
- scratch intermediates that belong in `../interim/`
- generated run outputs that belong in `../../outputs/`

Workflow role:
Experiments should consume data from `processed/` whenever possible for reproducibility.
