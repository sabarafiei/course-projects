# Heat Transfer Project - Steady State 2D Conduction

This project solves a two-dimensional steady-state heat conduction problem
on a 3×3 finite-difference grid with mixed boundary conditions.  
The objective is to compute the temperatures at nodes 1 to 9 using Python.


## Problem Description

We consider a square domain divided into 9 nodes arranged as:

    1   2   3
    4   5   6
    7   8   9

The following assumptions are applied:

1. Steady-state heat transfer  
2. Two-dimensional heat conduction  
3. Constant material properties  
4. Uniform grid spacing: Δx = Δy = 0.25 m  

##  Boundary Conditions

###  Fixed Temperature (Dirichlet)
- Right side: T = 100°C  
- Bottom side: T = 100°C  

###  Adiabatic Wall (Neumann)
- Left boundary: ∂T/∂x = 0  

### Convection Boundary (Robin)
- Top boundary:
  - Convection coefficient: h = 25 W/m²·K  
  - Ambient temperature: T∞ = 25°C  

### Material Property
- Thermal conductivity: k = 2.3 W/m·K  



## Numerical Method

The temperature field is computed using the **Finite Difference Method (FDM)**.  
Each node is represented by an algebraic equation derived from energy balance.
Boundary conditions are applied as follows:

- Dirichlet → fixed temperature added to the constant vector  
- Neumann (adiabatic) → ghost node with zero heat flux  
- Robin (convection) → convection term added to node coefficient  

This leads to a system of **9 linear equations** of the form:

    A · T = b

The system is solved using:

```python
numpy.linalg.solve()
