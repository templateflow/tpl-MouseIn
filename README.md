# In Vivo MP2RAGE Templates of the C57Bl6/J Mouse Brain

A multi-contrast in vivo template of the adult C57Bl6/J mouse brain, made from MP2RAGE scans of 53
wild-type mice at 0.15 mm: a T1-weighted image (UNIT1), a T1 map and the two inversion images, with
tissue probability maps, brain and CSF masks, and two groupings of the regions of the Allen Mouse
Brain Common Coordinate Framework (CCFv3), into 71 and 87 labels. Eugene Kim, Eilidh MacNicol,
Jemeen Sreedharan and Diana Cash, of King's College London, describe it in an abstract of the ISMRM
2022 meeting (Kim et al., 2022), its only description. The authors distribute it in Eilidh
MacNicol's OSF project https://osf.io/szyqe/ (doi:10.17605/OSF.IO/SZYQE), where they added a pseudo
T2-weighted image in 2026. It is TemplateFlow's only mouse template. Its `res-2` images are not
another resolution of the template but the T1 map and UNIT1 in the space of the Allen CCFv3.

## Participants

The template was "created from 53 wild-type C57Bl6/J mice (23 females) ranging from 12 to 56 weeks
of age", scanned in vivo with MP2RAGE at 0.15 mm isotropic resolution on a 9.4 T Bruker BioSpec
94/20, with an 86 mm volume resonator and a 2x2 phased array receiver coil (Kim et al., 2022). The
abstract does not give the timing of the MP2RAGE sequence (inversion times, repetition time, flip
angles), the anaesthesia, the imaging site or the ethics approval.

## Methods

"T1w images and T1 relaxation time maps were generated from the MP2RAGE images. Additionally, bias
field correction was applied to the two inversion time images (TI-1 and TI-2). These four sets of
images were used to create the multi-contrast MouseIn template" (Kim et al., 2022). No source
states the registration software, the averaging scheme, the number of iterations or whether the
template is symmetric.

The CCFv3 (Wang et al., 2020) was registered to the template, and its labels were combined into
gray matter, white matter and CSF, the priors of the tissue probability maps: "Individual subject
TPMs were created and averaged to produce the final MouseIn TPMs". The three maps are non-zero
exactly in the brain mask, where they sum to 1. The 71 regions (below) are CCFv3 parcellations
"combined into 71 larger regions and transformed to MouseIn space". No source says how the brain
mask and the CSF mask were drawn; of the thresholds tried, the CSF probability map above 0.9 comes
closest to the CSF mask (Dice 0.89).

Eilidh MacNicol writes that "the values in the T1 maps are quantitative (< 4 seconds) and the values
of the UNIT1 images range between -0.5 and 0.5" (templateflow/templateflow#140). The T1 map has a
median of 1.69 in the brain mask and 3.37 in the CSF mask, and reaches 4.26; every value of the
template's UNIT1 in the brain mask is negative (-0.50 to -0.02).

Only the T1 map and the UNIT1 image "were transformed to the Allen Brain Atlas space (CCFv3)"
(templateflow/templateflow#140), on the 25 µm grid of the CCFv3 and masked to the brain, whose
extent there matches the CCFv3 annotation (Dice 0.94). The UNIT1 in that space runs from 0 to 0.45:
its values match the template's UNIT1 plus 0.5, an inference from the values that no source states.

Kim et al. (2022) registered the T1 maps of a separate cohort, 57 mice of a knock-in model and their
littermates, to a study-specific template, to MouseIn and to the ex vivo DSURQE template. The
median correlation between co-registered images was slightly lower with MouseIn than with DSURQE
but varied less, and the morphometric results with the two in vivo templates were closer to each
other than to those with DSURQE. They conclude that "The in vivo MouseIn template may be a more
suitable alternative to pre-existing ex vivo templates for in vivo mouse neuroimaging studies."

## Atlases

The atlas CCFv3 holds the regions of the Allen CCFv3 (Wang et al., 2020), registered to the
template, in two groupings by the template's authors, each region covering both hemispheres: seg-v1,
71 regions (Kim et al., 2022), named `atlas-CCFv3_desc-DC` until TemplateFlow 2.0, and seg-v2, 87
regions, each with an abbreviation and a brain part, which they added to their OSF project on
2026-05-18 as `desc-DChv2`. The authors do not say what "DC" and "DChv2" stand for, nor how they
made seg-v2. [docs/atlases/CCFv3.md](docs/atlases/CCFv3.md) describes the two groupings, their files
and terms.

## Files

Except two images and the two region tables, which come from the authors' files of 2026 (below), the
files are those the authors uploaded to their OSF project on 2021-11-10. TemplateFlow first added
them on 2021-12-15 (templateflow/templateflow#110), with every image except the masks, the labels
and the probability maps cut to int16: the T1 maps held only the whole numbers 0 to 4, and the UNIT1
images only 0. After Eilidh MacNicol reported it (templateflow/templateflow#140), Oscar Esteban
replaced the damaged images on 2022-04-14 with the authors' values (tpl-MouseIn commit 59491a0) and
swapped the names `res-1` and `res-2`, so that `res-1` is the template's grid and `res-2` the CCFv3
space. `CHANGES` does not record that replacement. The `res` blocks of `template_description.json`
were not swapped then, and in both the x and y origins had the signs opposite to those of the images
(presumably written in ITK's LPS convention). TemplateFlow 2.0 writes the blocks from the images,
and gives the brain mask its own `res-3`: its x origin is 0.0042 mm off that of the other 0.15 mm
images, and it lacks their small oblique terms, as in the authors' file. The two images that the
authors added in 2026 share that grid (below).

In December 2026 (tpl-MouseIn commit 95013d7; see `CHANGES`), the three tissue probability maps were
written again from the authors' files (`scripts/restore_probsegs.py`), as int16 with `scl_slope` =
max / 32767 and `scl_inter` 0, so they read as the authors' values within 1.5e-05 and sum to 1
within 0.00005. The copies of 2021 and 2022 had each been divided by its own maximum (0.999982,
0.977779 and 0.9489526), so that the three summed to up to 1.052. The 71 regions of seg-v1 are
stored as int16 instead of uint8, unchanged (`scripts/set_storage.py`). Every image now carries
NIfTI sform and qform codes 5 (template) instead of 4 (MNI152) (`scripts/set_xform_codes.py`); the
other images keep their data.

The same commit added the two images that the authors uploaded on 2026-05-18, which lie on the grid
of their brain mask and so share its `res-3` (`scripts/add_osf_files.py`): their pseudo T2-weighted
image (`desc-pseudo_T2w` there, float32, 0 to 56.29), as `res-3_T2w`, int16 with `scl_slope` = max /
32767 (0.0017), so it reads as their values within 0.00086; and the 87 regions of seg-v2, as int16
with the same labels, with their table. No source says how the pseudo T2-weighted image was made; in
it, CSF is brighter than gray matter, and gray matter than white matter (medians 37.5 in the CSF
mask, 26.9 and 19.7 where the gray and white matter probabilities exceed 0.8).

| Files | Content |
|---|---|
| `res-1` `UNIT1`, `T1map` | The T1-weighted image and the T1 map, with the head, at 0.15 mm (108 × 108 × 64 voxels) |
| `inv-1`, `inv-2` `res-1` `MP2RAGE` | The first and second inversion images, bias corrected |
| `res-1` `label-{GM,WM,CSF}_probseg` | Tissue probability maps |
| `res-1` `desc-CSF_mask` | CSF mask |
| `atlas-CCFv3` `seg-v1` `res-1` `dseg` | The 71 regions of seg-v1 (above) |
| `res-3` `desc-brain_mask`, `T2w`; `atlas-CCFv3` `seg-v2` `res-3` `dseg` | On a 0.15 mm grid of their own: the brain mask, the authors' pseudo T2-weighted image (made in a way no source records), and the 87 regions of seg-v2 (above) |
| `res-2` `desc-brain_T1map`, `desc-brain_UNIT1` | T1 map and UNIT1 (apparently plus 0.5, see Methods) in the CCFv3 space, brain only, at 0.025 mm (456 × 528 × 320 voxels) |

## License

The template is distributed under CC BY-SA 4.0 (`CC-BY-SA-4.0`, in `LICENSE`, the license file of
the authors' OSF project, whose license setting points to "the file named license.txt", presumably
this file); the abstract states that "All resources are openly available under a Creative Commons
Attribution-ShareAlike license". The `template_description.json` of the authors and of TemplateFlow
before 2.0 said "CC-by-nc-sa-4.0 International", which the license file and the abstract do not
support. The regions and the priors of the probability maps were made from the Allen CCFv3, and the
`res-2` images are in its space; the Allen Institute distributes the CCFv3 under its terms of use
(see [docs/atlases/CCFv3.md](docs/atlases/CCFv3.md)).

## References

- Kim E, MacNicol E, Sreedharan J, Cash D (2022). Evaluation of a new, openly accessible in vivo
  MP2RAGE mouse brain template for registration and morphometric analysis. Proc Intl Soc Mag Reson
  Med 30:2012. https://doi.org/10.58530/2022/2012
- Wang Q, Ding SL, Li Y, Royall J, Feng D, Lesnar P, Graddis N, Naeemi M, Facer B, Ho A, Dolbeare T,
  Blanchard B, Dee N, Wakeman W, Hirokawa KE, Szafer A, Sunkin SM, Oh SW, Bernard A, Phillips JW,
  Hawrylycz M, Koch C, Zeng H, Harris JA, Ng L (2020). The Allen Mouse Brain Common Coordinate
  Framework: A 3D Reference Atlas. Cell 181(4):936-953.e20. https://doi.org/10.1016/j.cell.2020.04.007
