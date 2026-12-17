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

import re
import json
import pickle
import shutil
import typing
import subprocess
import numpy as np
import pandas as pd
import xlwings as xw
import tkinter as tk # print(tk.TkVersion) = 8.6
from tkinter import filedialog, messagebox, scrolledtext # \u5fc5\u987b\u8fd9\u6837\u4f7f\u7528
"""\u8f7d\u5165\u81ea\u5b9a\u4e49\u6a21\u5757"""

#%%===\u6587\u4ef6\u5904\u7406\u7c7b---\u7236\u7c7b(\u53cd\u590d\u4f7f\u7528)
class FileHandler():
    def __init__(self):
        """\u6587\u4ef6/\u6587\u4ef6\u5939\u4fe1\u606f\u4fdd\u5b58\u548c\u8f7d\u5165\u7b49\uff1a
        """
        self.author = "CoalCrack-Insight"

    #%%===\u57fa\u7840\u754c\u9762
    def choiceFilePath(self, filePath=''):
        """\u901a\u8fc7\u5bf9\u8bdd\u6846\u63d0\u53d6\u6587\u4ef6\u8def\u5f84
        \u53c2\u6570:
            - filePath---\u4efb\u610f\u6587\u4ef6\u8def\u5f84
        \u8fd4\u56de:
            - filePath, dirPath---\u6587\u4ef6\u8def\u5f84\uff0c\u6587\u4ef6\u5939\u8def\u5f84
        \u793a\u4f8b:
            filePath, dirPath = self.choiceFilePath(filePath='')
        """
        if os.path.isfile(filePath): # \u4f8b\u5982\uff1a1.csv, path/to/data.csv
            pass
        else:
            print(f"\u6587\u4ef6\u8def\u5f84\u9519\u8bef\u6216\u4e0d\u5b58\u5728\uff0c\u8bf7\u9009\u62e9\u6587\u4ef6")
            root = tk.Tk()  # \u5b9e\u4f8b\u5316
            root.withdraw()  # \u9690\u85cf\u6839\u7a97\u53e3
            filePath = tk.filedialog.askopenfilename() # \u83b7\u53d6\u6587\u4ef6\u5939\u8def\u5f84

        dirPath = os.path.dirname(filePath)
        print('\u6587\u4ef6\u5730\u5740\u4e3a\uff1a', filePath)
        return filePath, dirPath

    def choiceDirPath(self, dirPath=''):
        """\u901a\u8fc7\u5bf9\u8bdd\u6846\u63d0\u53d6\u6587\u4ef6\u5939\u8def\u5f84
        \u53c2\u6570:
            - dirPath---\u4efb\u610f\u6587\u4ef6\u5939\u8def\u5f84
        \u8fd4\u56de:
            - dirPath---\u6587\u4ef6\u5939\u8def\u5f84
        \u793a\u4f8b:
            - dirPath = self.choiceDirPath(dirPath='')
        """
        if os.path.isdir(dirPath):
            pass
        else:
            print(f"\u6587\u4ef6\u5939\u8def\u5f84\u9519\u8bef\u6216\u4e0d\u5b58\u5728\uff0c\u8bf7\u9009\u62e9\u6587\u4ef6\u5939")
            root = tk.Tk() # \u5b9e\u4f8b\u5316
            root.withdraw() # \u9690\u85cf\u6839\u7a97\u53e3
            dirPath = tk.filedialog.askdirectory() # \u83b7\u53d6\u6587\u4ef6\u5939\u8def\u5f84

        print('\n\u6587\u4ef6\u5939\u5730\u5740\uff1a', dirPath)
        return dirPath

    #%%===\u57fa\u672c\u65b9\u6cd5
    def classHelp(self, cls_instance,
                  funcName=None,
                  showAll=False):
        """\u7528\u4e8e\u67e5\u770b\u81ea\u5b9a\u4e49\u7c7b\u7684\u5c5e\u6027\u3001\u51fd\u6570\u548c\u8bf4\u660e
        \u53c2\u6570:
            - cls_instance: \u7c7b\u5b9e\u4f8b
            - funcName: \u7279\u5b9a\u51fd\u6570
            - showAll: \u662f\u5426\u663e\u793a\u6240\u6709\u7ec6\u8282
        \u8fd4\u56de:
            \u6253\u5370\u7c7b\u7684\u5c5e\u6027\u548c\u65b9\u6cd5\u6216\u51fd\u6570\u8bf4\u660e
        \u793a\u4f8b:
            self.classHelp(cls_instance=self)
            self.classHelp(cls_instance=self,
                           funcName=self.some_method,
                           showAll=False)
        """
        import inspect
        import textwrap
        def get_method_origin(method):
            """\u83b7\u53d6\u65b9\u6cd5\u7684\u5b9a\u4e49\u6765\u6e90"""
            try:
                # \u5c1d\u8bd5\u83b7\u53d6\u65b9\u6cd5\u7684\u5b9a\u4e49\u6a21\u5757
                module = inspect.getmodule(method)
                return f"{module.__name__}"
            except:
                return "Unknown"

        # \u83b7\u53d6\u7c7b\u540d
        class_name = cls_instance.__class__.__name__
        if funcName is None:
            # \u83b7\u53d6\u7c7b\u7684\u6240\u6709\u5c5e\u6027
            all_attributes = vars(cls_instance)
            print(f'{class_name}\u7684\u6240\u6709\u5c5e\u6027/\u53d8\u91cf:')
            for attr, value in all_attributes.items():
                print(f"  {attr}: {value}")

            # \u83b7\u53d6\u6240\u6709\u65b9\u6cd5
            all_methods = dir(cls_instance)
            # \u533a\u5206\u4e0d\u540c\u7c7b\u578b\u7684\u65b9\u6cd5
            custom_methods = []
            inherited_methods = []
            builtin_methods = []
            for attr in all_methods:
                method = getattr(cls_instance, attr)
                # \u5224\u65ad\u662f\u5426\u4e3a\u53ef\u8c03\u7528\u5bf9\u8c61
                if callable(method):
                    # \u6392\u9664\u9b54\u672f\u65b9\u6cd5
                    if attr.startswith('__') and attr.endswith('__'):
                        builtin_methods.append(attr)
                    else:
                        # \u68c0\u67e5\u65b9\u6cd5\u7684\u5b9a\u4e49\u6765\u6e90
                        origin = get_method_origin(method)
                        # \u5224\u65ad\u662f\u81ea\u5b9a\u4e49\u65b9\u6cd5\u8fd8\u662f\u7ee7\u627f\u65b9\u6cd5
                        if origin == cls_instance.__class__.__module__:
                            custom_methods.append(attr)
                        else:
                            inherited_methods.append(attr)

            # \u6839\u636eshowAll\u53c2\u6570\u51b3\u5b9a\u663e\u793a\u8303\u56f4
            if showAll:
                print(f'\n{class_name}\u5185\u7f6e\u65b9\u6cd5:', builtin_methods)
                print(f'\n{class_name}\u7ee7\u627f\u65b9\u6cd5:', inherited_methods)
                print(f'\n{class_name}\u81ea\u5b9a\u4e49\u65b9\u6cd5:', custom_methods)
            else:
                print(f'\n{class_name}\u81ea\u5b9a\u4e49\u65b9\u6cd5:', custom_methods)
        else:
            # \u67e5\u770b\u7279\u5b9a\u51fd\u6570\u7684\u8be6\u7ec6\u4fe1\u606f
            if showAll is False:
                # \u663e\u793a\u51fd\u6570\u6587\u6863
                print(f"{funcName.__name__}\u65b9\u6cd5\u8bf4\u660e:")
                print(textwrap.dedent(inspect.getdoc(funcName) or "\u65e0\u6587\u6863\u8bf4\u660e"))
                # \u663e\u793a\u51fd\u6570\u7b7e\u540d
                print(f"\n{funcName.__name__}\u65b9\u6cd5\u7b7e\u540d/\u53c2\u6570:")
                print(inspect.signature(funcName))
                # \u663e\u793a\u65b9\u6cd5\u6765\u6e90
                # print(f"\n{funcName.__name__}\u65b9\u6cd5\u6765\u6e90: {get_method_origin(funcName)}")
            else:
                # \u663e\u793a\u51fd\u6570\u5b8c\u6574\u6e90\u4ee3\u7801
                print(f"{funcName.__name__}\u65b9\u6cd5\u5b8c\u6574\u6e90\u4ee3\u7801:")
                print(textwrap.dedent(inspect.getsource(funcName)))

    def modify_dirPath(self, dirPath=None):
        """\u8bbe\u7f6e\u4e3b\u8def\u5f84\u6587\u4ef6\u5939\uff0c\u5982\u679c\u6ca1\u6709\u5219\u91cd\u65b0\u521b\u5efa\u4e00\u4e2a
        \u53c2\u6570:
            - dirPath: \u6587\u672c\u5939\u8def\u5f84
        \u8fd4\u56de:
            - \u4e3b\u6587\u4ef6\u5939\u8def\u5f84\u88ab\u8c03\u6574
        \u793a\u4f8b:
            self.modify_dirPath(dirPath=os.path.join(os.path.expanduser("~"), "Desktop"))
        """
        if dirPath==None: # \u4e0d\u4fee\u6539\u4e3b\u8def\u5f84
            pass
        else: # \u4fee\u6539\u4e3b\u8def\u5f84
            folder = os.path.exists(dirPath) # \u662f\u5426\u5b58\u5728\u8be5\u6587\u4ef6\u5939\u8def\u5f84
            if not folder:
                os.makedirs(dirPath)

            os.chdir(dirPath)

    def copy_diri(self, src_folder, dst_folder):
        """\u5b89\u5168\u5730\u590d\u5236\u6587\u4ef6\u5939,\u81ea\u52a8\u5904\u7406\u5df2\u5b58\u5728\u7684\u76ee\u6807\u76ee\u5f55\u3002
        \u53c2\u6570:
            - src_folder (str): \u6e90\u6587\u4ef6\u5939\u7684\u8def\u5f84\u3002
            - dst_folder (str): \u76ee\u6807\u6587\u4ef6\u5939\u7684\u8def\u5f84\u3002
        \u8fd4\u56de:
            \u65e0
        \u793a\u4f8b\uff1a
            self.copy_diri(src_folder, dst_folder)
        """
        if os.path.exists(dst_folder):
            # \u9012\u5f52\u5220\u9664\u76ee\u6807\u6587\u4ef6\u5939
            shutil.rmtree(dst_folder, onerror=lambda f, p, e: os.chmod(p, 0o777))

        # \u590d\u5236\u6574\u4e2a\u76ee\u5f55\u7ed3\u6784
        shutil.copytree(src_folder, dst_folder, dirs_exist_ok=True)

    def find_files_paths_inDir_by_suffix(self, dir_path, suffix=".py"):
        """\u9012\u5f52\u904d\u5386\u7ed9\u5b9a\u76ee\u5f55\u53ca\u5176\u5b50\u76ee\u5f55,\u627e\u5230\u6240\u6709\u7684\u540e\u7f00\u6587\u4ef6\u3002
        \u53c2\u6570:
            - dir_path (str): \u8981\u641c\u7d22\u7684\u8d77\u59cb\u76ee\u5f55\u8def\u5f84\u3002
        \u8fd4\u56de:
            - list: \u6240\u6709 .py \u6587\u4ef6\u7684\u5b8c\u6574\u8def\u5f84\u5217\u8868\u3002
        \u793a\u4f8b\uff1a
           files_paths = self.find_files_paths_inDir_by_suffix(dir_path=dir_path)
        """
        files_paths = list()
        # \u904d\u5386\u7ed9\u5b9a\u76ee\u5f55\u4e0b\u7684\u6240\u6709\u6587\u4ef6\u548c\u5b50\u76ee\u5f55
        for root, dirs, files in os.walk(dir_path):
            # \u904d\u5386\u5f53\u524d\u76ee\u5f55\u4e0b\u7684\u6240\u6709\u6587\u4ef6
            for file in files:
                # \u68c0\u67e5\u6587\u4ef6\u662f\u5426\u4e3a .py \u6587\u4ef6
                if file.endswith(suffix):
                    # \u6784\u5efa\u6587\u4ef6\u7684\u5b8c\u6574\u8def\u5f84
                    filei_path = os.path.join(root, file)
                    # \u8f93\u51fa\u6587\u4ef6\u8def\u5f84
                    print(filei_path)
                    files_paths.append(filei_path)

        return files_paths

    def get_dirFileNames(self, dirPath,
                         suffix_list= ['csv', 'txt', 'xls']):
        """\u83b7\u5f97\u6587\u4ef6\u5939\u4e2d\u6240\u9700\u540e\u7f00\u6587\u4ef6\u7684\u6587\u4ef6\u540d\u79f0
        \u53c2\u6570:
            - dirPath: \u6587\u672c\u5939\u8def\u5f84
        \u8fd4\u56de:
            - needed_fileNames: \u6587\u4ef6\u5939\u4e0b\u9700\u8981\u7684\u6587\u4ef6\u540d
        \u793a\u4f8b:
            needed_fileNames = self.get_dirFileNames(dirPath,
                                                     suffix_list=['csv', 'txt', 'xls'])
            needed_fileNames = self.get_dirFileNames(dirPath,
                                                     suffix_list=['.csv', '.txt', '.xls'])
        """
        fileNames = os.listdir(dirPath)
        needed_fileNames = list()
        for fileNamei in fileNames:
            for suffixi in suffix_list:
                if os.path.isfile(os.path.join(dirPath,fileNamei)):
                    dir_filei_suffix = fileNamei.split('.')[1]
                    if dir_filei_suffix == suffixi or f".{dir_filei_suffix}" == suffixi:
                        needed_fileNames.append(fileNamei)

        needed_fileNames = self.get_sorted_fileNames_by_number(fileNames=needed_fileNames)
        # print('\n\u6587\u4ef6\u5939\u4e0b\u7684\u6240\u6709\u6587\u4ef6\u540d\uff1a', fileNames)
        # print('\n\u6587\u4ef6\u5939\u4e0b\u9700\u8981\u7684\u6587\u4ef6\u540d\uff1a', needed_fileNames)
        return needed_fileNames

    def get_sorted_fileNames_by_number(self, fileNames):
        """\u6839\u636e\u6587\u4ef6\u540d\u4e2d\u7684\u6570\u5b57\u5bf9\u6587\u4ef6\u8def\u5f84\u5217\u8868\u8fdb\u884c\u6392\u5e8f\u3002
        \u53c2\u6570:
            - fileNames (list): \u5305\u542b\u6587\u4ef6\u8def\u5f84\u7684\u5217\u8868\u3002
        \u8fd4\u56de:
            - list: \u6309\u6587\u4ef6\u540d\u4e2d\u6570\u5b57\u4ece\u5c0f\u5230\u5927\u6392\u5e8f\u540e\u7684\u6587\u4ef6\u8def\u5f84\u5217\u8868\u3002
        \u793a\u4f8b\uff1a
            self.get_sorted_fileNames_by_number(fileNames=['test1.py', 'test16.py',
                                                           'test2.py', '\u58f0\u6ce2-\u4e8c\u7ef4\u6ce2\u52a8\u65b9\u7a0b\u6a21\u62df.py',
                                                           '\u58f0\u6ce2-\u6c49\u5b81\u7a97\u8c03\u5236\u540e\u7684\u6b63\u5f26\u6ce2.py'])
            self.get_sorted_fileNames_by_number(fileNames=['path/to/script.py', 'path/to/script.py',
                                                           'path/to/script.py', 'path/to/script.py',
                                                           'path/to/script.py'])
        """
        def get_filepathi_number(filepathi):
            """\u4ece\u6587\u4ef6\u8def\u5f84\u4e2d\u63d0\u53d6\u6570\u5b57\uff0c\u7528\u4e8e\u6392\u5e8f\u3002
            \u53c2\u6570:
                - filepathi (str): \u6587\u4ef6\u8def\u5f84\u3002
            \u8fd4\u56de:
                int \u6216 float: \u63d0\u53d6\u7684\u6570\u5b57\uff0c\u5982\u679c\u6ca1\u6709\u6570\u5b57\u5219\u8fd4\u56de\u4e00\u4e2a\u5927\u6570\u3002
            """
            numbers = re.findall(r'\d+', filepathi)
            if numbers:
                # \u5c06\u6240\u6709\u5339\u914d\u7684\u6570\u5b57\u8fde\u63a5\u6210\u4e00\u4e2a\u6574\u6570
                return int(''.join(numbers))
            else:
                # \u5982\u679c\u6ca1\u6709\u6570\u5b57\uff0c\u8fd4\u56de\u4e00\u4e2a\u5927\u6570\uff0c\u786e\u4fdd\u8fd9\u4e9b\u6587\u4ef6\u6392\u5728\u6700\u540e
                return float('inf')

        # \u6839\u636e\u6587\u4ef6\u540d\u4e2d\u7684\u6570\u5b57\u5bf9\u6587\u4ef6\u8def\u5f84\u5217\u8868\u8fdb\u884c\u6392\u5e8f
        sorted_fileNames = sorted(fileNames, key=get_filepathi_number)
        return sorted_fileNames

    #%%===\u6587\u4ef6 <> \u53d8\u91cf\u8f6c\u6362
    def data2pkl(self, data,
                 pklPath = r"pydata.pkl"):
        """\u4fdd\u5b58python\u5bf9\u8c61\uff08int, float, str, bool, list, tuple, set, dict, fig\u7b49\uff09\u4e3a pickle \u6587\u4ef6
        \u53c2\u6570:
            - data: \u8f93\u5165python\u53d8\u91cf
            - pklPath: \u8f93\u51fapkl\u6587\u4ef6\u8def\u5f84
        \u8fd4\u56de:
            \u8f93\u51fa\u5b58\u6709fig\u6570\u636e\u7684pkl\u6587\u4ef6
        \u793a\u4f8b:
            self.data2pkl(data={1:1,2:'a'}, pklPath = r"pydata.pkl")
        """
        with open(pklPath, 'wb') as f:
            pickle.dump(data, f)

    def pkl2data(self, pklPath = r"pydata.pkl"):
        """\u8bfb\u5165python\u5bf9\u8c61\u7684pkl\u6587\u4ef6
        \u53c2\u6570:
            - pklPath: pkl\u6587\u4ef6\u8def\u5f84
        \u8fd4\u56de:
            - \u6253\u5f00python\u51fa\u56fe\u7a97\u53e3
        \u793a\u4f8b:
            self.pkl2data(pklPath = r"pydata.pkl")
        """
        with open(pklPath, 'rb') as f:
            data = pickle.load(f)

        return data

    def data2json(self, data,
                 jsonPath = r"pydata.json"):
        """\u4fdd\u5b58python\u5bf9\u8c61\uff08int, float, str, bool, list, tuple, set, dict, fig\u7b49\uff09\u4e3a pickle \u6587\u4ef6
        \u53c2\u6570:
            - data: \u8f93\u5165python\u53d8\u91cf
            - jsonPath: \u8f93\u51fapkl\u6587\u4ef6\u8def\u5f84
        \u8fd4\u56de:
            \u8f93\u51fa\u5b58\u6709fig\u6570\u636e\u7684json\u6587\u4ef6
        \u793a\u4f8b:
            self.data2json(data={1:1,2:'a'}, jsonPath = r"pydata.json")
        """
        # import pandas as pd
        # from joblib import load
        # data = pd.read_pickle(pklPath)
        # data = load(pklPath)
        # \u5c06\u5b57\u5178\u4fdd\u5b58\u4e3aJSON\u6587\u4ef6
        with open(jsonPath, 'w') as json_file:
            json.dump(data, json_file, indent=4)  # indent=4 \u7528\u4e8e\u683c\u5f0f\u5316\u8f93\u51fa\uff0c\u4f7fJSON\u6587\u4ef6\u66f4\u6613\u8bfb

        print(f"\u5b57\u5178\u5df2\u4fdd\u5b58\u5230 {jsonPath}")

    def json2data(self, jsonPath = r"pydata.json"):
        """\u8bfb\u5165python\u5bf9\u8c61\u7684pkl\u6587\u4ef6
        \u53c2\u6570:
            - jsonPath: json\u6587\u4ef6\u8def\u5f84
        \u8fd4\u56de:
            - \u6253\u5f00python\u51fa\u56fe\u7a97\u53e3
        \u793a\u4f8b:
            self.json2data(jsonPath = r"pydata.json")
        """
        # \u4eceJSON\u6587\u4ef6\u8bfb\u53d6\u5b57\u5178
        with open(jsonPath, 'r') as json_file:
            data = json.load(json_file)

        print("\u4eceJSON\u6587\u4ef6\u8bfb\u53d6\u7684\u5b57\u5178:")
        return data

    def dict2dictTxt(self, dataDict={'keyi':'valuei'},
                     txtPath=r"test.txt"):
        """\u4fdd\u5b58dict\u5b57\u5178\u53d8\u91cf\u5230txt\u6587\u672c
        \u53c2\u6570:
            - dataDict: dict\u5b57\u5178\u53d8\u91cf
            - txtPath:txt\u6587\u672c\u8def\u5f84
        \u8fd4\u56de:
            - \u65e0\uff08\u751f\u6210/\u8f93\u51fa\u6587\u672c\uff09
        \u793a\u4f8b:
            self.dict2dictTxt(dataDict={'keyi':'valuei'}, txtPath=r"test.txt")
        """
        # f = open(txtPath,'w')
        with open(txtPath, 'w') as f:
            f.write(str(dataDict))
        f.close()

    def dictTxt2dict(self, txtPath=r"test.txt"):
        """\u4ecetxt\u6587\u672c\u4e2d\u8bfb\u53d6\u6570\u636e\u83b7\u5f97dict\u5b57\u5178\u53d8\u91cf
        \u53c2\u6570:
            - txtPath: txt\u6587\u672c\u8def\u5f84
        \u8fd4\u56de:
            - \u65e0\uff08\u751f\u6210/\u8f93\u51fa\u6587\u672c\uff09
        \u793a\u4f8b:
            dataDict = self.dictTxt2dict(txtPath=r"test.txt")
        """
        if os.path.exists(txtPath): # txt\u6587\u672c\u6587\u4ef6\u5b58\u5728
            try:
                f = open(txtPath,'r')
                # with open(txtPath, 'r') as f:
                a = f.read()
                dataDict = eval(a)
                f.close()
                return dataDict
            except: # \u5f02\u5e38
                print('txt\u6587\u4ef6(%s)\u975e\u5b57\u5178\u683c\u5f0f' %os.path.basename(txtPath))
                return False
        else:
            print('txt\u6587\u4ef6(%s)\u4e0d\u5b58\u5728' %os.path.basename(txtPath))
            return False

    def txt2strLines(self, txtPath,
                     encoding='utf-8'):
        """\u52a0\u8f7dtxt\uff0c\u5f62\u6210\u4e00\u4e2a\u591a\u884c\u5b57\u7b26\u4e32
        \u53c2\u6570:
            - txtPath: txt\u6587\u672c\u8def\u5f84
        \u8fd4\u56de:
            - strLines: \u5bf9\u5e94\u4e8etxt\u7684\u591a\u884c\u5b57\u7b26\u4e32
        \u793a\u4f8b:
            strLines = self.txt2strLines(txtPath)
        """
        with open(txtPath, 'r', encoding=encoding, errors='ignore') as f:
            strLines = f.read()

        return strLines

    def strLines2txt(self, txtPath,
                     strLines,
                     encoding='utf-8'):
        """\u5c06\u4e00\u4e2a\u591a\u884c\u5b57\u7b26\u4e32\u8f93\u51fa\u5230\u6587\u672c\u6587\u4ef6
        \u53c2\u6570:
            - txtPath: txt\u6587\u672c\u8def\u5f84
        \u8fd4\u56de:
            \u8f93\u51fa1\u4e2a\u5bf9\u5e94\u4e8e1\u4e2a\u591a\u884c\u5b57\u7b26\u4e32\u7684\u6587\u672c\u6587\u4ef6(txt\u3001py\u3001inp\u7b49)
        \u793a\u4f8b:
            self.strLines2txt(txtPath, strLines, encoding='utf-8')
        """
        with open(txtPath, 'w', encoding=encoding) as f:
            f.writelines(strLines)

    def txt2strLines_encodingcheck(self, txtPath):
        """\u52a0\u8f7dtxt\uff0c\u5f62\u6210\u4e00\u4e2a\u591a\u884c\u5b57\u7b26\u4e32---\u81ea\u52a8\u68c0\u67e5\u5904\u7406\u5f02\u5e38\u7f16\u7801
        \u53c2\u6570:
            - txtPath: txt\u6587\u672c\u8def\u5f84
        \u8fd4\u56de:
            - strLines: \u5bf9\u5e94\u4e8etxt\u7684\u591a\u884c\u5b57\u7b26\u4e32
        \u793a\u4f8b:
            - strLines = self.txt2strLines_encodingcheck(txtPath)
        """
        import chardet
        with open(txtPath, 'rb') as f:
            rawdata = f.read()
            result = chardet.detect(rawdata)
            encoding = result['encoding']  # \u83b7\u53d6\u6587\u4ef6\u7f16\u7801\u65b9\u5f0f
            with open(txtPath, 'r', encoding=encoding) as f:
                strLines = f.read()

        return strLines

    def txt2strLinesList(self, txtPath, dellines=None):
        """\u52a0\u8f7dtxt\uff0c\u5f62\u6210\u4e00\u4e2a\u591a\u884c\u5b57\u7b26\u4e32\u7ec4\u6210\u7684\u5217\u8868
        \u53c2\u6570:
            - txtPath: txt\u6587\u672c\u8def\u5f84
            - dellines: \u9700\u8981\u5220\u9664\u7684\u62ac\u5934\u884c
        \u8fd4\u56de:
            strLinesList: \u5bf9\u5e94\u4e8etxt\u7684\u591a\u884c\u5b57\u7b26\u4e32\u7ec4\u6210\u7684\u5217\u8868
        \u793a\u4f8b:
            strLinesList = self.txt2strLinesList(txtPath,
                                                 dellines=2)
        """
        def is_all_numeric(values: typing.Iterable) -> bool:
            """\u5224\u65ad\u53ef\u8fed\u4ee3\u5bf9\u8c61\u4e2d\u7684\u6240\u6709\u5143\u7d20\u662f\u5426\u90fd\u53ef\u4ee5\u8f6c\u6362\u4e3a\u6570\u5b57
            \u53c2\u6570:
                - values (Iterable): \u5305\u542b\u5b57\u7b26\u4e32\u6216\u6df7\u5408\u7c7b\u578b\u7684\u53ef\u8fed\u4ee3\u5bf9\u8c61
            \u8fd4\u56de:
                - bool: \u5168\u90e8\u53ef\u8f6c\u6362\u8fd4\u56de True\uff0c\u5426\u5219\u8fd4\u56de False
            \u793a\u4f8b:
                print(is_all_numeric(["123", "-45.6", "7e-3"]))  # True
                print(is_all_numeric(["12", "3.14", "abc"]))     # False
                print(is_all_numeric([]))                        # True (\u7a7a\u5217\u8868\u89c6\u4e3a\u5168\u90e8\u901a\u8fc7)
            """
            def is_convertible(value) -> bool:
                """\u5224\u65ad\u5355\u4e2a\u503c\u662f\u5426\u53ef\u8f6c\u6362\u4e3a\u6570\u5b57 (\u652f\u6301\u7c7b\u578b\u6269\u5c55)"""
                # \u5904\u7406\u975e\u5b57\u7b26\u4e32\u7c7b\u578b
                if not isinstance(value, str):
                    try:
                        float(value)
                        return True
                    except (TypeError, ValueError):
                        return False

                # \u6b63\u5219\u5339\u914d\u589e\u5f3a (\u8986\u76d6\u66f4\u591a\u6570\u5b57\u683c\u5f0f)
                import re
                pattern = r'^[-+]?'                   # \u6b63\u8d1f\u53f7
                pattern += r'('                       # \u5206\u652f\u5f00\u59cb
                pattern += r'(\d+\.?\d*)'             # \u6574\u6570/\u5c0f\u6570 (\u5982 123, 123.45)
                pattern += r'|(\.\d+)'                # \u7eaf\u5c0f\u6570 (\u5982 .45)
                pattern += r'|(\d+\.?\d*[eE][-+]?\d+)'# \u79d1\u5b66\u8ba1\u6570\u6cd5 (\u5982 1e3, 2.5E-4)
                pattern += r')$'                     # \u5206\u652f\u7ed3\u675f\u53ca\u7ed3\u5c3e
                return re.fullmatch(pattern, value.strip()) is not None

            return all(is_convertible(v) for v in values)

        import chardet
        with open(txtPath, 'rb') as f:
            raw_data = f.read(10000)  # \u8bfb\u53d6\u4e00\u90e8\u5206\u6570\u636e\u7528\u4e8e\u68c0\u6d4b\u7f16\u7801
            result = chardet.detect(raw_data)
            encoding = result['encoding']  # \u8fd9\u662f\u68c0\u6d4b\u5230\u7684\u7f16\u7801\u683c\u5f0f

        # \u4f7f\u7528\u68c0\u6d4b\u5230\u7684\u7f16\u7801\u6765\u8bfb\u53d6\u6587\u4ef6
        with open(txtPath, 'r', encoding=encoding, errors='ignore') as txt_file: # encoding='utf-8'
            strLinesList = txt_file.readlines()

        if dellines==None:
            # \u4e0d\u8bbe\u7f6e\u5220\u9664\u884c\u6570\u65f6\uff0c\u81ea\u52a8\u83b7\u53d6\u5e26\u5217\u540d\u79f0\u548c\u6570\u636e\u7684\u5b57\u7b26\u5217\u8868
            for indexi in range(len(strLinesList)):
                stri = strLinesList[indexi]
                listi = list(filter(None, re.split(r'[,\t ]+', stri))) # \u53ef\u5904\u7406\u9017\u53f7\u5206\u5272\u548c\u7a7a\u683c\u5206\u5272
                # print(listi)
                if is_all_numeric(listi): # \u7b2c\u4e00\u4e2a\u548c\u7b2c\u4e8c\u4e2a\u5b57\u7b26\u90fd\u53ef\u4ee5\u8f6c\u6362\u4e3a\u6d6e\u70b9\u7684\u884c\u68c0\u7d22
                    break

            strLinesList = strLinesList[indexi-1:]
        else:
            # \u8bbe\u7f6e\u5220\u9664\u884c\u6570\u65f6\uff0c\u624b\u52a8\u83b7\u53d6\u5e26\u5217\u540d\u79f0\u548c\u6570\u636e\u7684\u5b57\u7b26\u5217\u8868
            strLinesList = strLinesList[dellines:]

        return strLinesList

    def strLinesList2dataNp(self, strLinesList,
                            indexsijRange=[0,0,0,0]):
        """\u6570\u636e\u5b57\u7b26\u4e32\u5217\u8868\u8f6c\u6362\u6210numpy\u6570\u7ec4
        \u53c2\u6570:
            - dellines: \u9700\u8981\u5220\u9664\u7684\u62ac\u5934\u884c
        \u8fd4\u56de:
            - dataNp: \u5b58\u50a8\u6d6e\u70b9\u6570\u636e\u7684numpy\u6570\u7ec4
        \u793a\u4f8b:
            dataNp = self.strLinesList2dataNp(self, strLinesList, indexsijRange=[0,0,0,0])
        """
        def most_frequent_number(nums):
            """\u83b7\u53d6\u5217\u8868\u4e2d\u51fa\u73b0\u6b21\u6570\u6700\u591a\u7684\u6570\u5b57\u3002
            \u53c2\u6570:
                - nums (list): \u4e00\u4e2a\u5305\u542b\u6570\u5b57\u7684\u5217\u8868\u3002
            \u8fd4\u56de:
                - int: \u51fa\u73b0\u6b21\u6570\u6700\u591a\u7684\u6570\u5b57\u3002\u5982\u679c\u5217\u8868\u4e3a\u7a7a\uff0c\u5219\u8fd4\u56de None\u3002
            \u629b\u51fa:
                - ValueError: \u5982\u679c\u63d0\u4f9b\u7684\u5217\u8868\u4e0d\u662f\u6570\u5b57\u7684\u5217\u8868\u3002
            \u793a\u4f8b:
                result = most_frequent_number([1, 2, 3, 2, 1, 1, 4, 3, 1])
                print(result)  # \u8f93\u51fa: 1
                result = most_frequent_number([5, 5, 6, 6, 6, 5, 6])
                print(result)  # \u8f93\u51fa: 6
            """
            if not all(isinstance(x, (int, float)) for x in nums):
                raise ValueError("The list must contain only numbers.")

            if not nums:
                return None

            from collections import Counter
            count = Counter(nums)
            most_common_number, _ = count.most_common(1)[0]
            return most_common_number

        dataList = list()
        for stri in strLinesList:
            # print(stri)
            try: # \u5b57\u7b26\u4e32\u5206\u5f00\u5b58\u5728\u591a\u79cd\u7c7b\u578b\uff0c\u76ee\u524d\u5df2\u77e5\u5e38\u7528\u7684\u5305\u62ec\uff1a"\t", ","
                # listi = re.split(r'[,\t]+', stri)
                listi = list(filter(None, re.split(r'[,\t\n ]+', stri))) # \u53ef\u5904\u7406\u9017\u53f7\u5206\u5272\u548c\u7a7a\u683c\u5206\u5272
                # listi = list(filter(None, [item for item in re.split(r'[,\s]+', a) if item])) # \u53ef\u5904\u7406\u9017\u53f7\u5206\u5272\u548c\u7a7a\u683c\u5206\u5272\uff0c\u5e76\u53bb\u9664\u7a7a\u5b57\u7b26
                # print(listi)
            except:
                print('\u672a\u5305\u542b\u7684\u5b57\u7b26\u4e32\u5288\u88c2\u7c7b\u578b\uff0c\u8bf7\u68c0\u67e5\u51fd\u6570strLinesList2dataNp')
                break

            dataList.append(listi)

        # \u7edf\u4e00\u6570\u636e\u957f\u5ea6---\u7b5b\u9009\u6570\u636e
        lengths_list = [len(sublist) for sublist in dataList]
        most_frequent_length = most_frequent_number(lengths_list) # \u4f7f\u7528\u5217\u8868\u7684\u5faa\u73af\u548c\u6761\u4ef6\u8bed\u53e5\u627e\u51fa\u6700\u957f\u7684\u5b50\u5217\u8868\u7684\u957f\u5ea6
        dataList = [sublist[:most_frequent_length] for sublist in dataList if len(sublist) == most_frequent_length] # \u521b\u5efa\u4e00\u4e2a\u65b0\u7684\u5217\u8868\uff0c\u53ea\u5305\u542b\u4e0e\u6700\u957f\u5b50\u5217\u8868\u957f\u5ea6\u4e00\u81f4\u7684\u5b50\u5217\u8868
        dataNp = np.array(dataList)
        if indexsijRange[1]==0: # \u624b\u52a8\u9009\u62e9\u884c/\u5217\u68c0\u7d22\u7684\u6700\u5927\u503c
            indexi_end = dataNp.shape[0]
        else:
            indexi_end = indexsijRange[1]+1

        if indexsijRange[3]==0:
            indexj_end = dataNp.shape[1]
        else:
            indexj_end = indexsijRange[3]

        dataNp = dataNp[indexsijRange[0]:indexi_end, indexsijRange[2]:indexj_end] # \u624b\u52a8\u8f93\u51fa\u7684\u6570\u7ec4\u533a\u95f4
        dataNp = np.delete(dataNp, np.where(dataNp[:,1]==np.str_(''))[0], axis=0) # \u81ea\u52a8\u5220\u9664\u7a7a\u884c\uff0c\u6309\u4e8c\u5217\u6765\u770b\uff0c\u7b2c\u4e00\u5217\u7b2c\u4e00\u884c\u53ef\u80fd\u4e3a\u7a7a
        try: # \u5982\u679c\u53ef\u4ee5\u5219\u5168\u90e8\u8f6c\u6362\u4e3a\u6d6e\u70b9
            dataNp = dataNp.astype(float)
        except:
            pass
        return dataNp

    """\u7ec4\u5408\u65b9\u6cd5"""
    def get_txtiDatai_df(self, txtiPath='',
                         dellines=None,
                         has_row_names=False): # \u7edd\u5bf9\u8def\u5f84 # \u662f\u5426\u6dfb\u52a0\u4e00\u5217\u4f5c\u4e3apd\u7684\u884c\u540d
        """\u4ece\u4e00\u4e2a\u6587\u672c\u83b7\u5f97XYs\u7c7b\u578b\u7684df\u6570\u636e
        \u53c2\u6570:
            - dirPath: \u6587\u672c\u5939\u8def\u5f84;
            - dellines: \u5220\u9664\u8bfb\u5165\u6587\u672c\u591a\u5c11\u884c\u62ac\u5934\uff1f
            - has_row_names: \u662f\u5426\u5305\u542b\u5217\u540d\u79f0
        \u8fd4\u56de:
            txtiXYs_df_dict: \u6587\u672ci\u4e2dX\u548c\u591a\u5217Y\u6570\u636e
        \u793a\u4f8b:
            dirPath, txtiName, txtiXYs_df_dict, txtiXYs_df = self.get_txtiDatai_df(txtiPath='',
                                                                                   dellines=1,
                                                                                   has_row_names=False)
        """
        # global strLinesList, txtiXYs_np0 # \u8c03\u8bd5\u65f6\u4f7f\u7528
        txtiPath, dirPath = self.choiceFilePath(txtiPath)
        self.modify_dirPath(dirPath=dirPath)
        strLinesList = self.txt2strLinesList(txtiPath, dellines) # \u5220\u9664\u8bfb\u5165\u6587\u672c\u591a\u5c11\u884c\u62ac\u5934\uff1f---dellines
        txtiXYs_np0 = self.strLinesList2dataNp(strLinesList,
                                               indexsijRange=[0,0,0,0]) # \u9ed8\u8ba4\u5168\u5c40 # \u9700\u8981\u884c/\u5217\u68c0\u7d22\u7684\u6700\u5c0f/\u6700\u5927\u503c\uff1f
        if has_row_names: # \u6709\u4e9b\u6570\u636e\u53ef\u80fd\u6ca1\u6709\u5217\u540d\u79f0
            pass
        else:
            addlie = np.arange(txtiXYs_np0.shape[0]).reshape(-1,1)
            txtiXYs_np0 = np.concatenate((addlie, txtiXYs_np0), axis=1)

        col_names = txtiXYs_np0[0,1:] # \u5c06np\u6570\u7ec4\u7b2c\u4e00\u884c\u8bbe\u7f6e\u4e3apd\u6570\u636e\u7684\u5217\u540d\u79f0
        row_names = txtiXYs_np0[1:,0] # \u5c06np\u6570\u7ec4\u7b2c\u4e00\u5217\u8bbe\u7f6e\u4e3apd\u6570\u636e\u7684\u884c\u540d\u79f0
        data_matrix = txtiXYs_np0[1:,1:] # \u53bb\u6389np\u6570\u7ec4\u7b2c\u4e00\u884c\uff08\u5373\u5217\u540d\u79f0\uff09\u548c\u7b2c\u4e00\u5217\uff08\u5373\u884c\u540d\u79f0\uff09\u90e8\u5206
        # try:
        #     txtiXYs_df = pd.DataFrame(data_matrix, columns=col_names, index=row_names).astype(float)  # \u5c06np\u6570\u7ec4\u7b2c\u4e00\u5217\u8bbe\u7f6e\u4e3apd\u6570\u636e\u7684\u884c\u540d\u79f0
        # except:
        #     print(f"")
        # \u8f6c\u6362\u4e3aDataFrame\uff08\u5e26\u7c7b\u578b\u6821\u9a8c\uff09
        try:
            txtiXYs_df = pd.DataFrame(data_matrix,
                                      columns=col_names,
                                      index=row_names).astype(float)
            """==================\u5904\u7406\u4e09\u8f74\u538b\u7f29\u5b9e\u9a8c\u7684DAT\u6587\u672c\u65f6\u4f7f\u7528================="""
            # txtiXYs_df = pd.DataFrame(data_matrix[1:,:6],
            #                           columns=col_names[:6],
            #                           index=row_names[1:]).astype(float)
        except ValueError as e:
            # \u5b9a\u4f4d\u975e\u6cd5\u5b57\u7b26
            error_idx = np.where(~np.vectorize(lambda x: x.replace('.','',1).isdigit())(data_matrix))
            error_msg = "\n".join([f"\u7b2c{row+1}\u884c \u7b2c{col+1}\u5217: \u975e\u6cd5\u503c '{data_matrix[row,col]}'"
                                   for row, col in zip(*error_idx)])
            raise ValueError(f"\u6570\u636e\u5305\u542b\u975e\u6570\u5b57\u5b57\u7b26:\n{error_msg}") from e

        txtiName = os.path.basename(txtiPath)
        txtiXYs_df_dict = dict()
        txtiXYs_df_dict[txtiName] = txtiXYs_df
        return dirPath, txtiName, txtiXYs_df_dict, txtiXYs_df

    def get_txtsDatas_df(self, dirPath='',
                         dellines=0, has_row_names=False):
        """\u4ece\u4e00\u4e2a\u6587\u672c\u83b7\u5f97XYs\u7c7b\u578b\u7684df\u6570\u636e
        \u53c2\u6570:
            - dirPath: \u6587\u672c\u5939\u8def\u5f84;
            - dellines: \u5220\u9664\u8bfb\u5165\u6587\u672c\u591a\u5c11\u884c\u62ac\u5934\uff1f;
            - has_row_names: \u662f\u5426\u5305\u542b\u5217\u540d\u79f0
        \u8fd4\u56de:
            - txtsXYs_df_dict: \u591a\u4e2a\u6587\u672c\u4e2dX\u548c\u591a\u5217Y\u6570\u636e
        \u793a\u4f8b:
            dirPath, txtsNames, txtsXYs_df_dict = self.get_txtsDatas_df(dirPath='',
                                                                        dellines=None,
                                                                        has_row_names=False)
        """
        dirPath = self.choiceDirPath(dirPath)
        txtsNames = self.get_dirFileNames(dirPath, ['csv', 'txt', 'DAT']) # \u8bfb\u5165\u54ea\u79cdtxt\u6570\u636e\u6587\u4ef6
        self.modify_dirPath(dirPath=dirPath)
        txtsXYs_df_dict = dict()
        for needed_fileNamei in txtsNames[:]:
            dirPath, txtiName, txtiXYs_df_dict, txtiXYs_df = self.get_txtiDatai_df(txtiPath=os.path.join(dirPath, needed_fileNamei),
                                                                                   dellines=dellines,
                                                                                   has_row_names=has_row_names)
            first_key = next(iter(txtiXYs_df_dict))  # \u8fd9\u5c06\u8fd4\u56de\u7b2c\u4e00\u4e2a\u952e
            first_value = txtiXYs_df_dict[first_key]  # \u901a\u8fc7\u7b2c\u4e00\u4e2a\u952e\u83b7\u53d6\u5bf9\u5e94\u7684\u503c
            txtsXYs_df_dict[needed_fileNamei] = first_value

        return dirPath, txtsNames, txtsXYs_df_dict

    def exceli2data_dict_by_pandas(self, exceli_path):
        """\u8bfb\u53d6\u5305\u542b\u591a\u4e2a sheet \u7684 Excel \u6587\u4ef6\uff0c\u5e76\u5c06\u6bcf\u4e2a sheet \u5b58\u50a8\u5728\u5b57\u5178\u4e2d\u3002
        \u53c2\u6570:
            - exceli_path: Excel \u6587\u4ef6\u7684\u8def\u5f84\u3002
        \u8fd4\u56de:
            - exceli_data_dict: \u4e00\u4e2a\u5b57\u5178\uff0c\u952e\u4e3a sheet \u540d\u79f0\uff0c\u503c\u4e3a\u5bf9\u5e94\u7684 DataFrame\u3002
        \u793a\u4f8b\uff1a
            exceli_data_dict = self.exceli2data_dict_by_pandas(exceli_path)
        """
        exceli_path, dirPath = self.choiceFilePath(exceli_path)
        self.modify_dirPath(dirPath=dirPath)
        exceli_data_dict = {}
        # \u4f7f\u7528 ExcelFile \u5bf9\u8c61\u8bfb\u53d6 Excel \u6587\u4ef6
        excel_file = pd.ExcelFile(exceli_path)
        # \u904d\u5386\u6240\u6709 sheet \u540d\u79f0
        for sheet_name in excel_file.sheet_names:
            # \u8bfb\u53d6\u6bcf\u4e2a sheet \u5e76\u5b58\u50a8\u5728\u5b57\u5178\u4e2d
            exceli_data_dict[sheet_name] = excel_file.parse(sheet_name)

        return exceli_data_dict

    def exceli2data_dict(self, exceli_path: str, visible=False) -> typing.Dict[str, pd.DataFrame]:
        """\u63d0\u53d6 Excel \u6587\u4ef6\u4e2d\u6240\u6709\u5de5\u4f5c\u8868\u7684\u540d\u79f0\u548c\u6570\u636e
        \u53c2\u6570:
            exceli_path (str): Excel \u6587\u4ef6\u8def\u5f84
        \u8fd4\u56de:
            Dict[str, pd.DataFrame]: \u5b57\u5178\u683c\u5f0f\u6570\u636e\uff0c\u952e\u4e3a\u5de5\u4f5c\u8868\u540d\u79f0\uff0c\u503c\u4e3a\u5bf9\u5e94\u6570\u636e\u7684 DataFrame
        \u793a\u4f8b:
            exceli_data_dict = self.exceli2data_dict(exceli_path="data.xlsx", visible=False)
        """
        exceli_path, dirPath = self.choiceFilePath(exceli_path)
        self.modify_dirPath(dirPath=dirPath)
        # \u521d\u59cb\u5316 Excel \u5e94\u7528\uff08\u786e\u4fdd\u5173\u95ed\u540e\u53f0\u8fdb\u7a0b\uff09
        app = xw.App(visible=visible, add_book=False)  # \u5173\u952e\u4fee\u6539\uff1a\u4f7f\u7528\u4f20\u5165\u7684visible\u53c2\u6570 # \u4e0d\u663e\u793a Excel \u754c\u9762
        exceli_data_dict = {}
        try:
            # \u6253\u5f00\u5de5\u4f5c\u7c3f
            wb = app.books.open(exceli_path)
            # \u904d\u5386\u6240\u6709\u5de5\u4f5c\u8868
            for sheeti in wb.sheets:
                # \u5c06\u6574\u4e2a\u5de5\u4f5c\u8868\u6570\u636e\u8bfb\u53d6\u4e3a xlwings Range \u5bf9\u8c61
                sheet_range = sheeti.used_range
                # \u8f6c\u6362\u4e3a numpy \u6570\u7ec4\uff08\u8df3\u8fc7\u7a7a\u884c\u548c\u7a7a\u5217\uff09
                np_data = sheet_range.value
                # \u8f6c\u6362\u4e3a DataFrame\uff08\u81ea\u52a8\u5904\u7406\u6807\u9898\u884c\uff09
                if np_data:
                    df = pd.DataFrame(np_data[1:], columns=np_data[0])
                    exceli_data_dict[sheeti.name] = df
                else:
                    exceli_data_dict[sheeti.name] = pd.DataFrame()  # \u7a7a\u5de5\u4f5c\u8868\u5904\u7406

                print(f"\nexcel\u540d\u79f0: {wb.name} -> sheet\u540d\u79f0\uff1a{sheeti.name}")
                print(f"\u6570\u636e\u7ef4\u5ea6: {exceli_data_dict[sheeti.name].shape}")
                print(f"\u524d5\u884c\u6570\u636e: {exceli_data_dict[sheeti.name].head().to_markdown(index=False)}")
                print("" + "="*50)
        except Exception as e:
            print(f"\u9519\u8bef: {str(e)}")
        finally:
            if visible:
                pass
            else:
                # \u5173\u95ed\u5de5\u4f5c\u7c3f\u548c\u5e94\u7528
                wb.close()
                app.quit()

        # sheeti.pictures.add(fig, name='MyPlot', update=True) # \u4e0d\u53ef\u7f16\u8f91\u7684\u77e2\u91cf\u56fe\uff0c\u6ca1\u5565\u7528
        return exceli_data_dict

    #%%===\u72ec\u7279\u529f\u80fd\u65b9\u6cd5
    def run_scripti_for_abaqus(self, pyPath=r'path/to/script.py',
                               ifprint=False, pkl_name='abaVars.pkl'):
        """\u6267\u884cPython\u811a\u672c\u5e76\u6355\u83b7\u65b0\u589e\u7684\u53d8\u91cf\u3002
        \u53c2\u6570:
            - pyPath (str): \u8981\u6267\u884c\u7684Python\u811a\u672c\u8def\u5f84\u3002\u9ed8\u8ba4\u4e3a\u9884\u8bbe\u8def\u5f84\u3002
            - ifprint (bool): \u662f\u5426\u6253\u5370\u65b0\u589e\u7684\u53d8\u91cf\u5b57\u5178\u3002
        \u8fd4\u56de:
            - dict: \u5305\u542b\u65b0\u589e\u53d8\u91cf\u7684\u5b57\u5178\uff0c\u952e\u4e3a\u53d8\u91cf\u540d\uff0c\u503c\u4e3a\u53d8\u91cf\u503c\u3002
        \u629b\u51fa:
            - FileNotFoundError: \u5982\u679c\u6307\u5b9a\u7684\u811a\u672c\u6587\u4ef6\u4e0d\u5b58\u5728\u3002
            - SyntaxError: \u5982\u679c\u811a\u672c\u5b58\u5728\u8bed\u6cd5\u9519\u8bef\u3002
            - Exception: \u811a\u672c\u6267\u884c\u8fc7\u7a0b\u4e2d\u7684\u5176\u4ed6\u5f02\u5e38\u3002
        \u793a\u4f8b:
            self.run_scripti_for_abaqus(pyPath=r'path/to/script.py',
                                        ifprint=False, pkl_name='abaVars.pkl')
        """
        from copy import deepcopy
        # \u53ef\u63a5\u53d7\u7684\u53d8\u91cf\u7c7b\u578b
        ACCEPTED_VARIABLE_TYPES = [float, int, str,
                                   list, tuple, set,
                                   np.ndarray, dict]
        try:
            # \u83b7\u53d6\u811a\u672c\u8fd0\u884c\u524d\u7684\u539f\u59cb\u53d8\u91cf\uff08\u5305\u62ec\u5168\u5c40\u53d8\u91cf\u548c\u5c40\u90e8\u53d8\u91cf\uff09
            previous_vars = set(globals().keys()) | set(locals().keys())
            # \u8bfb\u53d6\u811a\u672c\u5185\u5bb9
            try:
                pyFileStr = self.txt2strLines_encodingcheck(pyPath)
                # print(pyFileStr)
            except FileNotFoundError:
                print(f"\u9519\u8bef\uff1a\u672a\u627e\u5230\u811a\u672c\u6587\u4ef6 {pyPath}")
                return {}

            # \u6267\u884c\u811a\u672c
            try:
                # exec(pyFileStr, locals()) # \u7b2c\u4e00\u6b21\u8f7d\u5165\u811a\u672c\u65f6\u5373\u65e0\u6cd5\u8f93\u51fa
                # exec(pyFileStr, globals()) # \u7b2c\u4e8c\u6b21\u8f7d\u5165\u540c\u4e00\u811a\u672c\u65f6\u65e0\u6cd5\u8f93\u51fa
                exec(pyFileStr) # \u591a\u6b21\u8f7d\u5165\u53ef\u4ee5\u8f93\u51fa!!!
            except Exception as e:
                print(f"\u811a\u672c\u6267\u884c\u9519\u8bef\uff1a{e}")
                return {}

            # \u83b7\u53d6\u65b0\u589e\u53d8\u91cf
            current_vars = set(globals().keys()) | set(locals().keys())
            excluded_vars = {'pyFileStr', 'current_vars', 'previous_vars',
                             'ACCEPTED_VARIABLE_TYPES', 'e', 'pyPath'}
            new_vars = current_vars - previous_vars - excluded_vars
            # \u8fc7\u6ee4\u5e76\u5b58\u50a8\u65b0\u53d8\u91cf
            variables_dict = dict()
            for new_vari in new_vars:
                if type(eval(new_vari)) in ACCEPTED_VARIABLE_TYPES:
                    # print(type(eval(new_vari)))
                    # print(new_vari, eval(new_vari))
                    variables_dict[new_vari]=eval(new_vari)

            if ifprint:
                # \u6253\u5370\u5e76\u4fdd\u5b58\u53d8\u91cf
                print('\u5185\u6838\u811a\u672c\u65b0\u589e\u53d8\u91cf\u5b57\u5178:', variables_dict)

            # \u4fdd\u5b58\u811a\u672c\u6587\u4ef6\u526f\u672c
            try:
                self.strLines2txt(pyPath, pyFileStr, encoding='utf-8')
            except Exception as save_error:
                print(f"\u4fdd\u5b58\u811a\u672c\u6587\u4ef6\u5931\u8d25\uff1a{save_error}")

            # \u4fdd\u5b58\u53d8\u91cf\u5230pkl\u6587\u4ef6
            pklPath = os.path.join(os.path.split(pyPath)[0], pkl_name)
            try:
                self.data2pkl(variables_dict, pklPath)
                print('\u4fdd\u5b58\u811a\u672c\u8fd0\u884c\u53d8\u91cf\u5230pkl\u6587\u4ef6:', pklPath)
            except Exception as pkl_error:
                print(f"\u4fdd\u5b58pkl\u6587\u4ef6\u5931\u8d25\uff1a{pkl_error}")

            return variables_dict

        except Exception as main_error:
            print(f"\u6267\u884c\u8fc7\u7a0b\u53d1\u751f\u672a\u77e5\u9519\u8bef\uff1a{main_error}")
            return {}

    def py2pyd(self, pyfilei_path='hello_world1.py',
               removeothers=True, removepy=False):
        """\u5c06\u4e00\u4e2apy\u6587\u4ef6\u8f6c\u5316\u4e3apyd\u6587\u4ef6
        \u53c2\u6570:
            - removeothers: \u662f\u5426\u5220\u9664\u751f\u6210\u8fc7\u7a0b\u4e2d\u7684\u4e2d\u95f4\u6587\u4ef6\u548c\u6587\u4ef6\u5939\uff0c\u9ed8\u8ba4\u4e3aTrue
            - removepy: \u662f\u5426\u5220\u9664\u539f\u59cb\u7684py\u6587\u4ef6\uff0c\u9ed8\u8ba4\u4e3aFalse
        \u793a\u4f8b\uff1a
            self.py2pyd(pyfilei_path='hello_world1.py',
                        removeothers=True, removepy=False):
        """
        # \u83b7\u53d6\u6587\u4ef6\u6240\u5728\u76ee\u5f55
        folder_path = os.path.dirname(pyfilei_path)  # 'path/to/tools'
        # \u83b7\u53d6\u6587\u4ef6\u540d
        file_path = os.path.split(pyfilei_path)[1]
        # \u5207\u6362\u5230\u6587\u4ef6\u6240\u5728\u76ee\u5f55
        os.chdir(folder_path)
        # \u521b\u5efasetup.py\u6587\u4ef6
        with open('setup.py', 'w') as f:
            # \u5199\u5165setup.py\u7684\u5185\u5bb9\uff0c\u4f7f\u7528Cython\u5c06py\u6587\u4ef6\u8f6c\u6362\u4e3apyd\u6587\u4ef6
            f.write('from setuptools import setup\n')
            f.write('from Cython.Build import cythonize\n')
            f.write('setup(\n')
            f.write("name='test',\n")
            f.write("ext_modules=cythonize('%s')\n" % file_path)
            f.write(")\n")

        # \u5c1d\u8bd5\u4f7f\u7528python\u547d\u4ee4\u6784\u5efapyd\u6587\u4ef6
        try:
            os.system('python setup.py build_ext --inplace')
        # \u5982\u679cpython\u547d\u4ee4\u5931\u8d25\uff0c\u5219\u5c1d\u8bd5\u4f7f\u7528py3\u547d\u4ee4\u6784\u5efapyd\u6587\u4ef6
        except:
            os.system('py3 setup.py build_ext --inplace')

        # \u83b7\u53d6\u751f\u6210\u7684pyd\u6587\u4ef6\u540d\uff0c\u4e0d\u5305\u62ec.py\u540e\u7f00
        filename = file_path.split('.py')[0]
        # \u5982\u679cremoveothers\u4e3aTrue\uff0c\u5219\u5220\u9664\u751f\u6210\u8fc7\u7a0b\u4e2d\u7684\u4e2d\u95f4\u6587\u4ef6\u548c\u6587\u4ef6\u5939
        if removeothers:
            # \u5220\u9664build\u6587\u4ef6\u5939
            shutil.rmtree(os.path.join(folder_path, 'build'))
            # \u5220\u9664.c\u6e90\u6587\u4ef6
            os.remove('%s.c' % filename)
            # \u5220\u9664setup.py\u6587\u4ef6
            os.remove('setup.py')

        # \u5982\u679cremovepy\u4e3aTrue\uff0c\u5219\u5220\u9664\u539f\u59cb\u7684py\u6587\u4ef6
        if removepy:
            os.remove(file_path)

    def pys2pyds(self, pys_dir_path='path/to/test',
                 removeothers=True, removepy=False):
        """\u5c06\u591a\u4e2apy\u6587\u4ef6\u8f6c\u5316\u4e3apyd\u6587\u4ef6
        \u53c2\u6570:
            - pys_dir_path: \u5305\u542b\u8981\u8f6c\u6362\u7684py\u6587\u4ef6\u7684\u76ee\u5f55\u8def\u5f84
            - removeothers: \u662f\u5426\u5220\u9664\u751f\u6210\u8fc7\u7a0b\u4e2d\u7684\u4e2d\u95f4\u6587\u4ef6\u548c\u6587\u4ef6\u5939\uff0c\u9ed8\u8ba4\u4e3aTrue
            - removepy: \u662f\u5426\u5220\u9664\u539f\u59cb\u7684py\u6587\u4ef6\uff0c\u9ed8\u8ba4\u4e3aFalse
        \u793a\u4f8b:
            self.pys2pyds(pys_dir_path='path/to/test',
                          removeothers=True, removepy=False)
        """
        # \u5b9a\u4e49\u8981\u67e5\u627e\u7684\u6587\u4ef6\u540e\u7f00\u5217\u8868\uff0c\u8fd9\u91cc\u53ea\u67e5\u627epy\u6587\u4ef6
        pyNames = self.get_dirFileNames(pys_dir_path, suffix_list=['py'])
        # \u904d\u5386\u6bcf\u4e2apy\u6587\u4ef6\u7684\u540d\u79f0
        for pyiName in pyNames:
            # \u83b7\u53d6py\u6587\u4ef6\u7684\u5b8c\u6574\u8def\u5f84
            fileipath = os.path.join(pys_dir_path, pyiName)
            # \u8c03\u7528py2pyd\u65b9\u6cd5\u5c06\u5f53\u524dpy\u6587\u4ef6\u8f6c\u6362\u4e3apyd\u6587\u4ef6
            try:
                self.py2pyd(fileipath, removeothers, removepy)
            except:
                pass

    def get_mac_addresses(self):
        """\u529f\u80fd\uff1a\u83b7\u53d6\u6240\u6709\u7f51\u7edc\u63a5\u53e3\u7684MAC\u5730\u5740
        \u53c2\u6570\uff1a\u65e0
        \u8fd4\u56de\uff1aMAC\u5730\u5740\u5b57\u5178
        \u629b\u51fa\uff1a\u65e0
        \u793a\u4f8b\uff1a
        macs = get_mac_addresses()
        for interface, mac in macs.items():
            print(f"{interface}: {mac}")
        """
        import psutil
        import pprint
        mac_dict = {}
        for interface, addrs in psutil.net_if_addrs().items():
            for addr in addrs:
                if addr.family == -1:  # MAC\u5730\u5740
                    mac_dict[interface] = addr.address

        pprint.pprint(mac_dict)
        return mac_dict

    def encrypt_scripti(self, input_path,
                        mac_address='EXAMPLE',
                        expire_date='2025-12-01',
                        output_path=''):
        """\u5229\u7528Pyarmor\u52a0\u5bc6\u811a\u672c\uff0c\u57fa\u4e8emac\u5730\u5740\u5e76\u9650\u5236\u4f7f\u7528\u671f\u9650
        \u53c2\u6570\uff1a
            - input_path : \u8981\u52a0\u5bc6\u7684\u811a\u672c\u6587\u4ef6\u540d\uff08\u5982'simple_class1.py'\uff09
            - mac_address  : \u7ed1\u5b9a\u7684MAC\u5730\u5740\uff08\u9ed8\u8ba4\u793a\u4f8b\u5730\u5740\uff09
            - expire_date  : \u8fc7\u671f\u65e5\u671f\uff08\u9ed8\u8ba42025-12-01\uff09
        \u793a\u4f8b\uff1a
            self.encrypt_scripti(input_path=r"path/to/script.py",
                                 mac_address='EXAMPLE',
                                 expire_date='2025-12-01',
                                 output_path=r"path/to/directory") # \u6211
            self.encrypt_scripti(input_path=r"path/to/script.py",
                                 mac_address='EXAMPLE',
                                 expire_date= '2025-12-01',
                                 output_path=r"path/to/directory") # \u6cb9\u6c14\u4e2d\u5fc3\u5de5\u4f5c\u7ad9
            self.encrypt_scripti(input_path=r"path/to/script.py",
                                 mac_address='EXAMPLE',
                                 expire_date= '2025-12-01',
                                 output_path=r"path/to/directory") # Example
        """
        # pyarmor g -e 2025-12-01 -b 'EXAMPLE' simple_class1.py
        if os.path.exists(output_path):
            pass
        else: # \u9ed8\u8ba4\u8f93\u51fa\u8def\u5f84
            output_path = os.path.join(os.path.dirname(input_path),'dist')

        pyarmor_cmd = [r'pyarmor',
                       'g',  # gen\u547d\u4ee4\u7684\u7b80\u5199
                       '-e', expire_date,
                       '-b', mac_address,
                       '-O', output_path,  # \u56fa\u5b9a\u8f93\u51fa\u5230dist\u76ee\u5f55
                       input_path]

        try:
            subprocess.run(pyarmor_cmd, check=True)
            # print(f"pyarmor\u52a0\u5bc6\u6210\u529f\uff1a{input_path}!")
        except subprocess.CalledProcessError as e:
            # print(f"pyarmor\u52a0\u5bc6\u5931\u8d25\uff1a{input_path}\uff0c\u9519\u8bef\u7801\uff1a{e.returncode}")
            try:
                self.py2pyd(pyfilei_path=input_path, removeothers=True, removepy=True)
                # print(f"pyd\u52a0\u5bc6\u6210\u529f\uff1a\u79fb\u9664py\u6587\u4ef6\uff0c\u5f3a\u5236\u8f6c\u4e3apyd\u6587\u4ef6")
            except:
                print(f"""------------------------------------
                          pyarmor\u548cpyd\u5747\u52a0\u5bc6\u5931\u8d25\uff1apyarmor\uff1a{e.returncode}
                          ------------------------------------""".strip()) # """"""\u4e09\u5f15\u53f7\u5b9a\u4e49\u591a\u884c\u5b57\u7b26\u4e32\uff0c.strip()\u5220\u9664\u5b57\u7b26\u4e32\u524d\u540e\u7684\u67d0\u5b57\u7b26

    def encrypt_package(self, package_path: str,
                        mac_address: str = 'EXAMPLE',
                        expire_date: str = '2025-12-01'):
        """\u57fa\u4e8e\u5355\u6587\u4ef6\u52a0\u5bc6\u51fd\u6570\u9012\u5f52\u52a0\u5bc6\u6574\u4e2aPython\u5305
        \u53c2\u6570\uff1a
            - package_path : \u8981\u52a0\u5bc6\u7684\u5305\u8def\u5f84\uff08\u76ee\u5f55\uff09
            - mac_address  : \u7ed1\u5b9a\u7684MAC\u5730\u5740
            - expire_date  : \u8fc7\u671f\u65e5\u671f
        \u793a\u4f8b\uff1a
            # \u52a0\u5bc6\u5305\u5e76\u4fdd\u6301\u7ed3\u6784
            self.encrypt_package(package_path=r"path/to/directory",
                                 mac_address='EXAMPLE',
                                expire_date= '2025-12-01') # \u6211
            self.encrypt_package(package_path=r"path/to/directory",
                                 mac_address='EXAMPLE',
                                 expire_date= '2025-12-01') # \u6cb9\u6c14\u4e2d\u5fc3\u5de5\u4f5c\u7ad9
            self.encrypt_package(package_path=r"path/to/directory",
                                 mac_address='EXAMPLE',
                                 expire_date= '2025-12-01') # Example

        """
        self.copy_diri(src_folder=package_path, dst_folder=f"{package_path}_encrypted") # \u8f93\u51fa\u6587\u4ef6\u5939\u8def\u5f84
        pys_path = self.find_files_paths_inDir_by_suffix(dir_path=f"{package_path}_encrypted", suffix=".py")
        for pyi_path in pys_path:
            if "test" in os.path.basename(pyi_path)[:4] or "main" in os.path.basename(pyi_path)[:4] or "\u672a\u547d\u540d" in os.path.basename(pyi_path)[:4]:
                print(f"\u6d4b\u8bd5/\u5171\u4eab\u4ee3\u7801\uff0c\u4e0d\u52a0\u5bc6\uff1a{pyi_path}")
            else:
                self.encrypt_scripti(input_path=pyi_path,
                                     mac_address=mac_address,
                                     expire_date=expire_date,
                                     output_path=os.path.dirname(pyi_path))

#%%===\u6d4b\u8bd5\u4e3b\u51fd\u6570
if __name__ == '__main__':
    """\u6c47\u603b\u6d4b\u8bd5"""
    # self = FileHandler()
    import importlib
    import pyfiles; importlib.reload(pyfiles); self = pyfiles.FileHandler()
    # self.classHelp(cls_instance=self, funcName=None, showAll=True)
    """==============================\u6587\u4ef6\u8f7d\u5165/\u5bfc\u51fa=============================="""
    # self.modify_dirPath(dirPath=os.path.join(os.path.expanduser("~"), "Desktop"))
    # self.dict2dictTxt(dataDict={'keyi':'valuei'}, txtPath=r"path/to/data.txt")
    # dataDict = self.dictTxt2dict(txtPath=r"path/to/data.txt")
    # strLines = self.txt2strLines(txtPath)
    # strLinesList = self.txt2strLinesList(txtPath, dellines=2)
    # needed_fileNames = self.get_dirFileNames(r"path/to/directory", suffix_list=['py', 'txt', 'xls'])
    # self.get_sorted_fileNames_by_number(fileNames=['test1.py', 'test16.py',
    #                                                'test2.py', '\u58f0\u6ce2-\u4e8c\u7ef4\u6ce2\u52a8\u65b9\u7a0b\u6a21\u62df.py',
    #                                                '\u58f0\u6ce2-\u6c49\u5b81\u7a97\u8c03\u5236\u540e\u7684\u6b63\u5f26\u6ce2.py'])
    # self.get_sorted_fileNames_by_number(fileNames=['path/to/script.py', 'path/to/script.py',
    #                                                'path/to/script.py', 'path/to/script.py',
    #                                                'path/to/script.py'])
    # dirPath, txtiName, txtiXYs_df_dict, txtiXYs_df = self.get_txtiDatai_df(txtiPath='',
    #                                                                        dellines=0,
    #                                                                        has_row_names=False)
    # dirPath, txtsNames, txtsXYs_df_dict = self.get_txtsDatas_df(dirPath='', dellines=0, has_row_names=False)
    # exceli_data_dict = self.exceli2data_dict(exceli_path=r"", visible=True)
    """=========================abaqus\u4e2d\u51fd\u6570\u8fd0\u884c\u6d4b\u8bd5\u4ee3\u7801========================"""
    # variables_dict = self.run_scripti_for_abaqus(pyPath=r'path/to/script.py',
    #                                              ifprint=False, pkl_name='abaVars.pkl') # abaqus\u8fd0\u884c
    # bedding_network_3_47_random_input = self.pkl2data(pklPath=r'path/to/data.pkl')
    # bedding_network_3_47_random_output = self.pkl2data(pklPath=r'path/to/data.pkl')
    # """==========================\u4ee3\u7801\u52a0\u5bc6\uff1apy\u6587\u4ef6\u8f6cpyd=========================="""
    # self.py2pyd(pyfilei_path=r"path/to/script.py", removeothers=True, removepy=False)
    # self.pys2pyds(pys_dir_path=r"path/to/directory", removeothers=True, removepy=False)
    # mac_dict = self.get_mac_addresses()
    # self.encrypt_scripti(input_path=r"path/to/script.py",
    #                      mac_address='EXAMPLE',
    #                      expire_date= '2025-12-01',
    #                      output_path=r"path/to/directory") # Example
    # self.encrypt_scripti(input_path=r"path/to/script.py",
    #                      mac_address='EXAMPLE',
    #                      expire_date= '2025-12-01',
    #                      output_path=r"path/to/directory") # \u6cb9\u6c14\u4e2d\u5fc3\u5de5\u4f5c\u7ad9
    # self.encrypt_package(package_path=r"path/to/directory",
    #                      mac_address='EXAMPLE',
    #                      expire_date= '2026-07-01') # Example
    # self.encrypt_package(package_path=r"path/to/directory",
    #                      mac_address='EXAMPLE',
    #                      expire_date= '2027-06-01') # \u6c64\u601d\u601d
    # self.encrypt_package(package_path=r"path/to/directory",
    #                      mac_address='EXAMPLE',
    #                      expire_date= '2026-06-01') # \u6cb9\u6c14\u4e2d\u5fc3\u5de5\u4f5c\u7ad9
    """==========================\u65e0\u6cd5\u81ea\u52a8\u52a0\u5bc6\u7684\u4ee3\u7801\u5982\u4e0b========================="""
    # self.py2pyd(pyfilei_path=r"path/to/script.py",
    #             removeothers=False, removepy=False)
    # self.py2pyd(pyfilei_path=r"path/to/script.py",
    #             removeothers=False, removepy=False)
    # self.py2pyd(pyfilei_path=r"path/to/script.py",
    #             removeothers=False, removepy=False)
    # self.py2pyd(pyfilei_path=r"path/to/script.py",
    #             removeothers=False, removepy=False)
    # self.py2pyd(pyfilei_path=r"path/to/script.py",
    #             removeothers=False, removepy=False)
    # self.py2pyd(pyfilei_path=r"path/to/script.py",
    #             removeothers=False, removepy=False)
    # self.py2pyd(pyfilei_path=r"path/to/script.py",
    #             removeothers=False, removepy=False)

    # self.py2pyd(pyfilei_path=r"path/to/script.py",
    #             removeothers=False, removepy=False)
    # self.py2pyd(pyfilei_path=r"path/to/script.py",
    #             removeothers=False, removepy=False)
    # self.py2pyd(pyfilei_path=r"path/to/script.py",
    #             removeothers=False, removepy=False)








