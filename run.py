"""Plot: Domain."""

import core

# GMODJOB Name.
name = "GETEST"
# Outer Domain of Secondary Axes.
domain = 2
# Maximum Domain.
maxdom = 2
# Horizontal Space between Axes.
wspace = -0.325
# Tick Intervals for Axes by Outer Domain Index.
xyintervals = {
    1: {"xinterval": 5, "yinterval": 5},
    2: {"xinterval": 2, "yinterval": 3},
}
# Axes Width Ratios.
width_ratios = [1, 1]
# Output DPI.
dpi = 100

if __name__ == "__main__":
    core.main()
