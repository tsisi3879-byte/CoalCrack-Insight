#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""
Created on Sat Feb  8 16:21:54 2025

"""
#%%===\u8f7d\u5165\u6a21\u5757
"""\u8f7d\u5165python3.10.5\u6a21\u5757"""
import os
import sys
sys.dont_write_bytecode = True
thisPath = os.path.abspath(__file__) # dirPath = os.path.split(os.path.realpath(__file__))[0]

import cv2
# import math
import copy
import scipy
import skimage
# import sympy
# import random
# import typing
import shapely
# import functools
# import itertools
import collections
import numpy as np
import tkinter as tk
# import pandas as pd
import open3d as o3d
# from pprint import pprint
# import matplotlib as mplt
import matplotlib.pyplot as plt

"""\u8f7d\u5165\u81ea\u5b9a\u4e49\u6a21\u5757"""
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))) # \u6dfb\u52a0\u4e0a\u7ea7\u76ee\u5f55\uff08\u63a8\u8350\uff09
sys.path.append(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))) # \u6dfb\u52a0\u4e0a\u4e0a\u7ea7\u76ee\u5f55
import pyplots as pyplots # self = pyplots.Plotter()

#%%===\u6570\u5b57\u5ca9\u5fc3\u7c7b---\u77ff\u7269/\u88c2\u7f1d\u8bc6\u522b\u3001\u8868\u5f81\u3001\u91cd\u5efa
class DigitalRock(pyplots.Plotter):
    def __init__(self):  
        self.author = "CoalCrack-Insight"                       # \u4f5c\u8005\u540d
    
    #%%===\u57fa\u672c\u5904\u7406
    def get_pixels2di_from_gray_imagei(self, valuei=255,
                                       gray_imagei=np.array([[1,  0, 255, 0],
                                                             [0, 255,  3, 0],
                                                             [0, 255,  0, 0],
                                                             [0,  0,  5, 0]])):
        """\u6839\u636e\u7ed9\u5b9a\u7684\u7070\u5ea6\u56fe\u50cf\u548c\u9608\u503c\uff0c\u83b7\u53d6\u6ee1\u8db3\u6761\u4ef6\u7684\u4e8c\u7ef4\u50cf\u7d20\u70b9\u6570\u7ec4\u3002
        \u53c2\u6570\uff1a
            - valuei: \u9608\u503c\uff0c\u9ed8\u8ba4\u503c\u4e3a255\u3002
            - gray_imagei: \u7070\u5ea6\u56fe\u50cf\uff0c\u9ed8\u8ba4\u503c\u4e3a\u4e00\u4e2a4x4\u7684\u793a\u4f8b\u6570\u7ec4\u3002
        \u8fd4\u56de: 
            \u6ee1\u8db3\u6761\u4ef6\u7684\u4e8c\u7ef4\u50cf\u7d20\u70b9\u6570\u7ec4\u3002
        \u793a\u4f8b\uff1a
            pixels2di = self.get_pixels2di_from_gray_imagei(gray_imagei=np.array([[1,  0, 255, 0],
                                                                                  [0, 255,  3, 0],
                                                                                  [0, 255,  0, 0],
                                                                                  [0,  0,  5, 0]]))
        """
        # \u5c06\u6570\u7ec4\u8f6c\u6362\u4e3a uint8 \u7c7b\u578b\uff0c\u4ece\u6570\u7ec4\u8f6c\u6362\u4e3a\u56fe\u50cf\u77e9\u9635
        gray_imagei = gray_imagei.astype(np.uint8)
        # \u4f7f\u7528 np.where \u51fd\u6570\u627e\u5230\u6240\u6709\u6ee1\u8db3\u6761\u4ef6\u7684\u50cf\u7d20\u70b9\uff0c\u5e76\u4f7f\u7528 .T \u8fdb\u884c\u8f6c\u7f6e
        pixels2di = np.array(np.where(gray_imagei == valuei)).T
        return pixels2di  # \u8fd4\u56de\u6ee1\u8db3\u6761\u4ef6\u7684\u4e8c\u7ef4\u50cf\u7d20\u70b9\u6570\u7ec4
    
    def get_binary_imagei0255_from_pixels2di(self, pixels2di=np.array([[0, 2],[1, 1],[2, 1]])):
        """\u6839\u636e\u7ed9\u5b9a\u7684\u4e8c\u7ef4\u50cf\u7d20\u70b9\u6570\u7ec4\u751f\u6210\u4e00\u4e2a0-255\u4e8c\u503c\u56fe\u50cf\u3002
        \u53c2\u6570\uff1a
            - pixels2di: \u4e8c\u7ef4\u50cf\u7d20\u70b9\u6570\u7ec4\uff0c\u6bcf\u4e2a\u70b9\u8868\u793a\u4e00\u4e2a\u50cf\u7d20\u7684\u5750\u6807\u3002\u9ed8\u8ba4\u503c\u4e3a `np.array([[0, 2],[1, 1],[2, 1]])`\u3002
        \u8fd4\u56de: 
            - \u751f\u6210\u7684\u4e8c\u503c\u56fe\u50cf\uff08NumPy\u6570\u7ec4\uff09\u3002
        \u793a\u4f8b\uff1a
            binary_imagei0255 = self.get_binary_imagei0255_from_pixels2di(pixels2di=np.array([[0, 2],[1, 1],[2, 1]]))
        """
        pixels2di = pixels2di.astype(np.int32)
        # \u4ea4\u6362\u7b2c\u4e00\u5217\u548c\u7b2c\u4e8c\u5217\uff08\u8fd9\u4e00\u884c\u88ab\u6ce8\u91ca\u6389\u4e86\uff0c\u5982\u679c\u9700\u8981\u4ea4\u6362\u5217\uff0c\u53ef\u4ee5\u53d6\u6d88\u6ce8\u91ca\uff09
        # pixels2di = np.flip(pixels2di, axis=1)
        # \u83b7\u53d6\u6570\u7ec4\u7684\u6700\u5c0f\u503c
        min_pixels2di = np.min(pixels2di, axis=0)
        # \u83b7\u53d6\u6570\u7ec4\u7684\u6700\u5927\u503c
        max_pixels2di = np.max(pixels2di, axis=0)
        # \u8ba1\u7b97\u56fe\u50cf\u7684\u5c3a\u5bf8\uff0c\u5728\u6700\u5927\u503c\u7684\u57fa\u7840\u4e0a\u52a02\uff0c\u4ee5\u786e\u4fdd\u6240\u6709\u70b9\u90fd\u80fd\u88ab\u5305\u542b
        image_size = (int(max_pixels2di[0]) + 2, int(max_pixels2di[1]) + 2)
        # \u521b\u5efa\u4e00\u4e2a\u9ed1\u8272\u56fe\u50cf\uff0c\u5c3a\u5bf8\u4e3a image_size\uff0c\u6570\u636e\u7c7b\u578b\u4e3a uint8
        binary_imagei0255 = np.zeros(image_size, dtype=np.uint8)
        # \u904d\u5386 pixels2di \u4e2d\u7684\u6bcf\u4e2a\u70b9
        for pixeli_2d in pixels2di:
            x, y = pixeli_2d[0], pixeli_2d[1]  # \u63d0\u53d6\u70b9\u7684\u5750\u6807
            if 0 <= x <= image_size[0] and 0 <= y <= image_size[1]:  # \u68c0\u67e5\u70b9\u662f\u5426\u5728\u56fe\u50cf\u8303\u56f4\u5185
                binary_imagei0255[x, y] = 255  # \u5c06\u5750\u6807\u70b9\u8bbe\u7f6e\u4e3a\u767d\u8272\uff08255\uff09
        
        return binary_imagei0255  # \u8fd4\u56de\u751f\u6210\u76840-255\u4e8c\u503c\u56fe\u50cf
    
    def plot_binary_imagei_from_pixels2di(self, figi=None, figi_size=(175, 175), location=(2, 2, 1), 
                                           save_name="\u8fde\u901a\u57df\u70b9\u4e91\u4e8c\u503c\u56fe", 
                                           pixels2di=np.array([[0, 2],[1, 1],[2, 1]])):
        """\u6839\u636e\u7ed9\u5b9a\u7684\u4e8c\u7ef4\u50cf\u7d20\u70b9\u6570\u7ec4\u751f\u6210\u4e00\u4e2a\u4e8c\u503c\u56fe\u50cf\uff0c\u5e76\u5728\u6307\u5b9a\u4f4d\u7f6e\u663e\u793a\u56fe\u50cf\u3002
        \u793a\u4f8b\uff1a
            - fig: (Optional) \u73b0\u6709\u7684\u56fe\u5f62\u5bf9\u8c61\uff0c\u5982\u679c\u4e3aNone\uff0c\u5219\u521b\u5efa\u4e00\u4e2a\u65b0\u7684\u56fe\u5f62\u5bf9\u8c61\u3002
            - fig_size: (Optional) \u56fe\u5f62\u7684\u5c3a\u5bf8\uff0c\u683c\u5f0f\u4e3a(\u5bbd, \u9ad8)\u3002
            - location: (Optional) \u5b50\u56fe\u7684\u4f4d\u7f6e\uff0c\u683c\u5f0f\u4e3a(\u884c, \u5217, \u7d22\u5f15)\u3002
            - save_name: (Optional) \u4fdd\u5b58\u56fe\u50cf\u65f6\u4f7f\u7528\u7684\u6587\u4ef6\u540d\u3002
            - pixels2di: \u4e8c\u7ef4\u50cf\u7d20\u70b9\u6570\u7ec4\uff0c\u6bcf\u4e2a\u70b9\u8868\u793a\u4e00\u4e2a\u50cf\u7d20\u7684\u5750\u6807\u3002\u9ed8\u8ba4\u503c\u4e3a `np.array([[0, 2],[1, 1],[2, 1]])`\u3002
        \u8fd4\u56de: 
            \u56fe\u5f62\u5bf9\u8c61\u3002
        \u793a\u4f8b:
            self.plot_binary_imagei_from_pixels2di(figi=None, figi_size=(175, 175), location=(2, 2, 1), 
                                                   save_name="\u8fde\u901a\u57df\u70b9\u4e91\u4e8c\u503c\u56fe", 
                                                   pixels2di=np.array([[0, 2],[1, 1],[2, 1]]))
        """
        pixels2di = pixels2di.astype(np.int32)
        # \u6839\u636e\u7ed9\u5b9a\u7684\u50cf\u7d20\u70b9\u6570\u7ec4\u751f\u6210\u4e00\u4e2a\u4e8c\u503c\u56fe\u50cf\uff0c\u503c\u4e3a0\u6216255
        binary_imagei0255 = self.get_binary_imagei0255_from_pixels2di(pixels2di=pixels2di)
        # \u83b7\u53d6\u6570\u7ec4\u7684\u6700\u5c0f\u503c
        min_pixels2di = np.min(pixels2di, axis=0)
        # \u83b7\u53d6\u6570\u7ec4\u7684\u6700\u5927\u503c
        max_pixels2di = np.max(pixels2di, axis=0)
        # \u8ba1\u7b97\u6bcf\u4e2a\u7ef4\u5ea6\u7684\u8303\u56f4
        dxdy = max_pixels2di - min_pixels2di
        # \u8bbe\u7f6e\u753b\u5e03\u5c3a\u5bf8\u53ca\u7ed8\u56fe\u4f4d\u7f6e
        figi = self.plot_setup_for_figi(figi=figi, figi_size=figi_size)
        axi = figi.add_subplot(*location)  # \u5728\u6307\u5b9a\u4f4d\u7f6e\u6dfb\u52a0\u5b50\u56fe
        # \u8bbe\u7f6ex\u8f74\u548cy\u8f74\u7684\u523b\u5ea6\u5b57\u4f53\u5927\u5c0f\u4e3a8
        axi.tick_params(axis='both', which='major', labelsize=8)
        # \u663e\u793a\u56fe\u50cf
        axi.imshow(binary_imagei0255)
        # \u8bbe\u7f6ex\u8f74\u8303\u56f4\uff0c\u4ece min_pixels2di[1]-2 \u5230 min_pixels2di[1]+max(dxdy)+2
        axi.set_xlim(min_pixels2di[1]-2, min_pixels2di[1]+max(dxdy)+2)
        # \u8bbe\u7f6ey\u8f74\u8303\u56f4\uff0c\u4ece min_pixels2di[0]-2 \u5230 min_pixels2di[0]+max(dxdy)+2
        axi.set_ylim(min_pixels2di[0]-2, min_pixels2di[0]+max(dxdy)+2)
        """\u53cd\u8f6cy\u8f74\u53cd\u5411\uff0c\u4f7f\u56fe\u50cf\u548c\u50cf\u7d20\u70b9y\u8f74\u65b9\u5411\u4e00\u81f4"""
        axi.invert_yaxis()
        # \u8c03\u6574\u5b50\u56fe\u5e03\u5c40\uff0c\u4f7f\u5176\u9002\u5e94\u56fe\u5f62\u533a\u57df
        figi.tight_layout()
        # \u663e\u793a\u65f6\u95f4\u3001\u4fdd\u5b58\u8bbe\u7f6e
        # self.plot_show_save(save_name=save_name, 
        #                     save_dpi=None, show_time=0)
        # figi.axes[0]
        return figi  # \u8fd4\u56de\u56fe\u5f62\u5bf9\u8c61
    
    def plot_colored_pixels2d_list(self, figi=None, figi_size=(175, 175), location=(2, 2, 1), 
                                   save_name="\u4e0d\u540c\u70b9\u7c07\u793a\u610f\u56fe", pixels2d_list=[np.array([[0, 0], [1, 2], [3, 5]]), 
                                                                              np.array([[5, 0], [5, 2], [8, 5]])]):
        """\u5c06\u7ed9\u5b9a\u7684\u4e8c\u7ef4\u50cf\u7d20\u70b9\u5217\u8868\u7ed8\u5236\u4e3a\u56fe\u50cf\uff0c\u6bcf\u4e2a\u50cf\u7d20\u70b9\u5217\u8868\u7528\u4e0d\u540c\u7684\u989c\u8272\u663e\u793a\u3002
        \u53c2\u6570:
            - pixels2d_list: \u4e00\u4e2a\u5305\u542b\u591a\u4e2a\u4e8c\u7ef4\u50cf\u7d20\u70b9\u6570\u7ec4\u7684\u5217\u8868\u3002\u6bcf\u4e2a\u6570\u7ec4\u8868\u793a\u4e00\u4e2a\u8fde\u901a\u57df\u7684\u50cf\u7d20\u70b9\u3002
        \u8fd4\u56de:
            - \u65e0\u8fd4\u56de\u503c\u3002\u8be5\u51fd\u6570\u5c06\u56fe\u50cf\u663e\u793a\u5728\u7a97\u53e3\u4e2d\u3002
        \u793a\u4f8b\uff1a
            figi = self.plot_colored_pixels2d_list(figi=None, figi_size=(175, 175), location=(2, 2, 1), 
                                                   save_name="\u4e0d\u540c\u70b9\u7c07\u793a\u610f\u56fe", 
                                                   pixels2d_list=[np.array([[0, 0], [1, 2], [3, 5]]), 
                                                                  np.array([[5, 0], [5, 2], [8, 5]])])
        """
        # \u786e\u5b9a\u56fe\u50cf\u7684\u5927\u5c0f\uff0c\u57fa\u4e8e\u6240\u6709\u975e\u7a7a\u6570\u7ec4\u4e2d\u7684\u6700\u5927x\u548cy\u503c
        min_x = min(array[:, 0].min() for array in pixels2d_list if array.size > 0) + 1 if any(array.size > 0 for array in pixels2d_list) else 0
        min_y = min(array[:, 1].min() for array in pixels2d_list if array.size > 0) + 1 if any(array.size > 0 for array in pixels2d_list) else 0
        max_x = max(array[:, 0].max() for array in pixels2d_list if array.size > 0) + 1 if any(array.size > 0 for array in pixels2d_list) else 0
        max_y = max(array[:, 1].max() for array in pixels2d_list if array.size > 0) + 1 if any(array.size > 0 for array in pixels2d_list) else 0
        dxdy = (max_x-min_x, max_y-min_y)
        # \u521b\u5efa\u4e00\u4e2a\u767d\u8272\u80cc\u666f\u56fe\u50cf
        image = np.ones((max_x+2, max_y+2, 3), dtype=np.uint8) * 255
        # \u751f\u6210\u6bcf\u4e2a\u6570\u7ec4\u7684\u533a\u5206\u989c\u8272
        if len(pixels2d_list)<=10:
            colors = plt.cm.tab10
        else:
            colors = plt.cm.get_cmap('coolwarm', len(pixels2d_list))
        
        # \u4e3a\u6bcf\u4e2a\u6570\u7ec4\u7ed8\u5236\u50cf\u7d20\u70b9\uff0c\u4f7f\u7528\u4e0d\u540c\u7684\u989c\u8272
        for idx, pixels2di in enumerate(pixels2d_list):
            pixels2di = pixels2di.astype(np.int32)
            if pixels2di.size > 0:  # \u68c0\u67e5\u6570\u7ec4\u662f\u5426\u4e3a\u7a7a
                for point2di in pixels2di:
                    # \u5c06\u989c\u8272\u8f6c\u6362\u4e3auint8\u7c7b\u578b\uff0c\u5e76\u8d4b\u503c\u7ed9\u56fe\u50cf\u7684\u76f8\u5e94\u4f4d\u7f6e
                    image[point2di[0], point2di[1], :] = (np.array(colors(idx)[:3]) * 255).astype(np.uint8)
        
        # \u663e\u793a\u56fe\u50cf
        if max_x > 0 and max_y > 0:  # \u68c0\u67e5\u56fe\u50cf\u5927\u5c0f\u662f\u5426\u4e3a0
            # \u8bbe\u7f6e\u753b\u5e03\u5c3a\u5bf8\u53ca\u7ed8\u56fe\u4f4d\u7f6e
            figi = self.plot_setup_for_figi(figi=figi, figi_size=figi_size)
            axi = figi.add_subplot(*location)  # \u5728\u6307\u5b9a\u4f4d\u7f6e\u6dfb\u52a0\u5b50\u56fe
            axi.imshow(image)
            # \u8bbe\u7f6ex\u8f74\u8303\u56f4\uff0c\u4ece min_pixels2di[1]-2 \u5230 min_pixels2di[1]+max(dxdy)+2
            axi.set_xlim(min_y-2, min_y+max(dxdy)+2)
            # \u8bbe\u7f6ey\u8f74\u8303\u56f4\uff0c\u4ece min_pixels2di[0]-2 \u5230 min_pixels2di[0]+max(dxdy)+2
            axi.set_ylim(min_x-2, min_x+max(dxdy)+2)
            """\u53cd\u8f6cy\u8f74\u53cd\u5411\uff0c\u4f7f\u56fe\u50cf\u548c\u50cf\u7d20\u70b9y\u8f74\u65b9\u5411\u4e00\u81f4"""
            axi.invert_yaxis()
            # \u8c03\u6574\u5b50\u56fe\u5e03\u5c40\uff0c\u4f7f\u5176\u9002\u5e94\u56fe\u5f62\u533a\u57df
            figi.tight_layout()
            return figi  # \u8fd4\u56de\u56fe\u5f62\u5bf9\u8c61
        else:
            print("\u6ca1\u6709\u975e\u7a7a\u6570\u7ec4\uff0c\u65e0\u6cd5\u663e\u793a\u56fe\u50cf\u3002")
            return False
    
    def get_skeleton_for_imagei(self, imagei=r"examples/input.tif", method="1"):
        """\u83b7\u5f97\u88c2\u7f1d\u56fe\u50cf\u7684\u9aa8\u67b6---\u8f93\u5165\u8fd1\u4f3c\u4e8c\u503c\u56fe\uff0c\u9ed1\u4e3a\u88c2\u7f1d\uff0c\u767d\u4e3a\u80cc\u666f
            https://cloud.tencent.com/developer/article/1730814
        \u53c2\u6570\uff1a
            - imagei: \u8f93\u5165\u53ef\u4ee5\u4e3a\u56fe\u50cf\u8def\u5f84\u6216\u56fe\u50cf\u6570\u7ec4
            - method: \u65b9\u6cd5\u9009\u62e9\uff0c"1"\u3001"2"\u3001"3"\u3001""
        \u793a\u4f8b\uff1a
            self.get_skeleton_for_imagei(imagei=r"", method="1") # \u4ea4\u4e92\u8bfb\u5165\u56fe\u50cf
            self.get_skeleton_for_imagei(imagei=r"examples/input.tif", method="1") # \u76f4\u63a5\u5b9a\u4e49\u8def\u5f84
            self.get_skeleton_for_imagei(imagei=imagei, method="1") # \u8f93\u5165\u56fe\u50cf
        """
        if isinstance(imagei, str):
            # \u9009\u62e9\u56fe\u50cf\u6587\u4ef6\u8def\u5f84
            image_path, dirPath = self.choiceFilePath(filePath=imagei)
            # \u8bfb\u53d6\u56fe\u50cf\u5e76\u4e8c\u503c\u5316
            img = cv2.imread(image_path, 0)  # \u8bfb\u53d6\u56fe\u50cf\u4e3a\u7070\u5ea6\u56fe
        else:
            img = imagei
            image_path, dirPath = "", ""
        
        cv2.imshow('ori_image', img)  # \u663e\u793a\u539f\u59cb\u56fe\u50cf
        img_r = cv2.bitwise_not(img)  # \u53d6\u53cd\u56fe\u50cf\uff0c\u4f7f\u80cc\u666f\u4e3a\u9ed1\u8272\uff0c\u7279\u5f81\u4e3a\u767d\u8272
        cv2.imshow('img_r', img_r)  # \u663e\u793a\u53d6\u53cd\u540e\u7684\u56fe\u50cf
        try:
            gray = cv2.cvtColor(img_r, cv2.COLOR_BGR2GRAY)  # \u8f6c\u6362\u56fe\u50cf\u4e3a\u7070\u5ea6\u56fe
        except:
            gray = img_r  # \u5982\u679c\u8f6c\u6362\u5931\u8d25\uff0c\u5219\u76f4\u63a5\u4f7f\u7528\u53d6\u53cd\u540e\u7684\u56fe\u50cf
        
        # \u4f7f\u7528Otsu\u65b9\u6cd5\u8fdb\u884c\u4e8c\u503c\u5316
        ret, binary = cv2.threshold(gray, 0, 255, cv2.THRESH_BINARY | cv2.THRESH_OTSU)
        if method == "1":
            cv2.imshow('binary', binary)  # \u663e\u793a\u4e8c\u503c\u5316\u540e\u7684\u56fe\u50cf
            binary[binary == 255] = 1  # \u5c06\u767d\u8272\u50cf\u7d20\u503c\u8bbe\u7f6e\u4e3a1
            skeleton = skimage.morphology.skeletonize(binary)  # \u83b7\u53d6\u56fe\u50cf\u7684\u9aa8\u67b6
            skeleton = skeleton.astype(np.uint8) * 255  # \u5c06\u9aa8\u67b6\u56fe\u50cf\u8f6c\u6362\u4e3auint8\u7c7b\u578b\uff0c\u5e76\u4e58\u4ee5255
            cv2.imshow("skeleton", cv2.bitwise_not(skeleton))  # \u663e\u793a\u9aa8\u67b6\u56fe\u50cf
            cv2.imwrite(f"{image_path[:-4]}_skeleton_{method}.png", cv2.bitwise_not(skeleton))  # \u4fdd\u5b58\u9aa8\u67b6\u56fe\u50cf
        elif method == "2":
            cv2.imshow('binary', binary)  # \u663e\u793a\u4e8c\u503c\u5316\u540e\u7684\u56fe\u50cf
            binary[binary == 255] = 1  # \u5c06\u767d\u8272\u50cf\u7d20\u503c\u8bbe\u7f6e\u4e3a1
            skel, distance = skimage.morphology.medial_axis(binary, return_distance=True)  # \u83b7\u53d6\u56fe\u50cf\u7684\u4e2d\u8f74\u548c\u8ddd\u79bb
            dist_on_skel = distance * skel  # \u8ba1\u7b97\u4e2d\u8f74\u4e0a\u7684\u8ddd\u79bb
            skel_img = dist_on_skel.astype(np.uint8) * 255  # \u5c06\u4e2d\u8f74\u56fe\u50cf\u8f6c\u6362\u4e3auint8\u7c7b\u578b\uff0c\u5e76\u4e58\u4ee5255
            contours, hierarchy = cv2.findContours(skel_img, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)  # \u67e5\u627e\u8f6e\u5ed3
            XsYs = list()
            for contouri in contours:
                for contourij in contouri:
                    XsYs.append(contourij[0])  # \u83b7\u53d6\u8f6e\u5ed3\u7684\u5750\u6807\u70b9
            
            XsYs = np.array(XsYs)
            self.show_binary_imagei_from_pixels2d(pixels2d=XsYs, show=True)  # \u663e\u793a\u8f6e\u5ed3\u56fe\u50cf
            cv2.drawContours(img_r, contours, -1, (255, 0, 0), 1, 8)  # \u5728\u53d6\u53cd\u540e\u7684\u56fe\u50cf\u4e0a\u7ed8\u5236\u8f6e\u5ed3
            cv2.imshow("skeleton", cv2.bitwise_not(img_r))  # \u663e\u793a\u8f6e\u5ed3\u56fe\u50cf
            cv2.imwrite(f"{image_path[:-4]}_skeleton_{method}.png", cv2.bitwise_not(img_r))  # \u4fdd\u5b58\u8f6e\u5ed3\u56fe\u50cf
        elif method == "3":
            kernel = cv2.getStructuringElement(cv2.MORPH_CROSS, (3, 3))  # \u83b7\u53d6\u5f62\u6001\u5b66\u64cd\u4f5c\u7684\u6838
            finished = False
            size = np.size(binary)  # \u83b7\u53d6\u56fe\u50cf\u7684\u5927\u5c0f
            skeleton = np.zeros(binary.shape, np.uint8)  # \u521b\u5efa\u4e00\u4e2a\u4e0e\u4e8c\u503c\u56fe\u50cf\u76f8\u540c\u5927\u5c0f\u7684\u96f6\u6570\u7ec4
            while not finished:
                eroded = cv2.erode(binary, kernel)  # \u5bf9\u4e8c\u503c\u56fe\u50cf\u8fdb\u884c\u8150\u8680\u64cd\u4f5c
                temp = cv2.dilate(eroded, kernel)  # \u5bf9\u8150\u8680\u540e\u7684\u56fe\u50cf\u8fdb\u884c\u81a8\u80c0\u64cd\u4f5c
                temp = cv2.subtract(binary, temp)  # \u8ba1\u7b97\u81a8\u80c0\u56fe\u50cf\u4e0e\u4e8c\u503c\u56fe\u50cf\u7684\u5dee\u503c
                skeleton = cv2.bitwise_or(skeleton, temp)  # \u5c06\u5dee\u503c\u56fe\u50cf\u4e0e\u9aa8\u67b6\u56fe\u50cf\u8fdb\u884c\u6309\u4f4d\u6216\u64cd\u4f5c
                binary = eroded.copy()  # \u5c06\u8150\u8680\u540e\u7684\u56fe\u50cf\u590d\u5236\u7ed9\u4e8c\u503c\u56fe\u50cf
                zeros = size - cv2.countNonZero(binary)  # \u8ba1\u7b97\u4e8c\u503c\u56fe\u50cf\u4e2d\u96f6\u7684\u6570\u91cf
                if zeros == size:  # \u5982\u679c\u4e8c\u503c\u56fe\u50cf\u4e2d\u5168\u4e3a\u96f6\uff0c\u5219\u505c\u6b62\u5faa\u73af
                    finished = True
            
            contours, hierarchy = cv2.findContours(skeleton, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)  # \u67e5\u627e\u8f6e\u5ed3
            XsYs = list()
            for contouri in contours:
                for contourij in contouri:
                    XsYs.append(contourij[0])  # \u83b7\u53d6\u8f6e\u5ed3\u7684\u5750\u6807\u70b9
            
            XsYs = np.array(XsYs)
            self.show_binary_imagei_from_pixels2d(pixels2d=XsYs, show=True)  # \u663e\u793a\u8f6e\u5ed3\u56fe\u50cf
            cv2.drawContours(img_r, contours, -1, (255, 0, 0), 1, 8)  # \u5728\u53d6\u53cd\u540e\u7684\u56fe\u50cf\u4e0a\u7ed8\u5236\u8f6e\u5ed3
            cv2.imshow("skeleton", cv2.bitwise_not(img_r))  # \u663e\u793a\u8f6e\u5ed3\u56fe\u50cf
            cv2.imwrite(f"{image_path[:-4]}_skeleton_{method}.png", cv2.bitwise_not(img_r))  # \u4fdd\u5b58\u8f6e\u5ed3\u56fe\u50cf
        
        # \u663e\u793a\u548c\u4fdd\u5b58\u56fe\u50cf
        cv2.waitKey(0)
        cv2.destroyAllWindows()
    
    #%%===\u6570\u5b57\u56fe\u50cf\u5904\u7406
    def interactive_image_cutter(self, image_path=r"examples/input.tif"):
        """\u56fe\u50cf\u5207\u5272\u548c\u6574\u4f53\u53d8\u5f62\u3002
        \u53c2\u6570:
            - image_path (str): \u56fe\u50cf\u6587\u4ef6\u8def\u5f84
        \u8fd4\u56de:
            - None
        \u629b\u51fa:
            - FileNotFoundError: \u5982\u679c\u56fe\u50cf\u6587\u4ef6\u4e0d\u5b58\u5728
        \u793a\u4f8b\uff1a
            current_imgi, clicked_points, cropped_imgi = self.interactive_image_cutter(image_path=r"examples/input.tif")
        """
        def perspective_cropped_imgi(ori_imgi, points):
            """\u57fa\u4e8e4\u4e2a\u50cf\u7d20\u5750\u6807\u88c1\u526a\u56fe\u7247\uff0c\u83b7\u5f97\u957f\u65b9\u5f62\u533a\u57df\u56fe\u50cf\u3002
            \u53c2\u6570:
                - ori_imgi (numpy.ndarray): \u8f93\u5165\u7684\u539f\u59cb\u56fe\u50cf
                - points (list or numpy.ndarray): 4\u4e2a\u89d2\u70b9\u5750\u6807\uff0c\u683c\u5f0f\u4e3a[[x1,y1], [x2,y2], [x3,y3], [x4,y4]]
                                                 \u70b9\u7684\u987a\u5e8f\u5e94\u4e3a\uff1a\u5de6\u4e0a\u3001\u53f3\u4e0a\u3001\u53f3\u4e0b\u3001\u5de6\u4e0b
            \u8fd4\u56de:
                - numpy.ndarray: \u88c1\u526a\u5e76\u900f\u89c6\u53d8\u6362\u540e\u7684\u957f\u65b9\u5f62\u56fe\u50cf
            \u629b\u51fa:
                - ValueError: \u5982\u679c\u8f93\u5165\u7684\u70b9\u5750\u6807\u4e0d\u662f4\u4e2a\u70b9
                - TypeError: \u5982\u679c\u8f93\u5165\u56fe\u50cf\u6216\u70b9\u5750\u6807\u7c7b\u578b\u4e0d\u6b63\u786e
            \u793a\u4f8b:
                # \u8bfb\u53d6\u56fe\u50cf
                imgi = cv2.imread(filename='input.jpg')
                # \u5b9a\u4e494\u4e2a\u89d2\u70b9\u5750\u6807
                clicked_points = [[100,100], [300,50], [350,400], [50,350]]
                # \u88c1\u526a\u5e76\u53d8\u6362\u56fe\u50cf
                cropped_imgi = perspective_cropped_imgi(ori_imgi=imgi, points=clicked_points)
            """
            # \u7c7b\u578b\u68c0\u67e5
            if not isinstance(ori_imgi, np.ndarray):
                raise TypeError("\u8f93\u5165\u5fc5\u987b\u662fNumPy\u6570\u7ec4\uff08\u56fe\u50cf\uff09")
            
            # \u786e\u4fddpoints\u662fnumpy\u6570\u7ec4
            points = np.array(points)
            print(points)
            # \u9a8c\u8bc1\u70b9\u7684\u6570\u91cf
            if len(points) != 4:
                raise ValueError("\u5fc5\u987b\u63d0\u4f9b4\u4e2a\u89d2\u70b9\u5750\u6807")
            
            # \u8ba1\u7b97\u76ee\u6807\u56fe\u50cf\u7684\u5bbd\u5ea6\u548c\u9ad8\u5ea6
            # \u4f7f\u7528\u6b27\u6c0f\u8ddd\u79bb\u8ba1\u7b97\u6700\u957f\u548c\u6700\u77ed\u8fb9
            def euclidean_distance(pt1, pt2):
                return np.sqrt(np.sum((pt1 - pt2)**2))
            
            # \u8ba1\u7b97\u56db\u8fb9\u5f62\u7684\u8fb9\u957f
            widths = [euclidean_distance(points[0], points[1]),  # \u4e0a\u8fb9
                      euclidean_distance(points[2], points[3])]   # \u4e0b\u8fb9
            heights = [euclidean_distance(points[0], points[3]),  # \u5de6\u8fb9
                       euclidean_distance(points[1], points[2])]   # \u53f3\u8fb9
            # \u53d6\u6700\u5927\u5bbd\u5ea6\u548c\u9ad8\u5ea6\u4f5c\u4e3a\u76ee\u6807\u56fe\u50cf\u5c3a\u5bf8
            max_width = int(max(widths))
            max_height = int(max(heights))
            # \u5b9a\u4e49\u76ee\u6807\u5750\u6807\uff08\u6807\u51c6\u957f\u65b9\u5f62\uff09
            dst_points = np.array([[0, 0],                      # \u5de6\u4e0a
                                   [max_width - 1, 0],           # \u53f3\u4e0a
                                   [max_width - 1, max_height - 1],  # \u53f3\u4e0b
                                   [0, max_height - 1]           # \u5de6\u4e0b
                                   ], dtype=np.float32)
            # \u8f6c\u6362\u8f93\u5165\u70b9\u4e3afloat32\u7c7b\u578b
            src_points = points.astype(np.float32)
            # \u8ba1\u7b97\u900f\u89c6\u53d8\u6362\u77e9\u9635
            matrix = cv2.getPerspectiveTransform(src_points, dst_points)
            """=====================\u5e94\u7528\u900f\u89c6\u53d8\u6362\u2014\u2014\u6ce8\u610f\u5176\u53c2\u6570====================="""
            cropped_imgi_cv2 = cv2.warpPerspective(ori_imgi, 
                                                   matrix, 
                                                   (max_width, max_height),
                                                   flags=cv2.INTER_NEAREST,  # \u7ebf\u6027\u63d2\u503cINTER_NEAREST\u3001INTER_LINEAR\u3001INTER_CUBIC\u3001INTER_LANCZOS4
                                                   borderMode=cv2.BORDER_CONSTANT,  # \u8fb9\u754c\u586b\u5145\u6a21\u5f0f
                                                   borderValue=(0, 0, 0))  # \u9ed1\u8272\u586b\u5145
            print(f"\u5207\u5272\u53d8\u6362\u540e\u7684\u56fe\u50cf\u5c3a\u5bf8\uff1a{cropped_imgi_cv2.shape}")
            # \u663e\u793a\u7ed3\u679c
            cv2.imshow('cropped_img', cropped_imgi_cv2)
            cv2.waitKey(0)
            cv2.destroyAllWindows()
            return cropped_imgi_cv2
        
        image_path, dirPath = self.choiceFilePath(filePath=image_path)
        # \u8bfb\u53d6\u56fe\u50cf
        original_image = cv2.imread(filename=image_path)
        print(f"\u539f\u59cb\u56fe\u50cf\u5c3a\u5bf8\uff1a{original_image.shape}")
        if original_image is None:
            raise FileNotFoundError(f"\u65e0\u6cd5\u8bfb\u53d6\u56fe\u50cf: {image_path}")
        
        # \u521d\u59cb\u5316\u7f29\u653e\u53c2\u6570
        zoom_factor = 1.0
        current_imgi = original_image.copy()
        # \u7a97\u53e3\u540d\u79f0
        window_name = "Image Viewer"
        # \u9f20\u6807\u4f4d\u7f6e\u548c\u72b6\u6001
        mouse_x, mouse_y = 0, 0
        # \u7528\u4e8e\u5b58\u50a8\u6240\u6709\u70b9\u51fb\u7684\u50cf\u7d20\u5750\u6807
        clicked_points = []
        def zoom_image():
            """\u7f29\u653e\u56fe\u50cf
            """
            nonlocal current_imgi, zoom_factor
            # \u8ba1\u7b97\u7f29\u653e\u540e\u7684\u56fe\u50cf\u5c3a\u5bf8
            width = int(original_image.shape[1] * zoom_factor)
            height = int(original_image.shape[0] * zoom_factor)
            # \u63d2\u503c\u7f29\u653e
            current_imgi = cv2.resize(original_image, 
                                       (width, height), 
                                       interpolation=cv2.INTER_LINEAR) # \u91c7\u7528\u56fe\u50cf\u9510\u5316\u8fd8\u539f\u8272\u5361\u884c\u4e0d\u901a
        
        def show_pixel_info(x, y):
            """\u663e\u793a\u6307\u5b9a\u5750\u6807\u7684\u50cf\u7d20\u4fe1\u606f
            \u53c2\u6570:
                - x, y: \u50cf\u7d20\u5750\u6807
            """
            # \u83b7\u53d6\u539f\u59cb\u56fe\u50cf\u5c3a\u5bf8
            org_height, org_width = original_image.shape[:2]
            # \u8ba1\u7b97\u5bf9\u5e94\u539f\u59cb\u56fe\u50cf\u7684\u5750\u6807
            orig_x = int(x / zoom_factor)
            orig_y = int(y / zoom_factor)
            # \u68c0\u67e5\u5750\u6807\u662f\u5426\u5728\u56fe\u50cf\u8303\u56f4\u5185
            if 0 <= orig_x < org_width and 0 <= orig_y < org_height:
                # \u83b7\u53d6\u50cf\u7d20\u503c
                pixel_value = original_image[orig_y, orig_x]
                # \u6253\u5370\u50cf\u7d20\u4fe1\u606f
                print(f"\u50cf\u7d20\u5750\u6807: ({orig_x}, {orig_y})")
                print(f"\u50cf\u7d20\u503c (BGR): {pixel_value}")
                # \u5982\u679c\u662f\u5f69\u8272\u56fe\u50cf\uff0c\u989d\u5916\u6253\u5370RGB\u503c
                if len(pixel_value) == 3:
                    print(f"\u50cf\u7d20\u503c (RGB): {pixel_value[::-1]}")
                
                # \u8bb0\u5f55\u70b9\u51fb\u7684\u50cf\u7d20\u5750\u6807
                clicked_points.append((orig_x, orig_y))
        
        def mouse_callback(event, x, y, flags, param):
            """\u9f20\u6807\u4e8b\u4ef6\u56de\u8c03\u51fd\u6570
            \u53c2\u6570:
                - event: OpenCV\u9f20\u6807\u4e8b\u4ef6\u7c7b\u578b
                - x, y: \u9f20\u6807\u5750\u6807
                - flags: \u9f20\u6807\u4e8b\u4ef6\u6807\u5fd7
                - param: \u989d\u5916\u53c2\u6570
            """
            nonlocal mouse_x, mouse_y, zoom_factor
            mouse_x, mouse_y = x, y
            # \u9f20\u6807\u6eda\u8f6e\u7f29\u653e
            if event == cv2.EVENT_MOUSEWHEEL:
                if flags > 0:  # \u5411\u4e0a\u6eda\u52a8
                    zoom_factor *= 1.1
                else:  # \u5411\u4e0b\u6eda\u52a8
                    zoom_factor /= 1.1
              
                # \u9650\u5236\u7f29\u653e\u8303\u56f4
                zoom_factor = max(0.1, min(zoom_factor, 5.0))
                # \u7f29\u653e\u56fe\u50cf
                zoom_image()
          
            # \u9f20\u6807\u70b9\u51fb\u663e\u793a\u50cf\u7d20\u4fe1\u606f
            if event == cv2.EVENT_LBUTTONDOWN:
                show_pixel_info(x, y)
        
        # \u521b\u5efa\u7a97\u53e3
        cv2.namedWindow(window_name, cv2.WINDOW_NORMAL)
        # \u8bbe\u7f6e\u9f20\u6807\u56de\u8c03
        cv2.setMouseCallback(window_name, mouse_callback)
        while True:
            # \u663e\u793a\u5f53\u524d\u7f29\u653e\u7684\u56fe\u50cf
            cv2.imshow(window_name, current_imgi)
            # \u7b49\u5f85\u6309\u952e
            key = cv2.waitKey(1) & 0xFF
            # \u6309 'q' \u6216 'Esc' \u9000\u51fa
            if key == ord('q') or key == 27:
                break
      
        # \u5173\u95ed\u6240\u6709\u7a97\u53e3
        cv2.destroyAllWindows()
        cropped_imgi = perspective_cropped_imgi(ori_imgi=current_imgi, points=clicked_points)
        # \u4fdd\u5b58\u7ed3\u679c\u56fe\u50cf
        cv2.imwrite(f'{image_path[:-4]}_corpped.png', cropped_imgi)
        return current_imgi, clicked_points, cropped_imgi # # \u5b9a\u4e494\u4e2a\u89d2\u70b9\u5750\u6807\uff08\u5de6\u4e0a\u3001\u53f3\u4e0a\u3001\u53f3\u4e0b\u3001\u5de6\u4e0b\uff09
    
    def interactive_image_viewer(self, image_path=r'examples/input.tif',
                                 is_grayscale=False):
        """\u4ea4\u4e92\u5f0f\u56fe\u50cf\u67e5\u770b\u5668\uff0c\u652f\u6301\u56fe\u50cf\u653e\u7f29\u3001\u62d6\u62fd\u548c\u50cf\u7d20\u503c\u67e5\u770b
        \u53c2\u6570\uff1a
            - image_path (str): \u56fe\u50cf\u6587\u4ef6\u8def\u5f84
            - is_grayscale (bool, \u53ef\u9009): \u662f\u5426\u4ee5\u7070\u5ea6\u6a21\u5f0f\u8bfb\u53d6\u56fe\u50cf\uff0c\u9ed8\u8ba4\u4e3aFalse
        \u8fd4\u56de\uff1a
            - pixel_values (list): \u8bb0\u5f55\u7684\u50cf\u7d20\u4f4d\u7f6e\u548c\u5bf9\u5e94\u7684\u50cf\u7d20\u503c
        \u629b\u51fa\uff1a
            - FileNotFoundError: \u56fe\u50cf\u6587\u4ef6\u4e0d\u5b58\u5728\u65f6
            - ValueError: \u56fe\u50cf\u8bfb\u53d6\u5931\u8d25\u65f6
        \u793a\u4f8b\uff1a
            pixel_values = self.interactive_image_viewer(image_path=r'', 
                                                         is_grayscale=False)
        """
        image_path, dirPath = self.choiceFilePath(filePath=image_path)
        # \u8bfb\u53d6\u56fe\u50cf
        if is_grayscale:
            img = cv2.imread(image_path, cv2.IMREAD_GRAYSCALE)
        else:
            img = cv2.imread(image_path)
        
        if img is None:
            raise ValueError(f"\u65e0\u6cd5\u8bfb\u53d6\u56fe\u50cf: {image_path}")
        
        # \u521d\u59cb\u5316\u53d8\u91cf
        pixel_values = []
        window_name = "Interactive Image Viewer"
        zoom_factor = 1.0
        drag_start = None
        offset_x, offset_y = 0, 0
        def mouse_callback(event, x, y, flags, param):
            nonlocal zoom_factor, drag_start, offset_x, offset_y, img
            # \u9f20\u6807\u6eda\u52a8\u7f29\u653e
            if event == cv2.EVENT_MOUSEWHEEL:
                if flags > 0:
                    zoom_factor *= 1.1
                else:
                    zoom_factor /= 1.1
                zoom_factor = max(0.1, min(zoom_factor, 5.0))
            
            # \u9f20\u6807\u70b9\u51fb\u8bb0\u5f55\u50cf\u7d20\u503c
            if event == cv2.EVENT_LBUTTONDOWN:
                # \u8ba1\u7b97\u5b9e\u9645\u50cf\u7d20\u5750\u6807
                real_x = int((x - offset_x) / zoom_factor)
                real_y = int((y - offset_y) / zoom_factor)
                if 0 <= real_x < img.shape[1] and 0 <= real_y < img.shape[0]:
                    if is_grayscale:
                        pixel_value = img[real_y, real_x]
                        pixel_values.append((real_x, real_y, pixel_value))
                        print(f"\u7070\u5ea6\u50cf\u7d20\u5750\u6807 [{real_x}, {real_y}]: {pixel_value}")
                    else:
                        pixel_value = img[real_y, real_x]
                        pixel_values.append((real_x, real_y, *tuple(pixel_value)))
                        print(f"RGB\u50cf\u7d20\u5750\u6807 [{real_x}, {real_y}]: {tuple(pixel_value)}")
            
            # \u9f20\u6807\u62d6\u62fd
            if event == cv2.EVENT_RBUTTONDOWN:
                drag_start = (x, y)
            
            if event == cv2.EVENT_MOUSEMOVE and flags == cv2.EVENT_FLAG_RBUTTON:
                if drag_start:
                    offset_x += x - drag_start[0]
                    offset_y += y - drag_start[1]
                    drag_start = (x, y)
        
        cv2.namedWindow(window_name)
        cv2.setMouseCallback(window_name, mouse_callback)
        while True:
            # \u7f29\u653e\u548c\u504f\u79fb\u5904\u7406
            zoomed_img = cv2.resize(img, None, fx=zoom_factor, fy=zoom_factor)
            display_img = np.zeros_like(zoomed_img)
            h, w = zoomed_img.shape[:2]
            display_h, display_w = display_img.shape[:2]
            start_x = max(0, -offset_x)
            start_y = max(0, -offset_y)
            end_x = min(w, display_w - offset_x)
            end_y = min(h, display_h - offset_y)
            display_img[max(0, offset_y):max(0, offset_y) + end_y - start_y, 
                        max(0, offset_x):max(0, offset_x) + end_x - start_x] =\
                        zoomed_img[start_y:end_y, start_x:end_x]
            cv2.imshow(window_name, display_img)
            key = cv2.waitKey(1) & 0xFF
            # ESC\u952e\u9000\u51fa
            if key == 27:
                break
        
        cv2.destroyAllWindows()
        pixel_values = np.array(pixel_values)
        return pixel_values
    
    def get_imagei_pixel_level(self, image_path=r"examples/input.tif", bins=20):
        """\u8bfb\u53d6\u5e76\u5904\u7406\u56fe\u50cf\uff0c\u5305\u62ec\u663e\u793aRGB\u548c\u7070\u5ea6\u56fe\u50cf\uff0c\u63d0\u53d6RGB\u548c\u7070\u5ea6\u77e9\u9635\uff0c\u7ed8\u5236\u76f4\u65b9\u56fe\u3002
        \u53c2\u6570:
            - image_path (str): \u56fe\u50cf\u6587\u4ef6\u7684\u8def\u5f84\u3002\u9ed8\u8ba4\u4e3a r"examples/input.tif"\u3002
            - bins (int): \u76f4\u65b9\u56fe\u4e2d\u4f7f\u7528\u7684bin\u6570\u91cf\u3002\u9ed8\u8ba4\u4e3a20\u3002
        \u8fd4\u56de:
            \u65e0\u8fd4\u56de\u503c\uff0c\u4f46\u4f1a\u663e\u793a\u56fe\u50cf\u548c\u7ed8\u5236\u76f4\u65b9\u56fe\u3002
        \u793a\u4f8b\uff1a
            Rs, Gs, Bs, Grays = self.get_imagei_pixel_level(image_path=r"examples/input.tif", bins=20)
        """
        # \u9009\u62e9\u6587\u4ef6\u8def\u5f84
        image_path, dirPath = self.choiceFilePath(filePath=image_path)
        # \u8bfb\u53d6\u56fe\u50cf\uff0c\u4f7f\u7528BGR\u683c\u5f0f
        imagei_BGR = cv2.imread(filename=image_path)
        # \u68c0\u67e5\u56fe\u50cf\u662f\u5426\u6210\u529f\u8bfb\u53d6
        if imagei_BGR is None:
            raise Exception(f"\u56fe\u50cf\u6587\u4ef6\u672a\u627e\u5230\u6216\u65e0\u6cd5\u8bfb\u53d6: {image_path}")
        
        # \u5c06BGR\u56fe\u50cf\u8f6c\u6362\u4e3aRGB\u56fe\u50cf
        imagei_RGB = cv2.cvtColor(imagei_BGR, cv2.COLOR_BGR2RGB)
        # \u5c06BGR\u56fe\u50cf\u8f6c\u6362\u4e3a\u7070\u5ea6\u56fe\u50cf
        imagei_Gray = cv2.cvtColor(imagei_BGR, cv2.COLOR_BGR2GRAY)
        # \u663e\u793a\u7ed3\u679c
        cv2.imshow('imagei_RGB', imagei_RGB)
        cv2.imshow('imagei_Gray', imagei_Gray)
        cv2.waitKey(0)  # \u7b49\u5f85\u7528\u6237\u6309\u952e\uff0c\u6309\u4efb\u610f\u952e\u5173\u95ed\u7a97\u53e3
        cv2.destroyAllWindows()  # \u5173\u95ed\u6240\u6709OpenCV\u7a97\u53e3
        # \u63d0\u53d6\u56fe\u50cf\u7684RGB\u77e9\u9635
        R_matrix, G_matrix, B_matrix = np.array(imagei_RGB[:,:,0]), np.array(imagei_RGB[:,:,1]), np.array(imagei_RGB[:,:,2])
        Rs, Gs, Bs = R_matrix.ravel(), G_matrix.ravel(), B_matrix.ravel()
        # \u7ed8\u5236RGB\u76f4\u65b9\u56fe
        save_name = f"{image_path[:-4]}-RGB\u76f4\u65b9\u56fe"
        figi_hist = self.plot_hist(fig=None, fig_size=(175, 135), location1=(3, 3, 1), location2=(3, 3, 2), 
                                   save_name=save_name, Xs=Rs, 
                                   bins=bins, xlabel="R level", cmap="Reds_r")  # \u7ed8\u5236R\u901a\u9053\u76f4\u65b9\u56fe
        figi_hist = self.plot_hist(fig=figi_hist, fig_size=(175, 135), location1=(3, 3, 4), location2=(3, 3, 5), 
                                   save_name=save_name, Xs=Gs, 
                                   bins=bins, xlabel="G level", cmap="Greens_r")  # \u7ed8\u5236G\u901a\u9053\u76f4\u65b9\u56fe
        figi_hist = self.plot_hist(fig=figi_hist, fig_size=(175, 135), location1=(3, 3, 7), location2=(3, 3, 8), 
                                   save_name=save_name, Xs=Bs, 
                                   bins=bins, xlabel="B level", cmap="Blues_r")  # \u7ed8\u5236B\u901a\u9053\u76f4\u65b9\u56fe
        # \u63d0\u53d6\u56fe\u50cf\u7684\u7070\u5ea6\u77e9\u9635
        Gray_matrix = np.array(imagei_Gray)
        Grays = Gray_matrix.ravel()
        # \u7ed8\u5236\u7070\u5ea6\u76f4\u65b9\u56fe
        save_name = f"{image_path[:-4]}-Gray\u76f4\u65b9\u56fe"
        figi_hist = self.plot_hist(fig=None, fig_size=(175, 135), location1=(3, 3, 1), location2=(3, 3, 2), 
                                   save_name=save_name, Xs=Grays, 
                                   bins=bins, xlabel="Gray level", cmap="gray")  # \u7ed8\u5236\u7070\u5ea6\u76f4\u65b9\u56fe
        return Rs, Gs, Bs, Grays
    
    def get_binary_imagei_by_connectivity(self, imagei=r"examples/input.tif",
                                          lower_limit=10, bitwise=True, show=True):
        """\u83b7\u53d6\u4e8c\u503c\u56fe\u50cf\u7684\u8fde\u901a\u57df\u5e76\u7528\u4e0d\u540c\u989c\u8272\u6807\u8bb0\u663e\u793a
            https://blog.csdn.net/wsp_1138886114/article/details/111355021
            https://blog.csdn.net/FL1768317420/article/details/137209585
        \u53c2\u6570:
            - imagei: \u8f93\u5165\u53ef\u4ee5\u4e3a\u56fe\u50cf\u8def\u5f84\u6216\u56fe\u50cf\u6570\u7ec4
        \u8fd4\u56de:
            labels: \u6807\u8bb0\u540e\u7684\u56fe\u50cf,\u6bcf\u4e2a\u8fde\u901a\u57df\u5177\u6709\u4e0d\u540c\u7684label\u503c
            stats: \u6bcf\u4e2a\u8fde\u901a\u57df\u7684\u7edf\u8ba1\u4fe1\u606f(\u5916\u63a5\u77e9\u5f62\u5de6\u4e0a\u89d2\u5750\u6807x,y,\u5bbd\u5ea6,\u9ad8\u5ea6,\u9762\u79ef)
            colored_img: \u7528\u4e0d\u540c\u989c\u8272\u6807\u8bb0\u7684\u8fde\u901a\u57df\u56fe\u50cf
        \u629b\u51fa:
            TypeError: \u8f93\u5165\u56fe\u50cf\u4e0d\u662fnumpy\u6570\u7ec4\u7c7b\u578b
            ValueError: \u8f93\u5165\u56fe\u50cf\u4e0d\u662f\u4e8c\u503c\u56fe\u50cf
        \u793a\u4f8b:
            labels, stats, centroids, colored_img, imagei_pixels_XsYs_dict = self.get_binary_imagei_by_connectivity(imagei=r"")
            labels, stats, centroids, colored_img, imagei_pixels_XsYs_dict = self.get_binary_imagei_by_connectivity(imagei=r"examples/input.tif")
        """
        if isinstance(imagei, str):
            # \u9009\u62e9\u56fe\u50cf\u6587\u4ef6\u8def\u5f84
            image_path, dirPath = self.choiceFilePath(filePath=imagei)
            self.modify_dirPath(dirPath=dirPath) # \u65b0\u5efa\u5b50\u6587\u4ef6\u5939
            dir_path = os.path.dirname(image_path)
            base_name = os.path.basename(image_path)
            # \u8bfb\u53d6\u56fe\u50cf\u5e76\u4e8c\u503c\u5316
            img = cv2.imread(image_path, 0)  # \u8bfb\u53d6\u56fe\u50cf\u4e3a\u7070\u5ea6\u56fe
        else:
            img = imagei
            image_path, dirPath, base_name = "", "", "connected.png"
        
        try:
            ret, binary_img = cv2.threshold(img, 0,255, cv2.THRESH_BINARY+cv2.THRESH_OTSU)  # \u5927\u6d25\u7b97\u6cd5\uff08Otsu's Method\uff09\uff0c\u4e00\u79cd\u5168\u5c40\u81ea\u52a8\u9608\u503c\u9009\u53d6\u65b9\u6cd5\uff0c\u56fe\u50cf\u4e8c\u503c\u5316
        except:
            binary_img = img
        
        if bitwise:
            binary_img = cv2.bitwise_not(binary_img) # \u8bf7\u6ce8\u610f\uff0c\u9700\u8981\u80cc\u666f\u4e3a\u9ed1\u8272\uff0c\u7279\u5f81\u4e3a\u767d\u8272
        
        # \u83b7\u53d6\u8fde\u901a\u57df\uff1a\u8fde\u901a\u533a\u57df\u7684\u6570\u91cf
        # \u4e0e\u8f93\u5165\u56fe\u50cf\u540c\u5c3a\u5bf8\u7684\u77e9\u9635\uff0c\u6bcf\u4e2a\u8fde\u901a\u533a\u57df\u6709\u4e00\u4e2a\u552f\u4e00\u7684\u6807\u8bc6
        # \u6bcf\u4e2a\u8fde\u901a\u533a\u57df\u7684\u5916\u63a5\u77e9\u5f62\u7684\u8d77\u59cb\u5750\u6807(x,y)\u3001\u5bbd\u5ea6\u3001\u9ad8\u5ea6\u548c\u8be5\u533a\u57df\u7684\u50cf\u7d20\u4e2a\u6570
        # \u6bcf\u4e2a\u8fde\u901a\u533a\u57df\u7684\u8d28\u5fc3\u5750\u6807\u3002
        num_labels, labels, stats, centroids = cv2.connectedComponentsWithStats(binary_img, connectivity=8)
        # \u751f\u6210\u968f\u673a\u989c\u8272
        colors = np.random.randint(0, 255, size=(num_labels, 3), dtype=np.uint8)
        # \u80cc\u666f\u9ed1\u8272
        colors[0] = [0, 0, 0]
        # \u521b\u5efa\u5f69\u8272\u6807\u8bb0\u56fe\u50cf
        colored_img = np.zeros((binary_img.shape[0], binary_img.shape[1], 3), dtype=np.uint8)
        # \u4e3a\u6bcf\u4e2a\u8fde\u901a\u57df\u4e0a\u8272\uff0c\u5e76\u63d0\u53d6\u8fde\u901a\u57df\u50cf\u7d20\u70b9\u56e2\u7c07\u5750\u6807
        imagei_pixels_XsYs_dict = dict()
        for i in range(1, num_labels):
            colored_img[labels == i] = colors[i]
            # \u83b7\u53d6\u6807\u8bb0\u4e3ai\u7684\u8fde\u901a\u57df\u5bf9\u5e94\u7684\u50cf\u7d20\u5750\u6807\uff0c\u5b58\u5165pixels_XsYs_dict
            imagei_pixels_XsYs_dicti = np.array(np.where(labels == i)) # \u9700\u8981\u8f6c\u7f6e
            imagei_pixels_XsYs_dict[i] = imagei_pixels_XsYs_dicti.T
        
        # \u67e5\u627e\u7ed3\u679c\u56fe\u50cf\u4e2d\u7684\u9ed1\u8272\u50cf\u7d20\uff08RGB\u5747\u4e3a0\uff09
        black_pixels = np.where((colored_img[:, :, 0] == 0) & 
                                (colored_img[:, :, 1] == 0) & 
                                (colored_img[:, :, 2] == 0))
        # \u5c06\u9ed1\u8272\u50cf\u7d20\u66ff\u6362\u4e3a\u767d\u8272\uff08RGB\u5747\u4e3a255\uff09
        colored_img[black_pixels] = [255, 255, 255]
        # \u67e5\u627e\u50cf\u7d20\u6570\u5927\u4e8e\u4e0b\u9650lower_limit\u7684\u50cf\u7d20\u70b9\u5750\u6807
        pixels2di = np.empty((0,2))
        for keyi, valuei in imagei_pixels_XsYs_dict.items():
            if valuei.shape[0]>lower_limit:
                pixels2di = np.concatenate((pixels2di, valuei), axis=0)
        
        pixels2di = pixels2di.astype(int) # \u8f6c\u6362\u4e3a\u6574\u6570
        # \u5b9a\u4e49\u56fe\u50cf\u7684\u5927\u5c0f\uff08\u4f8b\u5982 100x100\uff09
        width, height = colored_img.shape[0], colored_img.shape[1]
        # \u521b\u5efa\u4e00\u4e2a\u5168\u767d\u7684\u56fe\u50cf
        binary1_img = np.ones((height, width), dtype=np.uint8) * 255
        # \u5c06\u6307\u5b9a\u4f4d\u7f6e\u7684\u50cf\u7d20\u8bbe\u7f6e\u4e3a\u9ed1\u8272\uff080\uff09
        for x, y in pixels2di:
            binary1_img[x, y] = 0  # \u6ce8\u610f\uff1aOpenCV \u4e2d\u56fe\u50cf\u7684\u5750\u6807\u987a\u5e8f\u662f (y, x)
        
        binary1_img = cv2.bitwise_not(binary1_img)
        if show:
            cv2.imshow('ori_image', img)
            cv2.imshow('binary0_image', binary_img)
            cv2.imwrite(f'binary0-{base_name}', binary_img)
            cv2.imshow('colored_image', colored_img)
            cv2.imwrite(f'colored-{base_name}', colored_img)
            cv2.imshow('binary1_image', binary1_img)
            cv2.imwrite(f'binary1-{base_name}', binary1_img)
            cv2.waitKey(0)
            cv2.destroyAllWindows()
        
        return labels, stats, centroids, colored_img, imagei_pixels_XsYs_dict
    
    def interactive_image_editor(self, image_path=r'examples/input.tif',
                                 default_brush_width=1):
        """\u4ea4\u4e92\u5f0f\u56fe\u50cf\u7f16\u8f91\u5668\uff0c\u5141\u8bb8\u7528\u6237\u901a\u8fc7\u9f20\u6807\u548c\u952e\u76d8\u64cd\u4f5c\u4fee\u6539\u56fe\u50cf
        \u529f\u80fd\uff1a
            1. \u9f20\u6807\u505c\u7559\u4f4d\u7f6e\u5904\u6eda\u8f6e\u7f29\u653e\u53ef\u5b9e\u73b0\u5c40\u90e8\u7f29\u653e
            2. \u9f20\u6807\u5de6\u952e\u62d6\u62fd\u586b\u5145\u9ed1\u8272
            3. \u9f20\u6807\u53f3\u952e\u62d6\u62fd\u586b\u5145\u767d\u8272\uff08\u64e6\u9664\uff09
            4. \u6309+/-\u952e\u8c03\u6574\u7b14\u5237\u5bbd\u5ea6\uff0c\u5bbd\u5ea6\u503c\u663e\u793a\u5728\u7a97\u53e3\u6807\u9898\u4e2d
            5. \u6309ESC\u9000\u51fa
            6. Ctrl+Z\u64a4\u9500\u64cd\u4f5c
            7. Ctrl+S\u5f39\u51fa\u4fdd\u5b58\u786e\u8ba4\u7a97\u53e3\u5e76\u8986\u76d6\u539f\u56fe\u50cf
        \u53c2\u6570\uff1a
            - image_path (str): \u56fe\u50cf\u6587\u4ef6\u7684\u8def\u5f84\uff0c\u9ed8\u8ba4\u4e3a'petrel_fracs-0.png'
            - default_brush_width (int): \u9ed8\u8ba4\u7684\u7b14\u5237\u5bbd\u5ea6\uff0c\u9ed8\u8ba4\u4e3a5
        \u8fd4\u56de\uff1a
            - bool: \u5982\u679c\u56fe\u50cf\u88ab\u4fdd\u5b58\u5219\u8fd4\u56deTrue\uff0c\u5426\u5219\u8fd4\u56deFalse
        \u793a\u4f8b\uff1a
            self.interactive_image_editor(image_path=r'examples/input.tif',
                                          default_brush_width=1)
        """
        import copy
        # \u5168\u5c40\u53d8\u91cf
        drawing = False            # \u662f\u5426\u6b63\u5728\u7ed8\u5236
        mode = True                # True: \u586b\u5145\u9ed1\u8272; False: \u586b\u5145\u767d\u8272(\u64e6\u9664)
        brush_width = default_brush_width  # \u7b14\u5237\u5bbd\u5ea6
        scale = 1.0                # \u7f29\u653e\u6bd4\u4f8b
        offset_x, offset_y = 0, 0  # \u5e73\u79fb\u504f\u79fb\u91cf\uff0c\u7528\u4e8e\u5c40\u90e8\u653e\u5927\u540e\u7684\u4f4d\u7f6e\u8c03\u6574
        last_x, last_y = 0, 0      # \u4e0a\u4e00\u4e2a\u9f20\u6807\u4f4d\u7f6e\uff0c\u7528\u4e8e\u7ed8\u5236
        saved = False              # \u8ddf\u8e2a\u56fe\u50cf\u662f\u5426\u5df2\u4fdd\u5b58
        # \u521b\u5efa\u5386\u53f2\u8bb0\u5f55\u5806\u6808\u7528\u4e8e\u64a4\u9500\u64cd\u4f5c
        history_stack = []
        max_history = 10  # \u6700\u5927\u5386\u53f2\u8bb0\u5f55\u6570
        # \u8bfb\u53d6\u539f\u59cb\u56fe\u50cf
        image_path, dirPath = self.choiceFilePath(filePath=image_path)
        original_img = cv2.imread(filename=image_path)
        if original_img is None:
            print(f"Unable to read image: {image_path}")
            return False
        
        # \u521b\u5efa\u5de5\u4f5c\u56fe\u50cf\u526f\u672c
        height, width = original_img.shape[:2]
        canvas = original_img.copy()
        # \u4fdd\u5b58\u521d\u59cb\u72b6\u6001\u5230\u5386\u53f2\u8bb0\u5f55
        history_stack.append(canvas.copy())
        # \u57fa\u672c\u7a97\u53e3\u540d\u79f0\uff08\u4e0d\u542b\u72b6\u6001\u4fe1\u606f\uff09
        base_window_name = "Interactive Image Editor | Left: Black | Right: White | +/-: Width | Ctrl+Z: Undo | Ctrl+S: Save | ESC: Exit"
        # \u66f4\u65b0\u7a97\u53e3\u6807\u9898\u51fd\u6570
        def update_window_title():
            window_title = f"{base_window_name} | Brush: {brush_width} | Scale: {scale:.1f}x"
            cv2.setWindowTitle(window_name, window_title)
        
        # \u521b\u5efa\u7a97\u53e3
        window_name = base_window_name  # \u521d\u59cb\u5316\u7a97\u53e3\u540d\u79f0
        cv2.namedWindow(window_name, cv2.WINDOW_NORMAL)
        cv2.resizeWindow(window_name, width, height)
        update_window_title()  # \u8bbe\u7f6e\u521d\u59cb\u6807\u9898
        # \u4fdd\u5b58\u786e\u8ba4\u5bf9\u8bdd\u6846\u51fd\u6570
        def save_confirmation():
            nonlocal saved
            # \u521b\u5efatkinter\u6839\u7a97\u53e3
            root = tk.Tk()
            root.withdraw()  # \u9690\u85cf\u4e3b\u7a97\u53e3
            # \u663e\u793a\u786e\u8ba4\u5bf9\u8bdd\u6846
            save_confirmed = tk.messagebox.askyesno("Save Image", "Do you want to save changes to the image?")
            root.destroy()
            # \u5982\u679c\u786e\u8ba4\u4fdd\u5b58
            if save_confirmed:
                cv2.imwrite(f"{image_path[:-4]}_edited.png", canvas)
                saved = True
                update_window_title()
                return True
            
            return False
        
        # \u4ece\u5c4f\u5e55\u5750\u6807\u8f6c\u6362\u4e3a\u56fe\u50cf\u5750\u6807
        def screen_to_image(x, y):
            """\u5c06\u5c4f\u5e55\u5750\u6807\u8f6c\u6362\u4e3a\u539f\u59cb\u56fe\u50cf\u5750\u6807"""
            # \u786e\u4fdd\u8fd4\u56de\u6574\u6570\u5750\u6807
            img_x = int(offset_x + x / width * (width / scale))
            img_y = int(offset_y + y / height * (height / scale))
            return img_x, img_y
        
        # \u663e\u793a\u65f6\u4f7f\u7528\u7684\u89c6\u56fe\uff08\u5c40\u90e8\u89c6\u56fe\uff09
        def get_display_image():
            """\u6839\u636e\u7f29\u653e\u6bd4\u4f8b\u548c\u504f\u79fb\u91cf\u83b7\u53d6\u5f53\u524d\u663e\u793a\u56fe\u50cf"""
            h, w = canvas.shape[:2]
            # \u8ba1\u7b97\u53ef\u89c1\u533a\u57df\u7684\u5750\u6807 - \u786e\u4fdd\u90fd\u662f\u6574\u6570
            view_w, view_h = int(w / scale), int(h / scale)
            # \u786e\u4fdd\u504f\u79fb\u91cf\u4e0d\u4f1a\u5bfc\u81f4\u89c6\u56fe\u8d85\u51fa\u56fe\u50cf\u8fb9\u754c
            nonlocal offset_x, offset_y
            offset_x = int(max(0, min(offset_x, w - view_w)))
            offset_y = int(max(0, min(offset_y, h - view_h)))
            # \u88c1\u526a\u53ef\u89c1\u533a\u57df - \u4f7f\u7528\u6574\u6570\u7d22\u5f15
            y_start = offset_y
            y_end = min(offset_y + view_h, h)
            x_start = offset_x
            x_end = min(offset_x + view_w, w)
            # \u786e\u4fdd\u6240\u6709\u5207\u7247\u7d22\u5f15\u90fd\u662f\u6574\u6570
            visible_area = canvas[int(y_start):int(y_end),
                                  int(x_start):int(x_end)]
            # \u8c03\u6574\u5927\u5c0f\u4ee5\u9002\u5e94\u7a97\u53e3
            return cv2.resize(visible_area, (w, h))
        
        # \u64a4\u9500\u64cd\u4f5c
        def undo():
            nonlocal canvas, saved
            if len(history_stack) > 1:
                # \u79fb\u9664\u5f53\u524d\u72b6\u6001
                history_stack.pop()
                # \u6062\u590d\u5230\u524d\u4e00\u4e2a\u72b6\u6001
                canvas = history_stack[-1].copy()
                saved = False
                update_window_title()
        
        # \u6dfb\u52a0\u5230\u5386\u53f2\u8bb0\u5f55
        def add_to_history():
            nonlocal saved
            # \u53ea\u5728\u7ed8\u5236\u7ed3\u675f\u65f6\u6dfb\u52a0\u5230\u5386\u53f2\u8bb0\u5f55
            history_stack.append(canvas.copy())
            # \u4fdd\u6301\u5386\u53f2\u8bb0\u5f55\u5806\u6808\u5728\u6700\u5927\u5927\u5c0f\u4ee5\u5185
            if len(history_stack) > max_history:
                history_stack.pop(0)
            
            saved = False
            update_window_title()
        
        # \u9f20\u6807\u56de\u8c03\u51fd\u6570
        def mouse_callback(event, x, y, flags, param):
            nonlocal drawing, mode, last_x, last_y, scale, offset_x, offset_y, saved
            # \u5904\u7406\u9f20\u6807\u6eda\u8f6e\u4e8b\u4ef6 - \u5c40\u90e8\u7f29\u653e
            if event == cv2.EVENT_MOUSEWHEEL:
                # \u7f29\u653e\u524d\u7684\u56fe\u50cf\u5750\u6807
                prev_img_x, prev_img_y = screen_to_image(x, y)
                # \u8c03\u6574\u7f29\u653e\u7cfb\u6570
                old_scale = scale
                if flags > 0:  # \u5411\u4e0a\u6eda\u52a8\uff0c\u653e\u5927
                    scale = min(50.0, scale * 1.1)
                else:  # \u5411\u4e0b\u6eda\u52a8\uff0c\u7f29\u5c0f
                    scale = max(1.0, scale / 1.1) # \u6700\u5c0f\u7f29\u653e\u9650\u5236\u4e3a1.0\u500d
                
                # \u8c03\u6574\u504f\u79fb\u91cf\u4ee5\u4fdd\u6301\u9f20\u6807\u4f4d\u7f6e\u6307\u5411\u7684\u56fe\u50cf\u70b9\u4e0d\u53d8
                # \u786e\u4fdd\u504f\u79fb\u91cf\u662f\u6574\u6570
                if scale != old_scale:
                    offset_x = int(prev_img_x - (width / scale) * (x / width))
                    offset_y = int(prev_img_y - (height / scale) * (y / height))
                    update_window_title()
            
            # \u5904\u7406\u9f20\u6807\u5de6\u952e\u6309\u4e0b\u4e8b\u4ef6 - \u5f00\u59cb\u7ed8\u5236\u9ed1\u8272
            elif event == cv2.EVENT_LBUTTONDOWN:
                drawing = True
                mode = True
                img_x, img_y = screen_to_image(x, y)
                cv2.circle(canvas, (img_x, img_y), brush_width, (0, 0, 0), -1)
                last_x, last_y = img_x, img_y
                saved = False
                update_window_title()
            
            # \u5904\u7406\u9f20\u6807\u53f3\u952e\u6309\u4e0b\u4e8b\u4ef6 - \u5f00\u59cb\u7ed8\u5236\u767d\u8272\uff08\u64e6\u9664\uff09
            elif event == cv2.EVENT_RBUTTONDOWN:
                drawing = True
                mode = False
                img_x, img_y = screen_to_image(x, y)
                cv2.circle(canvas, (img_x, img_y), brush_width, (255, 255, 255), -1)
                last_x, last_y = img_x, img_y
                saved = False
                update_window_title()
            
            # \u5904\u7406\u9f20\u6807\u79fb\u52a8\u4e8b\u4ef6 - \u7ee7\u7eed\u7ed8\u5236
            elif event == cv2.EVENT_MOUSEMOVE:
                if drawing:
                    img_x, img_y = screen_to_image(x, y)
                    color = (0, 0, 0) if mode else (255, 255, 255)
                    # \u786e\u4fdd\u5750\u6807\u662f\u5728\u56fe\u50cf\u8303\u56f4\u5185\u7684\u6574\u6570
                    h, w = canvas.shape[:2]
                    last_x = max(0, min(w-1, last_x))
                    last_y = max(0, min(h-1, last_y))
                    img_x = max(0, min(w-1, img_x))
                    img_y = max(0, min(h-1, img_y))
                    # \u7ed8\u5236\u7ebf\u6761\u8fde\u63a5\u4e0a\u4e00\u4e2a\u70b9\u548c\u5f53\u524d\u70b9
                    cv2.line(canvas, (last_x, last_y), (img_x, img_y), color, 2 * brush_width)
                    # \u7ed8\u5236\u5706\u5f62\u7aef\u70b9
                    cv2.circle(canvas, (img_x, img_y), brush_width, color, -1)
                    last_x, last_y = img_x, img_y
            
            # \u5904\u7406\u9f20\u6807\u6309\u952e\u677e\u5f00\u4e8b\u4ef6 - \u505c\u6b62\u7ed8\u5236\u5e76\u4fdd\u5b58\u5386\u53f2\u8bb0\u5f55
            elif event == cv2.EVENT_LBUTTONUP or event == cv2.EVENT_RBUTTONUP:
                if drawing:  # \u53ea\u6709\u5728\u5b9e\u9645\u7ed8\u5236\u8fc7\u7a0b\u7ed3\u675f\u65f6\u6dfb\u52a0\u5386\u53f2\u8bb0\u5f55
                    drawing = False
                    add_to_history()
        
        # \u8bbe\u7f6e\u9f20\u6807\u56de\u8c03
        cv2.setMouseCallback(window_name, mouse_callback)
        # \u4e3b\u5faa\u73af
        while True:
            try:
                # \u83b7\u53d6\u5f53\u524d\u663e\u793a\u56fe\u50cf
                display_img = get_display_image()
                # \u663e\u793a\u56fe\u50cf
                cv2.imshow(window_name, display_img)
            except Exception as e:
                print(f"Error displaying image: {e}")
                # \u51fa\u9519\u65f6\u91cd\u7f6e\u7f29\u653e\u548c\u504f\u79fb
                scale = 1.0
                offset_x, offset_y = 0, 0
                update_window_title()
                continue
            
            # \u5904\u7406\u952e\u76d8\u4e8b\u4ef6
            key = cv2.waitKey(1) & 0xFF
            # ESC\u952e - \u9000\u51fa
            if key == 27:
                break
            
            # '+'\u952e - \u589e\u52a0\u7b14\u5237\u5bbd\u5ea6
            elif key == ord('+') or key == ord('='):
                brush_width += 1
                update_window_title()
            
            # '-'\u952e - \u51cf\u5c0f\u7b14\u5237\u5bbd\u5ea6
            elif key == ord('-') or key == ord('_'):
                brush_width = max(1, brush_width - 1) # \u7b14\u5237\u5bbd\u5ea6\u81f3\u5c11\u4e3a1\uff1f
                update_window_title()
            
            # Ctrl+Z - \u64a4\u9500
            elif key == 26:  # Ctrl+Z
                undo()
            
            # Ctrl+S - \u4fdd\u5b58c
            elif key == 19:  # Ctrl+S
                save_confirmation()
        
        # \u5982\u679c\u6709\u672a\u4fdd\u5b58\u7684\u66f4\u6539\u4e14\u672a\u901a\u8fc7Ctrl+S\u4fdd\u5b58\uff0c\u63d0\u793a\u4fdd\u5b58
        if not saved and len(history_stack) > 1:
            save_confirmation()
        
        # \u5173\u95ed\u7a97\u53e3
        cv2.destroyAllWindows()
        return saved
    
    def interactive_image_editor1(self, image_path=r'examples/input.tif',
                             default_brush_width=1):
        """\u4ea4\u4e92\u5f0f\u56fe\u50cf\u7f16\u8f91\u5668\uff0c\u5141\u8bb8\u7528\u6237\u901a\u8fc7\u9f20\u6807\u548c\u952e\u76d8\u64cd\u4f5c\u4fee\u6539\u56fe\u50cf
        \u529f\u80fd\uff1a
            1. \u9f20\u6807\u505c\u7559\u4f4d\u7f6e\u5904\u6eda\u8f6e\u7f29\u653e\u53ef\u5b9e\u73b0\u5c40\u90e8\u7f29\u653e
            2. \u9f20\u6807\u5de6\u952e\u62d6\u62fd\u586b\u5145\u9ed1\u8272
            3. \u9f20\u6807\u53f3\u952e\u62d6\u62fd\u586b\u5145\u767d\u8272\uff08\u64e6\u9664\uff09
            4. \u6309+/-\u952e\u8c03\u6574\u7b14\u5237\u5bbd\u5ea6\uff0c\u5bbd\u5ea6\u503c\u663e\u793a\u5728\u7a97\u53e3\u6807\u9898\u4e2d
            5. \u6309ESC\u9000\u51fa
            6. Ctrl+Z\u64a4\u9500\u64cd\u4f5c
            7. Ctrl+S\u5f39\u51fa\u4fdd\u5b58\u786e\u8ba4\u7a97\u53e3\u5e76\u8986\u76d6\u539f\u56fe\u50cf
            8. \u9f20\u6807\u4f4d\u7f6e\u663e\u793a\u5341\u5b57\u5149\u6807\uff0c\u5c3a\u5bf8\u968f\u5237\u5b50\u5c3a\u5bf8\u548c\u7f29\u653e\u6bd4\u4f8b\u53d8\u5316
        \u53c2\u6570\uff1a
            - image_path (str): \u56fe\u50cf\u6587\u4ef6\u7684\u8def\u5f84\uff0c\u9ed8\u8ba4\u4e3a'petrel_fracs-0.png'
            - default_brush_width (int): \u9ed8\u8ba4\u7684\u7b14\u5237\u5bbd\u5ea6\uff0c\u9ed8\u8ba4\u4e3a5
        \u8fd4\u56de\uff1a
            - bool: \u5982\u679c\u56fe\u50cf\u88ab\u4fdd\u5b58\u5219\u8fd4\u56deTrue\uff0c\u5426\u5219\u8fd4\u56deFalse
        \u629b\u51fa\uff1a
            - \u65e0
        \u793a\u4f8b\uff1a
            self.interactive_image_editor(image_path=r'examples/input.tif',
                                          default_brush_width=1)
        """
        import copy
        # \u5168\u5c40\u53d8\u91cf
        drawing = False            # \u662f\u5426\u6b63\u5728\u7ed8\u5236
        mode = True                # True: \u586b\u5145\u9ed1\u8272; False: \u586b\u5145\u767d\u8272(\u64e6\u9664)
        brush_width = default_brush_width  # \u7b14\u5237\u5bbd\u5ea6
        scale = 1.0                # \u7f29\u653e\u6bd4\u4f8b
        offset_x, offset_y = 0, 0  # \u5e73\u79fb\u504f\u79fb\u91cf\uff0c\u7528\u4e8e\u5c40\u90e8\u653e\u5927\u540e\u7684\u4f4d\u7f6e\u8c03\u6574
        last_x, last_y = 0, 0      # \u4e0a\u4e00\u4e2a\u9f20\u6807\u4f4d\u7f6e\uff0c\u7528\u4e8e\u7ed8\u5236
        saved = False              # \u8ddf\u8e2a\u56fe\u50cf\u662f\u5426\u5df2\u4fdd\u5b58
        current_mouse_x = 0        # \u5f53\u524d\u9f20\u6807\u5c4f\u5e55\u5750\u6807X
        current_mouse_y = 0        # \u5f53\u524d\u9f20\u6807\u5c4f\u5e55\u5750\u6807Y
        
        # \u521b\u5efa\u5386\u53f2\u8bb0\u5f55\u5806\u6808\u7528\u4e8e\u64a4\u9500\u64cd\u4f5c
        history_stack = []
        max_history = 10  # \u6700\u5927\u5386\u53f2\u8bb0\u5f55\u6570
        
        # \u8bfb\u53d6\u539f\u59cb\u56fe\u50cf
        image_path, dirPath = self.choiceFilePath(filePath=image_path)
        original_img = cv2.imread(filename=image_path)
        if original_img is None:
            print(f"Unable to read image: {image_path}")
            return False
        
        # \u521b\u5efa\u5de5\u4f5c\u56fe\u50cf\u526f\u672c
        height, width = original_img.shape[:2]
        canvas = original_img.copy()
        
        # \u4fdd\u5b58\u521d\u59cb\u72b6\u6001\u5230\u5386\u53f2\u8bb0\u5f55
        history_stack.append(canvas.copy())
        
        # \u57fa\u672c\u7a97\u53e3\u540d\u79f0\uff08\u4e0d\u542b\u72b6\u6001\u4fe1\u606f\uff09
        base_window_name = "Interactive Image Editor | Left: Black | Right: White | +/-: Width | Ctrl+Z: Undo | Ctrl+S: Save | ESC: Exit"
        
        # \u66f4\u65b0\u7a97\u53e3\u6807\u9898\u51fd\u6570
        def update_window_title():
            window_title = f"{base_window_name} | Brush: {brush_width} | Scale: {scale:.1f}x"
            cv2.setWindowTitle(window_name, window_title)
        
        # \u521b\u5efa\u7a97\u53e3
        window_name = base_window_name  # \u521d\u59cb\u5316\u7a97\u53e3\u540d\u79f0
        cv2.namedWindow(window_name, cv2.WINDOW_NORMAL)
        cv2.resizeWindow(window_name, width, height)
        update_window_title()  # \u8bbe\u7f6e\u521d\u59cb\u6807\u9898
        
        # \u4fdd\u5b58\u786e\u8ba4\u5bf9\u8bdd\u6846\u51fd\u6570
        def save_confirmation():
            nonlocal saved
            # \u521b\u5efatkinter\u6839\u7a97\u53e3
            root = tk.Tk()
            root.withdraw()  # \u9690\u85cf\u4e3b\u7a97\u53e3
            # \u663e\u793a\u786e\u8ba4\u5bf9\u8bdd\u6846
            save_confirmed = tk.messagebox.askyesno("Save Image", "Do you want to save changes to the image?")
            root.destroy()
            # \u5982\u679c\u786e\u8ba4\u4fdd\u5b58
            if save_confirmed:
                cv2.imwrite(f"{image_path[:-4]}_edited.png", canvas)
                saved = True
                update_window_title()
                return True
            
            return False
        
        # \u4ece\u5c4f\u5e55\u5750\u6807\u8f6c\u6362\u4e3a\u56fe\u50cf\u5750\u6807
        def screen_to_image(x, y):
            """\u5c06\u5c4f\u5e55\u5750\u6807\u8f6c\u6362\u4e3a\u539f\u59cb\u56fe\u50cf\u5750\u6807"""
            # \u786e\u4fdd\u8fd4\u56de\u6574\u6570\u5750\u6807
            img_x = int(offset_x + x / width * (width / scale))
            img_y = int(offset_y + y / height * (height / scale))
            return img_x, img_y
        
        # \u663e\u793a\u65f6\u4f7f\u7528\u7684\u89c6\u56fe\uff08\u5c40\u90e8\u89c6\u56fe\uff09
        def get_display_image():
            """\u6839\u636e\u7f29\u653e\u6bd4\u4f8b\u548c\u504f\u79fb\u91cf\u83b7\u53d6\u5f53\u524d\u663e\u793a\u56fe\u50cf"""
            h, w = canvas.shape[:2]
            # \u8ba1\u7b97\u53ef\u89c1\u533a\u57df\u7684\u5750\u6807 - \u786e\u4fdd\u90fd\u662f\u6574\u6570
            view_w, view_h = int(w / scale), int(h / scale)
            
            # \u786e\u4fdd\u504f\u79fb\u91cf\u4e0d\u4f1a\u5bfc\u81f4\u89c6\u56fe\u8d85\u51fa\u56fe\u50cf\u8fb9\u754c
            nonlocal offset_x, offset_y
            offset_x = int(max(0, min(offset_x, w - view_w)))
            offset_y = int(max(0, min(offset_y, h - view_h)))
            
            # \u88c1\u526a\u53ef\u89c1\u533a\u57df - \u4f7f\u7528\u6574\u6570\u7d22\u5f15
            y_start = offset_y
            y_end = min(offset_y + view_h, h)
            x_start = offset_x
            x_end = min(offset_x + view_w, w)
            
            # \u786e\u4fdd\u6240\u6709\u5207\u7247\u7d22\u5f15\u90fd\u662f\u6574\u6570
            visible_area = canvas[int(y_start):int(y_end),
                                  int(x_start):int(x_end)]
            
            # \u8c03\u6574\u5927\u5c0f\u4ee5\u9002\u5e94\u7a97\u53e3
            display_img = cv2.resize(visible_area, (w, h))
            
            # \u5728\u663e\u793a\u56fe\u50cf\u4e0a\u7ed8\u5236\u9f20\u6807\u5341\u5b57\u5149\u6807\uff08\u5c3a\u5bf8\u968f\u5237\u5b50\u5c3a\u5bf8\u548c\u7f29\u653e\u6bd4\u4f8b\u53d8\u5316\uff09
            # \u8ba1\u7b97\u663e\u793a\u65f6\u7684\u5341\u5b57\u5149\u6807\u5c3a\u5bf8\uff08\u5b9e\u9645\u7b14\u5237\u5c3a\u5bf8 \u00d7 \u7f29\u653e\u6bd4\u4f8b\uff0c\u81f3\u5c11\u4e3a1px\uff09
            display_brush_size = max(1, int(brush_width * scale))
            cursor_color = (0, 255, 0)  # \u7eff\u8272\u5341\u5b57\u5149\u6807
            
            # \u786e\u4fdd\u9f20\u6807\u5750\u6807\u5728\u56fe\u50cf\u8303\u56f4\u5185
            mouse_x = max(0, min(width - 1, current_mouse_x))
            mouse_y = max(0, min(height - 1, current_mouse_y))
            
            # \u7ed8\u5236\u6c34\u5e73\u7ebf
            x_start_pos = max(0, mouse_x - display_brush_size * 2)
            x_end_pos = min(width - 1, mouse_x + display_brush_size * 2)
            cv2.line(display_img, (x_start_pos, mouse_y), (x_end_pos, mouse_y), cursor_color, 1)
            
            # \u7ed8\u5236\u5782\u76f4\u7ebf
            y_start_pos = max(0, mouse_y - display_brush_size * 2)
            y_end_pos = min(height - 1, mouse_y + display_brush_size * 2)
            cv2.line(display_img, (mouse_x, y_start_pos), (mouse_x, y_end_pos), cursor_color, 1)
            
            # \u7ed8\u5236\u4e2d\u5fc3\u5706\u5708\u8868\u793a\u5b9e\u9645\u7b14\u5237\u5c3a\u5bf8\uff08\u5728\u7f29\u653e\u540e\u7684\u663e\u793a\u5c3a\u5bf8\uff09
            cv2.circle(display_img, (mouse_x, mouse_y), display_brush_size, (255, 0, 0), 1)
            
            return display_img
        
        # \u64a4\u9500\u64cd\u4f5c
        def undo():
            nonlocal canvas, saved
            if len(history_stack) > 1:
                # \u79fb\u9664\u5f53\u524d\u72b6\u6001
                history_stack.pop()
                # \u6062\u590d\u5230\u524d\u4e00\u4e2a\u72b6\u6001
                canvas = history_stack[-1].copy()
                saved = False
                update_window_title()
        
        # \u6dfb\u52a0\u5230\u5386\u53f2\u8bb0\u5f55
        def add_to_history():
            nonlocal saved
            # \u53ea\u5728\u7ed8\u5236\u7ed3\u675f\u65f6\u6dfb\u52a0\u5230\u5386\u53f2\u8bb0\u5f55
            history_stack.append(canvas.copy())
            # \u4fdd\u6301\u5386\u53f2\u8bb0\u5f55\u5806\u6808\u5728\u6700\u5927\u5927\u5c0f\u4ee5\u5185
            if len(history_stack) > max_history:
                history_stack.pop(0)
            
            saved = False
            update_window_title()
        
        # \u9f20\u6807\u56de\u8c03\u51fd\u6570
        def mouse_callback(event, x, y, flags, param):
            nonlocal drawing, mode, last_x, last_y, scale, offset_x, offset_y, saved, current_mouse_x, current_mouse_y
            
            # \u66f4\u65b0\u5f53\u524d\u9f20\u6807\u4f4d\u7f6e
            current_mouse_x = x
            current_mouse_y = y
            
            # \u5904\u7406\u9f20\u6807\u6eda\u8f6e\u4e8b\u4ef6 - \u5c40\u90e8\u7f29\u653e
            if event == cv2.EVENT_MOUSEWHEEL:
                # \u7f29\u653e\u524d\u7684\u56fe\u50cf\u5750\u6807
                prev_img_x, prev_img_y = screen_to_image(x, y)
                # \u8c03\u6574\u7f29\u653e\u7cfb\u6570
                old_scale = scale
                if flags > 0:  # \u5411\u4e0a\u6eda\u52a8\uff0c\u653e\u5927
                    scale = min(50.0, scale * 1.1)
                else:  # \u5411\u4e0b\u6eda\u52a8\uff0c\u7f29\u5c0f
                    scale = max(1.0, scale / 1.1) # \u6700\u5c0f\u7f29\u653e\u9650\u5236\u4e3a1.0\u500d
                
                # \u8c03\u6574\u504f\u79fb\u91cf\u4ee5\u4fdd\u6301\u9f20\u6807\u4f4d\u7f6e\u6307\u5411\u7684\u56fe\u50cf\u70b9\u4e0d\u53d8
                # \u786e\u4fdd\u504f\u79fb\u91cf\u662f\u6574\u6570
                if scale != old_scale:
                    offset_x = int(prev_img_x - (width / scale) * (x / width))
                    offset_y = int(prev_img_y - (height / scale) * (y / height))
                    update_window_title()
            
            # \u5904\u7406\u9f20\u6807\u5de6\u952e\u6309\u4e0b\u4e8b\u4ef6 - \u5f00\u59cb\u7ed8\u5236\u9ed1\u8272
            elif event == cv2.EVENT_LBUTTONDOWN:
                drawing = True
                mode = True
                img_x, img_y = screen_to_image(x, y)
                cv2.circle(canvas, (img_x, img_y), brush_width, (0, 0, 0), -1)
                last_x, last_y = img_x, img_y
                saved = False
                update_window_title()
            
            # \u5904\u7406\u9f20\u6807\u53f3\u952e\u6309\u4e0b\u4e8b\u4ef6 - \u5f00\u59cb\u7ed8\u5236\u767d\u8272\uff08\u64e6\u9664\uff09
            elif event == cv2.EVENT_RBUTTONDOWN:
                drawing = True
                mode = False
                img_x, img_y = screen_to_image(x, y)
                cv2.circle(canvas, (img_x, img_y), brush_width, (255, 255, 255), -1)
                last_x, last_y = img_x, img_y
                saved = False
                update_window_title()
            
            # \u5904\u7406\u9f20\u6807\u79fb\u52a8\u4e8b\u4ef6 - \u7ee7\u7eed\u7ed8\u5236
            elif event == cv2.EVENT_MOUSEMOVE:
                if drawing:
                    img_x, img_y = screen_to_image(x, y)
                    color = (0, 0, 0) if mode else (255, 255, 255)
                    # \u786e\u4fdd\u5750\u6807\u662f\u5728\u56fe\u50cf\u8303\u56f4\u5185\u7684\u6574\u6570
                    h, w = canvas.shape[:2]
                    last_x = max(0, min(w-1, last_x))
                    last_y = max(0, min(h-1, last_y))
                    img_x = max(0, min(w-1, img_x))
                    img_y = max(0, min(h-1, img_y))
                    # \u7ed8\u5236\u7ebf\u6761\u8fde\u63a5\u4e0a\u4e00\u4e2a\u70b9\u548c\u5f53\u524d\u70b9
                    cv2.line(canvas, (last_x, last_y), (img_x, img_y), color, 2 * brush_width)
                    # \u7ed8\u5236\u5706\u5f62\u7aef\u70b9
                    cv2.circle(canvas, (img_x, img_y), brush_width, color, -1)
                    last_x, last_y = img_x, img_y
            
            # \u5904\u7406\u9f20\u6807\u6309\u952e\u677e\u5f00\u4e8b\u4ef6 - \u505c\u6b62\u7ed8\u5236\u5e76\u4fdd\u5b58\u5386\u53f2\u8bb0\u5f55
            elif event == cv2.EVENT_LBUTTONUP or event == cv2.EVENT_RBUTTONUP:
                if drawing:  # \u53ea\u6709\u5728\u5b9e\u9645\u7ed8\u5236\u8fc7\u7a0b\u7ed3\u675f\u65f6\u6dfb\u52a0\u5386\u53f2\u8bb0\u5f55
                    drawing = False
                    add_to_history()
        
        # \u8bbe\u7f6e\u9f20\u6807\u56de\u8c03
        cv2.setMouseCallback(window_name, mouse_callback)
        
        # \u4e3b\u5faa\u73af
        while True:
            try:
                # \u83b7\u53d6\u5f53\u524d\u663e\u793a\u56fe\u50cf\uff08\u5305\u542b\u5341\u5b57\u5149\u6807\uff09
                display_img = get_display_image()
                # \u663e\u793a\u56fe\u50cf
                cv2.imshow(window_name, display_img)
            except Exception as e:
                print(f"Error displaying image: {e}")
                # \u51fa\u9519\u65f6\u91cd\u7f6e\u7f29\u653e\u548c\u504f\u79fb
                scale = 1.0
                offset_x, offset_y = 0, 0
                update_window_title()
                continue
            
            # \u5904\u7406\u952e\u76d8\u4e8b\u4ef6
            key = cv2.waitKey(1) & 0xFF
            # ESC\u952e - \u9000\u51fa
            if key == 27:
                break
            
            # '+'\u952e - \u589e\u52a0\u7b14\u5237\u5bbd\u5ea6
            elif key == ord('+') or key == ord('='):
                brush_width += 1
                update_window_title()
            
            # '-'\u952e - \u51cf\u5c0f\u7b14\u5237\u5bbd\u5ea6
            elif key == ord('-') or key == ord('_'):
                brush_width = max(1, brush_width - 1) # \u7b14\u5237\u5bbd\u5ea6\u81f3\u5c11\u4e3a1
                update_window_title()
            
            # Ctrl+Z - \u64a4\u9500
            elif key == 26:  # Ctrl+Z
                undo()
            
            # Ctrl+S - \u4fdd\u5b58
            elif key == 19:  # Ctrl+S
                save_confirmation()
        
        # \u5982\u679c\u6709\u672a\u4fdd\u5b58\u7684\u66f4\u6539\u4e14\u672a\u901a\u8fc7Ctrl+S\u4fdd\u5b58\uff0c\u63d0\u793a\u4fdd\u5b58
        if not saved and len(history_stack) > 1:
            save_confirmation()
        
        # \u5173\u95ed\u7a97\u53e3
        cv2.destroyAllWindows()
        return saved

    #%%===\u56fe\u50cf\u8fde\u901a\u57df\u4fe1\u606f\u63d0\u53d6---\u5b54\u9699\u548c\u77ff\u7269\u5904\u7406\u4e3a\u4e3b\uff0c\u88c2\u9699\u4e5f\u9700\u8981
    def plot_all_rgbs_bar(self, color_rgbs=np.array([[255,170,0],[133,243,255]]), color_counts=[]):
        """\u7ed8\u5236\u552f\u4e00RGB\u989c\u8272\u7684\u56fe\u4f8b\uff0c\u5e76\u663e\u793a\u6bcf\u4e2a\u989c\u8272\u7684\u51fa\u73b0\u6bd4\u4f8b\u3002
        \u53c2\u6570:
            - color_rgbs (numpy.ndarray): \u552f\u4e00\u7684RGB\u989c\u8272\u6570\u7ec4\uff0c\u5f62\u72b6\u4e3a (n, 3)
            - color_counts (numpy.ndarray): \u6bcf\u4e2a\u552f\u4e00RGB\u989c\u8272\u7684\u51fa\u73b0\u6b21\u6570\u6570\u7ec4\uff0c\u957f\u5ea6\u4e3a n
        \u8fd4\u56de:
            - None
        \u629b\u51fa:
            - ValueError: \u5982\u679c\u8f93\u5165\u7684 color_rgbs \u6216 color_counts \u4e3a\u7a7a
        \u793a\u4f8b\uff1a
            self.plot_all_rgbs_bar(color_rgbs=np.array([[255,170,0],[133,243,255]]), color_counts=[])
        """
        if len(color_counts)==0:
            color_counts=np.ones(color_rgbs.shape[0])
        else:
            color_counts==color_counts
        
        # \u68c0\u67e5\u8f93\u5165\u662f\u5426\u4e3a\u7a7a
        if color_rgbs.size == 0 or color_counts.size == 0:
            raise ValueError("\u8f93\u5165\u7684 color_rgbs \u6216 color_counts \u4e3a\u7a7a")
        
        # \u5c06RGB\u503c\u4ece0-255\u8f6c\u6362\u4e3a0-1\u8303\u56f4\uff08Matplotlib\u9700\u89810-1\u8303\u56f4\u7684\u6d6e\u70b9\u6570\uff09
        color_rgbs = color_rgbs / 255.0
        # \u521b\u5efa\u4e00\u4e2a\u7b80\u5355\u7684\u56fe\u4f8b
        fig, ax = plt.subplots()
        # \u9690\u85cf\u5750\u6807\u8f74
        ax.axis('off')
        # \u521b\u5efa\u56fe\u4f8b\u7684\u53e5\u67c4\u548c\u6807\u7b7e
        handles, labels = [], []
        # \u904d\u5386\u6bcf\u4e2a\u989c\u8272\u5e76\u521b\u5efa\u4e00\u4e2a\u77e9\u5f62\u4f5c\u4e3a\u56fe\u4f8b\u7684\u53e5\u67c4
        for i in range(len(color_rgbs)):
            color_rgbi = color_rgbs[i]  # \u5f53\u524d\u989c\u8272\u7684RGB\u503c
            color_ratioi = color_counts[i] / sum(color_counts)  # \u5f53\u524d\u989c\u8272\u7684\u51fa\u73b0\u6bd4\u4f8b
            # \u521b\u5efa\u4e00\u4e2a\u77e9\u5f62\uff0c\u989c\u8272\u4e3a\u5f53\u524d\u7684RGB\u503c
            rect = plt.Rectangle((0, 0), 1, 1, fc=color_rgbi, edgecolor='none')
            handles.append(rect)
            # \u521b\u5efa\u6807\u7b7e\uff0c\u683c\u5f0f\u4e3a "RGB:(R, G, B)-\u6bd4\u4f8b"
            labels.append(f"RGB:{color_rgbi * 255}-\u6bd4\u4f8b:{color_ratioi:.2%}")
        
        # \u6dfb\u52a0\u56fe\u4f8b
        ax.legend(handles, labels, loc='center', frameon=False)
        # \u8c03\u6574\u56fe\u50cf\u5927\u5c0f\u5e76\u663e\u793a
        plt.gcf().set_size_inches(8, 2)  # \u8bbe\u7f6e\u56fe\u50cf\u5927\u5c0f\u4e3a8x2\u82f1\u5bf8
        plt.show()
        plt.savefig(f"step1-allRgbs-bar.png", dpi=300, bbox_inches='tight')
    
    def get_limited_rgbs_imagei(self, image_path=r'examples/input.tif',
                                fxy = [1,1], K=40, show=False):
        """\u8f7d\u5165\u56fe\u7247\uff0c\u5229\u7528\u805a\u7c7b\u5206\u5272\u540e\u83b7\u5f97\u989c\u8272\u5206\u7ec4\u548c\u50cf\u7d20\u5750\u6807\u503c\u3002
        \u53c2\u6570\uff1a
            - picPath: \u56fe\u7247\u8def\u5f84\uff0c\u9ed8\u8ba4\u4e3a cv2_test.png
            - fxy: \u56fe\u7247\u7f29\u653e\u6bd4\u4f8b\uff0c\u9ed8\u8ba4\u4e3a [1, 1]\uff0c\u8868\u793a\u4e0d\u7f29\u653e
            - K: k-means \u805a\u7c7b\u7684\u7c7b\u522b\u6570\uff0c\u9ed8\u8ba4\u4e3a 40
            - show: \u662f\u5426\u663e\u793a\u5904\u7406\u524d\u540e\u7684\u56fe\u7247\uff0c\u9ed8\u8ba4\u4e3a False
        \u8fd4\u56de:
            - ori_imgi: \u539f\u59cb\u56fe\u7247
            - new_imgi: \u805a\u7c7b\u540e\u7684\u56fe\u7247
            - sizexyz: \u56fe\u7247\u7684\u5c3a\u5bf8 [\u9ad8\u5ea6, \u5bbd\u5ea6, \u901a\u9053\u6570]
            - centers_np: \u805a\u7c7b\u4e2d\u5fc3\u7684\u989c\u8272\u503c
            - pixel_dict: \u5b57\u5178\uff0c\u952e\u4e3a\u50cf\u7d20ID\uff0c\u503c\u4e3a\u8be5\u50cf\u7d20\u7684\u989c\u8272\u548c\u5750\u6807\u4fe1\u606f
            - colors_dict: \u5b57\u5178\uff0c\u952e\u4e3a\u805a\u7c7b\u6807\u7b7e\uff0c\u503c\u4e3a\u5c5e\u4e8e\u8be5\u805a\u7c7b\u7684\u50cf\u7d20ID\u5217\u8868
        \u793a\u4f8b\uff1a
            ori_imgi, new_imgi = self.get_limited_rgbs_imagei(image_path=r'examples/input.tif',
                                                              fxy = [1,1], K=40, show=False)
        """
        # \u8bfb\u53d6\u56fe\u50cf
        image_path, dirPath = self.choiceFilePath(filePath=image_path)
        self.modify_dirPath(dirPath=dirPath)
        ori_imgi = cv2.imread(image_path, cv2.IMREAD_COLOR)
        if ori_imgi is None:
            print("\u56fe\u7247\u52a0\u8f7d\u51fa\u9519\uff0c\u8bf7\u68c0\u67e5\u56fe\u7247\u8def\u5f84!")
        else:
            print('\u56fe\u7247\u52a0\u8f7d\u6210\u529f!')
            # \u8c03\u6574\u56fe\u7247\u5927\u5c0f
            ori_imgi = cv2.resize(ori_imgi, (0, 0), fx=fxy[0], fy=fxy[1], interpolation=cv2.INTER_NEAREST)
            # \u5c06\u56fe\u7247\u8f6c\u6362\u4e3a2D\u6570\u7ec4\uff0c\u6bcf\u4e2a\u50cf\u7d20\u7684\u989c\u8272\u4e3a\u4e00\u4e2a\u7279\u5f81\u5411\u91cf
            Z = ori_imgi.reshape((-1, 3))
            # \u5c06\u6570\u636e\u8f6c\u6362\u4e3afloat32\u7c7b\u578b
            Z = np.float32(Z)
            # \u5b9a\u4e49k-means\u805a\u7c7b\u7684\u6807\u51c6
            criteria = (cv2.TERM_CRITERIA_EPS + cv2.TERM_CRITERIA_MAX_ITER, 10, 1.0)
            # \u5e94\u7528k-means\u805a\u7c7b
            compactness, labels, centers = cv2.kmeans(Z, K, None, criteria, 10, cv2.KMEANS_RANDOM_CENTERS)
            # \u5c06\u6570\u636e\u8f6c\u6362\u56deuint8\u7c7b\u578b\uff0c\u5e76\u4f7f\u5176\u539f\u59cb\u5f62\u72b6
            centers_np = np.uint8(centers)
            res = centers_np[labels.flatten()]
            new_imgi = res.reshape((ori_imgi.shape)) # \u805a\u7c7b\u540e\u7684\u56fe\u7247\u53d8\u91cf
            sizexyz = [int(new_imgi.shape[0]), int(new_imgi.shape[1]), int(new_imgi.shape[2])]
            if show: # \u5982\u679c\u9700\u8981\u663e\u793a\u56fe\u7247
                ori_imgs = np.hstack([ori_imgi, new_imgi]);
                cv2.imshow("images", ori_imgs)
                cv2.waitKey(0)
                cv2.destroyAllWindows()
            
            # \u521b\u5efapixel_dict\u548ccolor_groups
            height, width = sizexyz[0], sizexyz[1]
            pixel_dict = {}
            colors_dict = {i: [] for i in range(K)}  # K\u662f\u524d\u9762\u5b9a\u4e49\u7684\u805a\u7c7b\u6570\u91cf
            # \u91cd\u65b0\u904d\u5386\u56fe\u7247\u4e2d\u7684\u6bcf\u4e2a\u50cf\u7d20
            pixel_id = 1
            for y in range(height):
                for x in range(width):
                    # \u83b7\u53d6\u8be5\u50cf\u7d20\u7684\u805a\u7c7b\u6807\u7b7e
                    y1=height-1-y
                    cluster_label = labels[(y1 * width) + x][0]
                    # \u83b7\u53d6\u539f\u59cb\u989c\u8272\uff08OpenCV\u4ee5BGR\u683c\u5f0f\u5b58\u50a8\u989c\u8272\uff09
                    (b, g, r) = ori_imgi[y, x]
                    # \u4fdd\u5b58\u50cf\u7d20\u4fe1\u606f
                    pixel_dict[pixel_id] = {'RGB': (r, g, b), 'coordinate': (x, y)}
                    # \u6839\u636e\u805a\u7c7b\u6807\u7b7e\u5206\u7ec4
                    colors_dict[cluster_label].append(pixel_id)
                    # \u66f4\u65b0\u50cf\u7d20\u6807\u53f7
                    pixel_id += 1
            
            # \u4fdd\u5b58\u7ed3\u679c\u56fe\u50cf
            cv2.imwrite(f'{image_path[:-4]}_rgbs_limited.png', new_imgi)
            # \u8fd4\u56de\u503c\u8bf4\u660e\uff1a
            # compactness\uff1a\u7d27\u5bc6\u5ea6\uff0c\u8fd4\u56de\u6bcf\u4e2a\u70b9\u5230\u76f8\u5e94\u91cd\u5fc3\u7684\u8ddd\u79bb\u7684\u5e73\u65b9\u548c
            # centers_np\uff1a\u4e09\u5217\u7684\u6570\u7ec4\uff0c\u7531\u805a\u7c7b\u7684\u4e2d\u5fc3\u7ec4\u6210\u7684\u6570\u7ec4
            # labels\uff1a\u7ed3\u679c\u6807\u8bb0\uff0c\u6bcf\u4e2a\u6210\u5458\u88ab\u6807\u8bb0\u4e3a\u5206\u7ec4\u7684\u5e8f\u53f7\uff0c\u5982 0,1,2,3,4...\u7b49
            # colors_dict\uff1a\u5b57\u5178\uff0c\u952e\u4e3a\u805a\u7c7b\u6807\u7b7e\uff0c\u503c\u4e3a\u5c5e\u4e8e\u8be5\u805a\u7c7b\u7684\u50cf\u7d20ID\u5217\u8868
            # pixel_dict\uff1a\u5b57\u5178\uff0c\u952e\u4e3a\u50cf\u7d20ID\uff0c\u503c\u4e3a\u8be5\u50cf\u7d20\u7684\u989c\u8272\u548c\u5750\u6807\u4fe1\u606f{1: {'RGB': (68, 68, 68), 'coordinate': (23, 15)},...,1000: {'RGB': (66, 66, 66), 'coordinate': (24, 15)},}
            return ori_imgi, new_imgi
    
    def get_unique_rgbs_for_imgi(self, image_path=r""):
        """\u83b7\u53d6\u56fe\u50cf\u4e2d\u6240\u6709\u552f\u4e00RGB\u989c\u8272\u53ca\u5176\u51fa\u73b0\u6b21\u6570\u3002
        \u53c2\u6570:
            - image_path (str): \u56fe\u50cf\u6587\u4ef6\u8def\u5f84
        \u8fd4\u56de:
            - unique_color_rgbs (numpy.ndarray): \u552f\u4e00\u7684RGB\u989c\u8272\u6570\u7ec4
            - unique_color_counts (numpy.ndarray): \u6bcf\u4e2a\u552f\u4e00RGB\u989c\u8272\u7684\u51fa\u73b0\u6b21\u6570
        \u629b\u51fa:
            - FileNotFoundError: \u5982\u679c\u56fe\u50cf\u6587\u4ef6\u4e0d\u5b58\u5728
        \u793a\u4f8b\uff1a
            unique_color_rgbs, unique_color_counts = self.get_unique_rgbs_for_imgi(image_path=r"")
            unique_color_rgbs, unique_color_counts = self.get_unique_rgbs_for_imgi(image_path=r"examples/input.tif")
        """
        # \u8bfb\u53d6\u56fe\u50cf
        image_path, dirPath = self.choiceFilePath(filePath=image_path)
        self.modify_dirPath(dirPath=dirPath)
        ori_image = cv2.imread(filename=image_path)
        if ori_image is None:
            raise FileNotFoundError(f"\u65e0\u6cd5\u8bfb\u53d6\u56fe\u50cf: {image_path}")
        
        # \u5c06\u56fe\u50cf\u4ece BGR \u8f6c\u6362\u4e3a RGB
        image_rgb = cv2.cvtColor(ori_image, cv2.COLOR_BGR2RGB)
        # \u83b7\u53d6\u56fe\u50cf\u7684\u5f62\u72b6
        height, width, channels = image_rgb.shape
        # \u4f7f\u7528\u4e00\u4e2a\u5217\u8868\u6765\u5b58\u50a8\u6bcf\u4e2a\u50cf\u7d20\u7684RGB\u503c\u5b57\u7b26\u4e32
        color_strs = []  # \u6c42\u591a\u4e2a\u552f\u4e00rgb\u7684\u5217\u8868\uff1a\u5229\u7528\u5408\u5e76\u5b57\u7b26\u627e'133-243-255':'R-G-B'
        # \u904d\u5386\u6bcf\u4e00\u4e2a\u50cf\u7d20
        for i in range(height):
            for j in range(width):
                # \u83b7\u53d6\u6bcf\u4e2a\u50cf\u7d20\u7684 RGB \u503c
                ij_rgb = image_rgb[i, j]
                ij_rgb_str = f"{ij_rgb[0]:03d}{ij_rgb[1]:03d}{ij_rgb[2]:03d}"  # \u7ec4\u5408\u5b57\u7b26
                color_strs.append(ij_rgb_str)
        
        # \u83b7\u53d6\u552f\u4e00\u7684RGB\u503c\u5b57\u7b26\u4e32
        unique_color_strs = list(set(color_strs))
        # \u4f7f\u7528Counter\u8ba1\u7b97\u6bcf\u4e2a\u552f\u4e00RGB\u503c\u5b57\u7b26\u4e32\u7684\u51fa\u73b0\u6b21\u6570
        counter = collections.Counter(color_strs)
        unique_color_counts = np.array([counter[valuei] for valuei in unique_color_strs])
        # \u5c06\u552f\u4e00\u7684RGB\u503c\u5b57\u7b26\u4e32\u8f6c\u6362\u56deRGB\u6570\u7ec4
        unique_color_rgbs = []  # \u6c42\u591a\u4e2a\u552f\u4e00rgb\u7684\u6570\u7ec4
        for stri in unique_color_strs:
            unique_color_rgbs.append([int(stri[:3]), int(stri[3:6]), int(stri[6:])])  # \u5fc5\u7136\u662f3\u4f4d\u6570
        
        unique_color_rgbs = np.array(unique_color_rgbs)
        # \u8f93\u51fa\u4e0d\u540c\u989c\u8272\u7684\u6570\u91cf
        print(f"\u603b\u50cf\u7d20\u6570\uff1a{len(color_strs)}; \u603b\u989c\u8272\u6570\uff1a{len(unique_color_rgbs)}")
        # print(unique_color_counts)
        if len(unique_color_rgbs)<30: # \u5ca9\u77f3\u7684\u77ff\u7269\u6570\u4e00\u822c\u4e0d\u4f1a\u8d85\u8fc730
            self.plot_all_rgbs_bar(color_rgbs=unique_color_rgbs, color_counts=unique_color_counts)
            self.get_rgbImgs_in_imagei(image_path=image_path,
                                       unique_color_rgbs=unique_color_rgbs, unique_color_counts=unique_color_counts)
        else:
            print(f"\u5ca9\u77f3\u77ff\u7269\u5bf9\u5e94\u7684\u989c\u8272\u6570\u8d85\u8fc730\uff1f")
        
        return unique_color_rgbs, unique_color_counts            
    
    def get_imgaei_colors_from_coords(self, real_box=[[-100.1656,-10.6993],[-82.6122,-10.6993],
                                            [-82.6122,-4.0295],[-100.1656,-4.0295]], 
                                      real_coords=None, cols_num=9,
                                      offset = [10,10],
                                      image_path=r"examples/input.tif"):
        """\u4ece\u7ed9\u5b9a\u7684\u56fe\u50cf\u548c\u5b9e\u9645\u5750\u6807\u4e2d\u63d0\u53d6\u989c\u8272\u4fe1\u606f\u3002
        \u53c2\u6570:
            real_box (list): \u5b9e\u9645\u8fb9\u754c\u6846\u5750\u6807\uff0c\u7528\u4e8e\u8ba1\u7b97\u56fe\u50cf\u4e2d\u7684\u5b9e\u9645\u8303\u56f4\u3002
            real_coords (list, optional): \u5b9e\u9645\u5750\u6807\u6570\u636e\u3002\u5982\u679c\u4e3aNone\uff0c\u5219\u4eceexcel\u6587\u4ef6\u4e2d\u8bfb\u53d6\u3002
            offset (list): \u6700\u7ec8\u504f\u79fb\u50cf\u7d20\u503c----\u4eba\u4e3a\u5224\u65ad----\u6d41\u7a0b\u53c2\u6570\u7684\u6807\u5b9a
            image_path (str): \u56fe\u50cf\u6587\u4ef6\u8def\u5f84\u3002
        \u8fd4\u56de:
            np.array: \u63d0\u53d6\u7684RGB\u989c\u8272\u4fe1\u606f\u3002
        \u793a\u4f8b\uff1a
            self.get_imgaei_colors_from_coords(real_box=[[-100.1656,-10.6993],[-82.6122,-10.6993],
                                                    [-82.6122,-4.0295],[-100.1656,-4.0295]], 
                                               real_coords=None, cols_num=9,
                                               offset = [10,10],
                                               image_path=r"C")
        """
        # \u5c06\u5b9e\u9645\u8fb9\u754c\u6846\u5750\u6807\u8f6c\u6362\u4e3aNumPy\u6570\u7ec4
        real_box_np = np.array(real_box)
        # \u8ba1\u7b97\u5b9e\u9645\u8fb9\u754c\u6846\u5750\u6807\u7684\u6700\u5927\u503c\u548c\u6700\u5c0f\u503c
        real_box_np_max = np.max(real_box_np, axis=0)
        real_box_np_min = np.min(real_box_np, axis=0)
        # \u8ba1\u7b97\u5b9e\u9645\u8fb9\u754c\u8303\u56f4\u5dee
        real_box_diff = real_box_np_max - real_box_np_min
        # \u8bfb\u53d6\u56fe\u50cf
        ori_image = cv2.imread(filename=image_path)
        cv2.imshow('ori_image', ori_image)  # \u663e\u793a\u539f\u59cb\u56fe\u50cf
        print(f"\u5e73\u79fb\u53c2\u8003\u70b9\uff08\u5de6\u4e0b\uff09\uff1a{real_box_np_min} \n\u771f\u5b9e\u8fb9\u754c\u8303\u56f4\u5dee\uff1a{real_box_diff} \n\u56fe\u50cf\u50cf\u7d20\u8303\u56f4\u5dee\uff1a{ori_image.shape}")
        if real_coords is None:
            # \u4eceexcel\u6587\u4ef6\u4e2d\u8bfb\u53d6\u6570\u636e
            exceli_data_dict = self.exceli2data_dict(exceli_path=r"", visible=True)
            XYs_dfi = list(exceli_data_dict.values())[0]
            # \u5c06\u6570\u636e\u8f6c\u6362\u4e3aNumPy\u6570\u7ec4
            data_np = XYs_dfi.to_numpy()
            # \u63d0\u53d6\u5b9e\u9645\u5750\u6807\u5e76\u4f9d\u636e\u5de6\u4e0b\u89d2\u70b9\u5e73\u79fb\u5230\u539f\u70b9
            if cols_num!=0:
                real_xy = data_np[:cols_num, 0:2]
            else:
                real_xy = data_np[:, 0:2]
            
            real_xy = real_xy - real_box_np_min
            # \u6839\u636e\u5b9e\u9645\u5750\u6807\u8ba1\u7b97\u50cf\u7d20\u5750\u6807
            pixel_xy = copy.deepcopy(real_xy)
            pixel_xy[:, 0] = ori_image.shape[0] - real_xy[:, 0] * ori_image.shape[0] / real_box_diff[0]
            pixel_xy[:, 1] = ori_image.shape[1] - real_xy[:, 1] * ori_image.shape[1] / real_box_diff[1]
            pixel_xy = pixel_xy.astype(int)
            # \u91cd\u65b0\u8bfb\u53d6\u56fe\u50cf\uff08\u5982\u679c\u9700\u8981\uff09
            ori_image = cv2.imread(filename=image_path)
            new_image = copy.deepcopy(ori_image)
            # \u521d\u59cb\u5316\u989c\u8272\u5217\u8868
            GBR_list, RGB_list = list(), list()
            # \u904d\u5386\u50cf\u7d20\u5750\u6807\u5e76\u63d0\u53d6\u989c\u8272\u4fe1\u606f
            for pixel_xyi in pixel_xy:
                print(pixel_xyi)
                index_y, index_x = pixel_xyi[1]+offset[0], pixel_xyi[0]+offset[1]
                GBR_list.append(ori_image[index_x, index_y])  # \u63d0\u53d6BGR\u989c\u8272\u4fe1\u606f
                RGB_list.append(ori_image[index_x, index_y][::-1])  # \u5c06BGR\u8f6c\u6362\u4e3aRGB
                # cv2.circle(ori_image, (int(index_x), int(index_y)), 3, (0, 0, 255), -1)  # \u5728\u56fe\u50cf\u4e0a\u7ed8\u5236\u5706\u5708\u6807\u8bb0
                # \u5b9a\u4e49\u53c9\u53f7\u7684\u8d77\u70b9\u548c\u7ec8\u70b9\u5750\u6807
                center = (int(index_y), int(index_x))  # \u53c9\u53f7\u7684\u4e2d\u5fc3\u70b9
                length = 10  # \u53c9\u53f7\u7684\u7ebf\u6761\u957f\u5ea6
                # \u8ba1\u7b97\u53c9\u53f7\u7684\u56db\u4e2a\u7aef\u70b9\u5750\u6807
                pt1 = (center[0] - length, center[1] - length)
                pt2 = (center[0] + length, center[1] + length)
                pt3 = (center[0] - length, center[1] + length)
                pt4 = (center[0] + length, center[1] - length)
                # \u4f7f\u7528cv2.line()\u51fd\u6570\u7ed8\u5236\u4e24\u6761\u76f8\u4e92\u5782\u76f4\u7684\u7ebf\u6761\uff0c\u5f62\u6210\u53c9\u53f7
                cv2.line(new_image, pt1, pt2, (0, 0, 255), 1)  # \u7ed8\u5236\u7ea2\u8272\u7ebf\u6761\uff08BGR\u989c\u8272\u8868\u793a\uff09\uff0c\u7ebf\u6761\u5bbd\u5ea6\u4e3a3\u50cf\u7d20
                cv2.line(new_image, pt3, pt4, (0, 0, 255), 1)  # \u7ed8\u5236\u7ea2\u8272\u7ebf\u6761
            
            # \u5c06\u989c\u8272\u5217\u8868\u8f6c\u6362\u4e3aNumPy\u6570\u7ec4
            RGB_np = np.array(RGB_list)
            # \u663e\u793a\u6807\u8bb0\u540e\u7684\u56fe\u50cf
            cv2.imshow('new_image', new_image)
            cv2.imwrite(f"{image_path[:-4]}_marked.png", new_image)  # \u4fdd\u5b58\u6807\u8bb0\u540e\u7684\u56fe\u50cf
            
        return RGB_np
    
    def get_rgbImgs_in_imagei(self, image_path=r"examples/input.tif",
                              unique_color_rgbs=[[30, 127, 255], [170, 0, 127]],
                              unique_color_counts=[0.3, 0.2]):
        """\u5728\u7ed9\u5b9a\u56fe\u50cf\u4e2d\u63d0\u53d6\u5e76\u663e\u793a\u591a\u4e2a\u7279\u5b9a\u989c\u8272\u7684\u533a\u57df\uff0c\u5e76\u5c06\u9ed1\u8272\u533a\u57df\u8f6c\u6362\u4e3a\u767d\u8272\u533a\u57df\u3002
        \u53c2\u6570:
            - image_path (str): \u56fe\u50cf\u6587\u4ef6\u8def\u5f84
            - unique_color_rgbs (list): \u8981\u63d0\u53d6\u7684\u7279\u5b9a\u989c\u8272\u7684RGB\u503c\u5217\u8868
            - unique_color_counts (list): \u8981\u63d0\u53d6\u7684\u7279\u5b9a\u989c\u8272\u7684RGB\u503c\u6570\u91cf\uff0c\u7528\u4e8e\u8f93\u51fa\u6587\u4ef6\u540d
        \u8fd4\u56de:
            - None
        \u629b\u51fa:
            - FileNotFoundError: \u5982\u679c\u56fe\u50cf\u6587\u4ef6\u4e0d\u5b58\u5728
        \u793a\u4f8b\uff1a
            self.get_rgbImgs_in_imagei(image_path=r"",
                                       unique_color_rgbs=[[30, 127, 255], [170, 0, 127]], unique_color_counts=[0.3, 0.2])
            self.get_rgbImgs_in_imagei(image_path=r"examples/input.tif",
                                       unique_color_rgbs=[[30, 127, 255], [170, 0, 127]], unique_color_counts=[0.3, 0.2])
        """
        def get_rgbiImg_in_imagei(image, target_rgb=(0, 0, 255), suffx="00"):
            """\u5728\u7ed9\u5b9a\u56fe\u50cf\u4e2d\u63d0\u53d6\u5e76\u663e\u793a\u7279\u5b9a\u989c\u8272\u7684\u533a\u57df\uff0c\u5e76\u5c06\u9ed1\u8272\u533a\u57df\u8f6c\u6362\u4e3a\u767d\u8272\u533a\u57df\u3002
            \u53c2\u6570:
                - image (numpy.ndarray): \u8f93\u5165\u56fe\u50cf
                - target_rgb (tuple): \u8981\u63d0\u53d6\u7684\u7279\u5b9a\u989c\u8272\u7684RGB\u503c
            \u8fd4\u56de:
                - None
            \u793a\u4f8b\uff1a
                get_rgbiImg_in_imagei(image, target_rgb=(0, 0, 255))
            """
            # \u8f6c\u6362\u4e3aRGB\u989c\u8272\u7a7a\u95f4
            rgb_image = cv2.cvtColor(image, cv2.COLOR_BGR2RGB)
            # \u521b\u5efa\u63a9\u819c\uff0c\u7528\u4e8e\u6807\u8bc6\u4e0e\u76ee\u6807RGB\u503c\u4e00\u81f4\u7684\u50cf\u7d20
            mask = np.all(rgb_image == target_rgb, axis=-1)
            # \u5c06\u63a9\u819c\u8f6c\u6362\u4e3auint8\u7c7b\u578b\uff0c\u4ee5\u4fbf\u8fdb\u884c\u56fe\u50cf\u64cd\u4f5c
            mask = mask.astype(np.uint8) * 255
            # \u5e94\u7528\u63a9\u819c\u63d0\u53d6\u7279\u5b9a\u533a\u57df
            result = cv2.bitwise_and(image, image, mask=mask)
            # \u67e5\u627e\u7ed3\u679c\u56fe\u50cf\u4e2d\u7684\u9ed1\u8272\u50cf\u7d20\uff08RGB\u5747\u4e3a0\uff09
            black_pixels = np.where((result[:, :, 0] == 0) & 
                                    (result[:, :, 1] == 0) & 
                                    (result[:, :, 2] == 0))
            # \u5c06\u9ed1\u8272\u50cf\u7d20\u66ff\u6362\u4e3a\u767d\u8272\uff08RGB\u5747\u4e3a255\uff09
            result[black_pixels] = [255, 255, 255]
            # \u4fdd\u5b58\u7ed3\u679c\u56fe\u50cf
            cv2.imwrite(f'{target_rgb}-{suffx}.png', result)
            # \u663e\u793a\u7ed3\u679c\u56fe\u50cf
            cv2.imshow(f'{target_rgb}-{suffx}', result)
            cv2.waitKey(0)
            cv2.destroyAllWindows()
        
        image_path, dirPath = self.choiceFilePath(filePath=image_path)
        self.modify_dirPath(dirPath=dirPath+'/'+"step2") # \u65b0\u5efa\u5b50\u6587\u4ef6\u5939
        # \u8bfb\u53d6\u56fe\u50cf
        image = cv2.imread(filename=image_path)
        if image is None:
            raise FileNotFoundError(f"\u65e0\u6cd5\u8bfb\u53d6\u56fe\u50cf: {image_path}")
        
        # \u904d\u5386\u6bcf\u4e2a\u76ee\u6807\u989c\u8272\uff0c\u5e76\u63d0\u53d6\u548c\u663e\u793a\u5176\u5728\u56fe\u50cf\u4e2d\u7684\u533a\u57df
        for i in range(len(unique_color_rgbs)):
            unique_color_rgbi = unique_color_rgbs[i]
            suffx = f"{unique_color_counts[i]/sum(unique_color_counts)*100:.2f}"
            get_rgbiImg_in_imagei(image=image, 
                                  target_rgb=unique_color_rgbi, suffx=suffx)
        
    def get_connected_components_for_imagei(self, imagei=r"examples/input.tif",
                                            bitwise=True, show=True, save=True):
        """\u83b7\u53d6\u4e8c\u503c\u56fe\u50cf\u7684\u8fde\u901a\u57df\u5e76\u7528\u4e0d\u540c\u989c\u8272\u6807\u8bb0\u663e\u793a
            https://blog.csdn.net/wsp_1138886114/article/details/111355021
            https://blog.csdn.net/FL1768317420/article/details/137209585
        \u53c2\u6570:
            - imagei: \u8f93\u5165\u53ef\u4ee5\u4e3a\u56fe\u50cf\u8def\u5f84\u6216\u56fe\u50cf\u6570\u7ec4
        \u8fd4\u56de:
            labels: \u6807\u8bb0\u540e\u7684\u56fe\u50cf,\u6bcf\u4e2a\u8fde\u901a\u57df\u5177\u6709\u4e0d\u540c\u7684label\u503c
            stats: \u6bcf\u4e2a\u8fde\u901a\u57df\u7684\u7edf\u8ba1\u4fe1\u606f(\u5916\u63a5\u77e9\u5f62\u5de6\u4e0a\u89d2\u5750\u6807x,y,\u5bbd\u5ea6,\u9ad8\u5ea6,\u9762\u79ef)
            colored_img: \u7528\u4e0d\u540c\u989c\u8272\u6807\u8bb0\u7684\u8fde\u901a\u57df\u56fe\u50cf
        \u629b\u51fa:
            TypeError: \u8f93\u5165\u56fe\u50cf\u4e0d\u662fnumpy\u6570\u7ec4\u7c7b\u578b
            ValueError: \u8f93\u5165\u56fe\u50cf\u4e0d\u662f\u4e8c\u503c\u56fe\u50cf
        \u793a\u4f8b:
            labels, stats, centroids, colored_img, imagei_pixels_XsYs_dict = self.get_connected_components_for_imagei(imagei=r"")
            labels, stats, centroids, colored_img, imagei_pixels_XsYs_dict = self.get_connected_components_for_imagei(imagei=r"examples/input.tif")
        """
        if isinstance(imagei, str):
            # \u9009\u62e9\u56fe\u50cf\u6587\u4ef6\u8def\u5f84
            image_path, dirPath = self.choiceFilePath(filePath=imagei)
            dir_path = os.path.dirname(image_path)
            base_name = os.path.basename(image_path)
            # \u8bfb\u53d6\u56fe\u50cf\u5e76\u4e8c\u503c\u5316
            img = cv2.imread(image_path, 0)  # \u8bfb\u53d6\u56fe\u50cf\u4e3a\u7070\u5ea6\u56fe
            self.modify_dirPath(dirPath=dirPath+'/'+f"clusters-{base_name[:-4]}") # \u65b0\u5efa\u5b50\u6587\u4ef6\u5939
        else:
            img = imagei
            image_path, dirPath, base_name = "", "", "connected.png"
        
        try:
            ret, binary_img = cv2.threshold(img, 0,255, cv2.THRESH_BINARY+cv2.THRESH_OTSU)  # \u5927\u6d25\u7b97\u6cd5\uff08Otsu's Method\uff09\uff0c\u4e00\u79cd\u5168\u5c40\u81ea\u52a8\u9608\u503c\u9009\u53d6\u65b9\u6cd5\uff0c\u56fe\u50cf\u4e8c\u503c\u5316
        except:
            binary_img = img
        
        if bitwise:
            binary_img = cv2.bitwise_not(binary_img) # \u8bf7\u6ce8\u610f\uff0c\u9700\u8981\u80cc\u666f\u4e3a\u9ed1\u8272\uff0c\u7279\u5f81\u4e3a\u767d\u8272
        
        # \u83b7\u53d6\u8fde\u901a\u57df\uff1a\u8fde\u901a\u533a\u57df\u7684\u6570\u91cf
        # \u4e0e\u8f93\u5165\u56fe\u50cf\u540c\u5c3a\u5bf8\u7684\u77e9\u9635\uff0c\u6bcf\u4e2a\u8fde\u901a\u533a\u57df\u6709\u4e00\u4e2a\u552f\u4e00\u7684\u6807\u8bc6
        # \u6bcf\u4e2a\u8fde\u901a\u533a\u57df\u7684\u5916\u63a5\u77e9\u5f62\u7684\u8d77\u59cb\u5750\u6807(x,y)\u3001\u5bbd\u5ea6\u3001\u9ad8\u5ea6\u548c\u8be5\u533a\u57df\u7684\u50cf\u7d20\u4e2a\u6570
        # \u6bcf\u4e2a\u8fde\u901a\u533a\u57df\u7684\u8d28\u5fc3\u5750\u6807\u3002
        num_labels, labels, stats, centroids = cv2.connectedComponentsWithStats(binary_img, connectivity=8)
        # \u751f\u6210\u968f\u673a\u989c\u8272
        colors = np.random.randint(0, 255, size=(num_labels, 3), dtype=np.uint8)
        # \u80cc\u666f\u9ed1\u8272
        colors[0] = [0, 0, 0]
        # \u521b\u5efa\u5f69\u8272\u6807\u8bb0\u56fe\u50cf
        colored_img = np.zeros((binary_img.shape[0], binary_img.shape[1], 3), dtype=np.uint8)
        # \u4e3a\u6bcf\u4e2a\u8fde\u901a\u57df\u4e0a\u8272\uff0c\u5e76\u63d0\u53d6\u8fde\u901a\u57df\u50cf\u7d20\u70b9\u56e2\u7c07\u5750\u6807
        imagei_pixels_XsYs_dict = dict()
        for i in range(1, num_labels):
            colored_img[labels == i] = colors[i]
            # \u83b7\u53d6\u6807\u8bb0\u4e3ai\u7684\u8fde\u901a\u57df\u5bf9\u5e94\u7684\u50cf\u7d20\u5750\u6807\uff0c\u5b58\u5165pixels_XsYs_dict
            imagei_pixels_XsYs_dicti = np.array(np.where(labels == i)) # \u9700\u8981\u8f6c\u7f6e
            imagei_pixels_XsYs_dict[i] = imagei_pixels_XsYs_dicti.T
        
        # \u67e5\u627e\u7ed3\u679c\u56fe\u50cf\u4e2d\u7684\u9ed1\u8272\u50cf\u7d20\uff08RGB\u5747\u4e3a0\uff09
        black_pixels = np.where((colored_img[:, :, 0] == 0) & 
                                (colored_img[:, :, 1] == 0) & 
                                (colored_img[:, :, 2] == 0))
        # \u5c06\u9ed1\u8272\u50cf\u7d20\u66ff\u6362\u4e3a\u767d\u8272\uff08RGB\u5747\u4e3a255\uff09
        colored_img[black_pixels] = [255, 255, 255]
        if show:
            cv2.imshow('ori_image', img)
            cv2.imshow('binary_image', binary_img)
            cv2.imshow(f'colored{num_labels}_image', colored_img)
            cv2.waitKey(0)
            cv2.destroyAllWindows()
        
        if save:
            cv2.imwrite(f'binary-{base_name}', binary_img)
            cv2.imwrite(f'colored{num_labels}-{base_name}', colored_img)
        
        return labels, stats, centroids, colored_img, imagei_pixels_XsYs_dict
    
    def get_connected_components_for_images(self, dirPath=""):
        """\u83b7\u53d6\u6307\u5b9a\u76ee\u5f55\u4e2d\u6240\u6709 jpg \u56fe\u50cf\u7684\u8fde\u901a\u5206\u91cf\u4fe1\u606f\u3002
        \u53c2\u6570:
            - dirPath (str): \u56fe\u50cf\u6587\u4ef6\u6240\u5728\u76ee\u5f55\u7684\u8def\u5f84\u3002\u5982\u679c\u4e3a\u7a7a\uff0c\u5219\u4f7f\u7528\u9ed8\u8ba4\u76ee\u5f55\u3002
        \u8fd4\u56de:
            - labels_dict (dict): \u6bcf\u4e2a\u56fe\u50cf\u6587\u4ef6\u540d\u5bf9\u5e94\u7684\u8fde\u901a\u5206\u91cf\u6807\u7b7e\u5b57\u5178\u3002
            - stats_dict (dict): \u6bcf\u4e2a\u56fe\u50cf\u6587\u4ef6\u540d\u5bf9\u5e94\u7684\u8fde\u901a\u5206\u91cf\u7edf\u8ba1\u4fe1\u606f\u5b57\u5178\u3002
            - centroids_dict (dict): \u6bcf\u4e2a\u56fe\u50cf\u6587\u4ef6\u540d\u5bf9\u5e94\u7684\u8fde\u901a\u5206\u91cf\u8d28\u5fc3\u5750\u6807\u5b57\u5178\u3002
            - colored_img_dict (dict): \u6bcf\u4e2a\u56fe\u50cf\u6587\u4ef6\u540d\u5bf9\u5e94\u7684\u8fde\u901a\u5206\u91cf\u7740\u8272\u56fe\u50cf\u5b57\u5178\u3002
        \u793a\u4f8b\uff1a
            labels_dict, stats_dict, centroids_dict, colored_img_dict = self.get_connected_components_for_images(dirPath="")
        """
        # \u83b7\u53d6\u7528\u6237\u9009\u62e9\u7684\u76ee\u5f55\u8def\u5f84\uff0c\u5982\u679c dirPath \u4e3a\u7a7a\u5219\u4f7f\u7528\u9ed8\u8ba4\u8def\u5f84
        dirPath = self.choiceDirPath(dirPath=dirPath)
        # \u83b7\u53d6\u6307\u5b9a\u76ee\u5f55\u4e2d\u6240\u6709 jpg \u56fe\u50cf\u7684\u6587\u4ef6\u540d\u5217\u8868
        needed_fileNames = self.get_dirFileNames_1(dirPath, suffix_list=['png'])
        # \u521d\u59cb\u5316\u7528\u4e8e\u5b58\u50a8\u7ed3\u679c\u7684\u5b57\u5178
        labels_dict, stats_dict = dict(), dict()
        centroids_dict, colored_img_dict = dict(), dict()
        images_pixels_XsYs_dict = dict()
        # \u904d\u5386\u6bcf\u4e2a jpg \u56fe\u50cf\u6587\u4ef6
        for filei_name in needed_fileNames:
            # \u6784\u5efa\u56fe\u50cf\u6587\u4ef6\u7684\u5b8c\u6574\u8def\u5f84
            jpgi_path = os.path.join(dirPath, filei_name)
            # \u83b7\u53d6\u56fe\u50cf\u7684\u8fde\u901a\u5206\u91cf\u4fe1\u606f\uff0c\u5305\u62ec\u6807\u7b7e\u3001\u7edf\u8ba1\u4fe1\u606f\u3001\u8d28\u5fc3\u5750\u6807\u548c\u7740\u8272\u56fe\u50cf
            labels, stats, centroids, colored_img, imagei_pixels_XsYs_dict = self.get_connected_components_for_imagei(imagei=jpgi_path)
            # \u5c06\u8fde\u901a\u5206\u91cf\u4fe1\u606f\u5b58\u50a8\u5230\u5bf9\u5e94\u7684\u5b57\u5178\u4e2d
            labels_dict[filei_name], stats_dict[filei_name] = labels, stats
            centroids_dict[filei_name], colored_img_dict[filei_name] = centroids, colored_img
            images_pixels_XsYs_dict[filei_name] = imagei_pixels_XsYs_dict
        
        # \u8fd4\u56de\u7ed3\u679c\u5b57\u5178
        return labels_dict, stats_dict, centroids_dict, colored_img_dict, images_pixels_XsYs_dict
    
    def get_convex_hulli_for_points2d(self, points2d, show=True):
        """\u57fa\u4e8e\u6563\u70b9\u521b\u5efa\u5916\u5305\u591a\u8fb9\u5f62\u5e76\u663e\u793a
            https://blog.csdn.net/Python_Ai_Road/article/details/114697653?spm=1001.2101.3001.6650.1&utm_medium=distribute.pc_relevant.none-task-blog-2%7Edefault%7EBlogCommendFromBaidu%7ERate-1-114697653-blog-113757560.235%5Ev43%5Epc_blog_bottom_relevance_base7&depth_1-utm_source=distribute.pc_relevant.none-task-blog-2%7Edefault%7EBlogCommendFromBaidu%7ERate-1-114697653-blog-113757560.235%5Ev43%5Epc_blog_bottom_relevance_base7&utm_relevant_index=2
        \u529f\u80fd\uff1a
            \u5c06\u8f93\u5165\u7684\u6563\u70b9\u96c6\u5408\u521b\u5efa\u6210\u51f8\u5305\u591a\u8fb9\u5f62\u5e76\u53ef\u89c6\u5316\u663e\u793a
        \u53c2\u6570\uff1a
            points2d: numpy\u6570\u7ec4\u6216\u5217\u8868\uff0c\u5f62\u72b6\u4e3a(n,2)\u6216(n,3)\u7684\u70b9\u96c6
        \u8fd4\u56de\uff1a
            convex_hulli: shapely.geometry.Polygon\u5bf9\u8c61\uff0c\u8868\u793a\u51f8\u5305\u591a\u8fb9\u5f62
        \u629b\u51fa\uff1a
            ValueError: \u8f93\u5165\u70b9\u6570\u91cf\u5c11\u4e8e3\u4e2a\u65f6\u629b\u51fa
            array([[  6, 418],
                   [  6, 419],
                   [  6, 420],
                   [  6, 421],
                   [  6, 422],
                   [  6, 423],
                   [  6, 424]]) # \u70b9\u53ea\u80fd\u7ec4\u6210\u7ebf\u65f6\u62a5\u9519\uff0cAttributeError: 'LineString' object has no attribute 'exterior'
        \u793a\u4f8b\uff1a
            np.random.seed(0)
            convex_hulli, convex_hulli_points2d = self.get_convex_hulli_for_points2d(points2d=np.random.rand(100, 2), show=True)
        """
        from shapely.geometry import Point
        # \u68c0\u67e5\u8f93\u5165\u70b9\u7684\u6570\u91cf
        if len(points2d) < 3:
            raise ValueError("\u9700\u8981\u81f3\u5c113\u4e2a\u70b9\u6765\u521b\u5efa\u51f8\u5305")
        
        # \u8f6c\u6362\u4e3anumpy\u6570\u7ec4
        points2d = np.array(points2d)
        # \u521b\u5efaMultiPoint\u5bf9\u8c61
        points2d_shapely = shapely.geometry.MultiPoint(points2d)
        # \u83b7\u53d6\u51f8\u5305
        convex_hulli = points2d_shapely.convex_hull
        convex_hulli_points2d = np.array(convex_hulli.exterior.xy).T
        if show:
            # \u7ed8\u56fe
            fig, ax = plt.subplots()
            # \u7ed8\u5236\u539f\u59cb\u6563\u70b9
            x, y = points2d.T
            ax.scatter(x, y, c='red', label='Original points2d')
            # \u7ed8\u5236\u51f8\u5305\u591a\u8fb9\u5f62
            x, y = convex_hulli.exterior.xy
            ax.plot(x, y, 'b-', label='Convex Hull')
            ax.set_aspect('equal')
            ax.legend()
            ax.grid(True)
            plt.title('Original points2d and Convex Hull')
            plt.show()
            print(f"\u51f8\u5305\u9762\u79ef: {convex_hulli.area:.2f}")
            print(f"\u51f8\u5305\u5468\u957f: {convex_hulli.length:.2f}")
            print(f"\u51f8\u5305\u8d28\u5fc3: {convex_hulli.centroid:.2f}")
            # print(f"\u51f8\u5305\u8fb9\u754c: {convex_hulli.boundary:.2f}") # \u51f8\u5305\u7684\u8fb9\u754c\u662f\u6784\u6210\u51f8\u5305\u7684\u7ebf\u6bb5\u7684\u96c6\u5408\u3002
            # print(f"\u51f8\u5305\u7f13\u51b2\u533a: {convex_hulli.buffer(0.5)}")
            # print(f"\u51f8\u5305\u7b80\u5316\u7248\u672c: {convex_hulli.simplify(0.1)}")
        
        return convex_hulli, convex_hulli_points2d
    
    def get_concave_hulli_for_points2d(self, points2d, alpha, err=10e-3, show=[True, True]):
        """\u4f7f\u7528 Alpha Shape \u7b97\u6cd5\u63d0\u53d6\u70b9\u4e91\u7684\u8fb9\u754c\u8fb9\u548c\u5bf9\u5e94\u7684\u5706\u5fc3\u3002
            https://www.cnblogs.com/jeshy/p/15083384.html
            Widyaningrum E , Peters R Y , Lindenbergh R C . Building outline extraction from als point clouds using medial axis transform descriptors[J]. Pattern Recognition, 2020:107447.
        \u53c2\u6570:
            - points2d: \u5f62\u72b6\u4e3a (n, 2) \u7684 2D NumPy \u6570\u7ec4\uff0c\u5176\u4e2d n \u662f\u70b9\u7684\u6570\u91cf\u3002
            - alpha: \u63a7\u5236 Alpha Shape \u7ec6\u8282\u7a0b\u5ea6\u7684\u6d6e\u70b9\u6570\u3002
            - err: \u53ef\u9009\u7684\u6d6e\u70b9\u6570\uff0c\u7528\u4e8e\u8003\u8651\u8ba1\u7b97\u8ddd\u79bb\u65f6\u7684\u8bef\u5dee\u3002
        \u8fd4\u56de:
            - edges: \u6709\u6548\u7684\u8fb9\u754c\u8fb9\u5217\u8868\uff0c\u6bcf\u4e2a\u8fb9\u662f\u4e00\u4e2a\u5f62\u72b6\u4e3a (2, 2) \u7684 2D NumPy \u6570\u7ec4\u3002
            - centers: \u5bf9\u5e94\u4e8e\u6bcf\u4e2a\u6709\u6548\u8fb9\u7684\u5706\u5fc3\u70b9\u5217\u8868\u3002
        \u793a\u4f8b\uff1a
            concave_hulli_outer_points2d, centers = self.get_concave_hulli_for_points2d(points2d=np.random.rand(100, 2), alpha=5, 
                                                                                        err=1e-4, show=[True, True])
        """
        from sklearn.neighbors import KDTree
        def edge_check_vaild(e,tree,r,err):
            """\u68c0\u67e5\u4e00\u6761\u8fb9\u662f\u5426\u6709\u6548\uff0c\u4ee5\u6784\u6210 Alpha Shape\u3002
            \u53c2\u6570:
                - e: \u5f62\u72b6\u4e3a (2, 2) \u7684 2D NumPy \u6570\u7ec4\uff0c\u8868\u793a\u8fb9\u7684\u4e24\u4e2a\u7aef\u70b9\u3002
                - tree: \u7528\u4e8e\u9ad8\u6548\u6700\u8fd1\u90bb\u641c\u7d22\u7684 KDTree \u5bf9\u8c61\u3002
                - r: \u6839\u636e alpha \u53c2\u6570\u8ba1\u7b97\u5f97\u5230\u7684\u534a\u5f84\u3002
                - err: \u8ba1\u7b97\u8bef\u5dee\u7684\u5bb9\u5dee\u503c\u3002
            \u8fd4\u56de:
                - flag: \u5e03\u5c14\u503c\uff0c\u8868\u793a\u8fb9\u662f\u5426\u6709\u6548\u3002
                - center: 2D NumPy \u6570\u7ec4\uff0c\u8868\u793a\u6709\u6548\u8fb9\u7684\u5706\u5fc3\u70b9\u3002
            """
            xp = e[0]
            xq = e[1]
            L = np.sqrt(np.dot(xq-xp,xq-xp))
            if L > 2*r:
                return False, -1
            vec = (xq-xp)/L# the vector from p to q
            normal = np.array([vec[1], -vec[0]])
            c1 = (xp + xq) / 2 + normal * np.sqrt(r**2-(L/2)**2)
            c2 = (xp + xq) / 2 - normal * np.sqrt(r**2-(L/2)**2)
            c = np.array([c1, c2])
            count = tree.query_radius(c, r=r+err, 
                                      return_distance=False, 
                                      count_only=True, 
                                      sort_results=False)
            if count[0] <= 2:
                return True, c[0]
            elif count[1] <= 2:
                return True, c[1]
            else:
                return False, -1
        
        def order_points2d(points2d, clockwise=False):
            """\u5c06\u4e00\u7ec4\u51f9\u591a\u8fb9\u5f62\u7684\u70b9\u6309\u9006\u65f6\u9488\u6216\u987a\u65f6\u9488\u987a\u5e8f\u6392\u5217
            \u53c2\u6570:
                - points2d: \u591a\u8fb9\u5f62\u7684\u70b9\uff0cNumPy\u6570\u7ec4\uff0c\u5f62\u72b6\u4e3a(N, 2)\uff0c\u5176\u4e2dN\u662f\u70b9\u7684\u4e2a\u6570
                - clockwise: \u662f\u5426\u6309\u987a\u65f6\u9488\u987a\u5e8f\u6392\u5217\uff0c\u9ed8\u8ba4\u4e3aFalse\uff08\u9006\u65f6\u9488\uff09
            \u8fd4\u56de:
                - ordered_points2d: \u6309\u9006\u65f6\u9488\u6216\u987a\u65f6\u9488\u987a\u5e8f\u6392\u5217\u7684\u70b9\uff0cNumPy\u6570\u7ec4\uff0c\u5f62\u72b6\u4e3a(N, 2)
            \u793a\u4f8b\uff1a
                ordered_points2d = order_points2d(points2d, clockwise=False)
            """
            # \u8ba1\u7b97\u8d28\u5fc3
            center = np.mean(points2d, axis=0)
            # \u8ba1\u7b97\u6bcf\u4e2a\u70b9\u5230\u8d28\u5fc3\u7684\u5411\u91cf\uff0c\u5e76\u8ba1\u7b97\u8fd9\u4e9b\u5411\u91cf\u4e0ex\u8f74\u6b63\u65b9\u5411\u7684\u5939\u89d2
            angles = []
            for points2di in points2d:
                vector = points2di - center
                angle = np.arctan2(vector[1], vector[0])
                angles.append(angle)
            
            # \u6309\u5939\u89d2\u6392\u5e8f
            sorted_indices = np.argsort(angles)
            sorted_points = points2d[sorted_indices]
            # \u8c03\u6574\u987a\u5e8f\uff0c\u4f7f\u5176\u7b26\u5408\u9006\u65f6\u9488\u6216\u987a\u65f6\u9488\u7684\u8981\u6c42
            if clockwise:
                ordered_points2d = np.flip(sorted_points, axis=0)
            else:
                ordered_points2d = sorted_points
            
            return ordered_points2d
        
        def show_edge(edges, points2d, circle=None, r=None):
            """\u53ef\u89c6\u5316\u8fb9\u754c\u8fb9\u3001\u70b9\u96c6\u4ee5\u53ca\u53ef\u9009\u7684\u5706\u3002
            \u53c2\u6570:
                - edges: \u6709\u6548\u7684\u8fb9\u754c\u8fb9\u5217\u8868\uff0c\u6bcf\u4e2a\u8fb9\u662f\u4e00\u4e2a\u5305\u542b\u4e24\u4e2a\u70b9\u7684\u5217\u8868\u6216\u6570\u7ec4\u3002
                - points2d: \u5f62\u72b6\u4e3a (n, 2) \u7684 2D NumPy \u6570\u7ec4\uff0c\u8868\u793a\u70b9\u96c6\u3002
                - circle: \u53ef\u9009\uff0c\u5f62\u72b6\u4e3a (m, 2) \u7684 2D NumPy \u6570\u7ec4\uff0c\u8868\u793a\u5706\u5fc3\u70b9\u3002
                - r: \u53ef\u9009\uff0c\u5f62\u72b6\u4e3a (m,) \u7684 1D NumPy \u6570\u7ec4\u6216\u5355\u4e2a\u6d6e\u70b9\u6570\uff0c\u8868\u793a\u5bf9\u5e94\u5706\u7684\u534a\u5f84\u3002
            """
            def plot_circle(centers, rs, ax):
                """\u5728\u5750\u6807\u8f74\u4e0a\u7ed8\u5236\u5706\u3002
                \u53c2\u6570:
                    - centers: \u5f62\u72b6\u4e3a (m, 2) \u7684 2D NumPy \u6570\u7ec4\uff0c\u8868\u793a\u5706\u5fc3\u70b9\u3002
                    - rs: \u5f62\u72b6\u4e3a (m,) \u7684 1D NumPy \u6570\u7ec4\u6216\u5355\u4e2a\u6d6e\u70b9\u6570\uff0c\u8868\u793a\u5bf9\u5e94\u5706\u7684\u534a\u5f84\u3002
                    - ax: Matplotlib \u5750\u6807\u8f74\u5bf9\u8c61\uff0c\u7528\u4e8e\u7ed8\u56fe\u3002
                """
                N = centers.shape[0]
                for i in range(N):
                    theta = np.arange(0, 2 * np.pi, 0.01)  # \u751f\u6210\u89d2\u5ea6\u6570\u7ec4
                    # \u8ba1\u7b97\u5706\u4e0a\u70b9\u7684\u5750\u6807
                    x = centers[i, 0] + rs[i] * np.cos(theta)
                    y = centers[i, 1] + rs[i] * np.sin(theta)
                    ax.plot(x, y, 'b-', alpha=0.1)  # \u7ed8\u5236\u5706\uff0c\u8bbe\u7f6e\u900f\u660e\u5ea6\u4e3a 0.1
            
            # \u521b\u5efa\u56fe\u5f62\u548c\u5750\u6807\u8f74
            fig = plt.figure()
            ax = fig.add_subplot(111)
            # \u7ed8\u5236\u70b9\u96c6
            ax.scatter(*zip(*points2d), s=4, c='k')  # \u4f7f\u7528\u9ed1\u8272\u6563\u70b9\u8868\u793a\u70b9\u96c6
            # \u7ed8\u5236\u8fb9\u754c\u8fb9
            for edge in edges:
                ax.plot(*zip(*edge), '-r')  # \u4f7f\u7528\u7ea2\u8272\u7ebf\u6bb5\u8868\u793a\u8fb9\u754c\u8fb9
            
            # \u5982\u679c\u63d0\u4f9b\u4e86\u5706\u5fc3\u548c\u534a\u5f84\uff0c\u5219\u7ed8\u5236\u5706
            if circle is not None and r is not None:
                if np.isscalar(r):
                    rs = np.full_like(circle[:, 0], r)  # \u5982\u679c r \u662f\u5355\u4e2a\u503c\uff0c\u5219\u6269\u5c55\u4e3a\u4e0e\u5706\u5fc3\u6570\u91cf\u76f8\u540c\u7684\u6570\u7ec4
                else:
                    rs = r
                plot_circle(circle, rs, ax)
            
            # \u663e\u793a\u56fe\u5f62
            plt.show()
        
        R = 1 / alpha
        pts = np.copy(points2d)
        tree = KDTree(pts, leaf_size=2)
        tri = scipy.spatial.Delaunay(pts)
        s = tri.simplices
        N = s.shape[0]
        i = 0
        edges = []
        centers = []
        while i <= N - 1:
            if s[i, 0] == -1:
                i = i + 1
                continue
            p3 = s[i]
            e1 = np.array([points2d[p3[0], :], points2d[p3[1], :]])
            e2 = np.array([points2d[p3[1], :], points2d[p3[2], :]])
            e3 = np.array([points2d[p3[0], :], points2d[p3[2], :]])
            e = [e1, e2, e3]
            for j in range(3):
                flag, center = edge_check_vaild(e[j], tree, R, err)
                if flag:
                    edges.append(e[j])
                    centers.append(center)
            nb = tri.neighbors[i]
            nb_valid = nb[nb != -1]
            #nb_valid_num = nb_valid.shape[0]
            #s[nb_valid] = -1
            i = i + 1
        
        concave_hulli_outer_points2d = np.concatenate(edges, axis=0)
        concave_hulli_outer_points2d = np.unique(concave_hulli_outer_points2d, axis=0) # \u4ee5\u884c\u770b\uff0c\u53bb\u9664\u91cd\u590d\u503c
        concave_hulli_outer_points2d = order_points2d(concave_hulli_outer_points2d, clockwise=True)
        if all(show): # \u5168\u4e3a\u771f
            show_edge(edges=edges, points2d=points2d,
                      circle=np.array(centers), r=np.ones(len(centers))/alpha)
            plt.plot(concave_hulli_outer_points2d[:,0],concave_hulli_outer_points2d[:,1])
        elif any(show): # \u4e0d\u5168\u4e3a\u5047
            show_edge(edges=edges, points2d=points2d)
            plt.plot(concave_hulli_outer_points2d[:,0],concave_hulli_outer_points2d[:,1])
        elif all(not showi for showi in show): # \u5168\u4e3a\u5047
            pass
        
        return concave_hulli_outer_points2d, centers
    
    def get_imagei_from_pixels2d(self, regioni_points, 
                                 image_path=r"examples/input.tif",
                                 pixel_num=10, count=0):
        """ \u5c06\u7ed9\u5b9a\u7684\u70b9\u96c6\u7ed8\u5236\u4e3a\u56fe\u50cf\uff0c\u5e76\u4fdd\u5b58\u5230\u6307\u5b9a\u8def\u5f84\u3002
        \u53c2\u6570:
            - regioni_points: \u70b9\u96c6\uff0c\u6bcf\u4e2a\u70b9\u662f\u4e00\u4e2a\u5305\u542b x \u548c y \u5750\u6807\u7684\u5143\u7ec4\u6216\u5217\u8868\u3002
            - image_path: \u56fe\u50cf\u6587\u4ef6\u7684\u4fdd\u5b58\u8def\u5f84\uff0c\u9ed8\u8ba4\u4e3a "examples/input.tif"\u3002
            - pixel_num: \u56fe\u50cf\u7684\u50cf\u7d20\u5927\u5c0f\uff0c\u9ed8\u8ba4\u4e3a 10\u3002
            - count: \u56fe\u50cf\u7684\u8ba1\u6570\u5668\uff0c\u7528\u4e8e\u751f\u6210\u552f\u4e00\u7684\u6587\u4ef6\u540d\uff0c\u9ed8\u8ba4\u4e3a 0\u3002
        \u793a\u4f8b:
            self.get_imagei_from_pixels2d(regioni_points, 
                                          image_path=r"examples/input.tif",
                                          pixel_num=10, count=0)
        """
        # \u83b7\u53d6\u6700\u5927\u548c\u6700\u5c0f\u50cf\u7d20\u5750\u6807
        min_x = min([x for x, y in regioni_points])  # \u6700\u5c0f x \u5750\u6807
        max_x = max([x for x, y in regioni_points])  # \u6700\u5927 x \u5750\u6807
        min_y = min([y for x, y in regioni_points])  # \u6700\u5c0f y \u5750\u6807
        max_y = max([y for x, y in regioni_points])  # \u6700\u5927 y \u5750\u6807
        # \u8ba1\u7b97\u56fe\u50cf\u5c3a\u5bf8
        width = max_x - min_x + 1  # \u56fe\u50cf\u5bbd\u5ea6
        height = max_y - min_y + 1  # \u56fe\u50cf\u9ad8\u5ea6
        # \u521b\u5efa\u7a7a\u767d\u56fe\u50cf\uff0c\u521d\u59cb\u5316\u4e3a\u767d\u8272
        image = np.ones((height + 10, width + 10), dtype=np.uint8) * 255  # \u521b\u5efa\u4e00\u4e2a\u767d\u8272\u7684\u56fe\u50cf\uff0c\u5927\u5c0f\u4e3a (height + 10, width + 10)
        # \u5c06\u8fd9\u4e9b\u50cf\u7d20\u5750\u6807\u8bbe\u7f6e\u4e3a\u9ed1\u8272
        for x, y in regioni_points:
            image[y - min_y + 5, x - min_x + 5] = 0  # \u5c06\u70b9\u96c6\u4e2d\u7684\u6bcf\u4e2a\u70b9\u8bbe\u7f6e\u4e3a\u9ed1\u8272
        
        # \u5bf9\u4e8c\u503c\u5316\u540e\u7684\u56fe\u50cf\u6267\u884c\u53cd\u8272\u53d8\u6362
        inverted_image = cv2.bitwise_not(image)  # \u5bf9\u56fe\u50cf\u8fdb\u884c\u53cd\u8272\u53d8\u6362\uff0c\u5c06\u767d\u8272\u53d8\u4e3a\u9ed1\u8272\uff0c\u9ed1\u8272\u53d8\u4e3a\u767d\u8272
        # \u663e\u793a\u56fe\u50cf
        # cv2.imshow('inverted_image', inverted_image)  # \u663e\u793a\u53cd\u8272\u540e\u7684\u56fe\u50cf
        # cv2.waitKey(0)  # \u7b49\u5f85\u7528\u6237\u6309\u952e\u4ee5\u5173\u95ed\u56fe\u50cf\u7a97\u53e3
        # cv2.destroyAllWindows()  # \u9500\u6bc1\u6240\u6709\u56fe\u50cf\u7a97\u53e3
        # \u4fdd\u5b58\u56fe\u50cf
        # \u8c03\u7528 modify_dirPath \u65b9\u6cd5\u65b0\u5efa\u5b50\u6587\u4ef6\u5939\uff08\u5047\u8bbe\u8be5\u65b9\u6cd5\u5df2\u5b9a\u4e49\uff09
        self.modify_dirPath(dirPath=image_path[:-4])
        # \u4f7f\u7528 OpenCV \u7684 imwrite \u51fd\u6570\u4fdd\u5b58\u56fe\u50cf\uff0c\u6587\u4ef6\u540d\u4e3a f'{pixel_num}-{count}.png'
        cv2.imwrite(f'{pixel_num}-{count}.png', inverted_image)
    
    def get_max_contouri_for_imagei(self, image_path=r'examples/input.tif', show=True):
        """\u8bfb\u53d6\u56fe\u50cf\uff0c\u8f6c\u6362\u4e3a\u7070\u5ea6\u56fe\u548c\u4e8c\u503c\u56fe\uff0c\u627e\u5230\u8f6e\u5ed3\u5e76\u7ed8\u5236\u51fa\u6765\u3002
            # https://blog.csdn.net/great_yzl/article/details/119807705
            # https://blog.csdn.net/weixin_43869605/article/details/119921444
            # https://wenku.csdn.net/column/49ucaqvd4k#:~:text=%E8%AF%A5%E5%87%BD%E6%95%B0%E4%BB%8E%E4%BA%8C%E5%80%BC%E5%9B%BE%E5%83%8F%E4%B8%AD%E6%8F%90%E5%8F%96%E8%BD%AE%E5%BB%93%EF%BC%8C%E8%BF%94%E5%9B%9E%E4%B8%80%E4%B8%AA%E8%BD%AE%E5%BB%93%E7%9A%84%E5%A4%9A%E7%BA%A7%E5%B5%8C%E5%A5%97%E5%88%97%E8%A1%A8%E3%80%82%20%E5%9C%A8Python%E4%B8%AD%EF%BC%8C%E5%AE%83%E7%9A%84%E5%9F%BA%E6%9C%AC%E8%B0%83%E7%94%A8%E6%A0%BC%E5%BC%8F%E6%98%AF%EF%BC%9A%20%60%60%60python%20contours%2C%20hierarchy%20%3D,cv2.findContours%20%28image%2C%20mode%2C%20method%29%20%60%60%60%20%E5%85%B6%E4%B8%AD%EF%BC%8C%60image%60%E6%98%AF%E4%BA%8C%E5%80%BC%E5%9B%BE%E5%83%8F%EF%BC%8C%60mode%60%E5%92%8C%60method%60%E5%88%86%E5%88%AB%E6%8E%A7%E5%88%B6%E8%BD%AE%E5%BB%93%E6%8F%90%E5%8F%96%E7%9A%84%E6%96%B9%E5%BC%8F%E5%92%8C%E7%BB%86%E5%8C%96%E6%96%B9%E5%BC%8F%E3%80%82
        \u53c2\u6570:
            - image_path: \u56fe\u50cf\u6587\u4ef6\u7684\u8def\u5f84\u3002
        \u8fd4\u56de:
            - max_contouri2d: \u56fe\u50cf\u4e2d\u68c0\u6d4b\u5230\u7684\u8f6e\u5ed3\u5217\u8868\u4e2d\u7684\u6700\u5927\u8f6e\u5ed3\u3002
        \u793a\u4f8b\uff1a
            max_contouri2d = self.get_max_contouri_for_imagei(image_path=r'examples/input.tif', show=True)
        """
        # \u8bfb\u53d6\u56fe\u50cf
        img = cv2.imread(filename=image_path)
        # cv2.imshow('ori_image', img)
        if img is None:
            raise FileNotFoundError(f"\u56fe\u50cf\u6587\u4ef6\u672a\u627e\u5230: {image_path}")
        
        # 1. \u5c06\u56fe\u50cf\u8f6c\u6362\u4e3a\u7070\u5ea6\u56fe
        gray_image = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
        # 2. \u5c06\u7070\u5ea6\u56fe\u8f6c\u6362\u4e3a\u4e8c\u503c\u56fe
        ret, binary_image = cv2.threshold(gray_image, 127, 255, cv2.THRESH_BINARY)
        # 3. \u6839\u636e\u4e8c\u503c\u56fe\u627e\u5230\u8f6e\u5ed3
        contours, hierarchy = cv2.findContours(binary_image, cv2.RETR_TREE, cv2.CHAIN_APPROX_NONE)
        # 4. \u5728\u539f\u59cb\u56fe\u50cf\u4e0a\u7ed8\u5236\u8f6e\u5ed3
        outline_image = cv2.drawContours(img, contours, -1, (0, 0, 255), 3)
        # \u7b49\u5f85\u7528\u6237\u6309\u952e\u4ee5\u5173\u95ed\u6240\u6709\u7a97\u53e3
        # cv2.imshow('gray_image', gray_image)
        if show:
            cv2.imshow('binary_image', binary_image)
            cv2.imshow('outline_image', outline_image)
            cv2.waitKey(0)
            # \u5173\u95ed\u6240\u6709\u6253\u5f00\u7684\u7a97\u53e3
            cv2.destroyAllWindows()
        
        cv2.imwrite(f'{image_path[:-4]}-outline1.png', outline_image)
        len_contours = [len(contouri) for contouri in contours]
        max_idx = len_contours.index(max(len_contours)) # \u627e\u5230\u6700\u5927\u8f6e\u5ed3\u7684\u7d22\u5f15
        """============\u8fd4\u56de\u68c0\u6d4b\u5230\u7684\u6240\u6709\u8f6e\u5ed3\u4e2d\u70b9\u6570\u6700\u591a\u7684\u8f6e\u5ed3\u7684\u70b9\u5750\u6807\uff01\uff01\uff01=============="""
        max_contouri = contours[max_idx] # \u5f62\u72b6\u4e3a(514, 1, 2)
        max_contouri2d = max_contouri.reshape(max_contouri.shape[0], 2)
        # \u8ba1\u7b97\u8f6e\u5ed3\u7684\u8d28\u5fc3
        M = cv2.moments(max_contouri)
        if M['m00'] != 0:
            cx = int(M['m10'] / M['m00'])
            cy = int(M['m01'] / M['m00'])
            print(f"\u8f6e\u5ed3\u8d28\u5fc3: ({cx:.2f}, {cy:.2f})")
        else:
            print("\u8f6e\u5ed3\u8d28\u5fc3: (0, 0)")
        
        print(f"\u8f6e\u5ed3\u9762\u79ef: {cv2.contourArea(max_contouri):.2f}")
        print(f"\u8f6e\u5ed3\u5468\u957f: {cv2.arcLength(max_contouri, True):.2f}")
        # print(f"\u8f6e\u5ed3\u77e9: {M}")
        max_contouri2d_closed = np.concatenate((max_contouri2d, max_contouri2d[0,:].reshape(1,2)), axis=0)
        plt.figure()
        # \u7ed8\u5236\u5916\u8f6e\u5ed3
        plt.plot(max_contouri2d_closed[:, 0], max_contouri2d_closed[:, 1])
        plt.show()
        plt.savefig(f"{image_path[:-4]}-outline2.png", dpi=300, bbox_inches='tight')
        return max_contouri2d
    
    def get_alphaShapei_for_points2d(self, points2d, alpha=0.1):
        """\u4f7f\u7528 Alpha Shape \u7b97\u6cd5\u63d0\u53d6\u70b9\u4e91\u7684\u8fb9\u754c\u8fb9\uff0c\u5e76\u8fdb\u884c\u53ef\u89c6\u5316\u3002
        \u53c2\u6570:
            - points2d: \u5f62\u72b6\u4e3a (n, 2) \u7684 2D NumPy \u6570\u7ec4\uff0c\u5176\u4e2d n \u662f\u70b9\u7684\u6570\u91cf\u3002
            - alpha: \u63a7\u5236 Alpha Shape \u7ec6\u8282\u7a0b\u5ea6\u7684\u6d6e\u70b9\u6570\u3002
        \u8fd4\u56de:
            - edges_p1p2: \u6709\u6548\u7684\u8fb9\u754c\u8fb9\u5217\u8868\uff0c\u6bcf\u4e2a\u8fb9\u662f\u4e00\u4e2a\u5305\u542b\u4e24\u4e2a\u70b9\u7684\u5143\u7ec4\u3002
        \u793a\u4f8b\uff1a
            np.random.seed(0)
            edges_p1p2 = self.get_alphaShapei_for_points2d(points2d=np.random.rand(100, 2), alpha=0.1)
        """
        # \u751f\u6210 Delaunay \u4e09\u89d2\u5256\u5206
        tri = scipy.spatial.Delaunay(points2d)
        # \u521d\u59cb\u5316\u4e00\u4e2a\u96c6\u5408\u6765\u5b58\u50a8\u6240\u6709\u4e09\u89d2\u5f62\u7684\u8fb9
        edges = set()
        # \u904d\u5386\u6240\u6709\u4e09\u89d2\u5f62\u7684\u8fb9
        for simplex in tri.simplices:
            for i in range(3):
                for j in range(i + 1, 3):
                    # \u5c06\u8fb9\u7684\u4e24\u4e2a\u7aef\u70b9\u6309\u5347\u5e8f\u6392\u5217\uff0c\u4ee5\u786e\u4fdd\u8fb9\u7684\u552f\u4e00\u6027
                    edge = tuple(sorted([simplex[i], simplex[j]]))
                    edges.add(edge)
        
        # \u6784\u9020 Alpha Shape
        edges_p1p2 = []
        for edge in edges:
            p1, p2 = points2d[edge[0]], points2d[edge[1]]
            # \u8ba1\u7b97\u8fb9\u7684\u4e2d\u70b9\u548c\u534a\u5f84
            midpoint = (p1 + p2) / 2
            radius = np.linalg.norm(p1 - p2) / 2
            # \u5224\u65ad\u8fb9\u662f\u5426\u5728 Alpha Shape \u5185
            if radius < alpha:
                edges_p1p2.append((p1, p2))
        
        # \u627e\u5230\u8fb9\u7684\u8282\u70b9\u6807\u7b7e\u5217\u8868
        count_list = []  # \u7528\u4e8e\u5b58\u50a8\u8282\u70b9\u6807\u7b7e\u7684\u5217\u8868
        edges_p1p2_label = np.zeros((len(edges_p1p2), 2))  # \u7528\u4e8e\u5b58\u50a8\u8fb9\u7684\u8282\u70b9\u6807\u7b7e\u7684\u6570\u7ec4
        n = 1  # \u8282\u70b9\u6807\u7b7e\u7684\u8ba1\u6570\u5668
        for i in range(len(edges_p1p2)):
            edgei_p1p2 = edges_p1p2[i]
            for j in range(len(edgei_p1p2)):
                # \u68c0\u67e5\u5f53\u524d\u8282\u70b9\u662f\u5426\u5df2\u7ecf\u5728 count_list \u4e2d
                is_in_list = any(np.array_equal(edgei_p1p2[j], arri) for arri in count_list)
                if is_in_list:
                    # \u5982\u679c\u8282\u70b9\u5df2\u7ecf\u5728 count_list \u4e2d\uff0c\u627e\u5230\u5176\u7d22\u5f15\u5e76\u8bbe\u7f6e\u6807\u7b7e
                    index = next((i for i, arr in enumerate(count_list) if np.array_equal(arr, edgei_p1p2[j])), None)
                    edges_p1p2_label[i, j] = index + 1
                else:
                    # \u5982\u679c\u8282\u70b9\u4e0d\u5728 count_list \u4e2d\uff0c\u8bbe\u7f6e\u65b0\u7684\u6807\u7b7e\u5e76\u6dfb\u52a0\u5230 count_list
                    edges_p1p2_label[i, j] = n
                    count_list.append(edgei_p1p2[j])
                    n += 1
        
        # \u7ed8\u5236\u70b9\u4e91\u548c Alpha Shape
        plt.figure()
        for edgei in edges_p1p2:
            # \u7ed8\u5236\u8fb9
            plt.plot([edgei[0][0], edgei[1][0]], [edgei[0][1], edgei[1][1]], 'k-', lw=1)
        
        # \u7ed8\u5236\u70b9\u4e91
        plt.scatter(points2d[:, 0], points2d[:, 1], c='r', s=10)
        # \u663e\u793a\u56fe\u5f62
        plt.show()
        return edges_p1p2
    
    def get_statistical_results_for_componenti(self, image_path=r"examples/input.tif"):
        image_path, dirPath = self.choiceFilePath(filePath=image_path)
        labels, stats, centroids, colored_img, imagei_pixels_XsYs_dict = self.get_connected_components_for_imagei(imagei=image_path)
        indexes = np.where((stats[:,4]>1) & (stats[:,4]<100))[0]
        pixel_nums = stats[:,4][indexes]
        plot_violinplot = self.plot_violinplot(fig=None, fig_size=(175, 90), location=(2, 3, 1), 
                                               save_name=f"{image_path[:-4]}-\u50cf\u7d20\u6570\uff08\u9762\u79ef\uff09\u5206\u5e03\u56fe-\u5c0f\u63d0\u7434\u56fe", 
                                               groups=[pixel_nums], 
                                               labels=['\u7ec4\u5206A'], 
                                               labelsx='\u7c7b\u522b', labelsy='\u4f53\u7d20\u6570')
        figi_hist = self.plot_hist(fig=None, fig_size=(175, 135), location1=(3, 3, 1), location2=(3, 3, 2), 
                                    save_name=f"{image_path[:-4]}-\u50cf\u7d20\u6570\uff08\u9762\u79ef\uff09\u5206\u5e03-\u76f4\u65b9\u56fe", 
                                    Xs=pixel_nums, 
                                    bins=10, cmap="tab20") #----------------------\u7ed8\u5236\u76f4\u65b9\u56fe\uff08\u7edf\u8ba1\u56fe\uff09
        figi_scatters_distribution1 = self.plot_sns_jointplot2d(fig=None, fig_size=(175, 90), location=(2, 3, 1), 
                                                                save_name=f"{image_path[:-4]}-\u7a7a\u95f4\u4f4d\u7f6e\u5206\u5e03\u56fe", kind = "reg", # reg, kde, hex
                                                                Xs=centroids[:,0][indexes], Ys=centroids[:,1][indexes], 
                                                                labelsx='x', labelsy='y')
        # plt.scatter(centroids[:,0][indexes], centroids[:,1][indexes], s=np.log(stats[:,4][indexes]))
        unique_values, occurrence_count = np.unique(stats[:,4][indexes], return_counts=True)
        figi, fit_infos = self.plot_fitting_lines(fig=None, fig_size = (175, 135), location=(3, 3, 1),
                                                  save_name=f"{image_path[:-4]}-\u50cf\u7d20\u6570\u5bf9\u6570-\u51fa\u73b0\u6b21\u6570\u5bf9\u6570\uff08\u5206\u5f62\u7ef4\u6570\uff09", 
                                                  Xs0 = np.log(unique_values), Ys0 = np.log(occurrence_count),
                                                  fit_funcs = [self.axb_func],
                                                  labelsx = 'size', labelsy = 'num')
        figi, fit_infos = self.plot_fitting_lines(fig=None, fig_size = (175, 135), location=(3, 3, 1),
                                                  save_name=f"{image_path[:-4]}-\u50cf\u7d20\u6570-\u51fa\u73b0\u6b21\u6570\u56fe", 
                                                  Xs0 = unique_values, Ys0 = occurrence_count,
                                                  fit_funcs = [self.powerlaw_func],
                                                  labelsx = 'size', labelsy = 'num')
    
    def get_hulls_for_componenti(self, image_path=r"examples/input.tif", pixel_num=10):
        """\u7ed8\u5236\u56fe\u50cf\u4e2d\u6bcf\u4e2a\u8fde\u901a\u533a\u57df\u7684\u51f8\u5305\uff0c\u5e76\u53ea\u5bf9\u5305\u542b\u6307\u5b9a\u50cf\u7d20\u6570\u91cf\u7684\u533a\u57df\u8fdb\u884c\u5f62\u6001\u5206\u6790\u3002
        \u53c2\u6570:
            - image_path: \u8f93\u5165\u56fe\u50cf\u7684\u8def\u5f84\uff0c\u9ed8\u8ba4\u4e3a "examples/input.tif"\u3002
            - pixel_num: \u8981\u8fdb\u884c\u5f62\u6001\u5206\u6790\u7684\u8fde\u901a\u533a\u57df\u7684\u50cf\u7d20\u6570\u91cf\uff0c\u9ed8\u8ba4\u4e3a 10\u3002
        \u8fd4\u56de:
            - labels: \u8fde\u901a\u533a\u57df\u7684\u6807\u7b7e\u6570\u7ec4\u3002
            - stats: \u8fde\u901a\u533a\u57df\u7684\u7edf\u8ba1\u4fe1\u606f\u6570\u7ec4\u3002
        """
        # \u9009\u62e9\u56fe\u50cf\u6587\u4ef6\u8def\u5f84
        image_path, dirPath = self.choiceFilePath(filePath=image_path)
        # \u83b7\u53d6\u56fe\u50cf\u7684\u8fde\u901a\u533a\u57df\u4fe1\u606f\uff0c\u5305\u62ec\u6807\u7b7e\u3001\u7edf\u8ba1\u4fe1\u606f\u3001\u8d28\u5fc3\u3001\u5f69\u8272\u56fe\u50cf\u548c\u6bcf\u4e2a\u533a\u57df\u7684\u50cf\u7d20\u5750\u6807
        labels, stats, centroids, colored_img, imagei_pixels_XsYs_dict = self.get_connected_components_for_imagei(imagei=image_path)
        # \u627e\u5230\u5305\u542b\u6307\u5b9a\u50cf\u7d20\u6570\u91cf\u7684\u533a\u57df\u7684\u7d22\u5f15
        indexes = np.where(stats[:, 4] == pixel_num)
        # \u5982\u679c\u627e\u5230\u7b26\u5408\u6761\u4ef6\u7684\u533a\u57df
        if len(indexes[0]) > 0:
            print(f"\u7b26\u5408\u6761\u4ef6\u7684\u533a\u57df\u6709\uff1a{len(indexes[0])}\u4e2a")
            count = 0  # \u7528\u4e8e\u8ba1\u6570\u7684\u53d8\u91cf
            # \u904d\u5386\u6bcf\u4e2a\u8fde\u901a\u533a\u57df
            for keyi, valuei in imagei_pixels_XsYs_dict.items():
                # \u53ea\u5bf9\u5305\u542b\u6307\u5b9a\u50cf\u7d20\u6570\u91cf\u7684\u533a\u57df\u8fdb\u884c\u5f62\u6001\u5206\u6790
                if len(valuei) == pixel_num:
                    # \u83b7\u53d6\u5f53\u524d\u533a\u57df\u7684\u50cf\u7d20\u4f4d\u7f6e
                    regioni_pixels_XsYs = valuei
                    # \u8ba1\u7b97\u5f53\u524d\u533a\u57df\u7684\u6240\u6709\u50cf\u7d20\u7684\u5de6\u4e0a\u8282\u70b9\u3001\u53f3\u4e0a\u8282\u70b9\u3001\u5de6\u4e0b\u8282\u70b9\u548c\u53f3\u4e0b\u8282\u70b9\u7684\u5750\u6807
                    regioni_points0 = regioni_pixels_XsYs + np.array([0, 0])  # \u5de6\u4e0a\u8282\u70b9
                    regioni_points1 = regioni_pixels_XsYs + np.array([0, 1])  # \u53f3\u4e0a\u8282\u70b9
                    regioni_points2 = regioni_pixels_XsYs + np.array([1, 0])  # \u5de6\u4e0b\u8282\u70b9
                    regioni_points3 = regioni_pixels_XsYs + np.array([1, 1])  # \u53f3\u4e0b\u8282\u70b9
                    # \u5c06\u6240\u6709\u8282\u70b9\u7684\u5750\u6807\u8fde\u63a5\u6210\u4e00\u4e2a\u6570\u7ec4
                    regioni_points = np.concatenate((regioni_points0, 
                                                     regioni_points1,
                                                     regioni_points2,
                                                     regioni_points3), axis=0)
                    # \u63d0\u53d6\u67d0\u4e8c\u503c\u56fe\uff08\u767d\u8272\u4e3a\u7279\u5f81\uff0c\u9ed1\u8272\u4e3a\u80cc\u666f\uff09\u7684\u6700\u5927\u8f6e\u5ed3
                    self.get_imagei_from_pixels2d(regioni_points, 
                                                  image_path=image_path,
                                                  pixel_num=pixel_num, count=count)
                    image_path_1 = f'{image_path[:-4]}-{pixel_num}-{count}.png'
                    max_contouri2d = self.get_max_contouri_for_imagei(image_path=image_path_1)
                    # \u8ba1\u7b97\u5f53\u524d\u533a\u57df\u7684\u51f8\u5305\uff0c\u5e76\u663e\u793a\u7ed3\u679c
                    convex_hulli, convex_hulli_points2d = self.get_convex_hulli_for_points2d(points2d=regioni_points, show=True)
                    # \u8ba1\u7b97\u5f53\u524d\u533a\u57df\u7684\u51f9\u5305\uff0c\u5e76\u663e\u793a\u7ed3\u679c
                    concave_hulli_outer_points2d, centers = self.get_concave_hulli_for_points2d(points2d=regioni_points, alpha=1e-5, 
                                                                                                err=1e-4, show=[True, False])
                    # \u589e\u52a0\u8ba1\u6570\u5668
                    count += 1
                    print(count)
                    # \u5982\u679c\u5df2\u7ecf\u5904\u7406\u4e86\u8d85\u8fc720\u4e2a\u533a\u57df\uff0c\u5219\u9000\u51fa\u5faa\u73af
                    if count > 20:
                        break
        else:
            # \u5982\u679c\u6ca1\u6709\u627e\u5230\u7b26\u5408\u6761\u4ef6\u7684\u533a\u57df
            print(f"\u7b26\u5408\u6761\u4ef6\u7684\u533a\u57df\u6709\uff1a{len(indexes[0])}\u4e2a")
        
        # \u8fd4\u56de\u8fde\u901a\u533a\u57df\u7684\u6807\u7b7e\u548c\u7edf\u8ba1\u4fe1\u606f
        return labels, stats, regioni_points
    
    def cal_imagei_features(self, image_path=r'examples/input.tif'):
        """\u8ba1\u7b97\u56fe\u50cf\u7684\u7070\u5ea6\u5171\u751f\u77e9\u9635\uff08GLCM\uff09\u7279\u5f81\u3002
            https://blog.csdn.net/lovebyz/article/details/84032927
            https://zhuanlan.zhihu.com/p/1925251687175664190
            https://blog.csdn.net/youcans/article/details/125693533
            https://zhuanlan.zhihu.com/p/483234319
            https://www.oryoy.com/news/ji-yu-python-de-hui-du-gong-sheng-ju-zhen-glcm-tu-xiang-wen-li-te-zheng-ti-qu-yu-shi-xian.html
        \u53c2\u6570:
            - image_path: \u8f93\u5165\u56fe\u50cf\u7684\u8def\u5f84\uff0c\u9ed8\u8ba4\u4e3a "examples/input.tif"\u3002
        \u8fd4\u56de:
            - \u63d0\u53d6\u7684 GLCM \u7279\u5f81\u503c\u3002
        \u793a\u4f8b\uff1a
            self.cal_imagei_features(image_path=r'examples/input.tif')
        """
        def get_glcmi(image, distance=1, angle=0):
            """\u8ba1\u7b97\u7070\u5ea6\u5171\u751f\u77e9\u9635\uff08GLCM\uff09\u3002
            \u53c2\u6570:
                - image: \u7070\u5ea6\u56fe\u50cf\u3002
                - distance: \u50cf\u7d20\u5bf9\u4e4b\u95f4\u7684\u8ddd\u79bb\uff0c\u9ed8\u8ba4\u4e3a1\u3002
                - angle: \u50cf\u7d20\u5bf9\u4e4b\u95f4\u7684\u65b9\u5411\u89d2\u5ea6\uff08\u5f27\u5ea6\uff09\uff0c\u9ed8\u8ba4\u4e3a0\u3002
            \u8fd4\u56de:
                - glcmi: \u7070\u5ea6\u5171\u751f\u77e9\u9635\u3002
            """
            h, w = image.shape  # \u83b7\u53d6\u56fe\u50cf\u7684\u9ad8\u5ea6\u548c\u5bbd\u5ea6
            glcmi = np.zeros((256, 256))  # \u521d\u59cb\u5316\u7070\u5ea6\u5171\u751f\u77e9\u9635
            # \u904d\u5386\u56fe\u50cf\u4e2d\u7684\u6bcf\u4e2a\u50cf\u7d20
            for i in range(h - distance):
                for j in range(w - distance):
                    p1 = image[i, j]  # \u83b7\u53d6\u5f53\u524d\u50cf\u7d20\u7684\u7070\u5ea6\u503c
                    p2 = image[int(i + distance * np.cos(angle)), int(j + distance * np.sin(angle))]  # \u83b7\u53d6\u8ddd\u79bb\u4e3adistance\uff0c\u89d2\u5ea6\u4e3aangle\u7684\u50cf\u7d20\u7684\u7070\u5ea6\u503c
                    glcmi[p1, p2] += 1  # \u66f4\u65b0\u7070\u5ea6\u5171\u751f\u77e9\u9635
            
            # \u5f52\u4e00\u5316\u7070\u5ea6\u5171\u751f\u77e9\u9635
            glcmi = glcmi / np.sum(glcmi)
            return glcmi
        
        # \u8bfb\u53d6\u56fe\u50cf\u5e76\u8f6c\u6362\u4e3a\u7070\u5ea6\u56fe
        # image_path = r'examples/input.tif'
        image = cv2.imread(image_path, 0)
        # \u8ba1\u7b97 GLCM
        distances = [1]  # \u5b9a\u4e49\u50cf\u7d20\u5bf9\u4e4b\u95f4\u7684\u8ddd\u79bb
        angles = [0, np.pi/4, np.pi/2, 3*np.pi/4]  # \u5b9a\u4e49\u50cf\u7d20\u5bf9\u4e4b\u95f4\u7684\u65b9\u5411\u89d2\u5ea6
        glcms = []  # \u5b58\u50a8\u8ba1\u7b97\u5f97\u5230\u7684GLCM
        for distance in distances:
            for angle in angles:
                glcmi = get_glcmi(image, distance, angle)  # \u8ba1\u7b97GLCM
                glcms.append(glcmi)  # \u5c06\u8ba1\u7b97\u5f97\u5230\u7684GLCM\u6dfb\u52a0\u5230\u5217\u8868\u4e2d
        
        # \u63d0\u53d6 GLCM \u7279\u5f81
        features = []  # \u5b58\u50a8\u63d0\u53d6\u5230\u7684\u7279\u5f81
        for glcmi in glcms:
            contrast = np.sum((glcmi * (np.arange(256)[:, None] - np.arange(256))**2))  # \u8ba1\u7b97\u5bf9\u6bd4\u5ea6
            dissimilarity = np.sum((glcmi * np.abs(np.arange(256)[:, None] - np.arange(256))))  # \u8ba1\u7b97\u4e0d\u76f8\u4f3c\u5ea6
            homogeneity = np.sum((glcmi / (1 + np.abs(np.arange(256)[:, None] - np.arange(256)))))  # \u8ba1\u7b97\u540c\u8d28\u6027
            energy = np.sum(glcmi**2)  # \u8ba1\u7b97\u80fd\u91cf
            correlation = np.sum((glcmi * (np.arange(256)[:, None] - np.mean(glcmi)) * (np.arange(256) - np.mean(glcmi))[None, :]))  # \u8ba1\u7b97\u76f8\u5173\u6027
            features.append([contrast, dissimilarity, homogeneity, energy, correlation])  # \u5c06\u63d0\u53d6\u5230\u7684\u7279\u5f81\u6dfb\u52a0\u5230\u5217\u8868\u4e2d
        
        # \u8f93\u51fa\u7279\u5f81\u503c
        for i, feature in enumerate(features):
            print(f'Distance: {distances[i // len(angles)]}, Angle: {angles[i % len(angles)] * 180 / np.pi}')  # \u8f93\u51fa\u8ddd\u79bb\u548c\u89d2\u5ea6
            print(f'Contrast: {feature[0]}, Dissimilarity: {feature[1]}, Homogeneity: {feature[2]}, Energy: {feature[3]}, Correlation: {feature[4]}')  # \u8f93\u51fa\u7279\u5f81\u503c
            print()
    
    #%%===\u56fe\u50cf\u88c2\u7f1d\u4fe1\u606f\u63d0\u53d6---\u4ec5\u9002\u7528\u88c2\u9699
    #%%%===\u6d4b\u8bd5\u8fc7\u7a0b\u672a\u4f7f\u7528\u51fd\u6570
    def get_linei_paras(self, points2d_12=np.array([[2, 4], [6, 8]])):
        """\u6839\u636e\u7ebf\u6bb5\u7684\u4e24\u4e2a\u70b9\u7ec4\u6210\u7684 NumPy \u6570\u7ec4\uff0c\u6c42\u5176\u76f4\u7ebf\u53c2\u6570
        \u53c2\u6570\uff1a
            - points2d_12: \u7ebf\u6bb5\u7684\u4e24\u4e2a\u70b9\u7684 NumPy \u6570\u7ec4\uff0c\u5f62\u72b6\u4e3a (2, 2)\u3002
        \u8fd4\u56de: 
            \u7ebf\u6bb5\u7684\u76f4\u7ebf\u53c2\u6570\uff0c\u5f62\u5f0f\u4e3a [a, b, c]\uff0c\u8868\u793a\u76f4\u7ebf\u65b9\u7a0b ax + by + c = 0\u3002
        \u629b\u51fa:
            ValueError: \u5982\u679c\u8f93\u5165\u70b9\u6570\u7ec4\u5f62\u72b6\u4e0d\u6b63\u786e
        \u793a\u4f8b\uff1a
            [a, b, c] = self.get_linei_paras(points2d_12=np.array([[2, 4], [6, 8]]))
        """
        # \u68c0\u67e5\u8f93\u5165\u6570\u7ec4\u7684\u5f62\u72b6
        if points2d_12.shape != (2, 2):
            raise ValueError("\u8f93\u5165\u6570\u7ec4\u5fc5\u987b\u662f\u5f62\u72b6\u4e3a (2, 2) \u7684 NumPy \u6570\u7ec4")
        
        # \u63d0\u53d6\u70b9\u5750\u6807
        x1, y1 = points2d_12[0]
        x2, y2 = points2d_12[1]
        # \u5904\u7406\u7279\u6b8a\u60c5\u51b5\uff1a\u5782\u76f4\u7ebf
        if np.isclose(x1, x2):
            return [1, 0, -x1]
        
        # \u8ba1\u7b97\u76f4\u7ebf\u53c2\u6570
        a = y1 - y2
        b = x2 - x1
        c = x1 * y2 - x2 * y1
        # \u5f52\u4e00\u5316\u53c2\u6570\uff0c\u4f7f a \u4e3a\u6b63
        if a < 0:
            a, b, c = -a, -b, -c
        
        return [a, b, c]
    
    def get_midpoint_tangent_linei2d_paras(self, points2d_12=np.array([[2, 4], [6, 8]])):
        """\u6839\u636e\u7ebf\u6bb5\u7684\u4e24\u4e2a\u70b9\u7ec4\u6210\u7684 NumPy \u6570\u7ec4\uff0c\u6c42\u5176\u4e2d\u70b9\u5207\u7ebf\u7684\u76f4\u7ebf\u53c2\u6570
        \u53c2\u6570\uff1a
            - points2d_12: \u7ebf\u6bb5\u7684\u4e24\u4e2a\u70b9\u7684 NumPy \u6570\u7ec4\uff0c\u5f62\u72b6\u4e3a (2, 2)\u3002
        \u8fd4\u56de: 
            \u4e2d\u70b9\u5207\u7ebf\u7684\u76f4\u7ebf\u53c2\u6570\uff0c\u5f62\u5f0f\u4e3a [a, b, c]\uff0c\u8868\u793a\u76f4\u7ebf\u65b9\u7a0b ax + by + c = 0\u3002
        \u629b\u51fa:
            ValueError: \u8f93\u5165\u70b9\u6570\u7ec4\u5f62\u72b6\u4e0d\u6b63\u786e
        \u793a\u4f8b\uff1a
            [a, b, c] = self.get_midpoint_tangent_linei2d_paras(points2d_12=np.array([[2, 4], [6, 8]]))
        """
        # \u8f93\u5165\u9a8c\u8bc1
        if points2d_12.shape != (2, 2):
            raise ValueError("\u8f93\u5165\u6570\u7ec4\u5fc5\u987b\u662f\u5f62\u72b6\u4e3a (2, 2) \u7684 NumPy \u6570\u7ec4")
        
        # \u8ba1\u7b97\u7ebf\u6bb5\u7684\u4e2d\u70b9
        x_m, y_m = np.mean(points2d_12, axis=0)
        # \u8ba1\u7b97\u7ebf\u6bb5\u7684\u659c\u7387\uff0c\u5904\u7406\u7279\u6b8a\u60c5\u51b5
        try:
            k = (points2d_12[1, 1] - points2d_12[0, 1]) / (points2d_12[1, 0] - points2d_12[0, 0])
        except ZeroDivisionError:
            # \u5782\u76f4\u7ebf\u6bb5\u60c5\u51b5
            return [1, 0, -x_m]
        
        # \u5782\u76f4\u5207\u7ebf\u659c\u7387
        k_perpendicular = -1 / k if k != 0 else float('inf')
        # \u8ba1\u7b97\u4e2d\u70b9\u5207\u7ebf\u7684\u76f4\u7ebf\u53c2\u6570
        if k_perpendicular == float('inf'):
            # \u6c34\u5e73\u5207\u7ebf
            return [0, 1, -y_m]
        else:
            # \u4e00\u822c\u60c5\u51b5
            a = -k_perpendicular
            b = 1
            c = -b * y_m - a * x_m
            return [a, b, c]
    
    def transform_points2d_to_new_coordinate_system(self, original_points2d, 
                                                    line1_paras, line2_paras, 
                                                    show=True):
        """\u5c06\u70b9\u4ece\u539f\u59cb\u5750\u6807\u7cfb\u8f6c\u6362\u5230\u7531\u4e24\u6761\u5782\u76f4\u76f4\u7ebf\u5b9a\u4e49\u7684\u65b0\u5750\u6807\u7cfb\u3002
        \u53c2\u6570:
            - original_points2d: numpy\u6570\u7ec4\uff0c\u5f62\u72b6\u4e3a(n, 2)\u6216(n, 3)\uff0c\u8868\u793a\u539f\u59cb\u5750\u6807\u7cfb\u4e2d\u7684\u70b9
            -line1_paras: \u5217\u8868[a, b, c]\uff0c\u8868\u793a\u7b2c\u4e00\u6761\u76f4\u7ebf\u65b9\u7a0bax + by + c = 0\uff0c\u5c06\u4f5c\u4e3a\u65b0\u5750\u6807\u7cfb\u7684y\u8f74
            line2_paras: \u5217\u8868[a, b, c]\uff0c\u8868\u793a\u7b2c\u4e8c\u6761\u76f4\u7ebf\u65b9\u7a0bax + by + c = 0\uff0c\u5c06\u4f5c\u4e3a\u65b0\u5750\u6807\u7cfb\u7684x\u8f74
        \u8fd4\u56de:
            numpy\u6570\u7ec4\uff0c\u5f62\u72b6\u4e0eoriginal_points2d\u76f8\u540c\uff0c\u8868\u793a\u65b0\u5750\u6807\u7cfb\u4e2d\u7684\u70b9
        \u629b\u51fa:
            ValueError: \u5982\u679c\u4e24\u6761\u76f4\u7ebf\u4e0d\u5782\u76f4\u6216\u53c2\u6570\u65e0\u6548
        \u793a\u4f8b:
            >>> original_points2d = np.array([[1, 2], [3, 4], [5, 6]])
            >>> line1_paras = [1, 1, 0]  # x + y = 0
            >>> line2_paras = [1, -1, 0]  # x - y = 0
            >>> transform_points2d_to_new_coordinate_system(original_points2d, line1_paras, line2_paras)
        """
        # \u68c0\u67e5\u8f93\u5165
        if not isinstance(original_points2d, np.ndarray):
            original_points2d = np.array(original_points2d)
        
        # \u63d0\u53d6\u76f4\u7ebf\u53c2\u6570
        a1, b1, c1 = line1_paras
        a2, b2, c2 = line2_paras
        # \u68c0\u67e5\u76f4\u7ebf\u662f\u5426\u5782\u76f4 (a1*a2 + b1*b2 = 0)
        if not np.isclose(a1*a2 + b1*b2, 0):
            raise ValueError("\u8f93\u5165\u7684\u4e24\u6761\u76f4\u7ebf\u4e0d\u5782\u76f4")
        
        # \u8ba1\u7b97\u539f\u70b9\uff08\u4e24\u6761\u76f4\u7ebf\u7684\u4ea4\u70b9\uff09
        det = a1*b2 - a2*b1
        if np.isclose(det, 0):
            raise ValueError("\u4e24\u6761\u76f4\u7ebf\u5e73\u884c\u6216\u91cd\u5408\uff0c\u65e0\u6cd5\u786e\u5b9a\u4ea4\u70b9")
        
        origin_x = (b1*c2 - b2*c1) / det
        origin_y = (a2*c1 - a1*c2) / det
        origin = np.array([origin_x, origin_y])
        # \u8ba1\u7b97\u65b0\u5750\u6807\u7cfb\u7684\u57fa\u5411\u91cf
        # y\u8f74\u65b9\u5411\u5411\u91cf (\u5782\u76f4\u4e8e\u76f4\u7ebf1\u7684\u6cd5\u5411\u91cf)
        y_axis = np.array([-b1, a1])
        y_axis = y_axis / np.linalg.norm(y_axis)  # \u5355\u4f4d\u5316
        # x\u8f74\u65b9\u5411\u5411\u91cf (\u5782\u76f4\u4e8e\u76f4\u7ebf2\u7684\u6cd5\u5411\u91cf)
        x_axis = np.array([-b2, a2])
        x_axis = x_axis / np.linalg.norm(x_axis)  # \u5355\u4f4d\u5316
        # \u521b\u5efa\u65cb\u8f6c\u77e9\u9635
        rotation_matrix = np.vstack((x_axis, y_axis)).T
        # \u8f6c\u6362\u70b9\u5230\u65b0\u5750\u6807\u7cfb
        if original_points2d.shape[1] == 2:
            transformed_points2d = np.dot(original_points2d - origin, rotation_matrix)
        elif original_points2d.shape[1] == 3:
            # \u5982\u679c\u662f3D\u70b9\uff0c\u53ea\u8f6c\u6362xy\u5e73\u9762
            transformed_xy = np.dot(original_points2d[:, :2] - origin, rotation_matrix)
            transformed_points2d = np.column_stack((transformed_xy, original_points2d[:, 2]))
        else:
            raise ValueError("\u70b9\u7684\u7ef4\u5ea6\u5fc5\u987b\u662f2\u62163")
        
        if show:
            fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(12, 5))
            # \u7ed8\u5236\u539f\u59cb\u5750\u6807\u7cfb\u4e2d\u7684\u70b9\u548c\u76f4\u7ebf
            # ax1.scatter(original_points2d[:, 0], original_points2d[:, 1], c='blue', label='\u539f\u59cb\u70b9')
            ax1.plot(original_points2d[:, 0], original_points2d[:, 1], c='blue', label='\u539f\u59cb\u70b9')
            # \u8ba1\u7b97\u76f4\u7ebf\u7684\u4ea4\u70b9\uff08\u65b0\u5750\u6807\u7cfb\u7684\u539f\u70b9\uff09
            a1, b1, c1 = line1_paras
            a2, b2, c2 = line2_paras
            det = a1*b2 - a2*b1
            origin_x = (b1*c2 - b2*c1) / det
            origin_y = (a2*c1 - a1*c2) / det
            # \u7ed8\u5236\u76f4\u7ebf
            x_min, x_max = ax1.get_xlim()
            y_min, y_max = ax1.get_ylim()
            # \u786e\u4fdd\u7ed8\u56fe\u8303\u56f4\u8db3\u591f\u5927
            all_x = np.append(original_points2d[:, 0], [origin_x])
            all_y = np.append(original_points2d[:, 1], [origin_y])
            x_min, x_max = min(all_x) - 1, max(all_x) + 1
            y_min, y_max = min(all_y) - 1, max(all_y) + 1
            # \u7ed8\u5236\u76f4\u7ebf1
            if b1 != 0:
                x = np.linspace(x_min, x_max, 100)
                y = (-a1*x - c1) / b1
                ax1.plot(x, y, 'r-', label='\u76f4\u7ebf1 (\u65b0y\u8f74)')
            else:
                y = np.linspace(y_min, y_max, 100)
                x = np.full_like(y, -c1/a1)
                ax1.plot(x, y, 'r-', label='\u76f4\u7ebf1 (\u65b0y\u8f74)')
            
            # \u7ed8\u5236\u76f4\u7ebf2
            if b2 != 0:
                x = np.linspace(x_min, x_max, 100)
                y = (-a2*x - c2) / b2
                ax1.plot(x, y, 'g-', label='\u76f4\u7ebf2 (\u65b0x\u8f74)')
            else:
                y = np.linspace(y_min, y_max, 100)
                x = np.full_like(y, -c2/a2)
                ax1.plot(x, y, 'g-', label='\u76f4\u7ebf2 (\u65b0x\u8f74)')
            
            # \u7ed8\u5236\u539f\u70b9
            ax1.plot(origin_x, origin_y, 'ko', markersize=8, label='\u65b0\u5750\u6807\u7cfb\u539f\u70b9')
            ax1.set_xlim(x_min, x_max)
            ax1.set_ylim(y_min, y_max)
            ax1.set_title('\u539f\u59cb\u5750\u6807\u7cfb')
            ax1.set_xlabel('X')
            ax1.set_ylabel('Y')
            ax1.grid(True)
            ax1.legend()
            # \u7ed8\u5236\u65b0\u5750\u6807\u7cfb\u4e2d\u7684\u70b9
            # ax2.scatter(transformed_points[:, 0], transformed_points[:, 1], c='blue', label='\u8f6c\u6362\u540e\u7684\u70b9')
            ax2.plot(transformed_points2d[:, 0], transformed_points2d[:, 1], c='blue', label='\u8f6c\u6362\u540e\u7684\u70b9')
            ax2.axhline(y=0, color='g', linestyle='-', label='\u65b0x\u8f74')
            ax2.axvline(x=0, color='r', linestyle='-', label='\u65b0y\u8f74')
            ax2.plot(0, 0, 'ko', markersize=8, label='\u539f\u70b9')
            # \u8bbe\u7f6e\u5408\u9002\u7684\u7ed8\u56fe\u8303\u56f4
            max_range = max(np.max(np.abs(transformed_points2d[:, 0])), np.max(np.abs(transformed_points2d[:, 1]))) * 1.2
            ax2.set_xlim(-max_range, max_range)
            ax2.set_ylim(-max_range, max_range)
            ax2.set_title('\u65b0\u5750\u6807\u7cfb')
            ax2.set_xlabel('X\'')
            ax2.set_ylabel('Y\'')
            ax2.grid(True)
            ax2.legend()
            plt.tight_layout()
            plt.show()
        
        return transformed_points2d
    
    #%%%===\u5229\u7528cv2\u83b7\u53d6\u88c2\u7f1d\u50cf\u7d20\u7fa4\u5bf9\u5e94\u7684\u5916\u8f6e\u5ed3\u7ebf\u548c\u4e2d\u8f74\u7ebf
    def VThin(self, image, array):
        """\u5782\u76f4\u7ec6\u5316\u51fd\u6570\u3002
        \u53c2\u6570:
            - image (numpy.ndarray): \u8f93\u5165\u56fe\u50cf\u3002
            - array (list): \u7ec6\u5316\u6570\u7ec4\u3002
        \u8fd4\u56de:
            - numpy.ndarray: \u7ec6\u5316\u540e\u7684\u56fe\u50cf\u3002
        \u793a\u4f8b\uff1a
            image = self.VThin(image, array)
        """
        rows, cols = image.shape
        NEXT = 1
        for i in range(rows):
            for j in range(1, cols - 1):  # \u907f\u514d\u8fb9\u754c\u7d22\u5f15\u9519\u8bef
                if NEXT == 0:
                    NEXT = 1
                else:
                    M = image[i, j - 1] + image[i, j] + image[i, j + 1]
                    if image[i, j] == 0 and M != 0:
                        a = [0] * 9
                        for k in range(3):
                            for l in range(3):
                                x = i - 1 + k
                                y = j - 1 + l
                                if 0 <= x < rows and 0 <= y < cols and image[x, y] == 255:
                                    a[k * 3 + l] = 1
                        sum_val = a[0] * 1 + a[1] * 2 + a[2] * 4 + a[3] * 8 + a[5] * 16 + a[6] * 32 + a[7] * 64 + a[8] * 128
                        image[i, j] = array[sum_val] * 255
                        if array[sum_val] == 1:
                            NEXT = 0
        return image
    
    def HThin(self, image, array):
        """\u6c34\u5e73\u7ec6\u5316\u51fd\u6570\u3002
        \u53c2\u6570:
            - image (numpy.ndarray): \u8f93\u5165\u56fe\u50cf\u3002
            - array (list): \u7ec6\u5316\u6570\u7ec4\u3002
        \u8fd4\u56de:
            - numpy.ndarray: \u7ec6\u5316\u540e\u7684\u56fe\u50cf\u3002
        \u793a\u4f8b\uff1a
            image = self.HThin(image, array)
        """
        rows, cols = image.shape
        NEXT = 1
        for j in range(cols):
            for i in range(1, rows - 1):  # \u907f\u514d\u8fb9\u754c\u7d22\u5f15\u9519\u8bef
                if NEXT == 0:
                    NEXT = 1
                else:
                    M = image[i - 1, j] + image[i, j] + image[i + 1, j]
                    if image[i, j] == 0 and M != 0:
                        a = [0] * 9
                        for k in range(3):
                            for l in range(3):
                                x = i - 1 + k
                                y = j - 1 + l
                                if 0 <= x < rows and 0 <= y < cols and image[x, y] == 255:
                                    a[k * 3 + l] = 1
                        sum_val = a[0] * 1 + a[1] * 2 + a[2] * 4 + a[3] * 8 + a[5] * 16 + a[6] * 32 + a[7] * 64 + a[8] * 128
                        image[i, j] = array[sum_val] * 255
                        if array[sum_val] == 1:
                            NEXT = 0
        return image
    
    def get_refined_img0255(self, img, times=3):
        """\u5bf9\u56fe\u50cf\u8fdb\u884c\u7ec6\u5316\u5904\u7406\u3002
        \u53c2\u6570:
            -img (numpy.ndarray): \u8f93\u5165\u7684\u7070\u5ea6\u56fe\u50cf\u3002
        \u8fd4\u56de:
            -numpy.ndarray: \u7ec6\u5316\u540e\u7684\u56fe\u50cf\u3002
        """
        # \u5b9a\u4e49\u7ec6\u5316\u6570\u7ec4
        array = [0, 0, 1, 1, 0, 0, 1, 1, 1, 1, 0, 1, 1, 1, 0, 1,
                 1, 1, 0, 0, 1, 1, 1, 1, 0, 0, 0, 0, 0, 0, 0, 1,
                 0, 0, 1, 1, 0, 0, 1, 1, 1, 1, 0, 1, 1, 1, 0, 1,
                 1, 1, 0, 0, 1, 1, 1, 1, 0, 0, 0, 0, 0, 0, 0, 1,
                 1, 1, 0, 0, 1, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0,
                 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0,
                 1, 1, 0, 0, 1, 1, 0, 0, 1, 1, 0, 1, 1, 1, 0, 1,
                 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0,
                 0, 0, 1, 1, 0, 0, 1, 1, 1, 1, 0, 1, 1, 1, 0, 1,
                 1, 1, 0, 0, 1, 1, 1, 1, 0, 0, 0, 0, 0, 0, 0, 1,
                 0, 0, 1, 1, 0, 0, 1, 1, 1, 1, 0, 1, 1, 1, 0, 1,
                 1, 1, 0, 0, 1, 1, 1, 1, 0, 0, 0, 0, 0, 0, 0, 0,
                 1, 1, 0, 0, 1, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0,
                 1, 1, 0, 0, 1, 1, 1, 1, 0, 0, 0, 0, 0, 0, 0, 0,
                 1, 1, 0, 0, 1, 1, 0, 0, 1, 1, 0, 1, 1, 1, 0, 0,
                 1, 1, 0, 0, 1, 1, 1, 0, 1, 1, 0, 0, 1, 0, 0, 0]
        # \u81ea\u9002\u5e94\u9608\u503c\u5904\u7406
        Xihua = cv2.adaptiveThreshold(img, 255, cv2.ADAPTIVE_THRESH_GAUSSIAN_C, cv2.THRESH_BINARY, 99, 5)
        # \u8fdb\u884c\u5782\u76f4\u548c\u6c34\u5e73\u7ec6\u5316
        for timei in range(times):
            Xihua = self.VThin(Xihua, array)
            Xihua = self.HThin(Xihua, array)
            print(f"\u7ec6\u5316\u7b2c{timei}\u6b21")
            cv2.imshow(f'xihua\Xihua-{timei}', Xihua)
            cv2.imwrite(f'xihua\Xihua-{timei}.png', Xihua)
        
        return Xihua
    
    def get_refined_img01(self, imagei, times=3, show=True):
        """\u5f97\u5230\u7ec6\u5316\u540e\u76840-1\u56fe\u50cf\u77e9\u9635\u3002
        \u53c2\u6570:
            - img (numpy.ndarray): \u8f93\u5165\u7684\u7070\u5ea6\u56fe\u50cf\u3002
        \u8fd4\u56de:
            - numpy.ndarray: \u7ec6\u5316\u540e\u76840-1\u56fe\u50cf\u77e9\u9635\u3002
        \u793a\u4f8b\uff1a
            refined_img0255, refined_img01 = self.get_refined_img01(imagei, times=3, show=True)
        """
        if isinstance(imagei, str):
            # \u5982\u679c\u672a\u6307\u5b9a\u6587\u4ef6\u8def\u5f84\uff0c\u5219\u8c03\u7528\u9009\u62e9\u6587\u4ef6\u5bf9\u8bdd\u6846
            image_path, dirPath = self.choiceFilePath(filePath=imagei)
            # \u8bfb\u53d6\u7070\u5ea6\u56fe\u50cf
            imagei = cv2.imread(image_path, 0)
        else:
            imagei = imagei
        
        if times>0:
            # \u5bf9\u56fe\u50cf\u8fdb\u884c\u7ec6\u5316\u5904\u7406
            refined_img0255 = self.get_refined_img0255(imagei, times=times)
            refined_img0255 = cv2.bitwise_not(refined_img0255)
            # \u5c06\u7ec6\u5316\u540e\u7684\u56fe\u50cf\u8f6c\u6362\u4e3a0-1\u77e9\u9635
            # refined_img01 = cv2.cvtColor(refined_img01, cv2.COLOR_BGR2GRAY) # \u76f4\u63a5\u56fe\u50cf\u7070\u5ea6\u5316/\u6241\u5e73\u5316
            # refined_img01 = cv2.adaptiveThreshold(refined_img01, 1, 
            #                                       cv2.ADAPTIVE_THRESH_MEAN_C, 
            #                                       cv2.THRESH_BINARY, 11, 2)
            # refined_img01 = 1-refined_img01 # cv2\u83b7\u5f97\u7684\u77e9\u9635\u4e2d0\u548c1\u4e00\u5b9a\u8981\u68c0\u67e5
            refined_img01 = np.where(refined_img0255 > 0.9999, 0, 1)
        else:
            _, binary = cv2.threshold(imagei, 200, 255, cv2.THRESH_BINARY_INV)
            binary[binary == 255] = 1
            refined_img0255 = skimage.morphology.skeletonize(binary)
            refined_img0255 = refined_img0255.astype(np.uint8) * 255
            refined_img01 = refined_img0255/255 # np.where(refined_img0255==255, 1, 0)
        
        if show:
            cv2.imshow("refined_img0255", cv2.bitwise_not(refined_img0255))
            cv2.imwrite(f"refined_{times}.png", cv2.bitwise_not(refined_img0255))
            cv2.waitKey(0)
            cv2.destroyAllWindows()
        
        return refined_img0255, refined_img01
    
    def get_outer_inner_contours_for_clusteri_pixels2d(self, clusteri_pixels2d, 
                                                       min_num=3, show=True):
        """\u4ece\u7ed9\u5b9a\u7684\u4e8c\u7ef4\u50cf\u7d20\u70b9\u7c07\u4e2d\u83b7\u53d6\u5916\u8f6e\u5ed3\u548c\u5185\u8f6e\u5ed3\uff08\u6216\u4e2d\u8f74\u7ebf\uff09\u3002
        \u53c2\u6570:
            - self: \u7c7b\u7684\u5b9e\u4f8b\uff0c\u7528\u4e8e\u8c03\u7528\u7c7b\u7684\u65b9\u6cd5\u3002
            - clusteri_pixels2d: \u4e8c\u7ef4\u50cf\u7d20\u70b9\u7c07\u7684NumPy\u6570\u7ec4\u3002
            - min_num: \u6700\u5c0f\u50cf\u7d20\u70b9\u6570\u91cf\uff0c\u5982\u679c\u50cf\u7d20\u70b9\u6570\u91cf\u5c0f\u4e8e\u8be5\u503c\uff0c\u5219\u4e0d\u8fdb\u884c\u5904\u7406\u3002
            - show: \u662f\u5426\u663e\u793a\u7ed3\u679c\u56fe\u50cf\u3002
        \u8fd4\u56de:
            - \u5982\u679c\u50cf\u7d20\u70b9\u6570\u91cf\u5927\u4e8e\u6216\u7b49\u4e8emin_num\uff0c\u8fd4\u56de\u56db\u4e2aNumPy\u6570\u7ec4\uff1a
                - outer_contours_points2d: \u5916\u8f6e\u5ed3\u7684\u4e8c\u7ef4\u50cf\u7d20\u70b9\u3002
                - outer_contours_lines2d: \u5916\u8f6e\u5ed3\u7684\u7ebf\u6bb5\u70b9\u3002
                - inner_contours_points2d: \u5185\u8f6e\u5ed3\u7684\u4e8c\u7ef4\u50cf\u7d20\u70b9\u3002
                - inner_contours_lines2d: \u5185\u8f6e\u5ed3\u7684\u7ebf\u6bb5\u70b9\u3002
            - \u5982\u679c\u50cf\u7d20\u70b9\u6570\u91cf\u5c0f\u4e8emin_num\uff0c\u8fd4\u56de\u56db\u4e2aFalse\u3002
        \u793a\u4f8b\uff1a
            res_list = self.get_outer_inner_contours_for_clusteri_pixels2d(clusteri_pixels2d, 
                                                                           min_num=3, show=True)
            outer_contours_points2d, outer_contours_lines2d, inner_contours_points2d, inner_contours_lines2d = res_list
        """
        def get_contours_lines_points(contours):
            """\u4ece\u7ed9\u5b9a\u7684\u8f6e\u5ed3\u5217\u8868\u4e2d\u83b7\u53d6\u6240\u6709\u8f6e\u5ed3\u7684\u5fae\u89c2\u7ebf\u6bb5\u548c\u50cf\u7d20\u70b9\uff0c\u5e76\u8ba1\u7b97\u5176\u9762\u79ef\u548c\u5468\u957f\u6bd4\u3002
            \u53c2\u6570\uff1a
                - contours: \u8f6e\u5ed3\u5217\u8868\uff0c\u901a\u5e38\u7531 `cv2.findContours` \u51fd\u6570\u8fd4\u56de\u3002
            \u8fd4\u56de: 
                - \u5982\u679c\u8f6e\u5ed3\u5217\u8868\u4e0d\u4e3a\u7a7a\uff0c\u8fd4\u56de\u4e24\u4e2aNumPy\u6570\u7ec4\uff1a
                    - contours_points_np: \u6240\u6709\u8f6e\u5ed3\u7684\u4e8c\u7ef4\u50cf\u7d20\u70b9\u3002
                    - contours_lines_np: \u6240\u6709\u8f6e\u5ed3\u7684\u7ebf\u6bb5\u70b9\u3002
                - \u5982\u679c\u8f6e\u5ed3\u5217\u8868\u4e3a\u7a7a\uff0c\u8fd4\u56de\u4e24\u4e2aFalse\u3002
            \u793a\u4f8b\uff1a
                contours = cv2.findContours(binary_image, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_NONE)[0]
                contours = (np.array([[[2, 0]],[[1, 1]],[[1, 2]],[[1, 1]]], dtype=np.int32),)
                contours_points_np, contours_lines_np = get_contours_lines_points(contours)
            """
            # \u68c0\u67e5\u8f6e\u5ed3\u5217\u8868\u662f\u5426\u4e3a\u7a7a
            if len(contours) > 0:
                # print(f"\u8be5\u8fde\u901a\u57df\u5916\u8f6e\u5ed3\u6570\u4e3a\uff1a{len(contours)}")
                contours_points_np = np.empty((0, 2))  # \u7528\u4e8e\u5b58\u50a8\u6240\u6709\u8f6e\u5ed3\u7684\u4e8c\u7ef4\u50cf\u7d20\u70b9
                contours_lines_np = np.empty((0, 4))   # \u7528\u4e8e\u5b58\u50a8\u6240\u6709\u8f6e\u5ed3\u7684\u7ebf\u6bb5\u70b9
                for contouri in contours:
                    # contouri_area = cv2.contourArea(contouri)  # \u7b2ci\u4e2a\u8f6e\u5ed3\u7684\u9762\u79ef\uff0c\u53ef\u80fd\u4e3a0
                    # contouri_arcL = cv2.arcLength(contouri, True) # \u7b2ci\u4e2a\u8f6e\u5ed3\u7684\u5468\u957f
                    # \u5c06\u8f6e\u5ed3\u7684\u70b9\u4ece\u5f62\u72b6\u4e3a(N, 1, 2)\u7684\u6570\u7ec4\u8f6c\u6362\u4e3a\u5f62\u72b6\u4e3a(N, 2)\u7684\u6570\u7ec4
                    contouri_points2d = contouri.reshape((contouri.shape[0], contouri.shape[2]))
                    # \u5c06\u5f53\u524d\u8f6e\u5ed3\u7684\u70b9\u6dfb\u52a0\u5230\u6240\u6709\u8f6e\u5ed3\u7684\u70b9\u5217\u8868\u4e2d
                    contours_points_np = np.concatenate((contours_points_np, contouri_points2d), axis=0)
                    # \u83b7\u53d6\u5f53\u524d\u8f6e\u5ed3\u7684\u7ebf\u6bb5\u70b9\uff0c\u901a\u8fc7\u8fde\u63a5\u76f8\u90bb\u70b9\u5f97\u5230\uff0c\u6ce8\u610f\uff1a\u9700\u8981\u8865\u5145\u5c3e\u9996\u70b9\u7ebf\u6bb5\u6210\u95ed\u5408\u8f6e\u5ed3
                    contouri_lines2d = np.concatenate((np.flip(contouri_points2d[:-1], axis=1), 
                                                       np.flip(contouri_points2d[1:], axis=1)), axis=1)
                    # print(f"contouri={contouri}\
                    #       contouri_lines2d={contouri_lines2d}")
                    if contouri_lines2d.shape[0]>0:
                        contouri_lines2d = np.concatenate((contouri_lines2d, 
                                                           np.array([[contouri_lines2d[-1,2],contouri_lines2d[-1,3],
                                                                      contouri_lines2d[0,0],contouri_lines2d[0,1]]])), axis=0) # IndexError: index -1 is out of bounds for axis 0 with size 0
                        # \u5c06\u5f53\u524d\u8f6e\u5ed3\u7684\u7ebf\u6bb5\u70b9\u6dfb\u52a0\u5230\u6240\u6709\u8f6e\u5ed3\u7684\u7ebf\u6bb5\u70b9\u5217\u8868\u4e2d
                        contours_lines_np = np.concatenate((contours_lines_np, contouri_lines2d), axis=0)
                
                """\u6570\u5b57\u56fe\u50cf\u7684\u50cf\u7d20\u5750\u6807\u7c7b\u578b\u4e3aint32"""
                # \u5c06\u6240\u6709\u8f6e\u5ed3\u7684\u70b9\u548c\u7ebf\u6bb5\u70b9\u7684\u7c7b\u578b\u8f6c\u6362\u4e3aint32
                contours_points_np = contours_points_np.astype(np.int32)
                contours_lines_np = contours_lines_np.astype(np.int32)
                """\u5fc5\u8981\u65f6\uff0c\u4ea4\u6362\u7b2c\u4e00\u5217\u548c\u7b2c\u4e8c\u5217"""
                contours_points_np = np.flip(contours_points_np, axis=1)
                return contours_points_np, contours_lines_np
            else:
                # \u5982\u679c\u8f6e\u5ed3\u5217\u8868\u4e3a\u7a7a\uff0c\u8fd4\u56de\u4e24\u4e2aFalse
                return False, False
        
        # \u5982\u679c\u6570\u7ec4\u884c\u6570\u5c0f\u4e8emin_num\uff0c\u5219\u4e0d\u8fdb\u884c\u5904\u7406
        if clusteri_pixels2d.shape[0] >= min_num:
            """================================\u83b7\u53d6\u5916\u8f6e\u5ed3==========================="""
            # \u7531\u7b2ci\u7c07\u7684\u50cf\u7d20\u70b9\u6784\u9020\u4e8c\u503c\u56fe
            binary_imagei0255_all = self.get_binary_imagei0255_from_pixels2di(pixels2di=clusteri_pixels2d)
            # \u4f7f\u7528cv2.findContours\u83b7\u53d6\u5916\u8f6e\u5ed3\u548c\u5c42\u6b21\u7ed3\u6784
            outer_contours, outer_hierarchy = cv2.findContours(image=binary_imagei0255_all, 
                                                               mode=cv2.RETR_TREE, 
                                                               method=cv2.CHAIN_APPROX_NONE)
            # \u83b7\u53d6\u5916\u8f6e\u5ed3\u7684\u70b9\u548c\u7ebf\u6bb5
            outer_contours_points2d, outer_contours_lines2d = get_contours_lines_points(contours=outer_contours)
            """============================\u83b7\u53d6\u5185\u8f6e\u5ed3/\u4e2d\u8f74\u7ebf========================"""
            # \u590d\u5236\u4e8c\u503c\u56fe\uff0c\u5c06\u767d\u8272\u50cf\u7d20\u503c\u8bbe\u7f6e\u4e3a1
            binary_imagei01_all = copy.deepcopy(binary_imagei0255_all)
            binary_imagei01_all[binary_imagei01_all == 255] = 1
            # \u83b7\u53d6\u56fe\u50cf\u7684\u9aa8\u67b6\u2192\u5c06\u9aa8\u67b6\u56fe\u50cf\u8f6c\u6362\u4e3auint8\u7c7b\u578b\uff0c\u5e76\u4e58\u4ee5255
            skeleton = skimage.morphology.skeletonize(binary_imagei01_all, 
                                                      method="zhang")
            # skeleton, distance = skimage.morphology.medial_axis(binary_imagei01_all, return_distance=True)
            """{'zhang', 'lee'}
                Zhang \u7684\u7b97\u6cd56\u4ec5\u9002\u7528\u4e8e 2D \u56fe\u50cf\uff0c\u662f 2D \u56fe\u50cf\u7684\u9ed8\u8ba4\u7b97\u6cd5\u3002
                Lee \u7684\u7b97\u6cd56\u9002\u7528\u4e8e 2D \u6216 3D \u56fe\u50cf\uff0c\u662f 3D \u56fe\u50cf\u7684\u9ed8\u8ba4\u7b97\u6cd5\u3002"""
            skeleton = skeleton.astype(np.uint8) * 255
            # \u83b7\u53d6\u4e2d\u8f74\u7ebf\u7684\u50cf\u7d20\u70b9
            pixels2d_inner = np.array(np.where(skeleton==255)).T # \u4e2d\u8f74\u7ebf
            # \u7531\u50cf\u7d20\u70b9\u6784\u9020\u4e8c\u503c\u56fe
            binary_imagei0255_inner = self.get_binary_imagei0255_from_pixels2di(pixels2di=pixels2d_inner)
            # \u4f7f\u7528connectedComponentsWithoutMask\u65b9\u6cd5
            num_labels, labels = cv2.connectedComponents(binary_imagei0255_inner, connectivity=8)
            # \u51cf1\u662f\u56e0\u4e3a\u80cc\u666f\u901a\u5e38\u88ab\u6807\u8bb0\u4e3a0
            print(f"\u9664\u5f00\u80cc\u666f\u7684\u9aa8\u67b6\u8fde\u901a\u57df\u4e2a\u6570\u4e3a\uff1a{num_labels-1}")
            # \u4f7f\u7528cv2.findContours\u83b7\u53d6\u5916\u8f6e\u5ed3\u548c\u5c42\u6b21\u7ed3\u6784
            inner_contours, inner_hierarchy = cv2.findContours(image=binary_imagei0255_inner, 
                                                               mode=cv2.RETR_TREE, 
                                                               method=cv2.CHAIN_APPROX_NONE)
            # \u83b7\u53d6\u5185\u8f6e\u5ed3\u7684\u70b9\u548c\u7ebf\u6bb5
            inner_contours_points2d, inner_contours_lines2d = get_contours_lines_points(contours=inner_contours)
            if show: # \u663e\u793a\u50cf\u7d20\u70b9\uff08\u9ec4\uff09\u3001\u5916\u8f6e\u5ed3(\u7ea2)\u3001\u4e2d\u8f74\u7ebf\u7684\u56fe\u50cf\uff08\u84dd\uff09
                figi = self.plot_binary_imagei_from_pixels2di(figi=None, figi_size=(175, 175), location=(2, 2, 1), 
                                                              save_name="1-2\u3001\u5355\u8fde\u901a\u57df\u88c2\u7f1d\u6216\u88c2\u7eb9\u70b9\u53ca\u5176\u5916\u8f6e\u5ed3\u548c\u4e2d\u8f74\u7ebf\u793a\u610f\u56fe", 
                                                              pixels2di=clusteri_pixels2d)
                axi = figi.axes[-1]
                # \u83b7\u53d6\u56fe\u50cf\u7684\u6a2a\u7eb5\u8f74\u8303\u56f4
                x_min, x_max = axi.get_xlim()
                y_min, y_max = axi.get_ylim()
                max_dxdy = max(x_max-x_min, y_max-y_min)
                # \u7ed8\u5236\u7ebf\u6bb5\uff0c\u5e76\u6dfb\u52a0\u7bad\u5934\u8868\u793a\u65b9\u5411
                for linei in outer_contours_lines2d[:,:]:
                    figi.axes[-1].quiver(linei[1], linei[0], linei[3]-linei[1], linei[2]-linei[0], 
                                         angles='xy', scale_units='xy', scale=1, color="r", 
                                         width=max(0.1/max_dxdy, 0.01)) # \u5bbd\u5ea6\u6700\u5c0f\u8bbe\u7f6e\u4e3a0.01\uff0c\u907f\u514d\u53ef\u89c6\u5316\u65e0\u7528
                
                figi = self.plot_binary_imagei_from_pixels2di(figi=figi, figi_size=(175, 175), location=(2, 2, 2), 
                                                              save_name="1-2\u3001\u5355\u8fde\u901a\u57df\u88c2\u7f1d\u6216\u88c2\u7eb9\u70b9\u53ca\u5176\u5916\u8f6e\u5ed3\u548c\u4e2d\u8f74\u7ebf\u793a\u610f\u56fe", 
                                                              pixels2di=clusteri_pixels2d)
                axi = figi.axes[-1]
                # \u83b7\u53d6\u56fe\u50cf\u7684\u6a2a\u7eb5\u8f74\u8303\u56f4
                x_min, x_max = axi.get_xlim()
                y_min, y_max = axi.get_ylim()
                max_dxdy = max(x_max-x_min, y_max-y_min)
                # \u7ed8\u5236\u7ebf\u6bb5\uff0c\u5e76\u6dfb\u52a0\u7bad\u5934\u8868\u793a\u65b9\u5411
                for linei in inner_contours_lines2d[:,:]:
                    figi.axes[-1].quiver(linei[1], linei[0], linei[3]-linei[1], linei[2]-linei[0], 
                                         angles='xy', scale_units='xy', scale=1, color="b", 
                                         width=max(0.1/max_dxdy, 0.01)) # \u5bbd\u5ea6\u6700\u5c0f\u8bbe\u7f6e\u4e3a0.01\uff0c\u907f\u514d\u53ef\u89c6\u5316\u65e0\u7528
                
                figi = self.plot_binary_imagei_from_pixels2di(figi=figi, figi_size=(175, 175), location=(2, 2, 3), 
                                                              save_name="3\u3001\u786e\u8ba4\u662f\u50cf\u7d20\u70b9\u7fa4\u662f\u5426\u4e3a\u5355\u8fde\u901a\u7684\u793a\u610f\u56fe", 
                                                              pixels2di=outer_contours_points2d)
                figi = self.plot_binary_imagei_from_pixels2di(figi=figi, figi_size=(175, 175), location=(2, 2, 4), 
                                                              save_name="3\u3001\u786e\u8ba4\u662f\u50cf\u7d20\u70b9\u7fa4\u662f\u5426\u4e3a\u5355\u8fde\u901a\u7684\u793a\u610f\u56fe", 
                                                              pixels2di=inner_contours_points2d)
                # self.display_multiple_images(images=[binary_imagei0255_all, binary_imagei0255_inner])
                # cv2.imwrite("binary_imagei0255_inner.png", binary_imagei0255_inner)
                # 880,133; 133,880, 133,880, 
            return outer_contours_points2d, outer_contours_lines2d, inner_contours_points2d, inner_contours_lines2d
        else:
            return False, False, False, False
    
    #%%%===\u57fa\u4e8e\u4e2d\u8f74\u7ebf\uff0c\u5229\u7528\u679a\u4e3e\u6cd5\u533a\u5206\u4ea4\u70b9\u7aef\u70b9\uff0c\u8fed\u4ee3\u5206\u79bb\u5404\u88c2\u7eb9\u7ebf\u70b9
    def remove_points2d1_from_points2d2(self, points2d1=np.array([[881, 133]]), 
                                        points2d2=np.array([[881, 133],[876, 142],[876, 142],[882, 135]])):
        """\u4ece `points2d2` \u6570\u7ec4\u4e2d\u79fb\u9664 `points2d1` \u4e2d\u7684\u70b9\uff0c\u5e76\u5220\u9664\u91cd\u590d\u7684\u70b9\u3002
        \u53c2\u6570:
            points2d1 (numpy.ndarray): \u5305\u542b\u7aef\u70b9\u7684\u4e8c\u7ef4\u6570\u7ec4\u3002
            points2d2 (numpy.ndarray): \u5305\u542b\u6240\u6709\u70b9\u7684\u4e8c\u7ef4\u6570\u7ec4\u3002
        \u8fd4\u56de:
            numpy.ndarray: \u66f4\u65b0\u540e\u7684 `points2d2` \u6570\u7ec4\uff0c\u4e0d\u5305\u542b `points2d1` \u4e2d\u7684\u70b9\uff0c\u4e14\u6ca1\u6709\u91cd\u590d\u884c\u3002
        \u793a\u4f8b\uff1a
            self.remove_points2d1_from_points2d2(points2d1=np.array([[881, 133]]), 
                                                 points2d2=np.array([[881, 133],[876, 142],[876, 142],[882, 135]]))
            self.remove_points2d1_from_points2d2(points2d1=None, 
                                                 points2d2=np.array([[881, 133],[876, 142],[876, 142],[882, 135]]))
        """
        if isinstance(points2d1, np.ndarray) and points2d1.ndim==2 and points2d1.shape[0]>0:
            # \u521d\u59cb\u5316\u4e00\u4e2a\u7a7a\u5217\u8868\uff0c\u7528\u4e8e\u5b58\u50a8\u8981\u5220\u9664\u7684\u70b9\u7684\u7d22\u5f15
            indices_to_remove = []
            # \u904d\u5386 `points2d1` \u4e2d\u7684\u6bcf\u4e2a\u7aef\u70b9
            for points2d1_i in points2d1:
                # \u627e\u5230 `points2d2` \u4e2d\u4e0e\u5f53\u524d\u7aef\u70b9\u5339\u914d\u7684\u884c\u7684\u7d22\u5f15
                matching_rows = np.where(np.all(points2d2 == points2d1_i, axis=1))[0]
                # \u5c06\u5339\u914d\u884c\u7684\u7d22\u5f15\u6dfb\u52a0\u5230 `indices_to_remove` \u5217\u8868\u4e2d
                indices_to_remove.extend(matching_rows)
            
            # \u4f7f\u7528 `np.delete` \u5220\u9664 `points2d2` \u4e2d\u7d22\u5f15\u5728 `indices_to_remove` \u4e2d\u7684\u884c
            points2d2 = np.delete(points2d2, indices_to_remove, axis=0)
            # print(f"\u5220\u9664\u5bf9\u6bd4\u70b9\u6570\uff1a{-len(indices_to_remove)}")
        
        # \u4f7f\u7528 `np.unique` \u5220\u9664 `points2d2` \u4e2d\u7684\u91cd\u590d\u884c
        updated_points2d2 = np.unique(points2d2, axis=0)
        # \u8fd4\u56de\u66f4\u65b0\u540e\u7684 `points2d2` \u6570\u7ec4
        # print(f"\u5220\u9664\u91cd\u590d\u70b9\u6570\uff1a{len(updated_points2d2)-len(points2d2)}")
        return updated_points2d2
    
    def get_nearest_point2d_by_scipy_kdtree(self, points2d=np.array([(1, 2), (3, 4), (5, 6)]), 
                                            target_point2d=np.array([[2, 3]])):
        """\u4f7f\u7528 Scipy \u7684 KDTree \u627e\u5230\u70b9\u7fa4\u4e2d\u4e0e\u7ed9\u5b9a1\u4e2a\u76ee\u6807\u70b9\u6700\u8fd1\u76841\u4e2a\u70b9\u3002
        \u53c2\u6570:
            - points2d (numpy.ndarray): \u70b9\u7fa4\uff0c\u6bcf\u4e2a\u70b9\u7531\u4e8c\u7ef4\u5750\u6807\u8868\u793a\uff0c\u5f62\u72b6\u4e3a (n, 2)\u3002
            - target_point2d (numpy.ndarray): \u76ee\u6807\u70b9\u7fa4\uff0c\u6bcf\u4e2a\u76ee\u6807\u70b9\u7531\u4e8c\u7ef4\u5750\u6807\u8868\u793a\uff0c\u5f62\u72b6\u4e3a (m, 2)\u3002
        \u8fd4\u56de:
            numpy.ndarray: \u6bcf\u4e2a\u76ee\u6807\u70b9\u5bf9\u5e94\u7684\u6700\u8fd1\u90bb\u70b9\uff0c\u5f62\u72b6\u4e3a (m, 2)\u3002
        \u793a\u4f8b:
            nearest_point2d = self.get_nearest_point2d_by_scipy_kdtree(points2d=np.array([(1, 2), (3, 4), (5, 6)]), 
                                                                       target_point2d=np.array([[3, 4]]))
        """
        # \u4f7f\u7528 Scipy \u7684 KDTree \u7c7b\u521b\u5efa\u4e00\u4e2a KD \u6811
        kdtree = scipy.spatial.KDTree(points2d)
        # \u67e5\u8be2\u6bcf\u4e2a\u76ee\u6807\u70b9\u5728 KD \u6811\u4e2d\u7684\u6700\u8fd1\u90bb\u70b9
        distances, indices = kdtree.query(target_point2d, k=1)
        # \u6839\u636e\u7d22\u5f15\u63d0\u53d6\u4e0e\u6bcf\u4e2a\u76ee\u6807\u70b9\u6700\u8fd1\u7684\u70b9
        nearest_point2d = points2d[indices]
        # print("\u4e0e\u76ee\u6807\u70b9\u8ddd\u79bb\u6700\u8fd1\u7684\u70b9\uff1a", nearest_point2d)
        return nearest_point2d
    
    def get_close_points2d_within_distance_by_scipy_kdtree(self, points2d=np.array([[1, 1], [1, 2], [1, 3]]), 
                                                           target_point2d=np.array([[1, 2]]), 
                                                           distance_range=[0, 1.5]):
        """\u4f7f\u7528 Scipy \u7684 KDTree \u627e\u5230\u70b9\u7fa4\u4e2d\u4e0e\u76ee\u6807\u70b9\u8ddd\u79bb\u5728 distance_range \u8303\u56f4\u5185\u7684\u591a\u4e2a\u70b9\u3002
        \u53c2\u6570:
            - points2d (numpy.ndarray): \u70b9\u7fa4\uff0c\u6bcf\u4e2a\u70b9\u7531\u4e8c\u7ef4\u5750\u6807\u8868\u793a (N, 2)\u3002
            - target_point2d (numpy.ndarray): \u76ee\u6807\u70b9\uff0c\u5927\u5c0f\u5fc5\u987b\u4e3a (1, 2)\u3002
            - distance_range (tuple): \u8ddd\u79bb\u8303\u56f4\uff1a[distance_range[0], distance_range[1]]\uff0c\u5de6\u53f3\u5747\u5305\u542b
        \u8fd4\u56de:
            numpy.ndarray: \u4e0e\u76ee\u6807\u70b9\u8ddd\u79bb\u5728 distance_range[0] \u5230 distance_range[1] \u4e4b\u95f4\u7684\u70b9\u3002
                - 0\u4e2a\u70b9array([], dtype=float64)                                # shape = (0,)
                - 1\u4e2a\u70b9array([[1, 3]])                                         # shape = (1, 2)
                - \u591a\u4e2a\u70b9array([[1, 4],[1, 3]])                                 # shape = (2, 2)
        \u629b\u51fa:
            ValueError: \u5982\u679c\u8f93\u5165\u6570\u7ec4\u7684\u7ef4\u5ea6\u4e0d\u7b26\u5408\u8981\u6c42\uff0c\u6216\u8005\u8ddd\u79bb\u8303\u56f4\u4e0d\u6b63\u786e\u3002
        \u793a\u4f8b\uff1a
            get_close_points2d_within_distance_by_scipy_kdtree(points2d=np.array([[1, 2], [1, 3], [1, 4]]), 
                                                               target_point2d=np.array([[1, 2]]), 
                                                               distance_range=[0, 0])
            get_close_points2d_within_distance_by_scipy_kdtree(points2d=np.array([[1, 2], [1, 3], [1, 4]]), 
                                                               target_point2d=np.array([[1, 2]]), 
                                                               distance_range=[0, 2])
            get_close_points2d_within_distance_by_scipy_kdtree(points2d=np.array([[1, 2], [1, 3], [1, 4]]), 
                                                               target_point2d=np.array([[1, 2]]), 
                                                               distance_range=[0.1, 0.9])
        """
        # \u4f7f\u7528 Scipy \u7684 KDTree \u7c7b\u521b\u5efa\u4e00\u4e2a KD \u6811
        kdtree = scipy.spatial.KDTree(points2d)
        # \u67e5\u8be2\u76ee\u6807\u70b9\u5728 KD \u6811\u4e2d\u7684\u8ddd\u79bb\u5728 distance_range \u8303\u56f4\u5185\u7684\u70b9
        target_point = target_point2d[0]
        indices = kdtree.query_ball_point(target_point, distance_range[1])
        close_points2d = np.array([points2d[i] for i in indices if np.linalg.norm(points2d[i] - target_point) >= distance_range[0]])
        # print(f"\u4e0e\u76ee\u6807\u70b9{target_point2d}\u8ddd\u79bb\u5728", [distance_range[0], distance_range[1]], "\u8303\u56f4\u5185\u7684\u70b9:", close_points2d)
        return close_points2d
    
    def get_nonzero_close_points2d(self, source_points2d=np.array([(1, 2), (3, 4), (5, 6)]), 
                                   target_point2d=np.array([2, 3]), 
                                   min_distance=0.0, max_distance=1.5):
        """\u5728\u4e8c\u7ef4\u70b9\u7fa4\u4e2d\u67e5\u627e\u8ddd\u79bb\u76ee\u6807\u70b9\u5728\u6307\u5b9a\u8303\u56f4\u5185\u7684\u70b9
        \u529f\u80fd:
            - \u627e\u51fasource_points2d\u4e2d\u4e0etarget_point2d\u8ddd\u79bb\u5c0f\u4e8e\u7b49\u4e8emax_distance\u7684\u70b9
        \u53c2\u6570:
            - source_points2d (np.ndarray): \u6e90\u70b9\u7fa4\u4e8c\u7ef4\u6570\u7ec4 
            - target_point2d (np.ndarray): \u76ee\u6807\u70b9\u5750\u6807
            - min_distance (float, \u53ef\u9009): \u6700\u5c0f\u8ddd\u79bb\u9608\u503c,\u9ed8\u8ba4\u4e3a>0
            - max_distance (float, \u53ef\u9009): \u6700\u5927\u8ddd\u79bb\u9608\u503c,\u9ed8\u8ba4\u4e3a<=1
        \u8fd4\u56de:
            - np.ndarray: \u6ee1\u8db3\u8ddd\u79bb\u6761\u4ef6\u7684\u70b9\u96c6
        \u629b\u51fa:
            - ValueError: \u8f93\u5165\u6570\u7ec4\u7ef4\u5ea6\u4e0d\u5339\u914d\u65f6
        \u793a\u4f8b:
            close_points2d = self.get_nonzero_close_points2d(source_points2d=np.array([(1, 2), (3, 4), (5, 6)]), 
                                                             target_point2d=np.array([2, 3]), 
                                                             min_distance=0.0, max_distance=1.5)
            array([[1, 2], [3, 4]])
        """
        # \u8ba1\u7b97\u6b27\u6c0f\u8ddd\u79bb
        distances = np.linalg.norm(source_points2d - target_point2d, axis=1)
        # \u8fd4\u56de\u8ddd\u79bb\u5c0f\u4e8e\u7b49\u4e8emax_distance\u7684\u70b9
        close_points2d = source_points2d[(distances > min_distance) & (distances <= max_distance)]
        return close_points2d
    
    def get_vectors23d01_angles(self, vector23d0, vector23d1):
        """\u8ba1\u7b97\u4e24\u4e2a\u4e8c\u7ef4/\u4e09\u7ef4\u5411\u91cf\u7684\u89d2\u5ea6\u5173\u7cfb
        \u53c2\u6570:
            - vector23d0 (numpy.ndarray): \u7b2c\u4e00\u4e2a\u5411\u91cf\uff0c\u53c2\u7167\u5411\u91cf
            - vector23d1 (numpy.ndarray): \u7b2c\u4e8c\u4e2a\u5411\u91cf
        \u8fd4\u56de:
            - tuple: (\u9006\u65f6\u9488\u89d2\u5ea6, \u987a\u65f6\u9488\u89d2\u5ea6, \u5939\u89d2)=counterclockwise_angle(0-360), clockwise_angle(0-360), angle_180(0-180)
        \u629b\u51fa:
            - ValueError: \u8f93\u5165\u5411\u91cf\u7ef4\u5ea6\u4e0d\u662f2\u62163\u65f6
        \u793a\u4f8b:
            # \u4e8c\u7ef4\u5411\u91cf
            counterclockwise_angle, clockwise_angle, angle_180
            self.get_vectors23d01_angles(vector23d0=np.array([1, 0]), vector23d1=np.array([2, 0])) # 0,0,0
            self.get_vectors23d01_angles(vector23d0=np.array([1, 0]), vector23d1=np.array([1, 1])) # 45,315,45
            self.get_vectors23d01_angles(vector23d0=np.array([1, 0]), vector23d1=np.array([0, 1])) # 90,270,90.0
            self.get_vectors23d01_angles(vector23d0=np.array([1, 0]), vector23d1=np.array([-1, 1])) # 135,225,135
            self.get_vectors23d01_angles(vector23d0=np.array([1, 0]), vector23d1=np.array([-1, 0])) # 180,180,180
            self.get_vectors23d01_angles(vector23d0=np.array([1, 0]), vector23d1=np.array([-1, -1])) # 225,135,135
            self.get_vectors23d01_angles(vector23d0=np.array([1, 0]), vector23d1=np.array([1, -1])) # 315,45,45
            # \u4e09\u7ef4\u5411\u91cf
            self.get_vectors23d01_angles(vector23d0=np.array([1, 0, 0]), vector23d1=np.array([2, 0, 0])) # 0,0,0
            self.get_vectors23d01_angles(vector23d0=np.array([1, 0, 0]), vector23d1=np.array([0, 1, 0]))  # (90.0, 270.0, 90.0)
            self.get_vectors23d01_angles(vector23d0=np.array([1, 0, 0]), vector23d1=np.array([-1, -1, 0]))  # (225.0, 135.0, 225.0)
        """
        # 1. \u68c0\u67e5\u8f93\u5165\u7ef4\u5ea6\uff08\u652f\u63012D/3D\uff09
        dim = vector23d0.size
        if dim not in (2, 3) or vector23d1.size not in (2, 3):
            raise ValueError("\u8f93\u5165\u5fc5\u987b\u662f\u4e8c\u7ef4\u6216\u4e09\u7ef4\u5411\u91cf")
        
        # 2. \u7edf\u4e00\u8f6c\u6362\u4e3a\u4e09\u7ef4\u5411\u91cf\uff082D\u88650\uff09
        if dim == 2:
            vector23d0 = np.append(vector23d0, 0)
            vector23d1 = np.append(vector23d1, 0)
        
        # 3. \u8ba1\u7b97\u5411\u91cf\u957f\u5ea6
        norm0 = np.linalg.norm(vector23d0)
        norm1 = np.linalg.norm(vector23d1)
        # 4. \u8ba1\u7b970-180\u5ea6\u5939\u89d2\uff08\u70b9\u79ef\u6cd5\uff09
        dot_product = np.dot(vector23d0, vector23d1)
        cos_angle = dot_product / (norm0 * norm1)
        cos_angle = np.clip(cos_angle, -1.0, 1.0)
        angle_180 = np.degrees(np.arccos(cos_angle))
        # 5. \u8ba1\u7b97xy\u5e73\u9762\u6295\u5f71\uff08\u7528\u4e8e\u65b9\u5411\u5224\u65ad\uff09
        proj0 = vector23d0[:2]
        proj1 = vector23d1[:2]
        # 6. \u8ba1\u7b97\u9006\u65f6\u9488\u89d2\u5ea6\uff08\u57fa\u4e8exy\u6295\u5f71\uff09
        angle0 = np.arctan2(proj0[1], proj0[0])
        angle1 = np.arctan2(proj1[1], proj1[0])
        delta_angle = angle1 - angle0
        # \u5f52\u4e00\u5316\u52300-360\u5ea6\u8303\u56f4
        counterclockwise_angle = np.degrees(delta_angle) % 360
        if counterclockwise_angle < 0:
            counterclockwise_angle += 360
        
        # 7. \u8ba1\u7b97\u987a\u65f6\u9488\u89d2\u5ea6
        clockwise_angle = (360 - counterclockwise_angle) % 360
        return counterclockwise_angle, clockwise_angle, angle_180
    
    def plot_topological_nodes(self, figi=None, figi_size=(175, 175), location=(2, 2, 3), 
                               save_name="\u88c2\u7eb9\u7f51\u7edc\u62d3\u6251\u8282\u70b9\u793a\u610f\u56fe", pixels2di=np.empty((0, 2)), 
                               topological_nodes_dict=dict(), show_time=0):
        """\u6839\u636e\u7ed9\u5b9a\u7684\u50cf\u7d20\u70b9\u6570\u7ec4\u751f\u6210\u4e00\u4e2a\u4e8c\u503c\u56fe\u50cf\uff0c\u5e76\u5728\u6307\u5b9a\u4f4d\u7f6e\u663e\u793a\u56fe\u50cf\uff0c\u540c\u65f6\u6807\u8bb0\u4e0d\u540c\u7c7b\u578b\u7684\u70b9\u3002
        \u53c2\u6570:
            - pixels2di: \u8f93\u5165\u7684\u50cf\u7d20\u70b9\u6570\u7ec4\u3002\u4e00\u822c\u4e3a\u88c2\u7f1d\u9aa8\u67b6\u70b9
            - location: \u56fe\u50cf\u663e\u793a\u7684\u4f4d\u7f6e\u3002
            - topological_nodes_dict = {1: [np.empty((0, 2)),  ",",    2000, 'r',     '(1-0) \u5b64\u7acb\u70b9   '], # \u88c2\u7f1d\u7aef\u70b9
                                        2: [np.empty((0, 2)),  "s",    1300, 'r',     '(2-1) \u7aef\u70b9     '], # \u88c2\u7f1d\u7aef\u70b9
                                        3: [np.empty((0, 2)),  "o",    1000, 'k',     '(3-2) \u4e2d\u95f4\u70b9   '], # \u88c2\u7f1d\u4e2d\u95f4\u70b9
                                        4: [np.empty((0, 2)),  "1",    1600, 'g',     '(4-3) Y\u578b\u4ea4\u70b9  '], # \u2137\u578b\u4ea4\u70b9
                                        5: [np.empty((0, 2)),  "x",    1800, 'b',     '(5-4) X\u578b\u4ea4\u70b9  '], # X\u578b\u4ea4\u70b9
                                        6: [np.empty((0, 2)),  "*",    2000, 'c',     '(6-5) \u2605\u578b\u4ea4\u70b9 '], # \u2605\u578b\u4ea4\u70b9
                                        7: [np.empty((0, 2)),  "h",    2200, 'm',     '(7-6) *\u578b\u4ea4\u70b9  '], # *\u578b\u4ea4\u70b9
                                        8: [np.empty((0, 2)),  "|",    2400, 'y',     '(8-7) 7\u5c04\u7ebf\u4ea4\u70b9'], # 7\u5c04\u7ebf\u4ea4\u70b9
                                        9: [np.empty((0, 2)),  "8",    2600, 'pink',  '(9-8) 8\u5c04\u7ebf\u4ea4\u70b9']} # 8\u5c04\u7ebf\u4ea4\u70b9
            
        \u793a\u4f8b\uff1a
            self.plot_topological_nodes(figi=None, figi_size=(175, 175), location=(2, 2, 3), 
                                       save_name="\u88c2\u7eb9\u7f51\u7edc\u62d3\u6251\u8282\u70b9\u793a\u610f\u56fe", pixels2di=np.empty((0, 2)), 
                                       topological_nodes_dict=dict())
        """
        if pixels2di.shape[0]==0:
            pixels2di = np.concatenate((topological_nodes_dict[1][0], 
                                        topological_nodes_dict[2][0],
                                        topological_nodes_dict[3][0],
                                        topological_nodes_dict[4][0], 
                                        topological_nodes_dict[5][0],
                                        topological_nodes_dict[6][0],
                                        topological_nodes_dict[7][0],
                                        topological_nodes_dict[8][0],
                                        topological_nodes_dict[9][0],), axis=0)
        
        pixels2di = pixels2di.astype(np.int32)
        # \u6839\u636e\u7ed9\u5b9a\u7684\u50cf\u7d20\u70b9\u6570\u7ec4\u751f\u6210\u4e00\u4e2a\u4e8c\u503c\u56fe\u50cf\uff0c\u5e76\u5728\u6307\u5b9a\u4f4d\u7f6e\u663e\u793a\u56fe\u50cf
        figi = self.plot_binary_imagei_from_pixels2di(figi=figi, figi_size=figi_size, location=location, 
                                                      save_name=save_name, 
                                                      pixels2di=pixels2di)
        axi = figi.axes[-1]
        # \u83b7\u53d6\u56fe\u50cf\u7684\u6a2a\u7eb5\u8f74\u8303\u56f4
        x_min, x_max = axi.get_xlim()
        y_min, y_max = axi.get_ylim()
        max_dxdy = max(x_max - x_min, y_max - y_min)
        # \u5728\u56fe\u50cf\u4e0a\u6807\u8bb0\u4e0d\u540c\u7c7b\u578b\u7684\u70b9
        # topological_nodes_dict = {keyi: valuei for keyi, valuei in topological_nodes_dict.items() 
        #                         if keyi not in [1, 2, 3, 4, 5, 6, 7, 8, 9]} # [1, 2, 3, 4, 5, 6, 7, 8, 9]
        for keyi, valuei in topological_nodes_dict.items():
            radiali_points2d, markeri, scalei, colori, labeli = valuei
            try:
                axi.scatter(radiali_points2d[:, 1], radiali_points2d[:, 0], 
                            marker=markeri, s=scalei/max_dxdy*2, c=colori, label=f"{labeli}={radiali_points2d.shape[0]}")
            except:
                pass
        
        # \u663e\u793a\u56fe\u4f8b\uff0c\u4ee5\u4fbf\u533a\u5206\u4e0d\u540c\u7c7b\u578b\u7684\u70b9
        axi.legend()
        # \u663e\u793a\u65f6\u95f4\u3001\u4fdd\u5b58\u8bbe\u7f6e
        self.plot_show_save(save_name=save_name, 
                            save_dpi=None, show_time=show_time)
        return figi
    
    def get_ini_topological_nodes_for_pixels2d(self, clusteri_allpoints2d, 
                                               show_topo_nodes=True, 
                                               show_i3j3=False):
        """\u6839\u636e\u7ed9\u5b9a\u7684\u4e8c\u7ef4\u50cf\u7d20\u70b9\u6570\u7ec4\uff0c\u83b7\u53d6\u4e0d\u540c\u7c7b\u578b\u7684\u7279\u5f81\u70b9\uff0c\u5982\u88c2\u7f1d\u7aef\u70b9\u3001\u4e2d\u95f4\u70b9\u3001Y\u578b\u88c2\u7eb9\u4ea4\u70b9\u3001X\u578b\u88c2\u7eb9\u4ea4\u70b9\u548c\u2605\u578b\u88c2\u7f1d\u4ea4\u70b9\u3002
      
        \u53c2\u6570:
            - self: \u7c7b\u7684\u5b9e\u4f8b\uff0c\u7528\u4e8e\u8c03\u7528\u7c7b\u7684\u65b9\u6cd5\u3002
            - clusteri_allpoints2d: \u4e8c\u7ef4\u50cf\u7d20\u70b9\u6570\u7ec4\uff0c\u6bcf\u4e2a\u70b9\u8868\u793a\u4e00\u4e2a\u50cf\u7d20\u7684\u5750\u6807\u3002
            - show_topo_nodes: (\u53ef\u9009) \u662f\u5426\u663e\u793a\u62d3\u6251\u8282\u70b9\u5224\u5b9a\u7ed3\u679c\uff0c\u9ed8\u8ba4\u4e3aTrue\u3002
            - show_i3j3: (\u53ef\u9009) \u662f\u5426\u663e\u793a\u5c40\u90e8i3j3\u77e9\u9635\uff0c\u9ed8\u8ba4\u4e3aFalse\u3002
      
        \u8fd4\u56de: 
            - topological_nodes_dict: \u5305\u542b\u4e0d\u540c\u7c7b\u578b\u7684\u7279\u5f81\u70b9\u6570\u7ec4\u7684\u5b57\u5178\u3002
      
        \u793a\u4f8b:
            topological_nodes_dict = self.get_ini_topological_nodes_for_pixels2d(clusteri_allpoints2d=inner_contours_points2d, 
                                                                                 show_topo_nodes=True, 
                                                                                 show_i3j3=False)
        """
        """==============\u6ce8\u610f\u6b64\u5904\u9700\u8981\u8f93\u5165\u88c2\u7eb9\u7c07\u800c\u975e\u88c2\u7f1d\u7c07\u7684\u70b9\u6570\u636e================"""""
        # \u6839\u636e\u7ed9\u5b9a\u7684\u50cf\u7d20\u70b9\u6570\u7ec4\u751f\u6210\u4e00\u4e2a\u4e8c\u503c\u56fe\u50cf\uff0c\u503c\u4e3a0\u6216255
        binary_imagei0255 = self.get_binary_imagei0255_from_pixels2di(pixels2di=clusteri_allpoints2d)
        # \u590d\u5236\u4e8c\u503c\u56fe\u50cf\uff0c\u5e76\u5c06\u767d\u8272\u50cf\u7d20\u503c\u8bbe\u7f6e\u4e3a1\uff0c\u65b9\u4fbf\u6c42\u548c\u5224\u5b9a
        binary_imagei01 = copy.deepcopy(binary_imagei0255)
        binary_imagei01[binary_imagei01 == 255] = 1
        # \u521d\u59cb\u5316\u4e0d\u540c\u7c7b\u578b\u7684\u7279\u5f81\u70b9\u6570\u7ec4\uff0c\u4f7f\u7528\u6620\u5c04\u5b57\u5178\u66ff\u4ee3\u591a\u91cdif-elif
        # marker\u53c2\u8003\uff1ahttps://blog.csdn.net/qq_40178343/article/details/123153007
        topological_nodes_dict = {1: [np.empty((0, 2)),  ",",    3000, 'orange', '(1-0) \u5b64\u7acb\u70b9   '], # \u88c2\u7f1d\u7aef\u70b9
                                  2: [np.empty((0, 2)),  "s",    1300, 'r',      '(2-1) \u7aef\u70b9     '], # \u88c2\u7f1d\u7aef\u70b9
                                  3: [np.empty((0, 2)),  "o",    100, 'k',      '(3-2) \u4e2d\u95f4\u70b9   '], # \u88c2\u7f1d\u4e2d\u95f4\u70b9
                                  4: [np.empty((0, 2)),  "1",    1100, 'g',      '(4-3) Y\u578b\u4ea4\u70b9  '], # \u2137\u578b\u4ea4\u70b9
                                  5: [np.empty((0, 2)),  "x",    1200, 'b',      '(5-4) X\u578b\u4ea4\u70b9  '], # X\u578b\u4ea4\u70b9
                                  6: [np.empty((0, 2)),  "*",    1300, 'c',      '(6-5) \u2605\u578b\u4ea4\u70b9 '], # \u2605\u578b\u4ea4\u70b9
                                  7: [np.empty((0, 2)),  "h",    1400, 'm',      '(7-6) *\u578b\u4ea4\u70b9  '], # *\u578b\u4ea4\u70b9
                                  8: [np.empty((0, 2)),  "|",    1500, 'yellow', '(8-7) 7\u5c04\u7ebf\u4ea4\u70b9'], # 7\u5c04\u7ebf\u4ea4\u70b9
                                  9: [np.empty((0, 2)),  "8",    1600, 'magenta','(9-8) 8\u5c04\u7ebf\u4ea4\u70b9']} # 8\u5c04\u7ebf\u4ea4\u70b9
        # \u6839\u636e\u50cf\u7d20\u70b9\u904d\u5386\u56fe\u50cf\u77e9\u9635\u7684\u5185\u90e8\u50cf\u7d20
        sizex, sizey = binary_imagei01.shape
        for pixels2di_i in clusteri_allpoints2d:
            # \u83b7\u53d63x3\u90bb\u57df\u7684\u56fe\u50cf\u5757
            i3j3 = binary_imagei01[max(pixels2di_i[0]-1,0):min(pixels2di_i[0]+2,sizex), 
                                   max(pixels2di_i[1]-1,0):min(pixels2di_i[1]+2,sizey)]
            sum_i3j3 = i3j3.sum()
            # \u5c06\u5f53\u524d\u50cf\u7d20\u70b9\u6dfb\u52a0\u5230\u5bf9\u5e94\u7684\u7279\u5f81\u70b9\u6570\u7ec4\u4e2d
            topological_nodes_dict[sum_i3j3][0] = np.concatenate((topological_nodes_dict[sum_i3j3][0], 
                                                                   pixels2di_i.reshape(1,2)), 
                                                                  axis=0) # \u4ea4\u70b9\u968f\u7b5b\u9009\u800c\u53d8\u5316
            # print(i3j3, sum_i3j3, topological_nodes_dict[sum_i3j3][0].shape)
            if show_i3j3:
                fig, axes = plt.subplots(1,2); axes[0].imshow(i3j3); 
                axes[0].set_title(topological_nodes_dict[sum_i3j3][4])
        
        for keyi, valuei in topological_nodes_dict.items():
            # print(keyi, valuei)
            # \u4ece\u7279\u5f81\u70b9\u6570\u7ec4\u4e2d\u5220\u9664\u91cd\u590d\u7684\u70b9
            topological_nodes_dict[keyi][0] = self.remove_points2d1_from_points2d2(points2d1=None, 
                                                                                   points2d2=topological_nodes_dict[keyi][0])
        
        # \u5728\u56fe\u50cf\u4e0a\u6807\u8bb0\u4e0d\u540c\u7c7b\u578b\u7684\u70b9
        if show_topo_nodes:
            self.plot_topological_nodes(figi=None, figi_size=(175, 175), location=(1, 1, 1), 
                                        save_name="\u88c2\u7eb9\u7f51\u7edc\u62d3\u6251\u8282\u70b9\u793a\u610f\u56fe", pixels2di=clusteri_allpoints2d, 
                                        topological_nodes_dict=topological_nodes_dict)
        
        # \u68c0\u67e5\u62d3\u6251\u5b64\u7acb\u8282\u70b9\u6570\u91cf
        if topological_nodes_dict[1][0].shape[0]>0:
            print(f"\u8b66\u544a\uff1a\u521d\u59cb\u62d3\u6251\u8282\u70b9\u5206\u7c7b\u5b58\u5728\u5b64\u7acb\u70b9\uff0c\u6570\u91cf\u4e3a\uff1a{topological_nodes_dict[1][0].shape[0]}")
        
        # \u8fd4\u56de\u4e0d\u540c\u7c7b\u578b\u7684\u7279\u5f81\u70b9\u6570\u7ec4, \u8fd4\u56de\u7aef\u70b9\u548c\u4e2d\u70b9\u7684NumPy\u6570\u7ec4
        return topological_nodes_dict
    
    def get_clusteri_cracksLines_points2d_dict_by_m3(self, clusteri_topological_nodes_dict_n,
                                                     clusteri_centers2d_valid_points2d_dict,
                                                     clusteri_allpoints2d=np.array([[881, 133],[880, 134],[880, 135],
                                                                                    [880, 136],[880, 137],[880, 138],
                                                                                    [879, 139],[878, 140],[878, 141],
                                                                                    [877, 142],[876, 142],[877, 142],
                                                                                    [878, 141],[878, 140],[879, 139],
                                                                                    [880, 138],[880, 137],[881, 136],
                                                                                    [882, 135],[881, 136],[880, 135],
                                                                                    [880, 134]]),
                                                     show_contours=True,
                                                     show_topo_nodes=True, show_i3j3=False,
                                                     show_contouri_fracjs=True, show_contouri_fracj=False):
        """\u6839\u636e\u7ed9\u5b9a\u7684\u50cf\u7d20\u70b9\u6570\u7ec4\uff0c\u83b7\u53d6\u5206\u652f\u88c2\u7eb9\u7684\u4e0d\u5b8c\u5168\u70b9\u6570\u636e\u548c\u5b8c\u5168\u70b9\u6570\u636e\u3002
        \u53c2\u6570:
            - self: \u7c7b\u7684\u5b9e\u4f8b\uff0c\u7528\u4e8e\u8c03\u7528\u7c7b\u7684\u65b9\u6cd5\u3002
            - clusteri_allpoints2d: \u5305\u542b\u6240\u6709\u50cf\u7d20\u70b9\u7684\u4e8c\u7ef4\u6570\u7ec4\u3002
            - show_contours: (\u53ef\u9009) \u662f\u5426\u663e\u793a\u8f6e\u5ed3\u56fe\u50cf\uff0c\u9ed8\u8ba4\u4e3a True\u3002
            - show_topo_nodes: (\u53ef\u9009) \u662f\u5426\u663e\u793a\u62d3\u6251\u8282\u70b9\u56fe\u50cf\uff0c\u9ed8\u8ba4\u4e3a True\u3002
            - show_i3j3: (\u53ef\u9009) \u662f\u5426\u663e\u793a\u5c40\u90e8 i3j3 \u77e9\u9635\u56fe\u50cf\uff0c\u9ed8\u8ba4\u4e3a False\u3002
            - show_contouri_fracjs: (\u53ef\u9009) \u662f\u5426\u663e\u793a\u5904\u7406\u7ed3\u679c\u56fe\u50cf\uff0c\u9ed8\u8ba4\u4e3a True\u3002
            - show_contouri_fracj: (\u53ef\u9009) \u662f\u5426\u663e\u793a\u5904\u7406\u7ed3\u679c\u56fe\u50cf\uff0c\u9ed8\u8ba4\u4e3a False\u3002
        \u8fd4\u56de:
            - clusteri_cracksLines_points2d_dict_1: \u5305\u542b\u5206\u652f\u88c2\u7eb9\u7684\u4e0d\u5b8c\u5168\u70b9\u6570\u636e\u7684\u5b57\u5178\u3002
            - clusteri_cracksLines_points2d_dict_2: \u5305\u542b\u5206\u652f\u88c2\u7eb9\u7684\u5b8c\u5168\u70b9\u6570\u636e\u7684\u5b57\u5178\u3002
        \u793a\u4f8b\uff1a
            outer_contours_lines2d, clusteri_cracksLines_points2d_dict_1, clusteri_cracksLines_points2d_dict_2 = self.get_clusteri_cracksLines_points2d_dict_by_m2(clusteri_topological_nodes_dict_n,
                                                                                                                                                                   clusteri_allpoints2d,
                                                                                                                                                                   show_contours=True,
                                                                                                                                                                   show_topo_nodes=True, show_i3j3=False,
                                                                                                                                                                   show_contouri_fracjs=True, show_contouri_fracj=False)
        """
        def get_clusteri_cracksLines_points2d_dict_1(clusteri_startpoints2d_1, 
                                                     clusteri_leftedpoints2d_1,
                                                     show_contouri_fracj=True, 
                                                     show_contouri_fracjs=True):
            """\u6839\u636e\u542b\u6709\u5b64\u7acb\u70b9\u3001\u7aef\u70b9\u3001\u4e2d\u95f4\u70b9\u3001\u53ca\u4ea4\u70b9\u7684\u65e0\u5e8f\u70b9\u7fa4\uff0c\u4ee5\u7aef\u70b9\u548c\u5b64\u7acb\u70b9\u4e3a\u8d77\u70b9\uff0c\u5206\u79bb\u83b7\u5f97\u82e5\u5e72\u88c2\u7eb9\u7ebf\u70b9\u3002
            \u53c2\u6570:
                - self: \u7c7b\u7684\u5b9e\u4f8b\uff0c\u7528\u4e8e\u8c03\u7528\u7c7b\u7684\u65b9\u6cd5\u3002
                - clusteri_startpoints2d_1: \u5305\u542b\u8d77\u70b9\u7684\u4e8c\u7ef4\u6570\u7ec4\u3002
                - clusteri_leftedpoints2d_1: \u5305\u542b\u6240\u6709\u70b9\u7684\u4e8c\u7ef4\u6570\u7ec4\u3002
                - show_contouri_fracj: (\u53ef\u9009) \u662f\u5426\u663e\u793a\u7ed3\u679c\u56fe\u50cf\uff0c\u9ed8\u8ba4\u4e3a True\u3002
                - show_contouri_fracjs: (\u53ef\u9009) \u662f\u5426\u663e\u793a\u7ed3\u679c\u56fe\u50cf\uff0c\u9ed8\u8ba4\u4e3a True\u3002
            \u8fd4\u56de:
                - clusteri_cracksLines_points2d_dict_1: \u5b58\u50a8\u6bcf\u6761\u7ebf\u6bb5\u7684\u70b9\u7684\u5b57\u5178\uff1acracki_inedx: cracki_points2d_np
                - lefted_points2d: \u5269\u4f59\u7684\u70b9\u3002
            \u793a\u4f8b:
                clusteri_cracksLines_points2d_dict_1 = self.get_clusteri_cracksLines_points2d_dict_1(clusteri_startpoints2d_1, 
                                                                                                     clusteri_leftedpoints2d_1,
                                                                                                     show_contouri_fracj=True, 
                                                                                                     show_contouri_fracjs=True)
                
            """
            # \u590d\u5236\u5269\u4f59\u70b9\u6570\u7ec4\uff0c\u7528\u4e8e\u540e\u7eed\u5904\u7406
            clusteri_leftedpoints2d_0 = copy.deepcopy(clusteri_leftedpoints2d_1)
            # \u6784\u9020\u4e00\u4e2a\u5b58\u50a8\u88c2\u7f1d\u7684\u5b57\u5178\uff0c\u5b58\u50a8\u521d\u6b21\u8fd0\u884c\u83b7\u5f97\u7684\u88c2\u7f1d\u70b9\u5b57\u5178
            clusteri_cracksLines_points2d_dict_1 = dict()
            # \u521d\u59cb\u5316\u88c2\u7f1d\u7d22\u5f15
            cracki_inedx = -1
            # \u5faa\u73af\u5904\u7406\u8d77\u70b9\u6570\u7ec4\uff0c\u76f4\u5230\u53ea\u5269\u4e00\u4e2a\u8d77\u70b9\u6216\u6ca1\u6709\u8d77\u70b9\u4e3a\u6b62
            while clusteri_startpoints2d_1.shape[0]>1:
                # \u589e\u52a0\u88c2\u7f1d\u7d22\u5f15
                cracki_inedx = cracki_inedx + 1
                # print(f"\u786e\u5b9a\u88c2\u7eb9\u70b9\u5904\u7406\u662f\u5426\u6b63\u5e38\uff1a\u5904\u7406\u7b2ci\u7c07\u7b2c{cracki_inedx}\u6761\u88c2\u7eb9\u70b9")
                # \u65b0\u5efa\u4e00\u4e2a\u88c2\u7f1d\u70b9\u5217\u8868\uff0c\u5e76\u5c06\u7b2c\u4e00\u4e2a\u8d77\u70b9\u4f5c\u4e3a\u8d77\u70b9
                crackj_points2d_list = [clusteri_startpoints2d_1[0]]
                # \u4ece\u8d77\u70b9\u6570\u7ec4\u4e2d\u5220\u9664\u5f53\u524d\u8d77\u70b9
                clusteri_startpoints2d_1 = self.remove_points2d1_from_points2d2(points2d1=np.array([crackj_points2d_list[-1]]), 
                                                                          points2d2=clusteri_startpoints2d_1)
                # \u4ece\u5269\u4f59\u70b9\u6570\u7ec4\u4e2d\u5220\u9664\u5f53\u524d\u8d77\u70b9
                clusteri_leftedpoints2d_1 = self.remove_points2d1_from_points2d2(points2d1=np.array([crackj_points2d_list[-1]]), 
                                                                          points2d2=clusteri_leftedpoints2d_1)
                # \u67e5\u627e\u5f53\u524d\u8d77\u70b9\u6700\u8fd1\u7684\u70b9
                next_point2d = self.get_nonzero_close_points2d(source_points2d=clusteri_leftedpoints2d_1, 
                                                               target_point2d=crackj_points2d_list[-1], 
                                                               min_distance=0.0, max_distance=1.5)
                # \u5faa\u73af\u5904\u7406\u5f53\u524d\u88c2\u7f1d\uff0c\u76f4\u5230\u627e\u5230\u4e0b\u4e00\u4e2a\u8d77\u70b9\u6216\u6ca1\u6709\u5269\u4f59\u70b9\u4e3a\u6b62
                while next_point2d.shape[0]==1:
                    # \u5c06\u5f53\u524d\u70b9\u6dfb\u52a0\u5230\u88c2\u7f1d\u70b9\u5217\u8868\u4e2d
                    crackj_points2d_list.append(next_point2d[0])
                    # print(next_point2d, clusteri_cracksLines_points2d_dicti)
                    # \u4ece\u8d77\u70b9\u6570\u7ec4\u4e2d\u5220\u9664\u5f53\u524d\u70b9
                    clusteri_startpoints2d_1 = self.remove_points2d1_from_points2d2(points2d1=np.array([crackj_points2d_list[-1]]), 
                                                                              points2d2=clusteri_startpoints2d_1)
                    # \u4ece\u5269\u4f59\u70b9\u6570\u7ec4\u4e2d\u5220\u9664\u5f53\u524d\u70b9
                    clusteri_leftedpoints2d_1 = self.remove_points2d1_from_points2d2(points2d1=np.array([crackj_points2d_list[-1]]), 
                                                                              points2d2=clusteri_leftedpoints2d_1)
                    # \u67e5\u627e\u5f53\u524d\u70b9\u6700\u8fd1\u7684\u70b9
                    next_point2d = self.get_nonzero_close_points2d(source_points2d=clusteri_leftedpoints2d_1, 
                                                                   target_point2d=crackj_points2d_list[-1], 
                                                                   min_distance=0.0, max_distance=1.5)
                # \u5c06\u88c2\u7f1d\u70b9\u5217\u8868\u8f6c\u6362\u4e3aNumPy\u6570\u7ec4\uff0c\u5e76\u6dfb\u52a0\u5230\u88c2\u7f1d\u5b57\u5178\u4e2d
                crackj_points2d_np = np.array(crackj_points2d_list)
                clusteri_cracksLines_points2d_dict_1[cracki_inedx]=crackj_points2d_np
                # \u5982\u679cshow\u4e3aTrue\uff0c\u663e\u793a\u5f53\u524d\u88c2\u7f1d\u7684\u56fe\u50cf
                if show_contouri_fracj:
                    figi = self.plot_colored_pixels2d_list(figi=None, figi_size=(175, 175), location=(1, 1, 1), 
                                                           save_name="\u4e0d\u540c\u70b9\u7c07\u793a\u610f\u56fe", 
                                                           pixels2d_list=[clusteri_leftedpoints2d_0, 
                                                                          crackj_points2d_np])
                    # \u7ed8\u5236\u5f53\u524d\u88c2\u7f1d\u7684\u7ebf\u6bb5\uff0c\u5e76\u6dfb\u52a0\u6807\u7b7e\u548c\u6837\u5f0f
                    figi.axes[0].plot(crackj_points2d_np[:,1], crackj_points2d_np[:,0],
                                      color='m', linestyle='-', linewidth=1.5, label='\u65b0\u589e\u88c2\u7eb9\u7ebf')
            """\u7ed8\u5236\u5904\u7406\u7ed3\u679c\u793a\u610f\u56fe"""
            # \u5982\u679cshow\u4e3aTrue\uff0c\u663e\u793a\u6240\u6709\u88c2\u7f1d\u7684\u56fe\u50cf
            if show_contouri_fracjs:
                pixels2d_list = list()
                for keyi, valuei in clusteri_cracksLines_points2d_dict_1.items():
                    pixels2d_list.append(clusteri_cracksLines_points2d_dict_1[keyi].astype(np.int32))
                
                figi = self.plot_colored_pixels2d_list(figi=None, figi_size=(175, 175), location=(1, 1, 1), 
                                                       save_name="\u4e0d\u540c\u70b9\u7c07\u793a\u610f\u56fe", 
                                                       pixels2d_list=pixels2d_list)
            
            return clusteri_cracksLines_points2d_dict_1
        
        def get_clusteri_cracksLines_points2d_dict_2(clusteri_centers2d_valid_points2d_dict, 
                                                     clusteri_cracksLines_points2d_dict_1,
                                                     clusteri_cracksLines_types_dict_2=dict(),
                                                     seed=0):
            """\u6839\u636e\u7ed9\u5b9a\u7684\u88c2\u7eb9\u7ebf\u70b9\u5b57\u5178\u548c\u5269\u4f59\u70b9\u6570\u7ec4\uff0c\u8fed\u4ee3\u67e5\u627e\u6bcf\u4e2a\u88c2\u7eb9\u7684\u5ef6\u7533\u8282\u70b9\uff0c\u5e76\u66f4\u65b0\u88c2\u7eb9\u7ebf\u70b9\u5b57\u5178\u3002
            \u53c2\u6570:
                - clusteri_centers2d_valid_points2d_dict: \u5305\u542b\u521d\u59cb\u88c2\u7eb9\u7ebf\u70b9\u5b57\u5178\u3002
                - clusteri_cracksLines_points2d_dict_1: \u5305\u542b\u5269\u4f59\u70b9\u6570\u7ec4\u3002
                - seed: (\u53ef\u9009) \u662f\u5426\u663e\u793a\u7ed3\u679c\u56fe\u50cf\uff0c\u9ed8\u8ba4\u4e3a True\u3002
            \u8fd4\u56de:
                - clusteri_cracksLines_points2d_dict_2: \u66f4\u65b0\u540e\u7684\u88c2\u7eb9\u7ebf\u70b9\u5b57\u5178\u3002
            \u793a\u4f8b\uff1a
                clusteri_cracksLines_points2d_dict_2 = get_clusteri_cracksLines_points2d_dict_2(clusteri_centers2d_valid_points2d_dict, 
                                                                                                clusteri_cracksLines_points2d_dict_1,
                                                                                                clusteri_cracksLines_types_dict_2=dict(),
                                                                                                seed=0)
            """
            def get_intersection_np(arr1, arr2, return_indexes=False):
                """\u627e\u5230\u6570\u7ec42\u6bcf\u884c\u5b58\u5728\u4e8e\u6570\u7ec41\u7684\u6570\u503c\u548c\u4f4d\u7f6e\uff0c\u4e0d\u5b58\u5728\u7684\u884c\u4e0d\u8f93\u51fa
                \u53c2\u6570:
                    - arr1, arr2: numpy\u6570\u7ec4\uff0c\u5f62\u72b6\u4e3a(0,), (1,2)\u6216(n,2)
                    - return_indexes: \u662f\u5426\u8fd4\u56de\u5728arr1\u4e2d\u7684\u7d22\u5f15\uff0c\u9ed8\u8ba4\u4e3aFalse
                \u8fd4\u56de:
                    - \u5982\u679creturn_indexes=False: intersection_np (\u4ea4\u96c6\u7ed3\u679cnumpy\u6570\u7ec4)
                    - \u5982\u679creturn_indexes=True: (intersection_np, intersection_indexes)
                \u629b\u51fa:
                    - \u4e0d\u4f1a\u629b\u51fa\u5f02\u5e38\uff0c\u7a7a\u6570\u7ec4\u65f6\u8fd4\u56de\u7a7a\u6570\u7ec4
                \u793a\u4f8b\uff1a
                    arr1 = np.array([[1524., 482.], [1525., 481.], [1526., 481.],
                                     [1527., 480.], [1528., 479.], [1529., 478.],
                                     [1530., 477.], [1531., 476.], [1532., 476.]])
                    arr2 = np.array([[1524, 482], [1532, 476]])
                    result = get_intersection_np(arr1, arr2)
                    result_with_indexes = get_intersection_np(arr1, arr2, return_indexes=True)
                """
                # \u5904\u7406\u7a7a\u6570\u7ec4\u60c5\u51b5
                if arr1.size == 0 or arr2.size == 0:
                    return (np.array([]).reshape(0, 2), np.array([], dtype=int)) if return_indexes else np.array([]).reshape(0, 2)
                
                # \u786e\u4fdd\u6570\u7ec4\u5f62\u72b6\u6b63\u786e
                arr1 = arr1.reshape(-1, 2) if arr1.ndim == 1 else arr1
                arr2 = arr2.reshape(-1, 2) if arr2.ndim == 1 else arr2
                if arr1.shape[0] == 0 or arr2.shape[0] == 0:
                    return (np.array([]).reshape(0, 2), np.array([], dtype=int)) if return_indexes else np.array([]).reshape(0, 2)
                
                # \u627e\u4ea4\u96c6
                equal_points = np.all(arr1[:, None, :] == arr2[None, :, :], axis=2)
                indices = np.where(equal_points)
                if len(indices[0]) == 0:
                    return (np.array([]).reshape(0, 2), np.array([], dtype=int)) if return_indexes else np.array([]).reshape(0, 2)
                
                # \u83b7\u53d6\u552f\u4e00\u7684\u4ea4\u96c6
                intersection_np = np.unique(arr1[indices[0]], axis=0)
                # \u83b7\u53d6\u7d22\u5f15
                intersection_indexes = np.unique(indices[0])
                # print(arr1, arr2, intersection_np, intersection_indexes)
                return (intersection_np, intersection_indexes) if return_indexes else intersection_np
            
            def decompose_to_8_neighbors(macro_vectori):
                """\u5c06\u5750\u6807(m,n)\u5206\u89e3\u62108\u90bb\u57df\u6b65\u957f\u7684\u8def\u5f84
                    8\u90bb\u57df\u5305\u62ec: (0,1), (0,-1), (1,0), (-1,0), (1,1), (1,-1), (-1,1), (-1,-1)
                \u53c2\u6570:
                    macro_vectori: \u76ee\u6807\u5411\u91cf\uff08\u6574\u6570\u503c\uff09
                \u8fd4\u56de:
                    path: \u5305\u542b8\u90bb\u57df\u6b65\u957f\u7684\u5217\u8868
                \u793a\u4f8b\uff1a
                    test_cases = [(3, 4), (-2, 3), (5, -2), (-3, -4), (0, 5), (3, 0)]
                    path_np = decompose_to_8_neighbors(macro_vectori)
                """
                m,n=macro_vectori
                path = []
                current_m, current_n = 0, 0
                while current_m != m or current_n != n:
                    # \u8ba1\u7b97\u5269\u4f59\u8ddd\u79bb
                    dm = m - current_m
                    dn = n - current_n
                    # \u6839\u636e\u8ddd\u79bb\u6700\u5c0f\u539f\u5219\u9009\u62e9\u4e0b\u4e00\u6b65
                    step_m = 0 if dm == 0 else (1 if dm > 0 else -1)
                    step_n = 0 if dn == 0 else (1 if dn > 0 else -1)
                    # \u6dfb\u52a0\u6b65\u957f\u5230\u8def\u5f84
                    path.append([step_m, step_n])
                    # \u66f4\u65b0\u5f53\u524d\u4f4d\u7f6e
                    current_m += step_m
                    current_n += step_n
                
                path_np = np.array(path)
                # print(f"\u76ee\u6807: ({m}, {n})")
                # print(f"\u8def\u5f84: {path}")
                return path_np
            
            def find_opposite_pairs(angles, threshold=5.0):
                """\u627e\u5230\u89d2\u5ea6\u5217\u8868\u4e2d\u4e24\u4e24\u4e4b\u95f4\u6700\u5c0f\u89d2\u5ea6\u5dee\u63a5\u8fd1180\u5ea6\u7684\u7d22\u5f15\u5bf9
                \u53c2\u6570:
                    - angles (list): \u89d2\u5ea6\u503c\u5217\u8868\uff08\u5355\u4f4d\uff1a\u5ea6\uff09
                    - threshold (float): \u5224\u65ad"\u63a5\u8fd1180\u5ea6"\u7684\u9608\u503c\uff08\u9ed8\u8ba45\u5ea6\uff09
                \u8fd4\u56de:
                    - list: \u5305\u542b\u7d22\u5f15\u5bf9\u7684\u5217\u8868\uff0c\u6bcf\u4e2a\u7d22\u5f15\u5bf9\u4e3a(tuple)
                \u793a\u4f8b\uff1a
                    angles = [206.565, 116.565, 296.565, 333.435,  26.56]
                    result = find_opposite_pairs(angles, threshold=5.0)
                    print(result)  # \u8f93\u51fa: [(0, 4), (1, 2)]
                    []
                """
                pairs = list()
                n = len(angles)
                for i in range(n):
                    for j in range(i + 1, n):
                        # \u8ba1\u7b97\u4e24\u4e2a\u89d2\u5ea6\u7684\u7edd\u5bf9\u5dee
                        diff = abs(angles[i] - angles[j])
                        # \u8ba1\u7b97\u6700\u5c0f\u89d2\u5ea6\u5dee\uff08\u8003\u8651\u5468\u671f\u6027\uff09
                        min_diff = min(diff, 360 - diff)
                      
                        # \u68c0\u67e5\u6700\u5c0f\u5dee\u662f\u5426\u63a5\u8fd1180\u5ea6
                        if abs(min_diff - 180) <= threshold:
                            pairs.append((i, j))
                          
                return pairs
            
            """=========\u83b7\u5f97\u88c2\u7eb9\u6210\u957f\u4fe1\u606f\u2014\u2014\u2014\u2014\u2014\u2014\u4e00\u6761\u88c2\u7eb9\u53ef\u80fd\u9700\u8981\u751f\u957f1-2\u6b21==========="""
            clusteri_cracksLines_points2d_growth_np_0 = list()
            for centeri2d, validpoints2d in clusteri_centers2d_valid_points2d_dict.items():
                orig_x, orig_y = eval(centeri2d)
                # \u904d\u5386\u5bf9\u5e94\u7684\u6240\u6709\u70b9
                for validpointi2d in validpoints2d: # \u904d\u5386\u6bcf\u4e2a\u7c07\u8d28\u5fc3\u5bf9\u5e94\u7684\u6709\u6548\u5916\u62d3\u8282\u70b9
                    for keyi, cracki_points2d in clusteri_cracksLines_points2d_dict_1.items():
                        cracki_points2d = cracki_points2d.astype(np.int32)
                        intersection_np_i, indices_i = get_intersection_np(arr1=cracki_points2d, 
                                                                           arr2=validpointi2d,
                                                                           return_indexes=True)
                        if indices_i.shape[0]==1:
                            # print(f"\u88c2\u7eb9\u952e\uff1a{keyi}, \u627e\u5230\u7684\u7d22\u5f15\uff1a{indices_i}")
                            # print(centers2d_validpoints2d_i, intersection_np_i, cracki_points2d[indices_i[0]])
                            # \u88c2\u7eb9\u70b9\u6570\u636e\u7684\u952e\u3001\u5916\u62d3\u70b9\u7d22\u5f15\u3001\u5916\u62d3\u70b9\u3001\u4ea4\u70b9
                            indexes_centers2d_validpoints2d_i_np = np.array([orig_x, orig_y,
                                                                             validpointi2d[0], validpointi2d[1],
                                                                             keyi,
                                                                             indices_i[0]])
                            clusteri_cracksLines_points2d_growth_np_0.append(indexes_centers2d_validpoints2d_i_np)
                        elif indices_i.shape[0]==0:
                            pass
                        else:
                            print(f"\u4ee3\u7801\u5f02\u5e38\uff1a\u627e\u5230\u7d22\u5f15\u6570\u5927\u4e8e1")
            
            clusteri_cracksLines_points2d_growth_np_0 = np.array(clusteri_cracksLines_points2d_growth_np_0)
            # \u6392\u5e8f\u88c2\u7eb9\u952e\u7d22\u5f15\uff0c\u4fbf\u4e8e\u7b5b\u9009\u88c2\u7eb9\u5904\u7406\u65b9\u5f0f
            clusteri_cracksLines_points2d_growth_np_1 = copy.deepcopy(clusteri_cracksLines_points2d_growth_np_0)
            clusteri_cracksLines_points2d_growth_np_1 = clusteri_cracksLines_points2d_growth_np_1[clusteri_cracksLines_points2d_growth_np_1[:, 4].argsort()]
            # \u5904\u7406\u88c2\u7eb9\u70b9\u7d22\u5f15\uff0c\u4fbf\u4e8e\u62fc\u63a5\u589e\u52a0\u7684\u88c2\u7eb9\u70b9\u6570\u636e
            clusteri_cracksLines_points2d_growth_np_2 = copy.deepcopy(clusteri_cracksLines_points2d_growth_np_1)
            clusteri_cracksLines_points2d_growth_np_2[:, 5][clusteri_cracksLines_points2d_growth_np_2[:, 5] != 0] = -1
            clusteri_cracksLines_points2d_growth_np_2 = np.concatenate((clusteri_cracksLines_points2d_growth_np_2, 
                                                                        clusteri_cracksLines_points2d_growth_np_2[:,5].reshape(-1,1)), axis=1)
            # \u589e\u52a0\u8ddd\u79bb\u4fe1\u606f
            points2d_1 = clusteri_cracksLines_points2d_growth_np_2[:, 0:2]
            points2d_2 = clusteri_cracksLines_points2d_growth_np_2[:, 2:4]
            distances = np.linalg.norm(points2d_2 - points2d_1, axis=1)
            clusteri_cracksLines_points2d_growth_np_3 = np.concatenate((clusteri_cracksLines_points2d_growth_np_2, 
                                                                        distances.reshape(-1,1)), axis=1)
            """=========================\u7b5b\u9009\u6709\u6548\u4fe1\u606f============================"""
            for i in range(clusteri_cracksLines_points2d_growth_np_3.shape[0]-1):
                arr1 = clusteri_cracksLines_points2d_growth_np_3[i,:]
                arr2 = clusteri_cracksLines_points2d_growth_np_3[i+1,:]
                arr1_p1, arr1_p2 = arr1[:2], arr1[2:4]
                arr2_p1, arr2_p2 = arr2[:2], arr2[2:4]
                if arr1[4]==arr2[4]: # \u952e\u76f8\u7b49\uff0c\u6545\u4e3a\u540c\u4e00\u6761\u88c2\u7eb9
                    # \u8be5\u88c2\u7eb92\u6b21\u751f\u957f\u7684\u88c2\u7eb9\u70b9\u7d22\u5f15\u4e0d\u4e00\u81f4\uff080/-1\uff09\uff0c\u4f46\u4ea4\u70b9\u7c07\u8d28\u5fc3\u4e00\u81f4
                    # \u8868\u660e\u591a\u70b9\u88c2\u7eb9\u7ebf\u9996\u5c3e\u70b9\u8fde\u63a5\u4e861\u4e2a\u4ea4\u70b9\u7c07\u8d28\u5fc3
                    if arr1[5]!=arr2[5] and np.all(arr1_p1==arr2_p1):
                        if arr1[6]>arr2[6]: # \u7b2c\u4e00\u4e2a\u8ddd\u79bb\u5927\uff0c\u5219\u540e\u7eed\u5220\u9664\u7b2c\u4e00\u4e2a
                            clusteri_cracksLines_points2d_growth_np_3[i, 7] = np.inf
                        else: # \u7b2c\u4e8c\u4e2a\u8ddd\u79bb\u5927\uff0c\u5219\u540e\u7eed\u5220\u9664\u7b2c\u4e8c\u4e2a
                            clusteri_cracksLines_points2d_growth_np_3[i+1, 7] = np.inf
                    
                    # \u8be5\u88c2\u7eb92\u6b21\u751f\u957f\u7684\u88c2\u7eb9\u70b9\u7d22\u5f15\u4e00\u81f4\uff080/0\uff09\uff0c\u4e14\u4ea4\u70b9\u7c07\u8d28\u5fc3\u4e00\u81f4\u2014\u2014\u4e00\u822c\u4e0d\u5b58\u5728\u8be5\u60c5\u51b5
                    # \u8be5\u88c2\u7eb92\u6b21\u751f\u957f\u7684\u88c2\u7eb9\u70b9\u7d22\u5f15\u4e00\u81f4\uff080/0\uff09\uff0c\u4f46\u4ea4\u70b9\u7c07\u8d28\u5fc3\u4e0d\u4e00\u81f4
                    # \u8868\u660e\u88c2\u7eb9\u7ebf\u5355\u70b9\u8fde\u63a5\u4e862\u4e2a\u4ea4\u70b9\u7c07\u8d28\u5fc3
                    elif arr1[5]==arr2[5] and np.all(arr1_p1!=arr2_p1):
                        clusteri_cracksLines_points2d_growth_np_3[i, 6] = -1 # \u7b2c\u4e00\u6b21\u62fc\u63a5\uff0c\u4e0d\u53cd\u5e8f
                        clusteri_cracksLines_points2d_growth_np_3[i+1, 5] = -1 # \u7b2c\u4e8c\u6b21\u751f\u957f\u7d22\u5f15\uff0c\u5411\u4e0b\u62fc\u63a5\u6545\u4e3a-1
                        clusteri_cracksLines_points2d_growth_np_3[i+1, 6] = 0 # \u7b2c\u4e8c\u6b21\u62fc\u63a5\uff0c\u53cd\u5e8f
                    elif arr1[5]!=arr2[5] and np.all(arr1_p1!=arr2_p1):
                        # print(f"\u88c2\u7eb9\u7d22\u5f15\u548c\u7aef\u70b9\u5747\u4e0d\u4e00\u81f4\uff1a\u957f\u88c2\u7eb9\u9996\u5c3e\u8fde\u63a52\u4e2a\u7c07\u8d28\u5fc3\uff0c\u4e0d\u4f5c\u5904\u7406")
                        pass
                    else:
                        print(f"\u88c2\u7eb9\u7d22\u5f15\u548c\u7aef\u70b9\u5747\u4e00\u81f4\uff0c\u5e94\u8be5\u4e0d\u5b58\u5728\u8be5\u60c5\u51b5")
            
            # \u4f7f\u7528numpy\u7684\u5e03\u5c14\u7d22\u5f15\u5220\u9664\u65e0\u7a77\u5927\u884c
            clusteri_cracksLines_points2d_growth_np_4 = clusteri_cracksLines_points2d_growth_np_3[~np.isinf(clusteri_cracksLines_points2d_growth_np_3[:, 7])]
            # \u636e\u6b64\u83b7\u5f97\u4e8c\u7ef4\u50cf\u7d20\u7a7a\u95f4\u5411\u91cf\u751f\u957f\u7684\u88c2\u7eb9\u70b9\u6570\u636e
            clusteri_cracksLines_points2d_dict_2 = copy.deepcopy(clusteri_cracksLines_points2d_dict_1)
            for i in range(clusteri_cracksLines_points2d_growth_np_4.shape[0]):
                # \u4ece\u5b8f\u89c2\u5411\u91cf\u83b7\u5f97\u4e71\u5e8f\u7684\u6240\u6709\u751f\u957f\u5411\u91cf
                keyi, indexi, sorti = clusteri_cracksLines_points2d_growth_np_4[i, 4:7]
                sta_pointi2d = clusteri_cracksLines_points2d_growth_np_4[i, 2:4] # \u88c2\u7eb9\u7aef\u70b9\u4f5c\u4e3a\u8d77\u70b9
                end_pointi2d = clusteri_cracksLines_points2d_growth_np_4[i, :2] # \u90bb\u63a5\u7c07\u8d28\u5fc3\u4f5c\u4e3a\u7ec8\u70b9
                macro_vectori_np = end_pointi2d - sta_pointi2d
                growth_vectors_np = decompose_to_8_neighbors(macro_vectori_np) # \u6240\u6709\u751f\u957f\u5411\u91cf
                np.random.seed(seed); np.random.shuffle(growth_vectors_np) # \u8bbe\u7f6e\u968f\u673a\u79cd\u5b50\uff0c\u6240\u6709\u751f\u957f\u5411\u91cf\u4e71\u5e8f
                # \u57fa\u4e8e\u8d77\u70b9\u548c\u4e71\u5e8f\u7684\u6240\u6709\u751f\u957f\u5411\u91cf\u751f\u6210\u88c2\u7eb9\u70b9\u6570\u636e
                add_cracki_points2d = [sta_pointi2d]  # \u5305\u542b\u8d77\u70b9
                current_pointi2d = sta_pointi2d.copy()
                for growth_vectori_np in growth_vectors_np:
                    current_pointi2d = current_pointi2d + growth_vectori_np
                    add_cracki_points2d.append(current_pointi2d.copy())
                
                ori_cracki_points2d = clusteri_cracksLines_points2d_dict_2[keyi]
                add_cracki_points2d = np.array(add_cracki_points2d) # \u6b63\u5e8f\uff1a\u88c2\u7eb9\u7aef\u70b9\u2192\u90bb\u63a5\u7c07\u8d28\u5fc3
                if indexi==0 and sorti==0: # \u5934\u90e8\u62fc\u63a5
                    add_cracki_points2d = add_cracki_points2d[::-1] # \u53cd\u5e8f\uff1a\u90bb\u63a5\u7c07\u8d28\u5fc3\u2192\u88c2\u7eb9\u7aef\u70b9
                    new_cracki_points2d = np.concatenate((add_cracki_points2d[:-1], # \u53bb1\u4e2a\u91cd\u590d\u70b9
                                                          ori_cracki_points2d), 
                                                         axis=0)
                elif indexi==0 and sorti==-1: # \u5934\u90e8\u62fc\u63a5
                    add_cracki_points2d = add_cracki_points2d[::-1] # \u53cd\u5e8f\uff1a\u90bb\u63a5\u7c07\u8d28\u5fc3\u2192\u88c2\u7eb9\u7aef\u70b9
                    new_cracki_points2d = np.concatenate((add_cracki_points2d[:-1], # \u53bb1\u4e2a\u91cd\u590d\u70b9
                                                          ori_cracki_points2d), 
                                                         axis=0)
                elif indexi==-1 and sorti==0: # \u5c3e\u90e8\u62fc\u63a5
                    add_cracki_points2d = add_cracki_points2d # \u6b63\u5e8f\uff1a\u88c2\u7eb9\u7aef\u70b9\u2192\u90bb\u63a5\u7c07\u8d28\u5fc3
                    new_cracki_points2d = np.concatenate((ori_cracki_points2d, 
                                                          add_cracki_points2d[1:]), # \u53bb1\u4e2a\u91cd\u590d\u70b9
                                                         axis=0)
                elif indexi==-1 and sorti==-1: # \u5c3e\u90e8\u62fc\u63a5
                    add_cracki_points2d = add_cracki_points2d # \u6b63\u5e8f\uff1a\u88c2\u7eb9\u7aef\u70b9\u2192\u90bb\u63a5\u7c07\u8d28\u5fc3
                    new_cracki_points2d = np.concatenate((ori_cracki_points2d, 
                                                          add_cracki_points2d[1:]), # \u53bb1\u4e2a\u91cd\u590d\u70b9
                                                         axis=0)
                else:
                    print(f"\u4ee3\u7801\u5f02\u5e38\uff1a\u4ea4\u70b9\u7c07\u5916\u62d3\u8282\u70b9\u4f4d\u4e8e\u88c2\u7eb9\u70b9\u4e2d\u95f4\uff1f")
                
                # print(ori_cracki_points2d, add_cracki_points2d, new_cracki_points2d)
                clusteri_cracksLines_points2d_dict_2[keyi] = new_cracki_points2d
                # if keyi==22:
                #     break
            
            """================\u57fa\u4e8e\u4ea4\u70b9\u548c\u7aef\u70b9\u4fe1\u606f\u7684\u88c2\u7f1d\u7c7b\u578b\u5206\u79bb=================="""
            cracks_num = len(list(clusteri_cracksLines_points2d_dict_2.keys())) # \u88c2\u7eb9\u6570
            clusteri_cracksLines_staininum_np = np.zeros((cracks_num, 2)) # \u83b7\u53d6\u88c2\u7eb9\u952e\u5bf9\u5e94\u7684\u7aef\u70b9\u6570\u548c\u4ea4\u70b9\u6570
            for i in range(clusteri_cracksLines_points2d_growth_np_4.shape[0]):
                keyi = int(clusteri_cracksLines_points2d_growth_np_4[i, 4])
                # \u7d2f\u52a0\u8ba1\u7b97\u88c2\u7eb9\u952e\u5bf9\u5e94\u7684\u4ea4\u70b9\u6570
                clusteri_cracksLines_staininum_np[keyi, 1] = clusteri_cracksLines_staininum_np[keyi, 1] + 1
            
            for i in range(clusteri_cracksLines_staininum_np.shape[0]):
                clusteri_cracksLines_staininum_np_i = clusteri_cracksLines_staininum_np[i]
                if clusteri_cracksLines_staininum_np_i[1]==1:
                    # \u88c2\u7eb9\u952e\u5bf9\u5e94\u7684\u4ea4\u70b9\u6570\u4e3a1\uff0c\u5219\u5176\u7aef\u70b9\u6570\u5fc5\u7136\u4e3a1
                    clusteri_cracksLines_staininum_np[i, 0] = 1
                elif clusteri_cracksLines_staininum_np_i[1]==2:
                    pass
                else:
                    print(f"\u4ee3\u7801\u5f02\u5e38\uff1a\u67e5\u8be2\u5230\u7684\u7aef\u70b9\u6570\u4e3a\uff08\u975e1\u62162\uff09\uff1a{clusteri_cracksLines_staininum_np_i[1]}")
            
            clusteri_cracksLines_types_dict_2 = dict() # \u83b7\u53d6\u88c2\u7eb9\u4ea4\u70b9\u6570
            for i in range(clusteri_cracksLines_staininum_np.shape[0]):
                clusteri_cracksLines_staininum_np_i = clusteri_cracksLines_staininum_np[i]
                clusteri_cracksLines_types_dict_2[i] = f"\u7aef\u70b9\u6570{int(clusteri_cracksLines_staininum_np_i[0])}-\u4ea4\u70b9\u6570{int(clusteri_cracksLines_staininum_np_i[1])}"
            
            """======\u6839\u636e\u76f8\u4ea4\u9644\u8fd1\u591a\u88c2\u7eb9\u7ebf\u70b9\u89d2\u5ea6\u5dee\u5224\u65ad\u662f\u5426\u4e3a\u5ef6\u7533\u88c2\u7f1d\uff0c\u662f\u5219\u5408\u5e76======"""
            # len_local_points2d = 3 # \u5224\u65ad\u662f\u5426\u4e3a\u4e00\u6761\u88c2\u7eb9\u7684\u5c40\u90e8\u7ebf\u70b9\u6570
            # midpoints_crackskeys_indexes_dict = dict() # \u50a8\u5b58\u4ea4\u70b9\u7c07\u4e2d\u5fc3\u5bf9\u5e94\u7684\u88c2\u7eb9\u952e\u3001\u4ea4\u70b9\u4f4d\u7f6e\u7d22\u5f15\u3001\u53ca\u5176\u4e0ex\u8f74\u7684\u4ea4\u89d2\u4fe1\u606f
            # # \u57fa\u4e8e\u88c2\u7eb9\u952e\u2014\u2014\u521d\u59cb\u7aef\u70b9\u7d22\u5f15\u2014\u2014\u521d\u59cb\u7aef\u70b9\u2014\u2014\u5bf9\u5e94\u4ea4\u70b9\u7c07\u4e2d\u5fc3\u70b9\u6570\u7ec4\u83b7\u53d6\u6240\u9700\u4fe1\u606f\u2192\u2192\u2192\u6dfb\u52a0\u5939\u89d2\u4fe1\u606f
            # angles_np = list()
            # for i in range(clusteri_cracksLines_points2d_growth_np_4.shape[0]):
            #     clusteri_cracksLines_points2d_growth_np_4_i = clusteri_cracksLines_points2d_growth_np_4[i, :]
            #     midpointi = clusteri_cracksLines_points2d_growth_np_4_i[0:2] # \u4ea4\u70b9\u7c07\u8d28\u5fc3
            #     cracki_key = int(clusteri_cracksLines_points2d_growth_np_4_i[4]) # \u88c2\u7eb9\u952e
            #     cracki_index = int(clusteri_cracksLines_points2d_growth_np_4_i[5]) # \u521d\u59cb\u7aef\u70b9\u7d22\u5f15\uff1a0\u62161
            #     """=====\u83b7\u53d6\u4ea4\u70b9\u7c07\u4e2d\u5fc3\u90bb\u63a5\u88c2\u7eb9\u7684\u5c40\u90e8\u88c2\u7eb9\u7ebf\u5b8f\u89c2\u5411\u91cf\u4e0ex\u8f74\u7684\u5939\u89d2======"""
            #     cracki_points2d = clusteri_cracksLines_points2d_dict_2[cracki_key] # \u5b8c\u6574\u7684\u5206\u652f\u88c2\u7eb9\u70b9\u6570\u7ec4
            #     # \u5229\u7528\u5207\u7247\u5b9e\u73b0\u884c\u9006\u5e8f\uff0c\u786e\u4fdd\u8d77\u4e8e\u4ea4\u70b9\uff0c\u6b62\u4e8e\u7aef\u70b9
            #     cracki_local_points2d = {0: cracki_points2d[:len_local_points2d], 
            #                              -1: cracki_points2d[-len_local_points2d:][::-1]}.get(cracki_index, 
            #                                                                                   cracki_points2d[0:0])                                         
            #     # \u5b8f\u89c2\u5411\u91cf = \u7ec8\u70b9-\u8d77\u70b9 # np.array([[4., 0.]]), shape=(1, 2)
            #     stapoint_i0 = clusteri_cracksLines_points2d_growth_np_4_i[0:2]
            #     endpoint_i0 = clusteri_cracksLines_points2d_growth_np_4_i[2:4]
            #     stapoint_i1, endpoint_i1 = cracki_local_points2d[0], cracki_local_points2d[-1]
            #     # print(stapoint_i0, endpoint_i0, stapoint_i1, endpoint_i1)
            #     counterclockwise_angle0, clockwise_angle0, angle_1800 = self.get_vectors23d01_angles(vector23d0=np.array([1, 0]), 
            #                                                                                          vector23d1=endpoint_i0 - stapoint_i0) # 0, 0, 0
            #     counterclockwise_angle1, clockwise_angle1, angle_1801 = self.get_vectors23d01_angles(vector23d0=np.array([1, 0]), 
            #                                                                                          vector23d1=endpoint_i1 - stapoint_i1)
            #     angles_np.append([stapoint_i0[0], stapoint_i0[1],
            #                       endpoint_i0[0], endpoint_i0[1], counterclockwise_angle0, # \u4ea4\u70b9\u8865\u5168\u88c2\u7eb9\u5939\u89d2
            #                       stapoint_i1[0], stapoint_i1[1],
            #                       endpoint_i1[0], endpoint_i1[1], counterclockwise_angle1]) # \u4ea4\u70b9\u4e34\u8fd1\u88c2\u7eb9\u5939\u89d2
            
            # angles_np = np.array(angles_np)
            # clusteri_cracksLines_points2d_growth_angles_np = np.concatenate((clusteri_cracksLines_points2d_growth_np_4,
            #                                                                  angles_np), axis=1)
            # """clusteri_cracksLines_points2d_growth_angles_np
            #     \u88c2\u7eb9\u952e\u3001\u8865\u5145\u4f4d\u7f6e\u7d22\u5f15\u3001
            #     \u6570\u7ec4\u5217\u6307\u4ee3\uff1a\u7b2c0\u5217\u4e3a\u88c2\u7eb9\u952e\u3001\u7b2c1\u5217\u4e3a\u5916\u62d3\u8282\u70b9\u7d22\u5f15
            #                 \u7b2c2\u548c3\u5217\u4e3a\u5916\u62d3\u8282\u70b9xy\u3001\u7b2c4\u548c5\u5217\u4e3a\u4ea4\u70b9\u7c07\u4e2d\u5fc3\u70b9xy
            #                 \u5f53\u8fc7\u540c\u4ea4\u70b9\u7684\u88c2\u7eb9\u89d2\u5ea6\u5dee\u63a5\u8fd1180\u00b0\u65f6\u5408\u5e76\u5bf9\u5e94\u4e24\u88c2\u7eb9"""
            # clusteri_inipoints2d_dict = dict() # \u5b58\u50a8\u7b2ci\u7c07\u5224\u65ad\u5408\u5e76\u4fe1\u606f\u7684\u5b57\u5178
            # for clusteri_cracksLines_points2d_growth_angles_npi in clusteri_cracksLines_points2d_growth_angles_np:
            #     # print(clusteri_cracksLines_points2d_growth_angles_npi)
            #     keyi = str(clusteri_cracksLines_points2d_growth_angles_npi[0:2].tolist())
            #     if keyi not in list(clusteri_inipoints2d_dict.keys()):
            #         clusteri_inipoints2d_dict[keyi] = [[int(clusteri_cracksLines_points2d_growth_angles_npi[4])],
            #                                            [int(clusteri_cracksLines_points2d_growth_angles_npi[12])],
            #                                            [float(clusteri_cracksLines_points2d_growth_angles_npi[17])]]
            #     else:
            #         clusteri_inipoints2d_dict[keyi][0].append(int(clusteri_cracksLines_points2d_growth_angles_npi[4]))
            #         clusteri_inipoints2d_dict[keyi][1].append(int(clusteri_cracksLines_points2d_growth_angles_npi[12]))
            #         clusteri_inipoints2d_dict[keyi][2].append(float(clusteri_cracksLines_points2d_growth_angles_npi[17]))
            
            # for keyi, valuei in clusteri_inipoints2d_dict.items():
            #     result = find_opposite_pairs(valuei[2], threshold=5.0)
            #     if len(result)>0:
            #         index1, index2 = result[0]
            #         crack1_key, crack2_key = valuei[0][index1], valuei[0][index2]
            #         crack1_index, crack2_index = valuei[1][index1], valuei[1][index2]
            #         # \u68c0\u67e5\u5408\u5e76\u8fc7\u7a0b\u662f\u5426\u6b63\u786e\uff1f
            #         print(crack1_key, crack1_index, crack2_key, crack2_index,
            #               keyi,
            #               clusteri_cracksLines_points2d_dict_2[crack1_key], 
            #               clusteri_cracksLines_points2d_dict_2[crack2_key])
            #         plt.figure()
            #         plt.plot(clusteri_cracksLines_points2d_dict_2[crack1_key][:,0],
            #                  clusteri_cracksLines_points2d_dict_2[crack1_key][:,1], color='red')
            #         plt.plot(clusteri_cracksLines_points2d_dict_2[crack2_key][:,0],
            #                  clusteri_cracksLines_points2d_dict_2[crack2_key][:,1], color='blue')
            
            return clusteri_cracksLines_points2d_dict_2, clusteri_cracksLines_types_dict_2
        
        # \u83b7\u53d6\u5185\u5916\u8f6e\u5ed3\u70b9
        res_list = self.get_outer_inner_contours_for_clusteri_pixels2d(clusteri_pixels2d=clusteri_allpoints2d, 
                                                                       min_num=3, show=show_contours)
        outer_contours_points2d, outer_contours_lines2d, inner_contours_points2d, inner_contours_lines2d = res_list
        """===================================\u83b7\u5f97\u5206\u652f\u88c2\u7eb9\u7684\u4e0d\u5b8c\u5168\u70b9\u6570\u636e================================="""
        # \u6839\u636e\u88c2\u7eb9\u70b9\u7c07\uff0c\u63d0\u53d6\u521d\u59cb\u53ef\u80fd\u62d3\u6251\u8282\u70b9\uff0c\u81ea\u52a8\u5220\u9664\u91cd\u590d\u70b9
        topological_nodes_dict_0 = self.get_ini_topological_nodes_for_pixels2d(clusteri_allpoints2d=inner_contours_points2d, 
                                                                               show_topo_nodes=show_topo_nodes, 
                                                                               show_i3j3=show_i3j3)
        # \u63d0\u53d6\u975e\u4ea4\u70b9\u70b9\u7fa4\u4f5c\u4e3a\u65b0\u7684\u5269\u4f59\u88c2\u7eb9\u70b9\u7c07
        clusteri_leftedpoints2d_0 = np.concatenate((topological_nodes_dict_0[1][0], 
                                                    topological_nodes_dict_0[2][0],
                                                    topological_nodes_dict_0[3][0],), axis=0)
        # \u6839\u636e\u65b0\u5269\u4f59\u88c2\u7eb9\u70b9\u7c07\uff0c\u63d0\u53d6\u65b0\u7684\u53ef\u80fd\u62d3\u6251\u8282\u70b9\uff0c\u81ea\u52a8\u5220\u9664\u91cd\u590d\u70b9
        topological_nodes_dict_1 = self.get_ini_topological_nodes_for_pixels2d(clusteri_allpoints2d=clusteri_leftedpoints2d_0.astype(np.int32), 
                                                                               show_topo_nodes=show_topo_nodes, 
                                                                               show_i3j3=show_i3j3)
        # \u63d0\u53d6\u5b64\u7acb\u70b9\u548c\u7aef\u70b9\u4f5c\u4e3a\u88c2\u7eb9\u8d77\u70b9
        clusteri_startpoints2d_1 = np.concatenate((topological_nodes_dict_1[1][0], 
                                                   topological_nodes_dict_1[2][0],), axis=0)
        # \u63d0\u53d6\u5b64\u7acb\u70b9\u3001\u7aef\u70b9\u3001\u53ca\u4e2d\u95f4\u70b9\u4f5c\u4e3a\u5269\u4f59\u70b9
        clusteri_leftedpoints2d_1 = np.concatenate((topological_nodes_dict_1[1][0], 
                                                    topological_nodes_dict_1[2][0],
                                                    topological_nodes_dict_1[3][0],), axis=0)
        clusteri_cracksLines_points2d_dict_1 = get_clusteri_cracksLines_points2d_dict_1(clusteri_startpoints2d_1, 
                                                                                        clusteri_leftedpoints2d_1,
                                                                                        show_contouri_fracj=show_contouri_fracj,
                                                                                        show_contouri_fracjs=show_contouri_fracjs)
        """=========\u88c2\u7eb9\u7ec8\u70b9\u81f3\u6700\u8fd1\u62d3\u6251\u70b9\u5ef6\u7533\u8865\u5168\u83b7\u5f97\u5206\u652f\u88c2\u7eb9\u7684\u5b8c\u5168\u70b9\u6570\u636e=========="""
        clusteri_cracksLines_types_dict_2 = dict() # \u88c2\u7eb9\u7c7b\u578b\u5b57\u5178
        if clusteri_centers2d_valid_points2d_dict != dict():
            clusteri_centers2d_valid_points2d_dict = clusteri_centers2d_valid_points2d_dict # \u7aef\u70b9\u53ca\u5176\u5bf9\u5e94\u4e2d\u8f74\u7ebf\u70b9\u6570\u636e
            # \u904d\u5386\u4e2d\u8f74\u7ebf\u4ea4\u70b9\u548c\u6709\u6548\u70b9\uff0c\u4e24\u50cf\u7d20\u70b9\u88c2\u7eb9\u751f\u957f\uff1b\u904d\u5386\u6240\u6709\u88c2\u7eb9\u70b9\u6570\u636e\uff0c\u67e5\u627e\u5f85\u62fc\u63a5\u70b9\u6570\u636e\uff0c\u81ea\u52a8\u8f6c\u5411\u62fc\u63a5
            clusteri_cracksLines_points2d_dict_2, clusteri_cracksLines_types_dict_2 = get_clusteri_cracksLines_points2d_dict_2(clusteri_centers2d_valid_points2d_dict, 
                                                                                                                               clusteri_cracksLines_points2d_dict_1,
                                                                                                                               clusteri_cracksLines_types_dict_2,
                                                                                                                               seed=0)
        else: # \u5355\u88c2\u7eb9\u2014\u20142\u4e2a\u7aef\u70b9  
            clusteri_cracksLines_points2d_dict_2 = copy.deepcopy(clusteri_cracksLines_points2d_dict_1)
            for keyi, cracki_points2d in clusteri_cracksLines_points2d_dict_2.items():
                clusteri_cracksLines_types_dict_2[keyi] = f"\u7aef\u70b9\u65702-\u4ea4\u70b9\u65700"
        
        return outer_contours_lines2d, clusteri_cracksLines_points2d_dict_1, clusteri_cracksLines_points2d_dict_2, clusteri_cracksLines_types_dict_2
    
    def get_clusteri_topological_nodes_dict_by_m1(self, clusteri_allpoints2d=np.array([[881, 133],[880, 134],[880, 135],
                                                                                       [880, 136],[880, 137],[880, 138],
                                                                                       [879, 139],[878, 140],[878, 141],
                                                                                       [877, 142],[876, 142],[877, 142],
                                                                                       [878, 141],[878, 140],[879, 139],
                                                                                       [880, 138],[880, 137],[881, 136],
                                                                                       [882, 135],[881, 136],[880, 135],
                                                                                       [880, 134]]),
                                                  show_contours=True,
                                                  show_topo_nodes=True, show_i3j3=False):
        """\u6839\u636e\u7ed9\u5b9a\u7684\u50cf\u7d20\u70b9\u6570\u7ec4\uff0c\u83b7\u53d6\u62d3\u6251\u8282\u70b9\u5b57\u5178\u3002
        \u53c2\u6570:
            - self: \u7c7b\u7684\u5b9e\u4f8b\uff0c\u7528\u4e8e\u8c03\u7528\u7c7b\u7684\u65b9\u6cd5\u3002
            - clusteri_allpoints2d: \u5305\u542b\u6240\u6709\u50cf\u7d20\u70b9\u7684\u4e8c\u7ef4\u6570\u7ec4\u3002
            - show_contours: (\u53ef\u9009) \u662f\u5426\u663e\u793a\u8f6e\u5ed3\u56fe\u50cf\uff0c\u9ed8\u8ba4\u4e3a True\u3002
            - show_topo_nodes: (\u53ef\u9009) \u662f\u5426\u663e\u793a\u62d3\u6251\u8282\u70b9\u56fe\u50cf\uff0c\u9ed8\u8ba4\u4e3a True\u3002
            - show_i3j3: (\u53ef\u9009) \u662f\u5426\u663e\u793a\u5c40\u90e8 i3j3 \u77e9\u9635\u56fe\u50cf\uff0c\u9ed8\u8ba4\u4e3a False\u3002
        \u8fd4\u56de:
            - topological_nodes_dict_n: \u5305\u542b\u62d3\u6251\u8282\u70b9\u4fe1\u606f\u7684\u5b57\u5178\u3002
        \u793a\u4f8b\uff1a
            topological_nodes_dict_n, centers2d_valid_points2d_dict = self.get_clusteri_topological_nodes_dict_by_m1(clusteri_allpoints2d=np.array([[881, 133],[880, 134],[880, 135],
                                                                                                                                                    [880, 136],[880, 137],[880, 138],
                                                                                                                                                    [879, 139],[878, 140],[878, 141],
                                                                                                                                                    [877, 142],[876, 142],[877, 142],
                                                                                                                                                    [878, 141],[878, 140],[879, 139],
                                                                                                                                                    [880, 138],[880, 137],[881, 136],
                                                                                                                                                    [882, 135],[881, 136],[880, 135],
                                                                                                                                                    [880, 134]]),
                                                                                                                     show_contours=True,
                                                                                                                     show_topo_nodes=True, show_i3j3=False)
        """
        # \u83b7\u53d6\u5185\u5916\u8f6e\u5ed3\u70b9
        res_list = self.get_outer_inner_contours_for_clusteri_pixels2d(clusteri_pixels2d=clusteri_allpoints2d, 
                                                                       min_num=3, show=show_contours)
        outer_contours_points2d, outer_contours_lines2d, inner_contours_points2d, inner_contours_lines2d = res_list
        """===================================\u83b7\u5f97\u5206\u652f\u88c2\u7eb9\u7684\u4e0d\u5b8c\u5168\u70b9\u6570\u636e================================="""
        # \u6839\u636e\u88c2\u7eb9\u70b9\u7c07\uff0c\u63d0\u53d6\u521d\u59cb\u53ef\u80fd\u62d3\u6251\u8282\u70b9\uff0c\u81ea\u52a8\u5220\u9664\u91cd\u590d\u70b9
        topological_nodes_dict_0 = self.get_ini_topological_nodes_for_pixels2d(clusteri_allpoints2d=inner_contours_points2d, 
                                                                               show_topo_nodes=show_topo_nodes, 
                                                                               show_i3j3=show_i3j3)
        # \u63d0\u53d6\u4ea4\u70b9\u70b9\u7fa4
        clusteri_inipoints2d_0 = np.concatenate((topological_nodes_dict_0[4][0], 
                                                 topological_nodes_dict_0[5][0],
                                                 topological_nodes_dict_0[6][0],
                                                 topological_nodes_dict_0[7][0],
                                                 topological_nodes_dict_0[8][0],
                                                 topological_nodes_dict_0[9][0],), axis=0)
        clusteri_has_intpoints2d_0 = isinstance(clusteri_inipoints2d_0, np.ndarray) and\
                                                  clusteri_inipoints2d_0.ndim==2 and\
                                                      clusteri_inipoints2d_0.shape[0]>0
        topological_nodes_dict_n = {1: [topological_nodes_dict_0[1][0],  ",",    2000, 'r',     '(1-0) \u5b64\u7acb\u70b9   '], # \u88c2\u7f1d\u5b64\u7acb\u70b9
                                    2: [topological_nodes_dict_0[2][0],  "s",    1300, 'r',     '(2-1) \u7aef\u70b9     '], # \u88c2\u7f1d\u7aef\u70b9
                                    3: [topological_nodes_dict_0[3][0],  "o",    1000, 'k',     '(3-2) \u4e2d\u95f4\u70b9   '], # \u88c2\u7f1d\u4e2d\u95f4\u70b9
                                    4: [np.empty((0, 2)),  "1",    1600, 'g',     '(4-3) Y\u578b\u4ea4\u70b9  '], # \u2137\u578b\u4ea4\u70b9
                                    5: [np.empty((0, 2)),  "x",    1800, 'b',     '(5-4) X\u578b\u4ea4\u70b9  '], # X\u578b\u4ea4\u70b9
                                    6: [np.empty((0, 2)),  "*",    2000, 'c',     '(6-5) \u2605\u578b\u4ea4\u70b9 '], # \u2605\u578b\u4ea4\u70b9
                                    7: [np.empty((0, 2)),  "h",    2200, 'm',     '(7-6) *\u578b\u4ea4\u70b9  '], # *\u578b\u4ea4\u70b9
                                    8: [np.empty((0, 2)),  "|",    2400, 'y',     '(8-7) 7\u5c04\u7ebf\u4ea4\u70b9'], # 7\u5c04\u7ebf\u4ea4\u70b9
                                    9: [np.empty((0, 2)),  "8",    2600, 'pink',  '(9-8) 8\u5c04\u7ebf\u4ea4\u70b9'], # 8\u5c04\u7ebf\u4ea4\u70b9
                                    10: [np.empty((0, 2)),  "8",   2800, 'pink',  '(10-9) 9\u5c04\u7ebf\u4ea4\u70b9'], # 9\u5c04\u7ebf\u4ea4\u70b9
                                    11: [np.empty((0, 2)),  "8",   3000, 'pink',  '(11-10) 10\u5c04\u7ebf\u4ea4\u70b9'], # 10\u5c04\u7ebf\u4ea4\u70b9
                                    12: [np.empty((0, 2)),  "8",   3200, 'pink',  '(12-11) 11\u5c04\u7ebf\u4ea4\u70b9'], # 11\u5c04\u7ebf\u4ea4\u70b9
                                    13: [np.empty((0, 2)),  "8",   3400, 'pink',  '(13-12) 12\u5c04\u7ebf\u4ea4\u70b9']} # 12\u5c04\u7ebf\u4ea4\u70b9
        # \u5b58\u5728\u4ea4\u70b9\u65f6\u6839\u636e\u6bcf\u4e2a\u4ea4\u70b9\u7c07\u548c\u9aa8\u67b6\u7ebf\u786e\u5b9a\u4ea4\u70b9\u7c7b\u578b\uff0c\u5426\u5219\u5219\u4e0d\u9700\u8981\u66f4\u65b0\u62d3\u6251\u8282\u70b9
        if clusteri_has_intpoints2d_0:
            # step1: \u6839\u636e\u516b\u90bb\u57df\u63d0\u53d6\u4ea4\u70b9\u7c07
            clusteri_inipoints2d_0_imagei0255 = self.get_binary_imagei0255_from_pixels2di(pixels2di=clusteri_inipoints2d_0)
            inverted_clusteri_inipoints2d_0_imagei0255 = cv2.bitwise_not(clusteri_inipoints2d_0_imagei0255) # \u53d6\u53cd\u64cd\u4f5c
            labels, stats, centroids, colored_img, imagei_pixels_XsYs_dict_0 = self.get_connected_components_for_imagei(imagei=inverted_clusteri_inipoints2d_0_imagei0255, 
                                                                                                                        show=False)
            # step2: \u6839\u636e\u516b\u90bb\u57df\u63d0\u53d6\u4ea4\u70b9\u7c07\u7684\u5916\u5ef6\u8f6e\u5ed3\u70b9\uff0c\u53ca\u5176\u8d28\u5fc3
            imagei_pixels_XsYs_dict_1 = dict() # \u4ea4\u70b9\u5916\u5ef6\u8f6e\u5ed3\u70b9
            centers_np = list()
            for keyi, clusterj_inipoints2d_0 in imagei_pixels_XsYs_dict_0.items():
                # print(keyi, clusterj_inipoints2d_0)
                # \u5b9a\u4e49\u516b\u90bb\u57df\u70b9\u7684\u504f\u79fb\u91cf
                neighbor_offsets = [(-1, -1), (-1, 0), (-1, 1), (0, -1), (0, 1), (1, -1), (1, 0), (1, 1)]
                # \u8ba1\u7b97\u6240\u6709\u8001\u50cf\u7d20\u70b9\u7684\u516b\u90bb\u57df\u70b9
                new_points_set = set()
                for clusterj_inipointi2d_0 in clusterj_inipoints2d_0:
                    x, y = clusterj_inipointi2d_0
                    for dx, dy in neighbor_offsets:
                        new_points_set.add((x + dx, y + dy))
                
                # \u5c06\u8001\u50cf\u7d20\u70b9\u8f6c\u6362\u4e3a\u96c6\u5408\uff0c\u4ee5\u4fbf\u4e8e\u96c6\u5408\u64cd\u4f5c
                clusterj_inipoints2d_0_set = set(map(tuple, clusterj_inipoints2d_0))
                # \u4ece\u65b0\u7684\u90bb\u57df\u70b9\u96c6\u5408\u4e2d\u53bb\u9664\u8001\u50cf\u7d20\u70b9
                new_points_without_old = new_points_set - clusterj_inipoints2d_0_set
                # \u5c06\u7ed3\u679c\u8f6c\u6362\u4e3aNumPy\u6570\u7ec4\u5e76\u6253\u5370
                clusterj_inipoints2d_0 = np.array(list(new_points_without_old))
                imagei_pixels_XsYs_dict_1[keyi] = clusterj_inipoints2d_0
                # \u8ba1\u7b97\u8f6e\u5ed3\u70b9\u7684\u5e73\u5747\u503c---\u8d28\u5fc3
                centers_np.append(np.mean(clusterj_inipoints2d_0, axis=0))                
            
            centers_np = np.array(centers_np)
            # step3: \u6839\u636e\u9aa8\u67b6\u70b9\uff0c\u4ece\u5916\u5ef6\u8f6e\u5ed3\u70b9\u63d0\u53d6\u6709\u6548\u5916\u5ef6\u8f6e\u5ed3\u70b9
            clusteri_inner_contours_points2d_imagei01 = self.get_binary_imagei0255_from_pixels2di(pixels2di=inner_contours_points2d)/255
            imagei_pixels_XsYs_dict_2 = dict() # \u6709\u6548\u7684\u4ea4\u70b9\u5916\u5ef6\u8f6e\u5ed3\u70b9
            for keyi, clusterj_inipoints2d_1 in imagei_pixels_XsYs_dict_1.items():
                clusterj_inipoints2d_2 = list()
                for clusterj_inipointi2d_1 in clusterj_inipoints2d_1:
                    if clusteri_inner_contours_points2d_imagei01[clusterj_inipointi2d_1[0],
                                                                 clusterj_inipointi2d_1[1]]==1:
                        clusterj_inipoints2d_2.append(clusterj_inipointi2d_1)
                
                imagei_pixels_XsYs_dict_2[keyi] = np.array(clusterj_inipoints2d_2)
            
            # step4: \u6839\u636e\u6709\u6548\u5916\u5ef6\u8f6e\u5ed3\u70b9\u5206\u7c7b\u4ea4\u70b9\u7c07\u7684\u8d28\u5fc3\u70b9
            valid_points2d_list = list(imagei_pixels_XsYs_dict_2.values())
            centers2d_valid_points2d_dict = dict()
            for i in range(len(valid_points2d_list)):
                len_valuei = len(valid_points2d_list[i])
                centeri2d_np = np.floor(centers_np[i] + 0.5).astype(int)
                topological_nodes_dict_n[len_valuei+1][0] = np.concatenate((topological_nodes_dict_n[len_valuei+1][0], 
                                                                            np.array([centeri2d_np]),), axis=0)
                centers2d_valid_points2d_dict[str(centeri2d_np.tolist())]=valid_points2d_list[i]
            
            if show_topo_nodes:
                figi = self.plot_colored_pixels2d_list(figi=None, figi_size=(175, 175), location=(2, 2, 1), 
                                                       save_name="\u88c2\u7f1d\u9aa8\u67b6\u7ebf\u7684\u521d\u59cb\u4ea4\u70b9\u793a\u610f\u56fe", 
                                                       pixels2d_list=list(imagei_pixels_XsYs_dict_0.values()))
                figi = self.plot_colored_pixels2d_list(figi=figi, figi_size=(175, 175), location=(2, 2, 2), 
                                                       save_name="\u88c2\u7f1d\u9aa8\u67b6\u7ebf\u7684\u521d\u59cb\u4ea4\u70b9\u793a\u610f\u56fe", 
                                                       pixels2d_list=list(imagei_pixels_XsYs_dict_1.values()))
                figi = self.plot_colored_pixels2d_list(figi=figi, figi_size=(175, 175), location=(2, 2, 3), 
                                                       save_name="\u88c2\u7f1d\u9aa8\u67b6\u7ebf\u7684\u521d\u59cb\u4ea4\u70b9\u793a\u610f\u56fe", 
                                                       pixels2d_list=list(imagei_pixels_XsYs_dict_2.values()))
                figi = self.plot_topological_nodes(figi=figi, figi_size=(175, 175), location=(2, 2, 4), 
                                                   save_name="\u88c2\u7eb9\u7f51\u7edc\u62d3\u6251\u8282\u70b9\u793a\u610f\u56fe", pixels2di=inner_contours_points2d, 
                                                   topological_nodes_dict=topological_nodes_dict_n)
        
        else:
            centers2d_valid_points2d_dict = dict()
        
        return topological_nodes_dict_n, centers2d_valid_points2d_dict
    
    #%%%===\u57fa\u4e8eshapely\u7684\u4e2d\u8f74\u7ebf\u88c2\u7f1d\u5bbd\u5ea6\u6c42\u89e3\u51fd\u6570\uff0c\u5b58\u5728\u95ee\u9898\uff0c\u672a\u4f7f\u7528
    def get_midpointi_tangent_linei_points2d(self, point2d1, point2d2, bbox2d=[10,10,100,100]):
        """\u8ba1\u7b97\u7ebf\u6bb5 point2d1 \u548c point2d2 \u7684\u5207\u7ebf\uff0c\u5e76\u8fd4\u56de\u5207\u7ebf\u4e0e\u77e9\u5f62\u6846\u7684\u7aef\u70b9\u3002
        \u53c2\u6570:
            - point2d1 (tuple): \u7ebf\u6bb5\u7684\u7b2c\u4e00\u4e2a\u70b9 (x1, y1)\u3002
            - point2d2 (tuple): \u7ebf\u6bb5\u7684\u7b2c\u4e8c\u4e2a\u70b9 (x2, y2)\u3002
            - bbox2d: \u76ee\u6807\u8fb9\u754c\u6846\uff0c\u4ee5 [x_min, y_min, x_max, y_max] \u7684\u683c\u5f0f\u7ed9\u51fa\u3002
        \u8fd4\u56de:
            tuple: \u5207\u7ebf\u7684\u7aef\u70b9 (linei_points2d)\u3002
        \u793a\u4f8b\uff1a
            linei_points2d = get_midpointi_tangent_linei_points2d(point2d1, point2d2)
        """
        # \u89e3\u5305\u8fb9\u754c\u6846\u7684\u5750\u6807
        x_min, y_min, x_max, y_max = bbox2d
        # \u5c06\u70b9\u8f6c\u6362\u4e3a NumPy \u6570\u7ec4
        point2d1 = np.array(point2d1)
        point2d2 = np.array(point2d2)
        # \u8ba1\u7b97\u4e2d\u95f4\u70b9
        midpoint = (point2d1[0] + point2d2[0]) / 2, (point2d1[1] + point2d2[1]) / 2
        # \u8ba1\u7b97\u7ebf\u6bb5\u7684\u659c\u7387\u548c\u5782\u76f4\u659c\u7387
        dx = point2d2[0] - point2d1[0]
        dy = point2d2[1] - point2d1[1]
        # \u5782\u76f4\u5207\u7ebf\u65b9\u7a0b\uff1ay - y0 = k(x - x0)
        if dx == 0:  # \u539f\u59cb\u7ebf\u6bb5\u4e3a\u5782\u76f4\u7ebf\u6bb5\uff0c\u5176\u5207\u7ebf\u4e3a\u6c34\u5e73\u7ebf
            # tangent_slope = np.inf  # \u659c\u7387\u4e3a\u65e0\u7a77\u5927
            linei_points2d = np.array([[x_min, midpoint[1]], [x_max, midpoint[1]]])  # \u5207\u7ebf\u7aef\u70b9
        elif dy == 0:  # \u539f\u59cb\u7ebf\u6bb5\u4e3a\u6c34\u5e73\u7ebf\u6bb5\uff0c\u5176\u5207\u7ebf\u4e3a\u5782\u76f4\u7ebf
            # tangent_slope = 0  # \u659c\u7387\u4e3a0
            linei_points2d = np.array([[midpoint[0], y_min], [midpoint[0], y_max]])  # \u5207\u7ebf\u7aef\u70b9
        else:
            tangent_slope = -dx / dy  # \u8ba1\u7b97\u5207\u7ebf\u659c\u7387
            # \u4f7f\u7528\u5207\u7ebf\u659c\u7387\u548c\u4e2d\u95f4\u70b9\u8ba1\u7b97\u5207\u7ebf\u7aef\u70b9
            linei_points2d = np.array([[x_min, tangent_slope * (x_min - midpoint[0]) + midpoint[1]],
                                        [x_max, tangent_slope * (x_max - midpoint[0]) + midpoint[1]]])
      
        # \u8fd4\u56de\u5207\u7ebf\u7684\u7aef\u70b9
        return linei_points2d
    
    def get_intersection_points2d_from_polygoni_linei(self, polygoni_points2d=np.array([[0,0],[0,1],[1,1], [1,0]]),
                                                      linei_points2d=np.array([[0.5,-1],[0.5,2]]), 
                                                      show=True):
        """\u8ba1\u7b97\u591a\u8fb9\u5f62\u548c\u7ebf\u6bb5\u7684\u4ea4\u70b9\uff0c\u5e76\u8fd4\u56de\u4ea4\u70b9\u5750\u6807\u3002
        \u53c2\u6570:
            - polygoni_points2d (numpy.ndarray): \u591a\u8fb9\u5f62\u7684\u9876\u70b9\u5750\u6807\uff0c\u5f62\u72b6\u4e3a (n, 2)\u3002
            - linei_points2d (numpy.ndarray): \u7ebf\u6bb5\u7684\u7aef\u70b9\u5750\u6807\uff0c\u5f62\u72b6\u4e3a (2, 2)\u3002
            - show (bool): \u662f\u5426\u663e\u793a\u7ed3\u679c\u56fe\u50cf\uff0c\u9ed8\u8ba4\u4e3a True\u3002
        \u8fd4\u56de:
            - intersection_points2d (numpy.ndarray): \u4ea4\u70b9\u5750\u6807\uff0c\u5f62\u72b6\u4e3a (m, 2)\u3002
        \u793a\u4f8b\uff1a
            intersection_points2d = self.get_intersection_points2d_from_polygoni_linei(polygoni_points2d=np.array([[0,0],[0,1],[1,1], [1,0]]),
                                                                                       linei_points2d=np.array([[0.5,-1],[0.5,2]]), show=True)
            for keyi, fraci_points2d_vectors2d in fracs_points2d_vectors2d_dict.items():
                for i in range(fraci_points2d_vectors2d.shape[0]-1):
                    tangent_linei_points2d = self.get_midpointi_tangent_linei_points2d(point2d1=fraci_points2d_vectors2d[i,:2], 
                                                                             point2d2=fraci_points2d_vectors2d[i+1,:2], 
                                                                             bbox2d=[min_pixels2d[0],min_pixels2d[1],
                                                                                     max_pixels2d[0],max_pixels2d[1]])
                    intersection_points2d = self.get_intersection_points2d_from_polygoni_linei(polygoni_points2d=external_contour0,
                                                                                               linei_points2d=tangent_linei_points2d,
                                                                                               show=True)
        """
        # \u4f7f\u7528 Shapely \u5e93\u521b\u5efa\u591a\u8fb9\u5f62\u548c\u7ebf\u6bb5\u5bf9\u8c61
        polygoni = shapely.geometry.Polygon(polygoni_points2d)
        linei = shapely.geometry.LineString(linei_points2d)
        # \u8ba1\u7b97\u591a\u8fb9\u5f62\u548c\u7ebf\u6bb5\u7684\u4ea4\u70b9
        intersection = linei.intersection(polygoni)
        # \u83b7\u53d6\u4ea4\u70b9\uff0c\u5e76\u8f6c\u6362\u4e3a\u70b9\u6570\u636e
        intersection_points2d = np.array(intersection.bounds).reshape(-1, 2)
        if show:
            # \u6253\u5370\u4ea4\u70b9\u548c\u4ea4\u70b9\u5750\u6807
            print(f"\u76f8\u4ea4\u70b9\u6570\uff1a{len(intersection_points2d)}")
            # \u521b\u5efa\u4e00\u4e2a\u56fe\u5f62\u548c\u5b50\u56fe
            fig, axi = plt.subplots()
            # \u7ed8\u5236\u591a\u8fb9\u5f62
            axi.set_title(f"{intersection_points2d}")
            axi.fill(polygoni_points2d[:, 1], polygoni_points2d[:, 0], 'b')  # \u4f7f\u7528 y \u5750\u6807\u4f5c\u4e3a x \u8f74\uff0cx \u5750\u6807\u4f5c\u4e3a y \u8f74
            # \u7ed8\u5236\u7ebf\u6bb5
            axi.plot(linei_points2d[:, 1], linei_points2d[:, 0], "g")  # \u4f7f\u7528 y \u5750\u6807\u4f5c\u4e3a x \u8f74\uff0cx \u5750\u6807\u4f5c\u4e3a y \u8f74
            # \u7ed8\u5236\u4ea4\u70b9
            axi.plot(intersection_points2d[:, 1], intersection_points2d[:, 0], marker='o', linestyle='-', color='r')  # \u4f7f\u7528 y \u5750\u6807\u4f5c\u4e3a x \u8f74\uff0cx \u5750\u6807\u4f5c\u4e3a y \u8f74
            # \u8bbe\u7f6ex\u8f74\u8303\u56f4\uff0c\u4ece min_pixels2di[1]-2 \u5230 min_pixels2di[1]+max(dxdy)+2
            # axi.set_xlim(min_pixels2di[1]-2, min_pixels2di[1]+max(dxdy)+2)
            # \u8bbe\u7f6ey\u8f74\u8303\u56f4\uff0c\u4ece min_pixels2di[0]-2 \u5230 min_pixels2di[0]+max(dxdy)+2
            # axi.set_ylim(min_pixels2di[0]-2, min_pixels2di[0]+max(dxdy)+2)
            # \u53cd\u8f6c y \u8f74\uff0c\u4f7f\u56fe\u50cf\u663e\u793a\u6b63\u786e
            axi.invert_yaxis()
        
        return intersection_points2d
    
    #%%%===\u81ea\u5b9a\u4e49\u4e2d\u8f74\u7ebf\u88c2\u7f1d\u5bbd\u5ea6\u6c42\u89e3\u51fd\u6570\uff1a\u67e5\u627e\u4e2d\u8f74\u7ebf\u7ebf\u6bb5\u4e2d\u70b9\u5904\u6cd5\u5411\u548c\u5207\u5411\u7ebf\u65b9\u7a0b\u2192\u5229\u7528\u4e2d\u70b9\u5904\u6cd5\u5411\u7ebf\u65b9\u7a0b\u5224\u65ad\u5916\u8f6e\u5ed3\u4ea4\u70b9\u2192\u7ee7\u800c\u627e\u5230\u4e2d\u70b9\u5904\u5207\u7ebf\u4e24\u4fa7\u6700\u8fd1\u76841\u4e2a\u70b9\u6216\u5355\u4fa72\u4e2a\u70b9
    def get_cross_line12_paras_from_linei(self, points2d_12, show=True):
        """\u8ba1\u7b97\u7ebf\u6bb5\u7684\u4e2d\u70b9\u3001\u5207\u5411\u76f4\u7ebf\u548c\u6cd5\u5411\u76f4\u7ebf\u53c2\u6570\uff0c\u5e76\u53ef\u89c6\u5316\u7ed3\u679c\u3002
        \u53c2\u6570:
            - points2d_12: \u7ebf\u6bb5\u7684\u4e24\u4e2a\u70b9\u7684 NumPy \u6570\u7ec4\uff0c\u5f62\u72b6\u4e3a (2, 2)\u3002
        \u8fd4\u56de:
            - tuple: (\u4e2d\u70b9\u5750\u6807, \u5207\u5411\u65b9\u7a0b\u53c2\u6570, \u6cd5\u5411\u65b9\u7a0b\u53c2\u6570)
        \u629b\u51fa:
            - ValueError: \u8f93\u5165\u70b9\u7ef4\u5ea6\u4e0d\u6b63\u786e
        \u793a\u4f8b:
            midpoint, tangent_line, normal_line = self.get_cross_line12_paras_from_linei(points2d_12=np.array([[2, 4], [6, 8]]), show=True)
        """
        # \u68c0\u67e5\u8f93\u5165\u6570\u7ec4\u7684\u5f62\u72b6
        if points2d_12.shape != (2, 2):
            raise ValueError("\u8f93\u5165\u6570\u7ec4\u5fc5\u987b\u662f\u5f62\u72b6\u4e3a (2, 2) \u7684 NumPy \u6570\u7ec4")
        
        # \u8ba1\u7b97\u4e2d\u70b9
        midpoint = (points2d_12[0,:] + points2d_12[1,:]) / 2
        # \u8ba1\u7b97\u7ebf\u6bb5\u65b9\u5411\u5411\u91cf
        direction = points2d_12[1,:] - points2d_12[0,:]
        # \u5207\u5411\u76f4\u7ebf\u65b9\u7a0b (\u5e73\u884c\u4e8e\u7ebf\u6bb5)
        # \u65b9\u7a0b\u5f62\u5f0f: ax + by + c = 0
        tangent_a = direction[1]  # \u65b9\u5411\u5411\u91cf\u7684y\u5206\u91cf
        tangent_b = -direction[0]  # \u65b9\u5411\u5411\u91cf\u7684x\u5206\u91cf\u53d6\u8d1f
        tangent_c = -(tangent_a * midpoint[0] + tangent_b * midpoint[1])
        tangent_line = [tangent_a, tangent_b, tangent_c]
        # \u6cd5\u5411\u76f4\u7ebf\u65b9\u7a0b (\u5782\u76f4\u4e8e\u7ebf\u6bb5)
        normal_a = direction[0]  # \u65b9\u5411\u5411\u91cf\u7684x\u5206\u91cf
        normal_b = direction[1]  # \u65b9\u5411\u5411\u91cf\u7684y\u5206\u91cf
        normal_c = -(normal_a * midpoint[0] + normal_b * midpoint[1])
        normal_line = [normal_a, normal_b, normal_c]
        if show: 
            # \u8f93\u51fa\u8ba1\u7b97\u7ed3\u679c
            print("\u4e2d\u70b9:", midpoint)
            print("\u5207\u5411\u76f4\u7ebf\u65b9\u7a0b:", tangent_line)
            print("\u6cd5\u5411\u76f4\u7ebf\u65b9\u7a0b:", normal_line)
            # \u53ef\u89c6\u5316
            # \u521b\u5efa\u56fe\u5f62
            figi = self.plot_setup_for_figi(figi=None, figi_size=(175,175))
            axi = figi.add_subplot(1,1,1)  # \u5728\u6307\u5b9a\u4f4d\u7f6e\u6dfb\u52a0\u5b50\u56fe
            # \u7ed8\u5236\u539f\u59cb\u7ebf\u6bb5
            plt.plot([points2d_12[0,0], points2d_12[1,0]], 
                     [points2d_12[0,1], points2d_12[1,1]], 'b-', linewidth=2, label='\u7ebf\u6bb5')
            # \u7ed8\u5236\u4e2d\u70b9
            plt.plot(midpoint[0], midpoint[1], 'ro', markersize=8, label='\u4e2d\u70b9')
            # \u8ba1\u7b97\u663e\u793a\u8303\u56f4\uff0c\u786e\u4fdd\u6240\u6709\u76f4\u7ebf\u5728\u89c6\u56fe\u4e2d\u53ef\u89c1
            x_min = min(points2d_12[0,0], points2d_12[1,0]) - 5
            x_max = max(points2d_12[0,0], points2d_12[1,0]) + 5
            y_min = min(points2d_12[0,1], points2d_12[1,1]) - 5
            y_max = max(points2d_12[0,1], points2d_12[1,1]) + 5
            # \u7ed8\u5236\u5207\u5411\u76f4\u7ebf
            x_vals = np.linspace(x_min, x_max, 100)
            if tangent_line[1] != 0:  # by \u2260 0
                y_vals_tangent = (-tangent_line[0] * x_vals - tangent_line[2]) / tangent_line[1]
                plt.plot(x_vals, y_vals_tangent, 'g--', linewidth=1.5, label='\u5207\u5411\u76f4\u7ebf')
            else:  # \u5782\u76f4\u7ebf
                x_val = -tangent_line[2] / tangent_line[0]
                plt.axvline(x=x_val, color='g', linestyle='--', linewidth=1.5, label='\u5207\u5411\u76f4\u7ebf')
            
            # \u7ed8\u5236\u6cd5\u5411\u76f4\u7ebf
            if normal_line[1] != 0:  # by \u2260 0
                y_vals_normal = (-normal_line[0] * x_vals - normal_line[2]) / normal_line[1]
                plt.plot(x_vals, y_vals_normal, 'm--', linewidth=1.5, label='\u6cd5\u5411\u76f4\u7ebf')
            else:  # \u5782\u76f4\u7ebf
                x_val = -normal_line[2] / normal_line[0]
                plt.axvline(x=x_val, color='m', linestyle='--', linewidth=1.5, label='\u6cd5\u5411\u76f4\u7ebf')
            
            # \u8bbe\u7f6e\u56fe\u5f62\u5c5e\u6027
            plt.grid(True)
            # \u8bbe\u7f6e\u56fa\u5b9a\u6570\u636e\u7eb5\u6a2a\u6bd4
            plt.axis('equal')
            # plt.xlim(x_min, x_max)
            # plt.ylim(y_min, y_max)
            plt.xlabel('X')
            plt.ylabel('Y')
            plt.title('\u7ebf\u6bb5\u3001\u4e2d\u70b9\u3001\u5207\u5411\u76f4\u7ebf\u548c\u6cd5\u5411\u76f4\u7ebf\u53ef\u89c6\u5316')
            plt.legend()
            axi.invert_yaxis()
            plt.show()
        
        return midpoint, tangent_line, normal_line
    
    def get_intersections_from_linei_lines(self, linei_paras, lines_points2d, show=True):
        """\u627e\u5230\u4e0e\u7ed9\u5b9a\u76f4\u7ebf\u76f8\u4ea4\u7684\u7ebf\u6bb5\u53ca\u5176\u4ea4\u70b9
        \u529f\u80fd:
            - \u4f7f\u7528NumPy\u9ad8\u6548\u68c0\u6d4b\u4e00\u6761\u76f4\u7ebf\u4e0e\u591a\u6761\u7ebf\u6bb5\u7684\u4ea4\u70b9
            - \u8fd4\u56de\u76f8\u4ea4\u7684\u7ebf\u6bb5\u53ca\u5176\u4ea4\u70b9\u5750\u6807
        \u53c2\u6570:
            - linei_paras : numpy.ndarray or list
                \u76f4\u7ebf\u65b9\u7a0b\u7cfb\u6570 [a, b, c]\uff0c\u8868\u793a ax + by + c = 0
            - lines_points2d : numpy.ndarray
                \u7ebf\u6bb5\u7684\u7aef\u70b9\u5750\u6807\u6570\u7ec4\uff0c\u5f62\u72b6\u4e3a (n, 4)\uff0c\u6bcf\u884c\u4e3a [x1, y1, x2, y2]
        \u8fd4\u56de:
            tuple: 
            - intersecting_segments: \u76f8\u4ea4\u7ebf\u6bb5\u7684\u7d22\u5f15\u6570\u7ec4
            - intersection_points: \u5bf9\u5e94\u7684\u4ea4\u70b9\u5750\u6807\u6570\u7ec4
        \u629b\u51fa:
            - ValueError: \u8f93\u5165\u53c2\u6570\u7c7b\u578b\u6216\u5f62\u72b6\u4e0d\u6b63\u786e\u65f6
        \u793a\u4f8b:
            >>> line = [1, -1, 0]  # x - y = 0
            >>> segments = np.array([[0,0,2,2], [1,0,3,2], [4,0,4,4]])
            >>> intersect_indices, points = get_intersections_from_linei_lines(linei_paras=line, lines_points2d=segments, show=True)
        """
        # \u5c06\u76f4\u7ebf\u65b9\u7a0b\u8f6c\u6362\u4e3anumpy\u6570\u7ec4
        a, b, c = np.array(linei_paras, dtype=float)
        # \u9a8c\u8bc1\u8f93\u5165
        lines_points2d = np.asarray(lines_points2d)
        if lines_points2d.ndim != 2 or lines_points2d.shape[1] != 4:
            raise ValueError("\u7ebf\u6bb5\u6570\u7ec4\u5fc5\u987b\u662f nx4 \u7684\u5f62\u72b6")
        
        # \u63d0\u53d6\u7ebf\u6bb5\u7aef\u70b9\u5750\u6807
        x1, y1 = lines_points2d[:, 0], lines_points2d[:, 1]
        x2, y2 = lines_points2d[:, 2], lines_points2d[:, 3]
        # \u8ba1\u7b97\u76f4\u7ebf\u65b9\u7a0b\u503c
        d1 = a * x1 + b * y1 + c
        d2 = a * x2 + b * y2 + c
        # \u4f7f\u7528\u5411\u91cf\u5316\u65b9\u6cd5\u627e\u5230\u76f8\u4ea4\u7684\u7ebf\u6bb5
        intersect_mask = (d1 * d2 <= 0)
        intersecting_segments = np.where(intersect_mask)[0]
        # \u8ba1\u7b97\u4ea4\u70b9
        if len(intersecting_segments) > 0:
            # \u5904\u7406\u7ebf\u6027\u63d2\u503c
            x1_intersect, y1_intersect = x1[intersect_mask], y1[intersect_mask]
            x2_intersect, y2_intersect = x2[intersect_mask], y2[intersect_mask]
            d1_intersect, d2_intersect = d1[intersect_mask], d2[intersect_mask]
            # \u907f\u514d\u9664\u96f6
            t = np.abs(d1_intersect) / (np.abs(d1_intersect) + np.abs(d2_intersect))
            # \u8ba1\u7b97\u4ea4\u70b9\u5750\u6807
            intersection_points = np.column_stack([x1_intersect + t * (x2_intersect - x1_intersect),
                                                   y1_intersect + t * (y2_intersect - y1_intersect)])
            # \u5904\u7406\u7ebf\u6bb5\u6070\u597d\u5728\u76f4\u7ebf\u4e0a\u7684\u7279\u6b8a\u60c5\u51b5
            special_mask = np.abs(d1_intersect - d2_intersect) < 1e-10
            if np.any(special_mask):
                intersection_points[special_mask] = (
                        np.column_stack([x1_intersect, y1_intersect]) + 
                        np.column_stack([x2_intersect, y2_intersect])
                                    )[special_mask] / 2
                # \u4f7f\u7528numpy.unique\u5220\u9664\u91cd\u590d\u884c
                intersection_points = np.unique(intersection_points, axis=0)
            
            # \u53ef\u89c6\u5316
            if show:
                figi = self.plot_setup_for_figi(figi=None, figi_size=(175,175))
                axi = figi.add_subplot(1,1,1)  # \u5728\u6307\u5b9a\u4f4d\u7f6e\u6dfb\u52a0\u5b50\u56fe
                # \u7ed8\u5236\u6240\u6709\u7ebf\u6bb5
                for segment in lines_points2d:
                    plt.plot([segment[0], segment[2]], [segment[1], segment[3]], 
                             'b-', linewidth=1)
                
                # \u7ed8\u5236\u7ed9\u5b9a\u7684\u76f4\u7ebf
                # \u8ba1\u7b97\u663e\u793a\u8303\u56f4\uff0c\u786e\u4fdd\u6240\u6709\u76f4\u7ebf\u5728\u89c6\u56fe\u4e2d\u53ef\u89c1
                min_lines_points2d = np.min(lines_points2d, axis=0)-5  # \u83b7\u53d6\u6570\u7ec4\u7684\u6700\u5c0f\u503c
                max_lines_points2d = np.max(lines_points2d, axis=0)+5  # \u83b7\u53d6\u6570\u7ec4\u7684\u6700\u5927\u503c
                # \u7ed8\u5236\u5207\u5411\u76f4\u7ebf
                x_vals = np.linspace(min_lines_points2d[0], max_lines_points2d[0], 100)
                # \u7ed8\u5236\u6cd5\u5411\u76f4\u7ebf
                if linei_paras[1] != 0:  # by \u2260 0
                    y_vals_normal = (-linei_paras[0] * x_vals - linei_paras[2]) / linei_paras[1]
                    plt.plot(x_vals, y_vals_normal, 'm--', linewidth=1.5, label='\u6cd5\u5411\u76f4\u7ebf')
                else:  # \u5782\u76f4\u7ebf
                    x_val = -linei_paras[2] / linei_paras[0]
                    plt.axvline(x=x_val, color='m', linestyle='--', linewidth=1.5, label='\u6cd5\u5411\u76f4\u7ebf')
                
                # \u7ed8\u5236\u4ea4\u70b9
                plt.scatter(intersection_points[:, 0], intersection_points[:, 1], 
                            color='green', marker='x', s=100, label='\u4ea4\u70b9')
                plt.title(f'{intersection_points}')
                plt.xlabel('X')
                plt.ylabel('Y')
                plt.grid(True)
                plt.legend()
                plt.axis('equal')
                axi.invert_yaxis()
                plt.show()
            
            return intersection_points
        
        # \u6ca1\u6709\u76f8\u4ea4\u7ebf\u6bb5\u65f6\u8fd4\u56de\u7a7a\u6570\u7ec4
        return np.array([])
    
    def get_nearest_points2d_on_linei2d_sides(self, points2d=np.array([[1,1], [2,2], [3,3], 
                                                                       [4,4], [0,4], [5,0]]), 
                                              linei_paras=[1,-1,0], show=True):
        """\u5728\u4e8c\u7ef4\u7a7a\u95f4\u4e2d\u627e\u5230\u76f4\u7ebf\u4e24\u4fa7\u6700\u8fd1\u7684\u70b9
        \u529f\u80fd:
            - \u5c06\u70b9\u5206\u7c7b\u5230\u76f4\u7ebf\u4e24\u4fa7
            - \u627e\u5230\u6bcf\u4fa7\u8ddd\u79bb\u76f4\u7ebf\u6700\u8fd1\u7684\u70b9
        \u53c2\u6570:
            - points2d: numpy\u6570\u7ec4\uff0c\u4e8c\u7ef4\u70b9\u4e91 (N, 2)
            - linei_paras: \u76f4\u7ebf\u53c2\u6570 [a, b, c]\uff0cax + by + c = 0
        \u8fd4\u56de:
            - nearest_points2d: 4\u4e2a\u6700\u8fd1\u70b9\u7684\u5750\u6807 (4, 2)
        \u629b\u51fa:
            - ValueError: \u70b9\u6570\u4e0d\u8db3\u6216\u76f4\u7ebf\u53c2\u6570\u9519\u8bef
        \u793a\u4f8b:
           nearest_points2d = self.get_nearest_points2d_on_linei2d_sides(points2d=np.array([[1,1], [2,2], [3,3], 
                                                                                            [4,4], [0,4], [5,0]]), 
                                                                         linei_paras=[1,-1,0], show=True) # x - y = 0
           np.random.seed(5)
           nearest_points2d = self.get_nearest_points2d_on_linei2d_sides(points2d=np.random.rand(20, 2) * 10, 
                                                                         linei_paras=[1, -1, 0], show=True) # x - y = 0
        """
        # \u68c0\u67e5\u8f93\u5165
        if len(points2d) < 2:
            raise ValueError("\u67e5\u627e\u76f4\u7ebf\u4e24\u4fa7\u6700\u8fd1\u70b9\u65f6\uff0c\u70b9\u6570\u5fc5\u987b\u5927\u4e8e\u7b49\u4e8e2\uff08\u6bcf\u4fa7\u81f3\u5c111\u4e2a\u70b9\uff09")
        
        a, b, c = linei_paras
        # \u8ba1\u7b97\u70b9\u5230\u76f4\u7ebf\u7684\u8ddd\u79bb\u548c\u7b26\u53f7
        distances = np.abs(a * points2d[:, 0] + b * points2d[:, 1] + c) / np.sqrt(a**2 + b**2)
        signs = np.sign(a * points2d[:, 0] + b * points2d[:, 1] + c)
        # \u5206\u7c7b\u4e24\u4fa7\u7684\u70b9
        pos_points2d = points2d[signs >= 0]
        neg_points2d = points2d[signs < 0]
        # \u627e\u6700\u8fd1\u70b9
        if len(pos_points2d) == 0: 
            # print(f"\u70b9\u7fa4\u53ea\u5b58\u5728\u4e8e\u76f4\u7ebf\u5355\u4fa7\uff0c\u8f93\u51fa\u5355\u4fa7\u6700\u8fd1\u76842\u4e2a\u70b9")
            # \u8ba1\u7b97\u6bcf\u4e2a\u70b9\u5230\u76f4\u7ebf\u7684\u8ddd\u79bb\uff0c\u5e76\u627e\u5230\u8ddd\u79bb\u6700\u5c0f\u7684\u4e24\u4e2a\u70b9
            neg_distances = np.abs(a * neg_points2d[:, 0] + b * neg_points2d[:, 1] + c)
            nearest_points2d = neg_points2d[np.argsort(neg_distances)[:2]]
            # nearest_points2d = np.array([[], []])
        elif len(neg_points2d) == 0:
            # print(f"\u70b9\u7fa4\u53ea\u5b58\u5728\u4e8e\u76f4\u7ebf\u5355\u4fa7\uff0c\u8f93\u51fa\u5355\u4fa7\u6700\u8fd1\u76842\u4e2a\u70b9")
            # \u8ba1\u7b97\u6bcf\u4e2a\u70b9\u5230\u76f4\u7ebf\u7684\u8ddd\u79bb\uff0c\u5e76\u627e\u5230\u8ddd\u79bb\u6700\u5c0f\u7684\u4e24\u4e2a\u70b9
            pos_distances = np.abs(a * pos_points2d[:, 0] + b * pos_points2d[:, 1] + c)
            nearest_points2d = pos_points2d[np.argsort(pos_distances)[:2]]
            # nearest_points2d = np.array([[], []])
        else: 
            # print(f"\u76f4\u7ebf\u4e24\u4fa7\u5747\u5b58\u5728\u79bb\u6563\u70b9\uff0c\u8f93\u51fa\u4e24\u4fa7\u6700\u8fd11\u4e2a\u70b9\u6570\u7ec4")
            pos_distances = np.abs(a * pos_points2d[:, 0] + b * pos_points2d[:, 1] + c)
            pos_nearest = pos_points2d[np.argmin(pos_distances)]
            neg_distances = np.abs(a * neg_points2d[:, 0] + b * neg_points2d[:, 1] + c)
            neg_nearest = neg_points2d[np.argmin(neg_distances)]
            nearest_points2d = np.array([pos_nearest, neg_nearest])
        
        # \u53ef\u89c6\u5316
        if show:
            figi = self.plot_setup_for_figi(figi=None, figi_size=(175,175))
            axi = figi.add_subplot(1,1,1)  # \u5728\u6307\u5b9a\u4f4d\u7f6e\u6dfb\u52a0\u5b50\u56fe
            plt.scatter(points2d[:, 0], points2d[:, 1], c='blue', label='\u6240\u6709\u5916\u8f6e\u5ed3\u4ea4\u70b9')
            # \u7ed8\u5236\u76f4\u7ebf
            x = np.linspace(points2d[:, 0].min()-1, points2d[:, 0].max()+1, 100)
            y = (-a*x - c) / b
            plt.plot(x, y, 'k--', label='Dividing Line')
            try:
                plt.scatter(pos_nearest[0], pos_nearest[1], c='red', s=100, label='\u5916\u8f6e\u5ed3\u4ea4\u70b9\uff08Positive\uff09')
            except:
                pass
            try:
                plt.scatter(neg_nearest[0], neg_nearest[1], c='green', s=100, label='\u5916\u8f6e\u5ed3\u4ea4\u70b9\uff08Negative\uff09')
            except:
                pass
            plt.title('\u53cc\u4fa7\u6700\u8fd1\u70b9/\u5355\u4fa7\u6700\u8fd12\u70b9')
            plt.xlabel('X')
            plt.ylabel('Y')
            axi.invert_yaxis()
            plt.legend()
            plt.grid(True)
            plt.show()
        
        return nearest_points2d
    
    def get_fraci_lines_midpoints_apertures2d(self, axis_point2di, outer_contours_lines2d, 
                                              show_cracki_final=True, # \u662f\u5426\u663e\u793a\u7ebf\u6bb5\u5207\u5411\u7ebf\u53ca\u5176\u4e0e\u5916\u8f6e\u5ed3\u7ebf\u6bb5\u7684\u4ea4\u70b9
                                              show_cracki_detail=False): # 
        """\u6839\u636e\u7ed9\u5b9a\u7684\u8f74\u7ebf\u70b9\u548c\u8f6e\u5ed3\u70b9\uff0c\u8ba1\u7b97\u6bcf\u4e2a\u8f74\u7ebf\u6bb5\u7684\u4e2d\u70b9\u3001\u6700\u8fd1\u4ea4\u70b9\u548c\u6cd5\u7ebf\u957f\u5ea6\u3002
        \u53c2\u6570\uff1a
            - axis_point2di: \u8f74\u7ebf\u70b9\uff0c\u5f62\u72b6\u4e3a (n, 2)\u3002
            - outer_contours_lines2d: \u8f6e\u5ed3\u70b9\uff0c\u5f62\u72b6\u4e3a (m, 2)\u3002
            - show_cracki_final: (Optional) \u662f\u5426\u663e\u793a\u7ed3\u679c\uff0c\u9ed8\u8ba4\u4e3aTrue\u3002
            - show_cracki_detail: (Optional) \u662f\u5426\u663e\u793a\u8ba1\u7b97\u8fc7\u7a0b\u4e2d\u7684\u56fe\u5f62\uff0c\u9ed8\u8ba4\u4e3aFalse\u3002
        \u8fd4\u56de: \u4e2d\u70b9\u3001\u6700\u8fd1\u4ea4\u70b9\u548c\u6cd5\u7ebf\u957f\u5ea6\u7684NumPy\u6570\u7ec4\u3002
        \u793a\u4f8b\uff1a
            fraci_lines_midpoints2d_np, fraci_lines_intpoints2d_np, fraci_lines_apertures_np = self.get_fraci_lines_midpoints_apertures2d(axis_point2di=fraci_points2d_vectors2d, 
                                                                                                                                                         outer_contours_lines2d=external_contour0,
                                                                                                                                                         show_cracki_final=True, show_cracki_detail=False)
        """
        # \u521d\u59cb\u5316\u6570\u7ec4\uff0c\u7528\u4e8e\u5b58\u50a8\u4e2d\u70b9\u3001\u6700\u8fd1\u4ea4\u70b9\u548c\u6cd5\u5411\u5207\u7ebf\u6bb5\u957f\u5ea6
        fraci_lines_midpoints2d_np =  np.empty((0, 2))
        fraci_lines_intpoints2d_np =  np.empty((0, 4))
        fraci_lines_apertures_np =  np.empty((0, 1))
        # \u904d\u5386\u8f74\u7ebf\u70b9\uff0c\u8ba1\u7b97\u6bcf\u4e2a\u8f74\u7ebf\u6bb5\u7684\u4e2d\u70b9\u3001\u6700\u8fd1\u4ea4\u70b9\u548c\u6cd5\u7ebf\u957f\u5ea6
        for i in range(axis_point2di.shape[0] - 1):
            # \u83b7\u53d6\u5f53\u524d\u8f74\u7ebf\u6bb5\u7684\u7aef\u70b9
            points2d_12 = axis_point2di[i:i+2,:2]
            # \u8ba1\u7b97\u5f53\u524d\u8f74\u7ebf\u6bb5\u7684\u4e2d\u70b9\u3001\u5207\u7ebf\u548c\u6cd5\u7ebf
            midpointi, tangent_linei, normal_linei = self.get_cross_line12_paras_from_linei(points2d_12=points2d_12, 
                                                                                            show=show_cracki_detail)
            # \u8ba1\u7b97\u5f53\u524d\u8f74\u7ebf\u6bb5\u7684\u6cd5\u7ebf\u4e0e\u8f6e\u5ed3\u7ebf\u7684\u4ea4\u70b9
            intersect_points2d = self.get_intersections_from_linei_lines(linei_paras=normal_linei, 
                                                                         lines_points2d=outer_contours_lines2d, 
                                                                         show=show_cracki_detail)
            # \u5728\u5f53\u524d\u8f74\u7ebf\u6bb5\u7684\u4e24\u4fa7\u627e\u5230\u4e0e\u4ea4\u70b9\u6700\u8fd1\u7684\u8f6e\u5ed3\u70b9
            nearest_points2d = self.get_nearest_points2d_on_linei2d_sides(points2d=intersect_points2d, 
                                                                          linei_paras=tangent_linei, 
                                                                          show=show_cracki_detail)
            # \u5982\u679c\u5b58\u5728\u4e24\u4e2a\u6700\u8fd1\u4ea4\u70b9\uff0c\u5219\u8ba1\u7b97\u5f53\u524d\u8f74\u7ebf\u6bb5\u7684\u6cd5\u7ebf\u957f\u5ea6
            if nearest_points2d.shape[1] == 2:
                # \u4f7f\u7528cdist\u51fd\u6570\u8ba1\u7b97\u6700\u8fd1\u4ea4\u70b9\u5230\u4e2d\u70b9\u7684\u8ddd\u79bb\u4e4b\u548c\uff0c\u4f5c\u4e3a\u6cd5\u7ebf\u957f\u5ea6
                fraci_linej_aperture = sum(scipy.spatial.distance.cdist(nearest_points2d, np.array([midpointi]), metric='euclidean'))
                # \u5c06\u4e2d\u70b9\u3001\u6700\u8fd1\u4ea4\u70b9\u548c\u6cd5\u7ebf\u957f\u5ea6\u6dfb\u52a0\u5230\u76f8\u5e94\u6570\u7ec4\u4e2d
                fraci_lines_midpoints2d_np = np.concatenate((fraci_lines_midpoints2d_np, 
                                                             midpointi.reshape(1,2)), axis=0)
                intpointi_12 = np.array([np.concatenate((nearest_points2d[0],nearest_points2d[1]),axis=0)])
                fraci_lines_intpoints2d_np = np.concatenate((fraci_lines_intpoints2d_np, 
                                                             intpointi_12), axis=0)
                fraci_lines_apertures_np = np.concatenate((fraci_lines_apertures_np, 
                                                           fraci_linej_aperture.reshape(1,1)), axis=0)
        
        if show_cracki_final:
            figi = self.plot_colored_pixels2d_list(figi=None, figi_size=(175, 175), location=(1, 1, 1), 
                                                   save_name="4(0-i)\u3001\u7b2ci\u6b21\u5229\u7528\u4e2d\u8f74\u70b9\u5206\u7c7b\u83b7\u5f97\u7684\u6709\u5e8f\u88c2\u7f1d\u7ebf\u70b9\u793a\u610f\u56fe", 
                                                   pixels2d_list=[axis_point2di.astype(np.int32)])
            # \u663e\u793a\u4e2d\u8f74\u7ebf\u548c\u5916\u8f6e\u5ed3\u7ebf
            figi.axes[0].plot(axis_point2di[:,1], axis_point2di[:,0], c='k', label='\u4e2d\u8f74\u7ebf')
            # \u7ed8\u5236\u7ebf\u6bb5\uff0c\u5e76\u6dfb\u52a0\u7bad\u5934\u8868\u793a\u65b9\u5411
            for linei in outer_contours_lines2d[:,:]:
                figi.axes[-1].quiver(linei[1], linei[0], linei[3]-linei[1], linei[2]-linei[0], 
                                     angles='xy', scale_units='xy', scale=1, color="m", 
                                     width=0.01) # \u5bbd\u5ea6\u6700\u5c0f\u8bbe\u7f6e\u4e3a0.01\uff0c\u907f\u514d\u53ef\u89c6\u5316\u65e0\u7528
            
            # \u663e\u793a\u4e2d\u70b9\u6570\u7ec4 fraci_lines_midpoints2d_np \u7684\u6563\u70b9
            figi.axes[0].scatter(fraci_lines_midpoints2d_np[:, 1], 
                                 fraci_lines_midpoints2d_np[:, 0], 
                                 c='r', label='\u5c40\u90e8\u7ebf\u6bb5\u4e2d\u70b9')
            # \u663e\u793a\u4ea4\u70b9\u6570\u7ec4 fraci_lines_intpoints2d_np \u7684\u7ebf
            figi.axes[0].scatter(fraci_lines_intpoints2d_np[:, 1], 
                        fraci_lines_intpoints2d_np[:, 0], 
                        c='g', label='\u4e2d\u70b9\u6cd5\u5411\u6700\u8fd1\u4ea4\u70b91')
            figi.axes[0].scatter(fraci_lines_intpoints2d_np[:, 3], 
                        fraci_lines_intpoints2d_np[:, 2], 
                        c='b', label='\u4e2d\u70b9\u6cd5\u5411\u6700\u8fd1\u4ea4\u70b92')
            # \u5728\u4e2d\u70b9\u4f4d\u7f6e\u6807\u8bb0\u76f8\u5e94\u7684\u5bbd\u5ea6\u503c fraci_lines_apertures_np
            for i in range(len(fraci_lines_midpoints2d_np)):
                figi.axes[0].text(fraci_lines_midpoints2d_np[i, 1], 
                                  fraci_lines_midpoints2d_np[i, 0], 
                                  f'{fraci_lines_apertures_np[i][0]:.2f}', color='r')
            
            # \u663e\u793a\u56fe\u5f62
            figi.axes[0].legend()
        
        return fraci_lines_midpoints2d_np, fraci_lines_intpoints2d_np, fraci_lines_apertures_np
    
    def get_clusteri_cracks_midpoints_inipoints_apertures_dict(self, clusteri_cracksLines_points2d_dict,
                                                               outer_contours_lines2d,
                                                               show_cracks_final=True,
                                                               show_cracki_final=True, 
                                                               show_cracki_detail=False):
        """\u6839\u636e\u7ed9\u5b9a\u7684\u88c2\u7eb9\u7ebf\u70b9\u5b57\u5178\u548c\u5916\u8f6e\u5ed3\u7ebf\uff0c\u83b7\u53d6\u6bcf\u4e2a\u88c2\u7eb9\u7684\u4e2d\u70b9\u3001\u6700\u8fd1\u4ea4\u70b9\u548c\u6cd5\u5411\u5207\u7ebf\u6bb5\u957f\u5ea6\u3002
        \u53c2\u6570:
            - self: \u7c7b\u7684\u5b9e\u4f8b\uff0c\u7528\u4e8e\u8c03\u7528\u7c7b\u7684\u65b9\u6cd5\u3002
            - clusteri_cracksLines_points2d_dict: \u5305\u542b\u88c2\u7eb9\u7ebf\u70b9\u5b57\u5178\u3002
            - outer_contours_lines2d: \u5305\u542b\u5916\u8f6e\u5ed3\u7ebf\u7684\u6570\u7ec4\u3002
            - show_cracks_final: (\u53ef\u9009) \u662f\u5426\u663e\u793a\u6700\u7ec8\u7684\u88c2\u7eb9\u5bbd\u5ea6\u8bc6\u522b\u7ed3\u679c\u56fe\uff0c\u9ed8\u8ba4\u4e3a True\u3002
            - show_cracki_final: (\u53ef\u9009) \u662f\u5426\u663e\u793a\u6700\u7ec8\u7684\u6bcf\u4e2a\u88c2\u7eb9\u7684\u5bbd\u5ea6\u8bc6\u522b\u7ed3\u679c\u56fe\uff0c\u9ed8\u8ba4\u4e3a True\u3002
            - show_cracki_detail: (\u53ef\u9009) \u662f\u5426\u663e\u793a\u6bcf\u4e2a\u88c2\u7eb9\u7684\u8be6\u7ec6\u5bbd\u5ea6\u8bc6\u522b\u7ed3\u679c\u56fe\uff0c\u9ed8\u8ba4\u4e3a False\u3002
        \u8fd4\u56de:
            - clusteri_cracks_midpoints_inipoints_apertures_dict: \u5305\u542b\u6bcf\u4e2a\u88c2\u7eb9\u7684\u7ebf\u6bb5\u4e2d\u70b9\u3001\u6700\u8fd1\u4ea4\u70b9\u548c\u6cd5\u5411\u5207\u7ebf\u6bb5\u957f\u5ea6\u7684\u5b57\u5178\u3002
        \u793a\u4f8b\uff1a
            clusteri_cracks_midpoints_inipoints_apertures_dict = self.get_clusteri_cracks_midpoints_inipoints_apertures_dict(clusteri_cracksLines_points2d_dict,
                                                                                                                             outer_contours_lines2d,
                                                                                                                             show_cracks_final=True,
                                                                                                                             show_cracki_final=True, 
                                                                                                                             show_cracki_detail=False)
        """
        # \u521d\u59cb\u5316\u6570\u7ec4\uff0c\u7528\u4e8e\u5b58\u50a8\u4e2d\u70b9\u3001\u6700\u8fd1\u4ea4\u70b9\u548c\u6cd5\u5411\u5207\u7ebf\u6bb5\u957f\u5ea6
        fracs_lines_midpoints2d_np =  np.empty((0, 2))
        fracs_lines_intpoints2d_np =  np.empty((0, 4))
        fracs_lines_apertures_np =  np.empty((0, 1))
        clusteri_cracks_midpoints_inipoints_apertures_dict = dict()
        # \u5982\u679c\u88c2\u7eb9\u70b9\u5b57\u5178\u5b58\u5728\u4e14\u88c2\u7eb9\u6570\u636e\u4e0d\u4e3a\u7a7a\uff0c\u5219\u7ee7\u7eed\u5904\u7406
        if clusteri_cracksLines_points2d_dict: # \u8f93\u5165\u6570\u636e\u5b58\u5728\u88c2\u7eb9\u6570\u636e\u624d\u5c1d\u8bd5\u66f4\u65b0\u5bbd\u5ea6\uff0c\u5426\u5219\u8f93\u51fa\u503c\u4e3a\u7a7a\u5b57\u5178
            # \u904d\u5386\u88c2\u7eb9\u70b9\u53ca\u5176\u6210\u957f\u5411\u91cf\u5b57\u5178\u4e2d\u7684\u6bcf\u4e2a\u952e\u503c\u5bf9
            for keyi, fraci_points2d in clusteri_cracksLines_points2d_dict.items():
                # \u5982\u679c\u88c2\u7eb9\u70b9\u6570\u91cf\u5927\u4e8e1\uff0c\u5219\u7ee7\u7eed\u5904\u7406
                if fraci_points2d.shape[0] >= 2: # \u81f3\u5c11\u67092\u4e2a\u70b9\uff0c1\u6761\u7ebf\u6bb5\u624d\u627e\u5bbd\u5ea6
                    # \u83b7\u53d6\u5f53\u524d\u88c2\u7eb9\u7ebf\u7684\u4e2d\u70b9\u548c\u4e2d\u70b9\u5bbd\u5ea6/\u8ff9\u7ebf\u5bbd\u5ea6
                    fraci_lines_midpoints2d_np, fraci_lines_intpoints2d_np, fraci_lines_apertures_np = self.get_fraci_lines_midpoints_apertures2d(axis_point2di=fraci_points2d, 
                                                                                                                          outer_contours_lines2d=outer_contours_lines2d, 
                                                                                                                          show_cracki_final=show_cracki_final, 
                                                                                                                          show_cracki_detail=show_cracki_detail)
                    clusteri_cracks_midpoints_inipoints_apertures_dict[keyi] = fraci_lines_midpoints2d_np, fraci_lines_intpoints2d_np, fraci_lines_apertures_np
                    # \u5c06\u4e2d\u70b9\u3001\u6700\u8fd1\u4ea4\u70b9\u548c\u6cd5\u7ebf\u957f\u5ea6\u6dfb\u52a0\u5230\u76f8\u5e94\u6570\u7ec4\u4e2d
                    fracs_lines_midpoints2d_np = np.concatenate((fracs_lines_midpoints2d_np, 
                                                                 fraci_lines_midpoints2d_np), axis=0)
                    fracs_lines_intpoints2d_np = np.concatenate((fracs_lines_intpoints2d_np, 
                                                                 fraci_lines_intpoints2d_np), axis=0)
                    fracs_lines_apertures_np = np.concatenate((fracs_lines_apertures_np, 
                                                               fraci_lines_apertures_np), axis=0)
                else: # \u786e\u4fdd\u65e0\u6cd5\u5bfb\u627e\u5bbd\u5ea6\u7684\u88c2\u7eb9\u4e5f\u6709\u8f93\u51fa
                    clusteri_cracks_midpoints_inipoints_apertures_dict[keyi] = [] # [np.empty((0, 2)), np.empty((0, 4)), np.empty((0, 1))]
        
        if show_cracks_final:
            pixels2d_list = list()
            for keyi, fraci_points2d in clusteri_cracksLines_points2d_dict.items():
                pixels2d_list.append(fraci_points2d.astype(np.int32))
            
            # \u663e\u793a\u4e2d\u8f74\u70b9\u548c\u5916\u8f6e\u5ed3\u7ebf
            figi = self.plot_colored_pixels2d_list(figi=None, figi_size=(175, 175), location=(1, 1, 1), 
                                                   save_name="\u7b2ci\u7c07\u88c2\u7f1d\u7f51\u7edc\u5bbd\u5ea6\u8bc6\u522b\u7ed3\u679c\u56fe", 
                                                   pixels2d_list=pixels2d_list)
            # \u7ed8\u5236\u7ebf\u6bb5\uff0c\u5e76\u6dfb\u52a0\u7bad\u5934\u8868\u793a\u65b9\u5411
            for linei in outer_contours_lines2d[:,:]:
                figi.axes[0].quiver(linei[1], linei[0], linei[3]-linei[1], linei[2]-linei[0], 
                                    angles='xy', scale_units='xy', scale=1, color="m", 
                                    width=0.01) # \u5bbd\u5ea6\u6700\u5c0f\u8bbe\u7f6e\u4e3a0.01\uff0c\u907f\u514d\u53ef\u89c6\u5316\u65e0\u7528
            
            # \u663e\u793a\u4e2d\u70b9\u6570\u7ec4 fraci_lines_midpoints2d_np \u7684\u6563\u70b9
            figi.axes[0].scatter(fracs_lines_midpoints2d_np[:, 1], 
                                 fracs_lines_midpoints2d_np[:, 0], 
                                 c='r', label='\u5c40\u90e8\u7ebf\u6bb5\u4e2d\u70b9')
            # \u663e\u793a\u4ea4\u70b9\u6570\u7ec4 fraci_lines_intpoints2d_np \u7684\u7ebf
            figi.axes[0].scatter(fracs_lines_intpoints2d_np[:, 1], 
                        fracs_lines_intpoints2d_np[:, 0], 
                        c='g', label='\u4e2d\u70b9\u6cd5\u5411\u6700\u8fd1\u4ea4\u70b91')
            figi.axes[0].scatter(fraci_lines_intpoints2d_np[:, 3], 
                        fraci_lines_intpoints2d_np[:, 2], 
                        c='b', label='\u4e2d\u70b9\u6cd5\u5411\u6700\u8fd1\u4ea4\u70b92')
            # \u5728\u4e2d\u70b9\u4f4d\u7f6e\u6807\u8bb0\u76f8\u5e94\u7684\u5bbd\u5ea6\u503c fraci_lines_apertures_np
            for i in range(len(fracs_lines_midpoints2d_np)):
                figi.axes[0].text(fracs_lines_midpoints2d_np[i, 1], 
                                  fracs_lines_midpoints2d_np[i, 0], 
                                  f'{fracs_lines_apertures_np[i][0]:.2f}', color='r')
            # \u663e\u793a\u56fe\u5f62
            figi.axes[0].legend()
        
        return clusteri_cracks_midpoints_inipoints_apertures_dict
    
    #%%%===\u88c2\u7eb9\u6570\u636e\u3001\u7edf\u8ba1\u3001\u5411\u91cf\u7edf\u8ba1\u53c2\u6570\u63d0\u53d6\u4e0e\u51fa\u56fe
    def get_cracks_infos_for_imagei(self, imagei=r"",
                                    show_imagei_results=True, 
                                    show_clusteri_results=True,
                                    show_cracki_results=False):
        """\u83b7\u53d6\u56fe\u50cf\u4e2d\u88c2\u7f1d\u7684\u4fe1\u606f\uff0c\u5305\u62ec\u88c2\u7f1d\u7684\u50cf\u7d20\u70b9\u3001\u62d3\u6251\u8282\u70b9\u7b49\u4fe1\u606f\u3002
        \u53c2\u6570:
            imagei: \u56fe\u50cf\u6216\u56fe\u50cf\u8def\u5f84\u3002
            show_imagei_results: \u662f\u5426\u663e\u793a\u56fe\u50cf\u7ed3\u679c\u3002
            show_clusteri_results: \u662f\u5426\u663e\u793a\u6bcf\u7c07\u88c2\u7f1d\u7684\u7ed3\u679c\u3002
            show_cracki_results: \u662f\u5426\u663e\u793a\u6bcf\u6761\u88c2\u7f1d\u7684\u7ed3\u679c\u3002
        \u8fd4\u56de:
            - imagei_cracks_infos_dict: \u5305\u542b\u6bcf\u6761\u88c2\u7f1d\u7684\u8be6\u7ec6\u4fe1\u606f:\u4e2d\u8f74\u7ebf\u70b9\u3001\u4e2d\u8f74\u7ebf\u7ebf\u6bb5\u4e2d\u70b9\u3001\u4e2d\u8f74\u7ebf\u7ebf\u6bb5\u6cd5\u54112\u4ea4\u70b9\u3001\u53ca\u4e2d\u8f74\u7ebf\u7ebf\u6bb5\u4e2d\u70b9\u5bbd\u5ea6
            - imagei_topological_nodes_dict: \u5305\u542b\u62d3\u6251\u8282\u70b9\u7684\u4fe1\u606f\u3002
        \u793a\u4f8b\uff1a
            imagei_cracks_infos_dict, imagei_topological_nodes_dict = self.get_cracks_infos_for_imagei(imagei=r"",
                                                                                                       show_imagei_results=True, 
                                                                                                       show_clusteri_results=True,
                                                                                                       show_cracki_results=False)
        """
        def scatter_density_and_kde(points, bins=(60, 60), x_range=None, y_range=None,
                                    show_scatter=True, kde_grid=200, contour_levels=10,
                                    log_scale=False, figsize=(12, 5)):
            """\u7ed8\u5236\u6563\u70b9\u5bc6\u5ea6\u56fe\uff082D\u76f4\u65b9\u56fe\uff09\u548c\u5bc6\u5ea6\u4e91\u56fe\uff082D KDE\uff09\uff0c\u5de6\u53f3\u4e24\u680f\u5e76\u5217\u3002
            \u53c2\u6570:
              - points: (n, 2) \u7684\u6570\u7ec4\uff0c[:,0] \u4e3a x\uff0c[:,1] \u4e3a y
              - bins: (nx, ny) \u6216 int\uff0c\u76f4\u65b9\u56fe\u7f51\u683c\u6570\u91cf
              - x_range, y_range: \u53ef\u9009\uff0c\u8303\u56f4\u5143\u7ec4 ((xmin, xmax), (ymin, ymax))
              - show_scatter: \u662f\u5426\u5728\u5bc6\u5ea6\u56fe/\u4e91\u56fe\u4e0a\u53e0\u52a0\u6563\u70b9
              - kde_grid: KDE \u7684\u7f51\u683c\u70b9\u6570\uff08\u7528\u4e8e\u5728\u53f3\u4fa7\u7ed8\u5236\u5bc6\u5ea6\u4e91\u56fe\uff09
              - contour_levels: KDE \u4e91\u56fe\u7684\u7b49\u503c\u7ebf\u7b49\u7ea7\uff0cint \u8868\u793a\u7b49\u7ea7\u6570
              - log_scale: \u662f\u5426\u5bf9\u5bc6\u5ea6\u53d6\u5bf9\u6570\u663e\u793a\uff08\u5bf9\u9ad8\u4f4e\u5bc6\u5ea6\u5dee\u5f02\u66f4\u660e\u663e\uff09
              - figsize: \u56fe\u5f62\u5c3a\u5bf8
            \u8fd4\u56de:
              - fig, axes
            """
            pts = np.asarray(points)
            if pts.ndim != 2 or pts.shape[1] != 2:
                raise ValueError("points \u5fc5\u987b\u662f\u5f62\u72b6\u4e3a (n, 2) \u7684\u4e8c\u7ef4\u6570\u7ec4")
            
            x, y = pts[:, 0], pts[:, 1]
            # \u5904\u7406\u7f51\u683c
            if isinstance(bins, int):
                bins = (bins, bins)
            
            nx, ny = int(bins[0]), int(bins[1])
            # \u81ea\u52a8\u8303\u56f4
            if x_range is None:
                xmin, xmax = float(x.min()), float(x.max())
                dx = xmax - xmin or 1.0
                xmin -= dx * 0.05
                xmax += dx * 0.05
                x_range_actual = (xmin, xmax)
            else:
                x_range_actual = x_range
            
            if y_range is None:
                ymin, ymax = float(y.min()), float(y.max())
                dy = ymax - ymin or 1.0
                ymin -= dy * 0.05
                ymax += dy * 0.05
                y_range_actual = (ymin, ymax)
            else:
                y_range_actual = y_range
            
            # \u5de6\u4fa7\uff1a\u4e8c\u7ef4\u76f4\u65b9\u56fe\u5bc6\u5ea6
            H, xedges, yedges = np.histogram2d(x, y, bins=(nx, ny),
                                               range=[x_range_actual, y_range_actual])
            # \u53f3\u4fa7\uff1aKDE \u5bc6\u5ea6\u4e91
            # \u8bbe\u5b9a\u7f51\u683c\u7528\u4e8e KDE
            gx = np.linspace(x_range_actual[0], x_range_actual[1], int(kde_grid))
            gy = np.linspace(y_range_actual[0], y_range_actual[1], int(kde_grid))
            GX, GY = np.meshgrid(gx, gy)
            # \u6784\u5efa KDE \u5bf9\u8c61\u5e76\u5728\u7f51\u683c\u4e0a\u8bc4\u4f30
            kde = scipy.stats.gaussian_kde(pts.T)
            Z = kde(np.vstack([GX.ravel(), GY.ravel()]))
            Z = Z.reshape(GX.shape)
            if log_scale:
                Z = np.log1p(Z)  # \u907f\u514d log(0)
            
            fig, axes = plt.subplots(1, 2, figsize=figsize, constrained_layout=True)
            ax_heat, ax_kde = axes
            # \u5de6\u56fe\uff1a\u76f4\u65b9\u56fe\u5bc6\u5ea6\u70ed\u56fe
            im = ax_heat.pcolormesh(xedges, yedges, H.T, shading='auto')
            if show_scatter:
                ax_heat.scatter(x, y, s=5, c='k', alpha=0.6, edgecolors='white', linewidths=0.2)
            
            ax_heat.set_xlabel('X')
            ax_heat.set_ylabel('Y')
            ax_heat.set_title('\u6563\u70b9\u5bc6\u5ea6\uff08\u76f4\u65b9\u56fe\uff09')
            ax_heat.invert_yaxis()
            cbar = fig.colorbar(im, ax=ax_heat, fraction=0.046, pad=0.04)
            cbar.set_label('\u6563\u70b9\u6570\u91cf')
            # \u53f3\u56fe\uff1a\u5bc6\u5ea6\u4e91\u56fe\uff08KDE \u4e91\u56fe\uff09
            cf = ax_kde.contourf(GX, GY, Z, levels=contour_levels, cmap='viridis')
            if show_scatter:
                ax_kde.scatter(x, y, s=5, c='k', alpha=0.4, edgecolors='white', linewidths=0.2)
            
            ax_kde.set_xlabel('X')
            ax_kde.set_ylabel('Y')
            ax_kde.set_title('\u5bc6\u5ea6\u4e91\u56fe\uff08KDE\uff09')
            ax_kde.invert_yaxis()
            fig.colorbar(cf, ax=ax_kde, fraction=0.046, pad=0.04, label='\u5bc6\u5ea6')
            self.plot_show_save(save_name='\u7279\u5f81\u8282\u70b9\u5206\u5e03\u56fe', 
                                save_dpi=300, show_time=3)
            return fig, axes
        
        labels, stats, centroids, colored_img, imagei_pixels_XsYs_dict = self.get_connected_components_for_imagei(imagei=imagei,
                                                                                                                  show=False, save=True)
        # \u83b7\u53d6\u7b2c30\u523060\u4e2a\u88c2\u7f1d\u8fde\u901a\u57df\u7684\u50cf\u7d20\u70b9\u5217\u8868
        pixels2ds_list = list(imagei_pixels_XsYs_dict.values())[:] # 13:14, 3:4, 28:29
        imagei_topological_nodes_dict = {1: [np.empty((0, 2)),  ",",    2000, 'r',     '(1-0) \u5b64\u7acb\u70b9   '], # \u88c2\u7f1d\u5b64\u7acb\u70b9
                                         2: [np.empty((0, 2)),  "s",    1300, 'r',     '(2-1) \u7aef\u70b9     '], # \u88c2\u7f1d\u7aef\u70b9
                                         3: [np.empty((0, 2)),  "o",    1000, 'k',     '(3-2) \u4e2d\u95f4\u70b9   '], # \u88c2\u7f1d\u4e2d\u95f4\u70b9
                                         4: [np.empty((0, 2)),  "1",    1600, 'g',     '(4-3) Y\u578b\u4ea4\u70b9  '], # \u2137\u578b\u4ea4\u70b9
                                         5: [np.empty((0, 2)),  "x",    1800, 'b',     '(5-4) X\u578b\u4ea4\u70b9  '], # X\u578b\u4ea4\u70b9
                                         6: [np.empty((0, 2)),  "*",    20000, 'c',     '(6-5) \u2605\u578b\u4ea4\u70b9 '], # \u2605\u578b\u4ea4\u70b9
                                         7: [np.empty((0, 2)),  "h",    2200, 'm',     '(7-6) *\u578b\u4ea4\u70b9  '], # *\u578b\u4ea4\u70b9
                                         8: [np.empty((0, 2)),  "|",    2400, 'y',     '(8-7) 7\u5c04\u7ebf\u4ea4\u70b9'], # 7\u5c04\u7ebf\u4ea4\u70b9
                                         9: [np.empty((0, 2)),  "8",    2600, 'pink',  '(9-8) 8\u5c04\u7ebf\u4ea4\u70b9'], # 8\u5c04\u7ebf\u4ea4\u70b9
                                         10: [np.empty((0, 2)),  "8",   2800, 'pink',  '(10-9) 9\u5c04\u7ebf\u4ea4\u70b9'], # 9\u5c04\u7ebf\u4ea4\u70b9
                                         11: [np.empty((0, 2)),  "8",   3000, 'pink',  '(11-10) 10\u5c04\u7ebf\u4ea4\u70b9'], # 10\u5c04\u7ebf\u4ea4\u70b9
                                         12: [np.empty((0, 2)),  "8",   3200, 'pink',  '(12-11) 11\u5c04\u7ebf\u4ea4\u70b9'], # 11\u5c04\u7ebf\u4ea4\u70b9
                                         13: [np.empty((0, 2)),  "8",   3400, 'pink',  '(13-12) 12\u5c04\u7ebf\u4ea4\u70b9']} # 12\u5c04\u7ebf\u4ea4\u70b9
        cracki_index = -1
        imagei_cracks_infos_dict = dict()
        for i in range(len(pixels2ds_list)):
            print(f"=\u5904\u7406\u8fdb\u5ea6\uff1a{i+1}/{len(pixels2ds_list)}")
            pixels2di = pixels2ds_list[i]
            if pixels2di.shape[0]>4: # \u4f4e\u4e8e2\u4e2a\u50cf\u7d20\u70b9\u65f6\u65e0\u6cd5\u63d0\u53d6\u9aa8\u67b6
                print(f"====\u83b7\u53d6\u7b2ci\u7c07\u62d3\u6251\u8282\u70b9\u4fe1\u606f")
                clusteri_topological_nodes_dict_n, clusteri_centers2d_valid_points2d_dict = self.get_clusteri_topological_nodes_dict_by_m1(clusteri_allpoints2d=pixels2di,
                                                                                                                                           show_contours=False,
                                                                                                                                           show_topo_nodes=show_clusteri_results, 
                                                                                                                                           show_i3j3=False)
                # print(f"====\u83b7\u53d6\u7b2ci\u7c07\u6709\u5e8f\u88c2\u7eb9\u70b9---\u6709\u7f3a\u9677\uff1a\u4e0d\u8db3\u6216\u6709\u4f59(get_clusteri_cracksLines_points2d_dict_by_m1)")
                # print(f"====\u83b7\u53d6\u7b2ci\u7c07\u6709\u5e8f\u88c2\u7eb9\u70b9---\u6709\u7f3a\u9677\uff1a\u751f\u957f\u504f\u5dee(get_clusteri_cracksLines_points2d_dict_by_m2)")
                # print(f"====\u83b7\u53d6\u7b2ci\u7c07\u6709\u5e8f\u88c2\u7eb9\u70b9---\u65e0\u7f3a\u9677\uff1a\u73b0\u7ec8\u70b9\u2192\u4ea4\u70b9\u751f\u957f")
                result2 = self.get_clusteri_cracksLines_points2d_dict_by_m3(clusteri_topological_nodes_dict_n,
                                                                            clusteri_centers2d_valid_points2d_dict,
                                                                            clusteri_allpoints2d=pixels2di,
                                                                            show_contours=show_clusteri_results,
                                                                            show_topo_nodes=False, show_i3j3=False,
                                                                            show_contouri_fracjs=show_clusteri_results, 
                                                                            show_contouri_fracj=False)
                outer_contours_lines2d, clusteri_cracksLines_points2d_dict_1, clusteri_cracksLines_points2d_dict_2, clusteri_cracksLines_types_dict_2 = result2
                clusteri_cracksLines_points2d_dict = clusteri_cracksLines_points2d_dict_2
                # print(f"====\u83b7\u53d6\u7b2ci\u7c07\u88c2\u7eb9\u5bbd\u5ea6")
                clusteri_cracks_midpoints_inipoints_apertures_dict = self.get_clusteri_cracks_midpoints_inipoints_apertures_dict(clusteri_cracksLines_points2d_dict=clusteri_cracksLines_points2d_dict,
                                                                                                                                 outer_contours_lines2d=outer_contours_lines2d,
                                                                                                                                 show_cracks_final=show_clusteri_results,
                                                                                                                                 show_cracki_final=False, 
                                                                                                                                 show_cracki_detail=False)
                # \u66f4\u65b0\u88c2\u7eb9\u70b9\u4fe1\u606f
                for keyi, cracki_points2d in clusteri_cracksLines_points2d_dict.items():
                    cracki_index = cracki_index + 1
                    # \u5b58\u50a8\u88c2\u7f1d\u4e2d\u8f74\u88c2\u7eb9\u4e2d\u8f74\u7ebf\u8ff9\u7ebf\u70b9\u3001\u7ebf\u6bb5\u4e2d\u70b9\u3001\u7ebf\u6bb5\u6cd5\u54112\u4ea4\u70b9\u3001\u53ca\u5bbd\u5ea6\u6570\u636e
                    imagei_cracks_infos_dict[cracki_index]=[clusteri_cracksLines_points2d_dict[keyi],
                                                            *clusteri_cracks_midpoints_inipoints_apertures_dict[keyi],
                                                            clusteri_cracksLines_types_dict_2[keyi]]
                
                # \u66f4\u65b0\u88c2\u7eb9\u62d3\u6251\u8282\u70b9\u6570\u636e
                for keyi, valuei in imagei_topological_nodes_dict.items():
                    imagei_topological_nodes_dict[keyi][0]=np.concatenate((imagei_topological_nodes_dict[keyi][0], 
                                                                           clusteri_topological_nodes_dict_n[keyi][0]), axis=0)
        if show_imagei_results:
            # imagei_topological_nodes_dict_show = copy.deepcopy(imagei_topological_nodes_dict)
            # del imagei_topological_nodes_dict_show["3"]
            self.plot_topological_nodes(figi=None, figi_size=(175, 175), location=(1, 1, 1), 
                                        save_name="n\u7c07\u88c2\u7eb9\u7f51\u7edc\u62d3\u6251\u8282\u70b9\u793a\u610f\u56fe", pixels2di=np.empty((0, 2)), 
                                        topological_nodes_dict=imagei_topological_nodes_dict, 
                                        show_time=0) # \u663e\u793a\u65f6\u95f4
            polylines2d_list, colortypes_list = list(), list()
            for keyi, valuesi in imagei_cracks_infos_dict.items():
                polylines2d_list.append(valuesi[0][:, [1, 0]]) # arr[:, [1, 0]]
                colortypes_list.append(valuesi[4])
            
            figi_polylines2d = self.plot_typed_polylines2d(fig=None, fig_size=(175, 90), location=(2, 3, 1), 
                                                           save_name="n\u7c07\u88c2\u7eb9\u7f51\u7edc\u5206\u652f\u88c2\u7eb9\u62d3\u6251\u5206\u7c7b\u56fe", 
                                                           bbox2d = None, 
                                                           polylines2d_list=polylines2d_list, 
                                                           colortypes_np=colortypes_list,
                                                           linewidths_np=np.ones(10000),
                                                           labelsx='x', labelsy='y', show_time=0)
            figi_polylines2d.axes[0].invert_yaxis() # \u8f74\u53cd\u8f6c\uff0c\u4f7f\u4e4b\u4fdd\u6301\u4e0e\u56fe\u50cf\u4e00\u81f4
            # \u7aef\u70b9\u548c\u4ea4\u70b9\u7684\u6563\u70b9\u5bc6\u5ea6\u56fe\u53ca\u5bc6\u5ea6\u4e91\u56fe
            imagei_midpoints2d_np = np.concatenate((imagei_topological_nodes_dict[2][0], 
                                                    imagei_topological_nodes_dict[4][0], 
                                                    imagei_topological_nodes_dict[5][0],
                                                    imagei_topological_nodes_dict[6][0],
                                                    imagei_topological_nodes_dict[7][0],
                                                    imagei_topological_nodes_dict[8][0],
                                                    imagei_topological_nodes_dict[9][0],
                                                    imagei_topological_nodes_dict[10][0],
                                                    imagei_topological_nodes_dict[11][0],
                                                    imagei_topological_nodes_dict[12][0],
                                                    imagei_topological_nodes_dict[13][0],), axis=0)
            scatter_density_and_kde(np.flip(imagei_midpoints2d_np, axis=1), bins=(60, 60), x_range=None, y_range=None,
                                    show_scatter=True, kde_grid=200, contour_levels=10,
                                    log_scale=False, figsize=(12, 5))
        
        topological_paras_dict, nodes_num_list = self.get_topological_paras_dict(imagei_topological_nodes_dict)
        self.data2pkl(data=imagei_cracks_infos_dict, pklPath = r"imagei_cracks_infos_dict.pkl")
        self.data2pkl(data=imagei_topological_nodes_dict, pklPath = r"imagei_topological_nodes_dict.pkl")
        self.data2pkl(data=topological_paras_dict, pklPath = r"topological_paras_dict.pkl")
        branchtypes_dict = collections.Counter(colortypes_list)
        self.data2pkl(data=branchtypes_dict, pklPath = r"branchtypes_dict.pkl")
        return imagei_cracks_infos_dict, imagei_topological_nodes_dict, nodes_num_list, topological_paras_dict, branchtypes_dict
    
    def get_topological_paras_dict(self, imagei_topological_nodes_dict):
        # topological_paras_dict = self.get_topological_paras_dict(imagei_topological_nodes_dict)
        nodes_num_list = list()
        for keyi, valuei in imagei_topological_nodes_dict.items():
            nodes_num_list.append(valuei[0].shape[0])
        
        Nfn = sum(nodes_num_list)-nodes_num_list[2] # \u9664\u53bb\u88c2\u7f1d\u4e2d\u95f4\u70b9\u7684\u7279\u5f81\u8282\u70b9\uff08\u7aef\u70b9\u548c\u591a\u88c2\u7f1d\u76f8\u4ea4\u8282\u70b9\uff09\u6570\u91cf
        Ncn = sum(nodes_num_list[3:]) # \u9664\u53bb\u88c2\u7f1d\u4e2d\u95f4\u70b9\u548c\u7aef\u70b9\u7684\u8fde\u63a5\u8282\u70b9\uff08\u591a\u88c2\u7f1d\u76f8\u4ea4\u8282\u70b9\uff09\u6570\u91cf
        Nef = sum(nodes_num_list[1::2])/2 # \u5ef6\u4f38\u7f1d\u4e3b\u5bfc\u4e0b\u88c2\u7f1d\u7f51\u7edc\u4e2d\u7684\u5ef6\u4f38\u7f1d\u6570\u91cf
        Nbf = (sum(index * value for index, value in enumerate(nodes_num_list))-nodes_num_list[2]*2)/2 # \u5ef6\u4f38\u7f1d\u6216\u5206\u652f\u7f1d\u4e3b\u5bfc\u4e0b\u88c2\u7f1d\u7f51\u7edc\u4e2d\u7684\u5206\u652f\u7f1d\u6570\u91cf
        Nbf_Nef = Nbf/Nef # \u5ef6\u4f38\u7f1d\u4e3b\u5bfc\u4e0b\u6bcf\u6761\u88c2\u7f1d\u7684\u5206\u652f\u6570\u91cf\uff0c\u5206\u652f\u7f1d\u4e3b\u5bfc\u4e0b\u4e3a1
        CL = 2*Ncn/Nef # \u6bcf\u6761\u5ef6\u4f38\u7f1d\u7684\u5e73\u5747\u8fde\u63a5\u8282\u70b9\u6570\u91cf
        CbfCC = (Nbf*2-nodes_num_list[0])/Nbf
        topological_paras_dict = {"Nfn":Nfn,"Ncn":Ncn,"Nef":Nef,
                                  "Nbf":Nbf,"Nbf_Nef":Nbf_Nef,"CL":CL,"CbfCC":CbfCC}
        return topological_paras_dict, nodes_num_list
    
    def get_cracki_vectors_statistical_dict_from_points23d_np(self, points23d_np=np.array([[143., 473.], [144., 473.], [145., 473.],
                                                                                           [146., 473.], [147., 473.]])):
        """\u6839\u636e\u70b9\u5750\u6807\u6570\u7ec4\uff0c\u8ba1\u7b97\u88c2\u7eb9\u76f8\u5173\u7684\u51e0\u4f55\u53c2\u6570\u548c\u5411\u91cf\u7edf\u8ba1\u4fe1\u606f
        \u53c2\u6570:
            - points23d_np (numpy.ndarray): \u5305\u542b2D/3D\u70b9\u5750\u6807\u7684\u6570\u7ec4\uff0c\u6bcf\u884c\u8868\u793a\u4e00\u4e2a\u70b9
        \u8fd4\u56de:
            - dict: \u5305\u542b\u88c2\u7eb9\u51e0\u4f55\u53c2\u6570\u548c\u5411\u91cf\u7edf\u8ba1\u7ed3\u679c\u7684\u5b57\u5178
        \u793a\u4f8b\uff1a
            cracki_vectors_paras_dict = self.get_cracki_vectors_statistical_dict_from_points23d_np(points23d_np=np.array([[143., 473.], [144., 473.], [145., 473.],
                                                                                                                          [146., 473.], [147., 473.]]))
        """
        def get_vertors23d_counts_dict(vectors23d_np):
            """\u7edf\u8ba1\u4e8c\u7ef4/\u4e09\u7ef4\u5411\u91cf\u5217\u8868\u4e2d\u5404\u5411\u91cf\u51fa\u73b0\u7684\u9891\u7387
            \u53c2\u6570:
                vectors23d_np (numpy.ndarray): \u5305\u542b\u591a\u4e2a\u4e8c\u7ef4\u6216\u4e09\u7ef4\u5411\u91cf\u7684\u6570\u7ec4
            \u8fd4\u56de:
                dict: \u952e\u4e3a\u5411\u91cf\u5b57\u7b26\u4e32\u8868\u793a\uff0c\u503c\u4e3a\u8be5\u5411\u91cf\u7684\u51fa\u73b0\u6b21\u6570
            \u793a\u4f8b\uff1a
                vectors23d_counts_dict = get_vertors23d_counts_dict(vectors23d_np)
            """
            # \u521d\u59cb\u5316\u7a7a\u5b57\u5178\uff0c\u7528\u4e8e\u5b58\u50a8\u5411\u91cf->\u51fa\u73b0\u6b21\u6570\u7684\u6620\u5c04
            vectors23d_counts_dict = {}
            # \u904d\u5386\u8f93\u5165\u6570\u7ec4\u4e2d\u7684\u6bcf\u4e2a\u5411\u91cf
            for vector in vectors23d_np:
                # \u5c06\u5f53\u524d\u5411\u91cf\u8f6c\u6362\u4e3a\u5b57\u7b26\u4e32\u683c\u5f0f\u4f5c\u4e3a\u5b57\u5178\u952e
                # \u6ce8\u610f\uff1a\u539f\u4ee3\u7801\u6709\u903b\u8f91\u9519\u8bef\uff0c\u6b64\u5904\u5e94\u4f7f\u7528\u5f53\u524d\u904d\u5386\u7684vector\u800c\u975evectors23d_np[0]
                vector_str = str(vector.tolist())
                # \u5982\u679c\u952e\u4e0d\u5b58\u5728\uff0c\u521d\u59cb\u5316\u8ba1\u6570\u4e3a1
                if vector_str not in vectors23d_counts_dict:
                    vectors23d_counts_dict[vector_str] = 1
                # \u5982\u679c\u952e\u5df2\u5b58\u5728\uff0c\u8ba1\u6570\u52a01
                else:
                    vectors23d_counts_dict[vector_str] += 1
            
            return vectors23d_counts_dict
        
        # \u8d77\u70b9\u5750\u6807 = \u7b2c\u4e00\u4e2a\u70b9\u5750\u6807\uff1anp.array([[143., 473.]]), shape=(1, 2)
        sta_point23d_np = np.array([points23d_np[0]])
        # \u7ec8\u70b9\u5750\u6807 = \u6700\u540e\u4e00\u4e2a\u70b9\u5750\u6807\uff1anp.array([[147., 473.]]), shape=(1, 2)
        end_point23d_np = np.array([points23d_np[-1]])
        # \u5b8f\u89c2\u5411\u91cf = \u7ec8\u70b9-\u8d77\u70b9 # np.array([[4., 0.]]), shape=(1, 2)
        macro_vertor23d = end_point23d_np - sta_point23d_np
        # \u5b8f\u89c2\u957f\u5ea6 = \u8d77\u6b62\u70b9\u7ec4\u6210\u5b8f\u89c2\u5411\u91cf\u7684\u6a21\u957f: np.float64(4.0)
        macro_length = np.linalg.norm(macro_vertor23d)
        # \u5b8f\u89c2\u89d2\u5ea6 = \u5411\u91cf\u4e0ex\u8f74[1, 0]\u6216[1, 0, 0]\u7684\u5939\u89d2[0\u00b0, 180\u00b0]\u2014\u2014\u9006\u65f6\u9488\u65cb\u8f6c\u89d2[0\u00b0, 360\u00b0]: np.float64(0.0)
        macro_angle360_1, macro_angle360_2, macro_angle180 = self.get_vectors23d01_angles(vector23d0=np.array([1, 0]), 
                                                                                          vector23d1=macro_vertor23d)
        # \u5fae\u89c2\u5411\u91cf = \u6bcf\u4e2a\u7ebf\u6bb5\u8d77\u70b9-\u7ec8\u70b9: shape=(n, 2)
        micro_vectors23d_np = points23d_np[:-1]-points23d_np[1:]
        # \u8d77\u70b9+\u6240\u6709\u65b9\u5411\u5411\u91cf
        sta_vectors23d_np = np.concatenate((sta_point23d_np, micro_vectors23d_np), axis=0)
        # \u5fae\u89c2\u957f\u5ea6 = \u6bcf\u884c\u6210\u957f\u5411\u91cf\u957f\u5ea6\u4e4b\u548c: np.float64(4.0)
        micro_length = sum(np.linalg.norm(micro_vectors23d_np, axis=1))
        # \u5411\u91cf-\u8ba1\u6570\u5b57\u5178
        vertors23d_counts_dict = get_vertors23d_counts_dict(micro_vectors23d_np)
        # \u7b2ci\u6761\u88c2\u7eb9\u7684\u7edf\u8ba1\u53ca\u5411\u91cf\u7edf\u8ba1\u53c2\u6570
        cracki_vectors_statistical_dict = {"1\u3001\u539f\u88c2\u7eb9\u70b9"     : points23d_np,
                                           "2\u3001\u8d77\u70b9"         : sta_point23d_np,
                                           "3\u3001\u7ec8\u70b9"         : end_point23d_np,
                                           "4\u3001\u5b8f\u89c2\u5411\u91cf"     : macro_vertor23d,
                                           "5\u3001\u5b8f\u89c2\u957f\u5ea6"     : macro_length,
                                           "6\u3001\u5b8f\u89c2\u89d2\u5ea6(\u9006\u65f6\u9488\u65cb\u8f6c\u89d2\uff1a0-360)"    : macro_angle360_1,
                                           "6\u3001\u5b8f\u89c2\u89d2\u5ea6(\u987a\u65f6\u9488\u65cb\u8f6c\u89d2\uff1a0-360)"    : macro_angle360_2,
                                           "7\u3001\u5b8f\u89c2\u89d2\u5ea6(\u4e0ex\u8f74\u5939\u89d2\uff1a0-180)"    : macro_angle180,
                                           "8\u3001\u5fae\u89c2\u5411\u91cf"     : micro_vectors23d_np,
                                           "9\u3001\u8d77\u70b9-\u5fae\u89c2\u5411\u91cf": sta_vectors23d_np,
                                           "10\u3001\u5fae\u89c2\u957f\u5ea6"     : micro_length,
                                           "11\u3001\u8fc2\u66f2\u5ea6(\u5fae\u89c2\u957f\u5ea6/\u5b8f\u89c2\u957f\u5ea6)"     : micro_length/macro_length,
                                           "12\u3001\u5411\u91cf-\u8ba1\u6570\u5b57\u5178": vertors23d_counts_dict,}
        return cracki_vectors_statistical_dict
    
    def get_cracks_vectors_statistical_dict(self, imagei_cracks_infos_dict, 
                                            imagei_topological_nodes_dict,
                                            min_len=2, show=True):
        """\u8ba1\u7b97\u88c2\u7f1d\u51e0\u4f55\u53c2\u6570\u7684\u7edf\u8ba1\u7279\u5f81\u5e76\u751f\u6210\u53ef\u89c6\u5316\u56fe\u8868
        \u53c2\u6570:
            - imagei_cracks_infos_dict: \u5305\u542b\u88c2\u7f1d\u4fe1\u606f\u7684\u5b57\u5178\uff0c\u952e\u4e3a\u88c2\u7f1dID\uff0c\u503c\u4e3a\u5305\u542b\u88c2\u7f1d\u51e0\u4f55\u6570\u636e\u7684\u5217\u8868
            - imagei_topological_nodes_dict: \u88c2\u7eb9\u62d3\u6251\u8282\u70b9\u4fe1\u606f\u7684\u5b57\u5178
            - min_len: \u63d0\u53d6\u7edf\u8ba1\u53c2\u6570\u7684\u88c2\u7eb9\u70b9\u6570\u4e0b\u9650\u503c
            - show: bool, \u53ef\u9009 \u662f\u5426\u663e\u793a\u751f\u6210\u7684\u56fe\u8868 (default: True)
        \u8fd4\u56de:
            - dict: \u5305\u542b\u88c2\u7f1d\u7edf\u8ba1\u7279\u5f81\u7684\u5b57\u5178\uff0c\u5305\u62ec\u5b8f\u89c2\u957f\u5ea6\u3001\u5fae\u89c2\u957f\u5ea6\u3001\u8fc2\u66f2\u5ea6\u548c\u5b8f\u89c2\u5939\u89d2
        \u793a\u4f8b\uff1a
            cracks_statistical_results, cracks_vectors_results = self.get_cracks_vectors_statistical_dict(imagei_cracks_infos_dict, 
                                                                                                          imagei_topological_nodes_dict,
                                                                                                          min_len=2, show=True)
        """
        # \u521d\u59cb\u5316\u7edf\u8ba1\u7ed3\u679c\u5b57\u5178
        cracks_vectors_results = {"1\u3001\u5b8f\u89c2\u5411\u91cf": [],           # \u5b58\u50a8\u6bcf\u6761\u88c2\u7f1d\u7684\u5b8f\u89c2\u5411\u91cf
                                  "2\u3001\u5fae\u89c2\u5411\u91cf": [],           # \u5b58\u50a8\u6bcf\u6761\u88c2\u7f1d\u7684\u5fae\u89c2\u5411\u91cf
                                  "3\u3001\u8d77\u70b9-\u5fae\u89c2\u5411\u91cf": [],      # \u5b58\u50a8\u6bcf\u6761\u88c2\u7f1d\u7684\u8d77\u70b9\u548c\u5fae\u89c2\u5411\u91cf
                                  "4\u3001\u5411\u91cf-\u8ba1\u6570\u5b57\u5178": [],      # \u5b58\u50a8\u6bcf\u6761\u88c2\u7f1d\u7684\u5411\u91cf\u53ca\u5176\u8ba1\u6570\u5b57\u5178
                                  }
        # \u521d\u59cb\u5316\u7edf\u8ba1\u7ed3\u679c\u5b57\u5178
        cracks_statistical_results = { "\u5b8f\u89c2\u957f\u5ea6": [],    # \u5b58\u50a8\u6bcf\u6761\u88c2\u7f1d\u7684\u6574\u4f53\u957f\u5ea6
                                       "\u5fae\u89c2\u957f\u5ea6": [],    # \u5b58\u50a8\u88c2\u7f1d\u5c40\u90e8\u6bb5\u843d\u7684\u957f\u5ea6
                                       "\u8fc2\u66f2\u5ea6": [],      # \u5b58\u50a8\u88c2\u7f1d\u5b9e\u9645\u8def\u5f84\u957f\u5ea6\u4e0e\u76f4\u7ebf\u957f\u5ea6\u7684\u6bd4\u503c
                                       "\u5b8f\u89c2\u5939\u89d2": [],    # \u5b58\u50a8\u88c2\u7f1d\u6574\u4f53\u5ef6\u4f38\u65b9\u5411\u4e0ex\u8f74\u7684\u5939\u89d2(0-180\u00b0)
                                       "\u5e73\u5747\u5bbd\u5ea6": [],    # \u5b58\u50a8\u88c2\u7f1d\u5e73\u5747\u5bbd\u5ea6 np.empty((0, 1))
                                      }
        # \u904d\u5386\u6bcf\u4e00\u6761\u88c2\u7f1d\u6570\u636e
        for keyi, allpoints_midpoints_profiles_apertures_2d in imagei_cracks_infos_dict.items():
            # \u8c03\u7528\u51e0\u4f55\u53c2\u6570\u8ba1\u7b97\u51fd\u6570\uff08\u5177\u4f53\u5b9e\u73b0\u5e94\u5728get_cracki_vectors_statistical_dict_from_points23d_np\u4e2d\uff09
            if len(allpoints_midpoints_profiles_apertures_2d[0])>=min_len:
                # print(len(allpoints_midpoints_profiles_apertures_2d[0]))
                cracki_vectors_paras_dict = self.get_cracki_vectors_statistical_dict_from_points23d_np(
                                                    points23d_np=allpoints_midpoints_profiles_apertures_2d[0])
                # \u4ece\u8ba1\u7b97\u7ed3\u679c\u4e2d\u63d0\u53d6\u7edf\u8ba1\u53c2\u6570\u5e76\u5b58\u50a8
                cracks_statistical_results["\u5b8f\u89c2\u957f\u5ea6"].append(cracki_vectors_paras_dict["5\u3001\u5b8f\u89c2\u957f\u5ea6"])
                cracks_statistical_results["\u5fae\u89c2\u957f\u5ea6"].append(cracki_vectors_paras_dict["10\u3001\u5fae\u89c2\u957f\u5ea6"])
                cracks_statistical_results["\u8fc2\u66f2\u5ea6"].append(cracki_vectors_paras_dict["11\u3001\u8fc2\u66f2\u5ea6(\u5fae\u89c2\u957f\u5ea6/\u5b8f\u89c2\u957f\u5ea6)"])
                # cracks_statistical_results["\u5b8f\u89c2\u5939\u89d2"].append(cracki_vectors_paras_dict["6\u3001\u5b8f\u89c2\u89d2\u5ea6(\u987a\u65f6\u9488\u65cb\u8f6c\u89d2\uff1a0-360)"])
                # cracks_statistical_results["\u5b8f\u89c2\u5939\u89d2"].append(cracki_vectors_paras_dict["6\u3001\u5b8f\u89c2\u89d2\u5ea6(\u9006\u65f6\u9488\u65cb\u8f6c\u89d2\uff1a0-360)"])
                cracks_statistical_results["\u5b8f\u89c2\u5939\u89d2"].append(cracki_vectors_paras_dict["7\u3001\u5b8f\u89c2\u89d2\u5ea6(\u4e0ex\u8f74\u5939\u89d2\uff1a0-180)"])
                cracks_statistical_results["\u5e73\u5747\u5bbd\u5ea6"].append(np.mean(allpoints_midpoints_profiles_apertures_2d[3]))
                # cracks_statistical_results["\u5e73\u5747\u5bbd\u5ea6"]=np.concatenate((cracks_statistical_results["\u5e73\u5747\u5bbd\u5ea6"], 
                #                                                        allpoints_midpoints_profiles_apertures_2d[3],))
                # \u4ece\u8ba1\u7b97\u7ed3\u679c\u4e2d\u63d0\u53d6\u5411\u91cf\u53c2\u6570\u5e76\u5b58\u50a8
                cracks_vectors_results["1\u3001\u5b8f\u89c2\u5411\u91cf"].append(cracki_vectors_paras_dict["4\u3001\u5b8f\u89c2\u5411\u91cf"])
                cracks_vectors_results["2\u3001\u5fae\u89c2\u5411\u91cf"].append(cracki_vectors_paras_dict["8\u3001\u5fae\u89c2\u5411\u91cf"])
                cracks_vectors_results["3\u3001\u8d77\u70b9-\u5fae\u89c2\u5411\u91cf"].append(cracki_vectors_paras_dict["9\u3001\u8d77\u70b9-\u5fae\u89c2\u5411\u91cf"])
                cracks_vectors_results["4\u3001\u5411\u91cf-\u8ba1\u6570\u5b57\u5178"].append(cracki_vectors_paras_dict["12\u3001\u5411\u91cf-\u8ba1\u6570\u5b57\u5178"])
        
        # \u5c06\u5217\u8868\u8f6c\u6362\u4e3aNumPy\u6570\u7ec4\u4fbf\u4e8e\u540e\u7eed\u8ba1\u7b97
        cracks_statistical_results["\u5b8f\u89c2\u957f\u5ea6"] = np.array(cracks_statistical_results["\u5b8f\u89c2\u957f\u5ea6"])
        cracks_statistical_results["\u5fae\u89c2\u957f\u5ea6"] = np.array(cracks_statistical_results["\u5fae\u89c2\u957f\u5ea6"])
        cracks_statistical_results["\u8fc2\u66f2\u5ea6"] = np.array(cracks_statistical_results["\u8fc2\u66f2\u5ea6"])
        cracks_statistical_results["\u5b8f\u89c2\u5939\u89d2"] = np.array(cracks_statistical_results["\u5b8f\u89c2\u5939\u89d2"])
        cracks_statistical_results["\u5e73\u5747\u5bbd\u5ea6"] = np.array(cracks_statistical_results["\u5e73\u5747\u5bbd\u5ea6"])
        if show: 
            # \u88c2\u7eb9\u7f51\u7edc\u548c\u5e26\u5bbd\u88c2\u7eb9\u7f51\u7edc
            # figi_polylines2d = self.plot_polylines2d(fig=None, fig_size=(350, 175), location=(1, 2, 1), 
            #                                          save_name="\u771f\u5b9e\u88c2\u7f1d\u7f51\u7edc\uff1a0\u3001\u88c2\u7eb9\u7ebf\u56fe", 
            #                                          polylines2d_list=polylines2d_list, 
            #                                          cmap='rainbow', linewidths_np=np.ones(10000),
            #                                          labelsx='x', labelsy='y')
            # figi_polylines2d.axes[0].invert_yaxis() # \u8f74\u53cd\u8f6c\uff0c\u4f7f\u4e4b\u4fdd\u6301\u4e0e\u56fe\u50cf\u4e00\u81f4
            # figi_polylines2d.axes[0].axis('equal')
            # figi_polylines2d = self.plot_polylines2d(fig=figi_polylines2d, fig_size=(350, 175), location=(1, 2, 2), 
            #                                          save_name="\u771f\u5b9e\u88c2\u7f1d\u7f51\u7edc\uff1a0\u3001\u88c2\u7eb9\u7ebf\u56fe", 
            #                                          polylines2d_list=polylines2d_list, 
            #                                          cmap='rainbow', linewidths_np=cracks_statistical_results["\u5e73\u5747\u5bbd\u5ea6"]/10, 
            #                                          labelsx='x', labelsy='y')
            # figi_polylines2d.axes[1].invert_yaxis() # \u8f74\u53cd\u8f6c\uff0c\u4f7f\u4e4b\u4fdd\u6301\u4e0e\u56fe\u50cf\u4e00\u81f4
            # figi_polylines2d.axes[1].axis('equal')
            # \u6570\u636e\u6e05\u6d17 # \u53bb\u6389\u6b63\u8d1f\u65e0\u7a77inf\u548cNaN---\u95ed\u5408\u88c2\u7eb9\u8fc2\u66f2\u5ea6
            arr1 = cracks_statistical_results["\u8fc2\u66f2\u5ea6"]
            arr2 = cracks_statistical_results["\u5b8f\u89c2\u5939\u89d2"]
            # \u751f\u6210\u5e03\u5c14\u63a9\u7801\uff1a\u6807\u8bb0 NaN \u548c Inf \u7684\u4f4d\u7f6e
            mask = np.isnan(arr1) | np.isinf(arr1)
            # \u53cd\u9009\u63a9\u7801\uff0c\u4fdd\u7559\u6709\u6548\u5143\u7d20\uff08\u975e NaN \u4e14\u975e Inf\uff09
            tortuosities_np = arr1[~mask]
            angles_np = arr2[~mask]
            # 1. \u751f\u6210\u5b8f\u89c2\u957f\u5ea6\u3001\u5fae\u89c2\u957f\u5ea6\u3001\u8fc2\u66f2\u5ea6\u3001\u5b8f\u89c2\u5939\u89d2\u3001\u5e73\u5747\u5bbd\u5ea6\u7684\u76f4\u65b9\u56fe+KDE\u62df\u5408\u66f2\u7ebf
            figi = self.plot_hist_kde(fig=None, fig_size=(175, 90), location=(2, 3, 1), 
                save_name="\u771f\u5b9e\u88c2\u7f1d\u7f51\u7edc\uff1a1\u3001\u5b8f\u89c2\u957f\u5ea6\u3001\u5b8f\u89c2\u5939\u89d2\u3001\u5fae\u89c2\u957f\u5ea6\u3001\u8fc2\u66f2\u5ea6\u3001\u5e73\u5747\u5bbd\u5ea6\u7edf\u8ba1\u56fe", 
                Xs=cracks_statistical_results["\u5b8f\u89c2\u957f\u5ea6"], bins=20,xlabel="\u5b8f\u89c2\u957f\u5ea6")
            figi = self.plot_hist_kde(fig=figi, fig_size=(175, 90), location=(2, 3, 2), 
                save_name="\u771f\u5b9e\u88c2\u7f1d\u7f51\u7edc\uff1a1\u3001\u5b8f\u89c2\u957f\u5ea6\u3001\u5b8f\u89c2\u5939\u89d2\u3001\u5fae\u89c2\u957f\u5ea6\u3001\u8fc2\u66f2\u5ea6\u3001\u5e73\u5747\u5bbd\u5ea6\u7edf\u8ba1\u56fe", 
                Xs=cracks_statistical_results["\u5fae\u89c2\u957f\u5ea6"], bins=20,xlabel="\u5fae\u89c2\u957f\u5ea6")
            figi = self.plot_hist_kde(fig=figi, fig_size=(175, 90), location=(2, 3, 3), 
                save_name="\u771f\u5b9e\u88c2\u7f1d\u7f51\u7edc\uff1a1\u3001\u5b8f\u89c2\u957f\u5ea6\u3001\u5b8f\u89c2\u5939\u89d2\u3001\u5fae\u89c2\u957f\u5ea6\u3001\u8fc2\u66f2\u5ea6\u3001\u5e73\u5747\u5bbd\u5ea6\u7edf\u8ba1\u56fe", 
                Xs=tortuosities_np, bins=20,xlabel="\u53bb\u6b63\u8d1f\u65e0\u7a77NaN\u8fc2\u66f2\u5ea6")
            figi = self.plot_hist_kde(fig=figi, fig_size=(175, 90), location=(2, 3, 4), 
                save_name="\u771f\u5b9e\u88c2\u7f1d\u7f51\u7edc\uff1a1\u3001\u5b8f\u89c2\u957f\u5ea6\u3001\u5b8f\u89c2\u5939\u89d2\u3001\u5fae\u89c2\u957f\u5ea6\u3001\u8fc2\u66f2\u5ea6\u3001\u5e73\u5747\u5bbd\u5ea6\u7edf\u8ba1\u56fe", 
                Xs=angles_np, bins=20,xlabel="\u53bb\u6b63\u8d1f\u65e0\u7a77NaN\u5b8f\u89c2\u5939\u89d2")
            figi = self.plot_hist_kde(fig=figi, fig_size=(175, 90), location=(2, 3, 5), 
                save_name="\u771f\u5b9e\u88c2\u7f1d\u7f51\u7edc\uff1a1\u3001\u5b8f\u89c2\u957f\u5ea6\u3001\u5b8f\u89c2\u5939\u89d2\u3001\u5fae\u89c2\u957f\u5ea6\u3001\u8fc2\u66f2\u5ea6\u3001\u5e73\u5747\u5bbd\u5ea6\u7edf\u8ba1\u56fe", 
                Xs=cracks_statistical_results["\u5e73\u5747\u5bbd\u5ea6"], bins=20,xlabel="\u5e73\u5747\u5bbd\u5ea6")
            # 2. \u751f\u6210\u89d2\u5ea6\u7684\u6781\u5750\u6807\u53ef\u89c6\u5316\uff08\u4e24\u79cd\u5f62\u5f0f\uff1a\u6781\u5750\u6807\u76f4\u65b9\u56fe\uff08\u73ab\u7470\u56fe\uff09\u3001\u5bc6\u5ea6\u73ab\u7470\u56fe\uff08\u8fde\u7eed\u586b\u5145\u5f62\u5f0f\uff09\uff09
            figi_rose_hist = self.plot_rose_hist(fig=None, fig_size=(175, 90), location=(2, 3, 1), 
                                                 save_name="\u771f\u5b9e\u88c2\u7f1d\u7f51\u7edc\uff1a2\u3001\u89d2\u5ea6\u7684\u6781\u5750\u6807\u76f4\u65b9\u56fe\u4e0e\u5bc6\u5ea6\u73ab\u7470\u56fe\uff08\u7b49\u4ef7\uff09", 
                                                 angles=cracks_statistical_results["\u5b8f\u89c2\u5939\u89d2"], 
                                                 bins=None)  # \u4f7f\u7528\u9ed8\u8ba4\u503c20
            figi_rose_density = self.plot_rose_density(fig=figi_rose_hist, fig_size=(175, 90), location=(2, 3, 2), 
                                                       save_name="\u771f\u5b9e\u88c2\u7f1d\u7f51\u7edc\uff1a2\u3001\u89d2\u5ea6\u7684\u6781\u5750\u6807\u76f4\u65b9\u56fe\u4e0e\u5bc6\u5ea6\u73ab\u7470\u56fe\uff08\u7b49\u4ef7\uff09", 
                                                       angles=cracks_statistical_results["\u5b8f\u89c2\u5939\u89d2"], 
                                                       color='red', alpha=0.6, bins=None)
            # 3. \u751f\u6210\u4e8c\u7ef4\u8054\u5408\u5206\u5e03\u6781\u5750\u6807\u56fe\uff08\u98ce\u5411\u73ab\u7470\u56fe\uff09\u2014\u2014\u5b8f\u89c2\u5939\u89d2\u4e0e\u5b8f\u89c2\u957f\u5ea6\u3001\u5fae\u89c2\u957f\u5ea6\u3001\u8fc2\u66f2\u5ea6\u3001\u5e73\u5747\u5bbd\u5ea6\u7684\u8054\u5408\u5206\u5e03
            figi = self.plot_windrose2d(fig=None, fig_size=(175, 90), location=(2, 3, 1), 
                                        save_name="\u771f\u5b9e\u88c2\u7f1d\u7f51\u7edc\uff1a3\u3001\u5b8f\u89c2\u5939\u89d2\u4e0e\u5fae\u89c2\u957f\u5ea6\u3001\u5fae\u89c2\u957f\u5ea6\u3001\u8fc2\u66f2\u5ea6\u3001\u5e73\u5747\u5bbd\u5ea6\u4e8c\u7ef4\u73ab\u7470\u56fe", 
                                        method="contourf",  # \u4f7f\u7528\u586b\u5145\u7b49\u9ad8\u7ebf
                                        Xs=cracks_statistical_results["\u5b8f\u89c2\u5939\u89d2"],  # \u98ce\u5411\uff08\u89d2\u5ea6\uff09
                                        Ys=cracks_statistical_results["\u5b8f\u89c2\u957f\u5ea6"],   # \u98ce\u901f\uff08\u5fae\u89c2\u957f\u5ea6\uff09
                                        Ybins=None)          # \u81ea\u52a8\u786e\u5b9abins
            figi = self.plot_windrose2d(fig=figi, fig_size=(175, 90), location=(2, 3, 2), 
                                        save_name="\u771f\u5b9e\u88c2\u7f1d\u7f51\u7edc\uff1a3\u3001\u5b8f\u89c2\u5939\u89d2\u4e0e\u5fae\u89c2\u957f\u5ea6\u3001\u5fae\u89c2\u957f\u5ea6\u3001\u8fc2\u66f2\u5ea6\u3001\u5e73\u5747\u5bbd\u5ea6\u4e8c\u7ef4\u73ab\u7470\u56fe", 
                                        method="contourf", 
                                        Xs=cracks_statistical_results["\u5b8f\u89c2\u5939\u89d2"], 
                                        Ys=cracks_statistical_results["\u5fae\u89c2\u957f\u5ea6"], 
                                        Ybins=None)
            figi = self.plot_windrose2d(fig=figi, fig_size=(175, 90), location=(2, 3, 3), 
                                        save_name="\u771f\u5b9e\u88c2\u7f1d\u7f51\u7edc\uff1a3\u3001\u5b8f\u89c2\u5939\u89d2\u4e0e\u5fae\u89c2\u957f\u5ea6\u3001\u5fae\u89c2\u957f\u5ea6\u3001\u8fc2\u66f2\u5ea6\u3001\u5e73\u5747\u5bbd\u5ea6\u4e8c\u7ef4\u73ab\u7470\u56fe", 
                                        method="contourf", 
                                        Xs=angles_np, 
                                        Ys=tortuosities_np,   # \u6b64\u5904\u6539\u4e3a\u8fc2\u66f2\u5ea6
                                        Ybins=None)
            figi = self.plot_windrose2d(fig=figi, fig_size=(175, 90), location=(2, 3, 4), 
                                        save_name="\u771f\u5b9e\u88c2\u7f1d\u7f51\u7edc\uff1a3\u3001\u5b8f\u89c2\u5939\u89d2\u4e0e\u5fae\u89c2\u957f\u5ea6\u3001\u5fae\u89c2\u957f\u5ea6\u3001\u8fc2\u66f2\u5ea6\u3001\u5e73\u5747\u5bbd\u5ea6\u4e8c\u7ef4\u73ab\u7470\u56fe", 
                                        method="contourf", 
                                        Xs=cracks_statistical_results["\u5b8f\u89c2\u5939\u89d2"], 
                                        Ys=cracks_statistical_results["\u5e73\u5747\u5bbd\u5ea6"],   # \u6b64\u5904\u6539\u4e3a\u8fc2\u66f2\u5ea6
                                        Ybins=None)
        
        # \u8fd4\u56de\u7edf\u8ba1\u7ed3\u679c\uff08\u65e0\u8bba\u662f\u5426\u663e\u793a\u56fe\u8868\u90fd\u8fd4\u56de\uff09
        return cracks_statistical_results, cracks_vectors_results
    
    #%%===\u968f\u673a\u91cd\u5efa---QSGS
    def gen_qsgs_2d(self, box2d=[100,100], vs=0.3, cdd=0.01, d=[0.2,0.1], seed=0, show=True, voxel_size=1):
        """\u4f7f\u7528QSGS(\u56db\u53c2\u6570\u968f\u673a\u751f\u957f)\u7b97\u6cd5\u751f\u62102D\u591a\u5b54\u4ecb\u8d28\u7ed3\u6784
            https://www.cnblogs.com/elapsetor/p/16749467.html
            [1] Wang M ,  Wang J ,  Pan N , et al. Mesoscopic predictions of 
                the effective thermal conductivity for microscale random porous media.[J]. 
                Physical Review E Statistical Nonlinear & Soft Matter Physics, 2007, 75(3):036702.
        \u529f\u80fd:
            \u5728\u7ed9\u5b9a\u533a\u57df\u5185\u4f7f\u7528QSGS\u7b97\u6cd5\u751f\u6210\u6307\u5b9a\u5b54\u9699\u7387\u76842D\u591a\u5b54\u4ecb\u8d28\u7ed3\u6784
        \u53c2\u6570:
            - box2d: list\u6216int, \u76d2\u5b50\u5927\u5c0f,\u683c\u5f0f\u4e3a[height, width]\u6216\u5355\u4e2a\u6570\u5b57\u8868\u793a\u6b63\u65b9\u5f62
            - vs: float, \u56fa\u76f8\u4f53\u79ef\u5206\u6570(0-1\u4e4b\u95f4)
            - cdd: float, \u968f\u673a\u751f\u6210\u79cd\u5b50\u6982\u7387
            - d: list\u6216float, \u751f\u957f\u6982\u7387,\u683c\u5f0f\u4e3a:
                - \u5355\u4e2a\u6570:\u6240\u6709\u65b9\u5411\u76f8\u540c\u6982\u7387
                - [d1_4, d5_8]:\u524d4\u4e2a\u65b9\u5411\u548c\u540e4\u4e2a\u65b9\u5411\u4e0d\u540c\u6982\u7387
                - [d1,...,d8]:8\u4e2a\u65b9\u5411\u72ec\u7acb\u6982\u7387
                    \u65b9\u5411\u5b9a\u4e49:
                        6   2   5
                         \ | /
                      3 \u2014\u2014 0 \u2014\u2014 1
                         / | \
                       7   4   8
        \u8fd4\u56de:
            numpy.ndarray: \u751f\u6210\u7684\u4e8c\u7ef4\u591a\u5b54\u4ecb\u8d28\u7ed3\u6784\u6570\u7ec4(0\u8868\u793a\u5b54\u9699,1\u8868\u793a\u56fa\u76f8)
        \u629b\u51fa:
            ValueError: \u8f93\u5165\u53c2\u6570\u4e0d\u5408\u6cd5\u65f6\u629b\u51fa
        \u793a\u4f8b:
            \u751f\u6210100x100\u7684\u7ed3\u6784,\u56fa\u76f8\u73870.3,\u79cd\u5b50\u6982\u73870.01,\u751f\u957f\u6982\u7387[0.2,0.1] 
            qsgs2d_np = self.gen_qsgs_2d(box2d=[100,100], vs=0.3, cdd=0.01, d=[0.2,0.1], seed=0, show=True, voxel_size=1)
            # \u4f7f\u7528\u4e0d\u540c\u751f\u957f\u6982\u7387
            qsgs2d_np = self.gen_qsgs_2d(box2d=[100,100], vs=0.4, cdd=0.007, d=[0.1,0.1,0.1,0.1,0.2,0.05,0.2,0.05], seed=0, show=True, voxel_size=1)
        """
        # \u53c2\u6570\u68c0\u67e5\u548c\u9884\u5904\u7406
        if isinstance(box2d, (int, float)):
            length = width = int(box2d)
        elif len(box2d) == 2:
            length, width = map(int, box2d)
        else:
            raise ValueError("\u76d2\u5b50\u5927\u5c0f\u53c2\u6570\u8f93\u5165\u6709\u8bef!")
            
        if not 0 <= vs <= 1:
            raise ValueError("\u56fa\u76f8\u4f53\u79ef\u5206\u6570vs\u5fc5\u987b\u57280-1\u4e4b\u95f4!")
            
        if cdd < 0:
            raise ValueError("\u521d\u59cb\u79cd\u5b50\u6982\u7387cdd\u5fc5\u987b\u5927\u4e8e0!")
        
        # \u5904\u7406\u751f\u957f\u6982\u7387\u53c2\u6570
        if isinstance(d, (int, float)): # \u8f93\u5165\u4e3a1\u4e2a\u503c
            direc_prob = np.ones(8) * d
        elif len(d) == 2:
            direc_prob = np.array([d[0]]*4 + [d[1]]*4)
        elif len(d) == 8:
            direc_prob = np.array(d)
        else:
            raise ValueError("\u751f\u957f\u6982\u7387\u53c2\u6570d\u8f93\u5165\u6709\u8bef!")
        
        np.random.seed(seed) # \u8bbe\u7f6e NumPy \u968f\u673a\u6570\u751f\u6210\u5668\u7684\u79cd\u5b50\u503c
        # \u521d\u59cb\u5316\u53c2\u6570
        solid_need = round(vs * length * width)
        qsgs2d_np = np.zeros((length, width))
        direc = np.array([[1,0], [0,1], [-1,0], [0,-1],
                          [1,1], [-1,1], [-1,-1], [1,-1]])
        # \u521d\u59cb\u79cd\u5b50
        cdd_arr = np.random.rand(length, width)
        cdd_logic = cdd_arr < cdd
        qsgs2d_np[cdd_logic] = 1
        solid_arr = np.where(cdd_logic.flatten())[0]
        solid_num = len(solid_arr)
        n_solid = solid_num
        # \u751f\u957f\u8fc7\u7a0b
        cnt = 0
        flag = True
        while solid_num <= solid_need and flag:
            for idx in range(solid_num):
                sx, sy = np.unravel_index(solid_arr[idx], (length, width))
                for i in range(8):
                    new_x = sx + direc[i,0]
                    new_y = sy + direc[i,1]
                    
                    if 0 <= new_x < length and 0 <= new_y < width:
                        if np.random.rand() < direc_prob[i] and qsgs2d_np[new_x,new_y] == 0:
                            qsgs2d_np[new_x,new_y] = 1
                            n_solid += 1
                            solid_arr = np.append(solid_arr, 
                                                  np.ravel_multi_index((new_x,new_y), (length,width)))
                     
                if n_solid > solid_need:
                    flag = False
                    break
            
            solid_num = n_solid
            vol_solid = solid_num / (length * width)
            cnt += 1
            if cnt > 1e5:
                flag = False
                print("\u8fed\u4ee3\u6b21\u6570\u8fc7\u591a,\u53ef\u80fd\u65e0\u6cd5\u751f\u6210!")
            
            if cnt % 2 == 0:
                print(f"\u7b2c{cnt}\u6b21\u8fed\u4ee3,\u56fa\u76f8\u4f53\u79ef\u5206\u6570{vol_solid:.4f}")
        
        if show:
            self.show_qsgs23d_np(qsgs23d_np=qsgs2d_np, voxel_size=voxel_size)
        
        return qsgs2d_np

    def gen_qsgs_3d(self, box3d=(50,50,50), p1=0.3, p2=0.7, cd=6, seed=0, show=True, voxel_size=1):
        """\u4f7f\u7528QSGS\u7b97\u6cd5\u751f\u62103D\u968f\u673a\u7ed3\u6784
            https://www.bilibili.com/opus/698188788537491507
        \u529f\u80fd:
            \u57fa\u4e8eQSGS(Quartet Structure Generation Set)\u7b97\u6cd5\u751f\u62103D\u4e8c\u76f8\u968f\u673a\u7ed3\u6784
        \u53c2\u6570:
            - box3d (tuple): 3D\u7ed3\u6784\u7684\u5c3a\u5bf8 (nx, ny, nz)
            - p1 (float): \u4e3b\u76f8\u7684\u4f53\u79ef\u5206\u6570 (0-1)
            - p2 (float): \u751f\u957f\u6982\u7387 (0-1) 
            - cd (int): \u751f\u957f\u65b9\u5411\u6570\u91cf,\u9ed8\u8ba46(\u4e0a\u4e0b\u5de6\u53f3\u524d\u540e)
        \u8fd4\u56de:
            numpy.ndarray: 3D\u4e8c\u503c\u6570\u7ec4,0\u8868\u793a\u57fa\u8d28\u76f8,1\u8868\u793a\u751f\u957f\u76f8
        \u629b\u51fa:
            ValueError: \u5f53\u8f93\u5165\u53c2\u6570\u4e0d\u5728\u6709\u6548\u8303\u56f4\u5185\u65f6
        \u793a\u4f8b:
            qsgs3d_np = self.gen_qsgs_3d(box3d=(50,50,50), p1=0.3, p2=0.7, cd=6, seed=0, show=True, voxel_size=1)
        """
        # \u68c0\u67e5\u53c2\u6570
        if not (0 < p1 < 1 and 0 < p2 < 1):
            raise ValueError("p1\u548cp2\u5fc5\u987b\u57280\u52301\u4e4b\u95f4")
        
        if not isinstance(cd, int) or cd < 1:
            raise ValueError("cd\u5fc5\u987b\u4e3a\u6b63\u6574\u6570")
        
        np.random.seed(seed) # \u8bbe\u7f6e NumPy \u968f\u673a\u6570\u751f\u6210\u5668\u7684\u79cd\u5b50\u503c
        nx, ny, nz = box3d
        qsgs3d_np = np.zeros((nx, ny, nz), dtype=np.int8)
        # \u8ba1\u7b97\u76ee\u6807\u76f8\u6570\u91cf
        n_target = int(nx * ny * nz * p1)
        # \u968f\u673a\u653e\u7f6e\u521d\u59cb\u6838
        n_cores = int(n_target * 0.01) # \u521d\u59cb\u6838\u6570\u91cf\u4e3a\u76ee\u6807\u76841%
        core_points = np.random.choice(nx*ny*nz, n_cores, replace=False)
        for point in core_points:
            x = point // (ny*nz)
            y = (point % (ny*nz)) // nz  
            z = point % nz
            qsgs3d_np[x,y,z] = 1
        
        # \u5b9a\u4e496\u4e2a\u751f\u957f\u65b9\u5411(\u4e0a\u4e0b\u5de6\u53f3\u524d\u540e)
        dirs = [(0,0,1), (0,0,-1), (0,1,0), (0,-1,0), (1,0,0), (-1,0,0)]
        if cd > 6:
            # \u53ef\u4ee5\u6dfb\u52a0\u66f4\u591a\u5bf9\u89d2\u7ebf\u65b9\u5411
            diag_dirs = [(1,1,0), (1,-1,0), (-1,1,0), (-1,-1,0),
                         (1,0,1), (1,0,-1), (-1,0,1), (-1,0,-1),
                         (0,1,1), (0,1,-1), (0,-1,1), (0,-1,-1)]
            dirs.extend(diag_dirs[:cd-6])
        
        # \u5f00\u59cb\u751f\u957f\u8fc7\u7a0b
        while np.sum(qsgs3d_np) < n_target:
            # \u627e\u5230\u6240\u6709\u754c\u9762\u50cf\u7d20
            interface = []
            for x in range(nx):
                for y in range(ny):
                    for z in range(nz):
                        if qsgs3d_np[x,y,z] == 0:
                            # \u68c0\u67e5\u90bb\u57df\u662f\u5426\u6709\u751f\u957f\u76f8
                            for dx,dy,dz in dirs:
                                nx_, ny_, nz_ = x+dx, y+dy, z+dz
                                if (0 <= nx_ < nx and 0 <= ny_ < ny and 
                                    0 <= nz_ < nz and qsgs3d_np[nx_,ny_,nz_] == 1):
                                    interface.append((x,y,z))
                                    break
                                    
            # \u6839\u636e\u6982\u7387\u51b3\u5b9a\u751f\u957f
            for x,y,z in interface:
                if np.random.random() < p2:
                    qsgs3d_np[x,y,z] = 1
                    if np.sum(qsgs3d_np) >= n_target:
                        break
        
        if show:
            self.show_qsgs23d_np(qsgs23d_np=qsgs3d_np, voxel_size=voxel_size)
        
        return qsgs3d_np

    def show_qsgs23d_np(self, qsgs23d_np, voxel_size=1):
        """\u663e\u793a\u7531QSGS\u751f\u6210\u7684\u4e09\u7ef4\u6570\u7ec4\u4f5c\u4e3a\u4f53\u7d20\u7f51\u683c\u3002
        \u53c2\u6570:
            - qsgs23d_np -\u7531QSGS\u751f\u6210\u7684\u4e09\u7ef4NumPy\u6570\u7ec4\uff0c\u503c\u4e3a0\u62161\u3002
            - voxel_size -\u4f53\u7d20\u7f51\u683c\u7684\u4f53\u7d20\u5927\u5c0f\uff0c\u9ed8\u8ba4\u4e3a1\u3002
        \u793a\u4f8b\uff1a
            qsgs2d_np = self.gen_qsgs_2d([100,100], 0.3, 0.01, [0.2,0.1])
            self.show_qsgs23d_np(qsgs23d_np=qsgs2d_np, voxel_size=1)
            qsgs3d_np = self.gen_qsgs_3d((50,50,50), 0.3, 0.7)
            self.show_qsgs23d_np(qsgs23d_np=qsgs3d_np, voxel_size=1)
        """
        # \u63d0\u53d6\u503c\u4e3a1\u7684\u5143\u7d20\u7684\u5750\u6807
        pixels23d_np = np.array(np.where(qsgs23d_np == 1)).T
        # \u68c0\u67e5\u5750\u6807\u7684\u7ef4\u5ea6\uff0c\u786e\u4fdd\u662f3D\u5750\u6807
        if pixels23d_np.shape[1] == 3:
            # \u5982\u679c\u5df2\u7ecf\u662f3D\u5750\u6807\uff0c\u65e0\u9700\u5904\u7406
            pass
        elif pixels23d_np.shape[1] == 2:
            # \u5982\u679c\u662f2D\u5750\u6807\uff0c\u6dfb\u52a0\u4e00\u4e2a\u7ef4\u5ea6\uff08Z\u8f74\uff09\uff0c\u5e76\u586b\u5145\u4e3a0
            pixels23d_np = np.concatenate((pixels23d_np, np.zeros(len(pixels23d_np)).reshape(-1,1)), axis=1)
        else:
            # \u5982\u679c\u5750\u6807\u7ef4\u5ea6\u65e2\u4e0d\u662f2\u4e5f\u4e0d\u662f3\uff0c\u6253\u5370\u9519\u8bef\u4fe1\u606f
            print(f"QSGS\u83b7\u5f97\u7684\u4f53\u7d20\u5750\u6807\u5bf9\u957f\u5ea6\u4e0d\u4e3a2\u62163")
            return  # \u63d0\u524d\u9000\u51fa\u51fd\u6570
        
        # \u5c06\u5750\u6807\u8f6c\u6362\u4e3a\u6d6e\u70b9\u6570\u7c7b\u578b\uff0c\u5e76\u91cd\u65b0\u6392\u5217\u4e3aNx3\u7684\u683c\u5f0f
        points3d_np = pixels23d_np.astype(float)
        points3d_np = np.hstack([points3d_np[:,0].reshape(-1,1), 
                                 points3d_np[:,1].reshape(-1,1),
                                 points3d_np[:,2].reshape(-1,1)])
        # \u521b\u5efa\u70b9\u4e91\u5bf9\u8c61
        points3d_pcdi = o3d.geometry.PointCloud()
        points3d_pcdi.points = o3d.utility.Vector3dVector(points3d_np)  # \u5c06NumPy\u6570\u7ec4\u8f6c\u6362\u4e3aOpen3D\u7684\u70b9\u4e91\u683c\u5f0f
        # \u5c06\u70b9\u4e91\u8f6c\u6362\u4e3a\u4f53\u7d20\u7f51\u683c\uff0c\u8bbe\u7f6e\u4f53\u7d20\u5927\u5c0f
        voxel_grid = o3d.geometry.VoxelGrid.create_from_point_cloud(points3d_pcdi, voxel_size)
        # \u53ef\u89c6\u5316\u4f53\u7d20\u7f51\u683c
        o3d.visualization.draw_geometries([voxel_grid])
    
    #%%===\u968f\u673a\u91cd\u5efa---\u5143\u80de\u81ea\u52a8\u673a
    # https://blog.csdn.net/shaozheng0503/article/details/131740734?ops_request_misc=&request_id=&biz_id=102&utm_term=%E5%85%83%E8%83%9E%E8%87%AA%E5%8A%A8%E6%9C%BA&utm_medium=distribute.pc_search_result.none-task-blog-2~all~sobaiduweb~default-1-131740734.142^v102^pc_search_result_base4&spm=1018.2226.3001.4187
    # https://wenku.csdn.net/answer/7thcne8bfi?ops_request_misc=%257B%2522request%255Fid%2522%253A%25224a1a082f925d9877c01734b3fa54ecaa%2522%252C%2522scm%2522%253A%252220140713.130102334.pc%255Fall.%2522%257D&request_id=4a1a082f925d9877c01734b3fa54ecaa&biz_id=&utm_medium=distribute.pc_search_result.none-task-chatgpt-2~all~first_rank_ecpm_v1~rank_v31_ecpm-10-7thcne8bfi-null-null.142^v102^pc_search_result_base4&utm_term=%E5%85%83%E8%83%9E%E8%87%AA%E5%8A%A8%E6%9C%BA%E6%99%B6%E7%B2%92%E7%BB%86%E5%8C%96%E7%9A%84%E4%BB%A3%E7%A0%81&spm=1018.2226.3001.4187
    def grains_growth_2d(self, n=100, iterations=100, num_grains=10, threshold=3, seed=0):
        """\u4e8c\u7ef4\u6676\u7c92\u751f\u957f\u6a21\u62df\u51fd\u6570
        \u53c2\u6570:
            - n: \u7f51\u683c\u8fb9\u957f\u3002\u51b3\u5b9a\u4e86\u6676\u7c92\u751f\u957f\u6a21\u62df\u7684\u7a7a\u95f4\u5c3a\u5ea6\uff0c\u8f83\u5927\u7684\u7f51\u683c\u8fb9\u957f\u5141\u8bb8\u6676\u7c92\u751f\u957f\u5230\u66f4\u5927\u7684\u5c3a\u5bf8\uff0c\u4f46\u4f1a\u589e\u52a0\u8ba1\u7b97\u590d\u6742\u5ea6\u548c\u6a21\u62df\u65f6\u95f4\u3002
            - iterations: \u6a21\u62df\u6b65\u6570\u3002\u51b3\u5b9a\u4e86\u6676\u7c92\u751f\u957f\u6a21\u62df\u7684\u65f6\u95f4\u5c3a\u5ea6\uff0c\u66f4\u591a\u7684\u6a21\u62df\u6b65\u6570\u5141\u8bb8\u6676\u7c92\u6709\u66f4\u591a\u7684\u673a\u4f1a\u751f\u957f\u548c\u5408\u5e76\uff0c\u4f46\u4f1a\u589e\u52a0\u8ba1\u7b97\u65f6\u95f4\u3002
            - num_grains: \u521d\u59cb\u6676\u7c92\u6570\u91cf\u3002\u51b3\u5b9a\u4e86\u6676\u7c92\u751f\u957f\u6a21\u62df\u7684\u521d\u59cb\u6761\u4ef6\uff0c\u66f4\u591a\u7684\u521d\u59cb\u6676\u7c92\u6570\u91cf\u4f1a\u589e\u52a0\u6676\u7c92\u4e4b\u95f4\u7684\u7ade\u4e89\uff0c\u4f46\u53ef\u80fd\u4f1a\u589e\u52a0\u6a21\u62df\u65f6\u95f4\u3002
            - threshold: \u6676\u7c92\u751f\u957f\u7684\u9608\u503c\u3002\u51b3\u5b9a\u4e86\u6676\u7c92\u751f\u957f\u7684\u6761\u4ef6\uff0c\u8f83\u9ad8\u7684\u9608\u503c\u4f1a\u51cf\u6162\u6676\u7c92\u751f\u957f\u7684\u901f\u5ea6\uff0c\u4f46\u53ef\u80fd\u4f1a\u5bfc\u81f4\u6676\u7c92\u5c3a\u5bf8\u5206\u5e03\u66f4\u5747\u5300\u3002
            - seed: \u968f\u673a\u6570\u751f\u6210\u5668\u7684\u79cd\u5b50\u503c\u3002\u7528\u4e8e\u7ed3\u679c\u7684\u53ef\u91cd\u590d\u6027\uff0c\u9ed8\u8ba4\u4e3a0\u3002
        \u793a\u4f8b:
            grains2d_np = self.grains_growth_2d(n=100, iterations=100, num_grains=10, threshold=3, seed=0)
        """
        # \u8bbe\u7f6e NumPy \u968f\u673a\u6570\u751f\u6210\u5668\u7684\u79cd\u5b50\u503c\uff0c\u786e\u4fdd\u7ed3\u679c\u7684\u53ef\u91cd\u590d\u6027
        np.random.seed(seed)
        # \u521d\u59cb\u5316\u7f51\u683c\uff0c\u5927\u5c0f\u4e3a n x n\uff0c\u7c7b\u578b\u4e3a\u6574\u6570\uff0c\u6240\u6709\u5143\u7d20\u521d\u59cb\u503c\u4e3a0
        grains2d_np = np.zeros((n, n), dtype=int)
        # \u5728\u7f51\u683c\u4e2d\u968f\u673a\u653e\u7f6e num_grains \u4e2a\u6676\u7c92\uff0c\u6bcf\u4e2a\u6676\u7c92\u7528\u4e00\u4e2a\u552f\u4e00\u7684\u7f16\u53f7\u8868\u793a\uff08\u4ece1\u5230num_grains\uff09
        np.put(grains2d_np, np.random.choice(range(n * n), num_grains, replace=False), list(range(1, num_grains + 1)))
        # \u5b9a\u4e49\u6469\u5c14\u90bb\u5c45\uff08Moore neighborhood\uff09\u7684\u504f\u79fb\u91cf
        neighbors = [(-1, -1), (-1, 0), (-1, 1),
                     (0, -1),          (0, 1),
                     (1, -1),  (1, 0), (1, 1)]
        # \u8fdb\u884c iterations \u6b65\u7684\u6676\u7c92\u751f\u957f\u6a21\u62df
        for _ in range(iterations):
            # \u521b\u5efa\u5f53\u524d\u7f51\u683c\u7684\u526f\u672c\uff0c\u7528\u4e8e\u66f4\u65b0
            updated_map = grains2d_np.copy()
            # \u904d\u5386\u7f51\u683c\u4e2d\u7684\u6bcf\u4e2a\u5143\u80de
            for x in range(n):
                for y in range(n):
                    # \u5982\u679c\u5f53\u524d\u5143\u80de\u672a\u7ed3\u6676\uff08\u503c\u4e3a0\uff09
                    if not grains2d_np[x, y]:
                        # \u83b7\u53d6\u5f53\u524d\u5143\u80de\u7684\u56db\u4e2a\u90bb\u5c45\u7684\u6676\u7c92\u7f16\u53f7
                        neighbor_values = [grains2d_np[(x + di) % n, (y + dj) % n] for di, dj in neighbors]
                        # \u8ba1\u7b97\u6bcf\u4e2a\u6676\u7c92\u7f16\u53f7\u7684\u51fa\u73b0\u6b21\u6570
                        counts = np.bincount(np.array(neighbor_values)[np.nonzero(neighbor_values)])
                        # \u5982\u679c\u51fa\u73b0\u6b21\u6570\u6700\u591a\u7684\u6676\u7c92\u7f16\u53f7\u7684\u51fa\u73b0\u6b21\u6570\u5927\u4e8e\u6216\u7b49\u4e8e\u9608\u503c
                        if len(counts) >= threshold:
                            # \u5c06\u5f53\u524d\u5143\u80de\u7684\u503c\u66f4\u65b0\u4e3a\u51fa\u73b0\u6b21\u6570\u6700\u591a\u7684\u6676\u7c92\u7f16\u53f7
                            updated_map[x, y] = np.argmax(counts)
            
            # \u66f4\u65b0\u7f51\u683c
            grains2d_np = updated_map
        
        # \u4f7f\u7528 matshow \u663e\u793a\u7f51\u683c\uff0c\u5e76\u6dfb\u52a0\u989c\u8272\u6761
        plt.matshow(grains2d_np, cmap=plt.cm.Set3)
        plt.colorbar()
        plt.show()
        # \u8fd4\u56de\u6700\u7ec8\u7684\u6676\u7c92\u5206\u5e03\u7f51\u683c
        return grains2d_np
    
    def grains_growth_3d(self, n=100, iterations=100, num_grains=10, threshold=3, seed=0):
        """\u4e09\u7ef4\u6676\u7c92\u751f\u957f\u6a21\u62df\u51fd\u6570
        \u53c2\u6570:
            - n: \u7f51\u683c\u8fb9\u957f\uff0c\u51b3\u5b9a\u4e86\u6676\u7c92\u751f\u957f\u6a21\u62df\u7684\u7a7a\u95f4\u5c3a\u5ea6\uff0c\u8f83\u5927\u7684\u7f51\u683c\u8fb9\u957f\u5141\u8bb8\u6676\u7c92\u751f\u957f\u5230\u66f4\u5927\u7684\u5c3a\u5bf8\uff0c\u4f46\u4f1a\u589e\u52a0\u8ba1\u7b97\u590d\u6742\u5ea6\u548c\u6a21\u62df\u65f6\u95f4\u3002
            - iterations: \u6a21\u62df\u6b65\u6570\uff0c\u51b3\u5b9a\u4e86\u6676\u7c92\u751f\u957f\u6a21\u62df\u7684\u65f6\u95f4\u5c3a\u5ea6\uff0c\u66f4\u591a\u7684\u6a21\u62df\u6b65\u6570\u5141\u8bb8\u6676\u7c92\u6709\u66f4\u591a\u7684\u673a\u4f1a\u751f\u957f\u548c\u5408\u5e76\uff0c\u4f46\u4f1a\u589e\u52a0\u8ba1\u7b97\u65f6\u95f4\u3002
            - num_grains: \u521d\u59cb\u6676\u7c92\u6570\u91cf\uff0c\u51b3\u5b9a\u4e86\u6676\u7c92\u751f\u957f\u6a21\u62df\u7684\u521d\u59cb\u6761\u4ef6\uff0c\u66f4\u591a\u7684\u521d\u59cb\u6676\u7c92\u6570\u91cf\u4f1a\u589e\u52a0\u6676\u7c92\u4e4b\u95f4\u7684\u7ade\u4e89\uff0c\u4f46\u53ef\u80fd\u4f1a\u589e\u52a0\u6a21\u62df\u65f6\u95f4\u3002
            - threshold: \u6676\u7c92\u751f\u957f\u7684\u9608\u503c\uff0c\u51b3\u5b9a\u4e86\u6676\u7c92\u751f\u957f\u7684\u6761\u4ef6\uff0c\u8f83\u9ad8\u7684\u9608\u503c\u4f1a\u51cf\u6162\u6676\u7c92\u751f\u957f\u7684\u901f\u5ea6\uff0c\u4f46\u53ef\u80fd\u4f1a\u5bfc\u81f4\u6676\u7c92\u5c3a\u5bf8\u5206\u5e03\u66f4\u5747\u5300\u3002
        \u793a\u4f8b:
            grains3d_np = self.grains_growth_3d(n=20, iterations=100, num_grains=10, threshold=3, seed=0)
        """
        np.random.seed(seed)  # \u8bbe\u7f6e NumPy \u968f\u673a\u6570\u751f\u6210\u5668\u7684\u79cd\u5b50\u503c
        # \u521d\u59cb\u5316\u7f51\u683c\uff0c\u5927\u5c0f\u4e3a n x n x n\uff0c\u7c7b\u578b\u4e3a\u6574\u6570
        grains3d_np = np.zeros((n, n, n), dtype=int)
        # \u5728\u7f51\u683c\u4e2d\u968f\u673a\u653e\u7f6e num_grains \u4e2a\u6676\u7c92\uff0c\u6bcf\u4e2a\u6676\u7c92\u7528\u4e00\u4e2a\u552f\u4e00\u7684\u7f16\u53f7\u8868\u793a\uff08\u4ece1\u5230num_grains\uff09
        np.put(grains3d_np, np.random.choice(range(n * n * n), num_grains, replace=False), list(range(1, num_grains + 1)))
        # \u5b9a\u4e49\u6469\u5c14\u90bb\u5c45\uff08Moore neighborhood\uff09\u7684\u504f\u79fb\u91cf
        neighbors = [(-1, -1, -1), (-1, -1, 0), (-1, -1, 1),
                     (-1, 0, -1),  (-1, 0, 0),  (-1, 0, 1),
                     (-1, 1, -1),  (-1, 1, 0),  (-1, 1, 1),
                     (0, -1, -1),  (0, -1, 0),  (0, -1, 1),
                     (0, 0, -1),           (0, 0, 1),
                     (0, 1, -1),   (0, 1, 0),   (0, 1, 1),
                     (1, -1, -1),  (1, -1, 0),  (1, -1, 1),
                     (1, 0, -1),   (1, 0, 0),   (1, 0, 1),
                     (1, 1, -1),   (1, 1, 0),   (1, 1, 1)]
        # \u8fdb\u884c iterations \u6b65\u7684\u6676\u7c92\u751f\u957f\u6a21\u62df
        for _ in range(iterations):
            # \u521b\u5efa\u5f53\u524d\u7f51\u683c\u7684\u526f\u672c\uff0c\u7528\u4e8e\u66f4\u65b0
            updated_map = grains3d_np.copy()
            # \u904d\u5386\u7f51\u683c\u4e2d\u7684\u6bcf\u4e2a\u5143\u80de
            for x in range(n):
                for y in range(n):
                    for z in range(n):
                        # \u5982\u679c\u5f53\u524d\u5143\u80de\u672a\u7ed3\u6676\uff08\u503c\u4e3a0\uff09
                        if not grains3d_np[x, y, z]:
                            # \u83b7\u53d6\u5f53\u524d\u5143\u80de\u768426\u4e2a\u90bb\u5c45\u7684\u6676\u7c92\u7f16\u53f7
                            neighbor_values = [grains3d_np[(x + di) % n, (y + dj) % n, (z + dk) % n] for di, dj, dk in neighbors]
                            # \u8ba1\u7b97\u6bcf\u4e2a\u6676\u7c92\u7f16\u53f7\u7684\u51fa\u73b0\u6b21\u6570
                            counts = np.bincount(np.array(neighbor_values)[np.nonzero(neighbor_values)])
                            # \u5982\u679c\u51fa\u73b0\u6b21\u6570\u6700\u591a\u7684\u6676\u7c92\u7f16\u53f7\u7684\u51fa\u73b0\u6b21\u6570\u5927\u4e8e\u6216\u7b49\u4e8e\u9608\u503c
                            if len(counts) >= threshold:
                                # \u5c06\u5f53\u524d\u5143\u80de\u7684\u503c\u66f4\u65b0\u4e3a\u51fa\u73b0\u6b21\u6570\u6700\u591a\u7684\u6676\u7c92\u7f16\u53f7
                                updated_map[x, y, z] = np.argmax(counts)
               
            # \u66f4\u65b0\u7f51\u683c
            grains3d_np = updated_map
        
        # \u4f7f\u7528 matshow \u663e\u793a\u7f51\u683c\u7684\u4e00\u4e2a\u5207\u7247\uff0c\u5e76\u6dfb\u52a0\u989c\u8272\u6761
        slice_index = n // 2  # \u9009\u62e9\u4e2d\u95f4\u7684\u5207\u7247
        plt.matshow(grains3d_np[slice_index, :, :], cmap=plt.cm.Set3)
        plt.colorbar()
        plt.title(f'3D Grain Growth (Slice {slice_index})')
        plt.show()
        return grains3d_np
    
    def show_grains23d_np(self, grains23d_np, voxel_size=1, colormap_name="viridis", seed=0):
        """\u663e\u793a\u7531\u5143\u80de\u81ea\u52a8\u673a\u751f\u6210\u7684\u4e09\u7ef4\u6570\u7ec4\u4f5c\u4e3a\u4f53\u7d20\u7f51\u683c\u3002
        \u53c2\u6570:
            - grains23d_np: \u7531QSGS\u751f\u6210\u7684\u4e09\u7ef4NumPy\u6570\u7ec4\uff0c\u503c\u4e3a0\u62161\u3002
            - voxel_size: \u4f53\u7d20\u7f51\u683c\u7684\u4f53\u7d20\u5927\u5c0f\uff0c\u9ed8\u8ba4\u4e3a1\u3002
        \u793a\u4f8b:
            self.show_grains23d_np(grains23d_np, voxel_size=1, colormap_name="viridis", seed=0)
        """
        # \u8bbe\u7f6e NumPy \u968f\u673a\u6570\u751f\u6210\u5668\u7684\u79cd\u5b50\u503c\uff0c\u786e\u4fdd\u7ed3\u679c\u7684\u53ef\u91cd\u590d\u6027
        np.random.seed(seed)
        # \u83b7\u53d6\u6807\u8bb0\u7f16\u53f7\u53ca\u50cf\u7d20\u4e2a\u6570
        unique_values, occurrence_count = np.unique(grains23d_np, return_counts=True)
        # \u4ece matplotlib \u4e2d\u9009\u62e9\u4e00\u4e2a\u989c\u8272\u6620\u5c04\uff0c\u4f8b\u5982 'viridis'
        colormap = plt.get_cmap(colormap_name)
        # \u751f\u6210\u989c\u8272\uff1a\u4f7f\u7528\u989c\u8272\u6620\u5c04\u5c06\u968f\u673a\u6570\u6620\u5c04\u5230\u989c\u8272\uff0c\u5e76\u83b7\u53d6RGB\u989c\u8272\u503c
        colors = colormap(np.random.rand(len(unique_values)))[:, :3]
        # \u5b58\u50a8\u6bcf\u4e2a\u6807\u8bb0\u7f16\u53f7\u5bf9\u5e94\u7684\u50cf\u7d20\u4f4d\u7f6e\u548c\u989c\u8272
        colors_pixels23d_np = list()
        for i in range(len(unique_values)):  # \u904d\u5386\u6bcf\u4e2a\u6807\u8bb0\u7f16\u53f7
            colori_label = unique_values[i]  # \u5f53\u524d\u6807\u8bb0\u7f16\u53f7
            # \u83b7\u53d6\u67d0\u6807\u8bb0\u7f16\u53f7\u5bf9\u5e94\u7684\u50cf\u7d20\u4f4d\u7f6e\uff0c\u8865\u8db3\u989c\u8272\u5217
            colori_pixels23d_np = np.array(np.where(grains23d_np == colori_label)).T
            # \u68c0\u67e5\u5750\u6807\u7684\u7ef4\u5ea6\uff0c\u786e\u4fdd\u662f3D\u5750\u6807
            if colori_pixels23d_np.shape[1] == 3:
                # \u5982\u679c\u5df2\u7ecf\u662f3D\u5750\u6807\uff0c\u4ec5\u6dfb\u52a0\u989c\u8272\u6807\u7b7e\u5217
                colori_pixels23d_np = np.concatenate((colori_pixels23d_np, 
                                                      np.ones([colori_pixels23d_np.shape[0], 3]) * colors[i]), axis=1)
            elif colori_pixels23d_np.shape[1] == 2:
                # \u5982\u679c\u662f2D\u5750\u6807\uff0c\u6dfb\u52a0\u5e73\u9762Z=0\u5217\uff0c\u518d\u6dfb\u52a0\u989c\u8272\u6807\u7b7e\u5217
                colori_pixels23d_np = np.concatenate((colori_pixels23d_np, 
                                                      np.zeros([colori_pixels23d_np.shape[0], 1])), axis=1)
                colori_pixels23d_np = np.concatenate((colori_pixels23d_np, 
                                                      np.ones([colori_pixels23d_np.shape[0], 3]) * colors[i]), axis=1)
            else:
                # \u5982\u679c\u5750\u6807\u7ef4\u5ea6\u65e2\u4e0d\u662f2\u4e5f\u4e0d\u662f3\uff0c\u6253\u5370\u9519\u8bef\u4fe1\u606f
                print(f"Grains\u83b7\u5f97\u7684\u4f53\u7d20\u5750\u6807\u5bf9\u957f\u5ea6\u4e0d\u4e3a2\u62163")
            
            # \u5c06\u5f53\u524d\u6807\u8bb0\u7f16\u53f7\u5bf9\u5e94\u7684\u50cf\u7d20\u4f4d\u7f6e\u548c\u989c\u8272\u6dfb\u52a0\u5230\u5217\u8868\u4e2d
            colors_pixels23d_np.append(colori_pixels23d_np)
        
        # \u5c06\u6240\u6709\u6807\u8bb0\u7f16\u53f7\u5bf9\u5e94\u7684\u50cf\u7d20\u4f4d\u7f6e\u548c\u989c\u8272\u8fde\u63a5\u6210\u4e00\u4e2a\u6570\u7ec4
        colors_pixels23d_np = np.concatenate(colors_pixels23d_np, axis=0)
      
        # \u5c06\u5750\u6807\u8f6c\u6362\u4e3a\u6d6e\u70b9\u6570\u7c7b\u578b\uff0c\u5e76\u91cd\u65b0\u6392\u5217\u4e3aNx3\u7684\u683c\u5f0f
        colors_pixels23d_np = colors_pixels23d_np.astype(float)
        pixels23d_np = np.hstack([colors_pixels23d_np[:, 0].reshape(-1, 1), 
                                  colors_pixels23d_np[:, 1].reshape(-1, 1),
                                  colors_pixels23d_np[:, 2].reshape(-1, 1)])
        colors23d_np = np.hstack([colors_pixels23d_np[:, 3].reshape(-1, 1),
                                  colors_pixels23d_np[:, 4].reshape(-1, 1),
                                  colors_pixels23d_np[:, 5].reshape(-1, 1)])
        # \u521b\u5efa\u70b9\u4e91\u5bf9\u8c61
        pixels23d_pcdi = o3d.geometry.PointCloud()
        pixels23d_pcdi.points = o3d.utility.Vector3dVector(pixels23d_np)  # \u5c06NumPy\u6570\u7ec4\u8f6c\u6362\u4e3aOpen3D\u7684\u70b9\u4e91\u683c\u5f0f
        pixels23d_pcdi.colors = o3d.utility.Vector3dVector(colors23d_np)  # \u8bbe\u7f6e\u70b9\u4e91\u7684\u989c\u8272
        # \u5c06\u70b9\u4e91\u8f6c\u6362\u4e3a\u4f53\u7d20\u7f51\u683c\uff0c\u8bbe\u7f6e\u4f53\u7d20\u5927\u5c0f
        voxel23d_grid = o3d.geometry.VoxelGrid.create_from_point_cloud(pixels23d_pcdi, voxel_size=0.5)
        # \u53ef\u89c6\u5316\u4f53\u7d20\u7f51\u683c
        o3d.visualization.draw_geometries([voxel23d_grid])

#%%===\u4e3b\u51fd\u6570\u6d4b\u8bd5
if __name__ == "__main__":
    # self = DigitalRock()
    import digitalrock
    import importlib; importlib.reload(digitalrock)
    self = digitalrock.DigitalRock()
    """=================================\u57fa\u7840\u6d4b\u8bd5==============================="""
    # self.cal_imagei_features(image_path=r'examples/input.tif')  # \u8ba1\u7b97\u56fe\u50cf\u7684\u5171\u751f\u77e9\u9635
    """-----------------------------\u57fa\u672c\u6570\u5b57\u56fe\u50cf\u5904\u7406----------------------------"""
    # \u4ea4\u4e92\u5207\u5272\u5e76\u4fee\u6b63\u56fe\u50cf\u4e3a\u77e9\u5f62
    # current_imgi, clicked_points, cropped_imgi = self.interactive_image_cutter(image_path=r"")
    # ori_imgi, new_imgi = self.get_limited_rgbs_imagei(image_path=r'', 
    #                                                   fxy = [1,1], K=25, show=True)
    # \u4ea4\u4e92\u67e5\u770b\u56fe\u50cf\u67d0\u4e9b\u50cf\u7d20\u7684\u4f4d\u7f6e\u53ca\u5176\u503c\uff0c\u9ed121-\u767d255
    # pixel_values = self.interactive_image_viewer(image_path=r'', is_grayscale=True) 
    # \u83b7\u53d6\u56fe\u50cf\u989c\u8272\u5206\u5e03\u76f4\u65b9\u56fe
    # Rs, Gs, Bs, Grays = self.get_imagei_pixel_level(image_path=r"examples/input.tif", bins=20)
    # labels, stats, centroids, colored_img, imagei_pixels_XsYs_dict = self.get_binary_imagei_by_connectivity(imagei=r"",
    #                                                                                                         lower_limit=10, 
    #                                                                                                         bitwise=False, 
    #                                                                                                         show=True)
    # \u4ea4\u4e92\u7f16\u8f91\u56fe\u50cf\uff08\u67d0\u4e9b\u50cf\u7d20\u4f4d\u7f6e\u53ca\u5176\u50cf\u7d20\u503c\uff09
    # new_image = self.interactive_image_editor1(image_path=r'', default_brush_width=1)
    """----------------------------\u56fe\u50cf\u77ff\u7269/\u5b54\u9699\u91cf\u5316----------------------------"""
    # \u591a\u8272\u56fe\u50cf\u6309\u989c\u8272\u5206\u56fe---\u77ff\u7269\u5206\u79bb
    # unique_color_rgbs, unique_color_counts = self.get_unique_rgbs_for_imgi(image_path=r"")
    # \u6839\u636e\u771f\u5b9e\u503c\u548c\u8fb9\u754c\u83b7\u5f97\u591a\u8272\u56fe\u50cf\u7d20\u4f4d\u7f6e\u53ca\u50cf\u7d20\u503c
    # RGB_np = self.get_imgaei_colors_from_coords(real_box=[[-100.1656,-10.6993],[-82.6122,-10.6993],
    #                                             [-82.6122,-4.0295],[-100.1656,-4.0295]], 
    #                                             real_coords=None, cols_num=0,
    #                                             offset = [0, 0],
    #                                             image_path=r"examples/input.tif")
    # self.plot_all_rgbs_bar(color_rgbs=RGB_np, color_counts=[])
    # \u83b7\u5f97\u56fe\u50cf\u7684\u8fde\u901a\u6027\u4fe1\u606f
    # labels, stats, centroids, colored_img, imagei_pixels_XsYs_dict = self.get_connected_components_for_imagei(imagei=r"", )
    # labels_dict, stats_dict, centroids_dict, colored_img_dict, images_pixels_XsYs_dict = self.get_connected_components_for_images(dirPath=r"path/to/directory")
    # self.get_statistical_results_for_componenti(image_path=r"")
    """\u968f\u673a\u91cd\u5efa\uff1aQSGS(0-1\u77e9\u9635)\u3001\u5143\u80de\u81ea\u52a8\u673a(1-n\u77e9\u9635)\u3001\u6cf0\u68ee\u591a\u53d8\u5f62----\u77ff\u7269\u3001\u9897\u7c92\u3001\u5b54\u9699"""
    # np.random.seed(0)
    # points2d = np.random.rand(100, 2)
    # convex_hulli, convex_hulli_points2d = self.get_convex_hulli_for_points2d(points2d=points2d, 
    #                                                                          show=True)
    # edges, centers = self.get_concave_hulli_for_points2d(points2d=points2d, alpha=5, 
    #                                                      err=1e-4, show=[True, True])
    # qsgs2d_np = self.gen_qsgs_2d(box2d=[100,100], vs=0.4, cdd=0.007, d=[0.1,0.1,0.1,0.1,0.2,0.05,0.2,0.05], seed=1, show=True, voxel_size=1)
    # qsgs3d_np = self.gen_qsgs_3d(box3d=(50,50,50), p1=0.3, p2=0.7, cd=6, seed=1, show=True, voxel_size=1)
    # grains2d_np = self.grains_growth_2d(n=100, iterations=100, num_grains=10, threshold=3, seed=0)
    # grains3d_np = self.grains_growth_3d(n=20, iterations=100, num_grains=10, threshold=3, seed=0)
    # self.show_grains23d_np(grains23d_np=grains3d_np, voxel_size=5, colormap_name="tab20", seed=0)
    # self.get_skeleton_for_imagei(imagei=r"examples/input.tif", method="1")
    """==============================\u56fe\u50cf\u77ff\u7269/\u5b54\u9699\u91cf\u5316=========================="""
    # \u4ea4\u4e92\u5207\u5272\u5e76\u4fee\u6b63\u56fe\u50cf\u4e3a\u77e9\u5f62
    # current_imgi, clicked_points, cropped_imgi = self.interactive_image_cutter(image_path=r"")
    # \u591a\u8272\u56fe\u50cf\u6309\u989c\u8272\u5206\u56fe---\u77ff\u7269\u5206\u79bb
    # unique_color_rgbs, unique_color_counts = self.get_unique_rgbs_for_imgi(image_path=r"")
    # \u77ff\u7269\u9897\u7c92\u5206\u5e03\u5206\u6790
    # labels, stats, centroids, colored_img, imagei_pixels_XsYs_dict = self.get_connected_components_for_imagei(imagei=r"")
    # self.get_statistical_results_for_componenti(image_path=r"") # \u76f4\u63a5\u7ed8\u56fe
    # \u77ff\u7269\u9897\u7c92\u5f62\u6001\u5206\u6790
    # labels, stats, regioni_points = self.get_hulls_for_componenti(image_path=r"examples/input.tif", pixel_num=1707) # \u63d0\u53d6\u50cf\u7d20\u6570\u91cf\u4e3apixel_num\u7684\u50cf\u7d20\u70b9\u7fa4
    # convex_hulli, convex_hulli_points2d = self.get_convex_hulli_for_points2d(points2d=regioni_points, show=True) # \u8ba1\u7b97\u5f53\u524d\u50cf\u7d20\u70b9\u7fa4\u7684\u51f8\u5305\uff0c\u5e76\u663e\u793a\u7ed3\u679c
    # concave_hulli_outer_points2d, centers = self.get_concave_hulli_for_points2d(points2d=regioni_points, alpha=0.03, 
    #                                                                             err=1e-4, show=[True, False])  # \u8ba1\u7b97\u5f53\u524d\u50cf\u7d20\u70b9\u7fa4\u7684\u51f8\u5305\uff0c\u5e76\u663e\u793a\u7ed3\u679c
    """===============================\u56fe\u50cf\u88c2\u9699\u91cf\u5316==============================""" 
    """\u4fee\u6539\u51fd\u6570plot_topological_nodes\u7684\u9ed8\u8ba4\u65f6\u95f4\uff0c\u53ef\u663e\u793a"""
    imagei_cracks_infos_dict, imagei_topological_nodes_dict, nodes_num_list, topological_paras_dict, branchtypes_dict = self.get_cracks_infos_for_imagei(imagei=r"",
                                                                                                                                                         show_imagei_results=True, 
                                                                                                                                                         show_clusteri_results=True,
                                                                                                                                                         show_cracki_results=True)
    # cracks_statistical_results, cracks_vectors_results = self.get_cracks_vectors_statistical_dict(imagei_cracks_infos_dict, 
    #                                                                                               imagei_topological_nodes_dict,
    #                                                                                               min_len=2, show=True)















