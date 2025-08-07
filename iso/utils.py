import random

import pygame
from pygame.locals import *

# Image loader functions
images = {}


def load_image(path):
    global images
    if path in images:
        return images[path]
    else:
        img = pygame.image.load(path).convert_alpha()
        img.set_colorkey((255,0,255))  # Set pink as colorkey
        images[path] = img
        return img
