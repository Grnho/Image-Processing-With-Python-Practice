#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Created on Sat Aug 30 16:20:19 2025

@author: grnho
"""

import cv2
from matplotlib import pyplot as plt
img = cv2.imread("image/random_500_gray.png")
plt.imshow(img)