# FDS Mesh Resolution Guide

## The Characteristic Fire Diameter (D*)

D* is the fundamental length scale for fire plume resolution:

```
D* = (Q_dot / (rho_inf * c_p * T_inf * sqrt(g)))^(2/5)
```

**Simplified formula** (standard ambient conditions):
```
D* = 0.0334 * Q_dot^0.4    (meters, Q_dot in kW)
```

### Quick Reference Table

| HRR (kW) | D* (m) | dx for D*/dx=10 (cm) | dx for D*/dx=16 (cm) |
|-----------|--------|---------------------|---------------------|
| 100 | 0.26 | 2.6 | 1.6 |
| 500 | 0.47 | 4.7 | 2.9 |
| 1000 | 0.59 | 5.9 | 3.7 |
| 2000 | 0.77 | 7.7 | 4.8 |
| 5000 | 1.08 | 10.8 | 6.7 |
| 10000 | 1.41 | 14.1 | 8.8 |
| 30000 | 2.09 | 20.9 | 13.1 |

## Resolution Guidelines

| D*/dx ratio | Application | Quality |
|-------------|-------------|---------|
| 4-8 | Coarse screening, geometry check | Low |
| 8-12 | Standard engineering applications | Moderate |
| 12-16 | Detailed engineering analysis | Good |
| 16-20 | Research/validation | High |
| >20 | DNS-quality (with appropriate SIMULATION_MODE) | Very high |

**Start coarse, refine as needed.** Initial runs at D*/dx=5-8 should complete in
under an hour, letting you verify geometry and fire behavior before committing
to finer grids.

## Cell Sizing Best Practices

### Aspect ratio
- Keep cells roughly cubic: aspect ratio < 2:1
- Large aspect ratios degrade LES quality

### FFT efficiency
- J and K dimensions of `IJK` should factor into small primes (2, 3, 5)
- I dimension (x-direction) has no FFT restriction
- Good: 24, 30, 36, 40, 48, 50, 60, 72, 80, 90, 96, 100, 108, 120
- Bad: 37, 41, 43, 47, 53 (prime numbers)
- The pressure solver uses FFT in y and z, occupying ~10% of CPU time

### Domain sizing
- Extend the domain beyond the fire and region of interest
- For open-air fires: extend at least 1-2 D* beyond the fire in horizontal
  directions and 2-3 D* above the expected flame height
- For compartments: the domain usually matches the room geometry

## Multi-Mesh Strategies

### When to use multiple meshes
- Domain too large for a single mesh at desired resolution
- Parallel (MPI) computation needed
- Local refinement around fire source

### Alignment rules
- Abutting cells must have the same cross-sectional area OR an integral
  number of fine cells must cover each coarse cell
- Each coarse cell must only see fine cells from ONE mesh
- Mesh refinement ratios > 4:1 should be avoided
- Use `CHECK_MESH_ALIGNMENT=T` with `T_END=0` to verify

### Load balancing
- Each mesh is assigned to one MPI process
- Balance cell counts across meshes for efficient parallelization
- Multiple meshes can share a process: `MPI_PROCESS=N`

### Creating mesh arrays with MULT
```
&MESH IJK=30,30,30, XB=0,3,0,3,0,3, MULT_ID='mesh_array' /
&MULT ID='mesh_array', DX=3., DY=3., I_UPPER=1, J_UPPER=1 /
Creates a 2x2 array of meshes (4 total)
```

## Computational Cost Estimation

Rough guidelines:
- CPU time scales approximately as N_cells^(4/3) (because dx affects both
  spatial and temporal resolution via CFL condition)
- Doubling resolution in all directions → ~10x more CPU time
- Each MPI process handles one mesh; ideal is ~100k-500k cells per mesh
- Very large cells (>1m) lose fire physics; very small (<1cm) become DNS

## A Posteriori Mesh Quality Check

FDS can compute turbulence resolution metrics after a run:
```
&DEVC XYZ=..., QUANTITY='MEASURE OF TURBULENCE RESOLUTION', ID='MTR' /
```

Values:
- < 0.2: Well-resolved LES
- 0.2-0.4: Adequate for engineering
- > 0.4: Under-resolved, refine mesh

## Example: Sizing a 1 MW Room Fire

```
Q_dot = 1000 kW
D* = 0.0334 * 1000^0.4 = 0.0334 * 15.85 = 0.53 m

Target: D*/dx = 10 → dx = 0.053 m ≈ 0.05 m (5 cm cells)

Room: 4m x 4m x 2.4m
IJK = 80, 80, 48 → dx=dy=dz = 0.05 m
Total cells: 307,200

Check FFT: J=80 (=2^4 * 5), K=48 (=2^4 * 3) → both good
```
