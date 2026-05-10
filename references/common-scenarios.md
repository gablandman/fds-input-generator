# FDS Common Scenario Templates

## 1. Simple Room Fire (Compartment Fire)

Standard compartment fire for smoke/temperature analysis.

```
&HEAD CHID='room_fire', TITLE='Compartment Fire - 1 MW' /

&MESH IJK=60,60,30, XB=0.0,6.0,0.0,6.0,0.0,3.0 /
&TIME T_END=600. /

&REAC FUEL='POLYURETHANE',
      C=1.0, H=1.7, O=0.3, N=0.08,
      SOOT_YIELD=0.131,
      CO_YIELD=0.042,
      HEAT_OF_COMBUSTION=25300. /

Fire source: 1 MW over 2m x 2m area = 250 kW/m2
&SURF ID='FIRE', HRRPUA=250., COLOR='RED',
      RAMP_Q='fire_growth' /
&RAMP ID='fire_growth', T=0.,   F=0.0 /
&RAMP ID='fire_growth', T=60.,  F=0.25 /
&RAMP ID='fire_growth', T=120., F=1.0 /
&RAMP ID='fire_growth', T=540., F=1.0 /
&RAMP ID='fire_growth', T=600., F=0.0 /

Room walls (concrete)
&MATL ID='CONCRETE', DENSITY=2300., CONDUCTIVITY=1.8, SPECIFIC_HEAT=0.88 /
&SURF ID='WALL', MATL_ID='CONCRETE', THICKNESS=0.2, COLOR='GRAY 80' /

Ceiling, floor, and walls using SURF_ID6
&OBST XB=0.0,6.0,0.0,6.0,2.8,3.0, SURF_ID='WALL' / Ceiling slab
Room boundaries defined by vents on mesh faces with WALL surface
or by explicit OBST walls

Fire on floor
&VENT XB=2.0,4.0,2.0,4.0,0.0,0.0, SURF_ID='FIRE' /

Door (2.0m high x 0.9m wide)
&VENT XB=2.5,3.4,0.0,0.0,0.0,2.0, SURF_ID='OPEN' /

Open boundaries
&VENT MB='XMIN', SURF_ID='OPEN' /
&VENT MB='XMAX', SURF_ID='OPEN' /
&VENT MB='YMIN', SURF_ID='OPEN' /
&VENT MB='YMAX', SURF_ID='OPEN' /
&VENT MB='ZMAX', SURF_ID='OPEN' /

Devices
&DEVC XYZ=3.0,3.0,2.7, QUANTITY='TEMPERATURE', ID='TC_ceiling' /
&DEVC XYZ=3.0,3.0,1.8, QUANTITY='VISIBILITY', ID='Vis_1.8m' /
&DEVC XYZ=3.0,3.0,0.0, QUANTITY='GAUGE HEAT FLUX', IOR=3, ID='HF_floor' /
&DEVC XB=0,6,0,6,0,3, QUANTITY='HRR', SPATIAL_STATISTIC='VOLUME INTEGRAL', ID='HRR_room' /

Slice outputs
&SLCF PBY=3.0, QUANTITY='TEMPERATURE' /
&SLCF PBY=3.0, QUANTITY='VELOCITY', VECTOR=T /
&SLCF PBZ=1.8, QUANTITY='VISIBILITY' /
&BNDF QUANTITY='WALL TEMPERATURE' /

&TAIL /
```

## 2. Sprinkler Activation Study

```
&HEAD CHID='sprinkler_test', TITLE='Sprinkler Activation Test' /

&MESH IJK=50,50,25, XB=0.0,10.0,0.0,10.0,0.0,5.0 /
&TIME T_END=300. /

&REAC FUEL='PROPANE' /

t-squared fire (medium growth, alpha=0.0117 kW/s2)
&SURF ID='BURNER', HRRPUA=1000., COLOR='ORANGE', TAU_Q=-200. /
TAU_Q negative means t-squared growth with t_g = |TAU_Q| seconds

&VENT XB=4.5,5.5,4.5,5.5,0.0,0.0, SURF_ID='BURNER' /

Ceiling
&OBST XB=0,10,0,10,4.8,5.0 /

Sprinkler device
&PROP ID='K5.6 Sprinkler',
      QUANTITY='SPRINKLER LINK TEMPERATURE',
      RTI=100.,
      ACTIVATION_TEMPERATURE=68.,
      K_FACTOR=80.6,
      OPERATING_PRESSURE=0.5,
      OFFSET=0.10,
      PART_ID='water drops' /

&PART ID='water drops', SPEC_ID='WATER VAPOR',
      DIAMETER=500., AGE=60.,
      QUANTITIES='PARTICLE DIAMETER','PARTICLE TEMPERATURE',
      SAMPLING_FACTOR=10 /

&DEVC XYZ=5.0,5.0,4.7, PROP_ID='K5.6 Sprinkler', ID='Spr_1',
      QUANTITY='SPRINKLER LINK TEMPERATURE' /
&DEVC XYZ=7.5,5.0,4.7, PROP_ID='K5.6 Sprinkler', ID='Spr_2',
      QUANTITY='SPRINKLER LINK TEMPERATURE' /

Smoke detector
&PROP ID='Smoke Det', QUANTITY='CHAMBER OBSCURATION',
      ACTIVATION_OBSCURATION=3.24, ALPHA_E=1.8, ALPHA_C=1.0 /
&DEVC XYZ=5.0,5.0,4.75, PROP_ID='Smoke Det', ID='SD_1' /

&VENT MB='XMIN', SURF_ID='OPEN' /
&VENT MB='XMAX', SURF_ID='OPEN' /
&VENT MB='YMIN', SURF_ID='OPEN' /
&VENT MB='YMAX', SURF_ID='OPEN' /
&VENT MB='ZMAX', SURF_ID='OPEN' /

&SLCF PBY=5.0, QUANTITY='TEMPERATURE' /
&SLCF PBZ=4.7, QUANTITY='TEMPERATURE' /
&BNDF QUANTITY='GAUGE HEAT FLUX' /
&DUMP DT_DEVC=1. /

&TAIL /
```

## 3. Smoke Management / Atrium

```
&HEAD CHID='atrium_smoke', TITLE='Atrium Smoke Management' /

Multiple meshes for large domain
&MESH IJK=50,50,50, XB=0,10,0,10,0,10, MPI_PROCESS=0 /
&MESH IJK=50,50,50, XB=10,20,0,10,0,10, MPI_PROCESS=1 /

&TIME T_END=900. /
&MISC TMPA=20. /

&REAC FUEL='PROPANE', SOOT_YIELD=0.015 /

5 MW design fire (t-squared, fast growth)
&SURF ID='FIRE', HRRPUA=2500., COLOR='RED', TAU_Q=-150. /
&VENT XB=9.0,11.0,4.0,6.0,0.0,0.0, SURF_ID='FIRE' /

Smoke exhaust at ceiling (mechanical extraction)
&SURF ID='EXHAUST', VEL=2.0, COLOR='BLUE' /
&VENT XB=8.0,12.0,3.0,7.0,10.0,10.0, SURF_ID='EXHAUST' /

Make-up air at low level
&SURF ID='MAKEUP', VEL=-1.0, COLOR='GREEN' /
&VENT XB=0.0,0.0,2.0,8.0,0.0,2.0, SURF_ID='MAKEUP' /

Monitor smoke layer height
&DEVC XB=10,10,5,5,0,10, QUANTITY='LAYER HEIGHT', ID='Layer_H' /
&DEVC XB=10,10,5,5,0,10, QUANTITY='UPPER TEMPERATURE', ID='Upper_T' /

Visibility at 2m height (occupant level)
&DEVC XYZ=10,5,2.0, QUANTITY='VISIBILITY', ID='Vis_2m' /

&SLCF PBY=5.0, QUANTITY='TEMPERATURE' /
&SLCF PBY=5.0, QUANTITY='VISIBILITY' /
&SLCF PBZ=2.0, QUANTITY='SOOT DENSITY' /

&TAIL /
```

## 4. Tunnel Fire

```
&HEAD CHID='tunnel_fire', TITLE='Road Tunnel Fire 30 MW' /

Tunnel: 200m long, 10m wide, 5m high - split into 4 meshes
&MESH IJK=50,20,10, XB=0,50,0,10,0,5, MPI_PROCESS=0 /
&MESH IJK=50,20,10, XB=50,100,0,10,0,5, MPI_PROCESS=1 /
&MESH IJK=50,20,10, XB=100,150,0,10,0,5, MPI_PROCESS=2 /
&MESH IJK=50,20,10, XB=150,200,0,10,0,5, MPI_PROCESS=3 /

&TIME T_END=600. /

&REAC FUEL='N-HEPTANE', SOOT_YIELD=0.037 /

30 MW fire (vehicle fire)
&SURF ID='VEHICLE_FIRE', HRRPUA=3000., COLOR='RED',
      RAMP_Q='growth' /
&RAMP ID='growth', T=0.,   F=0.0 /
&RAMP ID='growth', T=180., F=1.0 /
&RAMP ID='growth', T=600., F=1.0 /

&VENT XB=95,105,3,7,0,0, SURF_ID='VEHICLE_FIRE' /

Longitudinal ventilation (2 m/s)
&SURF ID='JET_FAN', VEL=-2.0 /
&VENT XB=0,0,0,10,0,5, SURF_ID='JET_FAN' /
&VENT XB=200,200,0,10,0,5, SURF_ID='OPEN' /

Tunnel walls
&SURF ID='TUNNEL_WALL', DEFAULT=T, ADIABATIC=T /

Temperature and visibility along tunnel
&DEVC XYZ=50,5,4.5,  QUANTITY='TEMPERATURE', ID='TC_50m' /
&DEVC XYZ=100,5,4.5, QUANTITY='TEMPERATURE', ID='TC_100m' /
&DEVC XYZ=150,5,4.5, QUANTITY='TEMPERATURE', ID='TC_150m' /
&DEVC XYZ=50,5,2.0,  QUANTITY='VISIBILITY', ID='Vis_50m' /
&DEVC XYZ=100,5,2.0, QUANTITY='VISIBILITY', ID='Vis_100m' /

&SLCF PBY=5.0, QUANTITY='TEMPERATURE' /
&SLCF PBZ=2.0, QUANTITY='VISIBILITY' /

&TAIL /
```

## 5. Facade / External Fire Spread

```
&HEAD CHID='facade_fire', TITLE='External Facade Fire' /

&MESH IJK=40,20,80, XB=-2,6,0,4,0,16 /
&TIME T_END=600. /

&REAC FUEL='PROPANE', SOOT_YIELD=0.02 /

Facade wall with combustible cladding
&MATL ID='STEEL', DENSITY=7850., CONDUCTIVITY=45., SPECIFIC_HEAT=0.46 /
&MATL ID='INSULATION', DENSITY=25., CONDUCTIVITY=0.04, SPECIFIC_HEAT=1.4 /
&SURF ID='FACADE',
      MATL_ID(1,1)='STEEL',
      MATL_ID(2,1)='INSULATION',
      MATL_ID(3,1)='STEEL',
      THICKNESS(1:3)=0.001,0.1,0.001,
      COLOR='SILVER' /

Facade wall
&OBST XB=0.0,0.0,0.0,4.0,0.0,16.0, SURF_ID='FACADE' /

Window fire source (post-flashover room fire emerging from window)
&SURF ID='WINDOW_FIRE', HRRPUA=500., COLOR='RED',
      RAMP_Q='window_ramp' /
&RAMP ID='window_ramp', T=0.,   F=0.0 /
&RAMP ID='window_ramp', T=60.,  F=1.0 /
&RAMP ID='window_ramp', T=540., F=1.0 /
&RAMP ID='window_ramp', T=600., F=0.0 /

&VENT XB=-0.5,0.0,1.0,3.0,2.0,3.5, SURF_ID='WINDOW_FIRE' /

Open boundaries
&VENT MB='XMIN', SURF_ID='OPEN' /
&VENT MB='XMAX', SURF_ID='OPEN' /
&VENT MB='YMIN', SURF_ID='OPEN' /
&VENT MB='YMAX', SURF_ID='OPEN' /
&VENT MB='ZMAX', SURF_ID='OPEN' /

Temperature on facade at various heights
&DEVC XYZ=0.0,2.0,4.0,  QUANTITY='WALL TEMPERATURE', IOR=1, ID='Tw_4m' /
&DEVC XYZ=0.0,2.0,8.0,  QUANTITY='WALL TEMPERATURE', IOR=1, ID='Tw_8m' /
&DEVC XYZ=0.0,2.0,12.0, QUANTITY='WALL TEMPERATURE', IOR=1, ID='Tw_12m' /

Heat flux on facade
&DEVC XYZ=0.0,2.0,4.0,  QUANTITY='GAUGE HEAT FLUX', IOR=1, ID='HF_4m' /
&DEVC XYZ=0.0,2.0,8.0,  QUANTITY='GAUGE HEAT FLUX', IOR=1, ID='HF_8m' /

&SLCF PBY=2.0, QUANTITY='TEMPERATURE' /
&BNDF QUANTITY='WALL TEMPERATURE' /
&BNDF QUANTITY='GAUGE HEAT FLUX' /

&TAIL /
```

## 6. t-squared Fire Growth Patterns

Common t-squared fire growth rates (HRR = alpha * t^2):

| Growth Rate | alpha (kW/s2) | t_g (s) | TAU_Q value |
|-------------|--------------|---------|-------------|
| Slow | 0.00293 | 600 | -600 |
| Medium | 0.01172 | 300 | -300 |
| Fast | 0.04689 | 150 | -150 |
| Ultra-fast | 0.1878 | 75 | -75 |

Use with `TAU_Q` on `&SURF`: a negative TAU_Q value means t-squared growth
where |TAU_Q| = t_g (the time to reach 1055 kW ≈ 1 MW).

```
&SURF ID='FIRE', HRRPUA=1000., TAU_Q=-150. /  Fast growth, 1 MW peak
```

## 7. Pre-defined Fuels (Common)

These can be used directly with `&REAC FUEL='...' /`:

| Fuel | Formula | Hc (kJ/kg) |
|------|---------|-----------|
| `METHANE` | CH4 | 50000 |
| `PROPANE` | C3H8 | 46450 |
| `N-HEPTANE` | C7H16 | 44600 |
| `ETHANOL` | C2H5OH | 26780 |
| `METHANOL` | CH3OH | 19940 |
| `ACETONE` | C3H6O | 28560 |
| `ETHYLENE` | C2H4 | 47160 |
| `TOLUENE` | C7H8 | 40520 |
| `POLYURETHANE` | CH1.7O0.3N0.08 | ~25000 |
