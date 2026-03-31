import os
import sys
import subprocess

os.chdir(os.path.dirname(os.path.abspath(__file__)))

print("=" * 50)
print("Bling-Bang-Bang-Born PyInstaller Build")
print("=" * 50)
print()

print("[1/3] Checking dependencies...")
try:
    import cv2
    import PIL
    import pygame
    import numpy
    print("All dependencies OK")
except ImportError as e:
    print(f"Missing: {e}")
    print("Installing...")
    subprocess.run([sys.executable, "-m", "pip", "install", "-r", "requirements.txt"])
print()

print("[2/3] Cleaning old files...")
import shutil
if os.path.exists("build"):
    shutil.rmtree("build")
if os.path.exists("dist"):
    shutil.rmtree("dist")
print()

print("[3/3] Building...")
subprocess.run([sys.executable, "-m", "PyInstaller", "BlingBangBangBorn.spec", "--clean"])
print()

if os.path.exists("dist/BlingBangBangBorn/BlingBangBangBorn.exe"):
    print("=" * 50)
    print("Build SUCCESS!")
    print("Location: dist/BlingBangBangBorn/BlingBangBangBorn.exe")
    print("=" * 50)
else:
    print("=" * 50)
    print("Build may have failed. Check errors above.")
    print("=" * 50)

input("Press Enter to exit...")
