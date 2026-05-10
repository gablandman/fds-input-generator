#!/usr/bin/env python3
"""
FDS Input File Validator
Checks common issues in .fds input files before running FDS.
Usage: python validate_fds_input.py <input_file.fds>
"""

import sys
import re
import os
from collections import defaultdict

def parse_namelists(filepath):
    """Parse FDS input file into namelist records."""
    with open(filepath, 'r') as f:
        content = f.read()

    # Remove comments (text outside &.../ blocks)
    records = []
    pattern = r'&(\w+)\s+(.*?)\s*/'
    for match in re.finditer(pattern, content, re.DOTALL):
        group = match.group(1).upper()
        params = match.group(2).strip()
        records.append((group, params, match.start()))
    return records, content

def extract_param(params, key):
    """Extract a parameter value from a namelist parameter string."""
    pattern = rf"{key}\s*=\s*'([^']*)'|{key}\s*=\s*\"([^\"]*)\"|{key}\s*=\s*([^\s,/]+)"
    match = re.search(pattern, params, re.IGNORECASE)
    if match:
        return match.group(1) or match.group(2) or match.group(3)
    return None

def validate(filepath):
    """Validate an FDS input file and report issues."""
    if not os.path.exists(filepath):
        print(f"ERROR: File not found: {filepath}")
        return 1

    records, content = parse_namelists(filepath)
    errors = []
    warnings = []
    info = []

    groups = defaultdict(list)
    for group, params, pos in records:
        groups[group].append(params)

    # Check HEAD
    if 'HEAD' not in groups:
        errors.append("Missing &HEAD namelist (required)")
    else:
        chid = extract_param(groups['HEAD'][0], 'CHID')
        if chid:
            if ' ' in chid or '.' in chid:
                errors.append(f"CHID='{chid}' contains spaces or periods (not allowed)")
            info.append(f"CHID: {chid}")
        else:
            warnings.append("No CHID specified in &HEAD (will default to 'output')")

    # Check TAIL
    if 'TAIL' not in groups:
        warnings.append("Missing &TAIL / at end of file (recommended to avoid EOF issues)")

    # Check MESH
    if 'MESH' not in groups:
        errors.append("Missing &MESH namelist (required)")
    else:
        n_meshes = len(groups['MESH'])
        info.append(f"Number of meshes: {n_meshes}")
        for i, params in enumerate(groups['MESH']):
            ijk = extract_param(params, 'IJK')
            if ijk:
                parts = [int(x) for x in ijk.split(',')]
                if len(parts) == 3:
                    total_cells = parts[0] * parts[1] * parts[2]
                    info.append(f"  Mesh {i+1}: IJK={ijk} ({total_cells:,} cells)")
                    # Check for FFT-unfriendly dimensions
                    for dim_idx, dim in enumerate(parts[1:3]):  # J and K
                        d = dim
                        for p in [2, 3, 5]:
                            while d % p == 0:
                                d //= p
                        if d > 1:
                            dim_name = ['J', 'K'][dim_idx]
                            warnings.append(
                                f"  Mesh {i+1}: {dim_name}={parts[dim_idx+1]} has large prime factor "
                                f"({d}) - may slow FFT pressure solver. Use multiples of 2,3,5."
                            )

    # Check TIME
    if 'TIME' not in groups:
        warnings.append("Missing &TIME namelist (T_END defaults to 1 second)")
    else:
        t_end = extract_param(groups['TIME'][0], 'T_END')
        if t_end:
            info.append(f"Simulation duration: {t_end} s")

    # Check REAC
    if 'REAC' not in groups:
        warnings.append("No &REAC defined - no combustion will occur")
    else:
        fuel = extract_param(groups['REAC'][0], 'FUEL')
        if fuel:
            info.append(f"Fuel: {fuel}")

    # Check SURF IDs consistency
    defined_surfs = set()
    for params in groups.get('SURF', []):
        sid = extract_param(params, 'ID')
        if sid:
            defined_surfs.add(sid)
    defined_surfs.add('INERT')
    defined_surfs.add('OPEN')
    defined_surfs.add('MIRROR')
    defined_surfs.add('PERIODIC')
    defined_surfs.add('INTERPOLATED')
    defined_surfs.add('HVAC')

    for group in ['OBST', 'VENT']:
        for params in groups.get(group, []):
            for key in ['SURF_ID', 'SURF_ID3', 'SURF_ID6', 'SURF_IDS']:
                sid = extract_param(params, key)
                if sid and sid not in defined_surfs:
                    errors.append(f"&{group} references undefined SURF_ID='{sid}'")

    # Check MATL IDs
    defined_matls = set()
    for params in groups.get('MATL', []):
        mid = extract_param(params, 'ID')
        if mid:
            defined_matls.add(mid)

    for params in groups.get('SURF', []):
        mid = extract_param(params, 'MATL_ID')
        if mid and mid not in defined_matls:
            errors.append(f"&SURF references undefined MATL_ID='{mid}'")

    # Check DEVC has IDs
    for i, params in enumerate(groups.get('DEVC', [])):
        did = extract_param(params, 'ID')
        if not did:
            warnings.append(f"&DEVC #{i+1} missing ID (recommended for output clarity)")

    # Check for OPEN vents
    n_open = sum(1 for params in groups.get('VENT', [])
                 if extract_param(params, 'SURF_ID') == 'OPEN')
    if n_open > 0:
        info.append(f"Open boundaries: {n_open} OPEN vents")

    # Summary counts
    info.append(f"\nNamelist summary:")
    for group in sorted(groups.keys()):
        if group != 'TAIL':
            info.append(f"  &{group}: {len(groups[group])} record(s)")

    # Print results
    print(f"\n{'='*60}")
    print(f"FDS Input File Validation: {filepath}")
    print(f"{'='*60}\n")

    if info:
        print("INFO:")
        for msg in info:
            print(f"  {msg}")
        print()

    if warnings:
        print(f"WARNINGS ({len(warnings)}):")
        for msg in warnings:
            print(f"  [!] {msg}")
        print()

    if errors:
        print(f"ERRORS ({len(errors)}):")
        for msg in errors:
            print(f"  [X] {msg}")
        print()
        print("FIX ERRORS BEFORE RUNNING FDS.")
        return 1
    else:
        print("No errors found. File appears valid.")
        return 0

if __name__ == '__main__':
    if len(sys.argv) != 2:
        print("Usage: python validate_fds_input.py <input_file.fds>")
        sys.exit(1)
    sys.exit(validate(sys.argv[1]))
