Research Task: Literature Review on Registering MALDI Imaging Data to the Allen CCFv3 Mouse Brain Atlas

Objective
Investigate whether researchers have attempted to register MALDI imaging mass spectrometry (MALDI-MSI) data from mouse brain tissue to the Allen Mouse Brain Atlas (Allen CCFv3).

The goal is to determine:
1. Whether this has already been done
2. If not, what related approaches exist
3. What technical methods are used for MALDI registration

Seed Papers (Start Here)
The following papers are relevant starting points. Read them first and extract their methods, references, and related work.

1. https://www.nature.com/articles/s41598-025-12862-2
   (Feature-based multimodal biomedical image registration)

2. https://www.sciencedirect.com/science/article/pii/S2667145X21000353
   (Multimodal MALDI imaging registration pipeline)

Use the references and citations of these papers to expand the literature search.

Key Question
Is there existing work that registers MALDI imaging data directly or indirectly to the Allen CCF mouse brain atlas?

If not, identify the closest existing pipelines.

Search Topics
Search for literature involving:

- MALDI imaging mass spectrometry registration
- MALDI-MSI alignment with histology
- MALDI registration with MRI or anatomical atlases
- spatial metabolomics / spatial lipidomics alignment
- mapping molecular imaging to anatomical brain atlases
- multimodal spatial omics registration

Important Keywords
Use combinations of:

MALDI imaging
MALDI-MSI
imaging mass spectrometry
spatial metabolomics
spatial lipidomics
multimodal registration
brain atlas registration
Allen Brain Atlas
Allen CCF
mouse brain atlas
histology alignment
spatial omics integration

Important Observation
MALDI images are usually not directly registered to atlases. Instead, a typical pipeline is:

MALDI → histology → atlas

Therefore identify papers using intermediate histology alignment.

For example, MALDI data are often first registered to histological microscopy images, which then serve as a bridge to anatomical atlases because direct registration is difficult due to modality differences and resolution mismatch. :contentReference[oaicite:0]{index=0}

Include such pipelines in the review.

For Each Relevant Paper Extract

- Citation
- Year
- Data modality (MALDI + what)
- Registration target (histology / MRI / atlas)
- Registration method
    - rigid / affine / nonlinear
    - feature-based vs intensity-based
    - classical vs deep learning
- Software or framework used
- Whether Allen CCF is used
- Strengths and limitations

Important Related Methods to Include

Also identify work in:

- MALDI ↔ histology registration
- MALDI ↔ microscopy
- MALDI ↔ MRI
- MALDI ↔ spatial transcriptomics
- atlas mapping for other spatial omics

These approaches may provide a path toward atlas registration.

Expected Output

Produce a structured report with:

1. Overview of MALDI image registration methods
2. Table of relevant papers
3. Existing pipelines for multimodal registration
4. Whether Allen CCF registration exists
5. Possible technical pipelines to solve the problem
6. Gaps in the literature

Goal

Determine whether registering MALDI images to the Allen CCFv3 mouse brain atlas is:

- already solved
- partially solved
- largely unexplored

Target at least 30–50 relevant papers.
Prioritize papers from:
Nature Methods
Nature Communications
Analytical Chemistry
Analytica Chimica Acta
Bioinformatics
Medical Image Analysis
MICCAI
ISBI