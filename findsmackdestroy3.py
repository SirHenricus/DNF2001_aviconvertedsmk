
# Find, Smack, Destroy! v3
# Made By SirHenricus, December 2026
# Made for MacOS users, requires ffmpeg
# Finds all Smacker and Bink video files in a provided directory and creates an ffmpeg input list of all of them

# This was originally a zsh script but it wasn't working out, so I'm doing a python script instead

import sys
import subprocess
import os
from pathlib import Path

if len(sys.argv) == 1:
    print("No file path to detect any files in.")
    sys.exit()

INPUT = sys.argv[1]
#INPUT = "/Users/macbookpro/Downloads/ProjectKindareal/DNFRP-Duke-It-Out-0.2.1"

print("\n--Find, Smack, Destroy!--\n")

print(f"converting {INPUT}!\n")

# get the smacker files
def getsmacker():
    
    #result = subprocess.run(["/usr/bin/find", INPUT, "-type", "f", "-iname", '*.smk', "-print0"], capture_output=True, text=True)

    FIND = """
files=( "${(@0)$(find "$1" -type f -iname "*.$2" -print0)}" )
files=( ${files:#} )
print -N -- $files
"""
    
    result = subprocess.run(["zsh", "-c", FIND, "--", INPUT, "smk"], capture_output=True, text=True)

    files = [f for f in result.stdout.split("\0") if f]

    if result.stdout.strip() == "":
        print("NO OUTPUT!")
        print(f"smk ERROR:\n {result.stderr}\n")
        sys.exit()

    return files

# get bink 1 files
def getbink():
    
    FIND = """
files=( "${(@0)$(find "$1" -type f -iname "*.$2" -print0)}" )
files=( ${files:#} )
print -N -- $files
"""
    
    result = subprocess.run(["zsh", "-c", FIND, "--", INPUT, "bnk"], capture_output=True, text=True)

    files = [f for f in result.stdout.split("\0") if f]

    if result.stdout.strip() == "":
        print("NO OUTPUT!")
        print(f"bnk ERROR:\n {result.stderr}\n")
        #sys.exit()

    return files

# get bink 2 files
def getbink2():
    
    FIND = """
files=( "${(@0)$(find "$1" -type f -iname "*.$2" -print0)}" )
files=( ${files:#} )
print -N -- $files
"""
    
    result = subprocess.run(["zsh", "-c", FIND, "--", INPUT, "bk2"], capture_output=True, text=True)

    files = [f for f in result.stdout.split("\0") if f]

    if result.stdout.strip() == "":
        print("NO OUTPUT!")
        print(f"bk2 ERROR:\n {result.stderr}\n")

    return files

# combine the list of files

ALLTHEFILES = getsmacker() + getbink() + getbink2()

# found files log
print("Smacker files found:\n")
print("\n".join(getsmacker()))
print("\nBink files found:\n")
print("\n".join(getbink()))
print("\nBink v2 files found:\n")
print("\n".join(getbink2()))

print("converting files----------------------")

# converting the files
for file in ALLTHEFILES:

    flname = Path(file).stem
    
    #result = subprocess.run(["/usr/local/bin/ffmpeg", "-i", file, "-c", "copy", f"{flname}_convert.mp4"], capture_output=True, text=True)
    result = subprocess.run(["/usr/local/bin/ffmpeg", "-i", file, f"FSDOutput/{flname}_convert.avi"], capture_output=True, text=True)
    print(f"OUTPUT:\n {result.stdout.strip()}\n")
    print(f"ERROR:\n {result.stderr}\n")

print("ALL DONE!")



