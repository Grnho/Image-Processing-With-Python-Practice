#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Created on Sat Aug 30 13:44:19 2025

@author: grnho
"""

# %%
from matplotlib import image as mpimg
import matplotlib.pyplot as plt
img = mpimg.imread("image/random_500_gray.png")
print(type(img))
print(img.shape)
plt.imshow(img)
# %%
plt.colorbar()
# %%

