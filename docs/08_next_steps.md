# Next Steps

## 1. Goal of This Document

This document converts the larger research roadmap into a short-term execution plan. It is intended to guide the next 1-2 weeks of practical work.

---

## 2. Immediate Priorities

The project should focus first on three things:

1. **prepare datasets**
2. **run first baselines**
3. **build evaluation infrastructure**

The most important principle is:

> do not start with MALDI-specific model innovation yet

First build a stable, reproducible registration benchmark environment.

---

## 3. Recommended 1-2 Week Checklist

## Week 1: Foundation

### Task 1. Finalize dataset shortlist
- [ ] Confirm the first-wave datasets:
  - [ ] OASIS
  - [ ] IXI
  - [ ] LPBA40
  - [ ] Learn2Reg OASIS
  - [ ] Learn2Reg Abdomen MR-CT
- [ ] Record download/access requirements
- [ ] Record file formats and expected preprocessing steps
- [ ] Decide which dataset will be the first runnable experiment

### Task 2. Set up project structure for experiments
- [ ] Decide the code layout for datasets, preprocessing, methods, outputs, and evaluation
- [ ] Create folders for:
  - [ ] raw data
  - [ ] processed data
  - [ ] experiment configs
  - [ ] outputs / visualizations
  - [ ] logs
- [ ] Define naming rules for experiments and result files

### Task 3. Prepare the first dataset
- [ ] Download or request access to OASIS
- [ ] Inspect image orientation, spacing, and metadata
- [ ] Define the preprocessing pipeline
- [ ] Save a small subset for quick testing

### Task 4. Define evaluation scripts
- [ ] Decide the first metrics to implement:
  - [ ] Dice
  - [ ] HD95
  - [ ] Jacobian regularity
  - [ ] runtime
- [ ] Define result output format
- [ ] Define visualization output format

---

## Week 2: First Benchmarks

### Task 5. Run the first classical baseline
- [ ] Run ANTs / SyN on OASIS
- [ ] Save transformed outputs and logs
- [ ] Evaluate with the agreed metrics
- [ ] Record failure cases and parameter settings

### Task 6. Run the second classical baseline
- [ ] Run elastix on the same or comparable OASIS subset
- [ ] Compare against ANTs
- [ ] Record where the two methods differ

### Task 7. Run the first deep-learning baseline
- [ ] Prepare OASIS data for VoxelMorph
- [ ] Train or run inference with a standard setup
- [ ] Compare against the classical baselines
- [ ] Record runtime and memory tradeoffs

### Task 8. Build benchmark reporting template
- [ ] Create a standard result table
- [ ] Create a standard experiment note template
- [ ] Save qualitative visual comparisons for each method

---

## 4. First Milestone

At the end of this short-term stage, the project should have:

- one prepared public dataset
- one working classical baseline
- one working deep-learning baseline
- one reusable evaluation script set
- one reproducible reporting template

That is the real starting milestone for the broader research project.

---

## 5. What Should Not Be Prioritized Yet

Do **not** prioritize these too early:

- custom MALDI-specific network design
- direct MALDI-to-CCF registration
- too many model variants
- large-scale hyperparameter sweeps
- chasing SOTA before the benchmark is stable

These are important later, but they are not the right first step.

---

## 6. Near-Term Reading / Preparation Priorities

The most useful technical materials to read while implementing are:

- ANTs registration workflow documentation
- elastix configuration examples
- VoxelMorph training / inference docs
- TransMorph paper and repo structure
- Learn2Reg task descriptions and baseline repos

This reading should support implementation, not replace it.

---

## 7. Recommended First Runnable Sequence

If you want the simplest practical starting sequence, do this:

1. OASIS access and inspection
2. OASIS preprocessing
3. ANTs baseline on a small subset
4. elastix baseline on the same subset
5. VoxelMorph baseline on the same task
6. metric calculation and result table

This is the clearest first sprint.

---

## 8. Decision Points to Revisit After First Baselines

After the first baselines are working, revisit:

- whether OASIS should remain the main starting benchmark
- whether to move next to IXI or directly to Learn2Reg OASIS
- whether the next important task is TransMorph or multimodal registration
- how soon to introduce Abdomen MR-CT
- what atlas-related data should be added next

---

## 9. Success Criteria for the Next Stage

The next short-term stage is successful if:

- dataset preparation is reproducible
- baseline methods run end-to-end
- metrics are computed consistently
- outputs can be visually inspected
- methods can be compared fairly

If these conditions are met, the project is ready to move into richer benchmarking and later MALDI bridge tasks.

---

## 10. Practical Recommendation

The single most important next step is:

> get **OASIS + ANTs + evaluation** working first

That gives the project a concrete start and reduces uncertainty for everything that follows.
