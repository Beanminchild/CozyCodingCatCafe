import pygame
from .Rectangle import Rectangle
from .Vector2D import *
from .Vector3D import *

from .Defaults import Defaults


class Viewport:

    def __init__(self, screen, scene):
        # The screen and scene instances to use when rendering:
        self.screen = screen
        self.scene = scene



        self.scale = 1.0
        self.screen_center = Vector2D(screen.get_width() / 2, screen.get_height() / 2)
        self.offset_x = self.screen_center.x  # Add these to control initial positioning
        self.offset_y = self.screen_center.y


        # The tile width and height in pixels.
        # Modify this values if you want tiles to be in different size.
        defaults = Defaults.get()
        self.tile_width = defaults.tile_width
        self.tile_height = defaults.tile_height
        self.culling_strategy = defaults.culling_strategy
        self.sorting_strategy = defaults.sorting_strategy

        self.center = Vector3D(0, 0)
        self.visible = []




    def draw(self):
        ''' Perform drawing of the viewport '''
        # Cull and sort the geometry:
        self.visible = self.culling_strategy.cull(self.screen, self.scene, self)
        self.sorting_strategy.sort_sprites(self.visible)

        # Draw the sprites:
        for sprite in self.visible:
            # Check if sprite has an image attribute
            if hasattr(sprite, 'image'):
                # Get the projected position
                projected_pos = self.project(sprite.location)

                # Scale the sprite's image
                scaled_width = int(sprite.image.get_width() * self.scale)
                scaled_height = int(sprite.image.get_height() * self.scale)
                scaled_image = pygame.transform.scale(sprite.image, (scaled_width, scaled_height))



                # Draw the scaled sprite at the projected position
                self.screen.blit(scaled_image, (projected_pos.x, projected_pos.y))
            else:
                # For sprites without an image (like Terrain), use their own draw method
                sprite.draw(self, self.screen)



    def get_center(self):
        return Vector3D(self.center.x, self.center.y, 0)



    def set_culling_strategy(self, strategy):
        self.culling_strategy = strategy

    def project(self, location):
        ''' Project from world location to screen position '''
        # Standard isometric projection
        x = (location.x - location.y) * (self.tile_width / 2)
        y = (location.x + location.y - location.z) * (self.tile_height / 2)

        # Apply scaling and offset
        scaled_x = x * self.scale + self.offset_x
        scaled_y = y * self.scale + self.offset_y

        return Vector2D(scaled_x, scaled_y)


    def set_center(self, center):
        # Update offset when setting center
        self.center = center
        # Adjust offsets to keep the scene centered
        self.offset_x = self.screen_center.x - center.x * (self.tile_width / 2)
        self.offset_y = self.screen_center.y - center.y * (self.tile_height / 2)

    def project_center(self):
        center_x = round(self.center.x, 1)
        center_y = round(self.center.y, 1)
        center_z = round(self.center.z, 1)
        x = (center_x - center_y) * (self.tile_width / 2)
        y = (center_x + center_y - center_z) * (self.tile_height / 2)
        return Vector2D(x, y)

    def pick_sprites(self, mouse_x, mouse_y):
        results = []

        for sprite in self.visible:
            is_picked = sprite.is_picked(self, mouse_x, mouse_y)
            if is_picked:
                results.append(sprite)
                parent = sprite.parent
                while parent is not None:
                    results.append(parent)
                    parent = parent.parent

        results.reverse()
        return results

    def get_tile_width(self):
        return self.tile_width * self.scale

    def get_tile_height(self):
        return self.tile_height * self.scale

