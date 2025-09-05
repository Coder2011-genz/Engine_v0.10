#!/usr/bin/env python3
"""
Shadow Mapping Example for the Engine

This script demonstrates the shadow mapping functionality.
Run this to see shadows in action!
"""

from Engine import Engine
from Models.Model import *
from Render.Material import Material

class ShadowExample(Engine):
    def __init__(self):
        super().__init__()
        # Add some additional objects to better demonstrate shadows
        self.add_demo_objects()
    
    def add_demo_objects(self):
        """Add some objects to demonstrate shadow mapping"""
        # Add a ground plane
        ground = Cube(self, position=(0, -2, 0), scale=(20, 0.2, 20), 
                     material=Material(color=(0.8, 0.8, 0.8, 1.0)))
        ground.name = 'Ground Plane'
        self.scene.add(ground)
        
        # Add some floating cubes
        cube1 = Cube(self, position=(-3, 2, -3), scale=(1.5, 1.5, 1.5),
                    material=Material(color=(1.0, 0.2, 0.2, 1.0)))
        cube1.name = 'Red Cube'
        self.scene.add(cube1)
        
        cube2 = Cube(self, position=(3, 1, 2), scale=(1, 2, 1),
                    material=Material(color=(0.2, 1.0, 0.2, 1.0)))
        cube2.name = 'Green Cube'
        self.scene.add(cube2)
        
        cube3 = Cube(self, position=(0, 3, 0), scale=(1, 1, 1),
                    material=Material(color=(0.2, 0.2, 1.0, 1.0)))
        cube3.name = 'Blue Cube'
        self.scene.add(cube3)

if __name__ == '__main__':
    print("Starting Shadow Mapping Example...")
    print("Controls:")
    print("- F1: Enable mouse look")
    print("- F2: Disable mouse look") 
    print("- WASD: Move camera")
    print("- Mouse: Look around (when enabled)")
    print("- ESC: Exit")
    
    engine = ShadowExample()
    engine.run()