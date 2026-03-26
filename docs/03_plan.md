# Research Plan

## 1. Project Goal

Build a practical and reproducible research pipeline for image registration that eventually supports:

`MALDI-MSI -> annotation / Allen CCF`

The long-term objective is not only to align MALDI data to anatomical reference space, but to establish a stepwise path from well-studied public registration benchmarks to a robust MALDI-specific multimodal registration system.

---

## 2. Core Strategy

The project should proceed in stages rather than directly attacking MALDI-to-CCF registration from the beginning.

### Recommended overall path

1. **Collect public registration datasets**
2. **Reproduce common registration pipelines on public datasets**
3. **Benchmark classical and deep-learning registration methods**
4. **Introduce MALDI-related multimodal datasets**
5. **Develop MALDI-to-histology / MALDI-to-atlas pipelines**
6. **Move toward direct MALDI-to-annotation / CCF registration**

This is the right order because:
- MALDI registration is highly multimodal and difficult to debug directly.
- Public datasets provide stable ground truth and established baselines.
- A benchmark-first workflow makes later algorithm changes measurable.
- Reproducing existing methods first reduces the risk of building on weak foundations.

---

## 3. Main Research Question

How can we progressively build from standard image registration benchmarks toward a reliable pipeline for aligning MALDI-MSI data to atlas annotations and eventually the Allen CCF?

---

## 4. Phase Plan

## Phase 0. Scope Definition and Benchmark Setup

### Objective
Define exactly what kinds of registration problems this project will solve first.

### Tasks
- Separate the project into registration task types:
  - rigid registration
  - affine registration
  - deformable registration
  - mono-modal registration
  - multi-modal registration
  - 2D slice-to-slice registration
  - 2D slice-to-atlas registration
  - 3D volume registration
- Decide the first benchmark tasks to prioritize.
- Define evaluation metrics.

### Recommended first benchmark tasks
1. **2D multimodal registration**
2. **3D mono-modal deformable registration**
3. **2D/3D atlas registration**

### Deliverables
- task taxonomy
- benchmark table
- metric definitions

### Suggested metrics
- Dice score
- Hausdorff distance
- TRE (target registration error)
- NCC / MI where relevant
- deformation smoothness / Jacobian regularity
- runtime and memory cost

---

## Phase 1. Public Dataset Collection

### Objective
Build a clean dataset inventory for registration experiments.

### Priority
This should be the **first major task**.

### Dataset categories to collect

#### A. General registration benchmark datasets
Used to verify that standard pipelines and models work correctly.

Examples to collect:
- datasets commonly used by **VoxelMorph**
- brain MRI registration datasets
- medical image registration benchmarks from MICCAI / Learn2Reg
- histology registration benchmarks if available

#### B. Atlas-related datasets
Used to practice registration into reference coordinate systems.

Examples:
- Allen Brain Atlas / Allen CCF reference data
- mouse brain MRI or histology datasets with anatomical labels
- public atlas-labeled brain section datasets

#### C. MALDI-related multimodal datasets
Used to transition from generic registration toward the real target problem.

Examples already identified from current documents:
- MetaVision3D / Chen et al. dataset
- METASPACE mouse brain related datasets
- MassIVE datasets with MALDI + H&E
- PRIDE / ProteomeXchange serial MALDI datasets

### For each dataset, record
- name
- modality
- dimension (2D / 3D)
- paired target modality
- labels / landmarks availability
- file format
- public access method
- preprocessing requirements
- registration task type supported
- evaluation feasibility

### Deliverables
- dataset inventory document
- dataset comparison table
- shortlist of datasets to use in phases 2–4

---

## Phase 2. Reproduce Classical Registration Pipelines

### Objective
Run standard non-deep-learning registration methods successfully on public data.

### Why this matters
Before using learned models, the project needs strong classical baselines. In many multimodal medical registration settings, classical methods remain highly competitive and easier to interpret.

### Methods to reproduce
- rigid registration
- affine registration
- B-spline / elastic registration
- diffeomorphic registration
- feature-based registration
- mutual-information-based multimodal registration

### Suggested tools/frameworks
- ANTs / SyN
- elastix / SimpleElastix
- SimpleITK
- possibly ITK-based preprocessing pipelines

### Deliverables
- reproducible baseline scripts
- baseline performance table
- notes on failure cases

---

## Phase 3. Reproduce Common Deep Learning Registration Models

### Objective
Run popular learning-based registration models on public datasets.

### Priority
This should happen **after** classical baselines are stable.

### Candidate models
- VoxelMorph
- TransMorph
- LapIRN
- other widely used deformable registration networks
- modality-independent descriptor based methods where applicable

### Key point
At this stage, the goal is **not** to solve MALDI yet. The goal is to understand:
- data formatting
- training pipelines
- loss design
- inference stability
- evaluation procedures

### Deliverables
- at least one working VoxelMorph-style pipeline
- one transformer or newer baseline if feasible
- comparison with classical baselines

---

## Phase 4. Build a Unified Registration Benchmark Framework

### Objective
Standardize experimentation so all methods can be compared fairly.

### Tasks
- unify data loading
- unify preprocessing
- unify train/val/test splits
- unify evaluation scripts
- unify visualization outputs
- track experiments systematically

### Output should support
- classical methods
- deep learning methods
- 2D and 3D tasks
- multimodal and mono-modal tasks

### Deliverables
- benchmark pipeline
- experiment config structure
- result tables and visualization templates

---

## Phase 5. Introduce MALDI Data as a New Modality

### Objective
Move from generic registration benchmarks into the actual research problem.

### First sub-goal
Do **not** directly target MALDI-to-CCF first.
Instead start with:

`MALDI -> histology`

or

`MALDI -> MRI`

because these are more realistic intermediate tasks and better supported by prior literature.

### Suggested directions
- generate structural maps from MALDI using PCA / UMAP / t-SNE / selected ion images
- test feature-based matching on molecular boundary maps
- test MI-based classical multimodal registration
- test descriptor-based multimodal alignment

### Deliverables
- MALDI preprocessing workflow
- pseudo-image generation workflow from MALDI spectra
- first MALDI multimodal alignment results

---

## Phase 6. MALDI-to-Atlas / MALDI-to-CCF Pipeline

### Objective
Develop an atlas-mapping pipeline that can place MALDI information into anatomical reference space.

### Stage 6A. Indirect atlas mapping
Recommended first route:

`MALDI -> histology -> atlas / CCF`

This is the most literature-supported path and should become the first serious target system.

### Stage 6B. Reduced-bridge or direct mapping
After the indirect route is reliable, explore:
- MALDI structural embedding -> atlas boundary alignment
- virtual histology synthesis
- modality-bridging translation models
- direct deformable registration to annotation masks or atlas-derived structures

### Deliverables
- first end-to-end indirect MALDI-to-CCF pipeline
- error analysis by region and modality
- feasibility study for direct mapping

---

## Phase 7. Algorithm Improvement and Novel Contribution

### Objective
After the baseline MALDI pipeline works, begin research innovation.

### Candidate innovation directions
- modality-invariant feature learning for MALDI-to-atlas alignment
- better pseudo-image generation from hyperspectral MALDI
- registration with sparse / weak anatomical supervision
- annotation-aware registration losses
- uncertainty-aware deformation modeling
- serial-slice consistency constraints for 3D reconstruction

### Principle
Novelty should be introduced only after the benchmark and baseline system are stable.

---

## 5. Recommended Immediate Priorities

### Priority 1. Dataset inventory
This is the most important immediate task.

Create a structured list of:
- VoxelMorph training/evaluation datasets
- popular public medical registration benchmarks
- atlas-aligned brain datasets
- public MALDI multimodal datasets

### Priority 2. Baseline classical pipeline
Get at least one standard classical registration workflow running end-to-end.

Recommended first choice:
- SimpleITK or elastix for 2D/3D registration
- ANTs/SyN for deformable registration

### Priority 3. Baseline deep-learning pipeline
Run VoxelMorph or another common registration model on a public benchmark dataset.

### Priority 4. Unified evaluation
Create a reusable benchmarking and visualization pipeline.

### Priority 5. MALDI bridge task
Start with MALDI-to-histology or MALDI-to-MRI before direct MALDI-to-CCF.

---

## 6. My Assessment of Your Proposed Direction

I think your idea is **correct and strategically strong**.

The most important refinement is this:

> Do not treat “collect datasets” as only a data-gathering task.
> Treat it as the beginning of the entire benchmark design.

In practice, your first real milestone should be:

**"Build a benchmarkable registration research environment on public data."**

That means the first phase should produce:
- usable datasets
- reproducible baselines
- evaluation metrics
- visualization tools

Once those are in place, adding MALDI becomes a research step rather than an engineering scramble.

---

## 7. Suggested Near-Term Deliverables

Within the next stage of the project, the most useful outputs would be:

1. `docs/04_dataset_inventory.md`
2. `docs/06_benchmark_tasks.md`
3. `docs/05_baselines.md`
4. `docs/07_evaluation.md`
5. `docs/03_plan.md`
6. `docs/index.md`

---

## 8. One-Sentence Project Roadmap

First build a reliable registration benchmark on public datasets, then reproduce standard classical and deep models, then introduce MALDI as a multimodal target, and finally push toward MALDI-to-annotation / Allen CCF registration.
