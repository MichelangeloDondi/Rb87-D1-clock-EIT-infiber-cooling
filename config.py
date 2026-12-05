"""The choices of this study: the apparatus, the clouds and the limits of the devices.

Every value in this file is a choice and may be changed by hand to explore another configuration. After a change, recompute the chapters
(python run.py, then python plots.py, in each chapter folder); the checks refuse pages and figures drawn from results computed with other
values. Physical constants and atomic data are not choices: they are in core/constants.py, each with its source, and are not to be edited.
"""

# the lattice -----------------------------------------------------------------------------------------------------------------------------
TRAP_WAVELENGTH_NM = 1064.0          # wavelength of the lattice light
TRAP_POWER_W = 0.5                   # power of each of the two counter-propagating lattice beams, at the atoms
TRAP_POWER_STRONG_W = 1.0            # the power of each beam in chapter 14
MODE_RADIUS_UM = 19.0                # 1/e^2 intensity radius of the LP01 mode of the fiber at the lattice wavelength

# the clouds ------------------------------------------------------------------------------------------------------------------------------
# the starting temperatures (radial, axial) in uK of every chapter: the default cloud, and a colder and a hotter one. The axial temperature
# sets the thermal distribution over the bound axial levels from chapter 1 on; the radial temperature acts from chapter 8 on, when the atoms
# leave the axis
STARTS = {"default": (200.0, 30.0), "colder": (100.0, 15.0), "hotter": (400.0, 60.0)}

# the figure of merit ---------------------------------------------------------------------------------------------------------------------
COOLING_TIME_MS = 10.0               # the cooling time after which <n> is minimized

# the devices -----------------------------------------------------------------------------------------------------------------------------
EOM_MAX_GHZ = 10.0                   # largest modulation frequency of the fiber electro-optic modulator
R_MAX = 0.5                          # largest back-reflection: power of the backward beam at the atoms over that of the forward beam
