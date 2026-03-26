# raw

Stores original inputs before benchmark preprocessing.

Belongs here:
- downloaded public datasets
- untouched source archives or extracted source files
- MALDI bridge source inputs before normalization

Do not commit:
- large downloads unless intentionally tracked
- processed derivatives that belong in `../processed/`

Workflow role:
Use `raw/` as the immutable starting point for reproducible dataset preparation.
