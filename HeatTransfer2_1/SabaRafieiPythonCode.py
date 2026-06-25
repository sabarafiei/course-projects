import numpy as np

#  Constants
k = 2.3          # W/m·K
h = 25           # W/m2·K
T_inf = 25       # °C
T_fixed = 100    # °C (right and bottom)
dx = dy = 0.25   # m
A = dy * 1       # surface area (unit depth = 1 m)
Aw = dx * 1
# Conduction coefficient
kc = k / dx


#  solvation for 9 nodes: T1 ... T9
# Node numbering:
#  1   2   3
#  4   5   6
#  7   8   9
# Right & bottom boundaries are fixed at T=100
# Left boundary is adiabatic → ghost = same as interior
# Top boundary has convection

A_mat = np.zeros((9, 9))
b = np.zeros(9)

# Helper function: Add equation for a node
def add_eq(i, coeffs, constant):
    A_mat[i-1, :] = coeffs
    b[i-1] = constant


# NODE 1 — corner with adiabatic (left) + convection (top)
# Adiabatic left → T0 = T1
# Convection top → q = h(T1 - T_inf)

aW = kc      # but adiabatic => W coefficient = 0, but contributes via ghost
aE = kc
aS = kc
aN = h       # convection

ap = aE + aS + aN  # aW=0 because Tghost = T1 eliminates it

coeffs = np.zeros(9)
coeffs[0] = ap        # T1
coeffs[1] = -aE       # T2
coeffs[3] = -aS       # T4

constant = h*T_inf

add_eq(1, coeffs, constant)

# NODE 2 — convection top only
aW = kc
aE = kc
aS = kc
aN = h

ap = aW + aE + aS + aN

coeffs = np.zeros(9)
coeffs[1] = ap
coeffs[0] = -aW
coeffs[2] = -aE
coeffs[4] = -aS

constant = h*T_inf
add_eq(2, coeffs, constant)

# NODE 3 — convection top, right boundary T=100

aW = kc
aS = kc
aN = h

ap = aW + aS + aN

coeffs = np.zeros(9)
coeffs[2] = ap
coeffs[1] = -aW
coeffs[5] = -aS

constant = h*T_inf + kc*T_fixed
add_eq(3, coeffs, constant)

# NODE 4 — adiabatic left

aE = kc
aN = kc
aS = kc

ap = aE + aN + aS

coeffs = np.zeros(9)
coeffs[3] = ap
coeffs[4] = -aE
coeffs[0] = -aN
coeffs[6] = -aS

constant = 0
add_eq(4, coeffs, constant)

# NODE 5 — interior node

aW = kc
aE = kc
aN = kc
aS = kc

ap = aW + aE + aN + aS

coeffs = np.zeros(9)
coeffs[4] = ap
coeffs[1] = -aN
coeffs[3] = -aW
coeffs[5] = -aE
coeffs[7] = -aS

add_eq(5, coeffs, 0)

# NODE 6 — right boundary

aW = kc
aN = kc
aS = kc

ap = aW + aN + aS

coeffs = np.zeros(9)
coeffs[5] = ap
coeffs[2] = -aN
coeffs[4] = -aW
coeffs[8] = -aS

constant = kc*T_fixed
add_eq(6, coeffs, constant)

# NODE 7 — adiabatic left + bottom T=100

aE = kc
aN = kc

ap = aE + aN

coeffs = np.zeros(9)
coeffs[6] = ap
coeffs[7] = -aE
coeffs[3] = -aN

constant = kc*T_fixed
add_eq(7, coeffs, constant)

# NODE 8 — bottom boundary T=100

aW = kc
aE = kc
aN = kc

ap = aW + aE + aN

coeffs = np.zeros(9)
coeffs[7] = ap
coeffs[4] = -aN
coeffs[6] = -aW
coeffs[8] = -aE

constant = kc*T_fixed
add_eq(8, coeffs, constant)

# NODE 9 — bottom + right T=100

aW = kc
aN = kc

ap = aW + aN

coeffs = np.zeros(9)
coeffs[8] = ap
coeffs[7] = -aW
coeffs[5] = -aN

constant = kc*T_fixed + kc*T_fixed
add_eq(9, coeffs, constant)

# Solve system
T = np.linalg.solve(A_mat, b)

# Display results
for i in range(9):
    print(f"T{i+1} = {T[i]:.2f} °C")
