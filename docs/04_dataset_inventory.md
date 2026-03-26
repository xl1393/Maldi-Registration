# Dataset Inventory for Registration Research

## 1. Goal of This Document

This document records public datasets that are useful for building, reproducing, and benchmarking image registration methods. The focus is on datasets relevant to:

- classical registration baselines
- deep-learning registration models
- mono-modal registration
- multimodal registration
- eventual transition toward MALDI-related multimodal registration

---

## 2. Recommended First-Wave Datasets

These are the most useful datasets to start with.

| Dataset | Modality | Task Type | Typical Use | Why It Matters | Access / Source |
|---|---|---|---|---|---|
| **OASIS** | Brain MRI | Mono-modal, inter-subject registration | Classical and deep-learning brain registration baselines | One of the most common starting datasets in registration research | OASIS official site |
| **IXI** | Brain MRI | Mono-modal registration, atlas-to-subject | VoxelMorph / TransMorph style benchmarks | Widely used and stable public benchmark | IXI official site |
| **LPBA40** | Brain MRI + labels | Mono-modal registration with label evaluation | Dice-based evaluation and smaller benchmark studies | Useful for label-based evaluation | LONI atlas resource |
| **Learn2Reg OASIS** | Brain MRI | Standardized benchmark registration | Fair comparison across methods | Better benchmark structure than ad hoc experiments | Learn2Reg datasets |
| **Learn2Reg Abdomen MR-CT** | Abdomen MR + CT | Multimodal deformable registration | Transition from mono-modal to real multimodal registration | Important bridge toward MALDI-like modality gaps | Learn2Reg datasets |
| **Learn2Reg NLST** | CT | Deformable benchmark registration | Advanced benchmark and robustness testing | Good second-stage benchmark | Learn2Reg 2022 / NLST official pages |

---

## 3. Dataset Details

## 3.1 OASIS

### Modality
- brain MRI

### Task type
- mono-modal inter-subject registration
- atlas / label transfer evaluation

### Typical use
- VoxelMorph-style training
- classical ANTs / SyN baseline
- evaluation with anatomical labels

### Strengths
- very common in literature
- easy to justify as a benchmark
- strong ecosystem around it

### Limitations
- mostly mono-modal
- not sufficient alone for studying large modality gaps

### Recommendation
This should be the **first dataset** to use.

---

## 3.2 IXI

### Modality
- brain MRI

### Task type
- mono-modal registration
- atlas-to-subject and inter-subject registration

### Typical use
- reproduction of published registration models
- supplemental benchmark beyond OASIS

### Strengths
- widely used
- stable public access
- common in registration repos

### Limitations
- still relatively far from difficult multimodal problems

### Recommendation
Use this as the **second general-purpose brain registration dataset**.

---

## 3.3 LPBA40

### Modality
- brain MRI with labels

### Task type
- label-based registration evaluation

### Typical use
- Dice-based benchmark evaluation
- smaller-scale sanity check experiments

### Strengths
- useful when you need interpretable overlap metrics
- practical for smaller experiments

### Limitations
- smaller than broader benchmark datasets

### Recommendation
Good as an **evaluation-oriented supplementary dataset**.

---

## 3.4 Learn2Reg OASIS

### Modality
- brain MRI

### Task type
- challenge-style benchmark registration

### Typical use
- fair method comparison
- standardized train / test splits
- standardized evaluation

### Strengths
- benchmark-ready
- challenge ecosystem
- useful for comparing against published methods

### Limitations
- still mono-modal brain registration

### Recommendation
Use this when moving from simple reproduction to **serious benchmarking**.

---

## 3.5 Learn2Reg Abdomen MR-CT

### Modality
- abdomen MR and CT

### Task type
- multimodal deformable registration

### Typical use
- testing classical multimodal registration
- testing deep models under modality gap
- learning how similarity metrics and model design behave when modalities differ strongly

### Strengths
- true multimodal benchmark
- much closer to the challenges faced in MALDI registration than mono-modal MRI tasks

### Limitations
- more difficult than mono-modal registration
- may require more careful preprocessing and evaluation design

### Recommendation
This should be the **first major multimodal benchmark dataset** in the project.

---

## 3.6 Learn2Reg NLST

### Modality
- CT

### Task type
- deformable registration benchmark

### Typical use
- more advanced registration benchmarking
- robustness testing
- performance comparison under harder deformation patterns

### Strengths
- challenge-based benchmark
- useful second-stage dataset after simpler benchmarks are stable

### Limitations
- not ideal as the very first dataset

### Recommendation
Use after OASIS / IXI / Abdomen MR-CT are already running.

---

## 4. Datasets Commonly Referenced by Specific Models

| Model / Method | Commonly Used Public Datasets |
|---|---|
| **VoxelMorph** | OASIS, IXI |
| **TransMorph** | OASIS, IXI, Learn2Reg OASIS |
| **ANTs / SyN** | OASIS, Learn2Reg tasks, many MRI / CT registration datasets |
| **elastix** | MRI, CT, multimodal registration datasets, Learn2Reg-style tasks |
| **LapIRN** | Common brain MRI benchmark datasets, often OASIS-style deformable registration tasks |

This table reflects the most common public benchmark associations identified from official project pages and challenge resources.

---

## 5. Recommended Dataset Progression for This Project

To support the eventual MALDI registration goal, the dataset order should be:

1. **OASIS**
2. **IXI**
3. **LPBA40**
4. **Learn2Reg OASIS**
5. **Learn2Reg Abdomen MR-CT**
6. **Learn2Reg NLST**

This progression is useful because it moves from:
- easy / standard mono-modal brain registration
- to standardized benchmarking
- to real multimodal registration difficulty

That is the right setup before introducing MALDI.

---

## 6. Relevance to MALDI Research

These datasets are not MALDI datasets, but they are still extremely important because they let the project first establish:

- correct preprocessing workflows
- baseline registration pipelines
- model training and evaluation procedures
- fair comparison methodology

Only after this foundation is stable should the project move into MALDI-specific multimodal datasets.

---

## 7. Next Dataset Layer for MALDI Transition

After the first-wave registration benchmarks are stable, the next data layer should include:

- MALDI + histology public datasets
- MALDI + MRI public datasets if available
- atlas-related brain datasets with labels
- Allen-related reference data

These will support the transition:

`public registration benchmarks -> multimodal benchmarks -> MALDI bridge tasks -> MALDI to atlas / CCF`

---

## 8. Sources

### General dataset and benchmark sources
- OASIS official site: https://sites.wustl.edu/oasisbrains/
- IXI official dataset page: https://brain-development.org/ixi-dataset/
- LPBA40 / LONI atlas resource: https://resource.loni.usc.edu/resources/atlases/
- Learn2Reg main page: https://learn2reg.grand-challenge.org/
- Learn2Reg datasets: https://learn2reg.grand-challenge.org/Datasets
- Learn2Reg 2021: https://learn2reg.grand-challenge.org/Learn2Reg2021/
- Learn2Reg 2022: https://learn2reg.grand-challenge.org/learn2reg-2022/
- Learn2Reg 2024: https://learn2reg.grand-challenge.org/learn2reg-2024/
- Learn2Reg challenge paper: https://arxiv.org/abs/2112.04489

### Dataset pages and related sources for model usage context
- VoxelMorph official repository: https://github.com/voxelmorph/voxelmorph
- Processed OASIS data for VoxelMorph / HyperMorph-related work: https://github.com/adalca/medical-datasets/blob/master/neurite-oasis.md
- TransMorph official repository: https://github.com/junyuchen245/TransMorph_Transformer_for_Medical_Image_Registration
- TransMorph on OASIS: https://github.com/junyuchen245/TransMorph_Transformer_for_Medical_Image_Registration/blob/main/OASIS/TransMorph_on_OASIS.md
- TransMorph on IXI: https://github.com/junyuchen245/TransMorph_Transformer_for_Medical_Image_Registration/blob/main/IXI/TransMorph_on_IXI.md

### Official underlying data sources for challenge-linked datasets
- NLST official source at NCI CDAS: https://cdas.cancer.gov/nlst/
- NLST collection at TCIA: https://www.cancerimagingarchive.net/collection/nlst/
- CHAOS challenge page: https://chaos.grand-challenge.org/
- BCV challenge page: https://www.synapse.org/Synapse:syn3193805/wiki/217786
