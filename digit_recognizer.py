import os, json, torch
import torch.utils.data as data
import torchvision.transforms.v2 as tfs

from PIL import Image

class DigitDataSet(data.Dataset): 
    def __init__(self, path, train=True, transform=None): # writing initializer.
        '''
        path is the path to dataset with digits. train is the parameter that defines wich data is used train or test (Train-True, Test-False).
        .
        '''
        self.path = os.path.join(path, 'train' if train else: 'test')
        self.transform = transform
        
        with open(os.path.join(path, 'format.json'), 'r') as f:
            self.format = json.load(f) # we will get a dict with class description
        
        self.length = 0
        self.files = []
        self.targets = 
