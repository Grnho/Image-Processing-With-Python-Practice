#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Created on Sat Aug 30 13:44:41 2025

@author: grnho
"""

from skimage import io, img_as_float, img_as_ubyte
from matplotlib import pyplot as plt
image = io.imread("image/random_500_gray.png")#.astype(np.float) makes all number float but not normalized between 0-1
print(type(image))
plt.imshow(image)
print(image)
image_float = img_as_float(image)#normalizes value by dividing 255(max) to 0-1
print(image)
