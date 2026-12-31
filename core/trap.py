"""The 1064 nm lattice in the hollow-core fiber and the 795 nm light in the same fiber.

Each guided beam is in the LP01 mode, whose intensity is J0(u01 r / a)^2 inside the core of radius a and zero outside, with u01 the first zero
of J0. The mode is labeled by its 1/e^2 intensity radius w; for this profile the radius does not depend on the wavelength. Two
counter-propagating trap beams of power P each form a standing wave, whose intensity at an antinode is four times the peak intensity of one
beam. The ground-state depth is U = alpha(5S1/2) I / (2 eps0 c) [R. Grimm, M. Weidemueller, and Y. B. Ovchinnikov, Adv. At. Mol. Opt. Phys.
42, 95 (2000)]. Near an antinode the axial potential -U cos^2(k_t z) is harmonic with omega_z = k_t (2U/m)^(1/2).
"""
import numpy as np
from scipy.optimize import brentq
from scipy.special import j0, j1
import config
from . import constants as k, polarizability


class _Read(type(config)):
    """config.py once core/ has read it. Many results are kept in memory from there on, so that a later change of a value of the lattice or of the atom would give a mixture of two of them. Another value needs another process.
    core/ reads the values of LOCKED when it is imported, and the polarization of the lattice light when it first computes a level"""
    LOCKED = {"TRAP_WAVELENGTH_NM", "TRAP_POWER_W", "MODE_RADIUS_UM", "FIBER_CORE_DIAMETER_UM", "ISOTOPE"}

    def __getattribute__(self, name):
        if name == "LATTICE_CIRCULAR":
            _Read.LOCKED.add(name)
        return super().__getattribute__(name)

    def __setattr__(self, name, value):
        now = vars(self).get(name)
        if name in _Read.LOCKED and value != now:
            raise RuntimeError("config.%s was read as %r and cannot become %r in this process. Set it before core reads it, in a process of its own" % (name, now, value))
        super().__setattr__(name, value)


config.__class__ = _Read
U01 = 2.404825557695773            # first zero of J0
MODE_RADIUS_UM = config.MODE_RADIUS_UM
TRAP_POWER_W = config.TRAP_POWER_W


def core_radius_um(radius_um=MODE_RADIUS_UM):
    """the core radius a of the LP01 mode whose intensity J0(u01 r / a)^2 falls to exp(-2) at r = radius_um"""
    x = brentq(lambda x: j0(x) - np.exp(-1), 1.0, U01)
    return U01 * radius_um / x


def profile(r_um, radius_um=MODE_RADIUS_UM):
    """intensity at the radius r over that on the axis"""
    r = np.asarray(r_um, float)
    a = core_radius_um(radius_um)
    return np.where(r < a, j0(U01 * r / a) ** 2, 0.0)


def peak_intensity(power_W, radius_um=MODE_RADIUS_UM):
    """intensity on the axis (W/m^2) of one running beam of the given power: the mode carries pi a^2 J1(u01)^2 I_0"""
    a = core_radius_um(radius_um) * 1e-6
    return power_W / (np.pi * a ** 2 * j1(U01) ** 2)


def depth_MHz(power_W=TRAP_POWER_W, radius_um=MODE_RADIUS_UM):
    """the ground-state depth U/h of the lattice at an antinode on the axis, MHz"""
    I = 4 * peak_intensity(power_W, radius_um)
    return polarizability.at().S * k.AU_POLARIZABILITY * I / (2 * k.EPS0 * k.C) / k.H / 1e6


def depth_uK(power_W=TRAP_POWER_W, radius_um=MODE_RADIUS_UM):
    return depth_MHz(power_W, radius_um) * 1e3 / k.KHZ_PER_UK


def axial_frequency_kHz(power_W=TRAP_POWER_W, radius_um=MODE_RADIUS_UM):
    """omega_z / 2 pi at the bottom of the lattice, kHz"""
    kt = 2 * np.pi / (config.TRAP_WAVELENGTH_NM * 1e-9)
    U = depth_MHz(power_W, radius_um) * 1e6 * k.H
    return kt * np.sqrt(2 * U / k.MASS) / (2 * np.pi) / 1e3


def radial_spread(T_uK, power_W=TRAP_POWER_W, radius_um=MODE_RADIUS_UM):
    """the rms distance (um) of a thermal cloud from the axis along one transverse direction, in the harmonic approximation of the radial
    potential U J0(u01 r / a)^2, whose curvature gives m omega_r^2 = U u01^2 / a^2: sigma = (a / u01) (k_B T / U)^(1/2)"""
    return core_radius_um(radius_um) / U01 * np.sqrt(T_uK / depth_uK(power_W, radius_um))


def loading(T_uK=config.MOLASSES_TEMPERATURE_UK, height_mm=config.LOADING_HEIGHT_MM, radius_um=MODE_RADIUS_UM):
    """the adiabatic compression of the atoms from the molasses into the fiber. Outside the fiber the lattice beams are Gaussian beams of
    waist w_0 = radius_um at the fiber tip, of radius w(z) = w_0 (1 + (z / z_R)^2)^(1/2) with the Rayleigh length z_R = pi w_0^2 / lambda.
    At the power P the depth scales as P / w^2, the axial frequency as U^(1/2) ~ 1 / w and the radial frequency as U^(1/2) / w ~ 1 / w^2.
    An adiabatic compression of a harmonic trap keeps T / omega constant, so that the axial temperature grows by w(z) / w_0 and the radial
    one by (w(z) / w_0)^2. Returns the Rayleigh length (mm), w(z) (um), the compression w(z) / w_0, the depth at the molasses (uK) and the
    axial and radial temperatures in the fiber (uK).

    This scaling takes the trap in the fiber as the Gaussian beam at its waist. Inside, the lattice is the guided mode J0(u01 r / a)^2 of the
    same 1/e^2 radius, whose peak intensity at equal power is that of the Gaussian beam divided by G = 2 a^2 J1(u01)^2 / w_0^2, and whose
    radial curvature U u01^2 / a^2 differs from the Gaussian 4 U / w_0^2. With this mode inside, the axial temperature grows by c / G^(1/2)
    and the radial one by c^2 u01 w_0 / (2 a G^(1/2)) (T_axial_mode_uK, T_radial_mode_uK): the effect of the shape of the mode alone, for
    matched standing waves of equal power"""
    zR_mm = np.pi * (radius_um * 1e-6) ** 2 / (config.TRAP_WAVELENGTH_NM * 1e-9) * 1e3
    c = np.sqrt(1 + (height_mm / zR_mm) ** 2)
    a = core_radius_um(radius_um)
    G = 2 * a ** 2 * j1(U01) ** 2 / radius_um ** 2
    return dict(zR_mm=zR_mm, w_um=radius_um * c, compression=c, depth_uK=depth_uK(radius_um=radius_um) / c ** 2, T_axial_uK=T_uK * c,
                T_radial_uK=T_uK * c ** 2, T_axial_mode_uK=T_uK * c / np.sqrt(G), T_radial_mode_uK=T_uK * c ** 2 * U01 * radius_um / (2 * a * np.sqrt(G)))


def radial_frequency_kHz(power_W=TRAP_POWER_W, radius_um=MODE_RADIUS_UM):
    """omega_r / 2 pi on the axis, from the curvature of U J0(u01 r / a)^2: m omega_r^2 = U u01^2 / a^2, kHz"""
    U = depth_MHz(power_W, radius_um) * 1e6 * k.H
    a = core_radius_um(radius_um) * 1e-6
    return np.sqrt(U * U01 ** 2 / (k.MASS * a ** 2)) / (2 * np.pi) / 1e3


def recoil_kHz(wavelength_nm=k.D1["wavelength_nm"]):
    """the recoil frequency hbar k^2 / (2 m) / 2 pi of one photon, kHz"""
    return k.H / (2 * k.MASS * (wavelength_nm * 1e-9) ** 2) / 1e3


def lamb_dicke(power_W=TRAP_POWER_W, radius_um=MODE_RADIUS_UM, wavelength_nm=k.D1["wavelength_nm"]):
    """eta = k z0, z0 = (hbar / 2 m omega_z)^(1/2), for one photon along the axis"""
    return np.sqrt(recoil_kHz(wavelength_nm) / axial_frequency_kHz(power_W, radius_um))


def bound_levels(power_W=TRAP_POWER_W, radius_um=MODE_RADIUS_UM):
    """the number of harmonic levels whose energy hbar omega_z (n + 1/2) lies below the depth U"""
    ratio = depth_MHz(power_W, radius_um) * 1e3 / axial_frequency_kHz(power_W, radius_um)
    return int(np.floor(ratio - 0.5)) + 1


def thermal_occupation(T_uK, power_W=TRAP_POWER_W, radius_um=MODE_RADIUS_UM):
    """mean occupation 1 / (exp(hbar omega_z / k_B T) - 1) of the axial oscillator at the temperature T"""
    x = axial_frequency_kHz(power_W, radius_um) / (k.KHZ_PER_UK * T_uK)
    return 1.0 / np.expm1(x)


STANDARD_GRAVITY = 9.80665          # standard acceleration of gravity, m/s^2


def gravity(power_W=TRAP_POWER_W, radius_um=MODE_RADIUS_UM, g=STANDARD_GRAVITY):
    """gravity along the lattice of a vertical fiber, which adds m g z to the potential -U cos^2(k_t z) of each site: the energy step
    m g d / h between neighboring sites, with d = lambda_t / 2 the lattice period (kHz); the downward displacement g / omega_z^2 of the
    minimum of a site (pm); the zero-point amplitude x0 = (hbar / 2 m omega_z)^(1/2) (nm) and the coupling m g x0 / h of neighboring axial
    levels, which is <n + 1| m g z |n> / h divided by (n + 1)^(1/2) (Hz); and the lowering m g d / 2 of the barrier toward the site below,
    relative to the depth U"""
    d = config.TRAP_WAVELENGTH_NM * 1e-9 / 2
    wz = 2 * np.pi * axial_frequency_kHz(power_W, radius_um) * 1e3
    U = depth_MHz(power_W, radius_um) * 1e6 * k.H
    F = k.MASS * g
    x0 = np.sqrt(k.HBAR / (2 * k.MASS * wz))
    return dict(site_kHz=F * d / k.H / 1e3, sag_pm=g / wz ** 2 * 1e12, x0_nm=x0 * 1e9, coupling_Hz=F * x0 / k.H, barrier=F * d / (2 * U))


def molasses_sigma_mm(diameter_mm=config.MOLASSES_DIAMETER_MM, fraction=config.MOLASSES_FRACTION):
    """the rms width (mm) along each direction of a molasses of Gaussian density whose image, the density integrated along the line of
    sight, holds the given fraction of the atoms within a circle of the given diameter: in the plane of the image the distance from the
    center follows the Rayleigh distribution, so that the fraction within the radius R is 1 - exp(-R^2 / 2 sigma^2)"""
    return 0.5 * diameter_mm / np.sqrt(-2 * np.log(1 - fraction))


SCATTERING_LENGTH_A0 = 100.0        # s-wave scattering length of 87Rb in its ground states, about 100 a0 [van Kempen 2002]


def pair_collision_time_s(T_radial_uK, T_axial_uK, power_W=TRAP_POWER_W, radius_um=MODE_RADIUS_UM, a_a0=SCATTERING_LENGTH_A0):
    """the mean time between elastic collisions of two atoms that share one site of the lattice, 1 / (sigma v n), with three upper bounds:
    the cross section sigma = 8 pi a^2 of identical bosons in the s wave, the mean relative speed v = (16 k_B T / pi m)^(1/2) at the radial
    temperature, the hotter one, and the density n = 1 / (8 pi^(3/2) s_r^2 s_z) of one atom at the place of the other for the Gaussian
    distributions of the harmonic approximation, with the radial spread s_r of radial_spread and the axial one
    s_z^2 = (hbar / 2 m omega_z) coth(hbar omega_z / 2 k_B T_axial), which T_axial_uK = 0 takes to the ground state. Two atoms in one site
    are the only ones that collide, since the axial confinement keeps the atoms of different sites apart"""
    sr = radial_spread(T_radial_uK, power_W, radius_um) * 1e-6
    wz = 2 * np.pi * axial_frequency_kHz(power_W, radius_um) * 1e3
    x = k.HBAR * wz / (2 * k.KB * T_axial_uK * 1e-6) if T_axial_uK > 0 else np.inf
    sz = np.sqrt(k.HBAR / (2 * k.MASS * wz) / np.tanh(x))
    sigma = 8 * np.pi * (a_a0 * k.A0) ** 2
    v = np.sqrt(16 * k.KB * T_radial_uK * 1e-6 / (np.pi * k.MASS))
    return 8 * np.pi ** 1.5 * sr ** 2 * sz / (sigma * v)


def field_amplitude(power_W, radius_um=MODE_RADIUS_UM):
    """the amplitude E0 (V/m) on the axis of a running beam of the given power, I = eps0 c E0^2 / 2"""
    return np.sqrt(2 * peak_intensity(power_W, radius_um) / (k.EPS0 * k.C))


def rabi_MHz(power_W, dipole_factor, radius_um=MODE_RADIUS_UM):
    """Omega / 2 pi (MHz) on the axis of a D1 transition whose matrix element is dipole_factor <J||er||J'>"""
    return abs(dipole_factor) * k.D1["dipole_Cm"] * field_amplitude(power_W, radius_um) / k.H / 1e6


def power_W(rabi_MHz_value, dipole_factor, radius_um=MODE_RADIUS_UM):
    """the power of a running beam that gives Omega / 2 pi = rabi_MHz_value on the axis: the inverse of rabi_MHz"""
    return power_W_per_rabi2(dipole_factor, radius_um) * rabi_MHz_value ** 2


def power_W_per_rabi2(dipole_factor, radius_um=MODE_RADIUS_UM):
    return 1.0 / rabi_MHz(1.0, dipole_factor, radius_um) ** 2
