"""Copy a tpl-MouseIn tissue probability map with the values of the authors' file.

The authors' OSF project (https://osf.io/szyqe/, folder tpl-MouseIn/) distributes the maps as
tpl-MouseIn_res-orig_desc-{CSF,GM,WM}_probseg.nii.gz (float32, uploaded 2021-11-10); at each
voxel inside the brain the three sum to 1. The copies in TemplateFlow had each been divided by
its own maximum (0.999982, 0.977779 and 0.9489526), so that their sum reached 1.052.

This script reads the authors' values x and stores round(x / slope) as int16 with
scl_slope = max(x) / 32767 and scl_inter 0: the file reads as the authors' values within half a
step. The grid must equal the TemplateFlow file's; its header is kept (qform and sform
parameters included), with sform and qform codes 5 (template).

Usage: python restore_probsegs.py OSF_FILE TEMPLATEFLOW_FILE OUT_FILE
"""

import sys

import nibabel as nb
import numpy as np

src, current, out = sys.argv[1:4]
up, tf = nb.load(src), nb.load(current)
if up.shape != tf.shape or not np.array_equal(up.affine, tf.affine):
    raise SystemExit(f'{src}: not on the grid of {current}')
x = up.get_fdata(dtype=np.float64)
if x.min() < 0:
    raise SystemExit(f'{src}: negative values')
# the header stores the slope as float32: round with that value, so every voxel reads within
# half a step of the authors' value
slope = float(np.float32(x[x > 0].max() / np.iinfo(np.int16).max))
hdr = tf.header.copy()  # grid, qform and sform parameters as they are
hdr.set_data_dtype(np.int16)
hdr['qform_code'] = hdr['sform_code'] = 5
nii = nb.Nifti1Image(np.round(x / slope).astype(np.int16), None, hdr)
nii.header.set_slope_inter(slope, 0.0)
nii.to_filename(out)
