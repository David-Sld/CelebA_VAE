# -*- coding: utf-8 -*-
"""
Created on Fri Jan  2 16:12:36 2026

@author: User
"""

def load_image_names(file_path):
    with open(file_path, 'r') as f:
        return [line.strip() for line in f]