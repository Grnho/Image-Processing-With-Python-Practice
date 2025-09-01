#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Created on Sun Aug 31 16:47:31 2025

@author: grnho
"""

from PIL import Image
img1 = Image.open("image/test_image.jpg")
img90 = img1.rotate(90)
img90.save("image/test_image_rotate90.jpg")
img45 = img1.rotate(45,expand=True)
img45.save("image/test_image_rotate45.jpg")

                  