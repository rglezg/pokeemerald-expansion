#!/usr/bin/env python3
"""Generate compile_commands.json for pokeemerald-expansion"""

import json
import os
from pathlib import Path

# Base directory
base_dir = Path(__file__).parent.absolute()

# Compiler and flags from Makefile
compiler = "arm-none-eabi-gcc"
flags = [
    "-iquote", "include",
    "-Wno-trigraphs",
    "-DMODERN=1",
    "-DTESTING=0",
    "-std=gnu17",
    "-mthumb",
    "-mthumb-interwork",
    "-O2",
    "-mabi=apcs-gnu",
    "-mtune=arm7tdmi",
    "-march=armv4t",
    "-Wno-pointer-to-int-cast",
    "-Werror",
    "-Wall",
    "-Wno-strict-aliasing",
    "-Wno-attribute-alias",
    "-Woverride-init",
    "-Wnonnull",
    "-Wenum-conversion",
]

# Find all .c files in src directory
src_files = list(Path("src").rglob("*.c"))

# Generate compile commands
compile_commands = []

for src_file in sorted(src_files):
    src_path = str(src_file)
    obj_path = f"build/modern/{src_path[:-2]}.o"
    
    command_entry = {
        "directory": str(base_dir),
        "file": str(base_dir / src_file),
        "arguments": [compiler] + flags + ["-c", src_path, "-o", obj_path],
        "output": str(base_dir / obj_path)
    }
    
    compile_commands.append(command_entry)

# Write to compile_commands.json
output_file = base_dir / "compile_commands.json"
with open(output_file, "w") as f:
    json.dump(compile_commands, f, indent=2)

print(f"Generated {output_file} with {len(compile_commands)} entries")
