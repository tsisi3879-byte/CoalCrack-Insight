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

import numpy as np
import pandas as pd

"""\u8f7d\u5165\u81ea\u5b9a\u4e49\u6a21\u5757"""
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))) # \u6dfb\u52a0\u4e0a\u7ea7\u76ee\u5f55\uff08\u63a8\u8350\uff09
sys.path.append(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))) # \u6dfb\u52a0\u4e0a\u4e0a\u7ea7\u76ee\u5f55
# from pyfiles import FileHandler
import pyfiles as pyfiles # self = pyfiles.FileHandler()

#%%===\u754c\u9762\u7c7b---\u7ee7\u627f\u6587\u4ef6\u8bfb\u5199
import time
import threading
from multiprocessing import Process
import tkinter as tk # print(tk.TkVersion) = 8.6
from tkinter import filedialog, messagebox, scrolledtext # \u5fc5\u987b\u8fd9\u6837\u4f7f\u7528
class SimpleGuis(pyfiles.FileHandler):
    def __init__(self):  
        """\u7528\u4e8e\u521b\u5efa\u4e00\u4e9b\u7b80\u5355\u7684\u4ea4\u4e92\u754c\u9762\uff1a
            1\u3001choiceFilePath---\u901a\u8fc7\u5bf9\u8bdd\u6846\u63d0\u53d6\u6587\u4ef6\u8def\u5f84
            2\u3001choiceDirPath---\u901a\u8fc7\u5bf9\u8bdd\u6846\u63d0\u53d6\u6587\u4ef6\u5939\u8def\u5f84
        """
        self.author = "CoalCrack-Insight"
    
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
    
    def getInputs_spy(self, oldParas_dict={'para1:':1,'para2:':2}, dialogTitle='\u7a97\u53e3\u6807\u9898'):
        """\u66ff\u4ee3abaqus\u7684getInputs
        self.getInputs_spy(oldParas_dict={'para1:':1,'para2:':2}, dialogTitle='\u7a97\u53e3\u6807\u9898')"""
        def create_widgets(getInputs, oldParas_dict):
            def adjust_max_length(dictionary):
                """\u8f93\u5165\u6846\u957f\u5ea6"""
                max_length = max(len(str(valuei)) for valuei in dictionary.values())
                return max_length if max_length > 20 else 20 # \u6700\u5c0f\u8bbe\u4e3a20
            
            def on_update_click():
                """\u70b9\u51fb\u65f6\u66f4\u65b0\u53c2\u6570\u5b57\u5178"""
                # \u5728\u8fd9\u91cc\uff0c\u6211\u4eec\u901a\u8fc7\u8bfb\u53d6Entry\u63a7\u4ef6\u7684\u503c\u6765\u66f4\u65b0\u5b57\u5178\u7684\u6761\u76ee\u3002\u6ce8\u610f\u8fd9\u91cc\u5e76\u6ca1\u6709\u771f\u6b63\u5730\u6539\u53d8\u5916\u90e8\u4f20\u5165\u7684\u5b57\u5178\uff0c\u56e0\u4e3a\u76f4\u63a5\u4fee\u6539\u4e0d\u53ef\u53d6\u3002\u53d6\u800c\u4ee3\u4e4b\u7684\u662f\u6211\u4eec\u8bb0\u5f55\u4e86\u54ea\u4e9b\u9879\u88ab\u66f4\u65b0\u4e86\u3002\u5728\u5b9e\u9645\u5e94\u7528\u4e2d\uff0c\u60a8\u53ef\u80fd\u9700\u8981\u5c06\u66f4\u65b0\u7684\u503c\u4fdd\u5b58\u5230\u6570\u636e\u5e93\u6216\u5176\u4ed6\u5730\u65b9\u3002
                newParas_dict = {}  # \u521b\u5efa\u4e00\u4e2a\u65b0\u7684\u5b57\u5178\u6765\u5b58\u50a8\u66f4\u65b0\u540e\u7684\u503c
                for key, entry in entries.items():
                    updated_value = entry.get()  # \u83b7\u53d6\u8f93\u5165\u6846\u4e2d\u7684\u503c\uff08\u53ef\u80fd\u662f\u4e00\u4e2a\u5b57\u7b26\u4e32\uff09
                    newParas_dict[key] = updated_value  # \u66f4\u65b0\u5b57\u5178\u4e2d\u7684\u5bf9\u5e94\u952e\u503c\u5bf9\uff08\u8fd9\u4ec5\u662f\u672c\u5730\u64cd\u4f5c\uff09
                
                self.dict2dictTxt(dataDict=newParas_dict, txtPath=r'Updated Dictionary.txt')
                print("Updated Dictionary:", newParas_dict)  # \u6253\u5370\u6574\u4e2a\u66f4\u65b0\u540e\u7684\u5b57\u5178\uff08\u5982\u679c\u9700\u8981\u7684\u8bdd\uff09 # updated_dict
            
            entries = {}  # \u7528\u4e8e\u5b58\u50a8Entry\u63a7\u4ef6\u548c\u5bf9\u5e94\u952e\u7684\u6620\u5c04\u5173\u7cfb
            rows = 0  # \u7528\u4e8e\u63a7\u5236grid\u5e03\u5c40\u7684\u884c\u6570
            frame = tk.Frame(getInputs)
            frame.pack(padx=10, pady=10) # \u5916\u8fb9\u6846\u8ddd  
            for key, value in oldParas_dict.items():
                label = tk.Label(frame, text=f"{key}")
                label.grid(row=rows, column=0, sticky='w', pady=2)
                entry = tk.Entry(frame, width=adjust_max_length(oldParas_dict))
                entry.insert(0, str(value))  # \u8bbe\u7f6e\u521d\u59cb\u503c
                entry.grid(row=rows, column=1, sticky='w', pady=2) # \u503c\u653e\u5728\u952e\u540e\u9762\uff0c\u52a0\u4e00\u5217
                entries[key] = entry  # \u4fdd\u5b58Entry\u63a7\u4ef6\u7684\u5f15\u7528\u4ee5\u4fbf\u540e\u7eed\u66f4\u65b0\u5b57\u5178
                rows += 1  # \u51c6\u5907\u4e0b\u4e00\u884c\u653e\u7f6e\u6807\u7b7e\u548c\u8f93\u5165\u6846
            
            update_button = tk.Button(getInputs, text="Update", command=on_update_click)
            update_button.pack(fill=tk.X, expand=True, pady=(5, 10), anchor='center')  # \u5c45\u4e2d\u653e\u7f6e\u5e76\u6dfb\u52a0\u5782\u76f4\u95f4\u9694
        
        getInputs = tk.Tk()
        getInputs.title(dialogTitle)
        create_widgets(getInputs, oldParas_dict)
        getInputs.mainloop()  # \u542f\u52a8\u4e8b\u4ef6\u5faa\u73af
        newParas_dict = self.dictTxt2dict(txtPath=r"Updated Dictionary.txt")  # \u8bfb\u5165\u65b0\u7684\u53c2\u6570\u5b57\u5178
        return newParas_dict
    
    def choiceFilePath_run(self):
        """\u9009\u62e9\u4e00\u4e2a\u6587\u4ef6\uff0c\u70b9\u51fb\u6309\u94ae\u8fd0\u884c
        \u7528\u6cd5\uff1a1.\u4f5c\u4e3a\u5728abaqus\u4e2d\u8fdb\u884c\u811a\u672c\u6d4b\u8bd5\u7684gui
        """
        def browse_path(path_entry):
            """\u6253\u5f00\u6587\u4ef6\u5bf9\u8bdd\u6846\u4ee5\u9009\u62e9\u811a\u672c\u8def\u5f84\uff0c\u5e76\u66f4\u65b0\u6587\u672c\u6846"""
            path = tk.filedialog.askopenfilename()  # \u6253\u5f00\u6587\u4ef6\u5bf9\u8bdd\u6846\uff0c\u7528\u6237\u9009\u62e9\u6587\u4ef6\u540e\u8fd4\u56de\u6587\u4ef6\u8def\u5f84
            if path:  # \u5982\u679c\u9009\u62e9\u4e86\u8def\u5f84
                path_entry.delete(0, tk.END)  # \u6e05\u7a7a Entry \u63a7\u4ef6
                path_entry.insert(0, path)  # \u5c06\u9009\u62e9\u7684\u8def\u5f84\u63d2\u5165\u5230 Entry \u63a7\u4ef6\u4e2d
        
        master = tk.Tk()
        master.title("\u5185\u6838\u811a\u672c\u6d4b\u8bd5")
        master.geometry("500x280")
        # \u6dfb\u52a0\u56fe\u6807\u548c\u6458\u8981
        tk.Label(master, text="\U0001f310", font=("Arial", 40), borderwidth=1, relief="solid").grid(
            row=0, column=0, columnspan=5, padx=10, pady=(5, 5), sticky="nsew")  # \u5728\u7b2c\u4e00\u884c\u6dfb\u52a0\u8be5\u6807\u7b7e\uff0cpady=(10, 0) \u8bbe\u7f6e\u4e0a\u8fb9\u8ddd\u4e3a 10 \u50cf\u7d20\uff0c\u4e0b\u8fb9\u8ddd\u4e3a 0 \u5f6d\u514b\u65af
        tk.Label(master, text="Abstract", font=("Arial", 12, "bold"), borderwidth=1, relief="solid").grid(
            row=1, column=0, columnspan=5, padx=10, pady=5, sticky="nsew")  # \u5728\u7b2c\u4e8c\u884c\u4e2d\u6dfb\u52a0\u8be5\u6807\u7b7e\uff0cpady=5 \u8bbe\u7f6e\u4e0a\u4e0b\u8fb9\u8ddd\u5747\u4e3a 5 \u50cf\u7d20
        text_abstract = tk.Text(master, height=3, wrap=tk.WORD, borderwidth=1, relief="solid")  # \u521b\u5efa\u4e00\u4e2a Text \u63a7\u4ef6\uff0c\u6dfb\u52a0\u8fb9\u6846
        text_abstract.insert(tk.END, "\u8be5\u8f6f\u4ef6\u7528\u4e8e\u5185\u6838\u811a\u672c\u6d4b\u8bd5\uff0c\n\u53ef\u5feb\u901f\u8fd0\u884c\u6b63\u5728\u6d4b\u8bd5\u7684\u5185\u6838\u811a\u672c\uff0c\u5e76\u4fdd\u5b58\u4fee\u6539\u53d8\u91cf\u3002")
        text_abstract.config(state=tk.DISABLED)
        text_abstract.grid(row=2, column=0, columnspan=5, padx=10, pady=5, sticky="nsew")  # \u5728\u7b2c\u4e09\u884c\u4e2d\u6dfb\u52a0\u8be5\u6587\u672c\u6846\uff0cpady=5 \u8bbe\u7f6e\u4e0a\u4e0b\u5747\u4e3a 5 \u50cf\u7d20\u8fb9\u8ddd
        # \u53c2\u6570\u8bbe\u7f6e\u90e8\u5206
        tk.Label(master, text="\u6b63\u5728\u6d4b\u8bd5\u7684\u5185\u6838\u811a\u672c\u8def\u5f84\uff1a", anchor="w", borderwidth=1, relief="solid").grid(
            row=3, column=0, columnspan=5, padx=10, pady=5, sticky='w')  # \u5728\u7b2c\u56db\u884c\u4e2d\u6dfb\u52a0\u63d0\u793a\u6807\u7b7e\uff0c\u65e0\u4e0a\u4e0b\u8fb9\u8ddd
        # \u4f7f\u7528 Grid \u653e\u7f6e "\u6d4f\u89c8" \u6309\u94ae\u548c\u8f93\u5165\u6846
        browse_button = tk.Button(master, text="\u6d4f\u89c8", command=lambda: browse_path(path_entry), borderwidth=1, relief="solid")  # \u521b\u5efa\u4e00\u4e2a\u6309\u94ae
        browse_button.grid(row=4, column=0, columnspan=1, padx=(10, 0), pady=5, sticky='w')  # \u5728\u7b2c\u4e94\u884c\u4e2d\u6dfb\u52a0\u6309\u94ae\uff0cpady=5 \u8bbe\u7f6e\u4e0a\u548c\u4e0b\u5747\u4e3a 5 \u50cf\u7d20\u8fb9\u8ddd
        path_entry = tk.Entry(master, width=88, borderwidth=1, relief="solid")  # \u521b\u5efa\u4e00\u4e2a Entry \u63a7\u4ef6\uff0c\u6dfb\u52a0\u8fb9\u6846
        path_entry.grid(row=4, column=1, columnspan=5, padx=(5, 10), pady=5, sticky='ew')  # \u5728\u7b2c\u4e94\u884c\u4e2d\u6dfb\u52a0\u8f93\u5165\u6846\uff0cpady=5 \u8bbe\u7f6e\u4e0a\u4e0b\u5747\u4e3a 5 \u50cf\u7d20\u8fb9\u8ddd
        tk.Button(master, text="\u786e\u8ba4\u8bbe\u7f6e\u5e76\u7ee7\u7eed", command=lambda: tk.messagebox.showinfo("\u4fe1\u606f", "OK\u6309\u94ae\u88ab\u70b9\u51fb!"), width=20, borderwidth=1, relief="solid").grid(
            row=5, column=0, columnspan=2, pady=5)  # \u5728\u7b2c\u516d\u884c\u6dfb\u52a0\u6309\u94ae\uff0cpady=10 \u8bbe\u7f6e\u4e0a\u4e0b\u5747\u4e3a 10 \u50cf\u7d20\u8fb9\u8ddd
        master.grid_columnconfigure(1, weight=1)  # \u8ba9\u7b2c\u4e8c\u5217\u81ea\u9002\u5e94\u5bbd\u5ea6
        master.mainloop()  # \u542f\u52a8\u4e3b\u5faa\u73af
    
    def create_program_runner(self, title="\u7a0b\u5e8f\u8fd0\u884c\u5668", 
                              window_width=500, window_height=400, 
                              button_text="\u542f\u52a8\u7a0b\u5e8f", start_action=None):
        """\u521b\u5efa\u5e26\u6709\u72b6\u6001\u663e\u793a\u7684\u7a0b\u5e8f\u8fd0\u884c\u7a97\u53e3
        \u53c2\u6570:
            - title (str): \u7a97\u53e3\u6807\u9898
            - window_width (int): \u7a97\u53e3\u5bbd\u5ea6
            - window_height (int): \u7a97\u53e3\u9ad8\u5ea6
            - button_text (str): \u542f\u52a8\u6309\u94ae\u6587\u5b57
            - start_action (callable): \u542f\u52a8\u6267\u884c\u7684\u51fd\u6570
        """
        # \u6f14\u793a\u7528\u7684\u957f\u65f6\u95f4\u8fd0\u884c\u4efb\u52a1
        def demo_long_running_task(log_func):
            """\u6a21\u62df\u4e00\u4e2a\u957f\u65f6\u95f4\u8fd0\u884c\u7684\u4efb\u52a1
            \u53c2\u6570:
                - log_func (callable): \u65e5\u5fd7\u8bb0\u5f55\u51fd\u6570
            """
            # \u6a21\u62df\u591a\u4e2a\u9636\u6bb5\u7684\u4efb\u52a1
            log_func(f"\u6b63\u5728\u6267\u884c\uff1a\u51c6\u5907\u6570\u636e"); time.sleep(3)  # \u6a21\u62df\u5904\u7406\u65f6\u95f4
            log_func(f"\u6b63\u5728\u6267\u884c\uff1a\u5904\u7406\u9636\u6bb51"); time.sleep(5)  # \u6a21\u62df\u5904\u7406\u65f6\u95f4
            log_func(f"\u6b63\u5728\u6267\u884c\uff1a\u5904\u7406\u9636\u6bb52"); time.sleep(4)  # \u6a21\u62df\u5904\u7406\u65f6\u95f4
            log_func(f"\u6b63\u5728\u6267\u884c\uff1a\u751f\u6210\u62a5\u544a"); time.sleep(2)  # \u6a21\u62df\u5904\u7406\u65f6\u95f4
        
        # \u521b\u5efa\u4e3b\u7a97\u53e3
        root = tk.Tk()
        root.title(title)
        # \u83b7\u53d6\u5c4f\u5e55\u5c3a\u5bf8\u5e76\u5c45\u4e2d
        screen_width = root.winfo_screenwidth()
        screen_height = root.winfo_screenheight()
        x = (screen_width - window_width) // 2
        y = (screen_height - window_height) // 2
        root.geometry(f"{window_width}x{window_height}+{x}+{y}")
        # \u521b\u5efa\u72b6\u6001\u663e\u793a\u6587\u672c\u6846
        status_text = scrolledtext.ScrolledText(root, 
                                                wrap=tk.WORD,  # \u81ea\u52a8\u6362\u884c
                                                width=60,      # \u5bbd\u5ea6
                                                height=15,     # \u9ad8\u5ea6
                                                font=("\u5fae\u8f6f\u96c5\u9ed1", 10))  # \u5b57\u4f53
        status_text.pack(padx=10, pady=10, expand=True, fill=tk.BOTH)
        # \u6dfb\u52a0\u65e5\u5fd7\u65b9\u6cd5
        def log_message(message):
            """\u5411\u6587\u672c\u6846\u6dfb\u52a0\u65e5\u5fd7\u6d88\u606f
            \u53c2\u6570:
                - message (str): \u8981\u663e\u793a\u7684\u6d88\u606f
            """
            # \u5728\u4e3b\u7ebf\u7a0b\u4e2d\u66f4\u65b0UI
            status_text.insert(tk.END, message + "\n")
            # \u81ea\u52a8\u6eda\u52a8\u5230\u5e95\u90e8
            status_text.see(tk.END)
        
        # \u7a0b\u5e8f\u6267\u884c\u7684\u5305\u88c5\u51fd\u6570
        def execute_program():
            """
            \u5728\u5355\u72ec\u7ebf\u7a0b\u4e2d\u6267\u884c\u7a0b\u5e8f\uff0c\u5e76\u66f4\u65b0\u72b6\u6001
            """
            try:
                # \u7981\u7528\u542f\u52a8\u6309\u94ae\uff0c\u9632\u6b62\u91cd\u590d\u70b9\u51fb
                start_button.config(state=tk.DISABLED)
                # \u6e05\u7a7a\u4e4b\u524d\u7684\u72b6\u6001
                status_text.delete(1.0, tk.END)
                # \u6dfb\u52a0\u542f\u52a8\u65e5\u5fd7
                log_message(f"[{time.strftime('%Y-%m-%d %H:%M:%S')}] \u7a0b\u5e8f\u5f00\u59cb\u542f\u52a8...")
                # \u5982\u679c\u6ca1\u6709\u4f20\u5165\u81ea\u5b9a\u4e49\u542f\u52a8\u51fd\u6570\uff0c\u4f7f\u7528\u9ed8\u8ba4\u6f14\u793a
                if start_action is None:
                    demo_long_running_task(log_message)
                else:
                    # \u6267\u884c\u4f20\u5165\u7684\u542f\u52a8\u51fd\u6570
                    start_action(log_message)
                
                # \u6dfb\u52a0\u5b8c\u6210\u65e5\u5fd7
                log_message(f"[{time.strftime('%Y-%m-%d %H:%M:%S')}] \u7a0b\u5e8f\u6267\u884c\u5b8c\u6210")
                # \u5f39\u51fa\u5b8c\u6210\u63d0\u793a
                messagebox.showinfo("\u63d0\u793a", "\u7a0b\u5e8f\u6267\u884c\u5b8c\u6210")
            except Exception as e:
                # \u8bb0\u5f55\u9519\u8bef\u65e5\u5fd7
                log_message(f"[\u9519\u8bef] {str(e)}")
                messagebox.showerror("\u9519\u8bef", f"\u7a0b\u5e8f\u6267\u884c\u5931\u8d25\uff1a{str(e)}")
            finally:
                # \u6062\u590d\u542f\u52a8\u6309\u94ae
                start_button.config(state=tk.NORMAL)
            
        # \u521b\u5efa\u542f\u52a8\u6309\u94ae
        start_button = tk.Button(root, 
                                 text=button_text, 
                                 font=("\u5fae\u8f6f\u96c5\u9ed1", 12),
                                 width=15,
                                 command=lambda: threading.Thread(target=execute_program, daemon=True).start())
        start_button.pack(pady=10)
        # \u542f\u52a8\u6d88\u606f\u5faa\u73af
        root.mainloop()
    
    def run_in_thread(self, target, args=()):
        """\u5728\u5b50\u7ebf\u7a0b\u4e2d\u8fd0\u884c\u76ee\u6807\u51fd\u6570"""
        thread = threading.Thread(target=target, args=args)
        thread.start()
    
    def run_in_process(self, target):
        """\u5728\u5b50\u8fdb\u7a0b\u4e2d\u8fd0\u884c\u4e3b\u7a97\u53e3"""
        process = Process(target=target)
        process.start()
        return process

#%%===\u6d4b\u8bd5\u4e3b\u51fd\u6570
if __name__ == '__main__':
    """\u6c47\u603b\u6d4b\u8bd5"""
    # self = SimpleGuis()
    import importlib
    import pyguis; importlib.reload(pyguis); self = pyguis.SimpleGuis()
    # self.classHelp(cls_instance=self, funcName=None, showAll=False)
    """\u4e0d\u540c\u7684\u6613\u7528gui\u754c\u9762"""
    # filePath, dirPath = self.choiceFilePath(filePath=r'examples/input.tif')
    # filePath, dirPath = self.choiceFilePath(filePath='')
    # dirPath = self.choiceDirPath(dirPath=r'path/to/directory')
    # dirPath = self.choiceDirPath(dirPath='')
    # newParas_dict = self.getInputs_spy(oldParas_dict={'para1:':1,'para2:':2}, dialogTitle='\u7a97\u53e3\u6807\u9898')
    # self.choiceFilePath_run()
    # self.run_in_thread(self.create_program_runner(title="\u81ea\u5b9a\u4e49\u4efb\u52a1\u8fd0\u884c\u5668",
    #                       button_text="\u5f00\u59cb\u6267\u884c",
    #                       start_action=None)) # \u4f9d\u8d56\u4e3b\u8fdb\u7a0b\u8fd0\u884c
    # self.run_in_thread(self.create_program_runner) # \u72ec\u7acb\u7ebf\u7a0b\u8fd0\u884c



    
    
    
