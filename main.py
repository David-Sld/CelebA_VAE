# -*- coding: utf-8 -*-
"""
Created on Fri Jan  2 16:11:18 2026

@author: User
"""

import numpy as np
import os

import torch
from torchvision import datasets, transforms
import torchvision.utils
import torch.nn as nn
import torch.nn.functional as F

import matplotlib.pyplot as plt
from PIL import ImageFile, Image
ImageFile.LOAD_TRUNCATED_IMAGES = True
from torchvision.utils import make_grid
from torch.utils.data.sampler import SubsetRandomSampler

img_size = 128
capacity = 64
latent_dims = 32
learning_rate = 0.001
n_epochs = 10
variational_beta = 1
batch_size = 32
device = "cpu"

root_dir = "DataSet/"
names = load_image_names("./" + root_dir + "list_eval_partition.txt")