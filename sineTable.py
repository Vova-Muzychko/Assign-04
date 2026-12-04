# Copyright 2026 Vova M
# Created by: Vova M
# Date: December 3, 2026
# This program creates a sine table from 0 to 360 degrees.

import math

print("Welcome to the Sine Table Program!")
print("Sine values from 0 to 360 degrees")
print("----------------------------------")

print("Degree       Sine")
print("----------------------")

for degree in range(361):
    radians = degree * math.pi / 180
    sine_value = math.sin(radians)

    if abs(sine_value) < 0.00005:
        sine_value = 0.0

    print(f"{degree:<12}{sine_value:.4f}")

print("----------------------")
print("Program finished!")
