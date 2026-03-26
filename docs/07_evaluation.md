# Evaluation Guide

## 1. Goal of This Document

This document defines a consistent evaluation framework for the registration project. The goal is to ensure that results from classical methods, deep-learning models, multimodal tasks, and future MALDI experiments are all reported in a comparable way.

---

## 2. Evaluation Principles

The project should follow these principles:

1. **Use the same metrics across methods whenever possible**
2. **Separate image similarity from anatomical accuracy**
3. **Report both accuracy and stability**
4. **Include runtime and computational cost**
5. **Track failure modes, not only average success**
6. **For MALDI tasks, emphasize anatomical plausibility and annotation transfer quality**

---

## 3. Core Metric Categories

Registration evaluation should be divided into five categories:

1. **Overlap metrics**
2. **Distance metrics**
3. **Landmark metrics**
4. **Deformation regularity metrics**
5. **Efficiency and robustness metrics**

---

## 4. Overlap Metrics

## 4.1 Dice Score

### Definition
Measures overlap between warped segmentation and target segmentation.

### Use case
- brain MRI registration with anatomical labels
- atlas registration
- region transfer evaluation

### Interpretation
- higher is better
- region-wise Dice is often more informative than only the mean Dice

### Recommendation
Report:
- mean Dice
- median Dice
- per-region Dice if labels are available

---

## 4.2 Jaccard Index

### Definition
Alternative overlap metric related to Dice.

### Use case
- same settings as Dice

### Recommendation
Optional. Dice is usually the main overlap metric.

---

## 5. Distance Metrics

## 5.1 Hausdorff Distance

### Definition
Measures boundary mismatch between structures.

### Use case
- segmentation / label transfer quality
- evaluating anatomical boundary alignment

### Recommendation
Prefer **HD95** over raw Hausdorff distance because it is less sensitive to outliers.

### Report
- HD95 per structure if possible
- mean HD95

---

## 5.2 Average Surface Distance

### Definition
Measures average boundary distance between aligned structures.

### Use case
- anatomical boundary evaluation
- complementary metric to Dice and HD95

### Recommendation
Useful if region boundaries are important.

---

## 6. Landmark Metrics

## 6.1 TRE (Target Registration Error)

### Definition
Distance between corresponding landmarks after registration.

### Use case
- landmark-based benchmark tasks
- multimodal registration
- atlas registration with anatomical landmarks

### Recommendation
If landmark annotations exist, TRE should be reported.

### Report
- mean TRE
- median TRE
- standard deviation

---

## 7. Image Similarity Metrics

These metrics do **not** directly prove anatomical correctness, but they are still useful for optimization and supplementary reporting.

## 7.1 NCC (Normalized Cross-Correlation)

### Use case
- mono-modal registration
- MRI-to-MRI style tasks

### Recommendation
Useful for mono-modal tasks, but should not be the only reported metric.

---

## 7.2 Mutual Information (MI)

### Use case
- multimodal registration
- MR-CT style tasks
- potential MALDI bridge tasks

### Recommendation
Useful for classical multimodal baselines and supplementary reporting.

### Warning
High MI does not automatically mean anatomically correct registration.

---

## 8. Deformation Regularity Metrics

## 8.1 Jacobian Determinant Statistics

### Definition
Measures local volume changes in the deformation field.

### Use case
- deformable registration
- comparing regularity of different models

### What to report
- percentage of non-positive Jacobian values if relevant
- min / max / mean Jacobian statistics
- foldings or invalid deformation rate

### Why it matters
A visually good registration may still be anatomically implausible if the deformation field is irregular.

---

## 8.2 Smoothness / Bending Energy

### Use case
- compare deformation smoothness across methods
- evaluate regularization strength

### Recommendation
Optional, but useful when comparing deep models.

---

## 9. Efficiency and Robustness Metrics

## 9.1 Runtime

### Report separately for
- preprocessing time
- registration / inference time
- evaluation time if needed

### Why it matters
Classical methods may be more accurate but slower; learned methods may be faster at inference.

---

## 9.2 Memory Usage

### Report
- GPU memory for deep models
- CPU / RAM usage for classical methods when relevant

### Why it matters
This is important for judging practical deployment and reproducibility.

---

## 9.3 Failure Rate

### Definition
How often the method fails, diverges, folds excessively, or produces anatomically implausible outputs.

### Recommendation
Always record:
- number of failed cases
- reason for failure
- whether failure is due to preprocessing, optimization, or model inference

---

## 10. Task-Specific Metric Recommendations

## 10.1 Mono-Modal Brain Registration

Recommended primary metrics:
- Dice
- HD95
- Jacobian regularity
- runtime

Recommended secondary metrics:
- NCC

---

## 10.2 Multimodal Registration

Recommended primary metrics:
- TRE if landmarks exist
- Dice / HD95 if transferred labels exist
- Jacobian regularity
- runtime

Recommended secondary metrics:
- Mutual Information

---

## 10.3 Atlas Registration

Recommended primary metrics:
- region-wise Dice
- boundary quality / HD95
- annotation transfer quality
- anatomical plausibility review

Recommended secondary metrics:
- TRE for selected landmarks

---

## 10.4 MALDI Bridge Tasks

Recommended primary metrics:
- region consistency
- landmark or boundary alignment when available
- robustness to tissue damage and missing regions
- qualitative anatomical plausibility

Recommended secondary metrics:
- MI for multimodal comparison
- descriptor-space consistency if used

---

## 10.5 MALDI to Annotation / CCF

Recommended primary metrics:
- annotation transfer accuracy
- region-level consistency
- boundary alignment to atlas structures
- stability across slices / animals / experiments

Recommended secondary metrics:
- deformation regularity
- runtime

---

## 11. Reporting Template

For each benchmark experiment, report:

### A. Experiment metadata
- dataset name
- registration task type
- method name
- preprocessing steps
- train / val / test split
- image resolution / spacing

### B. Quantitative results
- Dice
- HD95
- TRE if available
- NCC or MI if relevant
- Jacobian statistics
- runtime
- memory usage
- failure rate

### C. Qualitative results
- example success cases
- example failure cases
- deformation field visualization
- overlay visualization

### D. Notes
- hyperparameters
- convergence issues
- data cleaning issues

---

## 12. Region-Level Reporting

When labels exist, avoid only reporting a single global average.

Also report:
- best regions
- worst regions
- unstable regions
- structures that consistently fail across methods

This is especially important for later MALDI-to-atlas tasks, because some anatomical regions are much easier to align than others.

---

## 13. Qualitative Review Checklist

Every experiment should include a manual visual review of:
- gross global alignment
- local boundary alignment
- unrealistic tissue distortion
- folding or tearing artifacts
- biologically implausible warps

For MALDI tasks, also inspect:
- whether molecular boundaries align to known anatomical structures
- whether important regions are misplaced systematically
- whether missing tissue causes failure

---

## 14. Minimum Evaluation Set

If a task supports only a limited set of metrics, the minimum recommended reporting is:

- one anatomical accuracy metric
- one deformation regularity metric
- runtime
- qualitative examples

For example:
- Dice + Jacobian + runtime + visualization
- or TRE + Jacobian + runtime + visualization

---

## 15. Recommended Evaluation Priority

For the current project, prioritize metrics in this order:

1. **Dice / region accuracy**
2. **HD95 / boundary accuracy**
3. **TRE if landmarks exist**
4. **Jacobian regularity**
5. **runtime and memory**
6. **NCC / MI as supplementary metrics**

This order keeps the focus on anatomical correctness rather than only optimization objectives.

---

## 16. Practical Recommendation

The evaluation framework should be implemented early and reused across:
- ANTs baselines
- elastix baselines
- VoxelMorph
- TransMorph
- LapIRN
- later MALDI registration experiments

A consistent evaluation system is one of the most important assets in the project.
