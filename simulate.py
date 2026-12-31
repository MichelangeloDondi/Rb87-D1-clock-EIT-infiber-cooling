"""Cool a cloud of atoms in the fiber and print its mean axial occupation <n>. The program takes about a minute on a laptop.

    python simulate.py                                     the clock pair on the D2 line with one laser, one EOM and one AOM
    python simulate.py --pair stretched --purity 10        the stretched pair in light with an extinction ratio of 10 dB
    python simulate.py --high-field --purity 10            the clock pair in a field of 25 G, where impure light heats the atoms less
    python simulate.py --returned 0.25 --optimize          a quarter of the light returned, with the light searched again for it
    python simulate.py --aom 60 100 --optimize             an AOM driven between 60 and 100 MHz in the returned beam, with light for it
    python simulate.py --start 400 60 --partners 1.4       a hotter cloud of 10^4 atoms, which share their sites
    python simulate.py --second-mode 1 --optimize          one percent of every beam in the next guided mode, with light for it
    python simulate.py --power 1 --optimize                1 W in each lattice beam, with light for this lattice
    python simulate.py --purity 10 --elsewhere             whether other settings cool better: a thousand tried anywhere, and searches from the best three
    python simulate.py --tones                             the frequency, the power and the polarization of every tone, and what the laboratory sets

It prints two numbers for <n> between 7 and 10 ms. The estimate comes from rates between the axial levels, averaged over the orbits of the atoms (core/level_rates.py). The cloud follows each atom as a quantum trajectory
that moves across the core (core/trajectories.py), and its error is statistical. Without --optimize the light has the settings that the study found for the extinction ratio nearest to --purity
(chapter 14)."""
import argparse
import json
import math
import os

from core.inputs import between, numbers

ROOT = os.path.dirname(os.path.abspath(__file__))
for variable in ("OPENBLAS_NUM_THREADS", "OMP_NUM_THREADS", "VECLIB_MAXIMUM_THREADS"):
    os.environ.setdefault(variable, "1")                           # one thread of linear algebra for each process

parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter, allow_abbrev=False)
light = parser.add_argument_group("the scheme")
light.add_argument("--line", choices=("D1", "D2"), default="D2", help="the line that cools (default %(default)s)")
light.add_argument("--pair", choices=("clock", "stretched"), default="clock", help="|1,-1> and |2,+1>, or |1,+1> and |2,+1> in a field of 50 G (default %(default)s)")
light.add_argument("--light", choices=("eom", "aoms", "laser"), default="eom", help="one laser with an EOM and an AOM, an AOM for each tone, or a second laser for the pump of the D1 clock pair (default %(default)s)")
light.add_argument("--high-field", action="store_true", help="the clock pair of the D2 line with one EOM in a field of 25 G, with its light for this field (chapter 14)")
light.add_argument("--settings", type=numbers, metavar="JSON", help="the settings of the light as a list of numbers, in the order that --tones prints")
light.add_argument("--elsewhere", action="store_true", help="test the settings: try a thousand others anywhere in their range, search from the best three and print where the searches end (a quarter of an hour)")
light.add_argument("--optimize", action="store_true", help="search every setting of the light again under the conditions below, with the estimate (some minutes)")
apparatus = parser.add_argument_group("the apparatus")
apparatus.add_argument("--purity", type=between(3, 80, "dB"), metavar="DB", help="the extinction ratio of every beam in dB (default: pure light)")
apparatus.add_argument("--returned", type=between(0.01, 1), metavar="R", default=0.5, help="the power of the returned light over that of the forward light (default %(default)s)")
apparatus.add_argument("--aom", type=between(1, 5000, "MHz"), nargs=2, metavar=("LOW", "HIGH"), help="the range of the drive of the AOM of the returned beam in MHz (default: any drive)")
apparatus.add_argument("--second-mode", type=between(0, 20, "%"), metavar="PERCENT", default=0.0, help="the share of the power of every beam in the LP02 mode in percent. Both cooling beams have the same profile (default 0)")
apparatus.add_argument("--field-error", type=between(-5000, 5000, "mG"), metavar="MG", default=0.0, help="a steady error of the magnetic field in mG (default 0)")
apparatus.add_argument("--power", type=between(0.02, 20, "W"), metavar="W", default=0.5, help="the power of each lattice beam (default %(default)s)")
apparatus.add_argument("--wavelength", type=between(820, 2000, "nm"), metavar="NM", default=1064.0, help="the wavelength of the lattice (default %(default)s)")
apparatus.add_argument("--mode-radius", type=between(3, 100, "um"), metavar="UM", default=19.0, help="the 1/e^2 radius of the guided light (default %(default)s)")
atoms = parser.add_argument_group("the atoms")
atoms.add_argument("--start", type=between(0.1, 2000, "uK"), nargs=2, metavar=("TR", "TZ"), default=(200.0, 30.0), help="the initial temperatures across and along the fiber in uK (default 200 30)")
atoms.add_argument("--partners", type=between(0, 100), metavar="N", default=0.0, help="the mean number of other atoms in the site of an atom: 1.4 in a cloud of 10^4 atoms and 14 in one of 10^5 (default 0)")
atoms.add_argument("--without", type=between(0, 3, kind=int), nargs="+", metavar="F", default=(), help="excited hyperfine levels F' whose couplings to the light are switched off")
run = parser.add_argument_group("the computation")
run.add_argument("--atoms", type=between(8, 10 ** 6, kind=int), metavar="N", default=440, help="the atoms of the cloud (default %(default)s). Four times as many halve the error")
run.add_argument("--processes", type=between(1, 256, kind=int), metavar="N", default=min(8, os.cpu_count() or 1), help="the processes that share them (default %(default)s)")
run.add_argument("--tones", action="store_true", help="print the tones of the light and leave the cloud out")
run.add_argument("--plot", metavar="FILE", help="draw <n> against the time into this file")


def outputs(given):
    """the numbers that the program prints, for the parsed arguments: every choice of the apparatus goes into config.py before core/ reads it"""
    import config
    config.TRAP_POWER_W, config.TRAP_WAVELENGTH_NM, config.MODE_RADIUS_UM = given.power, given.wavelength, given.mode_radius
    start = next((name for name, T in config.STARTS.items() if tuple(T) == tuple(given.start)), "chosen")
    config.STARTS[start] = tuple(given.start)
    os.environ["RETURNED_R"] = "%g" % given.returned
    if given.elsewhere and given.second_mode:
        parser.error("--elsewhere searches with all the light in LP01")
    if given.aom and given.aom[0] >= given.aom[1]:
        parser.error("--aom takes the lower end of the range first")
    drives = tuple(given.aom) if given.aom and given.light == "eom" else ()
    os.environ["RETURNED_AOM"] = "%g %g" % drives if drives else ""
    from multiprocessing import Pool
    from core import aom, d1, optima as OP, trap
    d1.EXCITED_OFF = tuple(given.without)
    name = "%s %s, %s" % (given.line, given.pair, {"eom": "EOM", "aoms": "AOMs", "laser": "laser"}[given.light])
    if name not in OP.NAMES:
        parser.error("the study has no light of this kind for this pair. It has: " + "; ".join(OP.NAMES))
    rows = stored("14_polarization", "equal.json", name)
    if given.high_field:
        if name != "D2 clock, EOM" or given.optimize:
            parser.error("--high-field takes the clock pair of the D2 line with one EOM and its stored light")
        near = min((0.5, 0.25), key=lambda R: abs(R - given.returned))
        rows = [r for r in stored("14_polarization", "high_field.json", name) if r["tag"] == "held" and r["R"] == near]
    if drives and not given.optimize and not all(drives[0] <= -0.5 * r["y"][4] <= drives[1] for r in rows):
        parser.error("the light of the study drives this AOM at %.0f MHz. With --optimize the program searches light for your range" % (-0.5 * rows[0]["y"][4]))
    asked = 1e3 if given.purity is None else given.purity
    known = min(rows, key=lambda r: abs((r["extinction_dB"] or 60.0) - min(asked, 60.0)))
    if given.settings and len(given.settings) != len(known["y"]):
        parser.error("--settings takes %d numbers for this light, in the order that --tones prints" % len(known["y"]))
    y = given.settings or known["y"]
    print("scheme     %s pair of the %s line, %s" % (given.pair, given.line, {"eom": "one laser with an EOM and an AOM", "aoms": "an AOM for each tone", "laser": "one laser with an EOM and an AOM, and a second laser as the pump"}[given.light]))
    print("lattice    %.0f nm, %g W in each beam: depth %.0f uK, axial frequency %.0f kHz" % (config.TRAP_WAVELENGTH_NM, config.TRAP_POWER_W, trap.depth_uK(), trap.axial_frequency_kHz()))
    print("light      %s, a returned fraction of %g" % ("pure" if given.purity is None else "extinction ratio of %g dB" % given.purity, given.returned) + (", %g percent of every beam in LP02" % given.second_mode if given.second_mode else "") + (", an AOM driven between %g and %g MHz" % drives if drives else "") + (", without F' = %s" % ", ".join(map(str, given.without)) if given.without else ""))
    print("atoms      from %g uK across and %g uK along the fiber, %g partners in a site" % (*given.start, given.partners), flush=True)
    initializer = dict(initializer=_prepare, initargs=(tuple(given.without), start, tuple(given.start), (given.power, given.wavelength, given.mode_radius)))
    with Pool(given.processes, **initializer) as pool:
        if given.optimize:
            found = OP.search(name, [r["y"] for r in rows] + known_settings(name, OP), pool, given.purity, start, partners=given.partners, share=0.01 * given.second_mode)
            y = found["y"]
            print("search     %d settings of the light tried: %s" % (found["evaluations"], json.dumps([round(v, 3) for v in y])), flush=True)
        if given.tones:
            show_tones(name, y, given, OP, aom)
            return {}
        phases = (0,) if given.purity is None else (0, 1)
        estimate = sum(OP.estimate((name, y, given.purity, f, given.field_error, start, given.partners, 0.01 * given.second_mode)) for f in phases) / len(phases)
        print("estimate   <n> = %.2g" % estimate if estimate == estimate else "estimate   not computed", flush=True)
        if given.elsewhere:
            q = OP.other_minima(name, y, pool, given.purity, searches=3, start=start, partners=given.partners)
            ends = sorted(q["found"], key=lambda e: e["n"])
            print("elsewhere  1024 other settings tried, of which %d cool. Searches from the best %d of them end at\n           <n> = %s" % (q["looked"], len(ends), ", ".join("%.2g" % e["n"] for e in ends)))
            if ends[0]["n"] < 0.98 * q["known"]:
                print("           The lowest end lies %.0f percent below the estimate above: --settings '%s'" % (100 * (1 - ends[0]["n"] / q["known"]), json.dumps([round(v, 4) for v in ends[0]["y"]])))
            return dict(estimate=estimate, elsewhere=[e["n"] for e in ends])
        try:
            clouds = [OP.sample(pool, given.processes, name, y, given.purity, f, given.field_error, -(-given.atoms // len(phases)), start, given.partners, share=0.01 * given.second_mode) for f in phases]
        except d1.SecularError as e:
            print("cloud      not computed: under these conditions two tones of this light come near a two-photon resonance that the model leaves out (%s).\n           --optimize finds light without one" % e)
            return dict(estimate=estimate)
    mean = lambda key: sum(c[key] for c in clouds) / len(clouds)
    error = sum(c["sem_window"] ** 2 for c in clouds) ** 0.5 / len(clouds)
    print("cloud      <n> = %.2g +- %.1g from %d atoms\n           %.1f percent of them lost, %.0f percent of the others in n = 0" % (mean("n_window"), error, given.atoms, 100 * mean("lost_10ms"), 100 * mean("P0")))
    curve = [sum(c["n_t"][i] for c in clouds) / len(clouds) for i in range(len(clouds[0]["n_t"]))]
    print("time (ms)  " + "  ".join("%6.4g" % (1e-3 * v) for v in clouds[0]["times_us"]) + "\n<n>        " + "  ".join("%6.2g" % v for v in curve))
    study = (given.power, given.wavelength, given.mode_radius, given.returned, given.field_error, given.partners, given.second_mode) == (0.5, 1064.0, 19.0, known.get("R", 0.5), 0.0, 0.0, 0.0) and start == "default" and not given.without
    if study and known["extinction_dB"] == given.purity and not (given.settings or given.optimize or given.aom):
        print("chapter 14 <n> = %.2g +- %.1g for the same case, from %d atoms" % (known["n_window"], known["sem_window"], 1100 * (len(known["clouds"]) if isinstance(known["clouds"], list) else known["clouds"])))
    if given.plot:
        plot(given.plot, clouds[0]["times_us"], curve, name)
    return dict(estimate=estimate, n=mean("n_window"), error=error)


def stored(chapter, file, name):
    """the rows of a configuration in a file of results"""
    with open(os.path.join(ROOT, "chapters", chapter, "results", file), encoding="utf-8") as f:
        q = json.load(f)["rows"]
    return [r for r in (q.values() if isinstance(q, dict) else q) if r["name"] == name]


def known_settings(name, OP):
    """the settings that the study found for the scheme under every condition, as starts of a search: for other purities and numbers of atoms (chapter 14), with less returned light (chapter 16) and in the lattices of
    chapter 28 whose axial frequency is nearest to that of this one"""
    import config
    from core import trap

    there = lambda chapter, file: stored(chapter, file, name)
    nu = trap.axial_frequency_kHz()
    near = sorted(there("28_lattice_map", "optima.json"), key=lambda r: abs(math.log(r["axial_kHz"] / nu)) + 1e-3 * abs(r["wavelength_nm"] - config.TRAP_WAVELENGTH_NM))
    out = [r["y"] for r in there("14_polarization", "equal.json") + there("14_polarization", "occupied.json") + there("16_light_powers", "returned.json")] + OP.KNOWN[name]
    out = OP.with_lines(name, out[:6]) + out[6:]                   # the stretched pair in the light of AOMs has a weak line as its fifth tone
    return out + ([OP.moved(name, y, nu / OP.STUDY_KHZ) for y in out] if abs(nu / OP.STUDY_KHZ - 1) > 0.02 else []) + [r["y"] for r in near[:5]]


def _prepare(without, start, temperatures, lattice):
    """the choices of the apparatus in each process, before it reads core/"""
    import config
    config.TRAP_POWER_W, config.TRAP_WAVELENGTH_NM, config.MODE_RADIUS_UM = lattice
    config.STARTS[start] = temperatures
    from core import d1
    d1.EXCITED_OFF = without


def show_tones(name, y, given, OP, aom):
    """one line for each tone, and the settings by their names"""
    p, x = OP.point(name, y, given.purity)
    s = p.settings(x)
    print("\ntone                     detuning (MHz)      power (uW)   polarization   direction")
    for t in s.tones(p.model_at(s.B_G))[0]:
        line = t.line or given.line
        print("%-24s %+13.3f %15.3g   %-12s   %s" % (t.name, t.f_MHz, 1e6 * aom.power_W(line, abs(t.rabi0_MHz)), "sigma+" if t.q > 0 else "sigma-", "forward" if t.direction > 0 else "backward"))
    print("The detuning counts from the center of gravity of the line. The power is that at the atoms.\n")
    if given.light == "eom":
        k = OP.parameters(name, y, given.purity)
        print("in the laboratory:")
        print("  the laser                %.1f MHz %s the line %s of the free atom" % (abs(k["carrier_MHz"]), "below" if k["carrier_MHz"] < 0 else "above", k["closed"]))
        for order, (f, index, tone) in zip(("first", "second"), sorted(k["drives"], reverse=True)):
            print("  %-24s %.1f MHz, modulation index %.3f (%s)" % (order + " drive of the EOM", f, index, "weak line" if given.pair == "stretched" and order == "second" else tone))
        print("  the AOM                  %.1f MHz in two passes, where %.2g of the forward power returns" % (k["aom_MHz"], k["returned"]))
        print("  the field                %.2f G%s" % (k["field_G"], ", %.1f degrees from the fiber" % abs(k["tilt_deg"]) if k["tilt_deg"] else " along the fiber") + "\n")
    for label, value in zip(OP.box(name)[0], y):
        print("%-48s %10.3f" % (label, value))
    print("\n--settings '%s'" % json.dumps([round(float(v), 4) for v in y]))


def plot(path, times_us, curve, name):
    import matplotlib
    matplotlib.use("Agg")
    from core import style
    fig, ax = style.figure("one", 6.0)
    ax.plot([1e-3 * v for v in times_us], curve, "o-", color=style.OKABE_ITO["blue"], ms=4, lw=style.DATA_PT)
    ax.set(yscale="log", xlabel="cooling time (ms)", ylabel="mean axial occupation ⟨n⟩", title=name)
    fig.savefig(path, dpi=200, bbox_inches="tight")
    print("figure     " + path)


if __name__ == "__main__":
    outputs(parser.parse_args())
