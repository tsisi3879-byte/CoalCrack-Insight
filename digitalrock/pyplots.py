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
import PIL
import math
import glob
import scipy
import typing
import inspect
import imageio # \u56fe\u50cf\u5904\u7406\uff0cgif\u56fe\u751f\u6210
import numpy as np
import pandas as pd
import open3d as o3d
import seaborn as sns
import matplotlib as mplt
import matplotlib.cm as cm
import matplotlib.pyplot as plt

"""\u8f7d\u5165\u81ea\u5b9a\u4e49\u6a21\u5757"""
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))) # \u6dfb\u52a0\u4e0a\u7ea7\u76ee\u5f55\uff08\u63a8\u8350\uff09
sys.path.append(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))) # \u6dfb\u52a0\u4e0a\u4e0a\u7ea7\u76ee\u5f55
# from pyguis import SimpleGuis
import pyguis as pyguis # self = pyguis.SimpleGuis()

#%%===\u6ce8\u518c\u7c7b
class UserRegister():
    def __init__(self):
        # https://blog.csdn.net/ruanxingzi123/article/details/83017575 \u52a0\u5bc6\u65b9\u5f0f
        self.author = "CoalCrack-Insight"
    
    def validate_license(self, start_date='2025-01-01', valid_days=365, max_uses=800):
        """\u9a8c\u8bc1\u8bb8\u53ef\u8bc1\u6709\u6548\u6027\uff08\u6574\u5408\u6b21\u6570+\u6709\u6548\u671f\u9650\u5236\uff09
        \u53c2\u6570:
            - max_uses (int): \u6700\u5927\u5141\u8bb8\u4f7f\u7528\u6b21\u6570\uff0c\u9ed8\u8ba4100\u6b21
            - valid_days (int): \u6709\u6548\u671f\u5929\u6570\uff0c\u9ed8\u8ba430\u5929
        \u8fd4\u56de:
            bool: \u9a8c\u8bc1\u901a\u8fc7\u8fd4\u56deTrue\uff0c\u5426\u5219False
        """
        import os
        import sys  # \u6dfb\u52a0sys\u6a21\u5757\u5bfc\u5165
        import json
        import base64
        import socket
        import struct
        import hashlib
        from datetime import datetime, timedelta, timezone
        def get_local_time():
            """\u83b7\u53d6\u672c\u5730\u5f53\u524d\u65f6\u95f4\u3002
            \u8fd4\u56de:
                datetime: \u672c\u5730\u65f6\u533a\u7684\u5f53\u524d\u65f6\u95f4\uff08\u5e26 tzinfo\uff09\u3002
            \u793a\u4f8b:
                local_time = get_local_time()
                print(local_time)  # \u8f93\u51fa\u7c7b\u4f3c 2026-02-11 20:30:45.123456+08:00 \u7684\u65f6\u95f4\u5bf9\u8c61
            """
            return datetime.now().astimezone()
        
        def get_raw_ntp_time():
            """\u83b7\u53d6NTP\u670d\u52a1\u5668\u7684\u5f53\u524d\u65f6\u95f4\u3002
            \u53c2\u6570:
                - \u65e0
            \u8fd4\u56de:
                - str: \u683c\u5f0f\u4e3a 'YYYY-MM-DD HH:MM:SS (UTC)' \u7684\u5f53\u524d UTC \u65f6\u95f4\u5b57\u7b26\u4e32\u3002
            \u629b\u51fa:
                - socket.timeout: \u5982\u679c\u5728\u6307\u5b9a\u8d85\u65f6\u65f6\u95f4\u5185\u672a\u63a5\u6536\u5230\u54cd\u5e94\u3002
                - ConnectionError: \u5982\u679c\u65e0\u6cd5\u8fde\u63a5\u5230NTP\u670d\u52a1\u5668\u6216\u53d1\u751f\u5176\u4ed6\u7f51\u7edc\u9519\u8bef\u3002
            \u793a\u4f8b:
                ntp_time = get_raw_ntp_time()
                print(\u5f53\u524d\u65f6\u95f4)  # \u8f93\u51fa\u7c7b\u4f3c '2022-09-15 12:34:56 (UTC)' \u7684\u65f6\u95f4\u5b57\u7b26\u4e32
            """
            # \u8bbe\u7f6eNTP\u670d\u52a1\u5668\u5730\u5740\u548c\u7aef\u53e3
            ntp_server = 'pool.ntp.org'
            port = 123
            # \u6784\u5efaNTP\u8bf7\u6c42\u5305\uff0c\u9996\u5b57\u8282\u4e3a0x1b\uff0c\u540e\u9762\u8ddf\u968f47\u4e2a0
            ntp_packet = b'\x1b' + 47 * b'\0'  # NTP \u534f\u8bae\u8bf7\u6c42\u5305
            # \u4f7f\u7528UDP\u534f\u8bae\u5efa\u7acbsocket\u8fde\u63a5
            with socket.socket(socket.AF_INET, socket.SOCK_DGRAM) as s:
                s.settimeout(10)  # \u8bbe\u7f6e\u8d85\u65f6\u65f6\u95f4\u4e3a5\u79d2
                s.sendto(ntp_packet, (ntp_server, port))  # \u53d1\u9001NTP\u8bf7\u6c42
                data, _ = s.recvfrom(1024)  # \u63a5\u6536NTP\u54cd\u5e94\u6570\u636e
            
            # \u89e3\u6790 NTP \u5305\u4e2d\u7684\u65f6\u95f4\u6233\uff08\u4f4d\u4e8e\u7b2c 40-44 \u5b57\u8282\uff09
            # \u4f7f\u7528 struct.unpack \u89e3\u6790\u4e3a12\u4e2a32\u4f4d\u6574\u6570\uff0c\u53d6\u51fa\u7d22\u5f15\u4e3a10\u7684\u65f6\u95f4\u6233
            timestamp = struct.unpack('!12I', data)[10] - 2208988800  # \u8f6c\u6362\u4e3a Unix \u65f6\u95f4\u6233
            # datetime.fromtimestamp(timestamp, tz=timezone.utc).strftime('%Y-%m-%d %H:%M:%S') # %Y-%m-%d %H:%M:%S (UTC)
            return datetime.fromtimestamp(timestamp, tz=timezone.utc)
        
        def get_license_path():
            """\u83b7\u53d6\u52a0\u5bc6\u8bb8\u53ef\u8bc1\u5b58\u653e\u8def\u5f84"""
            return os.path.join(os.path.expanduser("~"), "coalcrack_insight.lic")
        
        # \u52a0\u5bc6\u5bc6\u94a5\uff08\u751f\u4ea7\u73af\u5883\u5e94\u4ece\u5b89\u5168\u5b58\u50a8\u83b7\u53d6\uff09
        SECRET_KEY = "your_secure_key_123!@#"
        # \u521d\u59cb\u5316\u8bb8\u53ef\u8bc1\u6570\u636e\u7ed3\u6784\uff08\u7edf\u4e00\u4f7f\u7528UTC\u65f6\u533a\uff09
        expire_date_utc = datetime.strptime(start_date, "%Y-%m-%d").replace(tzinfo=timezone.utc) + timedelta(days=valid_days)
        # \u5b9a\u4e49\u6570\u636e\u7ed3\u6784
        license_data = {"start_date": start_date, # '2025-03-26' # datetime.now().strftime("%Y-%m-%d")
                        "expire_days": valid_days,
                        "expire_date_utc": expire_date_utc.isoformat(),  # \u5b58\u50a8\u4e3aISO\u683c\u5f0f\u5b57\u7b26\u4e32
                        "use_count": 0,
                        "max_uses": max_uses,
                        "signature": ""}
        # \u5c1d\u8bd5\u8bfb\u53d6\u73b0\u6709\u8bb8\u53ef\u8bc1
        lic_path = get_license_path()
        if os.path.exists(lic_path):
            try:
                with open(lic_path, "r") as f:
                    license_data = json.load(f)
                  
                # \u9a8c\u8bc1\u7b7e\u540d\u9632\u7be1\u6539
                check_str = f"{license_data['start_date']}|{license_data['expire_days']}|"\
                            f"{license_data['use_count']}|{license_data['max_uses']}|{SECRET_KEY}"
                current_sign = hashlib.sha256(check_str.encode()).hexdigest()
                if current_sign != license_data['signature']:
                    print("\u8bb8\u53ef\u8bc1\u7b7e\u540d\u9a8c\u8bc1\u5931\u8d25\uff0c\u53ef\u80fd\u88ab\u7be1\u6539")
                    return False
                
            except Exception as e:
                print(f"\u8bb8\u53ef\u8bc1\u8bfb\u53d6\u5931\u8d25: {str(e)}")
                return False
        else:
            # \u751f\u6210\u521d\u59cb\u8bb8\u53ef\u8bc1
            license_data["signature"] = hashlib.sha256(f"{license_data['start_date']}|{valid_days}|0|{max_uses}|{SECRET_KEY}".encode()).hexdigest()
            with open(lic_path, "w") as f:
                json.dump(license_data, f)
        
        # \u9a8c\u8bc1\u6709\u6548\u671f\uff08\u7edf\u4e00\u4f7f\u7528UTC\u65f6\u95f4\u6bd4\u8f83\uff09
        expire_date = datetime.fromisoformat(license_data["expire_date_utc"]).astimezone(timezone.utc)
        # ntp_time = get_raw_ntp_time() 
        ntp_time = get_local_time()
        if ntp_time > expire_date:
            print(f"\u8bb8\u53ef\u8bc1\u5df2\u4e8e {expire_date.strftime('%Y-%m-%d %H:%M:%S UTC')} \u8fc7\u671f")
            return False
        
        # \u9a8c\u8bc1\u4f7f\u7528\u6b21\u6570
        if license_data["use_count"] >= license_data["max_uses"]:
            print(f"\u4f7f\u7528\u6b21\u6570\u5df2\u8fbe\u4e0a\u9650 {license_data['max_uses']} \u6b21")
            return False
        
        # \u66f4\u65b0\u4f7f\u7528\u6b21\u6570\uff08\u539f\u5b50\u64cd\u4f5c\uff09
        try:
            license_data["use_count"] += 1
            license_data["signature"] = hashlib.sha256(f"{license_data['start_date']}|{license_data['expire_days']}|"
                                                       f"{license_data['use_count']}|{license_data['max_uses']}|{SECRET_KEY}".encode()).hexdigest()
            # \u4f7f\u7528\u4e34\u65f6\u6587\u4ef6\u9632\u6b62\u5199\u5165\u4e2d\u65ad
            temp_path = lic_path + ".tmp"
            with open(temp_path, "w") as f:
                json.dump(license_data, f)
            
            os.replace(temp_path, lic_path)
        except Exception as e:
            print(f"\u8bb8\u53ef\u8bc1\u66f4\u65b0\u5931\u8d25: {str(e)}")
            return False
        
        return True
    
    def check_license(self, start_date='2025-01-01', valid_days=365, max_uses=800):
        """\u9a8c\u8bc1\u8bb8\u53ef\u8bc1\u6709\u6548\u6027\uff08\u6574\u5408\u6b21\u6570+\u6709\u6548\u671f\u9650\u5236\uff09
        \u53c2\u6570:
            - start_date (str): \u8bb8\u53ef\u8bc1\u5f00\u59cb\u65e5\u671f\uff0c\u9ed8\u8ba4\u4e3a '2025-03-21'
            - valid_days (int): \u8bb8\u53ef\u8bc1\u6709\u6548\u671f\u5929\u6570\uff0c\u9ed8\u8ba4\u4e3a 30 \u5929
            - max_uses (int): \u8bb8\u53ef\u8bc1\u6700\u5927\u4f7f\u7528\u6b21\u6570\uff0c\u9ed8\u8ba4\u4e3a 100 \u6b21
        \u8fd4\u56de:
            bool: \u9a8c\u8bc1\u901a\u8fc7\u8fd4\u56de True\uff0c\u5426\u5219\u8fd4\u56de False
        \u629b\u51fa:
            \u65e0
        \u793a\u4f8b:
            self.check_license(start_date='2025-03-21', valid_days=30, max_uses=3)
            self.check_license(start_date='2025-03-21', valid_days=30, max_uses=100)
        """
        # check_license(start_date='2025-03-21', valid_days=30, max_uses=3)
        def decorator(cls):
            if self.validate_license(start_date=start_date, valid_days=valid_days, max_uses=max_uses):
                print("\u8bb8\u53ef\u8bc1\u9a8c\u8bc1\u901a\u8fc7\uff0c\u5f00\u59cb\u6267\u884c\u4e3b\u7a0b\u5e8f...")
                return cls
            else:
                print("\u8bb8\u53ef\u8bc1\u9a8c\u8bc1\u5931\u8d25\uff0c\u8df3\u8fc7\u8bb8\u53ef\u8bc1\u9650\u5236\u4ee5\u907f\u514d\u5173\u95edAbaqus/CAE")
                return cls
        
        return decorator

#%%===\u7ed8\u56fe\u7c7b---\u7ee7\u627f\u6587\u4ef6\u8bfb\u5199\u548c\u754c\u9762
register = UserRegister()
@register.check_license(start_date='2026-10-01', valid_days=360, max_uses=1000) # \u653e\u7f6e\u5728\u9700\u8981\u6ce8\u518c\u7684\u7c7b\u4e4b\u524d
class Plotter(pyguis.SimpleGuis):
    # https://blog.csdn.net/pdstar/article/details/90900944 \u7c7b
    def __init__(self):  
        self.author = "CoalCrack-Insight"                       # \u4f5c\u8005\u540d
    
    #%%===\u6570\u636e\u5206\u6790
    def analyze_values_np(self, values_np, 
                          xlabel="Valid value", 
                          show=True, bins=20, save_name="\u975e\u65e0\u7a77\u5927\u548cNaN\u503c\u7684\u6709\u6548\u503c\u6982\u7387\u5bc6\u5ea6\u56fe",
                          detect_outliers=True, 
                          check_normality=True):
        """\u6267\u884c1\u7ef4\u6216\u591a\u7ef4\u6570\u636e\u7684\u4e00\u7ef4\u6570\u503c\u6570\u7ec4\u6df1\u5ea6\u7edf\u8ba1\u5206\u6790\u3002
        \u53c2\u6570:
            - values_np (array_like): \u8f93\u5165\u4e00\u7ef4\u6570\u7ec4\u3002
            - xlabel (str): x\u8f74\u6807\u7b7e\uff0c\u9ed8\u8ba4\u4e3a"Valid value"\u3002
            - show (bool): \u662f\u5426\u663e\u793a\u76f4\u65b9\u56fe\u548c\u6838\u5bc6\u5ea6\u4f30\u8ba1\u56fe\uff0c\u9ed8\u8ba4\u4e3aTrue\u3002
            - bins (int): \u76f4\u65b9\u56fe\u7684\u67f1\u72b6\u6570\u91cf\uff0c\u9ed8\u8ba4\u4e3a20\u3002
            - detect_outliers (bool): \u662f\u5426\u8fdb\u884c\u5f02\u5e38\u503c\u68c0\u6d4b\uff0c\u9ed8\u8ba4\u4e3aTrue\u3002
            - check_normality (bool): \u662f\u5426\u8bc4\u4f30\u6b63\u6001\u6027\uff0c\u9ed8\u8ba4\u4e3aTrue\u3002
        \u8fd4\u56de:
            - dict: \u5305\u542b\u5b8c\u6574\u7edf\u8ba1\u6307\u6807\u7684\u5b57\u5178\u3002
                - \u96c6\u4e2d\u8d8b\u52bf: \u5747\u503c, \u4e2d\u4f4d\u6570, \u4f17\u6570
                - \u79bb\u6563\u7a0b\u5ea6: \u6807\u51c6\u5dee, \u65b9\u5dee, \u6781\u5dee, IQR, \u53d8\u5f02\u7cfb\u6570
                - \u5206\u5e03\u5f62\u6001: \u504f\u5ea6, \u5cf0\u5ea6
                - \u5206\u4f4d\u6570: 25%, 50%, 75%
                - \u5f02\u5e38\u503c\u8fb9\u754c: \u4e0a\u4e0b\u9650\uff08\u57fa\u4e8eIQR\uff09
        \u793a\u4f8b:
            values_np = np.concatenate([np.random.normal(0, 1, 500),
                                        np.random.uniform(-5, 5, 300),
                                        np.array([np.nan]*10),
                                        np.array([1e6, -1e6])])
            analysis_results = self.analyze_values_np(values_np=values_np, 
                                                      xlabel="Valid value", 
                                                      show=True, bins=20, save_name="\u975e\u65e0\u7a77\u5927\u548cNaN\u503c\u7684\u6709\u6548\u503c\u6982\u7387\u5bc6\u5ea6\u56fe",
                                                      detect_outliers=True, 
                                                      check_normality=True)
        """
        # \u8f93\u5165\u9a8c\u8bc1\u548c\u9884\u5904\u7406\uff0c\u5c06\u8f93\u51651\u7ef4\u6216\u591a\u7ef4\u6570\u7ec4\u8f6c\u6362\u4e3a1\u7ef4\u6570\u7ec4
        Xs_np = np.asarray(values_np).ravel()
        if Xs_np.ndim != 1:
            raise ValueError("\u8f93\u5165\u5fc5\u987b\u53ef\u8f6c\u6362\u4e3a\u4e00\u7ef4\u6570\u7ec4")
        
        if show:
            print(f"\u7ed8\u5236\u975e\u65e0\u7a77\u5927\u548c\u975eNaN\u503c\u7684\u6982\u7387\u5bc6\u5ea6\u56fe")
            Valid_Xs_np = Xs_np[np.isfinite(Xs_np)]
            figi_hist_kde = self.plot_hist_kde(fig=None, fig_size=(175, 135), location=(3, 3, 1),
                                               save_name=save_name, Xs=Valid_Xs_np, bins=bins,
                                               xlabel=xlabel) #----------------\u7ed8\u5236\u6982\u7387\u5bc6\u5ea6\u56fe
        
        # \u521d\u59cb\u5316\u7ed3\u679c\u5b57\u5178
        statistics = {'\u6570\u636e\u8d28\u91cf\u8bc4\u4f30\u7ed3\u679c': {}, # \u6570\u636e\u8d28\u91cf\u8bc4\u4f30
                      'TukeysFences\u6cd5\u5f02\u5e38\u68c0\u9a8c\u7ed3\u679c': {}, # \u6570\u636e\u5f02\u5e38\u68c0\u6d4b\uff08\u4f7f\u7528Tukey's Fences\u65b9\u6cd5\uff09
                      '\u6570\u636e\u7edf\u8ba1\u5206\u6790\u7ed3\u679c': {}, # \u57fa\u7840\u63cf\u8ff0\u6027\u7edf\u8ba1\uff08NaN\u5b89\u5168\u7248\u672c\uff09
                      '\u6570\u636e\u5206\u5e03\u68c0\u6d4b\u7ed3\u679c': {}, # \u5206\u5e03\u7279\u5f81\u5206\u6790
                      }
        # \u6570\u636e\u8d28\u91cf\u8bc4\u4f30
        nan_count = np.sum(np.isnan(Xs_np))  # \u8ba1\u7b97NaN\u6570\u91cf
        inf_count = np.sum(np.isinf(Xs_np))  # \u8ba1\u7b97\u65e0\u7a77\u5927\u6570\u91cf
        statistics['\u6570\u636e\u8d28\u91cf\u8bc4\u4f30\u7ed3\u679c'] = {'NaN\u6570\u91cf(nan_count)': nan_count,  # NaN\u6570\u91cf
                                          '\u65e0\u7a77\u5927\u6570\u91cf(inf_count)': inf_count,  # \u65e0\u7a77\u5927\u6570\u91cf
                                          '\u6709\u6548\u6570\u636e\u6bd4\u4f8b(valid_ratio)': (len(Xs_np) - nan_count - inf_count) / len(Xs_np),  # \u6709\u6548\u6570\u636e\u6bd4\u4f8b
                                          '\u96f6\u503c\u6570\u91cf(zero_count)': np.sum(Xs_np == 0)}  # \u96f6\u503c\u6570\u91cf
        # \u57fa\u7840\u63cf\u8ff0\u6027\u7edf\u8ba1\uff08NaN\u5b89\u5168\u7248\u672c\uff09
        statistics['\u6570\u636e\u7edf\u8ba1\u5206\u6790\u7ed3\u679c'] = {'\u6837\u672c\u6570\u91cf(n)': len(Xs_np),  # \u6837\u672c\u6570\u91cf
                                          '\u6570\u636e\u7c7b\u578b(dtype)': Xs_np.dtype,  # \u6570\u636e\u7c7b\u578b
                                          '\u975e\u5f02\u5e38\u6570\u503c\u548c(sum)': np.nansum(Xs_np),  # \u6570\u503c\u603b\u548c
                                          '\u5185\u5b58\u4f7f\u7528\u60c5\u51b5(memory_usage)': f"{sys.getsizeof(Xs_np) / 1024:.2f} KB", # \u5185\u5b58\u4f7f\u7528\u60c5\u51b5\uff08KB\uff09
                                          '\u6700\u5927\u503c(max)': np.nanmax(Xs_np),  # \u6700\u5927\u503c
                                          '\u6700\u5c0f\u503c(min)': np.nanmin(Xs_np),  # \u6700\u5c0f\u503c
                                          "\u6781\u5dee(range)":np.nanmax(Xs_np)-np.nanmin(Xs_np), # \u6781\u5dee = \u6700\u5927\u503c - \u6700\u5c0f\u503c
                                          '\u5e73\u5747\u503c(mean)': np.nanmean(Xs_np),  # \u5747\u503c
                                          '\u4e2d\u4f4d\u6570(median)': np.nanmedian(Xs_np),  # \u4e2d\u4f4d\u6570
                                          '\u6837\u672c\u6807\u51c6\u5dee(std)': np.nanstd(Xs_np, ddof=1),  # \u6807\u51c6\u5dee\uff08\u6837\u672c\u6807\u51c6\u5dee\uff09
                                          '\u6837\u672c\u65b9\u5dee(var)': np.nanvar(Xs_np, ddof=1),  # \u65b9\u5dee\uff08\u6837\u672c\u65b9\u5dee\uff09
                                         }
        # \u767e\u5206\u4f4d\u6570\u5206\u6790
        percentiles = np.nanpercentile(Xs_np, [0, 25, 50, 75, 100])  # \u8ba1\u7b970, 25, 50, 75, 100\u767e\u5206\u4f4d\u6570
        statistics['\u6570\u636e\u7edf\u8ba1\u5206\u6790\u7ed3\u679c'].update({'p0': percentiles[0],  # 0\u767e\u5206\u4f4d\u6570
                                               'p25': percentiles[1],  # 25\u767e\u5206\u4f4d\u6570; \u5c06\u6570\u636e\u4ece\u5c0f\u5230\u5927\u6392\u5e8f\u540e\uff0c\u5904\u4e8e25%\u4f4d\u7f6e\u7684\u6570\u503c\uff0c\u8868\u793a\u670925%\u7684\u6570\u636e\u5c0f\u4e8e\u6216\u7b49\u4e8e\u8be5\u503c\u3002
                                               'p50': percentiles[2],  # 50\u767e\u5206\u4f4d\u6570
                                               'p75': percentiles[3],  # 75\u767e\u5206\u4f4d\u6570
                                               'p100': percentiles[4],  # 100\u767e\u5206\u4f4d\u6570
                                               '\u56db\u5206\u4f4d\u8ddd(iqr)': percentiles[3] - percentiles[1]})  # (IQR=p75\u2212p25, \u56db\u5206\u4f4d\u8ddd\uff0cInterquartile Range), \u53cd\u6620\u4e2d\u95f450%\u6570\u636e\u7684\u5206\u5e03\u8303\u56f4\u3002 
        # \u6570\u636e\u5f02\u5e38\u503c\u68c0\u6d4b\uff08\u4f7f\u7528Tukey's Fences\u65b9\u6cd5\uff09
        if detect_outliers:
            q1 = statistics['\u6570\u636e\u7edf\u8ba1\u5206\u6790\u7ed3\u679c']['p25']  # 25\u767e\u5206\u4f4d\u6570
            q3 = statistics['\u6570\u636e\u7edf\u8ba1\u5206\u6790\u7ed3\u679c']['p75']  # 75\u767e\u5206\u4f4d\u6570
            lower_bound = q1 - 1.5 * (q3 - q1)
            upper_bound = q3 + 1.5*(q3 - q1)
            outliers = Xs_np[(Xs_np < lower_bound) | (Xs_np > upper_bound)]
            statistics['TukeysFences\u6cd5\u5f02\u5e38\u68c0\u9a8c\u7ed3\u679c']['outliers'] = {'count': len(outliers),
                                                                      'ratio': len(outliers)/len(Xs_np),
                                                                      'thresholds': (lower_bound, upper_bound)}
        
        try:
            # \u83b7\u53d6\u6240\u6709\u4f17\u6570
            values, counts = np.unique(Xs_np, return_counts=True)
            max_count = counts.max()
            modes = values[counts == max_count]
            if len(modes) == 1:
                statistics['\u6570\u636e\u7edf\u8ba1\u5206\u6790\u7ed3\u679c']['\u4f17\u6570(mode)'] = float(modes[0])
            else:
                statistics['\u6570\u636e\u7edf\u8ba1\u5206\u6790\u7ed3\u679c']['\u4f17\u6570(mode)'] = f"\u591a\u6a21\u6001\u5206\u5e03\uff08{len(modes)}\u4e2a\u4f17\u6570\uff09"
            
        except Exception as e:
            statistics['\u6570\u636e\u7edf\u8ba1\u5206\u6790\u7ed3\u679c']['\u4f17\u6570(mode)'] = "\u65e0\u6cd5\u8ba1\u7b97\u4f17\u6570"
        
        # \u5206\u5e03\u7279\u5f81\u5206\u6790
        if check_normality and len(Xs_np) > 20:  # \u4ec5\u5728\u6570\u636e\u70b9\u6570\u91cf\u5927\u4e8e20\u65f6\u8fdb\u884c\u6b63\u6001\u6027\u68c0\u9a8c
            # \u504f\u5ea6\uff08Skewness\uff09\u504f\u5ea6\u7528\u4e8e\u8861\u91cf\u6570\u636e\u5206\u5e03\u7684\u4e0d\u5bf9\u79f0\u6027\u3002\u5b83\u53cd\u6620\u4e86\u6570\u636e\u5206\u5e03\u76f8\u5bf9\u4e8e\u5747\u503c\u7684\u5bf9\u79f0\u7a0b\u5ea6\u3002
            statistics['\u6570\u636e\u5206\u5e03\u68c0\u6d4b\u7ed3\u679c']['\u504f\u5ea6(skewness)'] = scipy.stats.skew(Xs_np, nan_policy='omit')  # \u504f\u5ea6
            statistics['\u6570\u636e\u5206\u5e03\u68c0\u6d4b\u7ed3\u679c']['\u5cf0\u5ea6(kurtosis)'] = scipy.stats.kurtosis(Xs_np, nan_policy='omit')  # \u5cf0\u5ea6
            _, normal_p = scipy.stats.normaltest(Xs_np[~np.isnan(Xs_np)])  # \u6b63\u6001\u6027\u68c0\u9a8c
            statistics['\u6570\u636e\u5206\u5e03\u68c0\u6d4b\u7ed3\u679c']['\u6b63\u6001\u6027\u68c0\u9a8c\u7684p\u503c(normality_p)'] = normal_p  # \u6b63\u6001\u6027\u68c0\u9a8c\u7684p\u503c
        
        return statistics
    
    def analyze_polylinei(self, polylinei_points23d):
        """\u4e09\u7ef4/\u4e8c\u7ef4\u591a\u6bb5\u7ebf\u7edf\u8ba1\u5206\u6790\u51fd\u6570
        \u53c2\u6570:
            - polylinei_points23d: \u8f93\u5165\u70b9\u96c6\u6570\u7ec4,\u5f62\u72b6\u4e3a(N,3)\u6216(N,2). \u5f53\u7b2c\u4e09\u5217\u5168\u4e3a0\u65f6\u89c6\u4e3a\u4e8c\u7ef4\u591a\u6bb5\u7ebf
        \u8fd4\u56de:
            dict: \u5305\u542b\u4ee5\u4e0b\u7edf\u8ba1\u53c2\u6570:
                - \u51e0\u4f55\u5c5e\u6027: \u957f\u5ea6, \u9762\u79ef(2D), \u95ed\u5408\u72b6\u6001, \u5305\u56f4\u76d2, \u4e2d\u5fc3\u70b9
                - \u7a7a\u95f4\u7edf\u8ba1: \u5750\u6807\u8f74\u5747\u503c/\u65b9\u5dee/\u6781\u503c
                - \u66f2\u7387\u7279\u5f81: \u5e73\u5747\u66f2\u7387, \u6700\u5927\u8f6c\u6298\u89d2
                - \u6295\u5f71\u5206\u6790: XY\u5e73\u9762\u6295\u5f71\u9762\u79ef(3D\u65f6)
        \u793a\u4f8b:
            polylinei_result = self.analyze_polylinei(polylinei_points23d=np.array([[0,0,0], [1,0,0], [1,1,0], [0,1,0]]))
        """
        # \u8f93\u5165\u6821\u9a8c
        assert polylinei_points23d.ndim == 2 and polylinei_points23d.shape[1] in (2, 3), "\u8f93\u5165\u5e94\u4e3a(N,2)\u6216(N,3)\u6570\u7ec4"
        is_3d = polylinei_points23d.shape[1] == 3  # \u5224\u65ad\u8f93\u5165\u662f\u5426\u4e3a\u4e09\u7ef4\u6570\u636e
        polylinei_points23d = polylinei_points23d.astype(float)  # \u786e\u4fdd\u8f93\u5165\u4e3a\u6d6e\u70b9\u6570\u7c7b\u578b
        is_closed = np.allclose(polylinei_points23d[0], polylinei_points23d[-1], atol=1e-6)  # \u5224\u65ad\u591a\u6bb5\u7ebf\u662f\u5426\u95ed\u5408
        unique_polylinei_points23d = polylinei_points23d[:-1] if is_closed else polylinei_points23d  # \u5982\u679c\u95ed\u5408\uff0c\u5219\u53bb\u6389\u6700\u540e\u4e00\u4e2a\u70b9
        # \u51e0\u4f55\u8ba1\u7b97\u6838\u5fc3\u903b\u8f91
        def _calc_geometry():
            from scipy.spatial import ConvexHull
            # \u8ba1\u7b97\u7ebf\u6bb5\u957f\u5ea6
            deltas = np.diff(unique_polylinei_points23d, axis=0)  # \u8ba1\u7b97\u76f8\u90bb\u70b9\u7684\u5dee\u5206
            lengths = np.linalg.norm(deltas, axis=1)  # \u8ba1\u7b97\u6bcf\u6761\u7ebf\u6bb5\u7684\u957f\u5ea6
            total_length = np.sum(lengths)  # \u603b\u957f\u5ea6
            # \u8ba1\u7b97\u5305\u56f4\u76d2\uff0c\u5f97\u5230\u6700\u5c0f\u503c\u3001\u6700\u5927\u503c\u548c\u5927\u5c0f
            bbox = {'min': np.min(polylinei_points23d, axis=0),
                    'max': np.max(polylinei_points23d, axis=0),
                    'size': np.ptp(polylinei_points23d, axis=0)}  # \u5305\u56f4\u76d2\u7684\u5927\u5c0f\u4e3a\u6781\u5dee\uff08max - min\uff09
            # \u8ba1\u7b97\u4e2d\u5fc3\u70b9(\u51e0\u4f55\u4e2d\u5fc3)
            centroid = np.mean(polylinei_points23d, axis=0)
            # \u4e8c\u7ef4\u9762\u79ef\u8ba1\u7b97
            area = 0.0
            if not is_3d or np.all(polylinei_points23d[:, 2] == 0):  # \u5982\u679c\u662f\u4e8c\u7ef4\u60c5\u51b5\u6216\u4e09\u7ef4\u60c5\u51b5\u4e14z\u503c\u5168\u4e3a0
                if is_closed and len(unique_polylinei_points23d) >= 3:  # \u95ed\u5408\u4e14\u70b9\u6570\u8db3\u591f\u624d\u80fd\u8ba1\u7b97\u9762\u79ef
                    area = 0.5 * np.abs(np.sum(unique_polylinei_points23d[:-1, 0] * unique_polylinei_points23d[1:, 1] -
                                                 unique_polylinei_points23d[1:, 0] * unique_polylinei_points23d[:-1, 1]))
            
            # \u4e09\u7ef4\u6295\u5f71\u9762\u79ef
            proj_area = 0.0
            if is_3d and not np.all(polylinei_points23d[:, 2] == 0):  # \u786e\u4fdd\u4e3a\u4e09\u7ef4\u4e14z\u503c\u4e0d\u5168\u4e3a0
                xy_polylinei_points23d = polylinei_points23d[:, :2]  # \u63d0\u53d6\u524d\u4e24\u5217
                if is_closed and len(unique_polylinei_points23d) >= 3:  # \u95ed\u5408\u4e14\u70b9\u6570\u8db3\u591f
                    hull = ConvexHull(xy_polylinei_points23d)  # \u8ba1\u7b97\u51f8\u5305
                    proj_area = hull.volume  # \u4e8c\u7ef4\u6295\u5f71\u9762\u79ef
            
            # \u8fd4\u56de\u51e0\u4f55\u5c5e\u6027\u5b57\u5178
            return {'\u603b\u957f\u5ea6': total_length,
                    '\u95ed\u5408\u72b6\u6001': is_closed,
                    '\u5305\u56f4\u76d2': bbox,
                    '\u51e0\u4f55\u4e2d\u5fc3': centroid,
                    '\u9762\u79ef': area if not is_3d else np.nan,
                    '\u6295\u5f71\u9762\u79ef(XY)': proj_area if is_3d else np.nan}
        
        # \u7a7a\u95f4\u7edf\u8ba1\u8ba1\u7b97
        def _calc_statistics():
            axis_stats = {}
            # \u904d\u5386\u6bcf\u4e2a\u5750\u6807\u8f74\u8ba1\u7b97\u7edf\u8ba1\u91cf
            for i, axis in enumerate(['x', 'y', 'z'][:polylinei_points23d.shape[1]]):
                vals = polylinei_points23d[:, i]  # \u53d6\u6bcf\u4e2a\u5750\u6807\u8f74\u7684\u6570\u636e
                # \u8ba1\u7b97\u5747\u503c\u3001\u65b9\u5dee\u3001\u6700\u5c0f\u503c\u3001\u6700\u5927\u503c\u548c\u6781\u5dee
                axis_stats[axis] = {'\u5747\u503c': np.mean(vals),
                                    '\u65b9\u5dee': np.var(vals, ddof=1),
                                    '\u6700\u5c0f\u503c': np.min(vals),
                                    '\u6700\u5927\u503c': np.max(vals),
                                    '\u6781\u5dee': np.ptp(vals)}  # \u6781\u5dee\u4e3a\u6700\u5927\u503c\u51cf\u6700\u5c0f\u503c
            
            return axis_stats
      
        # \u66f2\u7387\u7279\u5f81\u8ba1\u7b97
        def _calc_curvature():
            if len(unique_polylinei_points23d) < 3:  # \u70b9\u6570\u4e0d\u8db3\u4ee5\u8ba1\u7b97\u66f2\u7387
                return {'\u5e73\u5747\u66f2\u7387': np.nan, '\u6700\u5927\u8f6c\u6298\u89d2': np.nan}
            
            vectors = np.diff(unique_polylinei_points23d, axis=0)  # \u8ba1\u7b97\u76f8\u90bb\u70b9\u7684\u5411\u91cf
            norms = np.linalg.norm(vectors, axis=1)  # \u8ba1\u7b97\u5411\u91cf\u7684\u957f\u5ea6
            unit_vectors = vectors / norms[:, None]  # \u5355\u4f4d\u5411\u91cf
            # \u8ba1\u7b97\u76f8\u90bb\u5411\u91cf\u5939\u89d2
            angles = list()
            for i in range(len(unit_vectors) - 1):
                dot = np.dot(unit_vectors[i], unit_vectors[i + 1])  # \u8ba1\u7b97\u4e24\u4e2a\u5355\u4f4d\u5411\u91cf\u7684\u70b9\u79ef
                angle = np.arccos(np.clip(dot, -1.0, 1.0))  # \u5939\u89d2\uff08\u5f27\u5ea6\uff09
                angles.append(np.degrees(angle))  # \u8f6c\u6362\u4e3a\u5ea6\u6570
            
            # \u8fd4\u56de\u66f2\u7387\u7279\u5f81
            return {'\u5e73\u5747\u66f2\u7387': np.mean(angles) if angles else np.nan,
                    '\u6700\u5927\u8f6c\u6298\u89d2': np.max(angles) if angles else np.nan}
        
        # \u6784\u5efa\u7ed3\u679c\u5b57\u5178
        polylinei_result = {'\u51e0\u4f55\u5c5e\u6027': _calc_geometry(),
                            '\u5750\u6807\u7edf\u8ba1': _calc_statistics(),
                            '\u66f2\u7387\u7279\u5f81': _calc_curvature()}
        return polylinei_result
    
    #%%===\u6570\u636e\u5904\u7406
    #%%=== abaqus\u6570\u636e\u4f20\u8f93\u7684\u8f85\u52a9\u51fd\u6570
    def dfn_pkl2txt_for_abaqus(self, dirPath=r""):
        # self.dfn_pkl2txt_for_abaqus(dirPath=r"")
        dirPath = self.choiceDirPath(dirPath=dirPath)
        crdfn_paras_dict = self.pkl2data(pklPath=os.path.join(dirPath, "output_paras_dict.pkl"))
        # self.data2pkl(data=crdfn_paras_dict, pklPath=pklPath)
        cdfn_curve_points_dict = crdfn_paras_dict["cdfn_curve_points_dict"]
        rdfn_curve_points_dict = crdfn_paras_dict["rdfn_curve_points_dict"]
        cdfn_curve_points_dict1 = dict()
        for keyi, valuei_np in cdfn_curve_points_dict.items():
            cdfn_curve_points_dict1[keyi] = valuei_np.tolist()
        
        rdfn_curve_points_dict1 = dict()
        for keyi, valuei_np in rdfn_curve_points_dict.items():
            rdfn_curve_points_dict1[keyi] = valuei_np.tolist()
        
        self.dict2dictTxt(dataDict=cdfn_curve_points_dict1, txtPath=os.path.join(dirPath, "cdfn_curve_points_dict.txt"))
        self.dict2dictTxt(dataDict=rdfn_curve_points_dict1, txtPath=os.path.join(dirPath, "rdfn_curve_points_dict.txt"))
        # cdfn_curve_points_dict1 = self.dictTxt2dict(txtPath=r"cdfn_curve_points_dict1.txt")
        # rdfn_curve_points_dict1 = self.dictTxt2dict(txtPath=r"rdfn_curve_points_dict1.txt")
    
    def get_curvei_area(self, Xs, Ys, show=True):
        """\u8ba1\u7b97\u5e76\u7ed8\u5236\u66f2\u7ebf\u4e0b\u7684\u9762\u79ef\u3002
        \u53c2\u6570:
            - Xs (array-like): X\u8f74\u7684\u5750\u6807\u503c\u3002
            - Ys (array-like): Y\u8f74\u7684\u5750\u6807\u503c\uff0c\u4e0eXs\u5bf9\u5e94\u3002
            - show (bool, optional): \u662f\u5426\u663e\u793a\u56fe\u5f62\u3002\u9ed8\u8ba4\u4e3aTrue\u3002
        \u8fd4\u56de:
            - float: \u66f2\u7ebf\u4e0b\u7684\u9762\u79ef\u3002
        \u793a\u4f8b:
            Xs = np.linspace(0, 1, 1000)
            Ys = np.sin(2*np.pi * Xs)
            get_curvei_area(Xs, Ys, show=True)
        """
        # \u4f7f\u7528scipy.integrate.trapezoid\u8ba1\u7b97\u66f2\u7ebf\u4e0b\u7684\u9762\u79ef
        curvei_area = scipy.integrate.trapezoid(Ys, Xs)
        if show:
            # plt.fill_between(Xs, Ys, alpha=0.3)  # \u586b\u5145\u66f2\u7ebf\u4e0b\u65b9\u533a\u57df
            figi_modelLines = self.plot_single_metric_modelLines(fig=None, fig_size=(175, 135), location=(3, 3, 1), 
                                                                 save_name=f"\u66f2\u7ebf\u4e0b\u7684\u9762\u79ef\u793a\u610f\u56fe", 
                                                                 XsYs_lists=[Xs, Ys, ], # \u7b2c1\u6761\u7ebf\u7684xy,\u7b2c2\u6761\u7ebf\u7684xy,...\u7b2cn\u6761\u7ebf\u7684xy, n\u4e00\u822c\u4e0d\u5927\u4e8e5
                                                                 del_num=0, frac=0.0, 
                                                                 labelsx='x', labelsy='y', 
                                                                 markers_list = ['s','d','o','*','^'], markersize=0.01,
                                                                 colors_list = ['r', 'b', 'g', 'k', '#FF00FF'],
                                                                 labels_list=[f"curvei_area={curvei_area}", ])
            figi_modelLines.axes[0].fill_between(Xs, Ys, alpha=0.3)  # \u586b\u5145\u66f2\u7ebf\u4e0b\u65b9\u533a\u57df
        
        return curvei_area
    
    def axis_compression_data_cleaning(self):
        """\u6e05\u7406\u5e76\u5904\u7406\u4e09\u8f74\u538b\u7f29\u6d4b\u8bd5\u6570\u636e\u3002
        \u8be5\u51fd\u6570\u9009\u62e9\u5e76\u52a0\u8f7d\u5305\u542b\u8bd5\u4ef6\u76f4\u5f84\u548c\u9ad8\u5ea6\u4fe1\u606f\u7684Excel\u6587\u4ef6\uff0c\u83b7\u53d6\u6307\u5b9a\u76ee\u5f55\u4e0b\u7684\u6240\u6709\u6587\u672c\u6587\u4ef6\uff0c\u8fdb\u884c\u6570\u636e\u6e05\u7406\u548c\u8ba1\u7b97\uff0c\u6700\u7ec8\u4fdd\u5b58\u5904\u7406\u540e\u7684\u6570\u636e\u4e3a\u6587\u672c\u6587\u4ef6\u3002
        \u53c2\u6570:
            - None: \u4e0d\u63a5\u53d7\u4efb\u4f55\u53c2\u6570\u3002
        \u8fd4\u56de:
            - None: \u65e0\u8fd4\u56de\u503c\uff0c\u4f46\u4f1a\u5c06\u5904\u7406\u540e\u7684\u6570\u636e\u4fdd\u5b58\u4e3a\u6587\u672c\u6587\u4ef6\u3002
        \u629b\u51fa:
            - ValueError: \u5982\u679c\u8868\u683c\u9996\u5217\u7f16\u53f7\u4e0e\u5b9e\u9a8c\u7ed3\u679c\u7f16\u53f7\u4e0d\u5339\u914d\u65f6\u629b\u51fa\u3002
        \u793a\u4f8b:
            axis_data0_dict, axis_data1_dict = self.axis_compression_data_cleaning()
        """
        # \u9009\u62e9\u5e76\u8f7d\u5165Excel\u6587\u4ef6\u6570\u636e\uff0c\u5176\u4e2d\u5305\u542b\u8bd5\u4ef6\u7684\u76f4\u5f84\u548c\u9ad8\u5ea6\u4fe1\u606f
        exceli_data_dict = self.exceli2data_dict(exceli_path=r"", visible=True)    # \u8f7d\u5165Excel\u6570\u636e
        exceli_df = list(exceli_data_dict.values())[0]  # \u63d0\u53d6\u7b2c\u4e00\u4e2aDataFrame
        exceli_np = exceli_df.to_numpy()  # \u8f6c\u6362\u4e3aNumPy\u6570\u7ec4
        # \u8f7d\u5165\u4e09\u8f74\u538b\u7f29\u6e90\u6570\u636e\uff0c\u83b7\u53d6\u6307\u5b9a\u76ee\u5f55\u4e0b\u6240\u6709\u6587\u4ef6\u7684\u4fe1\u606f
        dirPath, txtsNames, txtsXYs_df_dict = self.get_txtsDatas_df(dirPath='', dellines=10, has_row_names=False)
        axis_data0_dict = dict()  # \u521d\u59cb\u5316\u4e00\u4e2a\u5b57\u5178\u4ee5\u5b58\u50a8\u5904\u7406\u540e\u7684\u6570\u636e
        axis_data1_dict = dict()  # \u521d\u59cb\u5316\u4e00\u4e2a\u5b57\u5178\u4ee5\u5b58\u50a8\u5904\u7406\u540e\u7684\u6570\u636e
        # \u904d\u5386\u6bcf\u4e2a\u6587\u672c\u6587\u4ef6\u540d
        for txtiName in txtsNames:
            print(txtiName)
            txti_df = txtsXYs_df_dict[txtiName]  # \u83b7\u53d6\u5bf9\u5e94\u7684DataFrame
            txti_np = txti_df.to_numpy()  # \u8f6c\u6362\u4e3aNumPy\u6570\u7ec4
            # \u4f9d\u636e\u56f4\u538b\u7684\u6570\u636e\u6e05\u96f6
            indexi = np.where(txti_np[:, -1] < -60)[0][0]  # \u627e\u5230\u7b2c\u4e00\u4e2a\u5c0f\u4e8e-60MPa\u7684\u503c\u7684\u7d22\u5f15
            if indexi>=1:
                txti_np_1 = txti_np[indexi - 1, :]  # \u83b7\u53d6\u7b2c\u4e00\u4e2a\u5c0f\u4e8e-60MPa\u7684\u503c\u4e4b\u524d\u7684\u884c
                txti_np_2 = txti_np[indexi:, :]  # \u83b7\u53d6\u5c0f\u4e8e-60MPa\u7684\u6240\u6709\u884c
                txti_np_3 = txti_np_2 - txti_np_1  # \u8ba1\u7b97\u4fee\u6b63\u6570\u636e
            else:
                txti_np_1 = txti_np[indexi, :]  # \u83b7\u53d6\u7b2c\u4e00\u4e2a\u5c0f\u4e8e-60MPa\u7684\u503c\u4e4b\u524d\u7684\u884c
                txti_np_2 = txti_np[indexi+1:, :]  # \u83b7\u53d6\u5c0f\u4e8e-60MPa\u7684\u6240\u6709\u884c
                txti_np_3 = txti_np_2 - txti_np_1  # \u8ba1\u7b97\u4fee\u6b63\u6570\u636e
            
            # \u5c1d\u8bd5\u4eceExcel\u6570\u636e\u4e2d\u83b7\u53d6\u884c\u7d22\u5f15
            try:
                rowi_index = np.where(exceli_np[:, 0] == txtiName[:-4])[0][0]  # \u83b7\u53d6\u5b9e\u9a8c\u7ed3\u679c\u7f16\u53f7\u5bf9\u5e94\u7684\u884c\u7d22\u5f15
            except:
                raise ValueError("\u8868\u683c\u9996\u5217\u7f16\u53f7\u4e0e\u5b9e\u9a8c\u7ed3\u679c\u7f16\u53f7\u4e0d\u5339\u914d")  # \u5982\u679c\u672a\u627e\u5230\u5339\u914d\u503c\uff0c\u629b\u51fa\u5f02\u5e38
            
            # \u8ba1\u7b97\u4fee\u6b63\u7684\u8f74\u5411\u5e94\u529b\u3001\u8f74\u5411\u5e94\u53d8\u548c\u5f84\u5411\u5e94\u53d8
            axial_stress = txti_np_3[:, 3] * (-2.037)  # \u8ba1\u7b97\u8f74\u5411\u5e94\u529b
            axial_strain = txti_np_3[:, 2] * (-100) / exceli_np[rowi_index, 2]  # \u8ba1\u7b97\u8f74\u5411\u5e94\u53d8
            radial_strain = txti_np_3[:, 4] * (100) / (np.pi * exceli_np[rowi_index, 1])  # \u8ba1\u7b97\u5f84\u5411\u5e94\u53d8
            # \u7ec4\u5408\u5904\u7406\u540e\u7684\u6570\u636e\u4e3a\u6587\u672c\u8f93\u51fa
            txti_np = np.concatenate((axial_stress.reshape(-1, 1), 
                                      axial_strain.reshape(-1, 1), 
                                      radial_strain.reshape(-1, 1)), axis=1)
            # \u57fa\u4e8e\u8f74\u5411\u5e94\u529b\u7684\u6570\u636e\u518d\u6e05\u6d17
            indexi = np.where(txti_np[:,0]==0)[0][-1]
            txti_np = txti_np[indexi:,:]
            # \u57fa\u4e8e\u8f74\u5411\u5e94\u53d8\u7684\u6570\u636e\u518d\u6e05\u6d17---\u63d0\u53d6\u8f74\u5411\u5e94\u53d8\u548c\u8f74\u5411\u5e94\u529b\u6570\u636e
            # \u57fa\u4e8e\u5f84\u5411\u5e94\u53d8\u7684\u6570\u636e\u518d\u6e05\u6d17---\u63d0\u53d6\u5f84\u5411\u5e94\u53d8\u548c\u8f74\u5411\u5e94\u529b\u6570\u636e
            # \u6700\u7ec8\u6570\u636e\u5b58\u4e3a\u4e00\u6761\u7ebf
            axial_stress = txti_np[:, 0] # \u63d0\u53d6\u8f74\u5411\u5e94\u529b
            axial_strain = txti_np[:, 1]-min(txti_np[:, 1]) # \u63d0\u53d6\u8f74\u5411\u5e94\u53d8
            radial_strain = txti_np[:, 2]-max(txti_np[:, 2]) # \u63d0\u53d6\u5f84\u5411\u5e94\u53d8
            lie1 = np.concatenate((radial_strain[::-1], axial_strain), axis=0)
            lie2 = np.concatenate((axial_stress[::-1], axial_stress), axis=0)
            txti_np = np.concatenate((lie1.reshape(-1, 1), lie2.reshape(-1, 1)), axis=1)
            # \u5c06\u8ba1\u7b97\u7ed3\u679c\u5b58\u5165\u5b57\u5178
            axis_data0_dict[txtiName] = txti_np
            # \u4fdd\u5b58\u5904\u7406\u540e\u7684\u6570\u636e\u4e3a\u6587\u672c\u6587\u4ef6
            np.savetxt(f"{txtiName[:-4] + '.txt'}", txti_np, delimiter=',', fmt='%s')
            # \u8ba1\u7b97\u6297\u538b\u5f3a\u5ea6\u3001\u5f39\u6027\u6a21\u91cf\u548c\u6cca\u677e\u6bd4
            stress_max = max(axial_stress[100:]) # \u6700\u5927\u503c\u4e3a\u6297\u538b\u5f3a\u5ea6
            # https://blog.csdn.net/ch206265/article/details/106831273
            indexi_max = np.where(axial_stress==stress_max)[0][0]
            indices0 = np.where((axial_stress >= stress_max * 0.4) & 
                                (axial_stress <= stress_max * 0.6))[0]
            indices = indices0[np.where(indices0<indexi_max)[0]]
            lst1 = list()
            for i in range(len(indices)-1):
                if indices[i+1]-indices[i]<10:
                    lst1.append(indices[i])
                else:
                    break
            
            indices = np.array(indices)
            fig1, fit_infos1 = self.plot_fitting_lines(fig=None, fig_size = (175, 135), location=(3, 3, 1),
                                                       save_name=f"{txtiName[:-4]}-\u8f74\u5411\u5e94\u53d8-\u5e94\u529b(40%-60%)\u62df\u5408\u56fe", 
                                                       Xs0 = axial_strain[indices], Ys0 = axial_stress[indices],
                                                       fit_funcs = [self.axb_func],
                                                       labelsx = f"\u8f74\u5411\u5e94\u53d8", labelsy = "\u8f74\u5411\u5e94\u529b (MPa)")
            fig2, fit_infos2 = self.plot_fitting_lines(fig=None, fig_size = (175, 135), location=(3, 3, 1),
                                                       save_name=f"{txtiName[:-4]}-\u5f84\u5411\u5e94\u53d8-\u5e94\u529b(40%-60%)\u62df\u5408\u56fe", 
                                                       Xs0 = radial_strain[indices], Ys0 = axial_stress[indices],
                                                       fit_funcs = [self.axb_func],
                                                       labelsx = f"\u5f84\u5411\u5e94\u53d8", labelsy = "\u8f74\u5411\u5e94\u529b (MPa)")
            rock_E = fit_infos1[0][0]
            indexi = (np.abs(axial_stress - stress_max * 0.5)).argmin()
            stress_half = axial_stress[indexi]
            axial_strain1 = (stress_half-fit_infos1[0][1])/fit_infos1[0][0]
            radial_strain1 = (stress_half-fit_infos2[0][1])/fit_infos2[0][0]
            rock_v = abs(radial_strain1)/axial_strain1
            axis_data1_dict[txtiName] = np.array([stress_max, rock_E, rock_v])
        
        return axis_data0_dict, axis_data1_dict
    
    def cal_tensile_strength_for_brazilian_test(self):
        """\u8f7d\u5165\u5f85\u4fee\u6539\u7684excel\u6587\u4ef6\uff0c\u5e76\u8ba1\u7b97\u5df4\u897f\u5288\u88c2\u8bd5\u9a8c\u4e2d\u7684\u6297\u62c9\u5f3a\u5ea6\u3002
        \u53c2\u6570:
            - \u65e0
        \u8fd4\u56de:
            - list: \u5305\u542b\u6bcf\u4e2a\u5df4\u897f\u5288\u88c2\u8bd5\u9a8c\u7684\u6297\u62c9\u5f3a\u5ea6\u503c\u7684\u5217\u8868\u3002
        \u629b\u51fa:
            - FileNotFoundError: \u5982\u679c\u6307\u5b9a\u7684Excel\u6216\u6587\u672c\u6587\u4ef6\u8def\u5f84\u4e0d\u5b58\u5728\u3002
        \u793a\u4f8b:
            res_dict = self.cal_tensile_strength_for_brazilian_test()
        """
        def get_sigma_t(lst, diameter=25, thickness=12.5):
            """\u8ba1\u7b97\u7ed9\u5b9a\u5217\u8868\u7684 sigma_t \u503c\u3002------------------------------------------\u57fa\u4e8e\u5df4\u897f\u5288\u88c2\u529b\u6570\u636e\uff0c\u6c42\u62c9\u4f38\u7834\u574f\u5e94\u529b
            \u53c2\u6570:
                - lst (list): \u8f93\u5165\u5217\u8868\uff0c\u5305\u542b\u7528\u4e8e\u8ba1\u7b97 sigma_t \u7684\u6570\u503c\u3002kn
                - diameter (float, \u53ef\u9009): \u76f4\u5f84\uff0c\u9ed8\u8ba4\u4e3a 0.025\u3002\u7528\u4e8e\u8ba1\u7b97\u7684\u5e38\u6570\u3002mm
                - thickness (float, \u53ef\u9009): \u539a\u5ea6\uff0c\u9ed8\u8ba4\u4e3a 0.0125\u3002\u7528\u4e8e\u8ba1\u7b97\u7684\u5e38\u6570\u3002mm
            \u8fd4\u56de:
                - float: \u8ba1\u7b97\u5f97\u5230\u7684 sigma_t \u503c\uff0c\u57fa\u4e8e\u8f93\u5165\u5217\u8868\u7684\u6700\u5927\u503c\u3002MPa
            \u629b\u51fa:
                - ValueError: \u5982\u679c\u8f93\u5165\u5217\u8868\u4e3a\u7a7a\u3002
            \u793a\u4f8b:
                sigma_t_value = self.get_sigma_t(lst=[0.01, 0.02, 0.03])
                sigma_t_value = self.get_sigma_t(lst=[0.01, 0.02, 0.03], diameter=0.025, thickness=0.0125)
            """
            max_lst = max(lst)  # \u627e\u5230\u5217\u8868\u4e2d\u7684\u6700\u5927\u503c
            sigma_t = max_lst*1000 * 2 / np.pi / diameter / thickness  # \u8ba1\u7b97 sigma_t = max_lst*2.037 MPa
            return sigma_t  # \u8fd4\u56de\u8ba1\u7b97\u7684 sigma_t \u503c
        
        """==============\u9009\u62e9\u5e76\u8f7d\u5165\u542b\u6709\u8bd5\u4ef6\u76f4\u5f84\u548c\u9ad8\u5ea6\u4fe1\u606f\u7684excel\u6587\u4ef6=============="""
        # \u8f7d\u5165\u6307\u5b9a\u8def\u5f84\u7684Excel\u6587\u4ef6\uff0c\u8fd4\u56de\u6570\u636e\u5b57\u5178\uff0cvisible=True\u53ef\u9009\u53c2\u6570\u8868\u793a\u662f\u5426\u663e\u793aExcel\u754c\u9762
        exceli_data_dict = self.exceli2data_dict(exceli_path=r"", visible=True)    
        # \u83b7\u53d6\u7b2c\u4e00\u4e2asheet\u7684\u6570\u636e\u5e76\u8f6c\u6362\u4e3aNumPy\u6570\u7ec4
        exceliXYs_df = list(exceli_data_dict.values())[0] # \u9ed8\u8ba4\u9009\u62e9\u7b2c\u4e00\u4e2asheet
        exceliXYs_np = exceliXYs_df.to_numpy()
        """==========\u8f7d\u5165\u5df4\u897f\u5288\u88c2\u7684\u6e90\u6570\u636e\uff0c\u83b7\u53d6\u6307\u5b9a\u76ee\u5f55\u4e0b\u6240\u6709\u6587\u4ef6\u7684\u4fe1\u606f==========="""
        dirPath, txtsNames, txtsXYs_df_dict = self.get_txtsDatas_df(dirPath='', dellines=None, has_row_names=True)
        # \u521d\u59cb\u5316\u4e00\u4e2a\u5217\u8868\u7528\u4e8e\u5b58\u50a8\u6bcf\u4e2a\u5b9e\u9a8c\u7684\u6297\u62c9\u5f3a\u5ea6\u503c
        res_dict = dict()
        # \u904d\u5386\u6240\u6709\u6587\u672c\u6587\u4ef6\u540d\u79f0
        for txtiName in txtsNames:
            # \u5728Excel\u6570\u636e\u4e2d\u67e5\u627e\u4e0e\u5f53\u524d\u6587\u672c\u6587\u4ef6\u5bf9\u5e94\u7684\u884c\u7d22\u5f15
            rowi_index = np.where(exceliXYs_np[:, 0] == txtiName[:-4])[0][0]
            # \u83b7\u53d6\u5f53\u524d\u6587\u672c\u6587\u4ef6\u5bf9\u5e94\u7684\u6570\u503c\u6570\u636e
            txtiXYs_df = txtsXYs_df_dict[txtiName]  
            txtiXYs_np = txtiXYs_df.to_numpy()
            # \u8ba1\u7b97\u6297\u62c9\u5f3a\u5ea6\uff0c\u901a\u8fc7\u6307\u5b9a\u76f4\u5f84\u548c\u539a\u5ea6\u8fdb\u884c\u8ba1\u7b97
            sigma_t_value = get_sigma_t(lst=txtiXYs_np[:, 1], 
                                        diameter=exceliXYs_np[rowi_index, 1], 
                                        thickness=exceliXYs_np[rowi_index, 2])
            
            # \u5c06\u8ba1\u7b97\u5f97\u5230\u7684\u6297\u62c9\u5f3a\u5ea6\u503c\u6dfb\u52a0\u5230\u7ed3\u679c\u5217\u8868\u4e2d
            res_dict[txtiName]=sigma_t_value
        
        # \u8fd4\u56de\u6240\u6709\u8ba1\u7b97\u51fa\u7684\u6297\u62c9\u5f3a\u5ea6\u503c
        return res_dict
    
    def find_numbers_by_frequency(self, lst, frequencies=[2,]):
        """\u6839\u636e\u6307\u5b9a\u7684\u91cd\u590d\u6b21\u6570\u627e\u51fa\u5217\u8868\u4e2d\u7684\u6570\u5b57\u3002
        \u53c2\u6570:
            - lst (list): \u8981\u68c0\u67e5\u7684\u6570\u5b57\u5217\u8868\u3002
            - frequencies (list of int): \u611f\u5174\u8da3\u7684\u91cd\u590d\u6b21\u6570\u5217\u8868\u3002\u9ed8\u8ba4\u67e5\u627e\u91cd\u590d2\u6b21\u7684\u6570\u5b57
        \u8fd4\u56de:
            - list: \u4e00\u4e2a\u5305\u542b\u5728\u8f93\u5165\u5217\u8868\u4e2d\u51fa\u73b0\u6b21\u6570\u5728\u6307\u5b9a\u91cd\u590d\u6b21\u6570\u5217\u8868\u4e2d\u7684\u6570\u5b57\u7684\u5217\u8868\u3002
        \u793a\u4f8b\uff1a
            duplicated_numbers = self.find_numbers_by_frequency(lst, frequencies=2)
        """
        from collections import Counter
        if not frequencies:
            return []
        
        # \u7edf\u8ba1\u6bcf\u4e2a\u6570\u5b57\u51fa\u73b0\u7684\u6b21\u6570
        count = Counter(lst)
        # \u6536\u96c6\u51fa\u73b0\u6b21\u6570\u5728\u6307\u5b9a\u9891\u7387\u5217\u8868\u4e2d\u7684\u6570\u5b57
        duplicated_numbers = [number for number, freq in count.items() if freq in frequencies]
        return duplicated_numbers
    
    def del_negligible_XsYs(self, Xs0, Ys0, del_num=0):
        """\u6309\u4e09\u70b9\u89d2\u5ea6\u7b5b\u9009\u5e76\u5220\u9664\u4e00\u4e9b\u53ef\u5ffd\u7565\u7684\u70b9\u6570\u636e\u3002
        \u53c2\u6570:
            - Xs0 (np.ndarray): \u539f\u59cb\u70b9\u4e91\u7684X\u5750\u6807\u6570\u7ec4\u3002
            - Ys0 (np.ndarray): \u539f\u59cb\u70b9\u4e91\u7684Y\u5750\u6807\u6570\u7ec4\u3002
            - del_num (int, \u53ef\u9009): \u8981\u5220\u9664\u7684\u63a5\u8fd1\u96f6\u89d2\u5ea6\u7684\u6570\u91cf\uff0c\u9ed8\u8ba4\u4e3a0\uff0c\u8868\u793a\u4e0d\u5220\u9664\u4efb\u4f55\u70b9\u3002
        \u8fd4\u56de:
            - tuple: \u5305\u542b\u4e24\u4e2a\u5143\u7d20\u7684\u5143\u7ec4\uff1a
                    - Xs1 (np.ndarray): \u5904\u7406\u540e\u7684X\u5750\u6807\u6570\u7ec4\u3002
                    - Ys1 (np.ndarray): \u5904\u7406\u540e\u7684Y\u5750\u6807\u6570\u7ec4\u3002
        \u793a\u4f8b:
            Xs_filtered, Ys_filtered = self.del_negligible_XsYs(Xs0, Ys0, del_num=5)
        """
        def calculate_angle_between_vectors(v1, v2):
            """\u8ba1\u7b97\u4e24\u4e2a\u5411\u91cf\u4e4b\u95f4\u7684\u5939\u89d2\uff08\u4ee5\u5ea6\u4e3a\u5355\u4f4d\uff09\u3002
            \u53c2\u6570:
                - v1 (np.ndarray): \u7b2c\u4e00\u4e2a\u5411\u91cf\u3002
                - v2 (np.ndarray): \u7b2c\u4e8c\u4e2a\u5411\u91cf\u3002
            \u8fd4\u56de:
                - float: \u4e24\u4e2a\u5411\u91cf\u4e4b\u95f4\u7684\u5939\u89d2\uff0c\u5355\u4f4d\u4e3a\u5ea6\u3002
            """
            dot_product = np.dot(v1, v2)
            magnitude_v1 = np.linalg.norm(v1)
            magnitude_v2 = np.linalg.norm(v2)
            cos_theta = dot_product / (magnitude_v1 * magnitude_v2)
            theta = np.arccos(cos_theta)  # arccos\u8ba1\u7b97\u5f97\u5230\u7684\u662f\u5f27\u5ea6\u5236\u4e0b\u7684\u89d2\u5ea6
            return np.degrees(theta)  # \u5c06\u5f27\u5ea6\u8f6c\u6362\u4e3a\u5ea6\u6570
        
        def calculate_angles_from_three_points(x1, y1, x2, y2, x3, y3):
            """\u4ece\u4e09\u4e2a\u70b9\u7684\u5750\u6807\u4e2d\u8ba1\u7b97\u4e24\u4e24\u4e4b\u95f4\u7684\u5939\u89d2\u3002
            \u53c2\u6570:
                - x1, y1, x2, y2, x3, y3 (float): \u4e09\u4e2a\u70b9\u7684\u5750\u6807\u3002
            \u8fd4\u56de:
                - float: \u89d2BAC\u7684\u503c\uff08\u70b9A\u4e3a\u8d77\u70b9\uff09\u3002
            """
            v1 = np.array([x2 - x1, y2 - y1])  # \u5411\u91cfBA\u7684\u5750\u6807
            v2 = np.array([x3 - x2, y3 - y2])  # \u5411\u91cfBC\u7684\u5750\u6807
            angle_BAC = calculate_angle_between_vectors(v1, v2)  # \u8ba1\u7b97\u5939\u89d2
            return angle_BAC  # \u8fd4\u56deBAC\u7684\u5939\u89d2\u503c
        
        def get_closest_to_zero_indices(arr, n=5):
            """\u627e\u5230\u6570\u7ec4\u4e2d\u6700\u63a5\u8fd1\u96f6\u7684n\u4e2a\u5143\u7d20\u7684\u7d22\u5f15\u3002
            \u53c2\u6570:
                - arr (np.ndarray): \u8f93\u5165\u6570\u7ec4\u3002
                - n (int): \u8981\u67e5\u627e\u7684\u6700\u63a5\u8fd1\u96f6\u7684\u5143\u7d20\u6570\u91cf\uff0c\u9ed8\u8ba4\u4e3a5\u3002
            \u8fd4\u56de:
                - np.ndarray: \u6700\u63a5\u8fd1\u96f6\u7684n\u4e2a\u5143\u7d20\u7684\u7d22\u5f15\u3002
            """
            abs_values = np.abs(arr)  # \u8ba1\u7b97\u6bcf\u4e2a\u5143\u7d20\u8ddd\u79bb0\u7684\u7edd\u5bf9\u503c
            indices = np.argsort(abs_values)[:n]  # \u627e\u5230\u7edd\u5bf9\u503c\u6700\u5c0f\u7684n\u4e2a\u5143\u7d20\u7684\u7d22\u5f15
            if len(indices) < n:
                print("Warning: \u6570\u7ec4\u4e2d\u6ca1\u6709\u8db3\u591f\u7684\u63a5\u8fd10\u7684\u5143\u7d20\u4f4d\u7f6e\u6765\u83b7\u53d6\u6240\u6709\u6240\u9700\u76845\u4e2a\u7d22\u5f15\u3002")
                return indices  # \u8fd4\u56de\u6240\u6709\u627e\u5230\u7684\u7d22\u5f15
            else:
                return indices  # \u8fd4\u56de\u524dn\u4e2a\u7d22\u5f15
        
        # if del_num == 0:
        #     del_num = len(Xs0)-100
        
        if del_num == 0:
            Xs1, Ys1 = Xs0, Ys0
            # indices_list = get_closest_to_zero_indices(angles, n=0)  # \u5217\u51fa\u5404\u4e2a\u63a5\u8fd1\u96f6\u7684\u7d22\u5f15
        else:
            angles = list()  # \u5b58\u50a8\u6bcf\u4e09\u4e2a\u70b9\u5f62\u6210\u7684\u89d2\u5ea6
            for i in range(len(Xs0)-2):
                anglei = calculate_angles_from_three_points(Xs0[i+1], Ys0[i+1], 
                                                             Xs0[i], Ys0[i], 
                                                             Xs0[i+2], Ys0[i+2])  # \u8ba1\u7b97\u89d2\u5ea6
                angles.append(anglei)  # \u5c06\u8ba1\u7b97\u7684\u89d2\u5ea6\u6dfb\u52a0\u5230\u5217\u8868\u4e2d
            
            angles = np.insert(np.append(np.array(angles), 0.0), 0, 0.0) - 180  # \u8c03\u6574\u89d2\u5ea6\u503c
            indices_list = get_closest_to_zero_indices(angles, n=del_num)  # \u5217\u51fa\u63a5\u8fd1\u96f6\u7684\u7d22\u5f15
            # \u6839\u636e\u627e\u5230\u7684\u7d22\u5f15\u5220\u9664\u76f8\u5e94\u7684X\u548cY\u5750\u6807
            Xs1, Ys1 = np.delete(Xs0, indices_list), np.delete(Ys0, indices_list)
        
        return Xs1, Ys1  # \u8fd4\u56de\u5904\u7406\u540e\u7684X\u548cY\u5750\u6807\u6570\u7ec4
    
    def grid_xyz_to_points_xyz(self, grid_x, grid_y, grid_z):
        """\u5c06\u4e09\u7ef4\u7f51\u683c\u6570\u636e\u8f6c\u6362\u4e3a\u5750\u6807\u6570\u636e.
        \u53c2\u6570:
            - grid_x (numpy.ndarray): X \u5750\u6807\u7f51\u683c\u6570\u636e.
            - grid_y (numpy.ndarray): Y \u5750\u6807\u7f51\u683c\u6570\u636e.
            - grid_z (numpy.ndarray): Z \u5750\u6807\u7f51\u683c\u6570\u636e.
        \u8fd4\u56de:
            - points_xyz (numpy.ndarray): \u7531 X, Y, Z \u5750\u6807\u7ec4\u6210\u7684\u5750\u6807\u6570\u636e.
        \u793a\u4f8b\uff1a
            points_xyz = self.grid_xyz_to_points_xyz(grid_x=grid_x, grid_y=grid_y, grid_z=grid_z)
        """
        # \u5c06\u7f51\u683c\u6570\u636e\u8f6c\u6362\u4e3a\u4e00\u7ef4\u6570\u7ec4,\u5e76\u6dfb\u52a0\u65b0\u7ef4\u5ea6
        points_xs = grid_x.flatten()[:, np.newaxis]
        points_ys = grid_y.flatten()[:, np.newaxis]
        points_zs = grid_z.flatten()[:, np.newaxis]
        # \u5c06 X, Y, Z \u5750\u6807\u7ec4\u5408\u4e3a\u4e00\u4e2a\u4e8c\u7ef4\u6570\u7ec4
        points_xyz = np.hstack((points_xs, points_ys, points_zs))
        return points_xyz
    
    def grid_to_scatter(self, grid_coords, 
                        grid_values):
        """\u5c06\u4e8c\u7ef4\u6216\u4e09\u7ef4\u7f51\u683c\u6570\u636e\u8f6c\u6362\u4e3a\u6563\u70b9\u6570\u636e\u3002
        \u53c2\u6570:
            - grid_coords (list/tuple/numpy.ndarray): \u7f51\u683c\u5750\u6807, \u53ef\u4ee5\u662f\u4e8c\u7ef4(x, y)\u6216\u4e09\u7ef4(x, y, z)
            - grid_values (numpy.ndarray): \u7f51\u683c\u503c
        \u8fd4\u56de:
            - scatter_points (numpy.ndarray): \u6563\u70b9\u6570\u636e, \u5f62\u72b6\u4e3a(n, len(grid_coords)+1)
        \u793a\u4f8b\uff1a
            # \u4e8c\u7ef4\u7f51\u683c\u6570\u636e
                Xs, Ys = np.linspace(0, 10, 11), np.linspace(0, 10, 10)
                grid_z = np.random.rand(11, 10)
                scatter_points_2d = self.grid_to_scatter(grid_coords=(Xs, Ys), 
                                                         grid_values=grid_z)
                print(scatter_points_2d.shape)  # \u8f93\u51fa: (110, 3)
            # \u4e09\u7ef4\u7f51\u683c\u6570\u636e
                Xs, Ys, Zs = np.linspace(0, 10, 11), np.linspace(0, 10, 10), np.linspace(0, 10, 11)
                grid_values = np.random.rand(11, 10, 11)
                scatter_points_3d = self.grid_to_scatter(grid_coords=(Xs, Ys, Zs), 
                                                         grid_values=grid_values)
                print(scatter_points_3d.shape)  # \u8f93\u51fa: (1210, 4)
        """
        # \u83b7\u53d6\u7f51\u683c\u5750\u6807\u7684\u7ef4\u5ea6
        ndim = len(grid_coords)
        if ndim == 2:
            # \u4e8c\u7ef4\u7f51\u683c\u6570\u636e
            Xs, Ys = grid_coords
            grid_x, grid_y = np.meshgrid(Xs, Ys)
            """grid_x, grid_y = np.mgrid[0:1:100j, 0:1:200j]
                grid_x = array([[0. , 0. , 0. ],
                               [0.5, 0.5, 0.5],
                               [1. , 1. , 1. ]])
               grid_y = array([[0. , 0.5, 1. ],
                               [0. , 0.5, 1. ],
                               [0. , 0.5, 1. ]])
            """
            Xs, Ys, Zs = grid_x.flatten(), grid_y.flatten(), grid_values.flatten()
            scatter_points = np.column_stack((Xs, Ys, Zs))
        elif ndim == 3:
            # \u4e09\u7ef4\u7f51\u683c\u6570\u636e
            Xs, Ys, Zs = grid_coords
            grid_x, grid_y, grid_z = np.meshgrid(Xs, Ys, Zs)
            Xs, Ys, Zs, values = grid_x.flatten(), grid_y.flatten(), grid_z.flatten(), grid_values.flatten()
            scatter_points = np.column_stack((Xs, Ys, Zs, values))
        else:
            raise ValueError("grid_coords\u5fc5\u987b\u662f\u4e8c\u7ef4\u6216\u4e09\u7ef4\u6570\u7ec4")
        
        return scatter_points
    
    def scatter_to_grid_by_size(self, scatter_points, 
                                grid_size=20, 
                                method='linear'):
        """\u5c06\u6563\u70b9\u6570\u636e\u8f6c\u6362\u4e3a\u7f51\u683c\u6570\u636e\u3002
        \u53c2\u6570:
            - scatter_points (numpy.ndarray): \u6563\u70b9\u6570\u636e, \u5f62\u72b6\u4e3a(n, 2)\u3001(n, 3)\u6216(n, 4)
            - grid_size (int/tuple/list, optional): \u7f51\u683c\u5927\u5c0f, \u9ed8\u8ba4\u4e3a 20.
                - \u5982\u679c\u662fint, \u5219\u8868\u793a\u6b63\u65b9\u5f62\u7f51\u683c;
                - \u5982\u679c\u662ftuple/list, \u5219\u8868\u793a\u7f51\u683c\u7684\u5c3a\u5bf8.
            -method (str, optional): \u63d2\u503c\u65b9\u6cd5, \u53ef\u9009 'linear', 'nearest', 'cubic'. \u9ed8\u8ba4\u4e3a 'linear'.
        \u8fd4\u56de:
            - grid_coords (numpy.ndarray): \u7f51\u683c\u5750\u6807, \u5f62\u72b6\u4e3a(ndim, grid_size[0], grid_size[1], ...)
            - grid_values (numpy.ndarray): \u7f51\u683c\u503c, \u5f62\u72b6\u4e3a(grid_size[0], grid_size[1], ...)
        \u793a\u4f8b\uff1a
            # 1D \u6563\u70b9\u6570\u636e
                scatter_1d = np.random.rand(50, 2)
                grid_coords, grid_values = self.scatter_to_grid_by_size(scatter_1d,
                                                                        grid_size=20, 
                                                                        method='linear')
                print(grid_coords.shape, grid_values.shape)  # \u8f93\u51fa: (1, 20) (20,)
            # 2D \u6563\u70b9\u6570\u636e
                scatter_2d = np.random.rand(100, 3)
                grid_coords, grid_values = self.scatter_to_grid_by_size(scatter_points=scatter_2d,
                                                                        grid_size=(21,22), 
                                                                method='linear')
                print(grid_coords.shape, grid_values.shape)  # \u8f93\u51fa: (2, 21, 22) (21, 22)
            # 3D \u6563\u70b9\u6570\u636e
                scatter_3d = np.random.rand(100, 4)
                grid_coords, grid_values = self.scatter_to_grid_by_size(scatter_points=scatter_3d, 
                                                                        grid_size=(23, 24, 25))
                print(grid_coords.shape, grid_values.shape)  # \u8f93\u51fa: (3, 23, 24, 25) (23, 24, 25)
        """
        ndim = scatter_points.shape[1] - 1
        # \u63d0\u53d6\u6563\u70b9\u7684\u5750\u6807\u548c\u503c
        coords = scatter_points[:, :-1]
        values = scatter_points[:, -1]
        # \u81ea\u52a8\u8bbe\u7f6e\u7f51\u683c\u5750\u6807
        if isinstance(grid_size, int):
            grid_size = [grid_size] * ndim
        
        grid_ranges = [np.linspace(np.min(coords[:, i]), np.max(coords[:, i]), grid_size[i]) for i in range(ndim)]
        grid_coords = np.array(np.meshgrid(*grid_ranges, indexing='ij'))
        # \u4f7f\u7528 griddata \u8fdb\u884c\u63d2\u503c
        grid_values = scipy.interpolate.griddata(coords, values, tuple(c.ravel() for c in grid_coords), method=method)
        grid_values = grid_values.reshape(*[s for s in grid_coords.shape[1:]])
        """==========================\u5c06 nan \u503c\u66ff\u6362\u4e3a 0=========================="""
        grid_values = np.where(np.isnan(grid_values), 0, grid_values)
        return grid_coords, grid_values
    
    def scatter_to_grid_by_step(self, scatter_points, grid_step, method="linear", fill_value=0.0):
        """\u4e25\u683c\u4e00\u53e5\u8f93\u5165\u7684\u6b65\u957f\uff0c\u5c06\u6563\u70b9\u6570\u636e\u8f6c\u6362\u4e3a\u7f51\u683c\u6570\u636e\u3002
        \u53c2\u6570:
            - scatter_points (numpy.ndarray): \u6563\u70b9\u6570\u636e, \u5f62\u72b6\u4e3a(n, 2)\u3001(n, 3)\u6216(n, 4)
            - grid_step (numpy.ndarray/list/tuple): \u7f51\u683c\u95f4\u8ddd, \u5f62\u72b6\u4e3a(1,)\u3001(2,)\u6216(3,)
            - method (str, optional): \u63d2\u503c\u65b9\u6cd5, \u53ef\u9009 'linear', 'nearest', 'cubic'. \u9ed8\u8ba4\u4e3a 'linear'.
        \u8fd4\u56de:
            - grid_coords (numpy.ndarray): \u7f51\u683c\u5750\u6807, \u5f62\u72b6\u4e3a(ndim, grid_size_0, grid_size_1, ..., grid_size_ndim-1)
            - grid_values (numpy.ndarray): \u7f51\u683c\u503c, \u5f62\u72b6\u4e3a(grid_size_0, grid_size_1, ..., grid_size_ndim-1)
        \u793a\u4f8b\uff1a
            # 1D \u6563\u70b9\u6570\u636e
                scatter_1d = np.random.rand(50, 2)
                grid_coords, grid_values = self.scatter_to_grid_by_size(scatter_1d,
                                                                        grid_size=(0.1), 
                                                                        method='linear')
                print(grid_coords.shape, grid_values.shape)  # \u8f93\u51fa: (1, 20) (20,)
            # 2D \u6563\u70b9\u6570\u636e
                scatter_2d = np.random.rand(100, 3)
                grid_coords, grid_values = self.scatter_to_grid_by_size(scatter_points=scatter_2d,
                                                                        grid_size=(0.1, 0.2), 
                                                                        method='linear')
                print(grid_coords.shape, grid_values.shape)  # \u8f93\u51fa: (2, 21, 22) (21, 22)
                bbox3d, bbox3d_size = self.get_points3d_bbox3d(points3d_np=points23d_np)
                grid_coords, grid_values = self.scatter_to_grid_by_step(scatter_points=points23d_np,
                                                                        grid_step=(max(bbox3d_size[:2])/2048, max(bbox3d_size[:2])/2048), 
                                                                        method='linear')
            # 3D \u6563\u70b9\u6570\u636e
                scatter_3d = np.random.rand(100, 4)
                grid_coords, grid_values = self.scatter_to_grid_by_size(scatter_points=scatter_3d, 
                                                                        grid_size=(0.1, 0.2, 0.3))
                print(grid_coords.shape, grid_values.shape)  # \u8f93\u51fa: (3, 23, 24, 25) (23, 24, 25)
        """
        # 1. \u53c2\u6570\u6821\u9a8c
        ndim = scatter_points.shape[1] - 1
        if ndim not in (1, 2, 3):
            raise ValueError("\u4ec5\u652f\u63011D/2D/3D\u6570\u636e\uff0c\u8f93\u5165\u5f62\u72b6\u5e94\u4e3a(n,2)/(n,3)/(n,4)")
        
        grid_step = np.asarray(grid_step)
        if grid_step.shape != (ndim,):
            raise ValueError(f"grid_step \u5e94\u4e3a {ndim} \u7ef4\uff0c\u5f53\u524d\u5f62\u72b6 {grid_step.shape}")
        
        # 2. \u751f\u6210\u4e25\u683c\u6b65\u957f\u7684\u7f51\u683c
        coords = scatter_points[:, :-1]
        values = scatter_points[:, -1]
        grid_axes, grid_shapes = list(), list()
        for i in range(ndim):
            # \u8ba1\u7b97\u6269\u5c55\u540e\u7684\u7f51\u683c\u8fb9\u754c\uff08\u907f\u514d\u6570\u636e\u622a\u65ad\uff09
            c_min, c_max = np.min(coords[:, i]), np.max(coords[:, i])
            start = c_min - 0.5 * grid_step[i]  # \u5411\u5de6\u6269\u5c55\u534a\u6b65
            end = c_max + 0.5 * grid_step[i]    # \u5411\u53f3\u6269\u5c55\u534a\u6b65
            # \u751f\u6210\u4e25\u683c\u6b65\u957f\u7684\u5750\u6807\u8f74
            axis = np.arange(start, end + 1e-9, grid_step[i])  # +1e-9 \u907f\u514d\u6d6e\u70b9\u8bef\u5dee
            grid_axes.append(axis)
            grid_shapes.append(axis.size)
        
        # 3. \u6784\u5efa\u63d2\u503c\u7f51\u683c
        grid_mesh = np.meshgrid(*grid_axes, indexing="ij")
        grid_coords = np.stack(grid_mesh, axis=0)  # \u5f62\u72b6 (d, s0, s1, ...)
        grid_points = np.column_stack([g.ravel() for g in grid_mesh])
        # 4. \u6267\u884c\u63d2\u503c
        grid_values = scipy.interpolate.griddata(coords,
                                                 values,
                                                 grid_points,
                                                 method=method,
                                                 fill_value=fill_value).reshape(grid_shapes) # \u76f4\u63a5\u5904\u7406NaN
        return grid_coords, grid_values
    
    #%%===\u7ed8\u56fe\u8bbe\u7f6e
    def plot_setup_for_figi(self, figi=None, figi_size=(175, 90)):
        """\u7ed8\u56fe\u8bbe\u7f6e\uff0c\u5305\u62ec\u5b57\u4f53\u3001\u753b\u5e03\u5927\u5c0f\u7b49\u3002
        \u53c2\u6570:
            - figi (matplotlib.figure.Figure, \u53ef\u9009): \u73b0\u6709\u7684\u56fe\u50cf\u5bf9\u8c61\u3002\u5982\u679c\u4e3aNone\uff0c\u5219\u521b\u5efa\u4e00\u4e2a\u65b0\u7684\u56fe\u50cf\u5bf9\u8c61\u3002
            - figi_size (tuple): \u5305\u542b\u4e24\u4e2a\u6574\u6570\u7684\u5143\u7ec4\uff0c\u5206\u522b\u8868\u793a\u56fe\u50cf\u7684\u5bbd\u5ea6\uff08\u82f1\u5bf8\uff09\u548c\u9ad8\u5ea6\uff08\u82f1\u5bf8\uff09\u3002
        \u8fd4\u56de:
            - fig (matplotlib.figure.Figure): \u8bbe\u7f6e\u597d\u7684\u56fe\u50cf\u5bf9\u8c61\u3002
        \u793a\u4f8b:
            fig = self.plot_setup_for_figi(figi=None, figi_size=(120, 90))  # \u521b\u5efa\u4e00\u4e2a\u5bbd120\u82f1\u5bf8\u3001\u9ad890\u82f1\u5bf8\u7684\u56fe\u50cf
            fig = self.plot_setup_for_figi(figi=None, figi_size=(135, 100)) # \u521b\u5efa\u4e00\u4e2a\u5bbd135\u82f1\u5bf8\u3001\u9ad8100\u82f1\u5bf8\u7684\u56fe\u50cf
            fig = self.plot_setup_for_figi(figi=None, figi_size=(175, 90))  # \u521b\u5efa\u4e00\u4e2a\u5bbd175\u82f1\u5bf8\u3001\u9ad890\u82f1\u5bf8\u7684\u56fe\u50cf
        """
        if figi==None:
            # \u8f6c\u6362\u4e3a\u6807\u51c6\u82f1\u5bf8\u5c3a\u5bf8
            mm_to_inch = 0.0393701 
            plt.rcParams["figure.figsize"] = (figi_size[0]*mm_to_inch, 
                                              figi_size[1]*mm_to_inch)
            # \u8bbe\u7f6e\u5b57\u4f53\u6837\u5f0f
            mplt.rc("pdf", fonttype = 42) # \u8bbe\u7f6ePDF\u5b57\u4f53\u7c7b\u578b
            mplt.rcParams['font.size'] = str(8) # \u8bbe\u7f6e\u5b57\u4f53\u5927\u5c0f
            mplt.rcParams['font.style'] = 'normal' # \u8bbe\u7f6e\u5b57\u4f53\u98ce\u683c\u4e3a\u6b63\u5e38
            mplt.rcParams['font.family'] = 'sans-serif' # \u8bbe\u7f6e\u5b57\u4f53\u5bb6\u65cf\u4e3a\u65e0\u886c\u7ebf
            mplt.rcParams['font.sans-serif'] = 'Arial' # \u8bbe\u7f6e\u65e0\u886c\u7ebf\u5b57\u4f53\u4e3aArial
            plt.rcParams['font.sans-serif'] = ['SimHei']  # \u8bbe\u7f6e\u4e2d\u6587\u652f\u6301 # \u7528\u6765\u6b63\u5e38\u663e\u793a\u4e2d\u6587\u6807\u7b7e
            plt.rcParams['axes.unicode_minus'] = False  # \u7528\u6765\u6b63\u5e38\u663e\u793a\u8d1f\u53f7
            plt.rcParams["patch.force_edgecolor"] = False # \u8bbe\u7f6e\u76f4\u65b9\u56fe\u8fb9\u6846 # \u53d6\u6d88\u76f4\u65b9\u56fe\u7684\u8fb9\u6846\u5f3a\u5236\u989c\u8272
            # \u8bbe\u7f6e\u56fe\u50cf\u63d2\u503c\u548c\u91cd\u91c7\u6837
            plt.rcParams['image.resample'] = False # \u7981\u7528\u56fe\u50cf\u91cd\u91c7\u6837
            plt.rcParams['image.interpolation'] = 'nearest' # \u4f7f\u7528\u6700\u8fd1\u90bb\u63d2\u503c
            # print(f"\u521b\u5efa\u56fe\u50cf\u5bf9\u8c61")
            figi = plt.figure()
        
        return figi
    
    def plot_setup_for_subplots(self, figi=None, figi_size=(175, 90), subplots_mn=(2, 3)):
            """\u667a\u80fd\u7ed8\u56fe\u8bbe\u7f6e\uff0c\u4fdd\u8bc1\u5b50\u56fe\u5c3a\u5bf8\u4e00\u81f4\u6027\u3002
            \u53c2\u6570:
                - figi (matplotlib.figure.Figure, \u53ef\u9009): \u7ed9\u5b9a\u7684\u753b\u5e03\u3002\u5982\u679c\u4e3aNone\uff0c\u5219\u65b0\u521b\u5efa\u4e00\u4e2a\u753b\u5e03\u3002
                - figi_size (tuple): \u603b\u753b\u5e03\u7269\u7406\u5c3a\u5bf8 (\u5bbd, \u9ad8)\uff0c\u5355\u4f4d\uff1a\u6beb\u7c73\u3002
                - subplots_mn (tuple): \u5b50\u56fe\u884c\u5217\u5e03\u5c40 (rows, cols)\uff0c\u7528\u4e8e\u786e\u5b9a\u5b50\u56fe\u7684\u6392\u5217\u65b9\u5f0f\u3002
            \u8fd4\u56de:
                - figi (matplotlib.figure.Figure): \u914d\u7f6e\u597d\u7684\u753b\u5e03\u5bf9\u8c61\u3002
            \u793a\u4f8b:
                # 6\u5b50\u56fe\u5e03\u5c40 (2\u884c3\u5217)
                fig = self.plot_setup_for_subplots(subplots_mn=(2,3))
                fig = self.plot_setup_for_subplots(figi=None, figi_size=(175, 90), subplots_mn=(2, 3))
                # \u5355\u5b50\u56fe\u5e03\u5c40
                fig = self.plot_setup_for_subplots(subplots_mn=(1,1))
            """
            # \u6beb\u7c73\u8f6c\u82f1\u5bf8\u6362\u7b97\u56e0\u5b50
            mm_to_inch = 0.0393701
            # \u8ba1\u7b97\u5355\u4e2a\u5b50\u56fe\u7684\u7406\u8bba\u5c3a\u5bf8
            base_width_per_sub = figi_size[0] / subplots_mn[1]  # \u6bcf\u4e2a\u5b50\u56fe\u7684\u5bbd\u5ea6
            base_height_per_sub = figi_size[1] / subplots_mn[0]  # \u6bcf\u4e2a\u5b50\u56fe\u7684\u9ad8\u5ea6
            # \u52a8\u6001\u8c03\u6574\u603b\u753b\u5e03\u5c3a\u5bf8\uff08\u5305\u62ec\u95f4\u8ddd\u8865\u507f\uff09
            effective_width = base_width_per_sub * subplots_mn[1] * 1.15  # \u589e\u52a015%\u8865\u507f\u5217\u95f4\u8ddd
            effective_height = base_height_per_sub * subplots_mn[0] * 1.2 # \u589e\u52a020%\u8865\u507f\u884c\u95f4\u8ddd
            # \u8f6c\u6362\u4e3a\u82f1\u5bf8\uff0c\u521b\u5efa\u5408\u9002\u7684\u753b\u5e03\u5c3a\u5bf8
            figsize = (effective_width * mm_to_inch, effective_height * mm_to_inch)
            if figi is None:
                # \u5982\u679c\u6ca1\u6709\u4f20\u5165\u73b0\u6709\u753b\u5e03\uff0c\u5219\u521b\u5efa\u4e00\u4e2a\u65b0\u7684\u753b\u5e03
                figi = plt.figure(figsize=figsize)
                # \u914d\u7f6e\u5b57\u4f53\u53ca\u6837\u5f0f
                plt.rcParams.update({'font.size': 8,
                                     'font.family': 'sans-serif',
                                     'font.sans-serif': ['SimHei', 'Arial'],
                                     'axes.unicode_minus': False,
                                     'pdf.fonttype': 42,
                                     'figure.constrained_layout.use': True,  # \u542f\u7528\u81ea\u52a8\u5e03\u5c40
                                     'figure.constrained_layout.h_pad': 0.1, # \u6c34\u5e73\u95f4\u8ddd\u5360\u6bd4
                                     'figure.constrained_layout.w_pad': 0.1})  # \u5782\u76f4\u95f4\u8ddd\u5360\u6bd4
            
            # \u5f3a\u5236\u66f4\u65b0\u753b\u5e03\u5c3a\u5bf8\uff0c\u786e\u4fdd\u4e00\u81f4\u6027
            figi.set_size_inches(figsize)
            figi.set_constrained_layout_pads(w_pad=0.1, h_pad=0.1)
            return figi
    
    def plot_show_save(self, save_name='test_plot', 
                       save_dpi=300, show_time=4):
        """\u4fdd\u5b58\u5f53\u524d\u56fe\u5f62\u4e3a PNG \u548c PDF \u6587\u4ef6\uff0c\u5e76\u5728\u7279\u5b9a\u65f6\u95f4\u5185\u663e\u793a\u56fe\u5f62\u3002
        \u53c2\u6570:
            - save_name (str): \u56fe\u5f62\u7684\u6807\u9898\uff0c\u7528\u4e8e\u6587\u4ef6\u540d\u3002
            - dpi (int): \u56fe\u50cf\u7684\u5206\u8fa8\u7387\uff0c\u9ed8\u8ba4\u4e3a 300\u3002
            - show_time (int): \u663e\u793a\u56fe\u5f62\u7684\u65f6\u95f4\uff08\u79d2\uff09\uff0c\u9ed8\u8ba4\u4e3a 4 \u79d2\u3002
        \u793a\u4f8b\uff1a
            self.plot_show_save(save_name='test_plot', 
                                save_dpi=300, show_time=4)
        """
        if save_name and show_time>0: # ------------------------------------------------\u6279\u91cf\u7ed8\u5236\u56fe\u5f62
            plt.ion()  # \u5f00\u542f\u4ea4\u4e92\u6a21\u5f0f\uff0c\u4f7f\u5f97\u56fe\u5f62\u53ef\u4ee5\u5728 pause \u65f6\u66f4\u65b0
            plt.pause(show_time)  # \u6682\u505c\u6307\u5b9a\u7684\u65f6\u95f4\u4ee5\u5c55\u793a\u56fe\u5f62
            plt.savefig(f"{save_name}.pdf")
            plt.savefig(f"{save_name}.png", dpi=save_dpi, bbox_inches='tight')
            plt.close('all')  # \u5173\u95ed\u6240\u6709\u56fe\u5f62\u7a97\u53e3\uff0c\u4ee5\u91ca\u653e\u5185\u5b58\u8d44\u6e90\u5e76\u6e05\u7406\u73af\u5883
        else:
            plt.show() # \u76f4\u63a5\u663e\u793a\u56fe\u50cf-------------------------------------------\u7ed8\u5236\u5355\u4e00\u56fe\u5f62
            plt.savefig(f"{save_name}.pdf")
            plt.savefig(f"{save_name}.png", dpi=save_dpi, bbox_inches='tight')
    
    #%%===\u56fe\u5f62\u7ed8\u5236
    #%%%===\u6570\u636e\u56fe
    def plot_pie2d(self, fig=None, fig_size=(175, 90), location=(2, 3, 1), 
                   save_name="\u4e8c\u7ef4\u997c\u56fe", 
                   Xs=[28.5, 11.9, 82.27, 22.79], 
                   XLabels=['\u77f3\u6cb9', '\u5929\u7136\u6c14', '\u7164\u70ad', '\u975e\u5316\u77f3\u80fd\u6e90'], 
                   distance=0.01):
        """\u7ed8\u5236\u997c\u56fe
           frameon\u53c2\u6570\uff1ahttps://blog.csdn.net/nankai0912678/article/details/109520614
        \u53c2\u6570:
            - XLabels (list): \u6bcf\u4e2a\u6247\u5f62\u4ee3\u8868\u7684\u540d\u79f0
            - Xs (list): \u6bcf\u4e2a\u6247\u5f62\u4ee3\u8868\u7684\u6570\u503c,\u5f71\u54cd\u5404\u4e2a\u6247\u5f62\u7684\u9762\u79ef
            - distance (float): \u6bcf\u4e2a\u6247\u5f62\u9876\u70b9\u504f\u79bb\u5706\u5fc3\u7684\u8ddd\u79bb,\u8d8a\u5927\u8d8a\u79bb\u6563
        \u793a\u4f8b:
            figi_pie2d = self.plot_pie2d(fig=None, fig_size=(175, 90), location=(2, 3, 1), 
                                         save_name="\u997c\u56fe", 
                                         Xs=[28.5, 11.9, 82.27, 22.79], 
                                         XLabels=['\u77f3\u6cb9', '\u5929\u7136\u6c14', '\u7164\u70ad', '\u975e\u5316\u77f3\u80fd\u6e90'], 
                                         distance=0.01)
        """
        # \u8bbe\u7f6e\u753b\u5e03\u5c3a\u5bf8\u53ca\u7ed8\u56fe\u4f4d\u7f6e
        fig = self.plot_setup_for_figi(figi=fig, figi_size=fig_size)
        # fig = self.plot_setup_for_subplots(figi=fig, 
        #                                    figi_size=fig_size, 
        #                                    subplots_mn=location)
        axi = fig.add_subplot(*location)
        # \u8bbe\u7f6ex\u8f74\u548cy\u8f74\u7684\u523b\u5ea6\u5b57\u4f53\u5927\u5c0f\u4e3a8
        axi.tick_params(axis='both', which='major', labelsize=8)
        # \u83b7\u53d6\u6807\u7b7e\u6570\u91cf
        length = len(XLabels)
        # \u8bbe\u7f6e\u989c\u8272
        colors_list = ['red', 'yellowgreen', 'lightskyblue', 'yellow', 
                       'purple', 'pink', 'peachpuff', 'orange', '#FF6B6B', 
                       '#4ECDC4', '#FF9F43', '#A56CC1', '#6C5B7B']
        # colors_list = plt.cm.tab10.colors  # \u4f7f\u7528matplotlib\u9ed8\u8ba410\u8272\u5faa\u73af
        # colors_list = ['#F27873', '#468BCA', '#008A45',
        #                '#FFD373', '#B384BA', '#5F5F5E',
        #                '#80C5A2', '#7DD276', '#D9C2DD',]
        # colors_list = ['#FF0000', '#00FF00', '#0000FF', '#FFFF00',
        #                '#FF00FF', '#00FFFF', '#FF8000', '#8000FF',
        #                '#008000', '#FF0080', '#00FF80', '#80FF00',
        #                '#FF8000', '#800000', '#008080', '#FFFFFF']
        # \u8bbe\u7f6e\u6247\u5f62\u504f\u79bb\u5706\u5fc3\u7684\u8ddd\u79bb
        explode = tuple([distance for _ in range(length)])
        # \u7ed8\u5236\u997c\u56fe
        patches, text1, text2 = plt.pie(Xs,
                                        explode=explode,
                                        labels=XLabels,
                                        colors=colors_list,
                                        labeldistance=1.2,  # \u56fe\u4f8b\u8ddd\u5706\u5fc3\u534a\u5f84\u500d\u8ddd\u79bb
                                        autopct='%3.2f%%',  # \u6570\u503c\u4fdd\u7559\u56fa\u5b9a\u5c0f\u6570\u4f4d
                                        shadow=False,  # \u65e0\u9634\u5f71\u8bbe\u7f6e
                                        startangle=90,  # \u9006\u65f6\u9488\u8d77\u59cb\u89d2\u5ea6\u8bbe\u7f6e
                                        pctdistance=0.6, # \u6570\u503c\u8ddd\u5706\u5fc3\u534a\u5f84\u500d\u6570\u8ddd\u79bb
                                        textprops={'fontsize': 8},
                                        )  
        # \u6dfb\u52a0\u56fe\u4f8b
        fig.legends.clear()
        fig.legend(loc='lower center', labels=XLabels, 
                   ncol=6, frameon=True)
        # \u8c03\u6574\u56fe\u50cf\u95f4\u8ddd
        fig.tight_layout()
        # \u663e\u793a\u65f6\u95f4\u3001\u4fdd\u5b58\u8bbe\u7f6e
        self.plot_show_save(save_name=save_name, 
                            save_dpi=None, show_time=0)
        return fig
    
    def plot_pie3d(self, fig=None, fig_size=(175, 90), location=(2, 3, 1), 
                   save_name="\u4e09\u7ef4\u997c\u56fe", 
                   Xs=[28.5, 11.9, 82.27, 22.79], 
                   XLabels=['\u77f3\u6cb9', '\u5929\u7136\u6c14', '\u7164\u70ad', '\u975e\u5316\u77f3\u80fd\u6e90'], 
                   distance=0.01):
        """\u7ed8\u5236\u997c\u56fe
           frameon\u53c2\u6570\uff1ahttps://blog.csdn.net/nankai0912678/article/details/109520614
        \u53c2\u6570:
            - XLabels (list): \u6bcf\u4e2a\u6247\u5f62\u4ee3\u8868\u7684\u540d\u79f0
            - Xs (list): \u6bcf\u4e2a\u6247\u5f62\u4ee3\u8868\u7684\u6570\u503c,\u5f71\u54cd\u5404\u4e2a\u6247\u5f62\u7684\u9762\u79ef
            - distance (float): \u6bcf\u4e2a\u6247\u5f62\u9876\u70b9\u504f\u79bb\u5706\u5fc3\u7684\u8ddd\u79bb,\u8d8a\u5927\u8d8a\u79bb\u6563
        \u793a\u4f8b:
            figi_pie3d = self.plot_pie3d(fig=None, fig_size=(175, 90), location=(2, 3, 1), 
                                         save_name="\u997c\u56fe", 
                                         Xs=[28.5, 11.9, 82.27, 22.79], 
                                         XLabels=['\u77f3\u6cb9', '\u5929\u7136\u6c14', '\u7164\u70ad', '\u975e\u5316\u77f3\u80fd\u6e90'], 
                                         distance=0.01)
        """
        # \u4ece\u5927\u5230\u5c0f\u6392\u5e8f
        # sorted_Xs = sorted(list(Xs), reverse=True)
        # \u5c06\u4e24\u4e2a\u5217\u8868\u914d\u5bf9\uff0c\u5e76\u6839\u636e sorted_list1 \u7684\u987a\u5e8f\u8fdb\u884c\u6392\u5e8f
        sorted_pairs = sorted(zip(Xs, XLabels), key=lambda x: x[0], reverse=True)
        sorted_Xs, sorted_XLabels = zip(*sorted_pairs)
        Xs, XLabels = sorted_Xs, sorted_XLabels
        from mpl_toolkits.mplot3d.art3d import Poly3DCollection
        # \u8bbe\u7f6e\u753b\u5e03\u5c3a\u5bf8\u53ca\u7ed8\u56fe\u4f4d\u7f6e
        fig = self.plot_setup_for_figi(figi=fig, figi_size=fig_size)
        # fig = self.plot_setup_for_subplots(figi=fig, 
        #                                    figi_size=fig_size, 
        #                                    subplots_mn=location)
        axi = fig.add_subplot(*location, projection='3d')
        # \u8bbe\u7f6ex\u8f74\u548cy\u8f74\u7684\u523b\u5ea6\u5b57\u4f53\u5927\u5c0f\u4e3a8
        axi.tick_params(axis='both', which='major', labelsize=8)
        # \u8bbe\u7f6e\u989c\u8272
        # colors = cm.coolwarm(np.linspace(0, 1, len(labels)))  # \u4f7f\u7528viridis\u8272\u56fe
        colors_list = ['red', 'yellowgreen', 'lightskyblue', 'yellow', 
                       'purple', 'pink', 'peachpuff', 'orange', '#FF6B6B', 
                       '#4ECDC4', '#FF9F43', '#A56CC1', '#6C5B7B']
        heights = [i/max(Xs) for i in Xs] # \u5404\u90e8\u5206\u9ad8\u5ea6
        # \u7ed8\u52363D\u997c\u56fe
        for i, (size, label, color, height) in enumerate(zip(Xs, XLabels, colors_list, heights)):
            # \u8ba1\u7b97\u89d2\u5ea6\u8303\u56f4
            start_angle = sum(Xs[:i]) / sum(Xs) * 2 * np.pi
            end_angle = sum(Xs[:i+1]) / sum(Xs) * 2 * np.pi
            angles = np.linspace(start_angle, end_angle, 50)
            # \u7ed8\u5236\u4fa7\u9762
            x = np.cos(angles)
            y = np.sin(angles)
            z_bottom = np.zeros_like(angles)
            z_top = np.ones_like(angles)*height
            # \u9876\u90e8\u548c\u5e95\u90e8\u591a\u8fb9\u5f62\u586b\u5145
            x0 = np.append(np.append(x, 0), x[0]) # \u6dfb\u52a0\u539f\u70b9\u5e76\u9996\u5c3e\u76f8\u8fde
            y0 = np.append(np.append(y, 0), y[0]) # \u6dfb\u52a0\u539f\u70b9\u5e76\u9996\u5c3e\u76f8\u8fde
            z_bottom = np.append(np.append(z_bottom, 0), z_bottom[0]) # \u6dfb\u52a0\u539f\u70b9\u5e76\u9996\u5c3e\u76f8\u8fde
            z_top = np.append(np.append(z_top, height), z_top[0]) # \u6dfb\u52a0\u539f\u70b9\u5e76\u9996\u5c3e\u76f8\u8fde
            top_polygon = Poly3DCollection([list(zip(x0, y0, z_top))], 
                                           alpha=1, 
                                           facecolors=color, 
                                           edgecolor='k', 
                                           linewidth=1, 
                                           zorder=i+10)
            bottom_polygon = Poly3DCollection([list(zip(x0, y0, z_bottom))], 
                                              alpha=1, 
                                              facecolors=color, 
                                              linewidth=1,
                                              zorder=i*2+10)
            axi.add_collection3d(top_polygon)
            axi.add_collection3d(bottom_polygon)
            # \u4fa7\u9762\u591a\u8fb9\u5f62\u586b\u5145
            axi.fill_between(x0, y0, 0, x0, y0, height, facecolor=color, alpha=1)
            axi.fill_between(x0, y0, 0, x0, y0, height, facecolor=color, alpha=1)
            # \u6dfb\u52a0\u7ebf\u6761\u663e\u793a\u589e\u52a0\u7acb\u4f53\u611f\u548c\u533a\u5206\u5ea6
            axi.plot(x0, y0, z_bottom, color="w", linewidth=1, zorder=5)
            axi.plot(x0, y0, z_top, color="w", linewidth=1, zorder=20)
            axi.plot([0,0], 
                    [0,0], 
                    [0,height], color="w", linewidth=1, zorder=20)
            axi.plot([x[0],x[0]], 
                    [y[0],y[0]], 
                    [0,height], color="w", linewidth=1, zorder=20)
            axi.plot([x[-1],x[-1]], 
                    [y[-1],y[-1]], 
                    [0,height], color="w", linewidth=1, zorder=20)
            # \u6dfb\u52a0\u6807\u7b7e
            mid_angle = (start_angle + end_angle) / 2
            axi.text(0.7 * np.cos(mid_angle), # 1.2 * np.cos(mid_angle)
                    0.7 * np.sin(mid_angle), # 1.2 * np.sin(mid_angle)
                    height, f'{label}\n{size}%',
                    ha='center', va='center', 
                    zorder=20) #  center ; 'top', 'bottom', 'center', 'baseline', 'center_baseline'
        
        # \u8bbe\u7f6e\u89c6\u89d2\u548c\u6807\u9898
        axi.view_init(elev=10, azim=-55)
        axi.set_axis_off()
        # \u6dfb\u52a0\u56fe\u4f8b
        fig.legends.clear()
        fig.legend(loc='lower center', labels=XLabels, 
                   ncol=6, frameon=True)
        fig.tight_layout()
        # \u663e\u793a\u65f6\u95f4\u3001\u4fdd\u5b58\u8bbe\u7f6e
        self.plot_show_save(save_name=save_name, 
                            save_dpi=None, show_time=0)
        return fig
    
    def plot_boxplot(self, fig=None, fig_size=(175, 90), location=(2, 3, 1), 
                     save_name="\u7bb1\u7ebf\u56fe", 
                     groups=[[0.4978, 0.5764, 0.5073, 0.5609],
                             [0.5996, 0.65, 0.6251, 0.6473],
                             [0.6015, 0.687, 0.6237, 0.6761],
                             [0.5918, 0.6999, 0.6343, 0.6947],
                             [0.577, 0.6932, 0.6593, 0.7036],
                             [0.5637, 0.7161, 0.6683, 0.697]], 
                     labels=['A', 'B', 'C', 'D', 'E', 'F'], 
                     labelsx='x', labelsy='y'):
        """\u7ed8\u5236\u7bb1\u7ebf\u56fe
            https://blog.csdn.net/weixin_44052055/article/details/121442449
            https://mp.weixin.qq.com/s/jcgGVAKR5EcsX0OMbdPtFQ
        \u53c2\u6570:
            - XLabels (list): x\u8f74\u6807\u7b7e\u5217\u8868
            - Xs (list): y\u8f74\u6570\u503c\u5217\u8868
            - labelsx (str): x\u8f74\u6807\u7b7e\u540d\u79f0
            - labelsy (str): y\u8f74\u6807\u7b7e\u540d\u79f0
        \u793a\u4f8b:
            plot_boxplot = self.plot_boxplot(fig=None, fig_size=(175, 90), location=(2, 3, 1), 
                                             save_name="\u7bb1\u7ebf\u56fe", 
                                             groups=[[0.4978, 0.5764, 0.5073, 0.5609],
                                                     [0.5996, 0.65, 0.6251, 0.6473],
                                                     [0.6015, 0.687, 0.6237, 0.6761],
                                                    [0.5918, 0.6999, 0.6343, 0.6947],
                                                    [0.577, 0.6932, 0.6593, 0.7036],
                                                    [0.5637, 0.7161, 0.6683, 0.697]], 
                                             labels=['A', 'B', 'C', 'D', 'E', 'F'], 
                                             labelsx='x', labelsy='y')
        """
        def create_drug_data_from_groups(groups, labels, labelsx, labelsy):
            """\u521b\u5efa\u5305\u542b\u591a\u4e2a\u836f\u7269\u7ec4\u7684\u6570\u636e\u6846\uff0c\u76f4\u63a5\u4f7f\u7528\u836f\u7269\u7ec4\u6570\u636e\u3002
            \u53c2\u6570:
                - groups: \u836f\u7269\u7ec4\u6570\u636e\uff0c\u4f8b\u5982 [group_a, group_b, group_c, group_d]\u3002
                - labels: \u836f\u7269\u7ec4\u7684\u6807\u7b7e\uff0c\u4f8b\u5982 ["A", "B", "C", "D"]\u3002
                - labelsx\uff1a\u836f\u7269\u7ec4\u6807\u7b7e\u7684\u7ec4\u540d
                - labelsy\uff1a\u836f\u7269\u7ec4\u6570\u636e\u7684\u7ec4\u540d
            \u8fd4\u56de\uff1a
                \u5305\u542b\u591a\u4e2a\u836f\u7269\u7ec4\u7684\u6570\u636e\u6846\u3002
            \u793a\u4f8b\uff1a
            data_df = create_drug_data_from_groups(groups=[[0.4978, 0.5764, 0.5073, 0.5609],
                                                           [0.5996, 0.65, 0.6251, 0.6473],
                                                           [0.6015, 0.687, 0.6237, 0.6761],
                                                           [0.5918, 0.6999, 0.6343, 0.6947],
                                                           [0.577, 0.6932, 0.6593, 0.7036],
                                                           [0.5637, 0.7161, 0.6683, 0.697]], 
                                                   labels=['A', 'B', 'C', 'D', 'E', 'F'], 
                                                   labelsx='x', labelsy='y')
            """
            n_samples = len(groups[0])
            reaction_time = np.concatenate(groups)
            group = np.array(np.concatenate([[label] * n_samples for label in labels])).astype(str)
            data_df = pd.DataFrame({labelsy: reaction_time,
                                    labelsx: group})
            return data_df
        
        data_df = create_drug_data_from_groups(groups=groups, 
                                            labels=labels, 
                                            labelsx=labelsx, labelsy=labelsy)
        # \u8bbe\u7f6e\u753b\u5e03\u5c3a\u5bf8\u53ca\u7ed8\u56fe\u4f4d\u7f6e
        fig = self.plot_setup_for_figi(figi=fig, figi_size=fig_size)
        # fig = self.plot_setup_for_subplots(figi=fig, 
        #                                    figi_size=fig_size, 
        #                                    subplots_mn=location)
        axi = fig.add_subplot(*location)
        # \u8bbe\u7f6ex\u8f74\u548cy\u8f74\u7684\u523b\u5ea6\u5b57\u4f53\u5927\u5c0f\u4e3a8
        axi.tick_params(axis='both', which='major', labelsize=8)
        # \u8bbe\u7f6e\u989c\u8272
        colors_list = ['red', 'yellowgreen', 'lightskyblue', 'yellow', 
                       'purple', 'pink', 'peachpuff', 'orange', '#FF6B6B', 
                       '#4ECDC4', '#FF9F43', '#A56CC1', '#6C5B7B']
        # \u7ed8\u5236\u7bb1\u7ebf\u56fe
        sns.boxplot(x=labelsx, y=labelsy, 
                    data=data_df, palette="Set2", width=0.5)
        sns.stripplot(x=labelsx, y=labelsy, 
                      data=data_df, color="black", alpha=0.7, jitter=0.2)
        # \u914d\u7f6e\u5750\u6807\u8f74
        axi.grid(ls="--", alpha=0.5)
        # \u8c03\u6574\u56fe\u50cf\u95f4\u8ddd
        fig.tight_layout()
        # \u663e\u793a\u65f6\u95f4\u3001\u4fdd\u5b58\u8bbe\u7f6e
        self.plot_show_save(save_name=save_name, 
                            save_dpi=None, show_time=0)
        return fig
    
    def plot_violinplot(self, fig=None, fig_size=(175, 90), location=(2, 3, 1), 
                        save_name="\u5c0f\u63d0\u7434\u56fe", 
                        groups=[[0.4978, 0.5764, 0.5073, 0.5609],
                                [0.5996, 0.65, 0.6251, 0.6473],
                                [0.6015, 0.687, 0.6237, 0.6761],
                                [0.5918, 0.6999, 0.6343, 0.6947],
                                [0.577, 0.6932, 0.6593, 0.7036],
                                [0.5637, 0.7161, 0.6683, 0.697]], 
                        labels=['A', 'B', 'C', 'D', 'E', 'F'], 
                        labelsx='x', labelsy='y'):
        """\u7ed8\u5236\u7bb1\u7ebf\u56fe
            https://mp.weixin.qq.com/s/CKIDEyMOuSa5MbqAPBjHKQ
            https://blog.csdn.net/weixin_44052055/article/details/121442449
            https://mp.weixin.qq.com/s/jcgGVAKR5EcsX0OMbdPtFQ
        \u53c2\u6570:
            - XLabels (list): x\u8f74\u6807\u7b7e\u5217\u8868
            - Xs (list): y\u8f74\u6570\u503c\u5217\u8868
            - labelsx (str): x\u8f74\u6807\u7b7e\u540d\u79f0
            - labelsy (str): y\u8f74\u6807\u7b7e\u540d\u79f0
        \u793a\u4f8b:
            plot_boxplot = self.plot_violinplot(fig=None, fig_size=(175, 90), location=(2, 3, 1), 
                                                save_name="\u5c0f\u63d0\u7434\u56fe", 
                                                groups=[[0.4978, 0.5764, 0.5073, 0.5609],
                                                        [0.5996, 0.65, 0.6251, 0.6473],
                                                        [0.6015, 0.687, 0.6237, 0.6761],
                                                        [0.5918, 0.6999, 0.6343, 0.6947],
                                                        [0.577, 0.6932, 0.6593, 0.7036],
                                                        [0.5637, 0.7161, 0.6683, 0.697]], 
                                                labels=['A', 'B', 'C', 'D', 'E', 'F'], 
                                                labelsx='x', labelsy='y')
        """
        def create_drug_data_from_groups(groups, labels, labelsx, labelsy):
            """\u521b\u5efa\u5305\u542b\u591a\u4e2a\u836f\u7269\u7ec4\u7684\u6570\u636e\u6846\uff0c\u76f4\u63a5\u4f7f\u7528\u836f\u7269\u7ec4\u6570\u636e\u3002
            \u53c2\u6570:
                - groups: \u836f\u7269\u7ec4\u6570\u636e\uff0c\u4f8b\u5982 [group_a, group_b, group_c, group_d]\u3002
                - labels: \u836f\u7269\u7ec4\u7684\u6807\u7b7e\uff0c\u4f8b\u5982 ["A", "B", "C", "D"]\u3002
                - labelsx\uff1a\u836f\u7269\u7ec4\u6807\u7b7e\u7684\u7ec4\u540d
                - labelsy\uff1a\u836f\u7269\u7ec4\u6570\u636e\u7684\u7ec4\u540d
            \u8fd4\u56de\uff1a
                \u5305\u542b\u591a\u4e2a\u836f\u7269\u7ec4\u7684\u6570\u636e\u6846\u3002
            \u793a\u4f8b\uff1a
            data_df = create_drug_data_from_groups(groups=[[0.4978, 0.5764, 0.5073, 0.5609],
                                                           [0.5996, 0.65, 0.6251, 0.6473],
                                                           [0.6015, 0.687, 0.6237, 0.6761],
                                                           [0.5918, 0.6999, 0.6343, 0.6947],
                                                           [0.577, 0.6932, 0.6593, 0.7036],
                                                           [0.5637, 0.7161, 0.6683, 0.697]], 
                                                   labels=['A', 'B', 'C', 'D', 'E', 'F'], 
                                                   labelsx='x', labelsy='y')
            """
            import numpy as np
            import pandas as pd
            n_samples = len(groups[0])
            reaction_time = np.concatenate(groups)
            group = np.array(np.concatenate([[label] * n_samples for label in labels])).astype(str)
            data_df = pd.DataFrame({labelsy: reaction_time,
                                    labelsx: group})
            return data_df
        
        data_df = create_drug_data_from_groups(groups=groups, 
                                            labels=labels, 
                                            labelsx=labelsx, labelsy=labelsy)
        # \u8bbe\u7f6e\u753b\u5e03\u5c3a\u5bf8\u53ca\u7ed8\u56fe\u4f4d\u7f6e
        fig = self.plot_setup_for_figi(figi=fig, figi_size=fig_size)
        # fig = self.plot_setup_for_subplots(figi=fig, 
        #                                    figi_size=fig_size, 
        #                                    subplots_mn=location)
        axi = fig.add_subplot(*location)
        # \u8bbe\u7f6ex\u8f74\u548cy\u8f74\u7684\u523b\u5ea6\u5b57\u4f53\u5927\u5c0f\u4e3a8
        axi.tick_params(axis='both', which='major', labelsize=8)
        # \u8bbe\u7f6e\u989c\u8272
        colors_list = ['red', 'yellowgreen', 'lightskyblue', 'yellow', 
                       'purple', 'pink', 'peachpuff', 'orange', '#FF6B6B', 
                       '#4ECDC4', '#FF9F43', '#A56CC1', '#6C5B7B']
        # \u7ed8\u5236\u7bb1\u7ebf\u56fe
        sns.violinplot(x=labelsx, y=labelsy, data=data_df, palette="Set2", width=0.5)
        sns.stripplot(x=labelsx, y=labelsy, 
                      data=data_df, color="black", alpha=0.3, jitter=0.2)
        # \u914d\u7f6e\u5750\u6807\u8f74
        axi.grid(ls="--", alpha=0.5)
        # \u8c03\u6574\u56fe\u50cf\u95f4\u8ddd
        fig.tight_layout()
        # \u663e\u793a\u65f6\u95f4\u3001\u4fdd\u5b58\u8bbe\u7f6e
        self.plot_show_save(save_name=save_name, 
                            save_dpi=None, show_time=0)
        return fig
    
    def plot_bar2d(self, fig=None, fig_size=(175, 90), location=(2, 3, 1), 
                   save_name="\u5355\u6307\u6807\u4e8c\u7ef4\u67f1\u72b6\u56fe", 
                   Xs=[28.5, 11.9, 82.27, 22.79], 
                   XLabels=['\u77f3\u6cb9', '\u5929\u7136\u6c14', '\u7164\u70ad', '\u975e\u5316\u77f3\u80fd\u6e90'], 
                   labelsx='x', labelsy='y'):
        """\u7ed8\u5236\u67f1\u72b6\u56fe
            https://blog.csdn.net/mighty13/article/details/113869911
        \u53c2\u6570:
            - XLabels (list): x\u8f74\u6807\u7b7e\u5217\u8868
            - Xs (list): y\u8f74\u6570\u503c\u5217\u8868
            - labelsx (str): x\u8f74\u6807\u7b7e\u540d\u79f0
            - labelsy (str): y\u8f74\u6807\u7b7e\u540d\u79f0
        \u793a\u4f8b:
            figi_bar2d = self.plot_bar2d(fig=None, fig_size=(175, 90), location=(2, 3, 1), 
                                         save_name="\u67f1\u72b6\u56fe",
                                         Xs=[28.5, 11.9, 82.27, 22.79], 
                                         XLabels=['\u77f3\u6cb9', '\u5929\u7136\u6c14', '\u7164\u70ad', '\u975e\u5316\u77f3\u80fd\u6e90'], 
                                         labelsx='x', labelsy='y')
        """
        # \u8bbe\u7f6e\u753b\u5e03\u5c3a\u5bf8\u53ca\u7ed8\u56fe\u4f4d\u7f6e
        fig = self.plot_setup_for_figi(figi=fig, figi_size=fig_size)
        # fig = self.plot_setup_for_subplots(figi=fig, 
        #                                    figi_size=fig_size, 
        #                                    subplots_mn=location)
        axi = fig.add_subplot(*location)
        # \u8bbe\u7f6ex\u8f74\u548cy\u8f74\u7684\u523b\u5ea6\u5b57\u4f53\u5927\u5c0f\u4e3a8
        axi.tick_params(axis='both', which='major', labelsize=8)
        # \u8bbe\u7f6e\u989c\u8272
        colors_list = ['red', 'yellowgreen', 'lightskyblue', 'yellow', 
                       'purple', 'pink', 'peachpuff', 'orange', '#FF6B6B', 
                       '#4ECDC4', '#FF9F43', '#A56CC1', '#6C5B7B']
        # \u7ed8\u5236\u67f1\u72b6\u56fe\u5e76\u83b7\u53d6\u67f1\u5b50\u5bf9\u8c61
        bars = axi.bar(x=XLabels, height=Xs, 
                       color=colors_list, 
                       edgecolor='black',
                       linewidth=0.5)
        # \u6dfb\u52a0\u6570\u503c\u6807\u7b7e
        for bari in bars:
            height = bari.get_height()
            axi.text(bari.get_x() + bari.get_width()/2., height,
                     f'{height:.2f}', 
                     ha='center', va='bottom',
                     fontsize=8)
        
        # \u914d\u7f6e\u5750\u6807\u8f74
        axi.grid(ls="--", alpha=0.5)
        axi.set_xlabel(labelsx, fontsize=8)
        axi.set_ylabel(labelsy, fontsize=8)
        # \u8c03\u6574\u56fe\u50cf\u95f4\u8ddd
        fig.tight_layout()
        # \u663e\u793a\u65f6\u95f4\u3001\u4fdd\u5b58\u8bbe\u7f6e
        self.plot_show_save(save_name=save_name, 
                            save_dpi=None, show_time=0)
        return fig
    
    def plot_rose_hist(self, fig=None, fig_size=(175, 90), 
                       location=(2, 3, 1), save_name="\u89d2\u5ea6\u7684\u6781\u5750\u6807\u76f4\u65b9\u56fe", 
                       angles=np.random.normal(45, 15, 50) % 360, 
                       bins=None):
        """\u7ed8\u5236\u89d2\u5ea6\u7684\u6781\u5750\u6807\u76f4\u65b9\u56fe\uff08\u73ab\u7470\u56fe\uff09
        \u53c2\u6570:
            - fig: \u53ef\u9009\u7684Matplotlib\u56fe\u5f62\u5bf9\u8c61\uff0c\u7528\u4e8e\u73b0\u6709\u56fe\u5f62\u4e0a\u7ed8\u5236 (default: None)
            - fig_size: \u56fe\u5f62\u5c3a\u5bf8 (default: (175, 90))
            - location: \u5b50\u56fe\u4f4d\u7f6e\uff0c\u4e09\u5143\u7ec4(l, r, i)\u8868\u793a\u7b2cl\u884c\u7b2cr\u5217\u7b2ci\u4e2a\u5b50\u56fe (default: (2, 3, 1))
            - save_name: \u4fdd\u5b58\u6587\u4ef6\u540d (default: "\u6781\u5750\u6807\u76f4\u65b9\u56fe")
            - angles: \u89d2\u5ea6\u6570\u636e\u6570\u7ec4 (0-360\u5ea6), \u82e5\u672a\u63d0\u4f9b\u5219\u4f7f\u7528\u968f\u673a\u793a\u4f8b\u6570\u636e (default: \u968f\u673a\u751f\u6210)
            - bins: \u76f4\u65b9\u56fe\u7684\u7bb1\u6570 (default: None, \u4f7f\u752820\u4e2a\u7bb1)
        \u8fd4\u56de:
            matplotlib.figure.Figure: \u751f\u6210\u7684\u56fe\u5f62\u5bf9\u8c61
        \u793a\u4f8b:
            figi_rose_hist = self.plot_rose_hist(fig=None, fig_size=(175, 90), 
                                                 location=(2, 3, 1), save_name="\u89d2\u5ea6\u7684\u6781\u5750\u6807\u76f4\u65b9\u56fe", 
                                                 angles=np.random.normal(45, 15, 50) % 360, 
                                                 bins=None)
        """
        if bins==None:
            bins=20
        
        # \u5c06\u89d2\u5ea6\u8f6c\u6362\u4e3a\u5f27\u5ea6
        angles_rad = np.array(angles) * np.pi / 180
        # \u8bbe\u7f6e\u753b\u5e03\u5c3a\u5bf8\u53ca\u7ed8\u56fe\u4f4d\u7f6e
        fig = self.plot_setup_for_figi(figi=fig, figi_size=fig_size)
        # \u521b\u5efa\u6781\u5750\u6807\u5b50\u56fe
        axi = fig.add_subplot(*location, projection='polar')
        # fig, ax = plt.subplots(figsize=figsize, subplot_kw=dict(projection='polar'))
        # \u8ba1\u7b97\u76f4\u65b9\u56fe
        counts, bin_edges = np.histogram(angles, bins=bins, range=(0, 360))
        # \u8ba1\u7b97\u6bcf\u4e2a\u6247\u5f62\u7684\u4e2d\u5fc3\u89d2\u5ea6
        bin_centers = (bin_edges[:-1] + bin_edges[1:]) / 2
        bin_centers_rad = bin_centers * np.pi / 180
        # \u8ba1\u7b97\u6bcf\u4e2a\u6247\u5f62\u7684\u5bbd\u5ea6
        width = 2 * np.pi / bins
        # \u7ed8\u5236\u6761\u5f62\u56fe
        bars = axi.bar(bin_centers_rad, counts, width=width, alpha=0.7, color='skyblue', edgecolor='black')
        # \u8bbe\u7f6e\u56fe\u8868\u5c5e\u6027
        axi.set_theta_zero_location('N')  # 0\u5ea6\u5728\u9876\u90e8
        axi.set_theta_direction(-1)  # \u987a\u65f6\u9488\u65b9\u5411
        axi.grid(True)
        # \u6dfb\u52a0\u7edf\u8ba1\u4fe1\u606f
        axi.text(0, axi.get_ylim()[1] * 0.9, f'\u6570\u636e\u70b9\u6570: {len(angles)}', 
                transform=axi.transData, ha='center', fontsize=8,
                bbox=dict(boxstyle="round,pad=0.3", facecolor="white", alpha=0.8))
        plt.tight_layout()
        self.plot_show_save(save_name=save_name, 
                            save_dpi=None, show_time=0)
        return fig  # \u8fd4\u56de\u56fe\u5bf9\u8c61
    
    def plot_rose_density(self, fig=None, fig_size=(175, 90), 
                          location=(2, 3, 1), save_name="\u89d2\u5ea6\u7684\u5bc6\u5ea6\u73ab\u7470\u56fe", 
                          angles=np.random.normal(45, 15, 50) % 360, 
                          color='red', alpha=0.6, bins=None):
        """\u7ed8\u5236\u89d2\u5ea6\u7684\u5bc6\u5ea6\u73ab\u7470\u56fe\uff08\u8fde\u7eed\u586b\u5145\u7248\u672c\uff09
        \u53c2\u6570:
            - fig: \u53ef\u9009\u7684Matplotlib\u56fe\u5f62\u5bf9\u8c61\uff0c\u7528\u4e8e\u73b0\u6709\u56fe\u5f62\u4e0a\u7ed8\u5236 (default: None)
            - fig_size: \u56fe\u5f62\u5c3a\u5bf8 (default: (175, 90))
            - location: \u5b50\u56fe\u4f4d\u7f6e\uff0c\u4e09\u5143\u7ec4(l, r, i)\u8868\u793a\u7b2cl\u884c\u7b2cr\u5217\u7b2ci\u4e2a\u5b50\u56fe (default: (2, 3, 1))
            - save_name: \u4fdd\u5b58\u6587\u4ef6\u540d (default: "\u89d2\u5ea6\u5bc6\u5ea6\u73ab\u7470\u56fe")
            - angles: \u89d2\u5ea6\u6570\u636e\u6570\u7ec4 (0-360\u5ea6), \u82e5\u672a\u63d0\u4f9b\u5219\u4f7f\u7528\u968f\u673a\u793a\u4f8b\u6570\u636e (default: \u968f\u673a\u751f\u6210)
            - color: \u586b\u5145\u989c\u8272 (default: 'red')
            - alpha: \u586b\u5145\u900f\u660e\u5ea6 (0-1) (default: 0.6)
            - bins: \u76f4\u65b9\u56fe\u7684\u7bb1\u6570 (default: None, \u4f7f\u752820\u4e2a\u7bb1)
        \u8fd4\u56de:
            - matplotlib.figure.Figure: \u751f\u6210\u7684\u56fe\u5f62\u5bf9\u8c61
        \u793a\u4f8b:
            figi_rose_density = self.plot_rose_density(fig=None, fig_size=(175, 90), 
                                                       location=(2, 3, 1), save_name="\u89d2\u5ea6\u7684\u5bc6\u5ea6\u73ab\u7470\u56fe", 
                                                       angles=np.random.normal(45, 15, 50) % 360, 
                                                       color='red', alpha=0.6, bins=None)
        """
        if bins==None:
            bins=20
        
        # \u5c06\u89d2\u5ea6\u8f6c\u6362\u4e3a\u5f27\u5ea6
        angles_rad = np.array(angles) * np.pi / 180
        # \u8bbe\u7f6e\u753b\u5e03\u5c3a\u5bf8\u53ca\u7ed8\u56fe\u4f4d\u7f6e
        fig = self.plot_setup_for_figi(figi=fig, figi_size=fig_size)
        # \u521b\u5efa\u6781\u5750\u6807\u5b50\u56fe
        axi = fig.add_subplot(*location, projection='polar')
        # fig, ax = plt.subplots(figsize=figsize, subplot_kw=dict(projection='polar'))
        # \u8ba1\u7b97\u5bc6\u5ea6
        counts, bin_edges = np.histogram(angles, bins=bins, range=(0, 360), density=True)
        # \u8ba1\u7b97\u6bcf\u4e2a\u6247\u5f62\u7684\u4e2d\u5fc3\u89d2\u5ea6
        bin_centers = (bin_edges[:-1] + bin_edges[1:]) / 2
        bin_centers_rad = bin_centers * np.pi / 180
        # \u7ed8\u5236\u586b\u5145\u533a\u57df
        axi.fill_between(bin_centers_rad, 0, counts, alpha=alpha, color=color)
        axi.plot(bin_centers_rad, counts, color='darkred', linewidth=0.5)
        # \u8bbe\u7f6e\u56fe\u8868\u5c5e\u6027
        axi.set_theta_zero_location('N')  # 0\u5ea6\u5728\u9876\u90e8
        axi.set_theta_direction(-1)  # \u987a\u65f6\u9488\u65b9\u5411
        axi.grid(True)
        plt.tight_layout()
        self.plot_show_save(save_name=save_name, 
                            save_dpi=None, show_time=0)
        return fig  # \u8fd4\u56de\u56fe\u5bf9\u8c61
    
    def plot_windrose2d(self, fig=None, fig_size=(175, 90), location=(2, 3, 1), 
                        save_name="\u73ab\u7470\u56fe", method="contourf", # contourf, bar
                        Xs=np.random.uniform(0, 360, 1000), 
                        Ys=np.random.uniform(0, 1, 1000), 
                        Ybins=None):
        """\u7ed8\u5236\u98ce\u73ab\u7470\u56fe
            https://www.zhihu.com/question/43332611/answer/285552670
        \u53c2\u6570:
            - fig: \u56fe\u5bf9\u8c61\uff0c\u5982\u679c\u4e3aNone\u5219\u521b\u5efa\u65b0\u56fe
            - fig_size: \u56fe\u7684\u5c3a\u5bf8\uff0c\u9ed8\u8ba4\u4e3a(175, 90)
            - location: \u5b50\u56fe\u7684\u4f4d\u7f6e\uff0c\u9ed8\u8ba4\u4e3a(2, 3, 1)
            - save_name: \u4fdd\u5b58\u56fe\u50cf\u7684\u6587\u4ef6\u540d\uff0c\u9ed8\u8ba4\u4e3a"\u73ab\u7470\u56fe"
            - Xs: \u98ce\u5411\u6570\u636e\uff0c\u9ed8\u8ba4\u4e3a0\u5230360\u4e4b\u95f4\u76841000\u4e2a\u968f\u673a\u6570
            - Ys: \u98ce\u901f\u6570\u636e\uff0c\u9ed8\u8ba4\u4e3a0\u52301\u4e4b\u95f4\u76841000\u4e2a\u968f\u673a\u6570
            - Ybins: \u98ce\u901f\u7684\u5206\u6bb5\uff0c\u9ed8\u8ba4\u4e3a[0, 0.2, 0.4, 0.6, 0.8, 1.0]
        \u793a\u4f8b:
            figi_windrose2d = self.plot_windrose2d(fig=None, fig_size=(175, 90), location=(2, 3, 1), 
                                                   save_name="\u98ce\u73ab\u7470\u56fe",
                                                   Xs=np.random.uniform(0, 360, 1000), 
                                                   Ys=np.random.uniform(0, 1, 1000), 
                                                   Ybins=[0, 0.2, 0.4, 0.6, 0.8, 1.0])
        """
        from windrose import WindroseAxes  # \u5bfc\u5165WindroseAxes\u7c7b\u7528\u4e8e\u7ed8\u5236\u98ce\u73ab\u7470\u56fe
        # \u8bbe\u7f6e\u753b\u5e03\u5c3a\u5bf8\u53ca\u7ed8\u56fe\u4f4d\u7f6e
        fig = self.plot_setup_for_figi(figi=fig, figi_size=fig_size)
        # \u6dfb\u52a0\u5b50\u56fe
        axi = fig.add_subplot(*location)
        axi.axis('off')  # \u53bb\u6389\u8f74
        # \u5904\u7406\u6570\u636e
        wd, ws = Xs, Ys  # \u5c06\u98ce\u5411\u548c\u98ce\u901f\u6570\u636e\u5206\u522b\u8d4b\u503c\u7ed9wd\u548cws
        # \u5728axi\u4e0a\u521b\u5efa\u98ce\u73ab\u7470\u5750\u6807\u8f74
        rect = axi.get_position().bounds  # \u83b7\u53d6axi\u7684\u4f4d\u7f6e
        axi = WindroseAxes(fig, rect, fc='w')  # \u521b\u5efa\u98ce\u73ab\u7470\u5750\u6807\u8f74
        fig.add_axes(axi)  # \u5c06\u98ce\u73ab\u7470\u5750\u6807\u8f74\u6dfb\u52a0\u5230\u56fe\u4e2d
        # \u7ed8\u5236\u98ce\u73ab\u7470\u56fe
        if Ybins==None:
            # \u8ba1\u7b9725%, 50%, 75%\u5206\u4f4d\u503c
            Ybins = np.percentile(ws, [0, 25, 50, 75, 100]) # \u975e\u5747\u5300\u5206\u5e03\u6570\u636e\u4f7f\u7528
            # Ybins = np.linspace(start=min(ws), stop=max(ws), num=5, endpoint=True, 
            #                     retstep=False, dtype=None, axis=0) # \u5747\u5300\u5206\u5e03\u6570\u636e\u4f7f\u7528
        else:
            Ybins = Ybins
        
        if method=="contourf":
            axi.contourf(wd, ws, bins=Ybins, normed=True, cmap=cm.coolwarm)  # \u4f7f\u7528contourf\u7ed8\u5236\u98ce\u73ab\u7470\u56fe\uff0c\u9009\u62e9coolwarm\u989c\u8272\u56fe
        elif method=="bar":
            axi.bar(wd, ws, bins=Ybins, normed=True, cmap=cm.coolwarm) #\u9009\u62e9coolwarm \u6216\u8005cool
        else:
            print("\u672a\u5b9a\u4e49\u7684method")
        """             """
        # \u8bbe\u7f6e\u98ce\u5411\u6807\u7b7e
        # directions = ['N', 'NE', 'E', 'SE', 'S', 'SW', 'W', 'NW']
        # directions = ['0', '45', '90', '135', '180', '225', '270', '315']
        # axi.set_xticks([0, 45, 90, 135, 180, 225, 270, 315])
        # axi.set_xticklabels(directions)
        # axi.set_title('windrose')
        # \u8bbe\u7f6e\u56fe\u4f8b\u4f4d\u7f6e\u5728\u5b50\u56fe\u7684\u5de6\u4e0b\u89d2\uff0c\u5e76\u786e\u4fdd\u5176\u4e0d\u4f1a\u91cd\u53e0\u5728\u73ab\u7470\u56fe\u4e0a
        axi.legend(loc='lower left', bbox_to_anchor=(-1, 0), bbox_transform=axi.transAxes)
        # \u663e\u793a\u65f6\u95f4\u3001\u4fdd\u5b58\u8bbe\u7f6e
        self.plot_show_save(save_name=save_name, 
                            save_dpi=None, show_time=0)
        return fig  # \u8fd4\u56de\u56fe\u5bf9\u8c61
    
    def plot_bar2ds(self, fig=None, fig_size=(175, 90), location=(2, 3, 1), 
                    save_name="\u591a\u6307\u6807\u4e8c\u7ef4\u67f1\u72b6\u56fe", 
                    Xs_lists=[[28.5, 11.9, 82.27, 22.79], [18.5, 21.9, 32.27, 12.79]], 
                    XLabels=['\u77f3\u6cb9', '\u5929\u7136\u6c14', '\u7164\u70ad', '\u975e\u5316\u77f3\u80fd\u6e90'], gender_labels=["m1","m2","m3"],
                    labelsx='x', labelsy='y'):
        """\u7ed8\u5236\u67f1\u72b6\u56fe
            https://blog.csdn.net/mighty13/article/details/113869911
        \u53c2\u6570:
            - XLabels (list): x\u8f74\u6807\u7b7e\u5217\u8868
            - Xs_lists (list): y\u8f74\u6570\u503c\u7684\u591a\u4e2a\u5217\u8868
            - labelsx (str): x\u8f74\u6807\u7b7e\u540d\u79f0
            - labelsy (str): y\u8f74\u6807\u7b7e\u540d\u79f0
        \u793a\u4f8b:
            figi_bar2ds = self.plot_bar2ds(fig=None, fig_size=(175, 90), location=(2, 3, 1), 
                                           save_name="\u591a\u6307\u6807\u4e8c\u7ef4\u67f1\u72b6\u56fe", 
                                           Xs_lists=[[28.5, 11.9, 82.27, 22.79], [18.5, 21.9, 32.27, 12.79]], 
                                           XLabels=['\u77f3\u6cb9', '\u5929\u7136\u6c14', '\u7164\u70ad', '\u975e\u5316\u77f3\u80fd\u6e90'], gender_labels=["m1","m2","m3"],
                                           labelsx='x', labelsy='y')
        """
        def autolabel(axi, rects):
            """Attach a text label above each bar in *rects*, displaying its height."""
            for rect in rects:
                height = rect.get_height()
                axi.annotate('{}'.format(height),
                            xy=(rect.get_x() + rect.get_width() / 2, height),
                            xytext=(0, 3),  # 3 points vertical offset
                            textcoords="offset points",
                            ha='center', va='bottom')
        
        # \u8bbe\u7f6e\u753b\u5e03\u5c3a\u5bf8\u53ca\u7ed8\u56fe\u4f4d\u7f6e
        fig = self.plot_setup_for_figi(figi=fig, figi_size=fig_size)
        # fig = self.plot_setup_for_subplots(figi=fig, 
        #                                    figi_size=fig_size, 
        #                                    subplots_mn=location)
        axi = fig.add_subplot(*location)
        # \u8bbe\u7f6ex\u8f74\u548cy\u8f74\u7684\u523b\u5ea6\u5b57\u4f53\u5927\u5c0f\u4e3a8
        axi.tick_params(axis='both', which='major', labelsize=8)
        # \u8bbe\u7f6e\u989c\u8272
        colors_list = ['red', 'lightskyblue', 'yellowgreen', 'yellow', 
                       'purple', 'pink', 'peachpuff', 'orange', '#FF6B6B', 
                       '#4ECDC4', '#FF9F43', '#A56CC1', '#6C5B7B']
        num_groups = len(XLabels)
        num_datasets = len(Xs_lists)
        width = 0.5 / num_datasets  # \u8c03\u6574\u6761\u5f62\u5bbd\u5ea6\uff0c\u907f\u514d\u91cd\u53e0
        x = np.arange(num_groups)  # \u6807\u7b7e\u4f4d\u7f6e
        # \u4e3a\u6bcf\u4e2a\u6570\u636e\u96c6\u7ed8\u5236\u6761\u5f62\u56fe
        for i, scores in enumerate(Xs_lists):
            recti = axi.bar(x - (num_datasets * width) / 2 + i * width, scores, width, 
                            color=colors_list[i], label=gender_labels[i])
            autolabel(axi, recti)
        
        # \u914d\u7f6e\u5750\u6807\u8f74
        axi.grid(ls="--", alpha=0.5)
        axi.set_xlabel(labelsx, fontsize=8)
        axi.set_ylabel(labelsy, fontsize=8)
        axi.set_xticks(x)  # \u8bbe\u7f6e\u523b\u5ea6\u4f4d\u7f6e
        axi.set_xticklabels(XLabels, fontsize=8) # \u8bbe\u7f6e\u523b\u5ea6\u6807\u7b7e
        axi.legend()
        # \u8c03\u6574\u56fe\u50cf\u95f4\u8ddd
        fig.tight_layout()
        # \u663e\u793a\u65f6\u95f4\u3001\u4fdd\u5b58\u8bbe\u7f6e
        self.plot_show_save(save_name=save_name, 
                            save_dpi=None, show_time=0)
        return fig
    
    def plot_bar3d(self, fig=None, fig_size=(175, 90), location=(3, 3, 1), 
                   save_name="\u4e09\u7ef4\u67f1\u72b6\u56fe", 
                   grid_z=np.random.rand(7, 7) * 10, 
                   xlabel='X', ylabel='Y', zlabel='Z', 
                   xticklabels=[0,1,2,3,4,5,6], yticklabels=[1,2,3,4,5,6,7], 
                   cmap='coolwarm', 
                   bar_width=0.8):
        """\u7ed8\u5236\u4e09\u7ef4\u67f1\u72b6\u70ed\u56fe
        \u53c2\u6570\uff1a
            - grid_z : 2D numpy\u6570\u7ec4 - \u8f93\u5165\u6570\u636e\u77e9\u9635
            - xlabel : str - X\u8f74\u6807\u7b7e
            - ylabel : str - Y\u8f74\u6807\u7b7e
            - zlabel : str - Z\u8f74\u6807\u7b7e
            - cmap : str - \u989c\u8272\u6620\u5c04\u540d\u79f0
            - bar_width : float - \u67f1\u5b50\u5bbd\u5ea6 (0-1)
        \u793a\u4f8b\uff1a
            figi_bar3d = self.plot_bar3d(fig=None, fig_size=(175, 90), location=(3, 3, 1), 
                                         save_name="\u4e09\u7ef4\u67f1\u72b6\u56fe", 
                                         grid_z=np.random.rand(7, 7) * 10, 
                                         xlabel='X', ylabel='Y', zlabel='Z', 
                                         xticklabels=[0,1,2,3,4,5,6], yticklabels=[1,2,3,4,5,6,7], 
                                         cmap='coolwarm', 
                                         bar_width=0.8)
        """
        from mpl_toolkits.mplot3d import Axes3D
        # \u9a8c\u8bc1\u8f93\u5165
        if not isinstance(grid_z, np.ndarray) or grid_z.ndim != 2:
            raise ValueError("\u8f93\u5165\u5fc5\u987b\u4e3a\u4e8c\u7ef4numpy\u6570\u7ec4")
        
        # \u751f\u6210\u7f51\u683c\u5750\u6807
        rows, cols = grid_z.shape
        xpos, ypos = np.meshgrid(np.arange(cols), np.arange(rows))
        # \u5c55\u5e73\u5750\u6807\u548c\u6570\u503c
        xpos = xpos.flatten() + 0.5  # \u4e2d\u5fc3\u5bf9\u9f50
        ypos = ypos.flatten() + 0.5
        zpos = np.zeros(rows*cols)
        dz = grid_z.flatten()
        # \u8ba1\u7b97\u67f1\u5b50\u5c3a\u5bf8
        dx = dy = bar_width * np.ones_like(zpos)
        # \u8bbe\u7f6e\u753b\u5e03\u5c3a\u5bf8\u53ca\u7ed8\u56fe\u4f4d\u7f6e
        fig = self.plot_setup_for_figi(figi=fig, figi_size=fig_size)
        # fig = self.plot_setup_for_subplots(figi=fig, 
        #                                    figi_size=fig_size, 
        #                                    subplots_mn=location)
        axi = fig.add_subplot(*location, projection='3d')
        # # \u521b\u5efa\u4e09\u7ef4\u5750\u6807\u7cfb
        # fig = plt.figure(figsize=(10, 8))
        # axi = fig.add_subplot(111, projection='3d')
        # \u521b\u5efa\u989c\u8272\u6620\u5c04
        norm = mplt.colors.Normalize(vmin=dz.min(), vmax=dz.max())
        colors = plt.get_cmap(cmap)(norm(dz))
        # \u7ed8\u5236\u4e09\u7ef4\u67f1\u72b6\u56fe
        bars = axi.bar3d(xpos, ypos, zpos, dx, dy, dz, color=colors)
        # \u8bbe\u7f6e\u8f74\u6807\u7b7e\u548c\u523b\u5ea6
        axi.set_xticks(np.arange(cols) + 0.5) # \u8bbe\u7f6ex\u8f74\u7684\u523b\u5ea6\u4f4d\u7f6e\u3002
        axi.set_xticklabels(xticklabels) # \u8bbe\u7f6ex\u8f74\u7684\u523b\u5ea6\u6807\u7b7e\u3002
        axi.set_yticks(np.arange(rows) + 0.5) # \u8bbe\u7f6ey\u8f74\u7684\u523b\u5ea6\u4f4d\u7f6e\u3002
        axi.set_yticklabels(yticklabels) # \u8bbe\u7f6ey\u8f74\u7684\u523b\u5ea6\u6807\u7b7e\u3002
        axi.set_xlabel(xlabel, fontsize=8)
        axi.set_ylabel(ylabel, fontsize=8)
        axi.set_zlabel(zlabel, fontsize=8)
        # \u6dfb\u52a0\u989c\u8272\u6761
        sm = mplt.cm.ScalarMappable(cmap=cmap, norm=norm)
        sm.set_array([])
        cbar = fig.colorbar(sm, ax=axi, shrink=0.5, ) # aspect=10
        cbar.set_label(zlabel, fontsize=8)
        # \u4f18\u5316\u89c6\u89d2
        axi.view_init(elev=30, azim=-130)
        plt.tight_layout()
        # \u663e\u793a\u65f6\u95f4\u3001\u4fdd\u5b58\u8bbe\u7f6e
        self.plot_show_save(save_name=save_name, 
                            save_dpi=None, show_time=0)
        return fig
    
    def plot_lines3d(self, fig=None, fig_size=(175, 90), location=(3, 3, 1), 
                     save_name="\u4e09\u7ef4\u591a\u7ebf\u56fe", 
                     grid_z=np.random.rand(4, 7) * 10, 
                     xlabel='X', ylabel='Y', zlabel='Z', 
                     xticklabels=[0, 1, 2, 3], yticklabels=[2, 4, 6, 8, 10, 12, 14], 
                     cmap='coolwarm', 
                     bar_width=0.8):
        """\u7ed8\u5236\u4e09\u7ef4\u67f1\u72b6\u70ed\u56fe
        \u53c2\u6570\uff1a
            - grid_z : 2D numpy\u6570\u7ec4 - \u8f93\u5165\u6570\u636e\u77e9\u9635
            - xlabel : str - X\u8f74\u6807\u7b7e
            - ylabel : str - Y\u8f74\u6807\u7b7e
            - zlabel : str - Z\u8f74\u6807\u7b7e
            - cmap : str - \u989c\u8272\u6620\u5c04\u540d\u79f0
            - bar_width : float - \u67f1\u5b50\u5bbd\u5ea6 (0-1)
        \u793a\u4f8b\uff1a
            grid_z = np.array([[0.2, 0.24, 0.34, 0.38, 0.43, 0.44, 0.5],
                               [0.21, 0.4, 0.38, 0.4, 0.43, 0.6, 0.77],
                               [0.22, 0.43, 0.44, 0.44, 0.6, 0.77, 0.84],
                               [0.21, 0.37, 0.42, 0.43, 0.6, 0.72, 0.86]])
            figi_lines3d = self.plot_lines3d(fig=None, fig_size=(175, 90), location=(3, 3, 1), 
                                             save_name="\u4e09\u7ef4\u591a\u7ebf\u56fe", 
                                             grid_z=grid_z,                     # grid_z==np.random.rand(4, 7) * 10, 
                                             xlabel='X', ylabel='Y', zlabel='Z', 
                                             xticklabels=[0, 1, 2, 3], yticklabels=[2, 4, 6, 8, 10, 12, 14], 
                                             cmap='coolwarm', 
                                             bar_width=0.8)
        """
        from mpl_toolkits.mplot3d.art3d import Poly3DCollection
        # \u9a8c\u8bc1\u8f93\u5165
        if not isinstance(grid_z, np.ndarray) or grid_z.ndim != 2:
            raise ValueError("\u8f93\u5165\u5fc5\u987b\u4e3a\u4e8c\u7ef4numpy\u6570\u7ec4")
        
        # \u521b\u5efa\u56fe\u5f62
        X, Y = np.meshgrid(yticklabels, xticklabels)
        # \u8bbe\u7f6e\u753b\u5e03\u5c3a\u5bf8\u53ca\u7ed8\u56fe\u4f4d\u7f6e
        fig = self.plot_setup_for_figi(figi=fig, figi_size=fig_size)
        axi = fig.add_subplot(*location, projection='3d')
        # \u7ed8\u52363D\u66f2\u9762
        for i in range(grid_z.shape[0]):
            # \u7ed8\u5236\u6bcf\u4e2a\u6570\u636e\u7ebf\u6761\uff0c\u5e76\u6807\u6ce8\u5173\u952e\u70b9
            axi.plot(Y[i], X[i], grid_z[i], '-o')
            axi.plot(Y[i], X[i], np.zeros_like(grid_z[i]), color='gray', alpha=0.5)
            # \u586b\u5145\u6bcf\u4e2a\u56db\u8fb9\u5f62\u9762
            for j in range(len(yticklabels) - 1):
                verts = [[Y[i, j], X[i, j], 0],
                         [Y[i, j + 1], X[i, j + 1], 0],
                         [Y[i, j + 1], X[i, j + 1], grid_z[i, j + 1]],
                         [Y[i, j], X[i, j], grid_z[i, j]]]
                axi.add_collection3d(Poly3DCollection([verts], color=plt.cm.viridis(i / len(xticklabels)), alpha=0.4)) # viridis, plasma, inferno, coolwarm, RdBu
            
            # \u5728\u6bcf\u4e2a\u5173\u952e\u70b9\u4e0a\u6dfb\u52a0\u6ce8\u91ca
            for j in range(grid_z.shape[1]):
                axi.text(Y[i, j], X[i, j], grid_z[i, j] + 0.03, f'{grid_z[i, j]:.2f}', color='black', ha='center')
            
        # \u7ed8\u5236\u6bcf\u4e2a\u70b9\u4e4b\u95f4\u7684\u8fde\u63a5\u7ebf
        for j in range(grid_z.shape[1]):
            axi.plot(Y[:, j], X[:, j], grid_z[:, j], '--', color='gray')
        
        # \u8bbe\u7f6e\u6807\u7b7e
        axi.set_xlabel(xlabel, fontsize=8)
        axi.set_ylabel(ylabel, fontsize=8)
        axi.set_zlabel(zlabel, fontsize=8)
        # \u4f18\u5316\u89c6\u89d2
        axi.view_init(elev=30, azim=-130)
        plt.tight_layout()
        # \u663e\u793a\u65f6\u95f4\u3001\u4fdd\u5b58\u8bbe\u7f6e
        self.plot_show_save(save_name=save_name, 
                            save_dpi=None, show_time=0)
        return fig
    
    def plot_ridgeLines(self, fig=None, fig_size=(175, 90), location=(2, 3, 1), 
                        save_name="\u591a\u53d8\u91cf\u5206\u5e03\u810a\u7ebf\u56fe", 
                        groups=[[0.4978, 0.5764, 0.5073, 0.5609],
                                [0.5996, 0.65, 0.6251, 0.6473],
                                [0.6015, 0.687, 0.6237, 0.6761],
                                [0.5918, 0.6999, 0.6343, 0.6947],
                                [0.577, 0.6932, 0.6593, 0.7036],
                                [0.5637, 0.7161, 0.6683, 0.697]], 
                        labels=['A', 'B', 'C', 'D', 'E', 'F'], 
                        labelsx='x', labelsy='y'):
        """\u7ed8\u5236\u7bb1\u7ebf\u56fe
            https://blog.csdn.net/weixin_44052055/article/details/121442449
            https://mp.weixin.qq.com/s/jcgGVAKR5EcsX0OMbdPtFQ
        \u53c2\u6570:
            - XLabels (list): x\u8f74\u6807\u7b7e\u5217\u8868
            - Xs (list): y\u8f74\u6570\u503c\u5217\u8868
            - labelsx (str): x\u8f74\u6807\u7b7e\u540d\u79f0
            - labelsy (str): y\u8f74\u6807\u7b7e\u540d\u79f0
        \u793a\u4f8b:
            df = {cat: np.random.normal(loc=i, scale=0.5, size=100) for i, cat in enumerate(labels)}
            plot_ridgeLines = self.plot_ridgeLines(fig=None, fig_size=(175, 90), location=(1, 1, 1), 
                                                   save_name="\u591a\u53d8\u91cf\u5206\u5e03\u810a\u7ebf\u56fe", 
                                                   groups=[np.random.normal(loc=0, scale=0.5, size=100),
                                                           np.random.normal(loc=1, scale=0.5, size=100),
                                                           np.random.normal(loc=2, scale=0.5, size=100),
                                                           np.random.normal(loc=3, scale=0.5, size=100),
                                                           np.random.normal(loc=4, scale=0.5, size=100),
                                                           np.random.normal(loc=5, scale=0.5, size=100)], 
                                                   labels=['A', 'B', 'C', 'D', 'E', 'F'], 
                                                   labelsx='x', labelsy='y')
        """
        # df = {cat: np.random.normal(loc=i, scale=0.5, size=100) for i, cat in enumerate(labels)} # \u4e3a\u6bcf\u4e2a\u7c7b\u522b\u751f\u6210\u4e00\u7ec4\u968f\u673a\u6570\u636e
        df = {cat: groups[i] for i, cat in enumerate(labels)} # \u4e3a\u6bcf\u4e2a\u7c7b\u522b\u751f\u6210\u4e00\u7ec4\u968f\u673a\u6570\u636e
        # pd.DataFrame(df).head()
        # \u7ed8\u5236\u5d74\u7ebf\u56fe
        from scipy.stats import gaussian_kde
        # \u8bbe\u7f6e\u753b\u5e03\u5c3a\u5bf8\u53ca\u7ed8\u56fe\u4f4d\u7f6e
        fig = self.plot_setup_for_figi(figi=fig, figi_size=fig_size)
        axi = fig.add_subplot(*location)
        # \u8bbe\u7f6ex\u8f74\u548cy\u8f74\u7684\u523b\u5ea6\u5b57\u4f53\u5927\u5c0f\u4e3a8
        axi.tick_params(axis='both', which='major', labelsize=8)
        for i, (cat, values) in enumerate(df.items()):
            # \u4f7f\u7528\u9ad8\u65af\u6838\u4f30\u8ba1\u8ba1\u7b97\u5bc6\u5ea6
            kde = gaussian_kde(values)
            x_vals = np.linspace(min(values), max(values), 1000)
            y_vals = kde(x_vals)
            # \u7ed8\u5236\u5bc6\u5ea6\u56fe
            axi.plot(x_vals, y_vals+i, label=cat, color='w')
            axi.fill_between(x_vals, y_vals+i, i, alpha=0.2, color=f'C{i}')  # \u586b\u5145\u4e0b\u65b9\u533a\u57df
        
        # \u8bbe\u7f6e\u6807\u7b7e
        axi.set_xlabel(labelsx, fontsize=8)
        axi.set_ylabel(labelsy, fontsize=8)
        # \u914d\u7f6e\u5750\u6807\u8f74
        axi.grid(ls="--", alpha=0.5)
        # \u8c03\u6574\u56fe\u50cf\u95f4\u8ddd
        fig.tight_layout()
        # \u663e\u793a\u65f6\u95f4\u3001\u4fdd\u5b58\u8bbe\u7f6e
        self.plot_show_save(save_name=save_name, 
                            save_dpi=None, show_time=0)
        return fig
    
    def plot_hist(self, fig=None, fig_size=(175, 90), 
                  location1=(2, 3, 1), location2=(2, 3, 2), 
                  save_name="\u67f1\u72b6\u56fe", 
                  Xs=[1,2,3,3,2,1,4,6,11,123,1], 
                  bins=20, xlabel="H(GPa)", cmap="tab20"):
        """\u7ed8\u5236\u8f93\u5165\u6570\u636eXs\u7684\u76f4\u65b9\u56fe\u548c\u5bc6\u5ea6\u56fe\u3002
        \u53c2\u6570:
            - Xs (list or numpy.ndarray): \u9700\u8981\u7ed8\u5236\u76f4\u65b9\u56fe\u7684\u6570\u636e\u3002
            - save_name (str, optional): \u56fe\u8868\u7684\u6807\u9898\u3002\u5982\u679c\u4e0d\u63d0\u4f9b,\u5c06\u4f7f\u7528\u9ed8\u8ba4\u7684\u6807\u9898\u3002
            - cmap: https://blog.csdn.net/qq_38048756/article/details/118724555
        \u793a\u4f8b:
            figi_hist = self.plot_hist(fig=None, fig_size=(175, 90), location1=(2, 3, 1), location2=(2, 3, 2), 
                                       save_name="\u67f1\u72b6\u56fe", 
                                       Xs=np.random.rand(1000), 
                                       bins=20, xlabel="H(GPa)", cmap=None) #-------------------\u7ed8\u5236\u76f4\u65b9\u56fe\uff08\u7edf\u8ba1\u56fe\uff09
            figi_hist = self.plot_hist(fig=None, fig_size=(175, 90), location1=(2, 3, 1), location2=(2, 3, 2), 
                                       save_name="\u76f4\u65b9\u56fe", 
                                       Xs=np.random.randn(1000), 
                                       bins=20, xlabel="H(GPa)", cmap="tab20") #----------------\u7ed8\u5236\u76f4\u65b9\u56fe\uff08\u7edf\u8ba1\u56fe\uff09
        """
        # \u8bbe\u7f6e\u753b\u5e03\u5c3a\u5bf8\u53ca\u7ed8\u56fe\u4f4d\u7f6e
        fig = self.plot_setup_for_figi(figi=fig, figi_size=fig_size)
        # fig = self.plot_setup_for_subplots(figi=fig, 
        #                                    figi_size=fig_size, 
        #                                    subplots_mn=location1)
        # \u5b50\u56fe1\uff1a\u9891\u6570\u76f4\u65b9\u56fe
        ax1 = fig.add_subplot(*location1)
        sns.histplot(x=Xs, bins=bins, kde=False, 
                    stat='count', color='skyblue', linewidth=0.5,
                    ax=ax1)
        ax1.set_xlabel(f"(a) {xlabel}", fontsize=8)
        ax1.set_ylabel("Quantity", fontsize=8)
        ax1.set_title(f"\u6570\u636e\u91cf: {len(Xs)}", fontsize=8)
        # \u5b50\u56fe2\uff1a\u5bc6\u5ea6\u76f4\u65b9\u56fe
        ax2 = fig.add_subplot(*location2)
        sns.histplot(x=Xs, bins=bins, kde=False,
                     stat='density', color='skyblue', linewidth=0.5,
                     ax=ax2)
        ax2.set_xlabel(f"(b) {xlabel}", fontsize=8) # Er(GPa)
        ax2.set_ylabel("Density", fontsize=8)
        if cmap:
            # \u8bbe\u7f6e\u6e10\u53d8\u8272\uff08\u4ece\u84dd\u5230\u7ea2\uff09
            cmap = plt.get_cmap(name=cmap)  # \u6216 'rainbow'
            colors = cmap(np.linspace(0, 1, len(ax1.patches)))
            for ax1_patch, ax2_patch, color in zip(ax1.patches, ax2.patches, colors):
                ax1_patch.set_facecolor(color)
                ax1_patch.set_edgecolor('black')  # \u4fdd\u6301\u8fb9\u6846\u9ed1\u8272
                ax2_patch.set_facecolor(color)
                ax2_patch.set_edgecolor('black')  # \u4fdd\u6301\u8fb9\u6846\u9ed1\u8272
        
        # \u5e03\u5c40\u4f18\u5316
        fig.tight_layout()
        # \u663e\u793a\u65f6\u95f4\u3001\u4fdd\u5b58\u8bbe\u7f6e
        self.plot_show_save(save_name=save_name, 
                            save_dpi=None, show_time=0)
        return fig
    
    def plot_hist_kde(self, fig=None, fig_size=(175, 90), 
                      location=(2, 3, 1), save_name="\u76f4\u65b9\u6982\u7387\u5bc6\u5ea6\u8054\u5408\u56fe", 
                      Xs=[1,2,3,3,2,1,4,6,11,123,1], bins=20,
                      xlabel="H(GPa)"):
        """\u7ed8\u5236\u8f93\u5165\u6570\u636eXs\u7684\u76f4\u65b9\u56fe\u548c\u5bc6\u5ea6\u56fe\u3002
        \u53c2\u6570:
            - Xs (list or numpy.ndarray): \u9700\u8981\u7ed8\u5236\u76f4\u65b9\u56fe\u7684\u6570\u636e\u3002
            - fig (matplotlib.figure.Figure, optional): \u7528\u4e8e\u7ed8\u56fe\u7684figure\u5bf9\u8c61\uff0c\u5982\u679c\u4e3aNone\uff0c\u5219\u521b\u5efa\u4e00\u4e2a\u65b0\u7684figure\u3002
            - fig_size (tuple, optional): \u8bbe\u7f6efigure\u7684\u5c3a\u5bf8\uff0c\u5355\u4f4d\u4e3a\u82f1\u5bf8\u3002
            - location (tuple, optional): \u5b50\u56fe\u7684\u4f4d\u7f6e\uff0c\u4f8b\u5982(2, 3, 1)\u8868\u793a2\u884c3\u5217\u7684\u7f51\u683c\u4e2d\u7684\u7b2c1\u4e2a\u5b50\u56fe\u3002
            - save_name (str, optional): \u4fdd\u5b58\u56fe\u50cf\u7684\u6587\u4ef6\u540d\uff0c\u4e0d\u5305\u542b\u6269\u5c55\u540d\u3002
            - bins (int, optional): \u76f4\u65b9\u56fe\u7684\u67f1\u72b6\u6570\u91cf\uff0c\u9ed8\u8ba4\u4e3a20\u3002
            - xlabel (str, optional): x\u8f74\u7684\u6807\u7b7e\uff0c\u9ed8\u8ba4\u4e3a"H(GPa)"\u3002
        \u8fd4\u56de:
            - fig (matplotlib.figure.Figure): \u7ed8\u56fe\u7684figure\u5bf9\u8c61\u3002
        \u793a\u4f8b:
            figi_hist_kde = self.plot_hist_kde(fig=None, fig_size=(175, 90), 
                                               location=(2, 3, 1), save_name="\u76f4\u65b9\u6982\u7387\u5bc6\u5ea6\u8054\u5408\u56fe", 
                                               Xs=[1,2,3,3,2,1,4,6,11,123,1], bins=20,
                                               xlabel="H(GPa)")
        """
        def _optimal_bins(Xs_np):
            """\u52a8\u6001\u5206\u7bb1\u7b56\u7565\uff08\u5904\u7406\u5c0f\u6837\u672c\uff09
            \u53c2\u6570:
                - Xs_np (np.ndarray): \u7528\u4e8e\u8ba1\u7b97\u5206\u7bb1\u6570\u7684\u6570\u636e\u3002
            \u8fd4\u56de:
                - int: \u63a8\u8350\u7684\u5206\u7bb1\u6570\u3002
            \u793a\u4f8b:
                bins = self._optimal_bins(Xs_np)
            """
            n = len(Xs_np)
            if n < 10:
                return 5  # \u5c0f\u4e8e10\u4e2a\u6570\u636e\u65f6\u8bbe\u5b9a\u5206\u7bb1\u4e3a5
            
            return min(int(np.sqrt(n)) + 1, 50)  # \u5426\u5219\u4f7f\u7528\u5e73\u65b9\u6839\u6cd5\u8ba1\u7b97
        
        Xs_np = np.array(Xs)  # \u5c06\u8f93\u5165\u6570\u636e\u8f6c\u6362\u4e3anumpy\u6570\u7ec4
        # \u8bbe\u7f6e\u753b\u5e03\u5c3a\u5bf8\u53ca\u7ed8\u56fe\u4f4d\u7f6e
        fig = self.plot_setup_for_figi(figi=fig, figi_size=fig_size)
        ax1 = fig.add_subplot(*location)  # \u6dfb\u52a0\u5b50\u56fe
        if bins is None:
            bins = _optimal_bins(Xs_np)  # \u5982\u679cbins\u4e3aNone\uff0c\u5219\u4f7f\u7528\u52a8\u6001\u5206\u7bb1\u7b56\u7565\u8ba1\u7b97\u5206\u7bb1\u6570
        else:
            bins = bins  # \u5426\u5219\u4f7f\u7528\u63d0\u4f9b\u7684bins\u503c
        
        # \u5904\u7406\u5355\u4e00\u503c\u6570\u636e
        if np.unique(Xs_np).size == 1:
            plt.axvline(x=Xs_np[0], color='red', linestyle='--', linewidth=2, 
                       label=f'Constant Value: {Xs_np[0]:.2f}')  # \u7ed8\u5236\u4e00\u6761\u7ea2\u8272\u865a\u7ebf\u8868\u793a\u5355\u4e00\u503c
            plt.legend()  # \u663e\u793a\u56fe\u4f8b
            plt.text(Xs_np[0], 0.9, 'All values are identical', 
                    horizontalalignment='center',
                    verticalalignment='top',
                    transform=plt.gca().transData)  # \u5728\u56fe\u4e2d\u6dfb\u52a0\u6587\u672c\uff0c\u8bf4\u660e\u6240\u6709\u503c\u90fd\u76f8\u540c
        else:
            # \u7ed8\u5236\u76f4\u65b9\u56fe\u53caKDE\u66f2\u7ebf
            hist_kws = {'bins': bins,  # \u52a8\u6001\u8ba1\u7b97\u5206\u7bb1\u6570
                        'density': True,  # \u5f52\u4e00\u5316\u76f4\u65b9\u56fe
                        'alpha': 0.7,  # \u8bbe\u7f6e\u900f\u660e\u5ea6
                        'color': 'steelblue',  # \u8bbe\u7f6e\u989c\u8272
                        "edgecolor": "black",  # \u8bbe\u7f6e\u8fb9\u7f18\u989c\u8272
                        'label': 'Histogram'}  # \u8bbe\u7f6e\u56fe\u4f8b\u6807\u7b7e
            plt.hist(Xs_np, **hist_kws)  # \u7ed8\u5236\u76f4\u65b9\u56fe
            # KDE\u66f2\u7ebf
            kde = scipy.stats.gaussian_kde(Xs_np)  # \u8ba1\u7b97KDE
            x = np.linspace(Xs_np.min(), Xs_np.max(), 500)  # \u751f\u6210x\u503c
            plt.plot(x, kde(x), color='red', linewidth=1, label='KDE')  # \u7ed8\u5236KDE\u66f2\u7ebf
            plt.legend()  # \u663e\u793a\u56fe\u4f8b
        
        plt.xlabel(xlabel, fontsize=8)  # \u8bbe\u7f6ex\u8f74\u6807\u7b7e
        plt.ylabel('Frequency', fontsize=8)  # \u8bbe\u7f6ey\u8f74\u6807\u7b7e
        # \u5e03\u5c40\u4f18\u5316
        fig.tight_layout()
        # \u663e\u793a\u65f6\u95f4\u3001\u4fdd\u5b58\u8bbe\u7f6e
        self.plot_show_save(save_name=save_name, 
                            save_dpi=None, show_time=0)
        return fig
    
    def plot_plt_scatters2d(self, fig=None, fig_size=(175, 90), location=(2, 3, 1), 
                            save_name="\u4e8c\u7ef4\u5f69\u8272\u6563\u70b9\u56fe", 
                            Xs=np.random.rand(20), Ys=np.random.rand(20), Cs=np.random.rand(20), 
                            marker='o', cmap='coolwarm', size=1,
                            labelsx='x', labelsy='y', show_text=True):
        """\u7ed8\u5236\u4e8c\u7ef4\u6709\u8272\u6563\u70b9\u56fe
        \u53c2\u6570:
            - Xs : numpy.ndarray\uff0cx\u5750\u6807\u6570\u636e
            - Ys : numpy.ndarray\uff0cy\u5750\u6807\u6570\u636e
            - Cs : numpy.ndarray\uff0cz\u5750\u6807\u6570\u636e/\u989c\u8272\u6620\u5c04
            - marker : str, optional\uff0c\u6563\u70b9\u7684\u5f62\u72b6,\u9ed8\u8ba4\u4e3a'o'(\u5706\u5f62)
            - labelsx : str, optional\uff0cx\u8f74\u6807\u7b7e,\u9ed8\u8ba4\u4e3a'x'
            - labelsy : str, optional\uff0cy\u8f74\u6807\u7b7e,\u9ed8\u8ba4\u4e3a'y'
            - labels : str, optional\uff0c\u56fe\u4f8b\u6807\u7b7e,\u9ed8\u8ba4\u4e3a'txti'
            - show_text : bool, optional\uff0c\u662f\u5426\u5728\u6563\u70b9\u4e0a\u663e\u793az\u5750\u6807\u503c,\u9ed8\u8ba4\u4e3aTrue
        \u793a\u4f8b\uff1a
            figi_plt_scatters = self.plot_plt_scatters2d(fig=None, fig_size=(175, 90), location=(2, 3, 1), 
                                                         save_name="\u4e8c\u7ef4\u5f69\u8272\u6563\u70b9\u56fe", 
                                                         Xs=np.random.rand(20), Ys=np.random.rand(20), Cs=np.random.rand(20), 
                                                         marker='*', cmap='coolwarm', size=1, 
                                                         labelsx='x', labelsy='y', show_text=True)
        """
        # \u8bbe\u7f6e\u753b\u5e03\u5c3a\u5bf8\u53ca\u7ed8\u56fe\u4f4d\u7f6e
        fig = self.plot_setup_for_figi(figi=fig, figi_size=fig_size)
        # fig = self.plot_setup_for_subplots(figi=fig, 
        #                                    figi_size=fig_size, 
        #                                    subplots_mn=location)
        axi = fig.add_subplot(*location)
        # \u8bbe\u7f6ex\u8f74\u548cy\u8f74\u7684\u523b\u5ea6\u5b57\u4f53\u5927\u5c0f\u4e3a8
        axi.tick_params(axis='both', which='major', labelsize=8)
        plt.scatter(Xs, Ys, 
                    marker=marker, c=Cs, s=size,
                    cmap=cmap) #  coolwarm, plasma, rainbow, Oranges, summer, Spectral, Set1
        if show_text:
            for i in range(len(Xs)):
                plt.annotate(Cs[i], 
                             xy = (Xs[i], Ys[i]), 
                             xytext = (Xs[i], Ys[i])) # \u8fd9\u91ccxy\u662f\u9700\u8981\u6807\u8bb0\u7684\u5750\u6807\uff0cxytext\u662f\u5bf9\u5e94\u7684\u6807\u7b7e\u5750\u6807
        
        # fig.legend(loc='center', labels=labels, 
        #            ncol=6, frameon=False) # Remove legend border,bbox_to_anchor=(0.5, 0)
        plt.xlabel(labelsx, fontsize=8)
        plt.ylabel(labelsy, fontsize=8)
        # axi.legend()
        fig.tight_layout() # h_pad\u8c03\u6574\u4e0a\u4e0b\u56fe\u95f4\u8dddpad=0, w_pad=0, h_pad=0
        # \u663e\u793a\u65f6\u95f4\u3001\u4fdd\u5b58\u8bbe\u7f6e
        self.plot_show_save(save_name=save_name, 
                            save_dpi=None, show_time=0)
        return fig
    
    def plot_sns_scatters2d(self, XsY_dfi, fig=None, fig_size=(175, 90), location=(2, 3, 1), 
                            save_name="\u4e8c\u7ef4\u5f69\u8272\u5c3a\u5bf8\u6563\u70b9\u56fe"):
        """\u7ed8\u5236\u4e8c\u7ef4\u6709\u8272\u6563\u70b9\u56fe
        \u53c2\u6570:
            - XsY_dfi : \u5e26\u6807\u7b7e\u7684pandas\u6570\u636e
        \u793a\u4f8b\uff1a
            np.random.seed(42)
            n_samples = 5000
            area = np.random.normal(1500, 500, n_samples)  # \u623f\u5c4b\u9762\u79ef
            rooms = np.random.randint(2, 7, n_samples)  # \u623f\u95f4\u6570\u91cf
            age = np.random.randint(1, 30, n_samples)  # \u5efa\u9020\u5e74\u4efd
            location_score = np.random.uniform(1, 10, n_samples)  # \u4f4d\u7f6e\u8bc4\u5206
            # \u5047\u8bbe\u771f\u5b9e\u7684\u623f\u4ef7\u4e0e\u8fd9\u4e9b\u7279\u5f81\u7684\u7ebf\u6027\u5173\u7cfb\uff0c\u518d\u52a0\u5165\u566a\u58f0
            price = 5000 + 0.3 * area + 10000 * rooms - 150 * age + 5000 * location_score + np.random.normal(0, 10000, n_samples)
            # \u521b\u5efa DataFrame
            XsY_dfi = pd.DataFrame({'Area': area,
                                     'Rooms': rooms,
                                     'Age': age,
                                     'Location_Score': location_score,
                                     'Price': price})
            figi_sns_scatters2d = self.plot_sns_scatters2d(XsY_dfi, fig=None, fig_size=(175, 90), location=(2, 3, 1), 
                                                           save_name="\u4e8c\u7ef4\u5f69\u8272\u5c3a\u5bf8\u6563\u70b9\u56fe")
        """
        # \u8bbe\u7f6e\u753b\u5e03\u5c3a\u5bf8\u53ca\u7ed8\u56fe\u4f4d\u7f6e
        fig = self.plot_setup_for_figi(figi=fig, figi_size=fig_size)
        # fig = self.plot_setup_for_subplots(figi=fig, 
        #                                    figi_size=fig_size, 
        #                                    subplots_mn=location)
        axi = fig.add_subplot(*location)
        # \u8bbe\u7f6ex\u8f74\u548cy\u8f74\u7684\u523b\u5ea6\u5b57\u4f53\u5927\u5c0f\u4e3a8
        axi.tick_params(axis='both', which='major', labelsize=8)
        sns.scatterplot(ax=axi, x=XsY_dfi.columns[0], y=XsY_dfi.columns[-1], 
                        hue=XsY_dfi.columns[1], size=XsY_dfi.columns[2], 
                        sizes=(20, 200), data=XsY_dfi, palette="viridis")
        # plt.title("Relationship between Area and Price (by Room Count and Location Score)")
        plt.xlabel(XsY_dfi.columns[0], fontsize=8)
        plt.ylabel(XsY_dfi.columns[-1], fontsize=8)
        plt.legend(loc="upper left", bbox_to_anchor=(1, 1), fontsize=8)
        fig.tight_layout() # h_pad\u8c03\u6574\u4e0a\u4e0b\u56fe\u95f4\u8dddpad=0, w_pad=0, h_pad=0
        # \u663e\u793a\u65f6\u95f4\u3001\u4fdd\u5b58\u8bbe\u7f6e
        self.plot_show_save(save_name=save_name, 
                            save_dpi=None, show_time=0)
        return fig
    
    def plot_scatters3d(self, fig=None, fig_size=(175, 90), location=(2, 3, 1), 
                        save_name="\u4e09\u7ef4\u5f69\u8272\u6563\u70b9\u56fe", 
                        Xs=np.random.rand(20), Ys=np.random.rand(20), Zs=np.random.rand(20), 
                        Cs=np.random.rand(20), 
                        marker='o', cmap='coolwarm', size=1, 
                        labelsx='x', labelsy='y', labelsz='z'):
        """\u7ed8\u5236\u4e09\u7ef4\u6709\u8272\u6563\u70b9\u56fe
        \u53c2\u6570:
            - Xs : numpy.ndarray\uff0cx\u5750\u6807\u6570\u636e
            - Ys : numpy.ndarray\uff0cy\u5750\u6807\u6570\u636e
            - Zs : numpy.ndarray\uff0cz\u5750\u6807\u6570\u636e(\u7528\u4e8e\u989c\u8272\u6620\u5c04)
            - marker : str, optional\uff0c\u6563\u70b9\u7684\u5f62\u72b6,\u9ed8\u8ba4\u4e3a'o'(\u5706\u5f62)
            - labelsx : str, optional\uff0cx\u8f74\u6807\u7b7e,\u9ed8\u8ba4\u4e3a'x'
            - labelsy : str, optional\uff0cy\u8f74\u6807\u7b7e,\u9ed8\u8ba4\u4e3a'y'
            - labels : str, optional\uff0c\u56fe\u4f8b\u6807\u7b7e,\u9ed8\u8ba4\u4e3a'txti'
        \u793a\u4f8b\uff1a
            figi_scatters3d = self.plot_scatters3d(fig=None, fig_size=(175, 90), location=(2, 3, 1), 
                                                   save_name="\u4e09\u7ef4\u5f69\u8272\u6563\u70b9\u56fe", 
                                                   Xs=np.random.rand(20), Ys=np.random.rand(20), Zs=np.random.rand(20), 
                                                   Cs=np.random.rand(20), 
                                                   marker='o', cmap='coolwarm', size=1, 
                                                   labelsx='x', labelsy='y', labelsz='z')
        """
        from mpl_toolkits.mplot3d import Axes3D
        # \u8bbe\u7f6e\u753b\u5e03\u5c3a\u5bf8\u53ca\u7ed8\u56fe\u4f4d\u7f6e
        fig = self.plot_setup_for_figi(figi=fig, figi_size=fig_size)
        axi = fig.add_subplot(*location, projection='3d')
        axi.scatter(Xs, Ys, Zs,
                    marker=marker, c=Cs, s=size,
                    cmap=cmap) #  coolwarm, plasma, rainbow, Oranges, summer, Spectral, Set1
        # fig.legend(loc='center', labels=labels, 
        #            ncol=6, frameon=False) # Remove legend border,bbox_to_anchor=(0.5, 0)
        axi.set_xlabel(labelsx, fontsize=8)
        axi.set_ylabel(labelsy, fontsize=8)
        axi.set_zlabel(labelsz, fontsize=8)
        fig.tight_layout() # h_pad\u8c03\u6574\u4e0a\u4e0b\u56fe\u95f4\u8dddpad=0, w_pad=0, h_pad=0
        # \u663e\u793a\u65f6\u95f4\u3001\u4fdd\u5b58\u8bbe\u7f6e
        self.plot_show_save(save_name=save_name, 
                            save_dpi=None, show_time=0)
        return fig
    
    def plot_sns_jointplot2d(self, fig=None, fig_size=(175, 90), location=(2, 3, 1), 
                             save_name="\u6563\u70b9\u8054\u5408\u5206\u5e03\u56fe", kind = "reg", # reg, kde, hex
                             Xs=np.random.normal(15, 3, 100), Ys=np.random.normal(10, 2, 100), 
                             labelsx='x', labelsy='y'):
        """\u7ed8\u5236\u6563\u70b9\u8054\u5408\u5206\u5e03\u56fe
            https://blog.csdn.net/u010916338/article/details/106038149
        \u53c2\u6570:
            - Xs : numpy.ndarray\uff0cx\u5750\u6807\u6570\u636e
            - Ys : numpy.ndarray\uff0cy\u5750\u6807\u6570\u636e
            - Zs : numpy.ndarray\uff0cz\u5750\u6807\u6570\u636e(\u7528\u4e8e\u989c\u8272\u6620\u5c04)
            - marker : str, optional\uff0c\u6563\u70b9\u7684\u5f62\u72b6,\u9ed8\u8ba4\u4e3a'o'(\u5706\u5f62)
            - labelsx : str, optional\uff0cx\u8f74\u6807\u7b7e,\u9ed8\u8ba4\u4e3a'x'
            - labelsy : str, optional\uff0cy\u8f74\u6807\u7b7e,\u9ed8\u8ba4\u4e3a'y'
            - labels : str, optional\uff0c\u56fe\u4f8b\u6807\u7b7e,\u9ed8\u8ba4\u4e3a'txti'
        \u793a\u4f8b\uff1a
            figi_sns_jointplot2d = self.plot_sns_jointplot2d(fig=None, fig_size=(175, 90), location=(2, 3, 1), 
                                                             save_name="\u6563\u70b9\u8054\u5408\u5206\u5e03\u56fe", kind = "reg", # reg, kde, hex
                                                             Xs=np.random.normal(15, 3, 100), Ys=np.random.normal(10, 2, 100), 
                                                             labelsx='x', labelsy='y')
        """
        # https://mp.weixin.qq.com/s/q5WBesQUv2swyd_pI0Ac0w
        import seaborn as sns
        data_df = pd.DataFrame({labelsx: Xs,  # \u6b63\u6001\u5206\u5e03\u7684\u5599\u957f\uff0c\u5747\u503c15\uff0c\u6807\u51c6\u5dee3
                                labelsy: Ys})  # \u968f\u673a\u7269\u79cd\u6807\u7b7e
        # \u8bbe\u7f6e\u753b\u5e03\u5c3a\u5bf8\u53ca\u7ed8\u56fe\u4f4d\u7f6e # \u521b\u5efa\u5b50\u56fe
        # fig = self.plot_setup_for_figi(figi=fig, figi_size=fig_size)
        # axi = plt.subplot(*location, frameon=True)
        # \u7ed8\u5236\u6563\u70b9\u56fe+\u8054\u5408\u5206\u5e03\u56fe
        sns.set_theme(style="ticks")
        g = sns.jointplot(data=data_df, 
                          x=labelsx, y=labelsy,
                          kind=kind, palette="pastel", color="r") # \u65e0\u6cd5\u7ed8\u5236\u5728\u5b50\u56fe\u4e0a
        # data = pd.DataFrame({"bill_length_mm": np.random.normal(15, 3, 100),  # \u6b63\u6001\u5206\u5e03\u7684\u5599\u957f\uff0c\u5747\u503c15\uff0c\u6807\u51c6\u5dee3
        #                      "bill_depth_mm": np.random.normal(10, 2, 100),  # \u6b63\u6001\u5206\u5e03\u7684\u5599\u6df1\uff0c\u5747\u503c10\uff0c\u6807\u51c6\u5dee2
        #                      "species": np.random.choice(["species_A", "species_B", "species_C"], 100)})  # \u968f\u673a\u7269\u79cd\u6807\u7b7e
        # sns.set_theme(style="ticks")
        # g = sns.jointplot(data=data_df,
        #                   x=labelsx, y=labelsy,
        #                   hue="species", kind="scatter",
        #                   palette="pastel")
        plt.xlabel(labelsx, fontsize=8)
        plt.ylabel(labelsy, fontsize=8)
        # \u663e\u793a\u65f6\u95f4\u3001\u4fdd\u5b58\u8bbe\u7f6e
        self.plot_show_save(save_name=f"{save_name}-{kind}", 
                            save_dpi=None, show_time=0)
        return fig
    
    def plot_single_metric_modelLines(self, fig=None, fig_size=(175, 90), location=(2, 3, 1), 
                                      save_name="\u542b\u6216\u4e0d\u542b\u6807\u8bb0\u7684\u591a\u7ebf\u56fe", 
                                      XsYs_lists=[[1, 2, 5], [0, 2, 4], 
                                                  [0, 4], [0, 3], 
                                                  [0, 2, 4], [0, 2, 4],
                                                  [0, 3], [0, 4],
                                                  [0, 2, 4], [1, 1, 1], ], 
                                      del_num=0, frac=0.0, 
                                      labelsx='x', labelsy='y', 
                                      markers_list = ['s','d','o','*','^', "p"], markersize=0,
                                      colors_list = ['r', 'b', 'g', 'k', '#FF00FF', '#1E90FF'],
                                      labels_list=['model1', 'model2', 'model3', 'model4', 'model5', 'model6']):
        """\u7ed8\u5236\u591a\u6761\u66f2\u7ebf\u56fe\uff0c\u4e0d\u5e26\u6807\u8bb0\u70b9\u3002
        \u53c2\u6570:
            - XsYs_lists (list): \u4e00\u4e2a\u5305\u542b\u591a\u7ec4 (x, y) \u6570\u636e\u7684\u5217\u8868\uff0c\u5176\u4e2d\u6bcf\u5bf9 (x, y) \u6570\u636e\u4f9d\u6b21\u5b58\u50a8\u4e3a [x1_list, y1_list, x2_list, y2_list, ...]\u3002
            - del_num (int, \u53ef\u9009): \u8981\u5220\u9664\u7684\u8d1f\u503c\u6570\u91cf\uff0c\u9ed8\u8ba4\u503c\u4e3a0\u3002
            - frac (float, \u53ef\u9009): Loess\u5e73\u6ed1\u7684\u5e26\u5bbd\u53c2\u6570\uff0c\u9ed8\u8ba4\u503c\u4e3a0.0\u3002
            - labelsx (str, \u53ef\u9009): x\u8f74\u6807\u7b7e\uff0c\u9ed8\u8ba4\u503c\u4e3a'x'\u3002
            - labelsy (str, \u53ef\u9009): y\u8f74\u6807\u7b7e\uff0c\u9ed8\u8ba4\u503c\u4e3a'y'\u3002
            - colors_list (list, \u53ef\u9009): \u5305\u542b\u6bcf\u6761\u7ebf\u7684\u989c\u8272\u7684\u5217\u8868\uff0c\u9ed8\u8ba4\u503c\u4e3a['r', 'b', 'g', 'k', '#FF00FF']\u3002
            - labels_list (list, \u53ef\u9009): \u6bcf\u6761\u7ebf\u7684\u6807\u7b7e\u7684\u5217\u8868\uff0c\u9ed8\u8ba4\u503c\u4e3a['model1', 'model2', 'model3', 'model4', 'model5']\u3002
        \u8fd4\u56de:
            - fig (matplotlib.figure.Figure): \u8fd4\u56de\u751f\u6210\u7684\u56fe\u5f62\u5bf9\u8c61\u3002
        \u793a\u4f8b:
            XsYs_lists = [x1_list, y1_list, x2_list, y2_list, x3_list, y3_list, x4_list, y4_list, x5_list, y5_list]
            figi_modelLines = self.plot_single_metric_modelLines(fig=None, fig_size=(175, 90), location=(2, 3, 1), 
                                                                 save_name="\u542b\u6216\u4e0d\u542b\u6807\u8bb0\u7684\u591a\u7ebf\u56fe", 
                                                                 XsYs_lists=[[1, 2, 5], [0, 2, 4], 
                                                                             [0, 4], [0, 3], 
                                                                             [0, 2, 4], [0, 2, 4],
                                                                             [0, 3], [0, 4],
                                                                             [0, 2, 4], [1, 1, 1], ], 
                                                                 del_num=0, frac=0.0, 
                                                                 labelsx='x', labelsy='y', 
                                                                 markers_list = ['s','d','o','*','^'], markersize=0,
                                                                 colors_list = ['r', 'b', 'g', 'k', '#FF00FF'],
                                                                 labels_list=['model1', 'model2', 'model3', 'model4', 'model5'])
        """
        import statsmodels.api as sm
        import mpl_toolkits.axisartist as axisartist
        def moving_average(interval, windowsize):
            """\u5b9e\u9a8c\u8bbe\u5907\u6ce2\u52a8\uff0c\u6570\u636e\u5e73\u6ed1\u5904\u7406\u3002
            \u53c2\u6570:
                - interval (np.ndarray): \u539f\u59cb\u6570\u636e\u3002
                - windowsize (int): \u7a97\u53e3\u5927\u5c0f\uff0c\u7528\u4e8e\u8ba1\u7b97\u79fb\u52a8\u5e73\u5747\u503c\u3002
            \u8fd4\u56de:
                - np.ndarray: \u5e73\u6ed1\u540e\u7684\u6570\u636e\u3002
            """
            window = np.ones(int(windowsize)) / float(windowsize)
            re = np.convolve(interval, window, 'same')
            return re
        
        # \u8bbe\u7f6e\u753b\u5e03\u5c3a\u5bf8\u53ca\u7ed8\u56fe\u4f4d\u7f6e
        fig = self.plot_setup_for_figi(figi=fig, figi_size=fig_size)
        # fig = self.plot_setup_for_subplots(figi=fig, 
        #                                    figi_size=fig_size, 
        #                                    subplots_mn=location)
        axi = fig.add_subplot(*location)
        # \u8bbe\u7f6ex\u8f74\u548cy\u8f74\u7684\u523b\u5ea6\u5b57\u4f53\u5927\u5c0f\u4e3a8
        axi.tick_params(axis='both', which='major', labelsize=8)
        # \u5728\u5b50\u56fe\u4e2d\u5faa\u73af\u7ed8\u5236\u6bcf\u7ec4\u6570\u636e
        for i in range(int(len(XsYs_lists) / 2)):
            # \u5904\u7406x\u548cy\u6570\u636e\uff0c\u5220\u9664\u4e0d\u9700\u8981\u7684\u6570\u636e
            x_listi, y_listi = XsYs_lists[2 * i], XsYs_lists[2 * i + 1]
            # x_listi, y_listi = self.del_negligible_XsYs(XsYs_lists[2 * i], XsYs_lists[2 * i + 1], del_num) # \u5b58\u5728\u6392\u5e8f
            x_listi_np, y_listi_np = np.array(x_listi), np.array(y_listi)
            # \u6267\u884cLoess\u5e73\u6ed1
            # lowess = sm.nonparametric.lowess(y_listi_np, x_listi_np, frac=frac)
            # x_listi_np, y_listi_np = lowess.T  # \u83b7\u53d6\u5e73\u6ed1\u540e\u7684\u6570\u636e
            plt.plot(x_listi_np, y_listi_np, 
                     color=colors_list[i], 
                     linestyle='-', linewidth=1, 
                     marker=markers_list[i], markerfacecolor='None', markersize=markersize, 
                     label=labels_list[i])
            # plt.semilogx(x_listi_np, y_listi_np, 
            #              color=colors_list[i], 
            #              linestyle='-', linewidth=1, 
            #              marker=markers_list[i], markerfacecolor='None', markersize=markersize, 
            #              label=labels_list[i])
        
        # \u6dfb\u52a0\u56fe\u4f8b
        fig.legends.clear()
        fig.legend(loc='lower center', labels=labels_list, 
                   ncol=6, frameon=True)
        plt.xlabel(labelsx, fontsize=8)
        plt.ylabel(labelsy, fontsize=8)
        fig.tight_layout()  # \u81ea\u52a8\u8c03\u6574\u5b50\u56fe\u53c2\u6570\uff0c\u4ee5\u7ed9\u5b9a\u7684\u95f4\u8ddd\u586b\u5145\u6574\u4e2a\u56fe\u50cf\u533a\u57df
        # \u663e\u793a\u65f6\u95f4\u3001\u4fdd\u5b58\u8bbe\u7f6e
        self.plot_show_save(save_name=save_name, 
                            save_dpi=None, show_time=0)
        return fig
    
    def plot_multi_metric_modelLines_for_txts(self, dellines=None, has_row_names=True,
                                              fig=None, fig_size=(175, 135), 
                                              save_name="\u591a\u6307\u6807\u542b\u6216\u4e0d\u542b\u6807\u8bb0\u7684\u591a\u7ebf\u56fe", 
                                              del_num=0, frac=0.0, 
                                              markers_list = ['s','d','o','*','^', "p"], markersize=0,
                                              colors_list = ['r', 'b', 'g', 'k', '#FF00FF', '#1E90FF'],
                                              labels_list=['model1', 'model2', 'model3', 'model4', 'model5', 'model6']):
        """\u7ed8\u5236\u591a\u6761\u66f2\u7ebf\u56fe\uff0c\u4e0d\u5e26\u6807\u8bb0\u70b9\u3002
        https://blog.csdn.net/summerriver1/article/details/125215461
        \u53c2\u6570:
            - XsYs_lists (list): \u4e00\u4e2a\u5305\u542b\u591a\u7ec4 (x, y) \u6570\u636e\u7684\u5217\u8868\uff0c\u5176\u4e2d\u6bcf\u5bf9 (x, y) \u6570\u636e\u4f9d\u6b21\u5b58\u50a8\u4e3a [x1_list, y1_list, x2_list, y2_list, ...]\u3002
            - del_num (int, \u53ef\u9009): \u8981\u5220\u9664\u7684\u8d1f\u503c\u6570\u91cf\uff0c\u9ed8\u8ba4\u503c\u4e3a0\u3002
            - frac (float, \u53ef\u9009): Loess\u5e73\u6ed1\u7684\u5e26\u5bbd\u53c2\u6570\uff0c\u9ed8\u8ba4\u503c\u4e3a0.0\u3002
            - labelsx (str, \u53ef\u9009): x\u8f74\u6807\u7b7e\uff0c\u9ed8\u8ba4\u503c\u4e3a'x'\u3002
            - labelsy (str, \u53ef\u9009): y\u8f74\u6807\u7b7e\uff0c\u9ed8\u8ba4\u503c\u4e3a'y'\u3002
            - colors_list (list, \u53ef\u9009): \u5305\u542b\u6bcf\u6761\u7ebf\u7684\u989c\u8272\u7684\u5217\u8868\uff0c\u9ed8\u8ba4\u503c\u4e3a['r', 'b', 'g', 'k', '#FF00FF']\u3002
            - labels_list (list, \u53ef\u9009): \u6bcf\u6761\u7ebf\u7684\u6807\u7b7e\u7684\u5217\u8868\uff0c\u9ed8\u8ba4\u503c\u4e3a['model1', 'model2', 'model3', 'model4', 'model5']\u3002
        \u8fd4\u56de:
            - fig (matplotlib.figure.Figure): \u8fd4\u56de\u751f\u6210\u7684\u56fe\u5f62\u5bf9\u8c61\u3002
        \u793a\u4f8b:
            figi_modelLines = self.plot_multi_metric_modelLines_for_txts(dellines=None, has_row_names=True,
                                                                         fig=None, fig_size=(175, 90),
                                                                         save_name="\u591a\u6307\u6807\u542b\u6216\u4e0d\u542b\u6807\u8bb0\u7684\u591a\u7ebf\u56fe", 
                                                                         del_num=0, frac=0.0, 
                                                                         markers_list = ['s','d','o','*','^'], markersize=0,
                                                                         colors_list = ['r', 'b', 'g', 'k', '#FF00FF'],
                                                                         labels_list=['model1', 'model2', 'model3', 'model4', 'model5'])
        """
        dirPath, txtsNames, txtsXYs_df_dict = self.get_txtsDatas_df(dirPath='', dellines=dellines, has_row_names=has_row_names)
        # \u8bbe\u7f6e\u753b\u5e03\u5c3a\u5bf8\u53ca\u7ed8\u56fe\u4f4d\u7f6e
        fig = self.plot_setup_for_figi(figi=fig, figi_size=fig_size)
        # fig = self.plot_setup_for_subplots(figi=fig, 
        #                                    figi_size=fig_size, 
        #                                    subplots_mn=(2,3))
        # \u5c06\u7b2c\u4e00\u4e2a\u6a21\u578b\u7684\u6570\u636e\u8f6c\u6362\u4e3aNumPy\u6570\u7ec4
        txtsXYs_np = np.array(txtsXYs_df_dict[txtsNames[0]])
        # \u6839\u636e\u540c\u7c7b\u7b2c\u4e00\u4e2anp\u6570\u7ec4\uff0c\u81ea\u52a8\u786e\u5b9a\u7ed8\u5236\u51e0\u4e2a\u5b50\u56fe
        subplot_max = txtsXYs_np.shape[1] - 1 
        """=================\u7ed8\u5236\u9ed8\u8ba4\u591a\u5217---\u7b2c\u4e00\u5217\u4e3a\u6240\u6709\u5b50\u56fe\u7684x\u8f74================="""
        for i in range(subplot_max):  # \u4f9d\u6b21\u7ed8\u5236\u591a\u7ebf\u5b50\u56fe
            XsYs_lists = list()  # \u7528\u4e8e\u5b58\u50a8\u6bcf\u4e2a\u5b50\u56fe\u7684\u6570\u636e
            for txtiName in txtsNames:
                print(txtiName)
                txtiXYs_df = txtsXYs_df_dict[txtiName]  # \u83b7\u53d6\u5f53\u524d\u6a21\u578b\u7684\u6570\u636e
                txtiXs, txtiYis = txtiXYs_df.iloc[:, 0], txtiXYs_df.iloc[:, i + 1]  # \u5206\u79bbX\u548cY\u6570\u636e
                XsYs_lists.append(txtiXs)  # \u6dfb\u52a0X\u6570\u636e
                XsYs_lists.append(txtiYis)  # \u6dfb\u52a0Y\u6570\u636e
            
            # \u521b\u5efa\u5b50\u56fe
            figi_modelLines = self.plot_single_metric_modelLines(fig=fig, fig_size=fig_size, location=(3, 3, i+1), 
                                                                 save_name="\u5355\u6307\u6807\u542b\u6216\u4e0d\u542b\u6807\u8bb0\u7684\u591a\u7ebf\u56fe", 
                                                                 XsYs_lists=XsYs_lists, 
                                                                 del_num=del_num, frac=frac, 
                                                                 labelsx=txtiXYs_df.columns[0], labelsy=txtiXYs_df.columns[i + 1], 
                                                                 markers_list = markers_list, markersize=markersize,
                                                                 colors_list = colors_list,
                                                                 labels_list=labels_list)
        
        # \u663e\u793a\u65f6\u95f4\u3001\u4fdd\u5b58\u8bbe\u7f6e
        self.plot_show_save(save_name=save_name, 
                            save_dpi=None, show_time=0)
        return fig  # \u8fd4\u56de\u56fe\u5f62\u5bf9\u8c61
    
    def plot_multi_metric_modelLines_for_txts_special(self, dellines=None, has_row_names=True,
                                                      fig=None, fig_size=(175, 135), 
                                                      save_name="\u591a\u6307\u6807\u542b\u6216\u4e0d\u542b\u6807\u8bb0\u7684\u591a\u7ebf\u56fe", 
                                                      del_num=0, frac=0.0, col_indexes=[2,1],
                                                      markers_list = ['s','d','o','*','^', "p"], markersize=0,
                                                      colors_list = ['r', 'b', 'g', 'k', '#FF00FF', '#1E90FF'],
                                                      labels_list=['model1', 'model2', 'model3', 'model4', 'model5', 'model6']):
        """\u7ed8\u5236\u591a\u6761\u66f2\u7ebf\u56fe\uff0c\u4e0d\u5e26\u6807\u8bb0\u70b9\u3002
        https://blog.csdn.net/summerriver1/article/details/125215461
        \u53c2\u6570:
            - XsYs_lists (list): \u4e00\u4e2a\u5305\u542b\u591a\u7ec4 (x, y) \u6570\u636e\u7684\u5217\u8868\uff0c\u5176\u4e2d\u6bcf\u5bf9 (x, y) \u6570\u636e\u4f9d\u6b21\u5b58\u50a8\u4e3a [x1_list, y1_list, x2_list, y2_list, ...]\u3002
            - del_num (int, \u53ef\u9009): \u8981\u5220\u9664\u7684\u8d1f\u503c\u6570\u91cf\uff0c\u9ed8\u8ba4\u503c\u4e3a0\u3002
            - frac (float, \u53ef\u9009): Loess\u5e73\u6ed1\u7684\u5e26\u5bbd\u53c2\u6570\uff0c\u9ed8\u8ba4\u503c\u4e3a0.0\u3002
            - labelsx (str, \u53ef\u9009): x\u8f74\u6807\u7b7e\uff0c\u9ed8\u8ba4\u503c\u4e3a'x'\u3002
            - labelsy (str, \u53ef\u9009): y\u8f74\u6807\u7b7e\uff0c\u9ed8\u8ba4\u503c\u4e3a'y'\u3002
            - colors_list (list, \u53ef\u9009): \u5305\u542b\u6bcf\u6761\u7ebf\u7684\u989c\u8272\u7684\u5217\u8868\uff0c\u9ed8\u8ba4\u503c\u4e3a['r', 'b', 'g', 'k', '#FF00FF']\u3002
            - labels_list (list, \u53ef\u9009): \u6bcf\u6761\u7ebf\u7684\u6807\u7b7e\u7684\u5217\u8868\uff0c\u9ed8\u8ba4\u503c\u4e3a['model1', 'model2', 'model3', 'model4', 'model5']\u3002
        \u8fd4\u56de:
            - fig (matplotlib.figure.Figure): \u8fd4\u56de\u751f\u6210\u7684\u56fe\u5f62\u5bf9\u8c61\u3002
        \u793a\u4f8b:
            figi_modelLines = self.plot_multi_metric_modelLines_for_txts_special(dellines=None, has_row_names=True,
                                                                                 fig=None, fig_size=(175, 135), 
                                                                                 save_name="\u591a\u6307\u6807\u542b\u6216\u4e0d\u542b\u6807\u8bb0\u7684\u591a\u7ebf\u56fe", 
                                                                                 del_num=0, frac=0.0, col_indexes=[2,1],
                                                                                 markers_list = ['s','d','o','*','^', "p"], markersize=0,
                                                                                 colors_list = ['r', 'b', 'g', 'k', '#FF00FF', '#1E90FF'],
                                                                                 labels_list=['model1', 'model2', 'model3', 'model4', 'model5', 'model6'])
        """
        dirPath, txtsNames, txtsXYs_df_dict = self.get_txtsDatas_df(dirPath='', dellines=dellines, has_row_names=has_row_names)
        # \u8bbe\u7f6e\u753b\u5e03\u5c3a\u5bf8\u53ca\u7ed8\u56fe\u4f4d\u7f6e
        fig = self.plot_setup_for_figi(figi=fig, figi_size=fig_size)
        # fig = self.plot_setup_for_subplots(figi=fig, 
        #                                    figi_size=fig_size, 
        #                                    subplots_mn=(2,3))
        # \u5c06\u7b2c\u4e00\u4e2a\u6a21\u578b\u7684\u6570\u636e\u8f6c\u6362\u4e3aNumPy\u6570\u7ec4
        txtsXYs_np = np.array(txtsXYs_df_dict[txtsNames[0]])
        # \u6839\u636e\u540c\u7c7b\u7b2c\u4e00\u4e2anp\u6570\u7ec4\uff0c\u81ea\u52a8\u786e\u5b9a\u7ed8\u5236\u51e0\u4e2a\u5b50\u56fe
        subplot_max = txtsXYs_np.shape[1] - 1 
        """=============================\u7ed8\u5236\u7279\u5b9a2\u5217============================"""
        XsYs_lists = list()  # \u7528\u4e8e\u5b58\u50a8\u6bcf\u4e2a\u5b50\u56fe\u7684\u6570\u636e
        for txtiName in txtsNames:
            print(txtiName)
            txtiXYs_df = txtsXYs_df_dict[txtiName]  # \u83b7\u53d6\u5f53\u524d\u6a21\u578b\u7684\u6570\u636e
            txtiXs, txtiYis = txtiXYs_df.iloc[:, col_indexes[0]], txtiXYs_df.iloc[:, col_indexes[1]]  # \u5206\u79bbX\u548cY\u6570\u636e
            XsYs_lists.append(txtiXs)  # \u6dfb\u52a0X\u6570\u636e
            XsYs_lists.append(txtiYis)  # \u6dfb\u52a0Y\u6570\u636e
        
        # \u521b\u5efa\u5b50\u56fe
        figi_modelLines = self.plot_single_metric_modelLines(fig=fig, fig_size=fig_size, location=(3, 3, 1), 
                                                             save_name="\u5355\u6307\u6807\u542b\u6216\u4e0d\u542b\u6807\u8bb0\u7684\u591a\u7ebf\u56fe", 
                                                             XsYs_lists=XsYs_lists, 
                                                             del_num=del_num, frac=frac, 
                                                             labelsx=txtiXYs_df.columns[col_indexes[0]], labelsy=txtiXYs_df.columns[col_indexes[1]], 
                                                             markers_list = markers_list, markersize=markersize,
                                                             colors_list = colors_list,
                                                             labels_list=labels_list)
        
        # \u663e\u793a\u65f6\u95f4\u3001\u4fdd\u5b58\u8bbe\u7f6e
        self.plot_show_save(save_name=save_name, 
                            save_dpi=None, show_time=0)
        return fig  # \u8fd4\u56de\u56fe\u5f62\u5bf9\u8c61
    
    def plot_multi_metric_modelLines_for_txts_for_multi_figs(self, dellines=None, has_row_names=True,
                                                             fig=None, fig_size=(175, 135), 
                                                             save_name="\u591a\u6307\u6807\u542b\u6216\u4e0d\u542b\u6807\u8bb0\u7684\u591a\u7ebf\u56fe", 
                                                             del_num=0, frac=0.0, 
                                                             markers_list = ['s','d','o','*','^', "p"], markersize=0,
                                                             colors_list = ['r', 'b', 'g', 'k', '#FF00FF', '#1E90FF'],
                                                             labels_list=['model1', 'model2', 'model3', 'model4', 'model5', 'model6']):
        """\u7ed8\u5236\u591a\u6761\u66f2\u7ebf\u56fe\uff0c\u4e0d\u5e26\u6807\u8bb0\u70b9\u3002
        https://blog.csdn.net/summerriver1/article/details/125215461
        \u53c2\u6570:
            - XsYs_lists (list): \u4e00\u4e2a\u5305\u542b\u591a\u7ec4 (x, y) \u6570\u636e\u7684\u5217\u8868\uff0c\u5176\u4e2d\u6bcf\u5bf9 (x, y) \u6570\u636e\u4f9d\u6b21\u5b58\u50a8\u4e3a [x1_list, y1_list, x2_list, y2_list, ...]\u3002
            - del_num (int, \u53ef\u9009): \u8981\u5220\u9664\u7684\u8d1f\u503c\u6570\u91cf\uff0c\u9ed8\u8ba4\u503c\u4e3a0\u3002
            - frac (float, \u53ef\u9009): Loess\u5e73\u6ed1\u7684\u5e26\u5bbd\u53c2\u6570\uff0c\u9ed8\u8ba4\u503c\u4e3a0.0\u3002
            - labelsx (str, \u53ef\u9009): x\u8f74\u6807\u7b7e\uff0c\u9ed8\u8ba4\u503c\u4e3a'x'\u3002
            - labelsy (str, \u53ef\u9009): y\u8f74\u6807\u7b7e\uff0c\u9ed8\u8ba4\u503c\u4e3a'y'\u3002
            - colors_list (list, \u53ef\u9009): \u5305\u542b\u6bcf\u6761\u7ebf\u7684\u989c\u8272\u7684\u5217\u8868\uff0c\u9ed8\u8ba4\u503c\u4e3a['r', 'b', 'g', 'k', '#FF00FF']\u3002
            - labels_list (list, \u53ef\u9009): \u6bcf\u6761\u7ebf\u7684\u6807\u7b7e\u7684\u5217\u8868\uff0c\u9ed8\u8ba4\u503c\u4e3a['model1', 'model2', 'model3', 'model4', 'model5']\u3002
        \u8fd4\u56de:
            - fig (matplotlib.figure.Figure): \u8fd4\u56de\u751f\u6210\u7684\u56fe\u5f62\u5bf9\u8c61\u3002
        \u793a\u4f8b:
            figs_modelLines = self.plot_multi_metric_modelLines_for_txts(dellines=None, has_row_names=True,
                                                                         fig=None, fig_size=(175, 90),
                                                                         save_name="\u591a\u6307\u6807\u542b\u6216\u4e0d\u542b\u6807\u8bb0\u7684\u591a\u7ebf\u56fe", 
                                                                         del_num=0, frac=0.0, 
                                                                         markers_list = ['s','d','o','*','^'], markersize=0,
                                                                         colors_list = ['r', 'b', 'g', 'k', '#FF00FF'],
                                                                         labels_list=['model1', 'model2', 'model3', 'model4', 'model5'])
        """
        dirPath, txtsNames, txtsXYs_df_dict = self.get_txtsDatas_df(dirPath='', dellines=dellines, has_row_names=has_row_names)
        # \u5c06\u7b2c\u4e00\u4e2a\u6a21\u578b\u7684\u6570\u636e\u8f6c\u6362\u4e3aNumPy\u6570\u7ec4
        txtsXYs_np = np.array(txtsXYs_df_dict[txtsNames[0]])
        # \u6839\u636e\u540c\u7c7b\u7b2c\u4e00\u4e2anp\u6570\u7ec4\uff0c\u81ea\u52a8\u786e\u5b9a\u7ed8\u5236\u51e0\u4e2a\u5b50\u56fe
        subplot_max = txtsXYs_np.shape[1] - 1 
        for txtiName in txtsNames:
            txtiXYs_df = txtsXYs_df_dict[txtiName]  # \u83b7\u53d6\u5f53\u524d\u6a21\u578b\u7684\u6570\u636e
            # \u8bbe\u7f6e\u753b\u5e03\u5c3a\u5bf8\u53ca\u7ed8\u56fe\u4f4d\u7f6e
            fig = self.plot_setup_for_figi(figi=None, figi_size=fig_size)
            """============================\u7ed8\u5236\u9ed8\u8ba4\u591a\u5217========================="""
            for i in range(subplot_max):  # \u4f9d\u6b21\u7ed8\u5236\u591a\u7ebf\u5b50\u56fe
                XsYs_lists = [txtiXYs_df.iloc[:, 0], txtiXYs_df.iloc[:, i + 1]]  # \u5206\u79bbX\u548cY\u6570\u636e
                # \u521b\u5efa\u5b50\u56fe
                figi_modelLines = self.plot_single_metric_modelLines(fig=fig, fig_size=fig_size, location=(3, 3, i+1), 
                                                                     save_name=f"{txtiName[:-4]}", 
                                                                     XsYs_lists=XsYs_lists, 
                                                                     del_num=del_num, frac=frac, 
                                                                     # labelsx=txtiXYs_df.columns[0], labelsy=txtiXYs_df.columns[i + 1], 
                                                                     labelsx="\u5e94\u53d8 (%)", labelsy="\u5e94\u529b (MPa)", 
                                                                     markers_list = markers_list, markersize=markersize,
                                                                     colors_list = colors_list,
                                                                     labels_list=labels_list)
        return fig  # \u8fd4\u56de\u56fe\u5f62\u5bf9\u8c61
    
    def plot_multi_metric_modelLines_for_txts_for_multi_figs_special(self, dellines=None, has_row_names=True,
                                                                     fig=None, fig_size=(175, 135), 
                                                                     save_name="\u591a\u6307\u6807\u542b\u6216\u4e0d\u542b\u6807\u8bb0\u7684\u591a\u7ebf\u56fe", 
                                                                     del_num=0, frac=0.0, col_indexes=[2,1],
                                                                     markers_list = ['s','d','o','*','^', "p"], markersize=0,
                                                                     colors_list = ['r', 'b', 'g', 'k', '#FF00FF', '#1E90FF'],
                                                                     labels_list=['model1', 'model2', 'model3', 'model4', 'model5', 'model6']):
        """\u7ed8\u5236\u591a\u6761\u66f2\u7ebf\u56fe\uff0c\u4e0d\u5e26\u6807\u8bb0\u70b9\u3002
        https://blog.csdn.net/summerriver1/article/details/125215461
        \u53c2\u6570:
            - XsYs_lists (list): \u4e00\u4e2a\u5305\u542b\u591a\u7ec4 (x, y) \u6570\u636e\u7684\u5217\u8868\uff0c\u5176\u4e2d\u6bcf\u5bf9 (x, y) \u6570\u636e\u4f9d\u6b21\u5b58\u50a8\u4e3a [x1_list, y1_list, x2_list, y2_list, ...]\u3002
            - del_num (int, \u53ef\u9009): \u8981\u5220\u9664\u7684\u8d1f\u503c\u6570\u91cf\uff0c\u9ed8\u8ba4\u503c\u4e3a0\u3002
            - frac (float, \u53ef\u9009): Loess\u5e73\u6ed1\u7684\u5e26\u5bbd\u53c2\u6570\uff0c\u9ed8\u8ba4\u503c\u4e3a0.0\u3002
            - labelsx (str, \u53ef\u9009): x\u8f74\u6807\u7b7e\uff0c\u9ed8\u8ba4\u503c\u4e3a'x'\u3002
            - labelsy (str, \u53ef\u9009): y\u8f74\u6807\u7b7e\uff0c\u9ed8\u8ba4\u503c\u4e3a'y'\u3002
            - colors_list (list, \u53ef\u9009): \u5305\u542b\u6bcf\u6761\u7ebf\u7684\u989c\u8272\u7684\u5217\u8868\uff0c\u9ed8\u8ba4\u503c\u4e3a['r', 'b', 'g', 'k', '#FF00FF']\u3002
            - labels_list (list, \u53ef\u9009): \u6bcf\u6761\u7ebf\u7684\u6807\u7b7e\u7684\u5217\u8868\uff0c\u9ed8\u8ba4\u503c\u4e3a['model1', 'model2', 'model3', 'model4', 'model5']\u3002
        \u8fd4\u56de:
            - fig (matplotlib.figure.Figure): \u8fd4\u56de\u751f\u6210\u7684\u56fe\u5f62\u5bf9\u8c61\u3002
        \u793a\u4f8b:
            figs_modelLines = self.plot_multi_metric_modelLines_for_txts_for_multi_figs_special(dellines=None, has_row_names=True,
                                                                                                fig=None, fig_size=(175, 135), 
                                                                                                save_name="\u591a\u6307\u6807\u542b\u6216\u4e0d\u542b\u6807\u8bb0\u7684\u591a\u7ebf\u56fe", 
                                                                                                del_num=0, frac=0.0, col_indexes=[2,1],
                                                                                                markers_list = ['s','d','o','*','^', "p"], markersize=0,
                                                                                                colors_list = ['r', 'b', 'g', 'k', '#FF00FF', '#1E90FF'],
                                                                                                labels_list=['model1', 'model2', 'model3', 'model4', 'model5', 'model6'])
        """
        dirPath, txtsNames, txtsXYs_df_dict = self.get_txtsDatas_df(dirPath='', dellines=dellines, has_row_names=has_row_names)
        # \u5c06\u7b2c\u4e00\u4e2a\u6a21\u578b\u7684\u6570\u636e\u8f6c\u6362\u4e3aNumPy\u6570\u7ec4
        txtsXYs_np = np.array(txtsXYs_df_dict[txtsNames[0]])
        # \u6839\u636e\u540c\u7c7b\u7b2c\u4e00\u4e2anp\u6570\u7ec4\uff0c\u81ea\u52a8\u786e\u5b9a\u7ed8\u5236\u51e0\u4e2a\u5b50\u56fe
        subplot_max = txtsXYs_np.shape[1] - 1 
        for txtiName in txtsNames:
            txtiXYs_df = txtsXYs_df_dict[txtiName]  # \u83b7\u53d6\u5f53\u524d\u6a21\u578b\u7684\u6570\u636e
            # \u8bbe\u7f6e\u753b\u5e03\u5c3a\u5bf8\u53ca\u7ed8\u56fe\u4f4d\u7f6e
            fig = self.plot_setup_for_figi(figi=None, figi_size=fig_size)
            """============================\u7ed8\u5236\u7279\u5b9a\u5217=========================="""
            XsYs_lists = [txtiXYs_df.iloc[:, col_indexes[0]], txtiXYs_df.iloc[:, col_indexes[1]]]  # \u5206\u79bbX\u548cY\u6570\u636e
            # \u521b\u5efa\u5b50\u56fe
            figi_modelLines = self.plot_single_metric_modelLines(fig=fig, fig_size=fig_size, location=(3, 3, 1), 
                                                                 save_name=f"{txtiName[:-4]}", 
                                                                 XsYs_lists=XsYs_lists, 
                                                                 del_num=del_num, frac=frac, 
                                                                 labelsx=txtiXYs_df.columns[col_indexes[0]], labelsy=txtiXYs_df.columns[col_indexes[1]], 
                                                                 markers_list = markers_list, markersize=markersize,
                                                                 colors_list = colors_list,
                                                                 labels_list=labels_list)
        
        return fig  # \u8fd4\u56de\u56fe\u5f62\u5bf9\u8c61
    
    #%%%===\u62df\u5408\u56fe
    def ax_func(self, Xs, a):
        """\u4e00\u6b21\u591a\u9879\u5f0f\u6a21\u578b: Y = aX + b
        \u53c2\u6570:
            - Xs (np.ndarray): \u81ea\u53d8\u91cfX\u7684\u503c\u3002
            - a (float): \u4e00\u6b21\u9879\u7684\u7cfb\u6570\u3002
            - b (float): \u5e38\u6570\u9879\u3002
        \u8fd4\u56de:
            - np.ndarray: \u8fd4\u56de\u6839\u636e\u4e00\u6b21\u591a\u9879\u5f0f\u6a21\u578b\u8ba1\u7b97\u5f97\u5230\u7684\u503c\u3002
        \u793a\u4f8b\uff1a
            Ys = self.axb_func(Xs=np.array([1, 2, 3]), a=2, b=3)
        """
        # print(f"\u4e00\u6b21\u591a\u9879\u5f0f\u6a21\u578b: Y = aX + b")
        Ys = a * Xs
        return Ys
    
    def axb_func(self, Xs, a, b):
        """\u4e00\u6b21\u591a\u9879\u5f0f\u6a21\u578b: Y = aX + b
        \u53c2\u6570:
            - Xs (np.ndarray): \u81ea\u53d8\u91cfX\u7684\u503c\u3002
            - a (float): \u4e00\u6b21\u9879\u7684\u7cfb\u6570\u3002
            - b (float): \u5e38\u6570\u9879\u3002
        \u8fd4\u56de:
            - np.ndarray: \u8fd4\u56de\u6839\u636e\u4e00\u6b21\u591a\u9879\u5f0f\u6a21\u578b\u8ba1\u7b97\u5f97\u5230\u7684\u503c\u3002
        \u793a\u4f8b\uff1a
            Ys = self.axb_func(Xs=np.array([1, 2, 3]), a=2, b=3)
        """
        # print(f"\u4e00\u6b21\u591a\u9879\u5f0f\u6a21\u578b: Y = aX + b")
        Ys = a * Xs + b
        return Ys
    
    def ax2bxc_func(self, Xs, a, b, c):
        """\u4e8c\u6b21\u591a\u9879\u5f0f\u6a21\u578b: Y = aX\u00b2 + bX + c
        \u53c2\u6570:
            - Xs (np.ndarray): \u81ea\u53d8\u91cfX\u7684\u503c\u3002
            - a (float): \u4e8c\u6b21\u9879\u7684\u7cfb\u6570\u3002
            - b (float): \u4e00\u6b21\u9879\u7684\u7cfb\u6570\u3002
            - c (float): \u5e38\u6570\u9879\u3002
        \u8fd4\u56de:
            - np.ndarray: \u8fd4\u56de\u6839\u636e\u4e8c\u6b21\u591a\u9879\u5f0f\u6a21\u578b\u8ba1\u7b97\u5f97\u5230\u7684\u503c\u3002
        \u793a\u4f8b\uff1a
            Ys = self.ax2bxc_func(Xs=np.array([1, 2, 3]), a=2, b=3, c=4)
        """
        # print(f"\u4e8c\u6b21\u591a\u9879\u5f0f\u6a21\u578b: Y = aX\u00b2 + bX + c")
        Ys = a * Xs**2 + b * Xs + c
        return Ys
    
    def ax3bx2cxd_func(self, Xs, a, b, c, d):
        """\u4e09\u6b21\u591a\u9879\u5f0f\u6a21\u578b: Y = aX\u00b3 + bX\u00b2 + cX + d
        \u53c2\u6570:
            - Xs (np.ndarray): \u81ea\u53d8\u91cfX\u7684\u503c\u3002
            - a (float): \u4e09\u6b21\u9879\u7684\u7cfb\u6570\u3002
            - b (float): \u4e8c\u6b21\u9879\u7684\u7cfb\u6570\u3002
            - c (float): \u4e00\u6b21\u9879\u7684\u7cfb\u6570\u3002
            - d (float): \u5e38\u6570\u9879\u3002
        \u8fd4\u56de:
            - np.ndarray: \u8fd4\u56de\u6839\u636e\u4e09\u6b21\u591a\u9879\u5f0f\u6a21\u578b\u8ba1\u7b97\u5f97\u5230\u7684\u503c\u3002
        \u793a\u4f8b\uff1a
            Ys = self.ax3bx2cxd_func(Xs=np.array([1, 2, 3]), a=2, b=3, c=4, d=5)
        """
        # print(f"\u4e09\u6b21\u591a\u9879\u5f0f\u6a21\u578b: Y = aX\u00b3 + bX\u00b2 + cX + d")
        Ys = a * Xs**3 + b * Xs**2 + c * Xs + d
        return Ys
    
    def powerlaw_func(self, Xs, a, b): 
        """\u5e42\u5f8b\u5173\u7cfb\u6a21\u578b: Y = a * X^b
        \u53c2\u6570:
            - Xs (np.ndarray): \u8f93\u5165\u7684\u81ea\u53d8\u91cf\u6570\u7ec4\u3002
            - a (float): \u5e42\u51fd\u6570\u7684\u7cfb\u6570\u3002
            - b (float): \u5e42\u51fd\u6570\u7684\u6307\u6570\u3002
        \u8fd4\u56de:
            - np.ndarray: \u8ba1\u7b97\u5f97\u5230\u7684\u56e0\u53d8\u91cf\u6570\u7ec4\u3002
        \u793a\u4f8b:
            Ys = self.powerlaw_func(Xs=np.array([1, 2, 3]), a=2, b=3)
        """
        # print(f"\u5e42\u5f8b\u5173\u7cfb\u6a21\u578b: Y = a * X^b")
        Ys = a * Xs**b
        return Ys
    
    def exponential_func(self, Xs, a, b, c): 
        """\u6307\u6570\u8870\u51cf\u6a21\u578b: Y = a * e^(-bX) + c
        \u53c2\u6570:
            - Xs (np.ndarray): \u8f93\u5165\u7684\u81ea\u53d8\u91cf\u6570\u7ec4\u3002
            - a (float): \u6307\u6570\u8870\u51cf\u6a21\u578b\u7684\u5e45\u5ea6\u3002
            - b (float): \u8870\u51cf\u7387\u3002
            - c (float): \u6307\u6570\u8870\u51cf\u6a21\u578b\u7684\u504f\u79fb\u91cf\u3002
        \u8fd4\u56de:
            - np.ndarray: \u8ba1\u7b97\u5f97\u5230\u7684\u56e0\u53d8\u91cf\u6570\u7ec4\u3002
        \u793a\u4f8b:
            Ys = self.exponential_func(Xs=np.array([1, 2, 3]), a=2, b=0.5, c=1)
        """
        # print(f"\u6307\u6570\u8870\u51cf\u6a21\u578b: Y = a * e^(-bX) + c")
        Ys = a * np.exp(-b * Xs) + c
        return Ys
    
    def get_rSquared_rmse(self, y_true, y_pred):
        """\u8ba1\u7b97\u62df\u5408\u4f18\u5ea6\u548c\u5747\u65b9\u6839\u8bef\u5dee
        \u53c2\u6570:
            - y_true (np.ndarray): \u771f\u5b9e\u503c
            - y_pred (np.ndarray): \u6a21\u578b\u9884\u6d4b\u503c
        \u8fd4\u56de:
            - tuple: \u5305\u542b\u4e24\u4e2a\u6d6e\u70b9\u6570\u7684\u5143\u7ec4\uff1a
                     - rSquared (float): \u62df\u5408\u4f18\u5ea6
                     - rmse (float): \u5747\u65b9\u6839\u8bef\u5dee
        """
        rSquared = 1 - np.sum((y_true - y_pred) ** 2) / np.sum((y_true - np.mean(y_true)) ** 2)
        rmse = np.sqrt(np.mean((y_true - y_pred) ** 2))
        return rSquared, rmse
    
    def get_fitting_infos(self, Xs0, Ys0, 
                          funcX, initial_params=None):
        """\u83b7\u5f97\u62df\u5408\u6570\u636e
        \u53c2\u6570:
            - Xs0 (np.ndarray): \u8f93\u5165\u7684X\u6570\u636e
            - Ys0 (np.ndarray): \u8f93\u5165\u7684Y\u6570\u636e
            - funcX (function): \u81ea\u5b9a\u4e49\u7684\u62df\u5408\u51fd\u6570\uff0c\u8be5\u51fd\u6570\u7684\u7b2c\u4e00\u4e2a\u53c2\u6570\u5fc5\u987b\u4e3aX\u6570\u636e\uff0c\u540e\u7eed\u53c2\u6570\u4e3a\u62df\u5408\u53c2\u6570
            - initial_params (list, \u53ef\u9009): \u62df\u5408\u51fd\u6570\u7684\u521d\u59cb\u53c2\u6570\uff0c\u9ed8\u8ba4\u4e3aNone
        \u8fd4\u56de:
            - tuple: \u5305\u542b\u4e94\u4e2a\u5143\u7d20\u7684\u5143\u7ec4\uff1a
                  - popt (np.ndarray): \u62df\u5408\u53c2\u6570
                  - Xs1 (np.ndarray): \u7528\u4e8e\u62df\u5408\u7684\u65b0X\u6570\u636e
                  - Ys1 (np.ndarray): \u62df\u5408\u51fd\u6570\u5bf9\u5e94\u7684\u62df\u5408Y\u6570\u636e
                  - rSquared (float): \u62df\u5408\u4f18\u5ea6
                  - rmse (float): \u5747\u65b9\u6839\u8bef\u5dee
        """
        """\u5fc5\u8981\u65f6\u9700\u8981\u8bbe\u7f6e\u521d\u59cb\u503c\u624d\u80fd\u83b7\u5f97\u62df\u5408\u89e3\uff0c\u4e00\u822c\u5f62\u5f0f\u4e3ainitial_params=[1,1,0.1]"""
        import scipy.optimize as optimize
        # \u667a\u80fd\u751f\u6210\u521d\u59cb\u53c2\u6570\u5217\u8868
        if initial_params is None:
            # \u83b7\u53d6\u51fd\u6570\u53c2\u6570\u4e2a\u6570\uff08\u6392\u9664\u7b2c\u4e00\u4e2aX\u53c2\u6570\uff09
            sig = inspect.signature(funcX)
            num_params = len(sig.parameters) - 1  # \u51cf1\u6392\u9664\u7b2c\u4e00\u4e2aX\u53c2\u6570
            # \u751f\u6210\u9ed8\u8ba4\u521d\u59cb\u53c2\u6570 [1, 1, 0.1, ...] \u6a21\u5f0f
            initial_params = [1.0] * (num_params - 1) + [0.1] if num_params > 0 else []
        
        try:
            popt, pcov = optimize.curve_fit(funcX, Xs0, Ys0, p0=initial_params)
        except TypeError as e:
            raise ValueError(f"\u51fd\u6570\u53c2\u6570\u6570\u91cf\u4e0d\u5339\u914d\uff01\u9884\u671f\u53c2\u6570\u6570\u91cf: {len(initial_params)}") from e
        
        Xs1 = np.linspace(min(Xs0), max(Xs0), 50)
        Ys1 = funcX(Xs1, *popt)
        rSquared, rmse = self.get_rSquared_rmse(Ys0, funcX(Xs0, *popt))
        print(f"===============================================================")
        print(f"\u81ea\u52a8\u521d\u59cb\u53c2\u6570\u4e3a\uff1a{initial_params};\n \u62df\u5408\u53c2\u6570\u4e3a\uff1a{popt};\n \u62df\u5408\u4f18\u5ea6\u4e3a\uff1a{rSquared};\n \u5747\u65b9\u6839\u8bef\u5dee\u4e3a\uff1a{rmse}") # \u4f7f\u7528optimize.curve_fit()\u51fd\u6570\u8fdb\u884c\u62df\u5408\uff0c\u5e76\u8fd4\u56de\u62df\u5408\u7ed3\u679c\u3002
        return popt, Xs1, Ys1, rSquared, rmse
    
    def get_funci_label(self, func: typing.Callable,
                        params: np.ndarray, r_squared: float, 
                        labelsx="x", labelsy="y") -> str:
        """\u667a\u80fd\u751f\u6210\u6570\u5b66\u6a21\u578b\u516c\u5f0f\u6807\u7b7e\u7684LaTeX\u8868\u793a
        \u53c2\u6570:
            - func (Callable): \u6a21\u578b\u51fd\u6570
            - params (np.ndarray): \u62df\u5408\u53c2\u6570\u6570\u7ec4
            - r_squared (float): \u51b3\u5b9a\u7cfb\u6570
        \u8fd4\u56de:
            - str: \u5305\u542b\u516c\u5f0f\u548cR\u00b2\u7684LaTeX\u5b57\u7b26\u4e32
        \u793a\u4f8b\uff1b
            formula_label = self.get_funci_label(funci, params, r2, labelsx, labelsy)
        """
        def format_param_e(param: float) -> str:
            """\u5c06\u53c2\u6570\u683c\u5f0f\u5316\u4e3a\u4fdd\u75593\u4f4d\u6709\u6548\u6570\u5b57\u7684\u79d1\u5b66\u8ba1\u6570\u6cd5\uff0c\u5e76\u4f18\u5316\u6307\u6570\u663e\u793a"""
            # \u5904\u7406\u96f6\u503c
            if abs(param) < 1e-300:  # \u907f\u514d\u6d6e\u70b9\u7cbe\u5ea6\u95ee\u9898
                return "0"
            
            # \u4f7f\u7528\u79d1\u5b66\u8ba1\u6570\u6cd5\u683c\u5f0f\u5316
            raw_str = "%.3g" % param
            # \u5904\u7406\u79d1\u5b66\u8ba1\u6570\u6cd5\u683c\u5f0f (\u4f8b\u5982\uff1a1.23e-04 \u2192 1.23e-4)
            if 'e' in raw_str:
                base, exp = raw_str.split('e')
                exp_sign = '-' if '-' in exp else '+'
                exp_num = exp.replace('-', '').replace('+', '')
                # \u53bb\u9664\u6307\u6570\u524d\u5bfc\u96f6 (\u4f8b\u5982\uff1ae-04 \u2192 e-4)
                exp_num = exp_num.lstrip('0') or '0'  # \u907f\u514d\u7a7a\u5b57\u7b26\u4e32
                formatted_exp = "e%s%s" % (exp_sign, exp_num)
                return "%s%s" % (base, formatted_exp)
            return raw_str
        
        def format_param_float(param: float) -> str:
            """\u5c06\u6d6e\u70b9\u6570\u683c\u5f0f\u5316\u4e3a\u4fdd\u7559\u4e09\u4f4d\u6709\u6548\u6570\u5b57\u7684\u5c0f\u6570\u5f62\u5f0f\uff08\u4e0d\u4f7f\u7528\u79d1\u5b66\u8ba1\u6570\u6cd5\uff09"""
            if param == 0:
                return "0.00"
            
            abs_param = abs(param)
            sign = "-" if param < 0 else ""
            
            if abs_param >= 1e-3:
                # \u666e\u901a\u5c0f\u6570\u6a21\u5f0f
                decimal_places = max(2 - int(math.log10(abs_param)), 0)
                return "%s%.*f" % (sign, decimal_places, abs_param)
            else:
                # \u6781\u5c0f\u503c\u6a21\u5f0f
                leading_zeros = -int(math.floor(math.log10(abs_param)))
                scaled_value = abs_param * (10 ** leading_zeros)
                return "%s0.%s%.3f" % (sign, '0' * (leading_zeros - 1), scaled_value)
        
        # \u53c2\u6570\u683c\u5f0f\u5316\u4e3a\u4fdd\u7559\u4e09\u4f4d\u6709\u6548\u6570\u5b57\u7684\u79d1\u5b66\u8ba1\u6570\u6cd5
        # param_strs = [f"{p:.3g}".replace('e-0', 'e-') for p in params]
        param_strs = [format_param_float(p) for p in params]
        # \u6839\u636e\u51fd\u6570\u540d\u79f0\u751f\u6210\u5bf9\u5e94\u516c\u5f0f
        func_name = func.__name__
        if func_name == 'axb_func':
            return "$%s = %s%s + %s$ ($R^2=%.3f$)" % (labelsy, param_strs[0], labelsx, param_strs[1], r_squared)
        elif func_name == 'ax2bxc_func':
            return "$%s = %s%s^2 + %s%s + %s$ ($R^2=%.3f$)" % (labelsy, param_strs[0], labelsx, param_strs[1], labelsx, param_strs[2], r_squared)
        elif func_name == 'ax3bx2cxd_func':
            return "$%s = %s%s^3 + %s%s^2 + %s%s + %s$ ($R^2=%.3f$)" % (labelsy, param_strs[0], labelsx, param_strs[1], labelsx, param_strs[2], labelsx, param_strs[3], r_squared)
        elif func_name == 'powerlaw_func':
            return "$%s = %s%s^%s$ ($R^2=%.3f$)" % (labelsy, param_strs[0], labelsx, param_strs[1], r_squared)
        elif func_name == 'exponential_func':
            return "$%s = %se^(-%s%s) + %s$ ($R^2=%.3f$)" % (labelsy, param_strs[0], param_strs[1], labelsx, param_strs[2], r_squared)
        else:
            # \u901a\u7528\u683c\u5f0f\uff08\u663e\u793a\u6240\u6709\u53c2\u6570\uff09
            args = ', '.join(param_strs)
            return "$%s = %s(%s)$ ($R^2=%.3f$)" % (labelsy, func_name.split('_')[0], args, r_squared)
    
    def plot_fitting_lines(self, fig=None, fig_size: typing.Tuple[int, int] = (175, 135), location=(3, 3, 1),
                           save_name="\u591a\u65b9\u7a0b\u62df\u5408\u56fe", 
                           Xs0: np.ndarray = np.linspace(1, 10, 50), Ys0: np.ndarray = np.linspace(1, 10, 50),
                           fit_funcs: typing.List[typing.Callable] = [axb_func, ax2bxc_func],
                           labelsx: str = r'$\sigma$', labelsy: str = 'K') -> plt.Figure:
        """\u7ed8\u5236\u5e26\u6709\u591a\u6761\u62df\u5408\u66f2\u7ebf\u7684\u6563\u70b9\u56fe\uff0c\u5e76\u663e\u793a\u62df\u5408\u516c\u5f0f\u548cR\u00b2\u6307\u6807
        \u53c2\u6570:
            - Xs0 (np.ndarray): \u539f\u59cb\u6570\u636eX\u503c
            - Ys0 (np.ndarray): \u539f\u59cb\u6570\u636eY\u503c
            - fit_funcs (List[Callable]): \u62df\u5408\u51fd\u6570\u5217\u8868\uff0c\u6bcf\u4e2a\u51fd\u6570\u9700\u7b26\u5408scipy.curve_fit\u683c\u5f0f
            - labelsx (str): X\u8f74\u6807\u7b7e\uff0c\u9ed8\u8ba4\u4e3a'x'
            - labelsy (str): Y\u8f74\u6807\u7b7e\uff0c\u9ed8\u8ba4\u4e3a'y'
            - fig_size (Tuple[int, int]): \u753b\u5e03\u5c3a\u5bf8 (\u5bbd,\u9ad8)\uff0c\u5355\u4f4d\u6beb\u7c73\uff0c\u9ed8\u8ba4\u4e3a (175, 90)
          
        \u8fd4\u56de:
            - plt.Figure: \u751f\u6210\u7684\u56fe\u8868\u5bf9\u8c61
        \u793a\u4f8b:
            figi, fit_infos = self.plot_fitting_lines(self, fig=None, fig_size = (175, 135), location=(3, 3, 1),
                                                      save_name="\u591a\u65b9\u7a0b\u62df\u5408\u56fe", 
                                                      Xs0 = np.linspace(1, 10, 50), Ys0 = np.linspace(1, 10, 50),
                                                      fit_funcs = [axb_func, ax2bxc_func],
                                                      labelsx = 'x', labelsy = 'y')
        """
        # \u8bbe\u7f6e\u753b\u5e03\u5c3a\u5bf8\u53ca\u7ed8\u56fe\u4f4d\u7f6e
        fig = self.plot_setup_for_figi(figi=fig, figi_size=fig_size)
        # \u521b\u5efa\u5b50\u56fe
        axi = plt.subplot(*location, frameon=True)
        # \u914d\u7f6e\u989c\u8272\u5faa\u73af (\u652f\u6301\u8d85\u8fc75\u79cd\u989c\u8272\u81ea\u52a8\u5faa\u73af)
        # colors_list = plt.cm.tab20.colors  # \u4f7f\u7528matplotlib\u9ed8\u8ba410\u8272\u5faa\u73af
        colors_list = ['r', 'b', 'g', 'k', '#FF00FF']
        # \u7ed8\u5236\u539f\u59cb\u6570\u636e\u6563\u70b9
        axi.scatter(Xs0, Ys0, marker='*', color='black', s=50, label='real_values', zorder=5)
        # \u5b58\u50a8\u62df\u5408\u4fe1\u606f
        formula_infos = []
        params_infos = []
        # \u5faa\u73af\u5904\u7406\u6bcf\u4e2a\u62df\u5408\u51fd\u6570
        for i, funci in enumerate(fit_funcs):
            try:
                # \u6267\u884c\u62df\u5408\u5e76\u83b7\u53d6\u53c2\u6570
                params, x_fit, y_fit, r2, _ = self.get_fitting_infos(Xs0, Ys0, funci, initial_params=None)
                # print(params, x_fit, y_fit, r2, _)
                # \u751f\u6210\u5e73\u6ed1\u62df\u5408\u66f2\u7ebf (300\u4e2a\u70b9)
                x_range = np.linspace(min(Xs0), max(Xs0), 100)
                y_pred = funci(x_range, *params)
                # \u7ed8\u5236\u62df\u5408\u66f2\u7ebf
                axi.plot(x_range, y_pred, 
                        color=colors_list[i % len(colors_list)], 
                        linewidth=1,
                        linestyle='-',  # linestyle='--' if i > 0 else '-' \u7b2c\u4e00\u6761\u7528\u5b9e\u7ebf\uff0c\u5176\u4ed6\u7528\u865a\u7ebf
                        alpha=0.8)
                
                # \u751f\u6210\u516c\u5f0f\u6807\u7b7e
                formula_label = self.get_funci_label(funci, params, r2, labelsx, labelsy)
                formula_infos.append(formula_label)
                params_infos.append(params)
             
            except Exception as e:
                print(f"\u51fd\u6570 {funci.__name__} \u62df\u5408\u5931\u8d25: {str(e)}")
                continue
        
        # \u914d\u7f6e\u56fe\u8868\u5143\u7d20
        axi.set_xlabel(labelsx, fontsize=8)
        axi.set_ylabel(labelsy, fontsize=8)
        # \u6dfb\u52a0\u56fe\u4f8b
        fig.legends.clear()
        fig.legend(loc='lower center', labels=['real_values'] + formula_infos, 
                   ncol=1, frameon=True)
        # \u8c03\u6574\u56fe\u5f62\u5e03\u5c40,\u6d88\u9664\u5b50\u56fe\u4e4b\u95f4\u7684\u95f4\u9699
        fig.tight_layout()
        # \u663e\u793a\u65f6\u95f4\u3001\u4fdd\u5b58\u8bbe\u7f6e
        self.plot_show_save(save_name=save_name, 
                            save_dpi=None, show_time=0)
        return fig, params_infos
    
    #%%===\u5206\u5f62\u7ef4\u6570\u8ba1\u7b97\u4e0e\u51fa\u56fe
    def linear_model(self, x=np.array([1, 2, 3]), 
                     a=2, b=1):
        """\u7ebf\u6027\u51fd\u6570\uff0c\u8868\u793a\u62df\u5408\u6a21\u578b\uff0c\u7528\u4e8e\u8ba1\u7b97\u81ea\u53d8\u91cf\u7684\u7ebf\u6027\u7ec4\u5408\u3002
        \u53c2\u6570:
            x (np.ndarray): \u81ea\u53d8\u91cf\u7684\u4e00\u7ef4\u6570\u7ec4\u6216\u6807\u91cf\u3002
            a (float): \u7ebf\u6027\u659c\u7387\uff0c\u8868\u793a\u81ea\u53d8\u91cf\u6bcf\u589e\u52a0\u4e00\u4e2a\u5355\u4f4d\uff0c\u56e0\u53d8\u91cf\u53d8\u5316\u7684\u91cf\u3002
            b (float): \u7ebf\u6027\u622a\u8ddd\uff0c\u8868\u793a\u5f53\u81ea\u53d8\u91cf\u4e3a\u96f6\u65f6\u7684\u56e0\u53d8\u91cf\u503c\u3002
        \u8fd4\u56de:
            np.ndarray: \u8ba1\u7b97\u5f97\u5230\u7684\u56e0\u53d8\u91cf\u503c\uff08\u7ebf\u6027\u9884\u6d4b\u503c\uff09\uff0c\u4e0e\u8f93\u5165\u81ea\u53d8\u91cf x \u76f8\u540c\u7684\u7ef4\u5ea6\u3002
        \u793a\u4f8b:
            y = self.linear_model(x=np.array([1, 2, 3]), 
                                  a=2, b=1)
            # \u8fd4\u56de [3.0, 5.0, 7.0]
        """
        return a * x + b  # \u8ba1\u7b97\u7ebf\u6027\u51fd\u6570
    
    def exponential_decay_model(self, x=np.array([0, 1, 2, 3]), 
                                a=10.0, b=0.5, c=1.0):
        """\u6307\u6570\u8870\u51cf\u6a21\u578b\uff0c\u7528\u4e8e\u8ba1\u7b97\u7ed9\u5b9a\u81ea\u53d8\u91cf\u7684\u56e0\u53d8\u91cf\u503c\u3002
        \u53c2\u6570:
            - x (np.ndarray): \u81ea\u53d8\u91cf\u7684\u4e00\u7ef4\u6570\u7ec4\u6216\u6807\u91cf\u3002
            - a (float): \u6307\u6570\u8870\u51cf\u7684\u521d\u59cb\u503c\uff0c\u8868\u793a\u81ea\u53d8\u91cf\u5bf9\u56e0\u53d8\u91cf\u7684\u5f71\u54cd\u5f3a\u5ea6\u3002
            - b (float): \u8870\u51cf\u7387\uff0c\u8868\u793a\u56e0\u53d8\u91cf\u968f\u81ea\u53d8\u91cf\u589e\u52a0\u7684\u8870\u51cf\u901f\u7387\u3002
            - c (float): \u672b\u6001\u503c\uff0c\u8868\u793a\u81ea\u53d8\u91cf\u8d8b\u4e8e\u65e0\u7a77\u5927\u65f6\u7684\u56e0\u53d8\u91cf\u503c\u3002
        \u8fd4\u56de:
            np.ndarray: \u6839\u636e\u6307\u6570\u8870\u51cf\u51fd\u6570\u8ba1\u7b97\u5f97\u5230\u7684\u56e0\u53d8\u91cf\u503c\uff0c\u4e0e\u8f93\u5165\u81ea\u53d8\u91cf x \u76f8\u540c\u7684\u7ef4\u5ea6\u3002
        \u793a\u4f8b:
            y = self.exponential_decay_model(x=np.array([0, 1, 2, 3]), 
                                             a=10.0, b=0.5, c=1.0)
            # \u8fd4\u56de [10.0, 6.066, 3.678, 2.237]
        """
        return a * np.exp(-b * x) + c  # \u8ba1\u7b97\u6307\u6570\u8870\u51cf\u6a21\u578b
    
    def get_rSquared_rmse(self, y_true=np.array([3, -0.5, 2, 7]), 
                          y_pred=np.array([2.5, 0.0, 2, 8])):
        """\u8ba1\u7b97\u6a21\u578b\u9884\u6d4b\u7ed3\u679c\u7684\u62df\u5408\u4f18\u5ea6 (R\u00b2) \u548c\u5747\u65b9\u6839\u8bef\u5dee (RMSE)\u3002
        \u53c2\u6570:
            - y_true (np.ndarray): \u5b9e\u9645\u503c\u7684\u4e00\u7ef4\u6570\u7ec4\uff0c\u8868\u793a\u771f\u5b9e\u76ee\u6807\u503c\u3002
            - y_pred (np.ndarray): \u9884\u6d4b\u503c\u7684\u4e00\u7ef4\u6570\u7ec4\uff0c\u8868\u793a\u6a21\u578b\u7684\u8f93\u51fa\u3002
        \u8fd4\u56de:
            - tuple: \u5305\u542b\u4e24\u4e2a\u5143\u7d20\u7684\u5143\u7ec4\uff1a
                - rSquared (float): \u62df\u5408\u4f18\u5ea6 (R\u00b2) \u503c\uff0c\u8868\u793a\u6a21\u578b\u89e3\u91ca\u7684\u65b9\u5dee\u6bd4\u4f8b\u3002
                - rmse (float): \u5747\u65b9\u6839\u8bef\u5dee (RMSE)\uff0c\u8868\u793a\u9884\u6d4b\u503c\u4e0e\u771f\u5b9e\u503c\u4e4b\u95f4\u7684\u5e73\u5747\u8bef\u5dee\u3002
        \u629b\u51fa:
            - ValueError: \u5982\u679c\u8f93\u5165\u6570\u7ec4\u7684\u957f\u5ea6\u4e0d\u5339\u914d\uff0c\u5c06\u5f15\u53d1\u503c\u9519\u8bef\u3002
            - TypeError: \u5982\u679c\u8f93\u5165\u7684\u53c2\u6570\u4e0d\u662f NumPy \u6570\u7ec4\uff0c\u5c06\u5f15\u53d1\u7c7b\u578b\u9519\u8bef\u3002
        \u793a\u4f8b:
            r_squared, rmse = self.get_rSquared_rmse(y_true=np.array([3, -0.5, 2, 7]), 
                                                     y_pred=np.array([2.5, 0.0, 2, 8]))
        """
        # y_true\u662f\u771f\u5b9e\u503c\uff0cy_pred\u662f\u6a21\u578b\u9884\u6d4b\u503c
        rSquared = 1 - np.sum((y_true - y_pred) ** 2) / np.sum((y_true - np.mean(y_true)) ** 2) # \u62df\u5408\u4f18\u5ea6/\u51b3\u5b9a\u7cfb\u6570
        rmse = np.sqrt(np.mean((y_true - y_pred) ** 2)) # \u5747\u65b9\u6839\u8bef\u5dee
        return rSquared, rmse
    
    def get_fitting_infos(self, Xs0, Ys0, funcX, initial_params=None):
        """\u901a\u8fc7\u63d0\u4f9b\u7684\u51fd\u6570\u5bf9\u6570\u636e\u8fdb\u884c\u62df\u5408\uff0c\u5e76\u8fd4\u56de\u62df\u5408\u53c2\u6570\u53ca\u76f8\u5173\u7edf\u8ba1\u4fe1\u606f\u3002
        \u53c2\u6570:
            - Xs0 (np.ndarray): \u81ea\u53d8\u91cf\u7684\u4e00\u7ef4\u6570\u7ec4\uff0c\u8868\u793a\u5f85\u62df\u5408\u7684\u6570\u636e\u70b9\u3002
            - Ys0 (np.ndarray): \u56e0\u53d8\u91cf\u7684\u4e00\u7ef4\u6570\u7ec4\uff0c\u8868\u793a\u76ee\u6807\u6570\u636e\u70b9\u3002
            - funcX (callable): \u62df\u5408\u51fd\u6570\uff0c\u63a5\u53d7\u81ea\u53d8\u91cf\u53ca\u53c2\u6570\u4f5c\u4e3a\u8f93\u5165\u7684\u51fd\u6570\u3002
            - initial_params (list, \u53ef\u9009): \u521d\u59cb\u53c2\u6570\u503c\u7684\u5217\u8868\uff0c\u9ed8\u8ba4\u503c\u4e3a None\u3002\u5982\u679c\u63d0\u4f9b\uff0c\u51fd\u6570\u5c06\u5728\u62df\u5408\u8fc7\u7a0b\u4e2d\u4f7f\u7528\u8fd9\u4e9b\u521d\u59cb\u53c2\u6570\u3002
        \u8fd4\u56de:
            - tuple: \u5305\u542b\u4e94\u4e2a\u5143\u7d20\u7684\u5143\u7ec4\uff1a
                - popt (np.ndarray): \u62df\u5408\u5f97\u5230\u7684\u6700\u4f73\u53c2\u6570\u503c\u6570\u7ec4\u3002
                - Xs1 (np.ndarray): \u7528\u4e8e\u62df\u5408\u7684\u81ea\u53d8\u91cf\u6570\u636e\u70b9\u6570\u7ec4\uff0c\u751f\u6210\u7684\u7b49\u95f4\u9694\u70b9\u3002
                - Ys1 (np.ndarray): \u6839\u636e\u62df\u5408\u53c2\u6570\u751f\u6210\u7684\u5bf9\u5e94\u56e0\u53d8\u91cf\u6570\u636e\u70b9\u6570\u7ec4\u3002
                - rSquared (float): \u62df\u5408\u4f18\u5ea6 (R\u00b2) \u503c\uff0c\u8868\u793a\u6a21\u578b\u5bf9\u6570\u636e\u7684\u89e3\u91ca\u80fd\u529b\u3002
                - rmse (float): \u5747\u65b9\u6839\u8bef\u5dee (RMSE)\uff0c\u8868\u793a\u9884\u6d4b\u503c\u4e0e\u771f\u5b9e\u503c\u4e4b\u95f4\u7684\u5e73\u5747\u8bef\u5dee\u3002
        \u629b\u51fa:
            - RuntimeError: \u5982\u679c\u62df\u5408\u8fc7\u7a0b\u65e0\u6cd5\u5b8c\u6210\uff0c\u5c06\u5f15\u53d1\u8fd0\u884c\u65f6\u9519\u8bef\u3002
            - ValueError: \u5982\u679c\u8f93\u5165\u6570\u636e\u7684\u5f62\u72b6\u4e0d\u4e00\u81f4\uff0c\u5c06\u5f15\u53d1\u503c\u9519\u8bef\u3002
        \u793a\u4f8b:
            popt, Xs1, Ys1, r_squared, rmse = get_fitting_infos(Xs0=np.array([1, 2, 3, 4, 5]), 
                                                                Ys0=np.array([2.5, 2.0, 1.5, 1.0, 0.5]), 
                                                                model_func, 
                                                                initial_params=[1, 1, 0.1])
        """
        # \u83b7\u5f97\u62df\u5408\u6570\u636e
        import scipy.optimize as optimize
        """\u5fc5\u8981\u65f6\u9700\u8981\u8bbe\u7f6e\u521d\u59cb\u503c\u624d\u80fd\u83b7\u5f97\u62df\u5408\u89e3\uff0c\u4e00\u822c\u5f62\u5f0f\u4e3ainitial_params=[1,1,0.1]"""
        if initial_params is None:
            popt, pcov = optimize.curve_fit(funcX, Xs0, Ys0)
            print('\u62df\u5408\u53c2\u6570\u4e3a\uff1a', popt)  # \u4f7f\u7528optimize.curve_fit()\u51fd\u6570\u8fdb\u884c\u62df\u5408\uff0c\u5e76\u8fd4\u56de\u62df\u5408\u7ed3\u679c\u3002
        else:
            popt, pcov = optimize.curve_fit(funcX, Xs0, Ys0, p0=initial_params)
            print('\u62df\u5408\u53c2\u6570\u4e3a\uff1a', popt)  # \u4f7f\u7528optimize.curve_fit()\u51fd\u6570\u8fdb\u884c\u62df\u5408\uff0c\u5e76\u8fd4\u56de\u62df\u5408\u7ed3\u679c\u3002
        
        Xs1 = np.linspace(min(Xs0), max(Xs0), 50)  # \u751f\u6210\u7b49\u95f4\u9694\u7684\u81ea\u53d8\u91cf\u6570\u636e\u70b9
        Ys1 = funcX(Xs1, *popt)  # \u8ba1\u7b97\u54cd\u5e94\u53d8\u91cf\u7684\u62df\u5408\u503c
        rSquared, rmse = self.get_rSquared_rmse(Ys0, funcX(Xs0, *popt))
        print('\u62df\u5408\u4f18\u5ea6\u4e3a\uff1a', rSquared, '\u5747\u65b9\u6839\u8bef\u5dee\u4e3a\uff1a', rmse)
        return popt, Xs1, Ys1, rSquared, rmse
    
    def plot_fractalDimensions(self, Xs0, Ys0, 
                               labelsx='x', labelsy='y', 
                               title=None, show=True):
        """\u7ed8\u5236\u5206\u5f62\u7ef4\u6570\u7684\u62df\u5408\u66f2\u7ebf\uff0c\u5e76\u5c55\u793a\u771f\u5b9e\u503c\u53ca\u62df\u5408\u7ed3\u679c\u3002
        \u6b64\u51fd\u6570\u4f1a\u4f7f\u7528\u7ed9\u5b9a\u7684\u81ea\u53d8\u91cf Xs0 \u548c\u56e0\u53d8\u91cf Ys0 \u7ed8\u5236\u6563\u70b9\u56fe\uff0c\u5e76\u901a\u8fc7\u5b9a\u4e49\u7684\u62df\u5408\u51fd\u6570\u5bf9\u6570\u636e\u8fdb\u884c\u62df\u5408\u3002\u62df\u5408\u7ed3\u679c\u5c06\u88ab\u7ed8\u5236\u5728\u540c\u4e00\u56fe\u5f62\u4e2d\uff0c\u5e76\u8f93\u51fa\u62df\u5408\u53c2\u6570\u548c\u62df\u5408\u4f18\u5ea6\uff08R\u00b2\uff09\u3002
        \u53c2\u6570:
            - Xs0 (np.ndarray): \u81ea\u53d8\u91cf\u7684\u6570\u636e\u70b9\uff08x\u5750\u6807\uff09\uff0c\u4e00\u7ef4\u6570\u7ec4\u3002
            - Ys0 (np.ndarray): \u56e0\u53d8\u91cf\u7684\u6570\u636e\u70b9\uff08y\u5750\u6807\uff09\uff0c\u4e00\u7ef4\u6570\u7ec4\u3002
            - labelsx (str): x\u8f74\u6807\u7b7e\uff0c\u9ed8\u8ba4\u4e3a 'x'\uff0c\u53ef\u8bbe\u7f6e\u4e3a\u4efb\u4f55\u81ea\u5b9a\u4e49\u540d\u79f0\u3002
            - labelsy (str): y\u8f74\u6807\u7b7e\uff0c\u9ed8\u8ba4\u4e3a 'y'\uff0c\u53ef\u8bbe\u7f6e\u4e3a\u4efb\u4f55\u81ea\u5b9a\u4e49\u540d\u79f0\u3002
        \u8fd4\u56de:
            None: \u8be5\u51fd\u6570\u4e0d\u8fd4\u56de\u4efb\u4f55\u503c\uff0c\u800c\u662f\u76f4\u63a5\u5728\u56fe\u5f62\u4e0a\u7ed8\u5236\u7ed3\u679c\u3002
        \u793a\u4f8b:
            Xs = np.linspace(0, 10, 20)  # \u81ea\u53d8\u91cf\uff0c\u521b\u5efa20\u4e2a\u70b9
            Xs = 2.5 * Xs + np.random.normal(0, 1.5, size=Xs.shape)  # \u56e0\u53d8\u91cf\uff0c\u5e26\u6709\u968f\u673a\u566a\u58f0\u7684\u7ebf\u6027\u5173\u7cfb
            Xs = np.linspace(1, 100, 100)  # \u81ea\u53d8\u91cf\uff0c\u907f\u514d0\u4ee5\u4fbf\u53d6\u5bf9\u6570
            Ys = 2 * np.log(Xs) + np.random.normal(0, 0.5, Xs.shape)  # \u56e0\u53d8\u91cf\uff0c\u7ebf\u6027\u5173\u7cfb\u52a0\u4e0a\u566a\u58f0
            self.plot_fractalDimensions(Xs0=Xs, 
                                        Ys0=Ys, 
                                        labelsx='log(r)', 
                                        labelsy='log(n)', 
                                        title=None,
                                        show=False)
        """
        import matplotlib.pyplot as plt
        """\u8ba1\u7b97\u5bf9\u6570\u503c log"""
        Xs0, Ys0 = np.log(Xs0), np.log(Ys0)
        # \u5b9a\u4e49\u989c\u8272\u5217\u8868
        colors_list = ['r', 'b', 'g', 'k', '#FF00FF']
        # \u8bbe\u7f6e\u7ed8\u56fe\u6846\u67b6
        fig = self.plot_setup_for_figi(figi=None, figi_size=(175, 90))
        # \u521b\u5efa\u5b50\u56fe
        axi = fig.add_subplot(2,3,1)
        # \u7ed8\u5236\u771f\u5b9e\u503c\u7684\u6563\u70b9
        plt.scatter(Xs0, Ys0, marker='*', color='k', label='xy_true') 
        # \u51c6\u5907\u62df\u5408\u51fd\u6570\u5217\u8868
        funcs_list = [self.linear_model]
        infos_list = []
        # \u5faa\u73af\u6bcf\u4e2a\u62df\u5408\u51fd\u6570\u8fdb\u884c\u62df\u5408\u5e76\u7ed8\u56fe
        for i in range(len(funcs_list)):
            # \u83b7\u53d6\u62df\u5408\u7684\u53c2\u6570\u548c\u62df\u5408\u4fe1\u606f
            popti, Xsi, Ysi, rSquaredi, rmsei = self.get_fitting_infos(Xs0, Ys0, funcs_list[i], initial_params=[1, 0.1])
            # \u7ed8\u5236\u62df\u5408\u7ed3\u679c
            plt.plot(Xsi, Ysi, color=colors_list[i], linestyle='-', linewidth=0.8)
            # \u6536\u96c6\u62df\u5408\u4fe1\u606f
            infos_list.append([s[:6] for s in popti.astype(str)] + list([rSquaredi.astype(str)[:6]]))
        
        # \u8f93\u51fa\u7b2c\u4e00\u4e2a\u51fd\u6570\u7684\u62df\u5408\u4fe1\u606f
        print(infos_list[0])
        # \u8bbe\u7f6e\u56fe\u4f8b\u6807\u7b7e
        labels_list = ['data', 'log(n)=%s*log(r)+%s R$^2$=%s' % tuple(infos_list[0])]
        # \u8bbe\u7f6e\u8f74\u6807\u7b7e
        plt.xlabel(labelsx); plt.ylabel(labelsy)
        # \u6dfb\u52a0\u81ea\u5b9a\u4e49\u516c\u5f0f\u7684\u6ce8\u91ca\uff08\u88ab\u6ce8\u91ca\u6389\uff09
        # plt.text(x=min(Xs0), y=min(Ys0), s='y=1.8\u00d710$^{7}$\u00b7x$^{-1.5}$ R${^2}$=0.99')
        # \u521b\u5efa\u56fe\u4f8b\uff0c\u5e76\u8bbe\u7f6e\u56fe\u4f8b\u7684\u4f4d\u7f6e\u548c\u683c\u5f0f
        fig.legend(loc='center', labels=labels_list, ncol=6, frameon=False)
        # \u8c03\u6574\u56fe\u5e03\u5c40\uff0c\u907f\u514d\u91cd\u53e0
        fig.tight_layout()
        if title==None:
            # \u663e\u793a\u65f6\u95f4\u3001\u4fdd\u5b58\u8bbe\u7f6e
            self.plot_show_save(save_name='test_plot', 
                                save_dpi=None, show_time=0)
            self.data2pkl(data=fig, pklPath = r"test_plot.pkl")
        else:
            # \u663e\u793a\u65f6\u95f4\u3001\u4fdd\u5b58\u8bbe\u7f6e
            self.plot_show_save(save_name=title, 
                                save_dpi=None, show_time=0)
            self.data2pkl(data=fig, pklPath = title+r".pkl")
        
        if show:
            pass
        else:
            # \u5173\u95ed\u5f53\u524d\u56fe\u5f62\u7a97\u53e3
            plt.close()
        
        return popti[0]
    
    #%%%===\u4e91\u56fe/\u9ad8\u7a0b\u56fe/\u66f2\u9762\u56fe
    def plot_heat(self, fig=None, fig_size=(175, 135), location=(3, 3, 1),
                  save_name="\u70ed\u529b\u56fe", 
                  grid_z=np.random.rand(3, 3), annot=True, 
                  labelsx='Xs', XLabels=['x1', 'x2', 'x3'],
                  labelsy='Ys', YLabels=['y1', 'y2', 'y3'],
                  cmap='coolwarm'):
        """\u7ed8\u5236\u4e8c\u7ef4\u70ed\u529b\u56fe\u3002
        \u53c2\u6570:
            - grid_z : numpy.ndarray, \u4e8c\u7ef4\u7f51\u683c\u6570\u636e,\u7528\u4e8e\u751f\u6210\u70ed\u529b\u56fe\u3002
            - labelsx : str, optional, x\u8f74\u6807\u7b7e,\u9ed8\u8ba4\u4e3a 'x'\u3002
            - labelsy : str, optional, y\u8f74\u6807\u7b7e,\u9ed8\u8ba4\u4e3a 'y'\u3002
            - labels : str, optional, \u56fe\u4f8b\u6807\u7b7e,\u9ed8\u8ba4\u4e3a 'txti'\u3002
        \u8fd4\u56de:
            \u65e0
        \u793a\u4f8b\uff1a
            figi_heat = self.plot_heat(fig=None, fig_size=(175, 135), location=(3, 3, 1),
                                       save_name="\u70ed\u529b\u56fe", 
                                       grid_z=np.random.rand(3, 3), annot=True, 
                                       labelsx='Xs', XLabels=['x1', 'x2', 'x3'],
                                       labelsy='Ys', YLabels=['y1', 'y2', 'y3'],
                                       cmap='coolwarm') # gray_r
        """
        # \u8bbe\u7f6e\u753b\u5e03\u5c3a\u5bf8\u53ca\u7ed8\u56fe\u4f4d\u7f6e
        fig = self.plot_setup_for_figi(figi=fig, figi_size=fig_size)
        # \u521b\u5efa\u5b50\u56fe
        axi = plt.subplot(*location, frameon=True)
        # \u7ed8\u5236\u70ed\u529b\u56fe
        heatmap = sns.heatmap(grid_z,
                              cmap=cmap,
                              annot=annot,
                              fmt='.2f',
                              xticklabels=XLabels,
                              yticklabels=YLabels,
                              ax=axi)
        # \u8bbe\u7f6e\u5750\u6807\u8f74\u6807\u7b7e
        plt.xlabel(labelsx, fontsize=8)
        plt.ylabel(labelsy, fontsize=8)
        # \u8c03\u6574\u56fe\u5f62\u5e03\u5c40,\u6d88\u9664\u5b50\u56fe\u4e4b\u95f4\u7684\u95f4\u9699
        fig.tight_layout()
        # \u663e\u793a\u65f6\u95f4\u3001\u4fdd\u5b58\u8bbe\u7f6e
        self.plot_show_save(save_name=save_name, 
                            save_dpi=None, show_time=0)
        return fig
    
    def plot_contour(self, fig=None, fig_size=(175, 135), location=(3, 3, 1),
                     save_name="\u7b49\u503c\u7ebf\u56fe", 
                     Xs=np.random.rand(100)*10, Ys=np.random.rand(100)*5, 
                     Zs=np.sin(np.random.rand(100)*10) + np.cos(np.random.rand(100)*5), 
                     show_lines=False, show_scatters=False, cmap='coolwarm',
                     labelsx='Xs', labelsy='Ys', 
                     grid_resolution=100, interp_method='linear'):
        """\u81ea\u52a8\u7f51\u683c\u5316\u7ed8\u5236\u4e8c\u7ef4\u66f2\u9762\u5e73\u9762\u56fe
        \u53c2\u6570:
            - Xs (array): \u539f\u59cb\u6570\u636ex\u5750\u6807 (1D/2D)
            - Ys (array): \u539f\u59cb\u6570\u636ey\u5750\u6807 (1D/2D)
            - Zs (array): \u5bf9\u5e94\u5750\u6807\u70b9\u7684z\u503c (\u9700\u4e0eXs/Ys\u540c\u7ef4\u5ea6)
            - grid_resolution (int): \u7f51\u683c\u5206\u8fa8\u7387 (\u6bcf\u8f74\u70b9\u6570)
            - interp_method (str): \u63d2\u503c\u65b9\u6cd5 {'linear', 'cubic', 'nearest'}
        \u793a\u4f8b:
            fig_contour = self.plot_contour(fig=None, fig_size=(175, 135), location=(3, 3, 1),
                                            save_name="\u7b49\u503c\u7ebf\u56fe", 
                                            Xs=np.random.rand(100)*10, Ys=np.random.rand(100)*5, 
                                            Zs=np.sin(np.random.rand(100)*10) + np.cos(np.random.rand(100)*5), 
                                            show_lines=False, show_scatters=False, cmap='coolwarm',
                                            labelsx='Xs', labelsy='Ys', 
                                            grid_resolution=100, interp_method='linear')
        """
        # \u5c06\u8f93\u5165\u8f6c\u6362\u4e3anumpy\u6570\u7ec4
        Xs = np.asarray(Xs)
        Ys = np.asarray(Ys)
        Zs = np.asarray(Zs)
        # \u81ea\u52a8\u751f\u6210\u89c4\u5219\u7f51\u683c
        xi = np.linspace(Xs.min(), Xs.max(), grid_resolution)
        yi = np.linspace(Ys.min(), Ys.max(), grid_resolution)
        grid_x, grid_y = np.meshgrid(xi, yi)
        # \u6570\u636e\u7ef4\u5ea6\u5904\u7406 (\u5904\u7406\u6563\u4e71\u70b9\u6570\u636e)
        if Xs.ndim == 1 and Ys.ndim == 1 and Zs.ndim == 1:
            # \u6563\u4e71\u70b9\u63d2\u503c
            grid_z = scipy.interpolate.griddata((Xs, Ys), Zs, (grid_x, grid_y), method=interp_method)
        else:
            # \u5df2\u7f51\u683c\u5316\u6570\u636e\u76f4\u63a5\u4f7f\u7528
            grid_z = Zs
        
        # \u8bbe\u7f6e\u753b\u5e03\u5c3a\u5bf8\u53ca\u7ed8\u56fe\u4f4d\u7f6e
        fig = self.plot_setup_for_figi(figi=fig, figi_size=fig_size)
        # \u521b\u5efa\u5b50\u56fe
        axi = plt.subplot(*location, frameon=True)
        # \u7ed8\u5236\u7b49\u9ad8\u7ebf\u56fe
        contour = axi.contourf(grid_x, grid_y, grid_z, 
                               levels=20, cmap=cmap, alpha=1)
        if show_lines:
            # \u6dfb\u52a0\u7b49\u503c\u7ebf\u6807\u6ce8
            contour_lines = axi.contour(grid_x, grid_y, grid_z, 
                                        levels=10, colors='black', linewidths=0.5)
            axi.clabel(contour_lines, inline=True, fmt='%1.1f', fontsize=8)
        
        if show_scatters:
            # \u7ed8\u5236\u539f\u59cb\u6570\u636e\u70b9
            axi.scatter(Xs, Ys, c='red', s=10, edgecolor='black', 
                      label='\u539f\u59cb\u6570\u636e\u70b9', zorder=5)
        
        # \u6dfb\u52a0\u989c\u8272\u6761
        cbar = fig.colorbar(contour)
        cbar.set_label('Zs', rotation=90, labelpad=15)
        # \u5750\u6807\u8f74\u8bbe\u7f6e
        axi.set_xlabel(labelsx, fontsize=8)
        axi.set_ylabel(labelsy, fontsize=8)
        # \u8c03\u6574\u56fe\u5f62\u5e03\u5c40,\u6d88\u9664\u5b50\u56fe\u4e4b\u95f4\u7684\u95f4\u9699
        fig.tight_layout()
        # \u663e\u793a\u65f6\u95f4\u3001\u4fdd\u5b58\u8bbe\u7f6e
        self.plot_show_save(save_name=save_name, 
                            save_dpi=None, show_time=0)
        return fig
    
    def plot_surf3d(self, fig=None, fig_size=(175, 135), location=(3, 3, 1),
                    save_name="\u66f2\u9762\u6295\u5f71\u56fe", 
                    Xs=np.random.rand(100)*10, Ys=np.random.rand(100)*5, 
                    Zs=np.sin(np.random.rand(100)*10) + np.cos(np.random.rand(100)*5), 
                    show_lines=False, show_contf=False, cmap='coolwarm',
                    labelsx='Xs', labelsy='Ys', labelsz='Zs',
                    grid_resolution=100, interp_method='linear'):
        """\u81ea\u52a8\u7f51\u683c\u5316\u7ed8\u5236\u4e8c\u7ef4\u66f2\u9762\u5e73\u9762\u56fe
        \u53c2\u6570:
            - Xs (array): \u539f\u59cb\u6570\u636ex\u5750\u6807 (1D/2D)
            - Ys (array): \u539f\u59cb\u6570\u636ey\u5750\u6807 (1D/2D)
            - Zs (array): \u5bf9\u5e94\u5750\u6807\u70b9\u7684z\u503c (\u9700\u4e0eXs/Ys\u540c\u7ef4\u5ea6)
            - grid_resolution (int): \u7f51\u683c\u5206\u8fa8\u7387 (\u6bcf\u8f74\u70b9\u6570)
            - interp_method (str): \u63d2\u503c\u65b9\u6cd5 {'linear', 'cubic', 'nearest'}
        \u793a\u4f8b:
            fig_surf3d = self.plot_surf3d(fig=None, fig_size=(175, 135), location=(3, 3, 1),
                                          save_name="\u66f2\u9762\u6295\u5f71\u56fe", 
                                          Xs=np.random.rand(100)*10, Ys=np.random.rand(100)*5, 
                                          Zs=np.sin(np.random.rand(100)*10) + np.cos(np.random.rand(100)*5), 
                                          show_lines=False, show_contf=False, cmap='coolwarm',
                                          labelsx='Xs', labelsy='Ys', 
                                          grid_resolution=100, interp_method='linear')
        """
        # \u5c06\u8f93\u5165\u8f6c\u6362\u4e3anumpy\u6570\u7ec4
        Xs = np.asarray(Xs)
        Ys = np.asarray(Ys)
        Zs = np.asarray(Zs)
        # \u81ea\u52a8\u751f\u6210\u89c4\u5219\u7f51\u683c
        xi = np.linspace(Xs.min(), Xs.max(), grid_resolution)
        yi = np.linspace(Ys.min(), Ys.max(), grid_resolution)
        grid_x, grid_y = np.meshgrid(xi, yi)
        # \u6570\u636e\u7ef4\u5ea6\u5904\u7406 (\u5904\u7406\u6563\u4e71\u70b9\u6570\u636e)
        if Xs.ndim == 1 and Ys.ndim == 1 and Zs.ndim == 1:
            # \u6563\u4e71\u70b9\u63d2\u503c
            grid_z = scipy.interpolate.griddata((Xs, Ys), Zs, (grid_x, grid_y), method=interp_method)
        else:
            # \u5df2\u7f51\u683c\u5316\u6570\u636e\u76f4\u63a5\u4f7f\u7528
            grid_z = Zs
        
        # \u8bbe\u7f6e\u753b\u5e03\u5c3a\u5bf8\u53ca\u7ed8\u56fe\u4f4d\u7f6e
        fig = self.plot_setup_for_figi(figi=fig, figi_size=fig_size)
        # \u521b\u5efa\u5b50\u56fe
        # axi = plt.subplot(*location, frameon=True)
        axi = fig.add_subplot(*location, projection='3d')
        # \u7ed8\u5236\u4e09\u7ef4\u66f2\u9762
        surf = axi.plot_surface(grid_x, grid_y, grid_z, 
                                cmap=cmap,
                                alpha=0.8) # antialiased=True # \u6297\u952f\u9f7f\u6548\u679c
        if show_lines:
            # # \u6dfb\u52a0\u6295\u5f71\u7b49\u503c\u7ebf
            # contour = axi.contour(grid_x, grid_y, grid_z,
            #                       zdir='z', offset=np.nanmin(grid_z),
            #                       colors='k', linewidths=0.6)
            # axi.clabel(contour, inline=True, fmt='%.1f', fontsize=8)
            # \u7ed8\u5236\u7b49\u9ad8\u7ebf\u56fe
            print(np.nanmin(grid_z))
            contour = axi.contour(grid_x, grid_y, grid_z, 
                                  alpha=0.5, zdir='z', 
                                  offset=np.nanmin(grid_z), cmap='gist_earth')
            axi.clabel(contour, inline=True, fontsize=8)
            
        if show_contf:
            # # \u6dfb\u52a0\u6295\u5f71\u7b49\u9ad8\u586b\u5145\u56fe
            # contf = axi.contourf(grid_x, grid_y, grid_z,
            #                      zdir='z', offset=np.nanmin(grid_z),
            #                      cmap=cmap, alpha=0.5)
            # \u7ed8\u5236z\u65b9\u5411\u6295\u5f71\u586b\u5145\u56fe\uff0c\u7b49\u9ad8\u7ebf\u9762\u56fe\uff0c\u6295\u5230x-y\u5e73\u9762\uff0coffset\u4e3az\u6700\u5c0f\u503c\u3002
            contf = plt.contourf(grid_x, grid_y, grid_z, 
                                 alpha=0.5, zdir='z', 
                                 offset=np.nanmin(grid_z), cmap='gist_earth', 
                                 extend='both')  # \u753b\u56fe , zdir='z'  'coolwarm' 'rainbow' 'gist_earth'
        
        # \u5750\u6807\u8f74\u8bbe\u7f6e
        axi.set(xlabel=labelsx, ylabel=labelsy, zlabel=labelsz)
        # axi.set_title(f"\u4e09\u7ef4\u53ef\u89c6\u5316 (\u63d2\u503c\u65b9\u6cd5: {interp_method})")
        # \u6dfb\u52a0\u989c\u8272\u6761
        fig.colorbar(surf, ax=axi, label='Zs')
        # \u4f18\u5316\u663e\u793a\u89c6\u89d2
        axi.view_init(elev=25, azim=-45)
        # \u8c03\u6574\u56fe\u5f62\u5e03\u5c40,\u6d88\u9664\u5b50\u56fe\u4e4b\u95f4\u7684\u95f4\u9699
        fig.tight_layout()
        # \u663e\u793a\u65f6\u95f4\u3001\u4fdd\u5b58\u8bbe\u7f6e
        self.plot_show_save(save_name=save_name, 
                            save_dpi=None, show_time=0)
        return fig
    
    #%%%===\u52a8\u6001\u56fe
    def get_gifi_by_pngs(self, dir_path=r'path/to/directory',
                         duration=1, fps=1, 
                         gifi_name="output.gif"):
        """\u6839\u636e\u6307\u5b9a\u76ee\u5f55\u4e0b\u7684 PNG \u56fe\u50cf\u751f\u6210 GIF \u52a8\u753b\u3002
            https://blog.csdn.net/fahaihappy/article/details/118037444
        \u53c2\u6570:
            - dir_path (str): \u5305\u542b PNG \u56fe\u50cf\u7684\u76ee\u5f55\u8def\u5f84\u3002
            - duration (float): \u6bcf\u5e27\u4e4b\u95f4\u7684\u65f6\u95f4\u95f4\u9694\uff0c\u5355\u4f4d\u4e3a\u79d2\u3002\u9ed8\u8ba4\u503c\u4e3a 1 \u79d2\u3002
            - fps (int): \u6bcf\u79d2\u5e27\u6570\uff0c\u5373\u52a8\u753b\u7684\u64ad\u653e\u901f\u5ea6, \u9ed8\u8ba4\u503c\u4e3a 24
            - gifi_name (str): \u751f\u6210\u7684 GIF \u6587\u4ef6\u7684\u540d\u79f0\u3002
        \u793a\u4f8b\uff1a
            self.get_gifi_by_pngs(dir_path=r'path/to/directory',
                                  duration=1, fps=1, 
                                  gifi_name="output.gif")
        """
        dir_path = self.choiceDirPath(dirPath=dir_path)
        # \u83b7\u53d6\u6307\u5b9a\u76ee\u5f55\u4e0b\u7684\u6240\u6709 PNG \u56fe\u50cf\u6587\u4ef6
        filenames = glob.glob(os.path.join(dir_path, '*.png'))
        # \u6839\u636e\u6587\u4ef6\u540d\u4e2d\u7684\u6570\u5b57\u5bf9\u6587\u4ef6\u8def\u5f84\u8fdb\u884c\u6392\u5e8f
        sorted_filenames = self.get_sorted_fileNames_by_number(fileNames=filenames)
        # \u8bfb\u53d6\u7b2c\u4e00\u4e2a\u56fe\u50cf\u7684\u5c3a\u5bf8\uff0c\u7528\u4e8e\u8c03\u6574\u5176\u4ed6\u56fe\u50cf\u7684\u5c3a\u5bf8
        image0_size = cv2.imread(sorted_filenames[0]).shape
        # \u5b58\u653e\u8c03\u6574\u5c3a\u5bf8\u540e\u7684\u56fe\u7247\u7684\u5217\u8868
        images_list = list()
        # \u904d\u5386\u6392\u5e8f\u540e\u7684\u6587\u4ef6\u540d\uff0c\u8bfb\u53d6\u5e76\u8c03\u6574\u56fe\u50cf\u5c3a\u5bf8\u540e\u5b58\u5165 images_list
        for imagei_name in sorted_filenames:
            # \u4f7f\u7528 imageio \u8bfb\u53d6\u56fe\u50cf
            imagei = imageio.imread(imagei_name)
            # \u8c03\u6574\u56fe\u50cf\u5c3a\u5bf8\uff0c\u4f7f\u5176\u4e0e\u7b2c\u4e00\u4e2a\u56fe\u50cf\u7684\u5c3a\u5bf8\u76f8\u540c
            resized_imagei = cv2.resize(imagei, image0_size[:2][::-1])
            images_list.append(resized_imagei) 
        
        # \u4fdd\u5b58\u4e3a GIF \u6587\u4ef6
        imageio.mimsave(os.path.join(dir_path, gifi_name), images_list, 
                        format='GIF', duration=duration, fps=fps, loop=0)
        print(f"GIF \u6587\u4ef6 '{os.path.join(dir_path, gifi_name)}' \u5df2\u6210\u529f\u751f\u6210\uff01")
    
    def get_pngs_by_gifi(self, gifi_name=""):
        """\u5c06GIF\u56fe\u50cf\u62c6\u5206\u4e3a\u82e5\u5e72PNG\u5e27\u56fe\u50cf\u3002
        \u53c2\u6570:
            - gifi_name (str): \u8f93\u5165\u7684GIF\u6587\u4ef6\u8def\u5f84\u3002
        \u8fd4\u56de:
            - None: \u6b64\u51fd\u6570\u4e0d\u8fd4\u56de\u4efb\u4f55\u503c\uff0c\u4f46\u4f1a\u5728\u6307\u5b9a\u76ee\u5f55\u4e2d\u4fdd\u5b58PNG\u6587\u4ef6\u3002
        \u629b\u51fa:
            - FileNotFoundError: \u5982\u679c\u63d0\u4f9b\u7684GIF\u6587\u4ef6\u4e0d\u5b58\u5728\u3002
        \u793a\u4f8b:
            self.get_pngs_by_gifi(gifi_name, dir_path)
        """
        gifi_name, dirPath = self.choiceFilePath(gifi_name)
        # \u6253\u5f00GIF\u56fe\u50cf
        img = PIL.Image.open(gifi_name)
        # \u904d\u5386GIF\u4e2d\u7684\u6bcf\u4e00\u5e27
        for ind, frame in enumerate(PIL.ImageSequence.all_frames(img)):
            # \u4fdd\u5b58\u6bcf\u4e00\u5e27\u56fe\u50cf\u4e3aPNG\u683c\u5f0f\uff0c\u6587\u4ef6\u540d\u683c\u5f0f\u4e3a\u201c000.png\u201d\uff0c \u201c001.png\u201d\u7b49
            frame.save(os.path.join(dirPath, "%03d.png" % ind))
    
    #%%%===\u79bb\u6563\u88c2\u7f1d\u3010\u7ebf\u3011\u7f51\u7edc\u5efa\u6a21\u76f8\u5173\u56fe\uff1a\u7f1d\u7f51\u663e\u793a\uff0c\u73ab\u7470\u56fe\uff0c\u5c40\u90e8\u88c2\u7f1d\u5f3a\u5ea6\u56fe
    def plot_typed_polylines2d(self, fig=None, fig_size=(175, 90), location=(2, 3, 1), 
                               save_name="\u4e8c\u7ef4\u591a\u6761\u591a\u6bb5\u7ebf\u70b9\u56fe", 
                               bbox2d = [0,0,100,100], 
                               polylines2d_list=[np.array([[0, 0], [1, 1], [2, 2]]),
                                                 np.array([[1, 0], [1, 3], [5, 2]])], 
                               colortypes_np=np.arange(0, 1000, 1),
                               linewidths_np=np.ones(10000),
                               labelsx='x', labelsy='y', show_time=10):
        """\u7ed8\u52362D\u7ebf\u6761\u53ca\u5176\u53c2\u6570\u8bbe\u7f6e\u3002
        \u53c2\u6570:
            - dfn2d_curve_points_dict (dict of np.ndarray): \u6bcf\u6761\u7ebf\u7684\u70b9\u4e91\u5750\u6807\u5217\u8868\uff0c\u5f62\u72b6\u4e3a (N, 2)\u3002
            - bbox2d (list): \u5750\u6807\u8f74\u8303\u56f4\uff0c\u683c\u5f0f\u4e3a [xmin, xmax, ymin, ymax]\u3002
            - figname (str): \u4fdd\u5b58\u56fe\u50cf\u7684\u6587\u4ef6\u540d\uff0c\u4e0d\u5305\u542b\u6269\u5c55\u540d\u3002
            - colortypes_np (np.ndarray, \u53ef\u9009): \u6307\u5b9a\u7ebf\u6761\u989c\u8272\u7684\u7d22\u5f15\uff0c\u9ed8\u8ba4\u4e3a\u5168\u96f6\u6570\u7ec4\u3002
            - linewidths_np (np.ndarray, \u53ef\u9009): \u6307\u5b9a\u7ebf\u6761\u5bbd\u5ea6\uff0c\u9ed8\u8ba4\u4e3a\u51681\u6570\u7ec4\u3002
        \u8fd4\u56de:
            - None
        \u793a\u4f8b:
            figi_polylines2d = self.plot_typed_polylines2d(fig=None, fig_size=(175, 90), location=(2, 3, 1), 
                                                           save_name="\u4e8c\u7ef4\u591a\u6761\u591a\u6bb5\u7ebf\u70b9\u56fe", 
                                                           bbox2d = None, 
                                                           polylines2d_list=[np.array([[0, 0], [1, 1], [2, 2]]),
                                                                             np.array([[1, 0], [1, 3], [5, 2]])], 
                                                           colortypes_np=["00","00"],
                                                           linewidths_np=np.ones(10000),
                                                           labelsx='x', labelsy='y')
            figi_polylines2d = self.plot_typed_polylines2d(fig=figi_polylines2d, fig_size=(175, 90), location=(2, 3, 2), 
                                                           save_name="\u4e8c\u7ef4\u591a\u6761\u591a\u6bb5\u7ebf\u70b9\u56fe", 
                                                           bbox2d = None, 
                                                           polylines2d_list=[np.array([[0, 0], [1, 1], [2, 2]]),
                                                                             np.array([[1, 0], [1, 3], [5, 2]])], 
                                                           colortypes_np=["01","11"],
                                                           linewidths_np=np.ones(10000),
                                                           labelsx='x', labelsy='y')
            figi_polylines2d = self.plot_typed_polylines2d(fig=figi_polylines2d, fig_size=(175, 90), location=(2, 3, 3), 
                                                           save_name="\u4e8c\u7ef4\u591a\u6761\u591a\u6bb5\u7ebf\u70b9\u56fe", 
                                                           bbox2d = None, 
                                                           polylines2d_list=[np.array([[0, 0], [1, 1], [2, 2]]),
                                                                             np.array([[1, 0], [1, 3], [5, 2]])], 
                                                           colortypes_np=np.arange(0, 1000, 1),
                                                           linewidths_np=np.ones(10000),
                                                           labelsx='x', labelsy='y')
            figi_polylines2d = self.plot_typed_polylines2d(fig=None, fig_size=(175, 90), location=(1, 1, 1), 
                                                           save_name="\u4e8c\u7ef4\u591a\u6761\u591a\u6bb5\u7ebf\u70b9\u56fe", 
                                                           bbox2d = [0,0,5,5], 
                                                           polylines2d_list=[np.array([[0, 0], [1, 1], [2, 2]]),
                                                                             np.array([[1, 0], [1, 3], [5, 2]])], 
                                                           colortypes_np=["31","11"],
                                                           linewidths_np=np.ones(10000),
                                                           labelsx='x', labelsy='y')
        """
        if bbox2d:
            fig_size = (fig_size[0], fig_size[0]*bbox2d[2]/bbox2d[3]) # \u6309\u9884\u8bbe\u5750\u6807\u8303\u56f4\u4fee\u6539\u56fe\u7eb8\u5c3a\u5bf8
            # print(fig_size)
        
        colortypes_np = np.array(colortypes_np) # \u8003\u8651\u5b57\u7b26\u7c7b\u578b
        unique_colors, inverse = np.unique(colortypes_np, return_inverse=True)
        colorindexes_np = inverse.tolist() # \u5b57\u7b26\u7c7b\u578b\u8f6c\u6362\u4e3a\u552f\u4e00\u503c\u7d22\u5f15\u7c7b\u578b
        len_unique_colors = len(unique_colors) # \u88c2\u7eb9\u989c\u8272\u5206\u7c7b\u6570
        # \u5efa\u7acb\u300c\u989c\u8272\u552f\u4e00\u503c \u2192 \u6807\u7b7e\u6587\u672c\u300d\u7684\u6620\u5c04
        # \u5047\u8bbe colortypes_np \u662f\u539f\u59cb\u5206\u7c7b\uff08\u5982\u5b57\u7b26\u6570\u7ec4\uff09\uff0cunique_colors \u4e0e colortypes_np \u987a\u5e8f\u4e00\u81f4
        unique_labels = [colortypes_np[np.argmax(inverse == idx)] for idx in range(len(unique_colors))]
        # \u751f\u6210\u989c\u8272\u5217\u8868\uff1a\u5c0f\u4e8e\u7b49\u4e8e20\u7c7b\u65f6\u91c7\u7528tab20\uff0c\u5426\u5219\u91c7\u7528coolwarm
        if len_unique_colors<=20:
            cmap = plt.get_cmap("tab20")
        else:
            cmap = plt.get_cmap("coolwarm")
        
        unique_colors_list = cmap(np.linspace(0, 1, len_unique_colors)) # \u751f\u6210\u552f\u4e00\u989c\u8272\u5217\u8868
        # \u8bbe\u7f6e\u753b\u5e03\u5c3a\u5bf8\u53ca\u7ed8\u56fe\u4f4d\u7f6e
        fig = self.plot_setup_for_figi(figi=fig, figi_size=fig_size)
        axi = fig.add_subplot(*location)
        # \u8bbe\u7f6ex\u8f74\u548cy\u8f74\u7684\u523b\u5ea6\u5b57\u4f53\u5927\u5c0f\u4e3a8
        axi.tick_params(axis='both', which='major', labelsize=8)
        # 1. \u521d\u59cb\u5316\u5b57\u5178\u6765\u8ddf\u8e2a\u5df2\u6dfb\u52a0\u5230\u56fe\u4f8b\u7684\u6807\u7b7e
        legend_handles = {}  # \u5b58\u50a8\u6bcf\u4e2a\u552f\u4e00\u6807\u7b7e\u7684\u7b2c\u4e00\u4e2a Artist \u5bf9\u8c61
        legend_labels = {}   # \u5b58\u50a8\u6bcf\u4e2a\u552f\u4e00\u6807\u7b7e\u7684\u6587\u672c
        for i in range(len(polylines2d_list)):
            polylinei2d_np = polylines2d_list[i]
            current_label = unique_labels[colorindexes_np[i]]
            color_index = colorindexes_np[i]
            # \u7ed8\u56fe\u5e76\u83b7\u53d6\u7ebf\u7684\u5bf9\u8c61\uff08plt.plot \u8fd4\u56de\u5217\u8868\uff0c\u53d6\u7b2c\u4e00\u4e2a\u5143\u7d20\uff09
            line_obj = plt.plot(polylinei2d_np[:, 0], 
                                polylinei2d_np[:, 1],
                                color=unique_colors_list[color_index],  # unique_colors_list[color_index] # "black"
                                linewidth=linewidths_np[i]
                                )[0]  # \u5173\u952e\uff1a\u53d6 plot \u8fd4\u56de\u5217\u8868\u7684\u7b2c\u4e00\u4e2a\u5143\u7d20\uff08\u7ebf\u7684\u5bf9\u8c61\uff09
            
            # \u53ea\u6709\u5f53\u6807\u7b7e\u9996\u6b21\u51fa\u73b0\u65f6\u624d\u6dfb\u52a0\u5230\u56fe\u4f8b
            if current_label not in legend_handles:
                legend_handles[current_label] = line_obj
                legend_labels[current_label] = current_label
        
        # 2. \u4ece\u5b57\u5178\u4e2d\u63d0\u53d6 handles \u548c labels \u7528\u4e8e\u56fe\u4f8b
        handles = list(legend_handles.values())
        labels = list(legend_labels.values())
        # 3. \u8c03\u7528 plt.legend()\uff0c\u4f7f\u7528\u552f\u4e00\u7684 handles \u548c labels
        if len(handles)<=20 and len(handles)>1:
            plt.legend(handles=handles, 
                       labels=labels, 
                       bbox_to_anchor=(1.05, 1),  # \u56fe\u4f8b\u4f4d\u7f6e\uff08\u5916\u53f3\u4e0a\u89d2\uff09
                       loc='upper center', 
                       fontsize=8)
        
        plt.xlabel(labelsx, fontsize=8)
        plt.ylabel(labelsy, fontsize=8)
        fig.tight_layout() # h_pad\u8c03\u6574\u4e0a\u4e0b\u56fe\u95f4\u8dddpad=0, w_pad=0, h_pad=0
        if bbox2d:
            plt.xlim(bbox2d[0], bbox2d[2])
            plt.ylim(bbox2d[1], bbox2d[3])
            # \u53bb\u9664\u56fe\u50cf\u5468\u56f4\u7684\u767d\u8fb9\u548c\u5750\u6807\u8f74
            plt.axis('off')  
            # plt.gcf().set_size_inches(512.0/100, 512.0/100)  # \u8bbe\u7f6e\u56fe\u50cf\u5927\u5c0f
            plt.gca().xaxis.set_major_locator(plt.NullLocator()) 
            plt.gca().yaxis.set_major_locator(plt.NullLocator()) 
            # \u8c03\u6574 Layout
            plt.tight_layout()
            plt.subplots_adjust(top=1, bottom=0, left=0, right=1, hspace=0, wspace=0) 
            plt.margins(0, 0)
        
        # \u663e\u793a\u65f6\u95f4\u3001\u4fdd\u5b58\u8bbe\u7f6e
        self.plot_show_save(save_name=save_name, 
                            save_dpi=70, show_time=show_time)
        return fig
    
    def plot_polylines3d(self, fig=None, fig_size=(175, 90), location=(2, 3, 1), 
                         save_name="\u4e09\u7ef4\u591a\u6bb5\u7ebf\u70b9\u56fe", 
                         polylines3d_list=[np.array([[0, 0, 0], [1, 1, 1], [2, 2, 2]]),
                                           np.array([[1, 0, 0], [1, 3, 1], [5, 2, 2]])], 
                         cmap="coolwarm", linewidths_np=np.ones(10000),
                         labelsx='x', labelsy='y', labelsz='z'):
        """\u7ed8\u5236\u4e09\u7ef4\u5355\u88c2\u7eb9\u7ebf\u56fe
        \u53c2\u6570:
            - polylinei_points23d (np.ndarray): \u4e00\u4e2a\u5f62\u72b6\u4e3a (N, 2) \u6216 (N, 3) \u7684 NumPy \u6570\u7ec4\uff0c\u5176\u4e2d N \u662f\u70b9\u7684\u6570\u91cf\u3002
                         \u5982\u679c\u662f\u5f62\u72b6\u4e3a (N, 2)\uff0c\u5219\u6bcf\u884c\u8868\u793a\u4e00\u4e2a\u70b9\u7684 (xi, yi) \u5750\u6807\uff0c\u9ed8\u8ba4 z \u5750\u6807\u4e3a 0\u3002
                         \u5982\u679c\u662f\u5f62\u72b6\u4e3a (N, 3)\uff0c\u5219\u6bcf\u884c\u8868\u793a\u4e00\u4e2a\u70b9\u7684 (xi, yi, zi) \u5750\u6807\u3002
            - z_value (float, \u53ef\u9009): \u5982\u679c\u8f93\u5165\u6570\u7ec4\u4e3a 2D \u6570\u7ec4\uff0c\u5219\u6b64\u53c2\u6570\u6307\u5b9a\u6bcf\u4e2a\u70b9\u7684 z \u5750\u6807\u7684\u503c\uff0c\u9ed8\u8ba4\u503c\u4e3a0\u3002
        \u8fd4\u56de:
            - None: \u6b64\u51fd\u6570\u65e0\u8fd4\u56de\u503c\uff0c\u4f46\u4f1a\u76f4\u63a5\u5728\u7a97\u53e3\u4e2d\u663e\u793a\u70b9\u4e91\u56fe\u3002
        \u629b\u51fa:
            - ValueError: \u5982\u679c\u8f93\u5165\u7684\u70b9\u9635\u5217\u4e0d\u662f\u4e8c\u7ef4\u7684\u4e14\u5f62\u72b6\u4e0d\u7b26\u5408\u8981\u6c42\u3002
        \u793a\u4f8b:
            figi_polylines3d = self.plot_polylines3d(fig=None, fig_size=(175, 90), location=(2, 3, 1), 
                                 save_name="\u4e09\u7ef4\u591a\u6bb5\u7ebf\u70b9\u56fe", 
                                 polylines3d_list=[np.array([[0, 0, 0], [1, 1, 1], [2, 2, 2]]),
                                                   np.array([[1, 0, 0], [1, 3, 1], [5, 2, 2]])], 
                                 cmap="coolwarm", linewidths_np=np.ones(10000),
                                 labelsx='x', labelsy='y', labelsz='z')
        """
        # \u8bbe\u7f6e\u753b\u5e03\u5c3a\u5bf8\u53ca\u7ed8\u56fe\u4f4d\u7f6e
        fig = self.plot_setup_for_figi(figi=fig, figi_size=fig_size)
        axi = fig.add_subplot(*location, projection='3d')
        # \u8bbe\u7f6ex\u8f74\u548cy\u8f74\u7684\u523b\u5ea6\u5b57\u4f53\u5927\u5c0f\u4e3a8
        axi.tick_params(axis='both', which='major', labelsize=8)
        # \u521b\u5efa\u4e00\u4e2a\u989c\u8272\u6620\u5c04
        try:
            cmap = plt.get_cmap(cmap)
        except:
            cmap = mplt.colors.mcolors.ListedColormap([cmap])
        
        # \u751f\u6210\u989c\u8272\u5217\u8868
        colors_list = cmap(np.linspace(0, 1, len(polylines3d_list)))
        for i in range(len(polylines3d_list)):
            polylinei3d_np = polylines3d_list[i] # polylinei2d_np.shape[1]==3
            # \u5982\u679c\u8f93\u5165\u7684\u70b9\u53ea\u67092\u5217\uff0c\u5219\u5c06 z \u5750\u6807\u9ed8\u8ba4\u8bbe\u7f6e\u4e3a z_value
            if polylinei3d_np.shape[1] == 2:
                polylinei3d_np = np.hstack((polylinei3d_np, np.full((polylinei3d_np.shape[0], 1), 0)))  # \u6dfb\u52a0\u4e00\u5217\u5168\u4e3az_value\u7684\u6570\u7ec4\u4f5c\u4e3az\u5750\u6807
            
            axi.scatter3D(polylinei3d_np[:,0], polylinei3d_np[:,1], polylinei3d_np[:,2], 
                          c="black")
            axi.plot3D(polylinei3d_np[:,0], polylinei3d_np[:,1], polylinei3d_np[:,2], 
                       color=colors_list[i], linestyle='-', linewidth=linewidths_np[i])
        
        axi.set_xlabel(labelsx, fontsize=8)
        axi.set_ylabel(labelsy, fontsize=8)
        axi.set_zlabel(labelsz, fontsize=8)
        fig.tight_layout() # h_pad\u8c03\u6574\u4e0a\u4e0b\u56fe\u95f4\u8dddpad=0, w_pad=0, h_pad=0
        # \u663e\u793a\u65f6\u95f4\u3001\u4fdd\u5b58\u8bbe\u7f6e
        self.plot_show_save(save_name=save_name, 
                            save_dpi=None, show_time=0)
        return fig
    
    def plot_open3d_points23d(self, points23d, z_value=0):
        """\u7ed8\u5236\u70b9\u4e91\u56fe\u3002
        \u53c2\u6570:
            - points23d (np.ndarray): \u4e00\u4e2a\u5f62\u72b6\u4e3a (N, 2) \u6216 (N, 3) \u7684 NumPy \u6570\u7ec4\uff0c\u5176\u4e2d N \u662f\u70b9\u7684\u6570\u91cf\u3002
                         \u5982\u679c\u662f\u5f62\u72b6\u4e3a (N, 2)\uff0c\u5219\u6bcf\u884c\u8868\u793a\u4e00\u4e2a\u70b9\u7684 (xi, yi) \u5750\u6807\uff0c\u9ed8\u8ba4 z \u5750\u6807\u4e3a 0\u3002
                         \u5982\u679c\u662f\u5f62\u72b6\u4e3a (N, 3)\uff0c\u5219\u6bcf\u884c\u8868\u793a\u4e00\u4e2a\u70b9\u7684 (xi, yi, zi) \u5750\u6807\u3002
            - z_value (float, \u53ef\u9009): \u5982\u679c\u8f93\u5165\u6570\u7ec4\u4e3a 2D \u6570\u7ec4\uff0c\u5219\u6b64\u53c2\u6570\u6307\u5b9a\u6bcf\u4e2a\u70b9\u7684 z \u5750\u6807\u7684\u503c\uff0c\u9ed8\u8ba4\u503c\u4e3a0\u3002
        \u8fd4\u56de:
            - None: \u6b64\u51fd\u6570\u65e0\u8fd4\u56de\u503c\uff0c\u4f46\u4f1a\u76f4\u63a5\u5728\u7a97\u53e3\u4e2d\u663e\u793a\u70b9\u4e91\u56fe\u3002
        \u629b\u51fa:
            - ValueError: \u5982\u679c\u8f93\u5165\u7684\u70b9\u9635\u5217\u4e0d\u662f\u4e8c\u7ef4\u7684\u4e14\u5f62\u72b6\u4e0d\u7b26\u5408\u8981\u6c42\u3002
        \u793a\u4f8b:
            self.plot_open3d_points23d(points23d=np.array([[0, 0, 0], [1, 1, 1], [2, 2, 2]]))
            self.plot_open3d_points23d(points23d=np.array([[0, 0], [1, 1], [2, 2]]), z_value=0)
        """
        def _points3d2pcdi(points3d_np):
            """\u4f7f\u7528\u70b9\u4e91\u6570\u636e\u521b\u5efaopen3d.geometry.PointCloud\u5bf9\u8c61\u3002
            \u53c2\u6570:
                - points3d_np (numpy.ndarray): \u70b9\u4e91\u6570\u636e\u3002
            \u8fd4\u56de:
                - pcdi (open3d.geometry.PointCloud): \u521b\u5efa\u7684\u70b9\u4e91\u5bf9\u8c61\u3002
            \u793a\u4f8b:
                points3d_pcdi = self.points3d2pcdi(points3d_np=points3d_np)
            """
            # \u786e\u4fdd\u6570\u7ec4\u5f62\u72b6\u4e3a [N,3] \u4e14\u6570\u636e\u7c7b\u578b\u4e3a\u6d6e\u70b9\u6570
            assert points3d_np.shape[1] == 3, "\u70b9\u4e91\u6570\u636e\u5e94\u6709\u4e09\u5217\uff0c\u5206\u522b\u5bf9\u5e94X\u3001Y\u3001Z\u5750\u6807\u3002"
            """\u9700\u8981\u91cd\u6784\u4e00\u6b21\u624d\u80fd\u751f\u6210\u70b9\u4e91pcdi\uff0c\u4e0d\u77e5\u4ec0\u4e48\u539f\u56e0"""
            points3d_np = points3d_np.astype(float)
            points3d_np = np.hstack([points3d_np[:,0].reshape(-1,1), 
                                     points3d_np[:,1].reshape(-1,1),
                                     points3d_np[:,2].reshape(-1,1)])
            # \u521b\u5efa\u70b9\u4e91\u5bf9\u8c61
            points3d_pcdi = o3d.geometry.PointCloud()
            points3d_pcdi.points = o3d.utility.Vector3dVector(points3d_np) # \u8fd9\u53e5\u6709\u95ee\u9898
            return points3d_pcdi
            
        # \u68c0\u67e5\u8f93\u5165\u7684\u70b9\u9635\u5217\u5f62\u72b6
        if points23d.ndim != 2 or points23d.shape[1] not in [2, 3]:
            raise ValueError("\u8f93\u5165\u7684\u70b9\u9635\u5217\u5fc5\u987b\u662f\u5f62\u72b6\u4e3a (N, 2) \u6216 (N, 3) \u7684\u4e8c\u7ef4\u6570\u7ec4")
        
        # \u5982\u679c\u8f93\u5165\u7684\u70b9\u53ea\u67092\u5217\uff0c\u5219\u5c06 z \u5750\u6807\u9ed8\u8ba4\u8bbe\u7f6e\u4e3a z_value
        if points23d.shape[1] == 2:
            points23d = np.hstack((points23d, np.full((points23d.shape[0], 1), z_value)))  # \u6dfb\u52a0\u4e00\u5217\u5168\u4e3az_value\u7684\u6570\u7ec4\u4f5c\u4e3az\u5750\u6807
        
        # \u4e09\u7ef4\u70b9\u6570\u636e -> \u4e09\u7ef4\u70b9\u4e91
        points3d_pcdi = _points3d2pcdi(points3d_np=points23d)
        # \u8ba1\u7b97\u5e76\u83b7\u53d6\u8f74\u5bf9\u9f50\u5916\u63a5\u6846
        # aabb = points3d_pcdi.get_axis_aligned_bounding_box()
        # aabb.color = (1, 0, 0)  # \u8bbe\u7f6e\u5916\u63a5\u6846\u989c\u8272\u4e3a\u7ea2\u8272
        # # \u8ba1\u7b97\u5e76\u83b7\u53d6\u5b9a\u5411\u5916\u63a5\u6846
        # oobb = points3d_pcdi.get_oriented_bounding_box()
        # oobb.color = (0, 1, 0)  # \u8bbe\u7f6e\u5916\u63a5\u6846\u989c\u8272\u4e3a\u7eff\u8272
        # \u53ef\u89c6\u5316
        o3d.visualization.draw_geometries([points3d_pcdi])
    
    def plot_local_fracture_intensity_for_crdfn2d(self, fig=None, fig_size=(175, 90), location=(2, 3, 1), 
                                              save_name="\u4e8c\u7ef4\u79bb\u6563\u88c2\u7f1d\u7f51\u7edc\u7684\u5c40\u90e8\u88c2\u7f1d\u5f3a\u5ea6\u56fe", 
                                              crdfn2d_intensity_grid=np.sin(np.linspace(0, 2*np.pi, 100))[:, None] * np.cos(np.linspace(0, 2*np.pi, 100)),
                                              show_text=True):
        """\u7ed8\u5236\u4e8c\u7ef4\u79bb\u6563\u88c2\u7f1d\u7f51\u7edc\u7684\u5c40\u90e8\u88c2\u7f1d\u5f3a\u5ea6\u56fe
            https://answer-id.com/zh/54955194
        \u53c2\u6570:
            - fig: \u7528\u4e8e\u7ed8\u56fe\u7684figure\u5bf9\u8c61\uff0c\u5982\u679c\u4e3aNone\uff0c\u5219\u521b\u5efa\u4e00\u4e2a\u65b0\u7684figure
            - fig_size: \u8bbe\u7f6efigure\u7684\u5c3a\u5bf8\uff0c\u5355\u4f4d\u4e3a\u82f1\u5bf8
            - location: \u5b50\u56fe\u7684\u4f4d\u7f6e\uff0c\u4f8b\u5982(2, 3, 1)\u8868\u793a2\u884c3\u5217\u7684\u7f51\u683c\u4e2d\u7684\u7b2c1\u4e2a\u5b50\u56fe
            - save_name: \u4fdd\u5b58\u56fe\u50cf\u7684\u6587\u4ef6\u540d
            - crdfn2d_intensity_grid: \u88c2\u7f1d\u5f3a\u5ea6\u6570\u636e\u7684\u4e8c\u7ef4\u7f51\u683c
            - show_text: \u662f\u5426\u5728\u7b49\u9ad8\u7ebf\u4e0a\u663e\u793a\u6570\u503c\u6807\u7b7e
        \u8fd4\u56de:
            - fig: \u7ed8\u56fe\u7684figure\u5bf9\u8c61
        \u793a\u4f8b\uff1a
            figi_intensity = self.plot_local_fracture_intensity_for_crdfn2d(fig=None, fig_size=(175, 90), location=(2, 3, 1), 
                                                                            save_name="\u4e8c\u7ef4\u79bb\u6563\u88c2\u7f1d\u7f51\u7edc\u7684\u5c40\u90e8\u88c2\u7f1d\u5f3a\u5ea6\u56fe", 
                                                                            crdfn2d_intensity_grid=np.sin(np.linspace(0, 2*np.pi, 100))[:, None] * np.cos(np.linspace(0, 2*np.pi, 100)),
                                                                            show_text=True)
            figi_intensity = self.plot_local_fracture_intensity_for_crdfn2d(fig=figi_intensity, fig_size=(175, 90), location=(2, 3, 2), 
                                                                            save_name="\u4e8c\u7ef4\u79bb\u6563\u88c2\u7f1d\u7f51\u7edc\u7684\u5c40\u90e8\u88c2\u7f1d\u5f3a\u5ea6\u56fe", 
                                                                            crdfn2d_intensity_grid=np.sin(np.linspace(0, 2*np.pi, 100))[:, None] * np.cos(np.linspace(0, 2*np.pi, 100)),
                                                                            show_text=False)
        """
        # \u8bbe\u7f6e\u753b\u5e03\u5c3a\u5bf8\u53ca\u7ed8\u56fe\u4f4d\u7f6e
        fig = self.plot_setup_for_figi(figi=fig, figi_size=fig_size)
        axi = fig.add_subplot(*location)  # \u6dfb\u52a0\u5b50\u56fe
        # \u8bbe\u7f6ex\u8f74\u548cy\u8f74\u7684\u523b\u5ea6\u5b57\u4f53\u5927\u5c0f\u4e3a8
        axi.tick_params(axis='both', which='major', labelsize=8)
        # \u8ba1\u7b97\u6570\u636e\u7684\u6700\u5c0f\u503c\u548c\u6700\u5927\u503c
        limmin = np.min(crdfn2d_intensity_grid)
        limmax = np.max(crdfn2d_intensity_grid)
        # \u751f\u6210\u7b49\u9ad8\u7ebf\u7ea7\u522b
        lim = np.linspace(limmin, limmax, 10)  # \u753b\u76f8\u540cbar\u7684\u5173\u952e\u6307\u6807
        # \u751f\u6210x\u8f74\u548cy\u8f74\u7684\u7f51\u683c
        x = np.linspace(0, crdfn2d_intensity_grid.shape[0], crdfn2d_intensity_grid.shape[1])
        y = np.linspace(0, crdfn2d_intensity_grid.shape[1], crdfn2d_intensity_grid.shape[0])
        X, Y = np.meshgrid(x, y)
        # \u7ed8\u5236\u586b\u5145\u7b49\u9ad8\u7ebf\u56fe
        contour1 = axi.contourf(X, Y, crdfn2d_intensity_grid, lim, cmap=cm.coolwarm)
        # \u7ed8\u5236\u7b49\u9ad8\u7ebf\uff0c\u53ea\u753b\u7279\u5b9a\u9ad8\u5ea6\u7684\u7ebf\uff0c\u5e76\u5c06\u989c\u8272\u8bbe\u7f6e\u4e3a\u9ed1\u8272
        contour = axi.contour(X, Y, crdfn2d_intensity_grid, colors='k', linewidths=0.5, linestyles='-')
        """-------------------\u9ed8\u8ba4\u663e\u793a\u7684\u6570\u503c\u90fd\u4fdd\u75592\u4f4d\u5c0f\u6570\uff01\uff01\uff01------------------"""
        # \u6dfb\u52a0\u989c\u8272\u6761\uff0c\u5e76\u8bbe\u7f6e\u6570\u503c\u683c\u5f0f\u4e3a\u4fdd\u75592\u4f4d\u5c0f\u6570
        cbar = plt.colorbar(contour1, ax=axi, format='%.2f')
        # \u8bbe\u7f6e\u989c\u8272\u6761\u4e0a\u7684\u523b\u5ea6\u6570\u91cf
        # import matplotlib.ticker as ticker
        # tick_locator = ticker.MaxNLocator(nbins=10)  
        # cbar.locator = tick_locator
        # cbar.update_ticks()
        # \u5982\u679cshow_text\u4e3aTrue\uff0c\u5219\u5728\u7b49\u9ad8\u7ebf\u4e0a\u663e\u793a\u6570\u503c\u6807\u7b7e
        if show_text:
            axi.clabel(contour, fontsize=8, colors=('r'), fmt='%.2f')  # \u7b49\u9ad8\u7ebf\u4e0a\u6807\u660ez\uff08\u5373\u9ad8\u5ea6\uff09\u7684\u503c\uff0c\u5b57\u4f53\u5927\u5c0f\u662f8\uff0c\u989c\u8272\u4e3a\u7ea2\u8272
        
        # \u8c03\u6574\u56fe\u50cf\u95f4\u8ddd
        fig.tight_layout()
        # \u663e\u793a\u65f6\u95f4\u3001\u4fdd\u5b58\u8bbe\u7f6e
        self.plot_show_save(save_name=save_name, save_dpi=None, show_time=0)
        return fig
    
    #%%%===cv2\u7ed8\u56fe
    def display_multiple_images(self, images):
        """\u5728\u540c\u4e00\u4e2a\u7a97\u53e3\u4e2d\u663e\u793a\u591a\u4e2a\u56fe\u50cf\u3002
        \u53c2\u6570:
            - images (list): cv2\u7684\u56fe\u50cf\u5217\u8868
            - image_paths (list): \u56fe\u50cf\u6587\u4ef6\u8def\u5f84\u7684\u5217\u8868\u3002
        \u793a\u4f8b\uff1a
            self.display_multiple_images(images=[image1, image2])
        """
        # \u8bfb\u53d6\u6240\u6709\u56fe\u50cf
        # images = [cv2.imread(path, cv2.IMREAD_COLOR) for path in image_paths]
        # \u5904\u7406\u7070\u5ea6\u56fe\u6216\u4e8c\u503c\u56fe
        for i, image in enumerate(images):
            if len(image.shape) == 2:
                images[i] = cv2.cvtColor(image, cv2.COLOR_GRAY2BGR)
            elif image.shape[2] == 1:
                images[i] = cv2.cvtColor(image, cv2.COLOR_GRAY2BGR)
        
        # \u83b7\u53d6\u56fe\u50cf\u7684\u5927\u5c0f
        heights = [image.shape[0] for image in images]
        widths = [image.shape[1] for image in images]
        # \u627e\u5230\u6700\u5927\u9ad8\u5ea6\u548c\u5bbd\u5ea6
        max_height = max(heights)
        max_width = max(widths)
        # \u8c03\u6574\u56fe\u50cf\u5927\u5c0f\u4ee5\u9002\u5e94\u4e8e\u540c\u4e00\u4e2a\u7a97\u53e3
        resized_images = [cv2.resize(image, (int(max_width * (image.shape[1] / image.shape[1])), int(max_height * (image.shape[0] / image.shape[0])))) for image in images]
        # \u8ba1\u7b97\u6bcf\u884c\u53ef\u4ee5\u653e\u7f6e\u7684\u56fe\u50cf\u6570\u91cf
        num_cols = len(images)
        num_rows = (len(resized_images) + num_cols - 1) // num_cols
        # \u521b\u5efa\u4e00\u4e2a\u65b0\u7684\u56fe\u50cf,\u5c06\u6240\u6709\u56fe\u50cf\u5e76\u6392\u653e\u7f6e
        combined_image = np.zeros((num_rows * max_height, num_cols * max_width, 3), dtype=np.uint8)
        for i, image in enumerate(resized_images):
            row = i // num_cols
            col = i % num_cols
            combined_image[row * max_height:(row + 1) * max_height, col * max_width:(col + 1) * max_width] = image
        
        # \u663e\u793a\u56fe\u50cf
        cv2.imshow('Combined Image', combined_image)
        # \u7b49\u5f85\u7528\u6237\u6309\u4e0b\u4efb\u610f\u952e
        cv2.waitKey(0)
        # \u5173\u95ed\u6240\u6709\u7a97\u53e3
        cv2.destroyAllWindows()
    
    #%%===\u6574\u5408-\u9488\u5bf9\u5b9e\u9a8c\u6570\u636e\u51fa\u56fe
    def plot_nano_u_f(self, fig=None, fig_size=(175, 90), location=(2, 3, 1), 
                      save_name="\u7eb3\u7c73\u538b\u75d5\u8f7d\u8377-\u4f4d\u79fb\u56fe"):
        """\u7ed8\u5236\u997c\u56fe
           frameon\u53c2\u6570\uff1ahttps://blog.csdn.net/nankai0912678/article/details/109520614
        \u53c2\u6570:
            - XLabels (list): \u6bcf\u4e2a\u6247\u5f62\u4ee3\u8868\u7684\u540d\u79f0
            - Xs (list): \u6bcf\u4e2a\u6247\u5f62\u4ee3\u8868\u7684\u6570\u503c,\u5f71\u54cd\u5404\u4e2a\u6247\u5f62\u7684\u9762\u79ef
            - distance (float): \u6bcf\u4e2a\u6247\u5f62\u9876\u70b9\u504f\u79bb\u5706\u5fc3\u7684\u8ddd\u79bb,\u8d8a\u5927\u8d8a\u79bb\u6563
        \u793a\u4f8b:
            figi_pie2d = self.plot_nano_u_f(fig=None, fig_size=(175, 90), location=(2, 3, 1), 
                                          save_name="\u7eb3\u7c73\u538b\u75d5\u8f7d\u8377-\u4f4d\u79fb\u56fe")
        """
        dirPath, txtsNames, txtsXYs_df_dict = self.get_txtsDatas_df(dirPath='', dellines=3, has_row_names=False)
        # \u8bbe\u7f6e\u753b\u5e03\u5c3a\u5bf8\u53ca\u7ed8\u56fe\u4f4d\u7f6e
        fig = self.plot_setup_for_figi(figi=fig, figi_size=fig_size)
        # fig = self.plot_setup_for_subplots(figi=fig, 
        #                                    figi_size=fig_size, 
        #                                    subplots_mn=location)
        axi = fig.add_subplot(*location)
        # \u8bbe\u7f6ex\u8f74\u548cy\u8f74\u7684\u523b\u5ea6\u5b57\u4f53\u5927\u5c0f\u4e3a8
        axi.tick_params(axis='both', which='major', labelsize=8)
        XsIndex, YsIndex, labelsx, labelsy = 0, 1, "\u4f4d\u79fb(nm)", "\u8f7d\u8377(uN)"
        for txti_name in txtsNames[:-1]:
            txtsXYs_dfi = txtsXYs_df_dict[txti_name]
            txtsXYs_npi = txtsXYs_dfi.to_numpy()
            Xs, Ys = txtsXYs_npi[1:, XsIndex].astype(float), txtsXYs_npi[1:, YsIndex].astype(float)
            plt.plot(Xs, Ys, linestyle='-', linewidth=0.8, label=txti_name)
        
        plt.xlabel(labelsx); plt.ylabel(labelsy)
        # \u6dfb\u52a0\u56fe\u4f8b
        fig.legends.clear()
        # fig.legend(loc='lower center', labels=XLabels, 
        #            ncol=6, frameon=True)
        # \u8c03\u6574\u56fe\u50cf\u95f4\u8ddd
        fig.tight_layout()
        # \u663e\u793a\u65f6\u95f4\u3001\u4fdd\u5b58\u8bbe\u7f6e
        self.plot_show_save(save_name=save_name, 
                            save_dpi=None, show_time=0)
        return fig
    
    def plot_nanoindentation_multiLines(self, XsIndex, YsIndex, labelsx='x', labelsy='y'):
        # \u7ed8\u5236\u7eb3\u7c73\u538b\u75d5\u4e2d\u5404\u70b9\u7684\u8f7d\u8377-\u4f4d\u79fb\u7b49\u66f2\u7ebf
        fig = self.plot_setup(fig_size=(175, 90))
        ax1 = fig.add_subplot(2, 3, 1)
        dirPath, txtsNames, txtsXYs_df_dict = self.get_txtsDatas_df(dirPath='', dellines=1, has_row_names=True)
        for txtiName in txtsNames:
            txtiXYs_df = txtsXYs_df_dict[txtiName]
            Xs, Ys = txtiXYs_df.iloc[:,XsIndex], txtiXYs_df.iloc[:,YsIndex]
            plt.plot(Xs, Ys, linestyle='-', linewidth=0.8)
        
        fig.legend(loc='lower center', labels=txtsNames, 
                   ncol=2, frameon=False)#Remove legend border,bbox_to_anchor=(0.5, 0)
        plt.xlabel(labelsx)
        plt.ylabel(labelsy)
        fig.tight_layout() # h_pad\u8c03\u6574\u4e0a\u4e0b\u56fe\u95f4\u8dddpad=0, w_pad=0, h_pad=0
    
    def plot_vor2d(self):
        # Import necessary libraries
        from scipy.spatial import Voronoi, voronoi_plot_2d
        # Define city data (coordinates & population)
        data = {"City": ["Mumbai", "Delhi", "Bangalore", "Kolkata", "Chennai", "Hyderabad", "Pune", "Ahmedabad", "Jaipur", "Lucknow"],
                "Population": [20.4, 18.9, 12.9, 14.9, 10.5, 10.0, 7.5, 8.0, 3.9, 3.5],  # in millions
                "Latitude": [19.0760, 28.7041, 12.9716, 22.5726, 13.0827, 17.3850, 18.5204, 23.0225, 26.9124, 26.8467],
                "Longitude": [72.8777, 77.1025, 77.5946, 88.3639, 80.2707, 78.4867, 73.8567, 72.5714, 75.7873, 80.9462]}
        # Convert to DataFrame
        df = pd.DataFrame(data)
        # Extract coordinates
        points = np.column_stack((df["Longitude"], df["Latitude"]))
        # Compute Voronoi diagram
        vor = Voronoi(points)
        # Create figure
        fig, ax = plt.subplots(figsize=(10, 8))
        # Plot Voronoi diagram
        voronoi_plot_2d(vor, ax=ax, show_vertices=False, line_colors='blue', line_width=1, line_alpha=0.6)
        # Plot city points
        ax.scatter(df["Longitude"], df["Latitude"], color="red", s=df["Population"] * 10, label="Cities (Scaled by Population)")
        # Add city names
        for i, city in enumerate(df["City"]):
            ax.text(df["Longitude"][i], df["Latitude"][i], city, fontsize=12, fontweight="bold", ha="right")
        
        # Customize plot
        ax.set_title("Voronoi Diagram of Indian Cities by Population Density", fontsize=14, fontweight="bold")
        ax.set_xlabel("Longitude")
        ax.set_ylabel("Latitude")
        ax.legend()
        plt.grid(True)
        # Show plot
        plt.show()

#%%===\u6d4b\u8bd5\u4e3b\u51fd\u6570
if __name__ == '__main__':
    """\u6c47\u603b\u6d4b\u8bd5"""
    """\u6c47\u603b\u6d4b\u8bd5"""
    # self = Plotter()
    import importlib
    import numpy as np
    import pyplots; importlib.reload(pyplots); self = pyplots.Plotter()
    """===================\u8c03\u7528\u6587\u4ef6\u7ba1\u7406\u7c7bpyfiles\uff0c\u8f7d\u5165\u548c\u8f93\u51fa\u6587\u4ef6=================="""
    # self.classHelp(cls_instance=self, funcName=None, showAll=False) # \u67e5\u770b\u7c7b\u3001\u65b9\u6cd5\u8bf4\u660e
    # exceli_data_dict = self.exceli2data_dict(exceli_path=r"", visible=True) # excel \u6570\u636e\u8f7d\u5165
    # XYs_dfi = list(exceli_data_dict.values())[0] ### XYs_dfi.columns[10:], XYs_dfi.iloc[0,10:]
    # dirPath, txtiName, txtiXYs_df_dict, txtiXYs_df = self.get_txtiDatai_df(txtiPath=r"", 
    #                                                                        dellines=None, 
    #                                                                        has_row_names=False) # \u6587\u4ef6\u5939txt \u6570\u636e\u8f7d\u5165
    # dirPath, txtsNames, txtsXYs_df_dict = self.get_txtsDatas_df(dirPath='', dellines=1, has_row_names=True)
    """===============================\u57fa\u672c\u6570\u636e\u5206\u6790=============================="""
    # values_np = np.concatenate([np.random.normal(0, 1, 500),
    #                             np.random.uniform(-5, 5, 300),
    #                             np.array([np.nan]*10),
    #                             np.array([1e6, -1e6])])
    # analysis_results = self.analyze_values_np(values_np=np.random.normal(0, 1, 500), 
    #                                           xlabel="Valid value", 
    #                                           show=True, bins=20, save_name="0\u3001\u975e\u65e0\u7a77\u5927\u548cNaN\u503c\u7684\u8054\u5408\u76f4\u65b9-\u6982\u7387\u5bc6\u5ea6\u56fe",
    #                                           detect_outliers=True, 
    #                                           check_normality=True) # \u81ea\u52a8\u7ed8\u5236\u8054\u5408\u76f4\u65b9-\u6982\u7387\u5bc6\u5ea6\u56fe
    """===============================\u5e38\u89c4\u6570\u636e\u56fe================================"""  
    """========================\u4e91\u56fe\\u7b49\u503c\u7ebf\u56fe\\u9ad8\u7a0b(\u66f2\u9762)\u56fe========================"""   
    # figi_pie2d = self.plot_pie2d(fig=None, fig_size=(175, 135), location=(3, 3, 1), 
    #                          save_name=r"1\u3001\u4e8c\u7ef4\u997c\u56fe\uff08\u6bd4\u4f8b\uff09", 
    #                          Xs=[28.5, 11.9, 82.27, 22.79], 
    #                          XLabels=['\u77f3\u6cb9', '\u5929\u7136\u6c14', '\u7164\u70ad', '\u975e\u5316\u77f3\u80fd\u6e90'], 
    #                          distance=0.01) #--------------------------------\u7ed8\u5236\u997c\u56fe
    # figi_pie3d = self.plot_pie3d(fig=None, fig_size=(175, 135), location=(1, 1, 1), 
    #                              save_name="1\u3001\u4e09\u7ef4\u997c\u56fe\uff08\u6bd4\u4f8b\uff09", 
    #                              Xs=[28.5, 11.9, 82.27, 22.79], 
    #                              XLabels=['\u77f3\u6cb9', '\u5929\u7136\u6c14', '\u7164\u70ad', '\u975e\u5316\u77f3\u80fd\u6e90'], 
    #                              distance=0.01)
    # plot_boxplot = self.plot_boxplot(fig=None, fig_size=(175, 90), location=(2, 3, 1), 
    #                                  save_name="2\u3001\u4e8c\u7ef4\u6563\u70b9+\u7bb1\u7ebf\u56fe\uff08\u5206\u5e03+\u8bef\u5dee\uff09", 
    #                                  groups=[[0.4978, 0.5764, 0.5073, 0.5609],
    #                                          [0.5996, 0.65, 0.6251, 0.6473],
    #                                          [0.6015, 0.687, 0.6237, 0.6761],
    #                                          [0.5918, 0.6999, 0.6343, 0.6947],
    #                                          [0.577, 0.6932, 0.6593, 0.7036],
    #                                          [0.5637, 0.7161, 0.6683, 0.697]], 
    #                                  labels=['A', 'B', 'C', 'D', 'E', 'F'], 
    #                                  labelsx='x', labelsy='y')
    # plot_violinplot = self.plot_violinplot(fig=None, fig_size=(175, 90), location=(2, 3, 1), 
    #                                        save_name="3\u3001\u4e8c\u7ef4\u6563\u70b9+\u5c0f\u63d0\u7434\u56fe\uff08\u5206\u5e03+\u96c6\u4e2d\u5f62\u6001\uff09", 
    #                                        groups=[[0.4978, 0.5764, 0.5073, 0.5609],
    #                                                [0.5996, 0.65, 0.6251, 0.6473],
    #                                                [0.6015, 0.687, 0.6237, 0.6761],
    #                                                [0.5918, 0.6999, 0.6343, 0.6947],
    #                                                [0.577, 0.6932, 0.6593, 0.7036],
    #                                                [0.5637, 0.7161, 0.6683, 0.697]], 
    #                                        labels=['A', 'B', 'C', 'D', 'E', 'F'], 
    #                                        labelsx='x', labelsy='y')
    # figi_bar2d = self.plot_bar2d(fig=None, fig_size=(175, 135), location=(3, 3, 1), 
    #                              save_name=r"4\u3001\u4e8c\u7ef4\u67f1\u72b6\u56fe",
    #                              Xs=[28.5, 11.9, 82.27, 22.79], 
    #                              XLabels=['\u77f3\u6cb9', '\u5929\u7136\u6c14', '\u7164\u70ad', '\u975e\u5316\u77f3\u80fd\u6e90'], 
    #                              labelsx='x', labelsy='y') #---------------------\u7ed8\u5236\u67f1\u72b6\u56fe
    # figi_rose_hist = self.plot_rose_hist(fig=None, fig_size=(175, 90), 
    #                                      location=(2, 3, 1), save_name="\u89d2\u5ea6\u7684\u6781\u5750\u6807\u76f4\u65b9\u56fe", 
    #                                      angles=np.random.normal(45, 15, 50) % 360, 
    #                                      bins=None)
    # figi_rose_density = self.plot_rose_density(fig=None, fig_size=(175, 90), 
    #                                            location=(2, 3, 1), save_name="\u89d2\u5ea6\u7684\u5bc6\u5ea6\u73ab\u7470\u56fe", 
    #                                            angles=np.random.normal(45, 15, 50) % 360, 
    #                                            color='red', alpha=0.6, bins=None)
    # figi_windores2d = self.plot_windrose2d(fig=None, fig_size=(175, 90), location=(2, 3, 1), 
    #                                        save_name="4\u3001\u4e8c\u7ef4\u73ab\u7470\u56fe", method="contourf",
    #                                        Xs=np.random.uniform(0, 360, 1000), 
    #                                        Ys=np.random.uniform(0, 1, 1000), 
    #                                        Ybins=None)
    # figi_windores2d = self.plot_windrose2d(fig=figi_windores2d, fig_size=(175, 90), location=(2, 3, 2), 
    #                                        save_name="4\u3001\u4e8c\u7ef4\u73ab\u7470\u56fe", method="bar",
    #                                        Xs=np.random.uniform(0, 360, 1000), 
    #                                        Ys=np.random.uniform(0, 1, 1000), 
    #                                        Ybins=None)
    # figi_bar2ds = self.plot_bar2ds(fig=None, fig_size=(175, 90), location=(2, 3, 1), 
    #                                save_name="5\u3001\u591a\u6307\u6807\u4e8c\u7ef4\u67f1\u72b6\u56fe", 
    #                                Xs_lists=[[28.5, 11.9, 82.27, 22.79], [18.5, 21.9, 32.27, 12.79]], 
    #                                XLabels=['\u77f3\u6cb9', '\u5929\u7136\u6c14', '\u7164\u70ad', '\u975e\u5316\u77f3\u80fd\u6e90'], gender_labels=["m1","m2","m3"],
    #                                labelsx='x', labelsy='y')
    figi_bar2ds = self.plot_bar2ds(fig=None, fig_size=(175, 90), location=(2, 3, 1), 
                                   save_name="5\u3001\u591a\u6307\u6807\u4e8c\u7ef4\u67f1\u72b6\u56fe", 
                                   Xs_lists=[[0.143, 0.317, 1.506, 1.701], [0.201, 0.420, 1.285, 1.362]], 
                                   XLabels=['20\u2103', '450\u2103', '600\u2103', '750\u2103'], gender_labels=["Cef","Cbf"],
                                   labelsx='Temperature', labelsy='Value')
    # figi_bar3d = self.plot_bar3d(fig=None, fig_size=(175, 90), location=(1, 1, 1), 
    #                              save_name="6\u3001\u4e09\u7ef4\u67f1\u72b6\u56fe", 
    #                              grid_z=np.random.rand(7, 7) * 10, 
    #                              xlabel='X', ylabel='Y', zlabel='Z', 
    #                              cmap='coolwarm', 
    #                              bar_width=0.8)
    # grid_z = np.array([[0.2, 0.24, 0.34, 0.38, 0.43, 0.44, 0.5],
    #                    [0.21, 0.4, 0.38, 0.4, 0.43, 0.6, 0.77],
    #                    [0.22, 0.43, 0.44, 0.44, 0.6, 0.77, 0.84],
    #                    [0.21, 0.37, 0.42, 0.43, 0.6, 0.72, 0.86]])
    # figi_lines3d = self.plot_lines3d(fig=None, fig_size=(175, 90), location=(1, 1, 1), 
    #                                  save_name="6\u3001\u4e09\u7ef4\u591a\u7ebf\u56fe", 
    #                                  grid_z=grid_z,                     # grid_z==np.random.rand(4, 7) * 10, 
    #                                  xlabel='X', ylabel='Y', zlabel='Z', 
    #                                  xticklabels=[0, 1, 2, 3], yticklabels=[2, 4, 6, 8, 10, 12, 14], 
    #                                  cmap='coolwarm', 
    #                                  bar_width=0.8)
    # plot_ridgeLines = self.plot_ridgeLines(fig=None, fig_size=(175, 90), location=(2, 3, 1), 
    #                                        save_name="6\u3001\u591a\u53d8\u91cf\u5206\u5e03\u810a\u7ebf\u56fe", 
    #                                        groups=[np.random.normal(loc=0, scale=0.5, size=100),
    #                                                np.random.normal(loc=1, scale=0.5, size=100),
    #                                                np.random.normal(loc=2, scale=0.5, size=100),
    #                                                np.random.normal(loc=3, scale=0.5, size=100),
    #                                                np.random.normal(loc=4, scale=0.5, size=100),
    #                                                np.random.normal(loc=5, scale=0.5, size=100)], 
    #                                        labels=['A', 'B', 'C', 'D', 'E', 'F'], 
    #                                        labelsx='x', labelsy='y')
    # figi_hist = self.plot_hist(fig=None, fig_size=(175, 135), location1=(3, 3, 1), location2=(3, 3, 2), 
    #                            save_name=r"7\u3001\u9891\u6570\u9891\u7387\u76f4\u65b9\u56fe", 
    #                            Xs=np.random.randn(1000), 
    #                            bins=20, xlabel="H(GPa)", cmap="tab20") #------------\u7ed8\u5236\u76f4\u65b9\u56fe\uff08\u7edf\u8ba1\u56fe\uff09
    # figi_hist_kde = self.plot_hist_kde(fig=None, fig_size=(175, 90), 
    #                                    location=(2, 3, 1), save_name="7\u3001\u8054\u5408\u76f4\u65b9-\u6982\u7387\u5bc6\u5ea6\u56fe", 
    #                                    Xs=[1,2,3,3,2,1,4,6,11,123,1], bins=20,
    #                                    xlabel="H(GPa)")
    # figi_plt_scatters2d = self.plot_plt_scatters2d(fig=None, fig_size=(175, 135), location=(3, 3, 1), 
    #                                                save_name=r"8\u3001\u4e8c\u7ef4\u5f69\u8272\u6563\u70b9\u56fe", 
    #                                                Xs=np.random.rand(20), Ys=np.random.rand(20), Cs=np.random.rand(20), 
    #                                                marker='*', cmap='coolwarm', size=10, 
    #                                                labelsx='x', labelsy='y',
    #                                                show_text=False)
    # figi_scatters3d = self.plot_scatters3d(fig=None, fig_size=(175, 90), location=(2, 3, 1), 
    #                                        save_name="8\u3001\u4e09\u7ef4\u5f69\u8272\u6563\u70b9\u56fe", 
    #                                        Xs=np.random.rand(20), Ys=np.random.rand(20), Zs=np.random.rand(20), Cs=np.random.rand(20), 
    #                                        marker='o', cmap='coolwarm',  size=10, 
    #                                        labelsx='x', labelsy='y', labelsz='z')
    # figi_polylinei3d = self.plot_polylinei_points23d(fig=None, fig_size=(175, 90), location=(2, 3, 1), 
    #                                                  save_name="8\u3001\u4e09\u7ef4\u591a\u6bb5\u7ebf\u70b9\u56fe", 
    #                                                  polylinei_points23d=np.array([[0, 0, 0], [1, 1, 1], [2, 2, 2]]), 
    #                                                  z_value=0,
    #                                                  labelsx='x', labelsy='y', labelsz='z')
    # figi_polylinei3d = self.plot_polylinei_points23d(fig=figi_polylinei3d, fig_size=(175, 90), location=(2, 3, 1), 
    #                                                  save_name="8\u3001\u4e09\u7ef4\u591a\u6bb5\u7ebf\u70b9\u56fe", 
    #                                                  polylinei_points23d=np.array([[0, 0], [1, 1], [2, 2]]), 
    #                                                  z_value=0,
    #                                                  labelsx='x', labelsy='y', labelsz='z')
    # np.random.seed(42)
    # n_samples = 5000
    # area = np.random.normal(1500, 500, n_samples)  # \u623f\u5c4b\u9762\u79ef
    # rooms = np.random.randint(2, 7, n_samples)  # \u623f\u95f4\u6570\u91cf
    # age = np.random.randint(1, 30, n_samples)  # \u5efa\u9020\u5e74\u4efd
    # location_score = np.random.uniform(1, 10, n_samples)  # \u4f4d\u7f6e\u8bc4\u5206
    # # \u5047\u8bbe\u771f\u5b9e\u7684\u623f\u4ef7\u4e0e\u8fd9\u4e9b\u7279\u5f81\u7684\u7ebf\u6027\u5173\u7cfb\uff0c\u518d\u52a0\u5165\u566a\u58f0
    # price = 5000 + 0.3 * area + 10000 * rooms - 150 * age + 5000 * location_score + np.random.normal(0, 10000, n_samples)
    # # \u521b\u5efa DataFrame
    # XsY_dfi = pd.DataFrame({'Area': area,
    #                          'Rooms': rooms,
    #                          'Age': age,
    #                          'Location_Score': location_score,
    #                          'Price': price})
    # figi_sns_scatters2d = self.plot_sns_scatters2d(XsY_dfi, fig=None, fig_size=(135, 90), location=(1, 1, 1), 
    #                                                save_name="8\u3001\u4e8c\u7ef4\u5f69\u8272\u5c3a\u5bf8\u6563\u70b9\u56fe")
    # figi_sns_jointplot2d = self.plot_sns_jointplot2d(fig=None, fig_size=(175, 90), location=(2, 3, 1), 
    #                                                  save_name="8\u3001\u6563\u70b9\u8054\u5408\u5206\u5e03\u56fe", kind = "reg", # reg, kde, hex
    #                                                  Xs=np.random.normal(15, 3, 100), Ys=np.random.normal(10, 2, 100), 
    #                                                  labelsx='x', labelsy='y')
    # figi_modelLines = self.plot_single_metric_modelLines(fig=None, fig_size=(175, 135), location=(3, 3, 1), 
    #                                                      save_name="9\u3001\u5355\u6307\u6807\u542b\u6216\u4e0d\u542b\u6807\u8bb0\u7684\u591a\u7ebf\u56fe", 
    #                                                      XsYs_lists=[[1, 2, 5], [0, 2, 4], 
    #                                                                  [0, 4], [0, 3], 
    #                                                                  [0, 2, 4], [0, 2, 4],
    #                                                                  [0, 3], [0, 4],
    #                                                                  [0, 2, 4], [1, 1, 1], 
    #                                                                  [0, 1], [0, 1],
    #                                                                  [0, 1], [0, 6],], # \u7b2c1\u6761\u7ebf\u7684xy,\u7b2c2\u6761\u7ebf\u7684xy,...\u7b2cn\u6761\u7ebf\u7684xy, n\u4e00\u822c\u4e0d\u5927\u4e8e5
    #                                                      del_num=0, frac=0.0, 
    #                                                      labelsx='x', labelsy='y', 
    #                                                      markers_list = ['s','d','o','*','^', "p", 'X'], markersize=3,
    #                                                      colors_list = ['r', 'b', 'g', 'k', '#FF00FF', '#1E90FF','#FF8C00'],
    #                                                      labels_list=['model1', 'model2', 'model3', 'model4', 'model5', 'model6', 'model7'])
    # figi, fit_infos = self.plot_fitting_lines(fig=None, fig_size = (175, 135), location=(3, 3, 1),
    #                                           save_name="10\u3001\u591a\u65b9\u7a0b\u62df\u5408\u56fe", 
    #                                           Xs0 = np.linspace(1, 10, 50), Ys0 = np.linspace(1, 10, 50),
    #                                           fit_funcs = [self.axb_func, self.ax2bxc_func, self.ax3bx2cxd_func],
    #                                           labelsx = f"\sigma (MPa)", labelsy = "K (md)")
    # figi, fit_infos = self.plot_fitting_lines(fig=None, fig_size = (175, 135), location=(3, 3, 1),
    #                                           save_name="10\u3001\u591a\u65b9\u7a0b\u62df\u5408\u56fe", 
    #                                           Xs0 = np.linspace(1, 10, 50), Ys0 = np.linspace(1, 10, 50),
    #                                           fit_funcs = [self.axb_func],
    #                                           labelsx = f"T_real", labelsy = "T_pred")
    # figi_heat = self.plot_heat(fig=None, fig_size=(175, 135), location=(3, 3, 1),
    #                            save_name="11\u3001\u70ed\u529b\u56fe", 
    #                            grid_z=np.random.rand(10, 10), annot=False, 
    #                            labelsx='Xs', XLabels=range(10),
    #                            labelsy='Ys', YLabels=range(10,20),
    #                            cmap='coolwarm') # gray_r
    # fig_contour = self.plot_contour(fig=None, fig_size=(175, 135), location=(3, 3, 1),
    #                                 save_name="12\u3001\u7b49\u503c\u7ebf\u56fe+\u4e91\u56fe", 
    #                                 Xs=np.random.rand(100)*10, Ys=np.random.rand(100)*5, 
    #                                 Zs=np.sin(np.random.rand(100)*10) + np.cos(np.random.rand(100)*5), 
    #                                 show_lines=False, show_scatters=False, cmap='coolwarm',
    #                                 labelsx='Xs', labelsy='Ys', 
    #                                 grid_resolution=100, interp_method='linear')
    # fig_surf3d = self.plot_surf3d(fig=None, fig_size=(175, 135), location=(1, 1, 1),
    #                               save_name="13\u3001\u9ad8\u7a0b+\u66f2\u9762\u6295\u5f71\u56fe", 
    #                               Xs=np.random.rand(100)*10, Ys=np.random.rand(100)*5, 
    #                               Zs=np.sin(np.random.rand(100)*10) + np.cos(np.random.rand(100)*5), 
    #                               show_lines=True, show_contf=True, cmap='coolwarm',
    #                               labelsx='Xs', labelsy='Ys', 
    #                               grid_resolution=100, interp_method='linear')
    # self.get_gifi_by_pngs(dir_path=r'path/to/directory',
    #                       duration=1, fps=1, 
    #                       gifi_name="output.gif")
    # self.get_pngs_by_gifi(gifi_name=r"output.gif")
    """-------------txt\u7b49\u6587\u672c\u578b\u5b9e\u9a8c\u6570\u636e\u51fa\u56fe\uff0c\u4e0d\u540c\u8bbe\u5907\u53ef\u80fd\u5b58\u5728\u5c40\u9650\u6027---------------"""
    # figi_nano = self.plot_nano_u_f(fig=None, fig_size=(175, 90), location=(2, 3, 1), 
    #                                save_name="\u7eb3\u7c73\u538b\u75d5\u8f7d\u8377-\u4f4d\u79fb\u56fe")
    # dirPath, txtiName, txtiXYs_df_dict, txtiXYs_df = self.get_txtiDatai_df(txtiPath='', 
    #                                                                        dellines=0, 
    #                                                                        has_row_names=False)
    # figi_modelLines = self.plot_multi_metric_modelLines_for_txts(dellines=0, has_row_names=False,
    #                                                              fig=None, fig_size=(175, 135),
    #                                                              save_name="\u591a\u6307\u6807\u542b\u6216\u4e0d\u542b\u6807\u8bb0\u7684\u591a\u7ebf\u56fe", 
    #                                                              del_num=0, frac=0.0, 
    #                                                              markers_list = ['s','d','o','*','^', "p"], markersize=0,
    #                                                              colors_list = ['r', 'b', 'g', 'k', '#FF00FF', '#1E90FF'],
    #                                                              labels_list=['model1', 'model2', 'model3', 'model4', 'model5', 'model6'])
    # figi_modelLines = self.plot_multi_metric_modelLines_for_txts_special(dellines=None, has_row_names=True,
    #                                                                      fig=None, fig_size=(175, 135), 
    #                                                                      save_name="\u591a\u6307\u6807\u542b\u6216\u4e0d\u542b\u6807\u8bb0\u7684\u591a\u7ebf\u56fe", 
    #                                                                      del_num=0, frac=0.0, col_indexes=[2,1],
    #                                                                      markers_list = ['s','d','o','*','^', "p"], markersize=0,
    #                                                                      colors_list = ['r', 'b', 'g', 'k', '#FF00FF', '#1E90FF'],
    #                                                                      labels_list=['model1', 'model2', 'model3', 'model4', 'model5', 'model6'])
    # figs_modelLines = self.plot_multi_metric_modelLines_for_txts_for_multi_figs(dellines=0, has_row_names=False,
    #                                                                             fig=None, fig_size=(175, 135), 
    #                                                                             save_name="\u591a\u6307\u6807\u542b\u6216\u4e0d\u542b\u6807\u8bb0\u7684\u591a\u7ebf\u56fe", 
    #                                                                             del_num=0, frac=0.0, 
    #                                                                             markers_list = ['s','d','o','*','^', "p"], markersize=0,
    #                                                                             colors_list = ['r', 'b', 'g', 'k', '#FF00FF', '#1E90FF'],
    #                                                                             labels_list=['model1', 'model2', 'model3', 'model4', 'model5', 'model6'])
    # figs_modelLines = self.plot_multi_metric_modelLines_for_txts_for_multi_figs_special(dellines=0, has_row_names=True,
    #                                                                                     fig=None, fig_size=(175, 135), 
    #                                                                                     save_name="\u591a\u6307\u6807\u542b\u6216\u4e0d\u542b\u6807\u8bb0\u7684\u591a\u7ebf\u56fe", 
    #                                                                                     del_num=0, frac=0.0, col_indexes=[2,1],
    #                                                                                     markers_list = ['s','d','o','*','^', "p"], markersize=0,
    #                                                                                     colors_list = ['r', 'b', 'g', 'k', '#FF00FF', '#1E90FF'],
    #                                                                                     labels_list=['model1', 'model2', 'model3', 'model4', 'model5', 'model6'])
    # figi_intensity = self.plot_local_fracture_intensity_for_crdfn2d(fig=None, fig_size=(175, 90), location=(2, 3, 1), 
    #                                                                 save_name="\u4e8c\u7ef4\u79bb\u6563\u88c2\u7f1d\u7f51\u7edc\u7684\u5c40\u90e8\u88c2\u7f1d\u5f3a\u5ea6\u56fe", 
    #                                                                 crdfn2d_intensity_grid=np.sin(np.linspace(0, 2*np.pi, 100))[:, None] * np.cos(np.linspace(0, 2*np.pi, 100)),
    #                                                                 show_text=True)
    
    
    
    
    
    
    
    
    
    
    
    # """\u5c42\u7406\u7f51\u7edc\u53c2\u6570\u8868\u51fa\u56fe"""
    # exceli_data_dict = self.exceli2data_dict(exceli_path=r"", visible=True) # excel \u6570\u636e\u8f7d\u5165
    # XYs_df11 = list(exceli_data_dict.values())[1]
    # # \u83b7\u53d6 \u65f6\u95f4 \u5217\u5728\u67d0\u4e2a\u8303\u56f4\u5185\u7684\u884c
    # result = XYs_df11[(XYs_df11['\u5c42\u7406\u7ec4\u65701-4'] == 1) & 
    #                   (XYs_df11['\u662f\u5426\u968f\u673a'] == "\u662f") &
    #                   (XYs_df11['\u662f\u5426\u5e26\u5bbd'] == "\u662f") &
    #                   (XYs_df11['\u662f\u5426\u7c97\u7cd9'] == "\u662f") ]
    
    
    
    
    # XYs_df12 = list(exceli_data_dict.values())[2]
    
    
    
    
    
    
    
    
    
    # figi, fit_infos = self.plot_fitting_lines(fig=None, fig_size = (175, 135), location=(3, 3, 1),
    #                                           save_name="10\u3001\u591a\u65b9\u7a0b\u62df\u5408\u56fe", 
    #                                           Xs0 = coal_XYs_df.iloc[:,4], Ys0 = coal_XYs_df.iloc[:,3],
    #                                           fit_funcs = [self.ax_func, self.axb_func,],
    #                                           labelsx = f"Vs (m/s)", labelsy = "Vp (m/s)")
    # figi_modelLines = self.plot_single_metric_modelLines(fig=None, fig_size=(175, 135), location=(3, 3, 1), 
    #                                                      save_name="9\u3001\u5355\u6307\u6807\u542b\u6216\u4e0d\u542b\u6807\u8bb0\u7684\u591a\u7ebf\u56fe", 
    #                                                      XsYs_lists=[shale_XYs_df.iloc[32:37,2], shale_XYs_df.iloc[32:37,4], 
    #                                                                  shale_XYs_df.iloc[37:42,2], shale_XYs_df.iloc[37:42,4], 
    #                                                                  shale_XYs_df.iloc[42:47,2], shale_XYs_df.iloc[42:47,4], ], # \u7b2c1\u6761\u7ebf\u7684xy,\u7b2c2\u6761\u7ebf\u7684xy,...\u7b2cn\u6761\u7ebf\u7684xy, n\u4e00\u822c\u4e0d\u5927\u4e8e5
    #                                                      del_num=0, frac=0.0, 
    #                                                      labelsx='\u5e94\u529b (MPa)', labelsy='Vs (m/s)', 
    #                                                      markers_list = ['s','d','o','*','^', "p", 'X'], markersize=5,
    #                                                      colors_list = ['r', 'b', 'g', 'k', '#FF00FF', '#1E90FF','#FF8C00'],
    #                                                      labels_list=['45\u00b0-a', '45\u00b0-b', '45\u00b0-c', 'model4', 'model5', 'model6', 'model7'])
    # figi_modelLines = self.plot_single_metric_modelLines(fig=None, fig_size=(175, 135), location=(3, 3, 1), 
    #                                                      save_name="9\u3001\u5355\u6307\u6807\u542b\u6216\u4e0d\u542b\u6807\u8bb0\u7684\u591a\u7ebf\u56fe", 
    #                                                      XsYs_lists=[shale_XYs_df.iloc[5:10,2], shale_XYs_df.iloc[5:10,4], 
    #                                                                  shale_XYs_df.iloc[14:19,2], shale_XYs_df.iloc[14:19,4], 
    #                                                                  shale_XYs_df.iloc[23:28,2], shale_XYs_df.iloc[23:28,4], ], # \u7b2c1\u6761\u7ebf\u7684xy,\u7b2c2\u6761\u7ebf\u7684xy,...\u7b2cn\u6761\u7ebf\u7684xy, n\u4e00\u822c\u4e0d\u5927\u4e8e5
    #                                                      del_num=0, frac=0.0, 
    #                                                      labelsx='\u5e94\u529b (MPa)', labelsy='Vs (m/s)', 
    #                                                      markers_list = ['s','d','o','*','^', "p", 'X'], markersize=5,
    #                                                      colors_list = ['r', 'b', 'g', 'k', '#FF00FF', '#1E90FF','#FF8C00'],
    #                                                      labels_list=['30\u00b0-a', '30\u00b0-b', '30\u00b0-c', 'model4', 'model5', 'model6', 'model7'])
    # figi_modelLines = self.plot_single_metric_modelLines(fig=None, fig_size=(175, 135), location=(3, 3, 1), 
    #                                                      save_name="9\u3001\u5355\u6307\u6807\u542b\u6216\u4e0d\u542b\u6807\u8bb0\u7684\u591a\u7ebf\u56fe", 
    #                                                      XsYs_lists=[b[:,0], b[:,1], ], # \u7b2c1\u6761\u7ebf\u7684xy,\u7b2c2\u6761\u7ebf\u7684xy,...\u7b2cn\u6761\u7ebf\u7684xy, n\u4e00\u822c\u4e0d\u5927\u4e8e5
    #                                                      del_num=0, frac=0.0, 
    #                                                      labelsx='\u5e94\u529b (MPa)', labelsy='Vs (m/s)', 
    #                                                      markers_list = ['s','d','o','*','^', "p", 'X'], markersize=5,
    #                                                      colors_list = ['r', 'b', 'g', 'k', '#FF00FF', '#1E90FF','#FF8C00'],
    #                                                      labels_list=['30\u00b0-a', '30\u00b0-b', '30\u00b0-c', 'model4', 'model5', 'model6', 'model7'])
    # figi_modelLines = self.plot_single_metric_modelLines(fig=None, fig_size=(175, 135), location=(3, 3, 1), 
    #                                                      save_name="9\u3001\u5355\u6307\u6807\u542b\u6216\u4e0d\u542b\u6807\u8bb0\u7684\u591a\u7ebf\u56fe", 
    #                                                      XsYs_lists=[coal_XYs_df.iloc[0:10,2], coal_XYs_df.iloc[0:10,3], 
    #                                                                  coal_XYs_df.iloc[19:29,2], coal_XYs_df.iloc[19:29,3],], # \u7b2c1\u6761\u7ebf\u7684xy,\u7b2c2\u6761\u7ebf\u7684xy,...\u7b2cn\u6761\u7ebf\u7684xy, n\u4e00\u822c\u4e0d\u5927\u4e8e5
    #                                                      del_num=0, frac=0.0, 
    #                                                      labelsx='\u5e94\u529b (MPa)', labelsy='Vp (m/s)', 
    #                                                      markers_list = ['s','d','o','*','^', "p", 'X'], markersize=5,
    #                                                      colors_list = ['r', 'b', 'g', 'k', '#FF00FF', '#1E90FF','#FF8C00'],
    #                                                      labels_list=['30\u00b0-a', '30\u00b0-b', '30\u00b0-c', 'model4', 'model5', 'model6', 'model7'])
    # figi_modelLines = self.plot_single_metric_modelLines(fig=None, fig_size=(175, 135), location=(3, 3, 1), 
    #                                                      save_name="9\u3001\u5355\u6307\u6807\u542b\u6216\u4e0d\u542b\u6807\u8bb0\u7684\u591a\u7ebf\u56fe", 
    #                                                      XsYs_lists=[coal_XYs_df.iloc[0:19,2], coal_XYs_df.iloc[0:19,4], 
    #                                                                  coal_XYs_df.iloc[19:,2], coal_XYs_df.iloc[19:,4],], # \u7b2c1\u6761\u7ebf\u7684xy,\u7b2c2\u6761\u7ebf\u7684xy,...\u7b2cn\u6761\u7ebf\u7684xy, n\u4e00\u822c\u4e0d\u5927\u4e8e5
    #                                                      del_num=0, frac=0.0, 
    #                                                      labelsx='\u5e94\u529b (MPa)', labelsy='Vp (m/s)', 
    #                                                      markers_list = ['s','d','o','*','^', "p", 'X'], markersize=5,
    #                                                      colors_list = ['r', 'b', 'g', 'k', '#FF00FF', '#1E90FF','#FF8C00'],
    #                                                      labels_list=['30\u00b0-a', '30\u00b0-b', '30\u00b0-c', 'model4', 'model5', 'model6', 'model7'])
    # figi_modelLines = self.plot_single_metric_modelLines(fig=None, fig_size=(175, 135), location=(3, 3, 1), 
    #                                                      save_name="9\u3001\u5355\u6307\u6807\u542b\u6216\u4e0d\u542b\u6807\u8bb0\u7684\u591a\u7ebf\u56fe", 
    #                                                      XsYs_lists=[coal_XYs_df.iloc[0:10,2], coal_XYs_df.iloc[0:10,4], 
    #                                                                  coal_XYs_df.iloc[19:29,2], coal_XYs_df.iloc[19:29,4], 
    #                                                                  coal_XYs_df.iloc[9:19,2], coal_XYs_df.iloc[9:19,4],
    #                                                                  coal_XYs_df.iloc[28:,2], coal_XYs_df.iloc[28:,4],], # \u7b2c1\u6761\u7ebf\u7684xy,\u7b2c2\u6761\u7ebf\u7684xy,...\u7b2cn\u6761\u7ebf\u7684xy, n\u4e00\u822c\u4e0d\u5927\u4e8e5
    #                                                      del_num=0, frac=0.0, 
    #                                                      labelsx='\u5e94\u529b (MPa)', labelsy='Vs (m/s)', 
    #                                                      markers_list = ['s','d','o','*','^', "p", 'X'], markersize=0,
    #                                                      colors_list = ['r', 'b', 'g', 'k', '#FF00FF', '#1E90FF','#FF8C00'],
    #                                                      labels_list=['30\u00b0-a', '30\u00b0-b', '30\u00b0-c', 'model4', 'model5', 'model6', 'model7'])
    
    # figi_modelLines = self.plot_single_metric_modelLines(fig=None, fig_size=(175, 135), location=(3, 3, 1), 
    #                                                      save_name="9\u3001\u5355\u6307\u6807\u542b\u6216\u4e0d\u542b\u6807\u8bb0\u7684\u591a\u7ebf\u56fe", 
    #                                                      XsYs_lists=[coal_XYs_df.iloc[0:10,2], np.array(coal_XYs_df.iloc[9:19,3])[::-1]-np.array(coal_XYs_df.iloc[0:10,3]), 
    #                                                                  coal_XYs_df.iloc[19:29,2], np.array(coal_XYs_df.iloc[28:,3])[::-1]-np.array(coal_XYs_df.iloc[19:29,3]), 
    #                                                                  ], # \u7b2c1\u6761\u7ebf\u7684xy,\u7b2c2\u6761\u7ebf\u7684xy,...\u7b2cn\u6761\u7ebf\u7684xy, n\u4e00\u822c\u4e0d\u5927\u4e8e5
    #                                                      del_num=0, frac=0.0, 
    #                                                      labelsx='\u5e94\u529b (MPa)', labelsy='Vs (m/s)', 
    #                                                      markers_list = ['s','d','o','*','^', "p", 'X'], markersize=5,
    #                                                      colors_list = ['r', 'b', 'g', 'k', '#FF00FF', '#1E90FF','#FF8C00'],
    #                                                      labels_list=['30\u00b0-a', '30\u00b0-b', '30\u00b0-c', 'model4', 'model5', 'model6', 'model7'])
    
    # figi_modelLines = self.plot_single_metric_modelLines(fig=None, fig_size=(175, 135), location=(3, 3, 1), 
    #                                                      save_name="9\u3001\u5355\u6307\u6807\u542b\u6216\u4e0d\u542b\u6807\u8bb0\u7684\u591a\u7ebf\u56fe", 
    #                                                      XsYs_lists=[shale_XYs_df.iloc[5:10,2], shale_XYs_df.iloc[5:10,3], 
    #                                                                  shale_XYs_df.iloc[14:19,2], shale_XYs_df.iloc[14:19,3], 
    #                                                                  shale_XYs_df.iloc[23:28,2], shale_XYs_df.iloc[23:28,3], 
                                                                     
    #                                                                  shale_XYs_df.iloc[9:14,2], shale_XYs_df.iloc[9:14,3], 
    #                                                                  shale_XYs_df.iloc[18:23,2], shale_XYs_df.iloc[18:23,3], 
    #                                                                  shale_XYs_df.iloc[27:32,2], shale_XYs_df.iloc[27:32,3], 
    #                                                                  ], # \u7b2c1\u6761\u7ebf\u7684xy,\u7b2c2\u6761\u7ebf\u7684xy,...\u7b2cn\u6761\u7ebf\u7684xy, n\u4e00\u822c\u4e0d\u5927\u4e8e5
    #                                                      del_num=0, frac=0.0, 
    #                                                      labelsx='\u5e94\u529b (MPa)', labelsy='Vs (m/s)', 
    #                                                      markers_list = ['s','d','o','*','^', "p", 'X'], markersize=0,
    #                                                      colors_list = ['r', 'b', 'g', 'k', '#FF00FF', '#1E90FF','#FF8C00'],
    #                                                      labels_list=['30\u00b0-a', '30\u00b0-b', '30\u00b0-c', 'model4', 'model5', 'model6', 'model7'])
    # figi_modelLines = self.plot_single_metric_modelLines(fig=None, fig_size=(175, 135), location=(3, 3, 1), 
    #                                                      save_name="9\u3001\u5355\u6307\u6807\u542b\u6216\u4e0d\u542b\u6807\u8bb0\u7684\u591a\u7ebf\u56fe", 
    #                                                      XsYs_lists=[shale_XYs_df.iloc[5:10,2], np.array(shale_XYs_df.iloc[9:14,3])[::-1]-np.array(shale_XYs_df.iloc[5:10,3]), 
    #                                                                  shale_XYs_df.iloc[14:19,2], np.array(shale_XYs_df.iloc[18:23,3])[::-1]-np.array(shale_XYs_df.iloc[14:19,3]), 
    #                                                                  shale_XYs_df.iloc[23:28,2], np.array(shale_XYs_df.iloc[27:32,3])[::-1]-np.array(shale_XYs_df.iloc[23:28,3]), 
    #                                                                  ], # \u7b2c1\u6761\u7ebf\u7684xy,\u7b2c2\u6761\u7ebf\u7684xy,...\u7b2cn\u6761\u7ebf\u7684xy, n\u4e00\u822c\u4e0d\u5927\u4e8e5
    #                                                      del_num=0, frac=0.0, 
    #                                                      labelsx='\u5e94\u529b (MPa)', labelsy='Vp (m/s)', 
    #                                                      markers_list = ['s','d','o','*','^', "p", 'X'], markersize=5,
    #                                                      colors_list = ['r', 'b', 'g', 'k', '#FF00FF', '#1E90FF','#FF8C00'],
    #                                                      labels_list=['30\u00b0-a', '30\u00b0-b', '30\u00b0-c', 'model4', 'model5', 'model6', 'model7'])
    
    # figi_modelLines = self.plot_single_metric_modelLines(fig=None, fig_size=(175, 135), location=(3, 3, 1), 
    #                                                      save_name="9\u3001\u5355\u6307\u6807\u542b\u6216\u4e0d\u542b\u6807\u8bb0\u7684\u591a\u7ebf\u56fe", 
    #                                                      XsYs_lists=[shale_XYs_df.iloc[0:5,2], shale_XYs_df.iloc[0:5,3], 
    #                                                                  shale_XYs_df.iloc[5:10,2], shale_XYs_df.iloc[5:10,3], 
    #                                                                  shale_XYs_df.iloc[32:37,2], shale_XYs_df.iloc[32:37,3], 
                                                                     
    #                                                                  shale_XYs_df.iloc[47:52,2], shale_XYs_df.iloc[47:52,3], 
    #                                                                  shale_XYs_df.iloc[52:,2], shale_XYs_df.iloc[52:,3], 
    #                                                                  ], # \u7b2c1\u6761\u7ebf\u7684xy,\u7b2c2\u6761\u7ebf\u7684xy,...\u7b2cn\u6761\u7ebf\u7684xy, n\u4e00\u822c\u4e0d\u5927\u4e8e5
    #                                                      del_num=0, frac=0.0, 
    #                                                      labelsx='\u5e94\u529b (MPa)', labelsy='Vp (m/s)', 
    #                                                      markers_list = ['s','d','o','*','^', "p", 'X'], markersize=5,
    #                                                      colors_list = ['r', 'b', 'g', 'k', '#FF00FF', '#1E90FF','#FF8C00'],
    #                                                      labels_list=['0\u00b0', '30\u00b0', '45\u00b0', '60\u00b0', '90\u00b0', 'model6', 'model7'])
    
    
    
    # plot_boxplot = self.plot_boxplot(fig=None, fig_size=(175, 90), location=(2, 3, 1), 
    #                                  save_name="2\u3001\u4e8c\u7ef4\u6563\u70b9+\u7bb1\u7ebf\u56fe\uff08\u5206\u5e03+\u8bef\u5dee\uff09", 
    #                                  groups=[shale_XYs_df.iloc[:,3],],
    #                                  labels=['A', ], 
    #                                  labelsx='x', labelsy='y')
    # plot_violinplot = self.plot_violinplot(fig=None, fig_size=(175, 90), location=(2, 3, 1), 
    #                                        save_name="3\u3001\u4e8c\u7ef4\u6563\u70b9+\u5c0f\u63d0\u7434\u56fe\uff08\u5206\u5e03+\u96c6\u4e2d\u5f62\u6001\uff09", 
    #                                        groups=[coal_XYs_df.iloc[:,5],],
    #                                        labels=['Vp/Vs (shale)', ], 
    #                                        labelsx='x', labelsy='y')
    # for i in range(7):
    #     k = i+1
    #     plot_boxplot = self.plot_violinplot(fig=None, fig_size=(175, 90), location=(2, 3, 1), 
    #                                      save_name="2\u3001\u4e8c\u7ef4\u6563\u70b9+\u7bb1\u7ebf\u56fe\uff08\u5206\u5e03+\u8bef\u5dee\uff09", 
    #                                      groups=[XYs_df1.iloc[:11,k], XYs_df1.iloc[11:22,k],
    #                                              XYs_df1.iloc[22:33,k], XYs_df1.iloc[33:44,k],
    #                                              XYs_df1.iloc[44:55,k],
    #                                              ], 
    #                                      labels=['0', '15', '25', '45', '60'], 
    #                                      labelsx='x (MPa)', labelsy=XYs_df1.columns[k])
    
    # for i in range(7):
    #     k = i+1
    #     plot_boxplot = self.plot_violinplot(fig=None, fig_size=(175, 90), location=(2, 3, 1), 
    #                                      save_name="2\u3001\u4e8c\u7ef4\u6563\u70b9+\u7bb1\u7ebf\u56fe\uff08\u5206\u5e03+\u8bef\u5dee\uff09", 
    #                                      groups=[XYs_df1.iloc[:4,k], XYs_df1.iloc[4:8,k],
    #                                              XYs_df1.iloc[8:12,k], XYs_df1.iloc[12:16,k],
    #                                              XYs_df1.iloc[16:20,k],XYs_df1.iloc[20:24,k],
    #                                              XYs_df1.iloc[24:28,k], XYs_df1.iloc[28:32,k],
    #                                              XYs_df1.iloc[32:36,k], XYs_df1.iloc[36:40,k],
    #                                              ], 
    #                                      labels=['0', '5', '15', '20', '25', '30', '40', '45', '60', '80'], 
    #                                      labelsx='x (MPa)', labelsy=XYs_df1.columns[k])
    
    # exceli_data_dict = self.exceli2data_dict(exceli_path=r"", visible=True) # excel \u6570\u636e\u8f7d\u5165
    # XYs_df11 = list(exceli_data_dict.values())[1]
    # XYs_df12 = list(exceli_data_dict.values())[2]
    # figi, fit_infos = self.plot_fitting_lines(fig=None, fig_size = (175, 135), location=(3, 3, 1),
    #                                           save_name="10\u3001\u591a\u65b9\u7a0b\u62df\u5408\u56fe", 
    #                                           Xs0 = XYs_df11.iloc[:,5], Ys0 = XYs_df11.iloc[:,9],
    #                                           fit_funcs = [self.ax_func, self.axb_func, self.ax2bxc_func, self.ax3bx2cxd_func],
    #                                           labelsx = f"Ed", labelsy = "Es")
    # figi, fit_infos = self.plot_fitting_lines(fig=None, fig_size = (175, 135), location=(3, 3, 1),
    #                                           save_name="10\u3001\u591a\u65b9\u7a0b\u62df\u5408\u56fe", 
    #                                           Xs0 = XYs_df12.iloc[:,5], Ys0 = XYs_df12.iloc[:,9],
    #                                           fit_funcs = [self.ax_func, self.axb_func, self.ax2bxc_func, self.ax3bx2cxd_func],
    #                                           labelsx = f"Ed", labelsy = "Es")
    # figi, fit_infos = self.plot_fitting_lines(fig=None, fig_size = (175, 135), location=(3, 3, 1),
    #                                           save_name="10\u3001\u591a\u65b9\u7a0b\u62df\u5408\u56fe", 
    #                                           Xs0 = XYs_df11.iloc[:,4], Ys0 = XYs_df11.iloc[:,8],
    #                                           fit_funcs = [self.ax_func, self.axb_func, self.ax2bxc_func, self.ax3bx2cxd_func],
    #                                           labelsx = f"Vd", labelsy = "Vs")
    # figi, fit_infos = self.plot_fitting_lines(fig=None, fig_size = (175, 135), location=(3, 3, 1),
    #                                           save_name="10\u3001\u591a\u65b9\u7a0b\u62df\u5408\u56fe", 
    #                                           Xs0 = XYs_df12.iloc[:,4], Ys0 = XYs_df12.iloc[:,8],
    #                                           fit_funcs = [self.ax_func, self.axb_func, self.ax2bxc_func, self.ax3bx2cxd_func],
    #                                           labelsx = f"Vd", labelsy = "Vs")
    # plot_violinplot = self.plot_violinplot(fig=None, fig_size=(175, 90), location=(2, 3, 1), 
    #                                        save_name="3\u3001\u4e8c\u7ef4\u6563\u70b9+\u5c0f\u63d0\u7434\u56fe\uff08\u5206\u5e03+\u96c6\u4e2d\u5f62\u6001\uff09", 
    #                                        groups=[[0.683231135,0.680200643,0.712179231,0.709769268,0.679298532,0.677318444,0.710603883,0.707091943,0.675824149,0.67416327,0.704070534,0.7021254,0.674095122,0.672220144,0.70085805,0.69930583,0.671826523,0.670598464,0.698897765,0.697091176,0.670026322,0.668591304,0.695235388,0.694184173,0.669272812,0.667979251,0.692222821,0.691218565,0.667554994,0.666008597,0.690677311,0.689696734,0.665194613,0.664507023,0.687865753,0.687012245,0.663772441,0.685339597,0.663772441,0.685339597],
    #                                                ], 
    #                                        labels=['Coal'], 
    #                                        labelsx='x', labelsy='y')
