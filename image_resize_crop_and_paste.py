#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Created on Sun Aug 31 15:06:16 2025

@author: grnho
"""
from PIL import Image
from matplotlib import pyplot as plt
img1 = Image.open("image/test_image.jpg")
print(img1.size)
small_image = img1.resize((200,300))
small_image.save("image/small_test_image.jpg.jpg")

img2 = Image.open("image/monkey.jpg")
print(img2.size)
img2.thumbnail((150,200))
img1_copy = img1.copy()
img1_copy.paste(img2, (50,50))
img1_copy.save("image/img1_copyand pasted.jpg")