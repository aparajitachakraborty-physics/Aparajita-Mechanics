# -*- coding: utf-8 -*-
"""
Created on Wed May 27 13:46:17 2026

@author: Aparajita Chakraborty
"""
# ========================================================
# Project: Projectile Motion Trajectory Tracker
# ========================================================

print("--- Text-Based Projectile Motion Trajectory Engine ---")

# 1. INPUT AREA: Dynamic variables from the keyboard
u = float(input("Enter the initial launch velocity in m/s (u): "))
total_time = float(input("Enter the total flight duration to track in seconds: "))

# Hardcoded physics constants and angle factors (Launch Angle = 45 degrees)
g = 9.8
sin_45 = 0.7071
cos_45 = 0.7071

# Calculate constant initial component velocities
u_x = u * cos_45
u_y_initial = u * sin_45

print("\n=============== TRAJECTORY LOG =================") 
print("Time(s)  |  Horizontal-X(m)  | Vertical-Y(m)")
print("-------------------------------------------------")

# 2. THE COMPUTATION LOOP: Track positions at regular time intervals
steps = int(total_time / 0.2)
for i in range(steps + 1):
    t = i * 0.2 # Dynamic time tracking step
    
    # Kinematics equatuions handled entirely via basic algebra loops
    x_position = u_x * t
    y_position = (u_y_initial * t) - (0.5 * g * t *t)
    
    # Stop tracking if the object hits the ground (height drops below 0)
    if y_position < 0 and i > 0:
        print(f"{t:.1f}s     |  Objects has impacted the ground.")
        break
    
    # Print the coordinates cleanly
    print(f"{t:.1f}s     |  {x_position:.2f}m             |  {y_position:.2f}m")
    
print("==================================================")