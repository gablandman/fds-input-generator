# FDS Troubleshooting and Common Errors

## Immediate Crash / Won't Start

### "ERROR: CHID already exists"
- FDS found existing output files with the same CHID
- Fix: Delete old output files, use a different CHID, or set `OVERWRITE=T` on `&MISC`

### "ERROR: Numerical instability"
- The simulation diverged at startup
- Fix: Reduce initial time step with `DT=0.001` on `&TIME`, or check for
  unreasonable boundary conditions

### "ERROR: Invalid namelist"
- Typo in a namelist keyword or bad formatting
- Fix: Check for missing `/` at end of namelist, tab characters (not allowed),
  or misspelled parameter names. FDS is case-sensitive for string values.

### "ERROR: SURF_ID not found"
- A SURF_ID referenced on an OBST/VENT doesn't match any &SURF line
- Fix: Ensure exact string match including case and spaces

## Runtime Stability Issues

### CFL condition violation / time step too small
- The time step drops to near-zero and the simulation stalls
- Causes:
  - Mesh too coarse for the fire size
  - Large velocity from fan/vent boundary conditions
  - Flow obstruction creating unphysical acceleration
- Fixes:
  - Refine mesh (reduce dx)
  - Reduce `CFL_MAX` to 0.8 on `&MISC`
  - Check vent velocities aren't unreasonably high
  - Set `RESTRICT_TIME_STEP=T` on `&TIME` (default)

### "WARNING: Pressure iterations did not converge"
- Multi-mesh pressure solver struggling
- Fix: Increase `MAX_PRESSURE_ITERATIONS` on `&PRES` (try 20-100)
- Also check mesh alignment with `CHECK_MESH_ALIGNMENT=T`

### Temperature exceeding physical limits
- Gas temperature > 2000 C or < -50 C
- Fix: Check for incorrect HRRPUA (too high for mesh resolution),
  or set `MAXIMUM_TEMPERATURE` and `MINIMUM_TEMPERATURE` on `&CLIP`

## Geometry Issues

### Obstructions not appearing in Smokeview
- XB coordinates outside the mesh domain → silently ignored
- Fix: Ensure all XB values fall within at least one `&MESH` XB range

### Thin obstructions thickened
- FDS snaps geometry to the grid. A wall thinner than dx becomes 1-cell thick
- Fix: Use thin obstructions (set two XB values equal), or refine the mesh

### HOLE not cutting through OBST
- HOLE XB doesn't overlap with OBST XB
- Fix: HOLE must fully overlap the OBST in the through-direction.
  The HOLE can extend beyond the OBST boundaries.
- Also check: `PERMIT_HOLE=T` on the OBST (default is T)

### OPEN vents not working
- `SURF_ID='OPEN'` only works on exterior boundaries of the mesh domain
- Cannot use OPEN on interior surfaces
- Fix: Extend the mesh boundary to where you want the opening

## Combustion Issues

### No fire / zero HRR
- REAC fuel name doesn't match any known fuel or defined SPEC
- HRRPUA vent is outside the mesh
- RAMP starts at F=0 and never increases
- Fix: Check `FUEL='...'` matches exactly, verify vent XB is inside mesh

### Unrealistic soot/CO levels
- Soot or CO yields too high or too low
- Fix: Use literature values for the fuel type (see materials reference)

### Extinction / fire goes out
- Fire extinguishes due to oxygen depletion or flame extinction model
- Fix: Ensure adequate ventilation; check `SUPPRESSION=T/F` on `&COMB`;
  adjust `CRITICAL_FLAME_TEMPERATURE` if needed

## Output Issues

### Empty or missing CSV files
- No `&DEVC` lines → no `_devc.csv`
- `OUTPUT=F` on a DEVC suppresses its output
- DEVC XYZ outside the mesh domain
- Fix: Verify device locations are inside the computational domain

### Slice files show uniform/wrong values
- Slice plane (PBX/PBY/PBZ) outside the mesh
- Wrong QUANTITY name
- Fix: Ensure PBX/PBY/PBZ is within the mesh XB range

### HRR in _hrr.csv doesn't match expected
- HRRPUA is per unit area; total HRR = HRRPUA * vent_area
- RAMP or TAU_Q modifying the HRR over time
- Multiple vents contributing
- Fix: Calculate expected HRR = HRRPUA * (XB2-XB1) * (XB4-XB3)

## Performance Optimization

### Simulation too slow
1. **Reduce mesh resolution**: Start with D*/dx = 5-8 for screening
2. **Reduce output frequency**: Set DT_SLCF, DT_BNDF to larger values
3. **Remove unnecessary BNDF**: Each QUANTITY adds significant I/O
4. **Use MPI parallelism**: Split domain into multiple meshes
5. **Reduce radiation angles**: `NUMBER_RADIATION_ANGLES=50` on `&RADI`
6. **Use VLES mode**: Default `SIMULATION_MODE='VLES'` is fastest
7. **Disable Smoke3D**: `SMOKE3D=F` on `&DUMP` if not needed

### Memory issues
- Very large meshes (>10M cells per mesh) may exhaust memory
- Fix: Split into multiple meshes using MULT or manual mesh definition

## Stopping and Restarting

### Graceful stop
Create an empty file named `CHID.stop` in the output directory.
FDS checks for this file every time step and shuts down cleanly.

### Restart from checkpoint
1. Add `DT_RESTART=300.` to `&DUMP` (saves every 300s)
2. After stopping, add `RESTART=T` to `&MISC`
3. Don't delete the `.restart` file
4. Re-run with `fds input_file.fds`

**WARNING**: Do not add/remove OBST, VENT, or MESH lines between restarts.
Only minor changes (output frequency, DT) are safe.

## Common Parameter Conflicts

| Conflict | Error | Fix |
|----------|-------|-----|
| CONDUCTIVITY set but no DENSITY | "thermally-thick requires density" | Add DENSITY and SPECIFIC_HEAT |
| HRRPUA + MLRPUA on same SURF | Contradictory fire specification | Use one or the other |
| OPEN vent on non-boundary face | "OPEN can only be on mesh boundary" | Move vent to mesh edge |
| IJK with large prime factor | Slow FFT performance | Use factors of 2,3,5 |
| XB(1) > XB(2) | "Invalid XB" | Ensure min < max for all pairs |
| Multiple DEFAULT=T surfaces | Ambiguous default | Only one SURF should have DEFAULT=T |

## Diagnostic Output File (CHID.out)

Key things to check in the `.out` file:
- **Version number** at the top
- **Mesh information**: cell counts, resolution
- **Time step** history: look for very small time steps
- **VELOCITY_ERROR**: should stay below ~0.01 m/s for well-resolved cases
- **Radiation**: check that RADIATION=T if needed
- **Warnings and errors**: search for "WARNING" and "ERROR"
