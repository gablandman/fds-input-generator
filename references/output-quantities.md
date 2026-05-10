# FDS Output Quantities Reference

## Output File Types

| Code | Meaning | Set By |
|------|---------|--------|
| D | Device (`&DEVC`) → CSV | `DT_DEVC` |
| S | Slice file (`&SLCF`) → binary | `DT_SLCF` |
| B | Boundary file (`&BNDF`) → binary | `DT_BNDF` |
| I | Isosurface (`&ISOF`) → binary | `DT_ISOF` |
| P | Plot3D (`&DUMP`) → binary | `DT_PL3D` |
| PA | Particle (`&PART`) → binary | `DT_PART` |

## Gas Phase Quantities (for DEVC, SLCF, ISOF)

| QUANTITY | Units | Description |
|----------|-------|-------------|
| `TEMPERATURE` | C | Gas temperature |
| `DENSITY` | kg/m3 | Gas density |
| `PRESSURE` | Pa | Perturbation pressure |
| `H` | Pa | Stagnation pressure |
| `VELOCITY` | m/s | Velocity magnitude |
| `U-VELOCITY` | m/s | X-component velocity |
| `V-VELOCITY` | m/s | Y-component velocity |
| `W-VELOCITY` | m/s | Z-component velocity |
| `MASS FRACTION` | kg/kg | Species mass fraction (needs SPEC_ID) |
| `VOLUME FRACTION` | mol/mol | Species volume fraction (needs SPEC_ID) |
| `HRRPUV` | kW/m3 | Heat release rate per unit volume |
| `MIXTURE FRACTION` | - | Mixture fraction |
| `VISIBILITY` | m | Visibility distance |
| `EXTINCTION COEFFICIENT` | 1/m | Light extinction |
| `OPTICAL DENSITY` | 1/m | Optical density |
| `SOOT DENSITY` | kg/m3 | Soot mass concentration |
| `SOOT VOLUME FRACTION` | - | Soot volume fraction |
| `TURBULENCE RESOLUTION` | - | Measure of turbulence resolution |
| `DIVERGENCE` | 1/s | Velocity divergence |
| `KINETIC ENERGY` | m2/s2 | Kinetic energy |
| `VISCOSITY` | kg/(ms) | Dynamic viscosity |
| `TURBULENT VISCOSITY` | Pa*s | Turbulent/subgrid viscosity |
| `RELATIVE HUMIDITY` | % | Relative humidity |
| `SPECIFIC ENTHALPY` | kJ/kg | Enthalpy |

## Solid Phase / Boundary Quantities (for BNDF, DEVC with IOR)

| QUANTITY | Units | Description |
|----------|-------|-------------|
| `WALL TEMPERATURE` | C | Surface temperature |
| `BACK WALL TEMPERATURE` | C | Back-side temperature |
| `INSIDE WALL TEMPERATURE` | C | Internal temperature (needs DEPTH) |
| `GAUGE HEAT FLUX` | kW/m2 | Total gauge heat flux |
| `RADIATIVE HEAT FLUX` | kW/m2 | Radiative component |
| `CONVECTIVE HEAT FLUX` | kW/m2 | Convective component |
| `NET HEAT FLUX` | kW/m2 | Net heat flux into surface |
| `INCIDENT HEAT FLUX` | kW/m2 | Incident radiative flux |
| `BURNING RATE` | kg/(m2s) | Mass loss rate |
| `WALL THICKNESS` | m | Remaining thickness (burn-away) |
| `SURFACE DENSITY` | kg/m2 | Surface mass per area |
| `ADIABATIC SURFACE TEMPERATURE` | C | AST (for structural analysis) |

## Device/Control/Misc Quantities (for DEVC)

| QUANTITY | Units | Description |
|----------|-------|-------------|
| `HRR` | kW | Heat release rate (needs XB + `SPATIAL_STATISTIC='VOLUME INTEGRAL'`) |
| `LAYER HEIGHT` | m | Smoke layer height (needs XB) |
| `UPPER TEMPERATURE` | C | Upper layer temperature (needs XB) |
| `LOWER TEMPERATURE` | C | Lower layer temperature (needs XB) |
| `MASS FLOW` | kg/s | Mass flow through plane (needs XB) |
| `MASS FLOW +` | kg/s | Positive direction mass flow |
| `MASS FLOW -` | kg/s | Negative direction mass flow |
| `VOLUME FLOW` | m3/s | Volume flow through plane |
| `VOLUME FLOW +` | m3/s | Positive volume flow |
| `VOLUME FLOW -` | m3/s | Negative volume flow |
| `ENTHALPY FLOW` | kW | Enthalpy flow through plane |
| `FLAME HEIGHT` | m | Flame height |
| `FLAME TILT` | deg | Flame tilt angle |
| `SPRINKLER LINK TEMPERATURE` | C | Sprinkler sensing element temp |
| `LINK TEMPERATURE` | C | Heat detector link temp |
| `CHAMBER OBSCURATION` | %/m | Smoke detector obscuration |
| `ASPIRATION` | %/m | Aspiration detector |
| `CONTROL` | - | Control function state (T/F) |
| `CONTROL VALUE` | - | Analog control value |
| `THERMOCOUPLE` | C | TC temperature (with radiation correction) |
| `TIME` | s | Simulation time |
| `CPU TIME` | s | Elapsed CPU time |
| `PRESSURE COEFFICIENT` | - | Wind pressure coefficient |
| `WIND SPEED` | m/s | Local wind speed |
| `WIND DIRECTION` | deg | Local wind direction |

## Spatial Statistics for DEVC

Used with `SPATIAL_STATISTIC=` to integrate/aggregate over a volume or surface:

| Statistic | Description |
|-----------|-------------|
| `MEAN` | Average over volume/area |
| `VOLUME MEAN` | Volume-weighted average |
| `AREA MEAN` | Area-weighted average |
| `VOLUME INTEGRAL` | Integral over volume |
| `SURFACE INTEGRAL` | Integral over surface |
| `MAX` | Maximum value |
| `MIN` | Minimum value |
| `MAXLOC X/Y/Z` | Location of maximum |
| `MINLOC X/Y/Z` | Location of minimum |
| `MASS MEAN` | Mass-weighted average |
| `RMS` | Root mean square |

## Temporal Statistics for DEVC

Used with `TEMPORAL_STATISTIC=`:

| Statistic | Description |
|-----------|-------------|
| `TIME AVERAGE` | Running time average |
| `TIME INTEGRAL` | Time integral |
| `MAX` | Running maximum |
| `MIN` | Running minimum |
| `COV` | Coefficient of variation |

## Output Configuration Examples

### Slice files (2D planes)
```
&SLCF PBX=3.0, QUANTITY='TEMPERATURE' /              Y-Z plane at x=3
&SLCF PBY=2.0, QUANTITY='VELOCITY', VECTOR=T /       X-Z plane with vectors
&SLCF PBZ=1.8, QUANTITY='VISIBILITY' /                X-Y plane at z=1.8
&SLCF PBX=3.0, QUANTITY='VOLUME FRACTION', SPEC_ID='CARBON DIOXIDE' /
```

### Boundary files (surface data)
```
&BNDF QUANTITY='WALL TEMPERATURE' /
&BNDF QUANTITY='GAUGE HEAT FLUX' /
&BNDF QUANTITY='BURNING RATE' /
```

### Point devices
```
&DEVC XYZ=3.0,3.0,2.5, QUANTITY='TEMPERATURE', ID='TC1' /
&DEVC XYZ=3.0,3.0,2.5, QUANTITY='THERMOCOUPLE', ID='TC1_bead' /
(THERMOCOUPLE includes radiation correction for bare-bead TC)
```

### Volume-integrated HRR
```
&DEVC XB=0,10,0,10,0,5, QUANTITY='HRR',
      SPATIAL_STATISTIC='VOLUME INTEGRAL', ID='Total_HRR' /
```

### Mass flow through a doorway
```
&DEVC XB=1.0,2.0,5.0,5.0,0.0,2.1, QUANTITY='MASS FLOW +', ID='Door_out' /
&DEVC XB=1.0,2.0,5.0,5.0,0.0,2.1, QUANTITY='MASS FLOW -', ID='Door_in' /
```

### Smoke layer height (two-zone model)
```
&DEVC XB=3,3,3,3,0,3, QUANTITY='LAYER HEIGHT', ID='Layer_H' /
&DEVC XB=3,3,3,3,0,3, QUANTITY='UPPER TEMPERATURE', ID='Upper_T' /
```

### Controlling output frequency
```
&DUMP DT_DEVC=1.,      Device CSV every 1 second
      DT_HRR=1.,       HRR CSV every 1 second
      DT_SLCF=5.,      Slice files every 5 seconds
      DT_BNDF=10.,     Boundary files every 10 seconds
      NFRAMES=1000 /   Total animation frames
```
