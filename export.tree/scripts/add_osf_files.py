"""Copy one of the authors' 2026 MouseIn files into TemplateFlow's storage.

On 2026-05-18 the authors added to their OSF project (https://osf.io/szyqe/, folder
tpl-MouseIn/) two images on the grid of the template's brain mask (res-3 in TemplateFlow):

- tpl-MouseIn_res-orig_desc-pseudo_T2w.nii.gz (float32, 0 to 56.29), written as
  tpl-MouseIn_res-3_T2w.nii.gz: int16 holding round(x / slope), with
  scl_slope = max(x) / 32767 and scl_inter 0, so that it reads as the authors' values within
  half a step;
- tpl-MouseIn_res-orig_atlas-CCFv3_desc-DChv2_dseg.nii.gz (float64 holding the whole numbers
  0 to 87), written as tpl-MouseIn_atlas-CCFv3_seg-v2_res-3_dseg.nii.gz: int16 without
  scaling, the same labels.

The output is a discrete segmentation when its name ends in _dseg.nii.gz, an intensity image
otherwise. The header is the authors' (grid, qform and sform parameters), with the data type,
the scaling and the sform and qform codes 5 (template). The script stops unless the grid
equals that of TEMPLATE_GRID_FILE (the template's res-3 brain mask).

Usage: python add_osf_files.py OSF_FILE TEMPLATE_GRID_FILE OUT_FILE
"""

import sys

import nibabel as nb
import numpy as np

src, grid, out = sys.argv[1:4]
up, ref = nb.load(src), nb.load(grid)
if up.shape != ref.shape or not np.array_equal(up.affine, ref.affine):
    raise SystemExit(f'{src}: not on the grid of {grid}')
x = np.asanyarray(up.dataobj).astype(np.float64)
hdr = up.header.copy()
hdr.set_data_dtype(np.int16)
hdr['qform_code'] = hdr['sform_code'] = 5
if out.endswith('_dseg.nii.gz'):
    data = np.rint(x)
    if not np.array_equal(data, x) or data.min() < 0 or data.max() > np.iinfo(np.int16).max:
        raise SystemExit(f'{src}: labels that int16 does not hold')
    nii = nb.Nifti1Image(data.astype(np.int16), None, hdr)
    nii.header.set_slope_inter(1.0, 0.0)
else:
    if x.min() < 0:
        raise SystemExit(f'{src}: negative values')
    # the header stores the slope as float32: round with that value, so every voxel reads
    # within half a step of the authors' value
    slope = float(np.float32(x.max() / np.iinfo(np.int16).max))
    nii = nb.Nifti1Image(np.round(x / slope).astype(np.int16), None, hdr)
    nii.header.set_slope_inter(slope, 0.0)
nii.to_filename(out)
