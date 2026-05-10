# FDS Materials, Surfaces, and Combustion Reference

## Common Material Properties

### Construction Materials

| Material | Density (kg/m3) | Conductivity (W/mK) | Specific Heat (kJ/kgK) | Emissivity |
|----------|----------------|--------------------|-----------------------|-----------|
| Concrete | 2300 | 1.0-1.8 | 0.88 | 0.9 |
| Steel | 7850 | 45.0 | 0.46 | 0.9 |
| Gypsum board | 760 | 0.17 | 1.09 | 0.9 |
| Brick | 1800 | 0.7 | 0.84 | 0.9 |
| Glass | 2500 | 0.76 | 0.84 | 0.9 |
| Calcium silicate | 720 | 0.12 | 1.0 | 0.9 |
| Mineral wool | 100-200 | 0.04 | 0.84 | 0.9 |
| PIR insulation | 30-40 | 0.023 | 1.4 | 0.9 |
| Wood (generic) | 450 | 0.14 | 2.85 | 0.9 |
| Aluminum | 2700 | 237 | 0.90 | 0.1 |

### Example MATL definitions

```
Gypsum board
&MATL ID='GYPSUM',
      DENSITY=760.,
      CONDUCTIVITY=0.17,
      SPECIFIC_HEAT=1.09,
      EMISSIVITY=0.9 /

Structural steel
&MATL ID='STEEL',
      DENSITY=7850.,
      CONDUCTIVITY=45.,
      SPECIFIC_HEAT=0.46,
      EMISSIVITY=0.9 /

Concrete
&MATL ID='CONCRETE',
      DENSITY=2300.,
      CONDUCTIVITY=1.8,
      SPECIFIC_HEAT=0.88 /
```

## Surface Types

### Simple inert surfaces (no heat conduction into solid)
```
Default INERT: fixed at ambient temperature
&SURF ID='HOT WALL', TMP_FRONT=200., COLOR='RED' /       Fixed temperature
&SURF ID='ADIABATIC', ADIABATIC=T /                      No heat loss
```

### Thermally-thick surfaces (1-D heat conduction)
Triggered when MATL has CONDUCTIVITY, DENSITY, and SPECIFIC_HEAT set:
```
&SURF ID='CONCRETE_WALL',
      MATL_ID='CONCRETE',
      THICKNESS=0.2,
      BACKING='EXPOSED',    EXPOSED = back side sees gas, INSULATED = adiabatic back, VOID = fixed temp back
      COLOR='GRAY' /
```

### Multi-layer walls
```
&SURF ID='INSULATED_WALL',
      MATL_ID(1,1)='STEEL',
      MATL_ID(2,1)='MINERAL_WOOL',
      MATL_ID(3,1)='GYPSUM',
      THICKNESS(1:3)=0.003,0.1,0.013,
      BACKING='INSULATED' /
```

### Burner surfaces (specified HRR)
```
Constant HRR:
&SURF ID='BURNER', HRRPUA=500. /

With time ramp:
&SURF ID='FIRE', HRRPUA=1000., RAMP_Q='fire_ramp' /

t-squared growth (TAU_Q negative = t-squared; positive = tanh):
&SURF ID='T2_FIRE', HRRPUA=1000., TAU_Q=-300. /   Medium growth

Specified mass loss rate:
&SURF ID='POOL', MLRPUA=0.04 /
```

### Ventilation surfaces
```
Supply air:
&SURF ID='SUPPLY', VEL=-2.0, COLOR='BLUE' /    Negative = into domain

Exhaust:
&SURF ID='EXHAUST', VEL=3.0 /                  Positive = out of domain

Volume flow:
&SURF ID='FAN', VOLUME_FLOW=0.5 /               m3/s through the vent area
```

## Combustion Setup

### Simple chemistry (recommended for most cases)
FDS creates lumped species (air, fuel, products) automatically:

```
&REAC FUEL='PROPANE' /    Uses pre-defined fuel properties

Custom fuel:
&REAC FUEL='MY FUEL',
      C=6.0, H=10.0, O=1.0,
      SOOT_YIELD=0.05,
      CO_YIELD=0.01,
      HEAT_OF_COMBUSTION=30000. /
```

### Common soot and CO yields

| Material | Soot Yield (kg/kg) | CO Yield (kg/kg) |
|----------|-------------------|-----------------|
| Wood/cellulose | 0.015 | 0.004 |
| Propane | 0.024 | 0.005 |
| Heptane | 0.037 | 0.010 |
| Polyurethane (flexible) | 0.131 | 0.042 |
| Polystyrene | 0.164 | 0.060 |
| PVC | 0.172 | 0.063 |
| PMMA | 0.022 | 0.010 |
| Nylon | 0.075 | 0.038 |
| Polyethylene | 0.060 | 0.024 |

### Two-step chemistry
Adds CO as an intermediate product for more realistic CO predictions:

```
&COMB FIXED_MIX_TIME=0.1 /   Optional: control mixing time

&REAC FUEL='PROPANE',
      C=3., H=8.,
      CO_YIELD=0.02,
      SOOT_YIELD=0.024 /
(FDS automatically handles two-step when CO_YIELD > 0)
```

### Complex stoichiometry
For fuels with explicit atom counts:

```
&REAC FUEL='WOOD_FUEL',
      FORMULA='CH1.7O0.74N0.002',
      HEAT_OF_COMBUSTION=17000.,
      SOOT_YIELD=0.015,
      CO_YIELD=0.004 /
```

## Pyrolysis Models

### Simple prescribed burning rate
```
&SURF ID='BURNING_SURFACE',
      HRRPUA=300.,
      RAMP_Q='hrr_ramp' /
```

### Thermally-thick with ignition temperature
The surface ignites when reaching IGNITION_TEMPERATURE:
```
&MATL ID='PMMA',
      DENSITY=1190.,
      CONDUCTIVITY=0.19,
      SPECIFIC_HEAT=1.42,
      HEAT_OF_COMBUSTION=25200.,
      N_REACTIONS=1,
      REFERENCE_TEMPERATURE=350.,
      HEAT_OF_REACTION=870.,
      NU_SPEC=1.0,
      SPEC_ID='PMMA VAPOR' /

&SPEC ID='PMMA VAPOR', MW=100. /
&REAC FUEL='PMMA VAPOR', C=5., H=8., O=2. /

&SURF ID='PMMA_SLAB',
      MATL_ID='PMMA',
      THICKNESS=0.025,
      BACKING='INSULATED',
      COLOR='WHITE' /
```

### Multi-component pyrolysis
Material decomposes through multiple reactions:
```
&MATL ID='COMPOSITE',
      DENSITY=500.,
      CONDUCTIVITY=0.2,
      SPECIFIC_HEAT=1.5,
      N_REACTIONS=2,
      REFERENCE_TEMPERATURE(1)=300.,
      REFERENCE_TEMPERATURE(2)=450.,
      HEAT_OF_REACTION(1)=500.,
      HEAT_OF_REACTION(2)=800.,
      NU_SPEC(1,1)=0.7, NU_SPEC(2,1)=0.0,
      NU_SPEC(1,2)=0.0, NU_SPEC(2,2)=0.8,
      SPEC_ID(1,1)='GAS 1', SPEC_ID(2,2)='GAS 2',
      NU_MATL(1,1)=0.3,
      MATL_ID(1,1)='CHAR' /
```

### Burn-away
Obstructions can be consumed:
```
&SURF ID='BURNABLE', ..., BURN_AWAY=T /
&OBST XB=..., SURF_ID='BURNABLE', BULK_DENSITY=500. /
```

## RAMP Profiles

### Time-dependent ramps
```
Linear ramp up:
&RAMP ID='ramp1', T=0.,   F=0.0 /
&RAMP ID='ramp1', T=60.,  F=1.0 /

Plateau then decay:
&RAMP ID='ramp2', T=0.,   F=0.0 /
&RAMP ID='ramp2', T=60.,  F=1.0 /
&RAMP ID='ramp2', T=300., F=1.0 /
&RAMP ID='ramp2', T=360., F=0.0 /
```

### Temperature-dependent ramps
```
Temperature-dependent conductivity:
&MATL ID='MAT1', CONDUCTIVITY_RAMP='k_ramp', ... /
&RAMP ID='k_ramp', T=20.,   F=0.15 /
&RAMP ID='k_ramp', T=200.,  F=0.20 /
&RAMP ID='k_ramp', T=500.,  F=0.30 /
&RAMP ID='k_ramp', T=1000., F=0.50 /
```
