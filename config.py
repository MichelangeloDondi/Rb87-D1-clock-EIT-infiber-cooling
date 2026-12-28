"""The choices of this study: the apparatus, the clouds and the limits of the devices.

Every value in this file is a choice and may be changed by hand to explore another configuration. After a change, recompute the chapters
(python run.py, then python plots.py, in each chapter folder); the checks refuse pages and figures drawn from results computed with other
values. Physical constants and atomic data are not choices: they are in core/constants.py, each with its source, and are not to be edited.
"""

# the lattice -----------------------------------------------------------------------------------------------------------------------------
TRAP_WAVELENGTH_NM = 1064.0          # wavelength of the lattice light
TRAP_POWER_W = 0.5                   # power of each of the two counter-propagating lattice beams, at the atoms
TRAP_POWER_STRONG_W = 1.0            # the stronger lattice, for a later refinement
MODE_RADIUS_UM = 19.0                # 1/e^2 intensity radius of the LP01 mode of the fiber at the lattice wavelength
# the geometry of the fiber, measured on its cross section (images/apparatus); the optical model uses only MODE_RADIUS_UM
FIBER_CORE_DIAMETER_UM = 49.0        # diameter of the circle inscribed in the core contour, (49 +- 1) um from the manufacturer
FIBER_KAGOME_DIAMETER_UM = 122.0     # diameter of the kagome-lattice region, as the manufacturer's cross section quotes it
FIBER_KAGOME_MEASURED_UM = (125.6, 128.4)   # the same, measured on my images of the end face, whose scale the core and
                                            # the cladding set within 1 percent
GUIDED_RADIUS_MEASURED_UM = (18.7, 0.8)     # second-moment radius of the guided 1064 nm light in the test fiber, mean and
                                            # standard deviation over 31 frames
FIBER_CLADDING_DIAMETER_UM = 316.0   # outer diameter of the fiber

# the loading -----------------------------------------------------------------------------------------------------------------------------
# the atoms are cooled in an optical molasses above the fiber tip, loaded into the lattice there, and carried into the fiber by the moving
# lattice (an optical conveyor belt) that two acousto-optic modulators detuned from each other create
MOLASSES_TEMPERATURE_UK = 4.0        # temperature of the molasses, measured
LOADING_HEIGHT_MM = 7.0              # height of the molasses above the fiber tip
MOLASSES_DIAMETER_MM = 3.5           # the molasses, an expanding cloud without a sharp edge: the diameter of the circle
MOLASSES_FRACTION = 0.68             # that holds this fraction of its atoms as an image shows them, for a Gaussian density
CONVEYOR_AOM_MHZ = 110.0             # drive frequency of the two acousto-optic modulators of the lattice beams

# the clouds ------------------------------------------------------------------------------------------------------------------------------
# the starting temperatures (radial, axial) in uK of every chapter: the default cloud, which the adiabatic compression of the molasses
# into the fiber gives (core.trap.loading), and a colder and a hotter one. The axial temperature
# sets the thermal distribution over the bound axial levels from chapter 1 on; the radial temperature acts from chapter 8 on, when the atoms
# leave the axis
STARTS = {"default": (200.0, 30.0), "colder": (100.0, 15.0), "hotter": (400.0, 60.0)}

# the figure of merit ---------------------------------------------------------------------------------------------------------------------
COOLING_TIME_MS = 10.0               # the cooling time after which <n> is minimized

# the devices -----------------------------------------------------------------------------------------------------------------------------
EOM_MAX_GHZ = 10.0                   # largest modulation frequency of the fiber electro-optic modulator
R_MAX = 0.5                          # largest back-reflection: power of the backward beam at the atoms over that of the forward beam

# the atom --------------------------------------------------------------------------------------------------------------------------------
ISOTOPE = 87                         # 87 for 87Rb, the atom of the study, 85 for 85Rb (chapter 31) or 133 for 133Cs (chapter 46)
LATTICE_CIRCULAR = 0.0               # the Stokes parameter S_3 / S_0 of the lattice light about the fiber axis: 0 linear, the light of the study, +1 sigma+ and -1 sigma- (chapter 39)
