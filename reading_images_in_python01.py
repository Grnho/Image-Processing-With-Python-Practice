#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Created on Sat Aug 30 13:43:39 2025

@author: grnho
"""

from PIL import Image
import numpy as np
import matplotlib.pyplot as plt
from pathlib import Path 


out_dir = Path.cwd()/"image"
#current working directory save path image folder(not saved yet)
out_dir.mkdir(parents = True, exist_ok= True)#真的建立folder
img = np.random.random((500, 500))
plt.imsave(out_dir/"random_500_gray.png", img, cmap = "gray")
print("file saved:", (out_dir/"random_500_gray.png").resolve())

img = Image.open("image/random_500_gray.png")
img.show()
# %%
print(img.format)
# %%
img1 = np.asarray(img)
print(type(img1))
print(img1)