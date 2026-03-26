# Benchmark Tasks

## 1. Goal of This Document

This document defines a staged benchmark plan for building a reproducible image registration research environment before moving into MALDI-specific experiments.

The purpose is to:
- select concrete tasks
- bind tasks to datasets and methods
- define evaluation metrics
- create a realistic execution order
- make later MALDI work measurable and comparable

---

## 2. Overall Benchmark Strategy

The benchmark should progress from easier and more standard tasks to harder and more multimodal tasks.

### Recommended progression
1. **Mono-modal brain registration**
2. **Standardized benchmark registration**
3. **Multimodal public registration**
4. **Atlas-related registration**
5. **MALDI bridge tasks**
6. **MALDI-to-annotation / CCF tasks**

This progression minimizes debugging difficulty and ensures that failures in later tasks can be interpreted correctly.

---

## 3. Benchmark Task Table

| Task ID | Task Name | Dataset | Registration Type | Recommended Methods | Main Goal |
|---|---|---|---|---|---|
| T1 | OASIS classical baseline | OASIS | 3D mono-modal deformable registration | ANTs / SyN, elastix | Establish trusted classical baseline |
| T2 | OASIS deep baseline | OASIS | 3D mono-modal deformable registration | VoxelMorph | Establish first deep-learning baseline |
| T3 | IXI model comparison | IXI | 3D mono-modal registration | VoxelMorph, TransMorph, optional LapIRN | Compare model families on another standard dataset |
| T4 | Label-based evaluation task | LPBA40 | 3D mono-modal registration with labels | ANTs / SyN, VoxelMorph | Build label-overlap evaluation workflow |
| T5 | Standardized benchmark task | Learn2Reg OASIS | 3D mono-modal benchmark registration | ANTs / SyN, VoxelMorph, TransMorph | Move from ad hoc experiments to challenge-style benchmarking |
| T6 | First multimodal benchmark | Learn2Reg Abdomen MR-CT | 3D multimodal deformable registration | elastix, ANTs, VoxelMorph, TransMorph | Learn to handle modality gap |
| T7 | Harder benchmark task | Learn2Reg NLST | 3D deformable registration | ANTs / SyN, VoxelMorph, TransMorph | Stress-test robustness and generalization |
| T8 | Atlas registration prototype | Allen-related reference data or atlas-labeled brain data | 2D/3D atlas registration | ANTs, elastix, feature-based methods | Prepare for atlas-space reasoning |
| T9 | MALDI bridge task | MALDI + histology or MALDI + MRI public data | 2D/3D multimodal registration | elastix, ANTs, descriptor methods | First real MALDI registration experiments |
| T10 | MALDI to annotation / CCF | MALDI data + Allen reference / annotation | direct or indirect atlas registration | staged custom pipeline | Long-term project target |

---

## 4. Detailed Task Definitions

## T1. OASIS Classical Baseline

### Objective
Build the first reliable registration baseline using classical methods.

### Dataset
- OASIS

### Methods
- ANTs / SyN
- elastix

### Registration type
- 3D mono-modal deformable registration

### Evaluation
- Dice score if labels are available
- Hausdorff distance / HD95 if possible
- Jacobian regularity
- runtime and memory cost

### Expected output
- working preprocessing pipeline
- classical registration scripts
- baseline result table
- visualization of warped outputs

### Why this task matters
This is the benchmark foundation. If this task is unstable, later tasks will be much harder to trust.

---

## T2. OASIS Deep Baseline

### Objective
Reproduce a standard deep-learning registration baseline.

### Dataset
- OASIS

### Methods
- VoxelMorph

### Registration type
- 3D mono-modal deformable registration

### Evaluation
- same metrics as T1
- compare directly against ANTs / elastix

### Expected output
- working training and inference pipeline
- quantitative comparison with classical baseline
- notes on convergence and failure cases

### Why this task matters
This task establishes whether the project can reliably run learning-based registration at all.

---

## T3. IXI Model Comparison

### Objective
Compare registration models on a second common benchmark dataset.

### Dataset
- IXI

### Methods
- VoxelMorph
- TransMorph
- optional LapIRN

### Registration type
- 3D mono-modal registration

### Evaluation
- overlap metrics if labels available
- runtime
- robustness across subjects

### Expected output
- first model family comparison
- CNN vs Transformer comparison
- optional multi-scale comparison

### Why this task matters
A single successful dataset is not enough. This task checks whether the workflow generalizes.

---

## T4. Label-Based Evaluation Task

### Objective
Develop a clean evaluation workflow based on anatomical labels.

### Dataset
- LPBA40

### Methods
- ANTs / SyN
- VoxelMorph

### Registration type
- 3D mono-modal registration with label-based evaluation

### Evaluation
- Dice
- region-wise overlap analysis
- error by anatomical structure

### Expected output
- reusable label evaluation scripts
- region-level error reporting

### Why this task matters
Future MALDI-to-atlas work will require structured region-level evaluation, not only image similarity.

---

## T5. Learn2Reg OASIS Benchmark Task

### Objective
Transition from self-defined experiments to standardized benchmarking.

### Dataset
- Learn2Reg OASIS

### Methods
- ANTs / SyN
- VoxelMorph
- TransMorph

### Registration type
- 3D mono-modal benchmark registration

### Evaluation
- Learn2Reg-style evaluation setup
- benchmark-consistent reporting

### Expected output
- challenge-style experiment setup
- comparable results across methods

### Why this task matters
This task improves reproducibility and helps align the project with the broader registration literature.

---

## T6. First Multimodal Benchmark

### Objective
Learn to handle large modality gaps in a public benchmark setting.

### Dataset
- Learn2Reg Abdomen MR-CT

### Methods
- elastix
- ANTs / SyN with multimodal metrics
- VoxelMorph
- TransMorph

### Registration type
- 3D multimodal deformable registration

### Evaluation
- challenge metrics
- multimodal robustness
- failure analysis

### Expected output
- first stable multimodal benchmark pipeline
- comparison of classical vs deep methods in multimodal setting

### Why this task matters
This is the most important transition task before MALDI, because MALDI is also a difficult multimodal registration problem.

---

## T7. Harder Benchmark Task

### Objective
Test robustness on a more difficult public registration task.

### Dataset
- Learn2Reg NLST

### Methods
- ANTs / SyN
- VoxelMorph
- TransMorph

### Registration type
- advanced deformable registration benchmark

### Evaluation
- benchmark metrics
- robustness under harder deformation conditions

### Expected output
- stress-test results
- generalization notes

### Why this task matters
This task is useful once the first multimodal benchmark is stable.

---

## T8. Atlas Registration Prototype

### Objective
Start building the skill set needed for atlas-space registration.

### Dataset
- Allen-related reference data
- other atlas-labeled brain datasets if available

### Methods
- ANTs
- elastix
- feature-based registration methods

### Registration type
- 2D or 3D atlas registration

### Evaluation
- label overlap
- region-level alignment quality
- visual anatomical plausibility

### Expected output
- first atlas-alignment pipeline
- region-aware evaluation workflow

### Why this task matters
This task is the direct bridge from general registration to atlas-oriented reasoning.

---

## T9. MALDI Bridge Task

### Objective
Begin realistic MALDI registration without directly tackling MALDI-to-CCF yet.

### Dataset
- MALDI + histology public datasets
- MALDI + MRI public datasets if available

### Methods
- elastix
- ANTs
- descriptor-based multimodal registration
- optional pseudo-image generation from MALDI

### Registration type
- 2D or 3D multimodal MALDI registration

### Evaluation
- overlap or landmark error if available
- region consistency
- visual plausibility
- robustness to missing or distorted tissue

### Expected output
- first MALDI-specific registration benchmark
- first failure analysis for MALDI modality gap

### Why this task matters
This is where the project stops being general registration work and becomes directly relevant to the main research problem.

---

## T10. MALDI to Annotation / CCF

### Objective
Build an end-to-end atlas registration workflow for MALDI data.

### Dataset
- MALDI data
- Allen CCF reference / annotation data
- optional bridge modalities such as histology

### Methods
- indirect pipeline: `MALDI -> histology -> atlas / CCF`
- direct boundary or descriptor-based registration
- possible future learned multimodal alignment models

### Registration type
- atlas registration
- direct or indirect multimodal registration

### Evaluation
- region transfer accuracy
- anatomical consistency
- boundary alignment
- robustness across sections and subjects

### Expected output
- first end-to-end MALDI atlas mapping system
- feasibility comparison of indirect vs direct routes

### Why this task matters
This is the final target of the current research roadmap.

---

## 5. Recommended Execution Order

The recommended order is:

1. **T1** OASIS classical baseline
2. **T2** OASIS deep baseline
3. **T3** IXI model comparison
4. **T4** LPBA40 evaluation workflow
5. **T5** Learn2Reg OASIS benchmark
6. **T6** Learn2Reg Abdomen MR-CT
7. **T8** Atlas registration prototype
8. **T9** MALDI bridge task
9. **T10** MALDI to annotation / CCF
10. **T7** NLST as an optional robustness extension if needed earlier or later

This order can be adjusted, but T1, T2, and T6 are especially important.

---

## 6. Minimum Viable Benchmark Plan

If the project needs a smaller starting scope, use only these first five tasks:

1. T1 OASIS classical baseline
2. T2 OASIS deep baseline
3. T3 IXI model comparison
4. T5 Learn2Reg OASIS benchmark
5. T6 Learn2Reg Abdomen MR-CT multimodal benchmark

This reduced plan is already strong enough to support later MALDI work.

---

## 7. Core Evaluation Metrics

The benchmark framework should support these metrics whenever possible:

- Dice score
- Hausdorff distance / HD95
- TRE
- NCC / MI for similarity reporting where meaningful
- deformation smoothness
- Jacobian determinant regularity
- runtime
- GPU / CPU memory cost
- failure rate / non-convergence rate

For future MALDI tasks, also consider:
- anatomical region consistency
- annotation transfer quality
- robustness to tissue tears and missing sections

---

## 8. Practical Recommendation

The most important near-term tasks are:

### Must do first
- T1 OASIS classical baseline
- T2 OASIS deep baseline
- T6 first multimodal benchmark

### Must build early
- reusable evaluation scripts
- reusable visualization pipeline
- experiment logging and result tables

This ensures that later MALDI work is built on a trustworthy system.

---

## 9. Related Reference Documents

This file should be used together with:
- `docs/03_plan.md`
- `docs/04_dataset_inventory.md`
- `docs/05_baselines.md`
- `docs/index.md`

---

## 10. Sources

- OASIS official site: https://sites.wustl.edu/oasisbrains/
- IXI official dataset page: https://brain-development.org/ixi-dataset/
- LPBA40 / LONI atlas resource: https://resource.loni.usc.edu/resources/atlases/
- Learn2Reg main page: https://learn2reg.grand-challenge.org/
- Learn2Reg datasets: https://learn2reg.grand-challenge.org/Datasets
- Learn2Reg 2021: https://learn2reg.grand-challenge.org/Learn2Reg2021/
- Learn2Reg 2022: https://learn2reg.grand-challenge.org/learn2reg-2022/
- Learn2Reg 2024: https://learn2reg.grand-challenge.org/learn2reg-2024/
- Learn2Reg challenge paper: https://arxiv.org/abs/2112.04489
- ANTs official repository: https://github.com/ANTsX/ANTs
- ANTs wiki, Anatomy of an antsRegistration call: https://github.com/ANTsX/ANTs/wiki/Anatomy-of-an-antsRegistration-call
- elastix official site: https://elastix.dev/
- ITKElastix official repository: https://github.com/InsightSoftwareConsortium/ITKElastix
- VoxelMorph official repository: https://github.com/voxelmorph/voxelmorph
- VoxelMorph original paper: https://arxiv.org/abs/1802.02604
- TransMorph project page: https://junyuchen.me/TransMorph/
- TransMorph official repository: https://github.com/junyuchen245/TransMorph_Transformer_for_Medical_Image_Registration
- TransMorph paper: https://www.sciencedirect.com/science/article/pii/S1361841522002432
- LapIRN official repository: https://github.com/cwmok/LapIRN
- LapIRN paper: https://arxiv.org/abs/2006.16148
