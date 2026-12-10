# CCFv3: the Allen Mouse Brain Common Coordinate Framework in MouseIn

The regions of the Allen Mouse Brain Common Coordinate Framework, version 3 (CCFv3; Wang et al.,
2020), registered to the MouseIn template, in two groupings by the template's authors:

- seg-v1, 71 regions, from "amygdala" to "zona incerta": cortical areas, subcortical nuclei,
  cerebellar and brainstem regions, white matter tracts, the ventricles and the choroid plexus.
  It was named `atlas-CCFv3_desc-DC` until TemplateFlow 2.0.
- seg-v2, 87 regions, each with an abbreviation and a brain part (cerebral cortex, cerebral nuclei,
  interbrain, midbrain, hindbrain, cerebellum, fiber tracts, ventricular systems), from "Prefrontal
  cortex" to "choroid plexus". The authors added it to their OSF project on 2026-05-18, as
  `desc-DChv2`.

The authors do not say what "DC" and "DChv2" stand for. In both groupings, each region covers both
hemispheres.

## Methods

Kim et al. (2022) describe seg-v1 only. They registered the CCFv3 to the template ("The Allen Mouse
Brain Common Coordinate Framework (CCFv3) was registered to the MouseIn space") and show its "Allen
Mouse Brain Atlas parcellations combined into 71 larger regions and transformed to MouseIn space" in
their Figure 1. They do not describe the registration, which version of the CCFv3 annotation they
used, or which of its structures went into each region. The same registration gave the priors of the
template's tissue probability maps. No source describes seg-v2 or how it was made.

seg-v1 labels 134,613 voxels, 295 of them outside the template's brain mask, and leaves 8,198
voxels of the brain mask without a label. seg-v2 labels fewer, 126,146 voxels, 218 of them outside
the brain mask, and leaves 16,588 voxels of the brain mask without a label. Their labelled regions
overlap with a Dice coefficient of 0.96, and 71 of the 87 regions of seg-v2 have at least 90% of
their voxels in a single region of seg-v1. In both, every label has more than 20% of its voxels on
each side of the labels' mean x, so none is split by hemisphere. The ventricular labels of seg-v1
lie mostly in the template's CSF mask (lateral ventricle 93% of its voxels, third ventricle 81%,
fourth ventricle 62%). No source reports an evaluation of the labels.

## Files

- `tpl-MouseIn_atlas-CCFv3_seg-v1_res-1_dseg.nii.gz`: the 71 labels of seg-v1 on the template's
  0.15 mm grid: the authors' `tpl-MouseIn_res-orig_atlas-CCFv3_desc-DC_dseg.nii.gz` (float64 with
  whole numbers), stored as uint8 from 2021 and as int16 since December 2026, with the same labels.
- `tpl-MouseIn_atlas-CCFv3_seg-v1_dseg.tsv`: one row per label, `index` and `name`, from the
  authors' table `tpl-MouseIn_atlas-CCFv3_desc-DC_dseg.tsv` (columns "Label index" and "Label
  name"), which they added to their OSF project on 2026-05-18. TemplateFlow had no table for these
  labels before 2.0. Label 39 is spelled "nucleus of posterior commissure"; the authors write
  "commussure".
- `tpl-MouseIn_atlas-CCFv3_seg-v2_res-3_dseg.nii.gz`: the 87 labels of seg-v2: the authors'
  `tpl-MouseIn_res-orig_atlas-CCFv3_desc-DChv2_dseg.nii.gz` (float64 with whole numbers), stored as
  int16 with the same labels since December 2026 (tpl-MouseIn commit 95013d7,
  `scripts/add_osf_files.py`). It lies on the grid of the template's brain mask (`res-3`), not on
  that of seg-v1: the two 0.15 mm grids are 0.0042 mm apart along x.
- `tpl-MouseIn_atlas-CCFv3_seg-v2_dseg.tsv`: one row per label, from the authors' table
  `tpl-MouseIn_atlas-CCFv3_desc-DChv2_dseg.tsv` (columns "Label index", "Label name", "Label
  abbreviation" and "Brain part"), in the columns `index`, `name`, `abbreviation` and `brain_part`,
  a column that `tpl-MouseIn_atlas-CCFv3_seg-v2_dseg.json` describes. Two corrections were made in
  the same commit: label 74 is spelled "cerebral peduncle" (the authors write "cerebal"), and the
  brain parts "Fiber tracts" and "Ventricular systems" have an initial capital, like the others (the
  authors write them in lower case).
- `tpl-MouseIn_atlas-CCFv3_seg-v1_res-1_dseg.json` and
  `tpl-MouseIn_atlas-CCFv3_seg-v2_res-3_dseg.json`: a description of each grouping.

The `res-2` images of the template are in the CCFv3 space, but no labels are distributed on that
grid.

The authors distribute both groupings with the template in Eilidh MacNicol's OSF project
https://osf.io/szyqe/.

## License

The authors distribute the labels with the template, under CC BY-SA 4.0 (`CC-BY-SA-4.0`, the license
of their OSF project). The labels derive from the CCFv3 annotation, which the Allen Institute
distributes under its terms of use (https://alleninstitute.org/legal/terms-of-use): "You may use,
copy, distribute, publicly perform, publicly display, or create derivative works of the Content
(except our name, trademarks, or logos pursuant to the Trademarks section below) for research or
other noncommercial purposes." and "You may not redistribute the Content or Improvements for
commercial purposes without our written permission." The terms also ask users to follow the Allen
Institute's citation policy.

## References

- Kim E, MacNicol E, Sreedharan J, Cash D (2022). Evaluation of a new, openly accessible in vivo
  MP2RAGE mouse brain template for registration and morphometric analysis. Proc Intl Soc Mag Reson
  Med 30:2012. https://doi.org/10.58530/2022/2012
- Wang Q, Ding SL, Li Y, Royall J, Feng D, Lesnar P, Graddis N, Naeemi M, Facer B, Ho A, Dolbeare T,
  Blanchard B, Dee N, Wakeman W, Hirokawa KE, Szafer A, Sunkin SM, Oh SW, Bernard A, Phillips JW,
  Hawrylycz M, Koch C, Zeng H, Harris JA, Ng L (2020). The Allen Mouse Brain Common Coordinate
  Framework: A 3D Reference Atlas. Cell 181(4):936-953.e20. https://doi.org/10.1016/j.cell.2020.04.007
