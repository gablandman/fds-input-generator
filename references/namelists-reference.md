# FDS Namelist Groups - Complete Parameter Reference

Based on FDS User Guide, NIST SP 1019, Sixth Edition (FDS 6.10.1).

## BACK (Background Species)

| Keyword | Type | Description | Default |
|---------|------|-------------|---------|
| `SPEC_ID` | Char. Array | Species IDs for background | |
| `MASS_FRACTION` | Real Array | Mass fractions | |

## BNDF (Boundary File Parameters)

| Keyword | Type | Description | Default |
|---------|------|-------------|---------|
| `CELL_CENTERED` | Logical | Cell-centered output | F |
| `MATL_ID` | Character | Material for solid phase output | |
| `PART_ID` | Character | Particle class | |
| `PROP_ID` | Character | Property set | |
| `QUANTITY` | Character | Output quantity (e.g., `'WALL TEMPERATURE'`, `'GAUGE HEAT FLUX'`) | |
| `SPEC_ID` | Character | Species for output | |
| `TEMPORAL_STATISTIC` | Character | Time statistic | |

## CATF (Concatenate Input Files)

| Keyword | Type | Description | Default |
|---------|------|-------------|---------|
| `OTHER_FILES` | Char. Array | List of files to include (up to 20) | |

## CLIP (Clipping Parameters)

| Keyword | Type | Description | Default |
|---------|------|-------------|---------|
| `CLIP_DT_RESTRICTIONS_MAX` | Integer | Max DT restriction count | 5 |
| `MAXIMUM_DENSITY` | Real (kg/m3) | Upper density limit | |
| `MAXIMUM_TEMPERATURE` | Real (C) | Upper temperature limit | |
| `MINIMUM_DENSITY` | Real (kg/m3) | Lower density limit | |
| `MINIMUM_TEMPERATURE` | Real (C) | Lower temperature limit | |

## COMB (General Combustion Parameters)

| Keyword | Type | Description | Default |
|---------|------|-------------|---------|
| `CHECK_REALIZABILITY` | Logical | Check mixture fraction bounds | F |
| `EXTINCTION_MODEL` | Character | `'EXTINCTION 1'` or `'EXTINCTION 2'` | |
| `FIXED_MIX_TIME` | Real (s) | Fixed mixing time | |
| `FREE_BURN_TEMPERATURE` | Real (C) | Ignition temperature | 600 |
| `INITIAL_UNMIXED_FRACTION` | Real | Initial unmixed fuel fraction | 1.0 |
| `SUPPRESSION` | Logical | Enable flame suppression | T |

## CSVF (Comma Separated Velocity Files)

| Keyword | Type | Description | Default |
|---------|------|-------------|---------|
| `SPECFILE` | Character | Species initialization file | |
| `TMPFILE` | Character | Temperature initialization file | |
| `UVWFILE` | Character | Velocity initialization file | |

## CTRL (Control Function Parameters)

| Keyword | Type | Description | Default |
|---------|------|-------------|---------|
| `CONSTANT` | Real | Constant for math operations | |
| `DELAY` | Real (s) | Activation delay | 0. |
| `FUNCTION_TYPE` | Character | `'ANY'`, `'ALL'`, `'ONLY'`, `'AT_LEAST'`, `'TIME_DELAY'`, `'DEADBAND'`, `'RESTART'`, `'KILL'`, `'CUSTOM'`, `'PID'`, `'PERCENTILE'`, `'SUM'`, `'SUBTRACT'`, `'MULTIPLY'`, `'DIVIDE'`, `'POWER'`, `'EXP'`, `'LOG'`, `'COS'`, `'SIN'` | |
| `ID` | Character | Unique identifier | |
| `INITIAL_STATE` | Logical | Starting state | F |
| `INPUT_ID` | Char. Array | Device/control inputs | |
| `LATCH` | Logical | Latch on activation | T |
| `N` | Integer | Number for AT_LEAST | 1 |
| `ON_BOUND` | Character | `'LOWER'` or `'UPPER'` for DEADBAND | `'LOWER'` |
| `SETPOINT(2)` | Real | Setpoint values | |
| `TARGET_VALUE` | Real | PID target | 0. |
| `TRIP_DIRECTION` | Integer | +1 or -1 | 1 |

## DEVC (Device Parameters)

| Keyword | Type | Description | Default |
|---------|------|-------------|---------|
| `BYPASS_FLOWRATE` | Real (kg/s) | Sprinkler bypass rate | 0 |
| `CONVERSION_ADDEND` | Real | Output addend | 0 |
| `CONVERSION_FACTOR` | Real | Output multiplier | 1 |
| `CTRL_ID` | Character | Control function link | |
| `DELAY` | Real (s) | Activation delay | 0 |
| `DEPTH` | Real (m) | Solid phase depth | 0 |
| `DRY` | Logical | Dry volume fraction | F |
| `DUCT_ID` | Character | HVAC duct | |
| `FLOWRATE` | Real (kg/s) | Sprinkler flow rate | 0 |
| `ID` | Character | Unique identifier (required) | |
| `IOR` | Integer | Orientation (-3 to 3) | |
| `MATL_ID` | Character | Material for solid output | |
| `NODE_ID` | Character(2) | HVAC node | |
| `ORIENTATION` | Real Triplet | Device facing direction | 0,0,-1 |
| `OUTPUT` | Logical | Write to CSV | T |
| `PART_ID` | Character | Particle class | |
| `PIPE_INDEX` | Integer | Sprinkler pipe | 1 |
| `POINTS` | Integer | Number of points | 1 |
| `PROP_ID` | Character | Property set link | |
| `QUANTITY` | Character | What to measure (required) | |
| `QUANTITY2` | Character | Second quantity | |
| `QUANTITY_RANGE(2)` | Real | Min/max range | -1E50, 1E50 |
| `SETPOINT` | Real | Activation setpoint | |
| `SMOOTHING_FACTOR` | Real | Temporal smoothing | 0 |
| `SPATIAL_STATISTIC` | Character | `'MEAN'`, `'MAX'`, `'MIN'`, `'VOLUME INTEGRAL'`, `'SURFACE INTEGRAL'`, `'MASS MEAN'`, etc. | |
| `SPEC_ID` | Character | Species for measurement | |
| `STATISTICS_START` | Real (s) | Stats start time | T_BEGIN |
| `STATISTICS_END` | Real (s) | Stats end time | |
| `SURF_ID` | Character | Surface for measurement | |
| `TEMPORAL_STATISTIC` | Character | `'TIME AVERAGE'`, `'TIME INTEGRAL'`, `'MAX'`, `'MIN'`, `'COV'`, `'AREA WEIGHTED MEAN'` | |
| `TIME_AVERAGED` | Logical | Time-average output | |
| `TIME_HISTORY` | Logical | Output time history | |
| `UNITS` | Character | Output units label | |
| `XB(6)` | Real (m) | Volume/plane bounds for integrated quantities | |
| `XYZ(3)` | Real (m) | Device location (required for point devices) | |

## DUMP (Output Parameters)

| Keyword | Type | Description | Default |
|---------|------|-------------|---------|
| `CFL_FILE` | Logical | Write CFL data | F |
| `CLIP_RESTART_FILES` | Logical | Clip restart files | T |
| `DT_BNDF` | Real (s) | Boundary file interval | dt/NFRAMES |
| `DT_CTRL` | Real (s) | Control output interval | 2dt |
| `DT_DEVC` | Real (s) | Device output interval | dt/NFRAMES |
| `DT_HRR` | Real (s) | HRR output interval | dt/NFRAMES |
| `DT_ISOF` | Real (s) | Isosurface interval | dt/NFRAMES |
| `DT_PL3D` | Real (s) | Plot3D interval | 2dt |
| `DT_PROF` | Real (s) | Profile interval | dt/NFRAMES |
| `DT_RESTART` | Real (s) | Restart file interval | 2dt |
| `DT_SL3D` | Real (s) | 3D slice interval | 2dt |
| `DT_SLCF` | Real (s) | Slice file interval | dt/NFRAMES |
| `DT_SMOKE3D` | Real (s) | Smoke3D interval | dt/NFRAMES |
| `FLUSH_FILE_BUFFERS` | Logical | Flush output buffers | T |
| `MASS_FILE` | Logical | Write mass data | F |
| `NFRAMES` | Integer | Number of output frames | 1000 |
| `RESULTS_DIR` | Character | Output directory | |
| `SMOKE3D` | Logical | Write smoke3D data | T |
| `STATUS_FILES` | Logical | Write status files | F |
| `VELOCITY_ERROR_FILE` | Logical | Write velocity errors | F |

## GEOM (Unstructured Geometry Parameters)

| Keyword | Type | Description | Default |
|---------|------|-------------|---------|
| `BINARY_FILE` | Character | Binary geometry file | |
| `FACES` | Int. Array | Triangle face indices | |
| `ID` | Character | Geometry identifier | |
| `SURF_ID` | Character | Default surface | `'INERT'` |
| `VERTS` | Real Array | Vertex coordinates (x,y,z triplets) | |
| `SPHERE_ORIGIN` | Real Triplet (m) | Sphere center | |
| `SPHERE_RADIUS` | Real (m) | Sphere radius | |
| `CYLINDER_ORIGIN` | Real Triplet (m) | Cylinder base center | |
| `CYLINDER_RADIUS` | Real (m) | Cylinder radius | |
| `CYLINDER_LENGTH` | Real (m) | Cylinder length | |
| `CYLINDER_AXIS` | Real Triplet | Cylinder axis direction | |

## HEAD (Header Parameters)

| Keyword | Type | Description | Default |
|---------|------|-------------|---------|
| `CHID` | Character | Job ID (max 50 chars, no periods/spaces) | `'output'` |
| `TITLE` | Character | Descriptive title (max 256 chars) | |

## HOLE (Obstruction Cutout)

| Keyword | Type | Description | Default |
|---------|------|-------------|---------|
| `COLOR` | Character | Color of hole edges | |
| `CTRL_ID` | Character | Control function | |
| `DEVC_ID` | Character | Device control | |
| `ID` | Character | Identifier | |
| `MULT_ID` | Character | Multiplier | |
| `XB(6)` | Real (m) | Bounding box to cut | |

## HVAC (HVAC System Definition)

| Keyword | Type | Description | Default |
|---------|------|-------------|---------|
| `AREA` | Real (m2) | Duct cross-section area | |
| `COOLANT_MASS_FLOW` | Real (kg/s) | Aircoil coolant flow | |
| `COOLANT_SPECIFIC_HEAT` | Real (kJ/kgK) | Coolant cp | |
| `COOLANT_TEMPERATURE` | Real (C) | Coolant inlet temperature | |
| `DAMPER` | Logical | Duct is a damper | F |
| `DIAMETER` | Real (m) | Duct diameter | |
| `ID` | Character | Identifier | |
| `LENGTH` | Real (m) | Duct length | |
| `LOSS` | Real Array | Flow loss coefficients | 0.0 |
| `MASS_FLOW` | Real (kg/s) | Fixed mass flow | |
| `MAX_FLOW` | Real (m3/s) | Fan max volume flow | |
| `MAX_PRESSURE` | Real (Pa) | Fan max pressure | |
| `NODE_ID` | Char. Doublet | Upstream/downstream nodes | |
| `ROUGHNESS` | Real (m) | Duct roughness | 0.0 |
| `TYPE_ID` | Character | `'DUCT'`, `'NODE'`, `'FAN'`, `'FILTER'`, `'AIRCOIL'` | |
| `VENT_ID` | Character | Connected vent | |
| `VOLUME_FLOW` | Real (m3/s) | Fixed volume flow | |

## INIT (Initial Conditions)

| Keyword | Type | Description | Default |
|---------|------|-------------|---------|
| `HRRPUV` | Real (kW/m3) | Initial HRR per unit volume | |
| `MASS_FRACTION(:)` | Real Array | Initial species mass fractions | Ambient |
| `PART_ID` | Character | Particle class to insert | |
| `TEMPERATURE` | Real (C) | Initial temperature | TMPA |
| `VOLUME_FRACTION(:)` | Real Array (mol/mol) | Initial species volume fractions | Ambient |
| `XB(6)` | Real (m) | Region bounds | |

## ISOF (Isosurface Parameters)

| Keyword | Type | Description | Default |
|---------|------|-------------|---------|
| `QUANTITY` | Character | Variable for isosurface | |
| `SPEC_ID` | Character | Species | |
| `VALUE(:)` | Real Array | Isosurface values | |

## MATL (Material Properties)

| Keyword | Type | Description | Default |
|---------|------|-------------|---------|
| `A(:)` | Real Array (1/s) | Pre-exponential factor | |
| `ABSORPTION_COEFFICIENT` | Real (1/m) | Radiation absorption | 50000. |
| `BOILING_TEMPERATURE` | Real (C) | Boiling point | 5000. |
| `CONDUCTIVITY` | Real (W/mK) | Thermal conductivity | 0. |
| `CONDUCTIVITY_RAMP` | Character | Temperature-dependent conductivity | |
| `DENSITY` | Real (kg/m3) | Bulk density | 0. |
| `E(:)` | Real Array (J/mol) | Activation energy | |
| `EMISSIVITY` | Real | Surface emissivity | 0.9 |
| `GAS_DIFFUSION_DEPTH(:)` | Real Array (m) | Gas diffusion depth | 0.001 |
| `HEAT_OF_COMBUSTION(:,:)` | Real Array (kJ/kg) | Heat of combustion | |
| `HEAT_OF_REACTION(:)` | Real Array (kJ/kg) | Endothermic reaction heat | 0. |
| `HEATING_RATE(:)` | Real Array (C/min) | Heating rate for kinetics | 5. |
| `ID` | Character | Unique material name (required) | |
| `MW` | Real (g/mol) | Molecular weight for liquid | |
| `N_REACTIONS` | Integer | Number of decomposition reactions | 0 |
| `N_S(:)` | Real Array | Reaction order | 1. |
| `N_T(:)` | Real Array | Temperature exponent | 0. |
| `NU_MATL(:,:)` | Real Array (kg/kg) | Solid residue yields | 0. |
| `NU_SPEC(:,:)` | Real Array (kg/kg) | Gas species yields | 0. |
| `PYROLYSIS_RANGE(:)` | Real Array (C) | Temperature range | 80. |
| `REFERENCE_RATE(:)` | Real Array (1/s) | Reference reaction rate | |
| `REFERENCE_TEMPERATURE(:)` | Real Array (C) | Peak reaction temperature | |
| `SPECIFIC_HEAT` | Real (kJ/kgK) | Specific heat | 0. |
| `SPECIFIC_HEAT_RAMP` | Character | Temperature-dependent cp | |

## MESH (Mesh Parameters)

| Keyword | Type | Description | Default |
|---------|------|-------------|---------|
| `CHECK_MESH_ALIGNMENT` | Logical | Verify mesh alignment | F |
| `COLOR` | Character | Mesh color in Smokeview | `'BLACK'` |
| `CYLINDRICAL` | Logical | Cylindrical coordinates | F |
| `ID` | Character | Mesh identifier | |
| `IJK` | Integer Triplet | Cell count (I,J,K) | 10,10,10 |
| `MPI_PROCESS` | Integer | MPI rank assignment | |
| `MULT_ID` | Character | Multiplier for mesh arrays | |
| `TRNX_ID` | Character | X-direction mesh stretching | |
| `TRNY_ID` | Character | Y-direction mesh stretching | |
| `TRNZ_ID` | Character | Z-direction mesh stretching | |
| `XB(6)` | Real Sextuplet (m) | Domain bounds (x1,x2,y1,y2,z1,z2) | 0,1,0,1,0,1 |

## MISC (Miscellaneous Parameters)

| Keyword | Type | Description | Default |
|---------|------|-------------|---------|
| `CFL_MAX` | Real | Max CFL number | 1.0 |
| `CFL_MIN` | Real | Min CFL number | 0.8 |
| `C_SMAGORINSKY` | Real | Smagorinsky constant | 0.20 |
| `HUMIDITY` | Real (%) | Relative humidity | 40. |
| `LES_FILTER_TYPE` | Character | `'MEAN'` or `'MEDIAN'` | `'MEAN'` |
| `MAXIMUM_VISIBILITY` | Real (m) | Max visibility distance | 30 |
| `NOISE` | Logical | Add velocity noise | T |
| `OVERWRITE` | Logical | Overwrite existing output | T |
| `P_INF` | Real (Pa) | Ambient pressure | 101325 |
| `RESTART` | Logical | Restart from checkpoint | F |
| `RESTART_CHID` | Character | CHID of restart file | CHID |
| `SIMULATION_MODE` | Character | `'VLES'`, `'SVLES'`, `'LES'`, `'DNS'` | `'VLES'` |
| `TMPA` | Real (C) | Ambient temperature | 20. |

## MOVE (Coordinate Transformations)

| Keyword | Type | Description | Default |
|---------|------|-------------|---------|
| `AXIS(3)` | Real Triplet | Rotation axis | |
| `DX`, `DY`, `DZ` | Real (m) | Translation | 0. |
| `ID` | Character | Identifier | |
| `ROTATION_ANGLE` | Real (deg) | Rotation angle | 0. |
| `SCALE` | Real | Scaling factor | 1. |
| `T34(3,4)` | Real Array | 3x4 transformation matrix | |

## MULT (Multiplier Function Parameters)

| Keyword | Type | Description | Default |
|---------|------|-------------|---------|
| `DX`, `DY`, `DZ` | Real (m) | Translation increments | 0. |
| `DXB(6)` | Real (m) | XB increments | 0. |
| `ID` | Character | Identifier | |
| `I_LOWER`, `I_UPPER` | Integer | X repeat range | 0 |
| `J_LOWER`, `J_UPPER` | Integer | Y repeat range | 0 |
| `K_LOWER`, `K_UPPER` | Integer | Z repeat range | 0 |
| `N_LOWER`, `N_UPPER` | Integer | 1D repeat range | 0 |
| `SHAPE` | Character | `'BOX'`, `'SPHERE'`, `'CYLINDER'`, `'CONE'` | |

## OBST (Obstruction Parameters)

| Keyword | Type | Description | Default |
|---------|------|-------------|---------|
| `ALLOW_VENT` | Logical | Allow vents on surface | T |
| `BNDF_OBST` | Logical | Include in boundary output | T |
| `BULK_DENSITY` | Real (kg/m3) | For burn-away calculation | |
| `COLOR` | Character | Color name | |
| `CTRL_ID` | Character | Control function | |
| `DEVC_ID` | Character | Device control | |
| `ID` | Character | Identifier | |
| `MATL_ID` | Character | Material for burn-away | |
| `MULT_ID` | Character | Multiplier | |
| `NOTERRAIN` | Logical | Exclude from terrain | F |
| `OUTLINE` | Logical | Draw as outline only | F |
| `OVERLAY` | Logical | Overlay on other obstructions | T |
| `PERMIT_HOLE` | Logical | Allow holes | T |
| `REMOVABLE` | Logical | Can be removed by HOLE | T |
| `RGB(3)` | Integer Triplet | RGB color | |
| `SHAPE` | Character | Shape for MULT | |
| `SURF_ID` | Character | Surface for all 6 faces | |
| `SURF_ID3(3)` | Char. Triplet | Top, sides, bottom surfaces | |
| `SURF_ID6(6)` | Char. Sextuplet | Individual face surfaces | |
| `SURF_IDS(3)` | Char. Triplet | Top, sides, bottom surfaces | |
| `TEXTURE_ORIGIN` | Real Triplet (m) | Texture map origin | |
| `TRANSPARENCY` | Real | 0=opaque, 1=invisible | 1.0 |
| `XB(6)` | Real Sextuplet (m) | Bounding box (required) | |

## PART (Lagrangian Particles/Droplets)

| Keyword | Type | Description | Default |
|---------|------|-------------|---------|
| `AGE` | Real (s) | Maximum particle age | |
| `BREAKUP` | Logical | Enable secondary breakup | F |
| `COLOR` | Character | Particle color | |
| `CNF_RAMP_ID` | Character | Size distribution ramp | |
| `CTRL_ID` | Character | Control function | |
| `DENSE_VOLUME_FRACTION` | Real | Dense cloud threshold | |
| `DEVC_ID` | Character | Device control | |
| `DIAMETER` | Real (um) | Median diameter | |
| `DRAG_COEFFICIENT` | Real Array | Custom drag coefficients | |
| `DRAG_LAW` | Character | `'SPHERE'`, `'CYLINDER'`, `'DISK'`, `'SCREEN'`, `'POROUS MEDIA'` | `'SPHERE'` |
| `FREE_AREA_FRACTION` | Real | For screens/porous media | |
| `GAMMA_D` | Real | Size distribution parameter | 2.4 |
| `ID` | Character | Unique identifier (required) | |
| `MASSLESS` | Logical | Massless tracer | F |
| `MONODISPERSE` | Logical | Single-size droplets | F |
| `N_STRATA` | Integer | Number of size bins | |
| `PERMEABILITY(3)` | Real (m2) | Porous media permeability | |
| `QUANTITIES` | Char. Array | Particle output quantities | |
| `SAMPLING_FACTOR` | Integer | Output sampling | |
| `SPEC_ID` | Character | Liquid species | |
| `STATIC` | Logical | Non-moving particles | F |
| `SURF_ID` | Character | Particle surface | |

## PRES (Pressure Solver Parameters)

| Keyword | Type | Description | Default |
|---------|------|-------------|---------|
| `MAX_PRESSURE_ITERATIONS` | Integer | Max iterations | 10 |
| `PRESSURE_TOLERANCE` | Real | Convergence tolerance | |
| `SOLVER` | Character | `'FFT'`, `'GLMAT'`, `'UGLMAT'`, `'USCARC'` | `'FFT'` |
| `VELOCITY_TOLERANCE` | Real (m/s) | Velocity error tolerance | |

## PROF (Wall Profile Parameters)

| Keyword | Type | Description | Default |
|---------|------|-------------|---------|
| `ID` | Character | Identifier | |
| `IOR` | Integer | Orientation | |
| `QUANTITY` | Character | Profile quantity | |
| `XYZ(3)` | Real (m) | Location | |

## PROP (Device Properties)

| Keyword | Type | Description | Default |
|---------|------|-------------|---------|
| `ACTIVATION_OBSCURATION` | Real (%/m) | Smoke detector threshold | 3.24 |
| `ACTIVATION_TEMPERATURE` | Real (C) | Heat/sprinkler activation temp | 74. |
| `ALPHA_C` | Real (m/s1.5) | Cleary C-factor | |
| `ALPHA_E` | Real (m/s0.5) | Cleary E-factor | |
| `FLOW_RATE` | Real (L/min) | Sprinkler flow | |
| `ID` | Character | Identifier (required) | |
| `K_FACTOR` | Real (L/min/bar0.5) | Sprinkler K-factor | |
| `LENGTH` | Real (m) | Beam detector path | 1. |
| `OFFSET` | Real (m) | Sprinkler offset | 0.1 |
| `OPERATING_PRESSURE` | Real (bar) | Sprinkler pressure | |
| `PARTICLE_VELOCITY` | Real (m/s) | Drop initial velocity | |
| `PART_ID` | Character | Spray particle class | |
| `QUANTITY` | Character | Measurement quantity | |
| `RTI` | Real (m*s)0.5 | Response Time Index | |
| `SMOKEVIEW_ID` | Character | Visualization object | |
| `SPRAY_ANGLE(2)` | Real (deg) | Inner/outer spray angles | |

## RADF (Radiation Output File Parameters)

| Keyword | Type | Description | Default |
|---------|------|-------------|---------|
| `I_STEP`, `J_STEP`, `K_STEP` | Integer | Output stride | 1 |
| `XB(6)` | Real (m) | Output region | |

## RADI (Radiation Parameters)

| Keyword | Type | Description | Default |
|---------|------|-------------|---------|
| `ANGLE_INCREMENT` | Integer | Angle update frequency | 1 |
| `BAND_LIMITS` | Real Array (um) | Spectral band edges | |
| `KAPPA0` | Real (1/m) | Background absorption | |
| `NUMBER_RADIATION_ANGLES` | Integer | Angular resolution | 100 |
| `PATH_LENGTH` | Real (m) | Mean beam length | |
| `RADIATION` | Logical | Enable radiation solver | T |
| `RADIATION_ITERATIONS` | Integer | Iterations per time step | 1 |
| `TIME_STEP_INCREMENT` | Integer | Radiation update stride | 3 |
| `WIDE_BAND_MODEL` | Logical | Use wide band model | F |

## RAMP (Ramp Function Parameters)

| Keyword | Type | Description | Default |
|---------|------|-------------|---------|
| `CTRL_ID` | Character | Control function | |
| `DEVC_ID` | Character | Device link | |
| `F` | Real | Dependent variable value | |
| `ID` | Character | Identifier (required) | |
| `NUMBER_INTERPOLATION_POINTS` | Integer | Interpolation points | 5000 |
| `T` | Real | Independent variable value | |
| `X` | Real | Spatial position | |

## REAC (Reaction Parameters)

| Keyword | Type | Description | Default |
|---------|------|-------------|---------|
| `A` | Real (1/s) | Pre-exponential factor | |
| `AUTO_IGNITION_TEMPERATURE` | Real (C) | AIT | -273.15 |
| `C` | Real | Carbon atoms in fuel | |
| `CO_YIELD` | Real (kg/kg) | CO yield | 0. |
| `CRITICAL_FLAME_TEMPERATURE` | Real (C) | Extinction temperature | varies by fuel |
| `E` | Real (kJ/kmol) | Activation energy | |
| `EPUMO2` | Real (kJ/kg) | Energy per unit mass O2 | 13100. |
| `EQUATION` | Character | Reaction equation string | |
| `FORMULA` | Character | Chemical formula | |
| `FUEL` | Character | Fuel species name (required if simple chemistry) | |
| `FYI` | Character | Comment | |
| `H` | Real | Hydrogen atoms in fuel | |
| `HEAT_OF_COMBUSTION` | Real (kJ/kg) | Heat of combustion | |
| `ID` | Character | Reaction identifier | |
| `N` | Real | Nitrogen atoms in fuel | 0. |
| `O` | Real | Oxygen atoms in fuel | 0. |
| `SOOT_H_FRACTION` | Real | H fraction in soot | 0. |
| `SOOT_YIELD` | Real (kg/kg) | Soot yield | 0. |
| `SPEC_ID_NU` | Char. Array | Species in reaction | |
| `NU` | Real Array | Stoichiometric coefficients | |

## SLCF (Slice File Parameters)

| Keyword | Type | Description | Default |
|---------|------|-------------|---------|
| `CELL_CENTERED` | Logical | Cell-centered data | F |
| `DB` | Character | Face: `'XMIN'`, `'XMAX'`, etc. | |
| `FACE_CENTERED` | Logical | Face-centered data | F |
| `ID` | Character | Identifier | |
| `MAXIMUM_VALUE` | Real | Colorbar max | |
| `MINIMUM_VALUE` | Real | Colorbar min | |
| `PART_ID` | Character | Particle class | |
| `PBX` | Real (m) | X-plane position | |
| `PBY` | Real (m) | Y-plane position | |
| `PBZ` | Real (m) | Z-plane position | |
| `QUANTITY` | Character | Output quantity (required) | |
| `QUANTITY2` | Character | Second quantity (for pairs) | |
| `SPEC_ID` | Character | Species | |
| `VECTOR` | Logical | Include velocity vectors | F |
| `XB(6)` | Real (m) | Sub-region bounds | |

## SPEC (Species Parameters)

| Keyword | Type | Description | Default |
|---------|------|-------------|---------|
| `AEROSOL` | Logical | Aerosol species | F |
| `ALIAS` | Character | Display name | |
| `BACKGROUND` | Logical | Background species | F |
| `CONDUCTIVITY` | Real (W/mK) | Thermal conductivity | |
| `COPY_LUMPED` | Logical | Copy as lumped | F |
| `DENSITY_LIQUID` | Real (kg/m3) | Liquid density | |
| `DIFFUSIVITY` | Real (m2/s) | Mass diffusivity | |
| `ENTHALPY_OF_FORMATION` | Real (kJ/mol) | Formation enthalpy | |
| `FORMULA` | Character | Chemical formula | |
| `FYI` | Character | Comment | |
| `H_V` | Real (kJ/kg) | Heat of vaporization | |
| `ID` | Character | Species name (required) | |
| `LUMPED_COMPONENT_ONLY` | Logical | Only use in mixtures | F |
| `MASS_EXTINCTION_COEFFICIENT` | Real (m2/kg) | Visibility coefficient | 8700. |
| `MASS_FRACTION(:)` | Real Array | Lumped composition | |
| `MW` | Real (g/mol) | Molecular weight | |
| `PR_GAS` | Real | Prandtl number | |
| `SPECIFIC_HEAT` | Real (kJ/kgK) | Specific heat | |
| `SPEC_ID(:)` | Char. Array | Sub-species for lumped | |
| `VISCOSITY` | Real (kg/ms) | Dynamic viscosity | |
| `VOLUME_FRACTION(:)` | Real Array (mol/mol) | Lumped composition | |

## SURF (Surface Properties)

| Keyword | Type | Description | Default |
|---------|------|-------------|---------|
| `ADIABATIC` | Logical | Adiabatic surface | F |
| `AUTO_IGNITION_TEMPERATURE` | Real (C) | Surface AIT | |
| `BACKING` | Character | `'VOID'`, `'INSULATED'`, `'EXPOSED'` | `'VOID'` |
| `BURN_AWAY` | Logical | Material burns away | F |
| `CELL_SIZE_FACTOR` | Real | Solid phase grid factor | 1. |
| `COLOR` | Character | Surface color | |
| `CONVECTIVE_HEAT_FLUX` | Real (kW/m2) | Specified convective flux | |
| `DEFAULT` | Logical | Default surface | F |
| `EMISSIVITY` | Real | Surface emissivity | depends |
| `EXTERNAL_FLUX` | Real (kW/m2) | External radiant flux | 0. |
| `FREE_SLIP` | Logical | No friction | F |
| `GEOMETRY` | Character | `'CARTESIAN'`, `'CYLINDRICAL'`, `'SPHERICAL'` | `'CARTESIAN'` |
| `HEAT_TRANSFER_COEFFICIENT` | Real (W/m2K) | Forced h value | |
| `HRRPUA` | Real (kW/m2) | Heat release rate per unit area | 0. |
| `ID` | Character | Unique surface name (required) | |
| `IGNITION_TEMPERATURE` | Real (C) | Ignition temperature | 5000. |
| `INNER_RADIUS` | Real (m) | For cylindrical surfaces | 0. |
| `LAYER_DIVIDE` | Real | Grid distribution factor | |
| `LEAK_PATH` | Integer(2) | Leak from zone A to zone B | |
| `MATL_ID` | Char. Array | Material layers (bottom to top) | |
| `MATL_MASS_FRACTION` | Real Array | Material mass fractions per layer | |
| `MLRPUA` | Real (kg/m2s) | Mass loss rate per unit area | 0. |
| `NET_HEAT_FLUX` | Real (kW/m2) | Specified net heat flux | |
| `NO_SLIP` | Logical | No-slip boundary | F (default is slip) |
| `RAMP_EF` | Character | External flux ramp | |
| `RAMP_MF(:)` | Char. Array | Mass flux ramp | |
| `RAMP_Q` | Character | HRR ramp | |
| `RAMP_T` | Character | Temperature ramp | |
| `RAMP_V` | Character | Velocity ramp | |
| `RGB(3)` | Integer Triplet | RGB color | |
| `SPEC_ID` | Character | Species for mass flux | |
| `SPREAD_RATE` | Real (m/s) | Flame spread rate | 0.05 |
| `STRETCH_FACTOR` | Real | Solid grid stretching | 2. |
| `TAU_Q` | Real (s) | HRR ramp time constant | 1. |
| `TEXTURE_MAP` | Character | Texture file | |
| `THICKNESS` | Real Array (m) | Layer thicknesses | |
| `TMP_FRONT` | Real (C) | Fixed front temperature | 20. |
| `TMP_INNER` | Real Array (C) | Initial solid temperatures | TMPA |
| `TRANSPARENCY` | Real | 0-1 transparency | 1.0 |
| `VEL` | Real (m/s) | Normal velocity (negative=into domain) | |
| `VEL_T` | Real(2) (m/s) | Tangential velocity | |
| `VOLUME_FLOW` | Real (m3/s) | Volume flow through vent | |

## TABL (Table Parameters)

| Keyword | Type | Description | Default |
|---------|------|-------------|---------|
| `ID` | Character | Table identifier | |
| `TABLE_DATA` | Real Array | Sprinkler spray data rows | |

## TIME (Time Parameters)

| Keyword | Type | Description | Default |
|---------|------|-------------|---------|
| `DT` | Real (s) | Initial time step | auto |
| `LOCK_TIME_STEP` | Logical | Fix time step | F |
| `RESTRICT_TIME_STEP` | Logical | Don't increase DT above initial | T |
| `T_BEGIN` | Real (s) | Start time | 0. |
| `T_END` | Real (s) | End time (required) | 1. |
| `TIME_SHRINK_FACTOR` | Real | Speed up solid heating | 1. |

## TRNX, TRNY, TRNZ (Mesh Transformations)

| Keyword | Type | Description | Default |
|---------|------|-------------|---------|
| `CC` | Real | Computational coordinate | |
| `ID` | Character | Transform identifier | |
| `IDERIV` | Integer | 0=function, 1=derivative | 0 |
| `MESH_NUMBER` | Integer | Mesh to apply to (deprecated) | |
| `PC` | Real | Physical coordinate | |

## VENT (Vent Parameters)

| Keyword | Type | Description | Default |
|---------|------|-------------|---------|
| `COLOR` | Character | Vent color | |
| `CTRL_ID` | Character | Control function | |
| `DEVC_ID` | Character | Device control | |
| `DYNAMIC_PRESSURE` | Real (Pa) | Imposed pressure | 0. |
| `ID` | Character | Identifier | |
| `IOR` | Integer | Orientation | |
| `L_EDDY` | Real (m) | Turbulence length scale | |
| `L_EDDY_IJ(3,3)` | Real Array (m) | Anisotropic turbulence | |
| `MB` | Character | `'XMIN'`, `'XMAX'`, `'YMIN'`, `'YMAX'`, `'ZMIN'`, `'ZMAX'` | |
| `MULT_ID` | Character | Multiplier | |
| `N_EDDY` | Integer | Number of turbulent eddies | 0 |
| `OUTLINE` | Logical | Draw as outline | F |
| `PBX/PBY/PBZ` | Real (m) | Plane position | |
| `PRESSURE_RAMP` | Character | Dynamic pressure ramp | |
| `REYNOLDS_STRESS` | Real(6) | Turbulence Reynolds stresses | |
| `RGB(3)` | Integer Triplet | RGB color | |
| `SPREAD_RATE` | Real (m/s) | Flame spread rate | 0. |
| `SURF_ID` | Character | Surface type (required) | |
| `TRANSPARENCY` | Real | 0-1 transparency | 1.0 |
| `TMP_EXTERIOR` | Real (C) | Exterior temperature | TMPA |
| `UVW(3)` | Real (m/s) | Fixed velocity vector | |
| `VEL_RMS` | Real (m/s) | RMS velocity (isotropic turb.) | |
| `WIND` | Logical | Apply wind profile | F |
| `XB(6)` | Real Sextuplet (m) | Vent bounds | |
| `XYZ(3)` | Real (m) | Vent center point | |

## WIND (Wind and Atmospheric Parameters)

| Keyword | Type | Description | Default |
|---------|------|-------------|---------|
| `CORIOLIS_VECTOR(3)` | Real (1/s) | Coriolis force | |
| `DIRECTION` | Real (deg) | Wind direction (met. convention) | |
| `DT_MEAN_FORCING` | Real (s) | Mean forcing interval | |
| `GEOSTROPHIC_WIND(3)` | Real (m/s) | Geostrophic wind | |
| `GROUND_LEVEL` | Real (m) | Ground elevation | |
| `L` | Real (m) | Monin-Obukhov length | |
| `LAPSE_RATE` | Real (K/m) | Temperature lapse rate | |
| `MEAN_FORCING` | Logical Array | Force mean profiles | F |
| `RAMP_DIRECTION` | Character | Direction ramp | |
| `RAMP_SPEED` | Character | Speed ramp | |
| `RAMP_TMP_Z` | Character | Temperature profile ramp | |
| `RAMP_U0_Z`, `RAMP_V0_Z`, `RAMP_W0_Z` | Character | Wind profile ramps | |
| `SPEED` | Real (m/s) | Wind speed | |
| `STRATIFICATION` | Logical | Enable stratification | F |
| `THETA_STAR` | Real (K) | Surface temperature scale | |
| `U_STAR` | Real (m/s) | Friction velocity | |
| `Z_0` | Real (m) | Surface roughness length | |
| `Z_REF` | Real (m) | Reference height | |

## ZONE (Pressure Zone Parameters)

| Keyword | Type | Description | Default |
|---------|------|-------------|---------|
| `ID` | Character | Zone identifier | |
| `LEAK_AREA` | Real Array (m2) | Leak areas to other zones | |
| `LEAK_PRESSURE_EXPONENT` | Real | Pressure exponent | 0.5 |
| `LEAK_REFERENCE_PRESSURE` | Real (Pa) | Reference pressure | 4. |
| `PERIODIC` | Logical | Periodic boundaries | F |
| `XB(6)` | Real (m) | Zone bounds | |
