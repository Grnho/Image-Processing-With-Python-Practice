#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Created on Sun Aug 31 16:56:41 2025

@author: grnho
"""

from PIL import Image
img1 = Image.open("image/monkey.jpg")
img_flipLR = img1.transpose(Image.FLIP_LEFT_RIGHT)
img_flipLR.save("image/monkey_flippedLR.jpg")
img_flipTB = img1.transpose(Image.FLIP_TOP_BOTTOM)
img_flipTB.save("image/monkey_flippedTB.jpg")

grey_img = img1.convert("L")
grey_img.save("image/grey_img.jpg")