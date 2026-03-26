# Registration Baselines and Common Pipelines

## 1. Goal of This Document

This document records common image registration pipelines, popular registration models, and practical recommendations for building a benchmark-first research workflow. It is intended as a working reference for the MALDI registration project.

---

## 2. Common Registration Pipeline Pattern

A very common medical image registration workflow is:

1. **Preprocessing**
   - resample to a common spacing
   - normalize intensity
   - crop / mask if needed
   - optional bias correction

2. **Initialization / Linear Registration**
   - identity or center initialization
   - rigid registration
   - affine registration

3. **Deformable Registration**
   - B-spline or elastic deformation
   - diffeomorphic deformation such as SyN

4. **Warping and Evaluation**
   - transform images / labels / landmarks
   - evaluate with Dice, TRE, Hausdorff distance, runtime, and deformation regularity

This pattern is useful because it separates easy global alignment from harder local deformation.

---

## 3. Classical Baseline Pipelines

## 3.1 ANTs / SyN pipeline

### Typical use
A strong classical baseline for deformable medical image registration.

### Standard pipeline
`Rigid -> Affine -> SyN`

### Input
- moving image
- fixed image
- optional masks / labels / landmarks

### Output
- affine transform
- deformable warp field
- warped image / labels

### Suitable data
- brain MRI
- CT / MR registration
- atlas registration
- mono-modal and some multimodal tasks

### Strengths
- widely trusted baseline
- strong deformable registration performance
- common reference method in literature

### Limitations
- computationally slower than learned models
- parameter tuning matters
- workflow can be harder for beginners

### Recommendation
This should be one of the **first baselines** to reproduce.

---

## 3.2 elastix / ITKElastix pipeline

### Typical use
Flexible classical registration toolkit for rigid, affine, and non-rigid registration.

### Standard pipeline
`Rigid -> Affine -> B-spline`

### Input
- moving image
- fixed image
- parameter maps

### Output
- transformation parameters
- warped image / labels

### Suitable data
- MRI
- CT
- multimodal medical image registration
- atlas alignment

### Strengths
- modular and configurable
- good for controlled experiments
- especially useful in multimodal settings

### Limitations
- requires parameter tuning
- less end-to-end convenient than some modern DL repos

### Recommendation
This should be another **core classical baseline**, especially for multimodal experiments.

---

## 3.3 SimpleITK registration workflow

### Typical use
Framework for scripting registration pipelines and building unified experiments.

### Common role
- preprocessing
- rigid / affine registration
- metric and optimizer experimentation
- evaluation and prototyping

### Input
- moving image
- fixed image
- selected transform / metric / optimizer

### Output
- transform
- resampled image
- evaluation-ready workflow

### Suitable data
- general-purpose 2D / 3D medical images
- experiments where you want full control of the registration stack

### Strengths
- very flexible
- clean programmatic interface
- good for benchmarking infrastructure

### Limitations
- less "out-of-the-box SOTA" than specialized methods
- requires more manual design

### Recommendation
Use this as an **infrastructure and experimentation layer**, even if ANTs / elastix remain the main baselines.

---

## 4. Popular Deep Learning Registration Models

## 4.1 VoxelMorph

### Typical use
The most common deep-learning baseline for deformable medical image registration.

### Input
- moving image
- fixed image

### Output
- dense deformation field
- warped moving image

### Suitable data
- brain MRI registration
- 2D / 3D registration benchmarks
- benchmark-first experiments

### Strengths
- widely known and widely used
- easy to justify as a baseline
- many follow-up methods compare against it
- useful for learning registration training pipelines

### Limitations
- not always state of the art
- may be weaker than newer transformer-based models on some tasks

### Recommendation
This should be the **first deep-learning model** to reproduce.

---

## 4.2 TransMorph

### Typical use
Transformer-based unsupervised medical image registration.

### Input
- moving image
- fixed image

### Output
- deformation field
- warped moving image

### Suitable data
- brain MRI benchmarks
- OASIS / IXI style tasks
- Learn2Reg-style evaluation

### Strengths
- strong and popular modern baseline
- good comparison point against CNN-based methods
- representative of transformer-style registration research

### Limitations
- heavier than simpler CNN baselines
- training and memory cost may be higher

### Recommendation
This is a strong **second deep-learning baseline** after VoxelMorph.

---

## 4.3 LapIRN

### Typical use
Multi-scale coarse-to-fine deformable registration.

### Input
- moving image
- fixed image

### Output
- hierarchical deformation predictions
- warped image

### Suitable data
- 3D deformable registration
- brain MRI benchmarks
- model comparison studies

### Strengths
- efficient hierarchical design
- good baseline for comparing multi-scale methods

### Limitations
- less universally adopted than VoxelMorph as a first baseline
- may require more effort to integrate into a unified benchmark

### Recommendation
Good as a **third deep-learning baseline** after VoxelMorph and TransMorph.

---

## 5. Recommended Starting Benchmark Stack

If the goal is to build a solid registration research foundation, the most practical starting stack is:

### Classical baselines
1. **ANTs / SyN**
2. **elastix / ITKElastix**

### Deep-learning baselines
1. **VoxelMorph**
2. **TransMorph**
3. **LapIRN** (optional but valuable)

This combination gives:
- a trusted classical baseline
- a flexible multimodal classical baseline
- a standard CNN registration baseline
- a transformer registration baseline
- a multi-scale registration baseline

---

## 6. Recommended Research Order

1. Reproduce **ANTs / SyN** on a public dataset
2. Reproduce **elastix** on the same or similar dataset
3. Reproduce **VoxelMorph**
4. Add **TransMorph**
5. Add **LapIRN** if needed
6. Standardize evaluation and visualization
7. Move into more difficult multimodal tasks
8. Only then begin MALDI-specific experiments

This order reduces risk and makes debugging much easier.

---

## 7. Relevance to MALDI Registration

For the MALDI project, the most important lesson is:

- do **not** start with direct MALDI-to-CCF registration
- first build competence on standard registration tasks
- then move into multimodal tasks
- then use MALDI as the hard target modality

A realistic transition path is:

`public mono-modal data -> public multimodal data -> MALDI to histology / MRI -> MALDI to atlas / CCF`

---

## 8. Practical Recommendation

If only a few methods can be prioritized, use:

### Must-run
- ANTs / SyN
- elastix
- VoxelMorph

### Next-run
- TransMorph

### Later
- LapIRN

That is enough to establish a serious benchmark-first research environment.

---

## 9. Sources

### Classical pipelines
- ANTs official repository: https://github.com/ANTsX/ANTs
- ANTs wiki, Anatomy of an antsRegistration call: https://github.com/ANTsX/ANTs/wiki/Anatomy-of-an-antsRegistration-call
- ANTs wiki, ANTS and antsRegistration: https://github.com/ANTsX/ANTs/wiki/ANTS-and-antsRegistration
- elastix official site: https://elastix.dev/
- ITKElastix official repository: https://github.com/InsightSoftwareConsortium/ITKElastix
- SimpleITK Registration Overview: https://simpleitk.readthedocs.io/en/v2.1.0/registrationOverview.html

### Benchmarks and challenge resources
- Learn2Reg main page: https://learn2reg.grand-challenge.org/
- Learn2Reg datasets: https://learn2reg.grand-challenge.org/Datasets
- Learn2Reg 2021: https://learn2reg.grand-challenge.org/Learn2Reg2021/
- Learn2Reg 2022: https://learn2reg.grand-challenge.org/learn2reg-2022/
- Learn2Reg 2024: https://learn2reg.grand-challenge.org/learn2reg-2024/
- Learn2Reg baseline repository (LUMIR): https://github.com/JHU-MedImage-Reg/LUMIR_L2R
- Learn2Reg challenge paper: https://arxiv.org/abs/2112.04489

### Deep-learning models
- VoxelMorph official repository: https://github.com/voxelmorph/voxelmorph
- VoxelMorph original paper: https://arxiv.org/abs/1802.02604
- TransMorph project page: https://junyuchen.me/TransMorph/
- TransMorph official repository: https://github.com/junyuchen245/TransMorph_Transformer_for_Medical_Image_Registration
- TransMorph paper: https://www.sciencedirect.com/science/article/pii/S1361841522002432
- TransMorph arXiv preprint: https://arxiv.org/abs/2111.10480
- TransMorph TVF repository: https://github.com/junyuchen245/TransMorph_TVF
- LapIRN official repository: https://github.com/cwmok/LapIRN
- LapIRN paper: https://arxiv.org/abs/2006.16148

### Recent review / discussion
- NeurIPS 2024 paper, Deep Learning in Medical Image Registration: Magic: https://papers.nips.cc/paper_files/paper/2024/file/c3fe2a07ec47b89c50e89706d2e23358-Paper-Conference.pdf
- Medical image registration survey repository: https://github.com/JHU-MedImage-Reg/MedImgReg_Survey
