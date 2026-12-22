"""The figures of chapter 7 and the generated parts of its pages, all from the files in results/ that run.py writes:

    python plots.py

The first five figures are those of every chapter after chapter 1 (core.figures.manifold_figures), the scheme without its table, the sixth
shows the two Lambda systems, each through its two paths, in the representation of Fano, the seventh the cooling against the magnetic field,
and the tables and numbers they share come from core.pages.manifold_content. The content is written topic by topic, each part as the page
details/X.md of its topic (PAGES), and core.pages.fold places every part in README.md, as one of its sections with its figures and text, the
table of the transitions of the level scheme among them, and the appendix and the validation beside it. core.pages.form_content adds the
navigation, the result and the contents of each page. The pages are rewritten from page_content(), which checks.py compares with the pages.

Where a figure shows the content of a table better, the figure takes its place (FIGURES): the eighth figure shows the light shifts and
the scattering of the clock states by each tone, the ninth the optimum against the initial temperature, the tenth the four initial
internal states, and the two figures of the validation the convergence in the axial levels and the independent numerical routes; the
averages over the field noise are left to the seventh figure, which draws them. The tables that stay hold numbers that no figure gives:
the two optima, the transitions of the level scheme, the parameters and the settings of the optimum.
"""
import os
os.environ.setdefault("VECLIB_MAXIMUM_THREADS", "1")       # one BLAS thread, set before numpy loads, so that a redraw is byte-identical
os.environ.setdefault("OMP_NUM_THREADS", "1")
os.environ.setdefault("OPENBLAS_NUM_THREADS", "1")
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.dirname(os.path.dirname(HERE)))
sys.path.insert(0, HERE)
import numpy as np                                                 # noqa: E402
from core import figures, pages, optimize as O, parameters as par, spectrum, manifold as MF, constants, d1, level_scheme as LS  # noqa: E402
from run import PROBLEM, RESULTS, PREVIOUS, chapter6               # noqa: E402

CHAPTER = 7
IMAGES = os.path.join(HERE, "images")
# what Fig. 7.1 marks as added to the model of chapter 6 (core.level_scheme, rule 21): |1',0> and |1',+1>, through which each Lambda
# system is now coherent
ANNOTATIONS = (LS.Annotation("through F′\u00a0=\u00a01, now coherent", sublevels=(("excited", 1, (0, 1)),)),)   # no-break spaces
CLAUSES = ["the paths through |1′,0⟩ and |1′,+1⟩, now coherent"]
# the generated blocks of each page; every page also quotes the values it marks (core.pages.restrict)
PAGES = {"README.md": ("far_note", "summary", "fano", "interference", "field", "processes", "starts", "start_states", "highfield", "far"),
         "details/MODEL.md": ("parameters", "processes_text"), "details/OPTIMUM.md": ("optimum", "starts_text", "start_states_text"),
         "details/FANO.md": ("fano_text", "interference_text"), "details/FIELD.md": ("field_text",)}
# the figures that take the place of tables (core.figures and core.pages): their numbers and image names
FIGURES = dict(processes=(12, "fig12_shifts"), starts=(13, "fig13_starts"), start_states=(14, "fig14_start_states"),
               truncation="figV1_truncation", routes="figV2_routes")
# the section on the optimum at high field (core.pages.highfield_block): the numbers of its tables and figures, and the names of its images
HIGH_NUMBERS = dict(table=4, cooling=8, scheme=9, fano=10, shifts=11)
HIGH_NAMES = dict(cooling="fig8_two_optima", scheme="fig9_highfield", fano="fig10_highfield_fano", shifts="fig11_highfield_shifts")


def optima_and_validations():
    """the optimum and the validation of every initial temperature computed, by its name"""
    have = [st for st in par.STARTS if os.path.exists(os.path.join(RESULTS, O.filename("optimum", st)))]
    return ({st: O.load(RESULTS, O.filename("optimum", st)) for st in have},
            {st: O.load(RESULTS, O.filename("validation", st)) for st in have})


def second_detuning(model):
    """the two-photon detuning (MHz) of the probe and the control on the second Lambda system relative to the clock one, at the field of
    the model"""
    Eg = lambda g: model.S.Eg[model.S.g[g]]
    return (Eg((2, 2)) - Eg((1, 0))) - (Eg((2, 1)) - Eg((1, -1)))


def field():
    """the field study, with the noise averages at another search only when they belong to the optimum at high field, the best of the
    searches recorded beside the optimum with a field above 10 G"""
    fd = O.load(RESULTS, "field.json")
    other = fd["noise"].get("other")
    high = [q for q in O.load(RESULTS, "optimum.json")["refinement"].get("other_searches", []) if abs(q["x"][6]) > 10.0]
    best = min(high, key=lambda q: q["n_10ms"], default=None)
    if other is not None and (best is None or abs(other["B_G"] - best["x"][6]) > 1e-9):
        fd["noise"].pop("other")
    return fd


def previous_fano():
    """the Fano profile of the clock Lambda system at the optimum of chapter 6, in the model of chapter 6"""
    import importlib.util
    spec = importlib.util.spec_from_file_location("run6", os.path.join(os.path.dirname(PREVIOUS), "run.py"))
    run6 = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(run6)
    return spectrum.of(run6.PROBLEM, run6.PROBLEM.settings(np.array(O.load(PREVIOUS, "optimum.json")["refinement"]["x"])))


def weights(o):
    """the populations of the two Lambda systems after 10 ms at the optimum o: those of the ground sublevels of each coherent block"""
    internal = o["internal_10ms"]
    return internal[0][0] + internal[0][1], internal[1][0] + internal[1][1]


def f1_path(s):
    """at the settings s: the detuning (MHz) of the control from |2,+1> -> |1',0>, and the two-photon coupling Omega_p Omega_c / D of the
    clock pair through |1',0> relative to that through |2',0>, with the detunings D of the control (Appendix B)"""
    tones, probe, control = s.tones(PROBLEM.model)
    c = {(j, g, e): (Om, D) for j, g, e, Om, D in PROBLEM.model.couplings(tones)}
    path = lambda e: c[(probe, d1.G1, e)][0] * c[(control, d1.G2, e)][0] / c[(control, d1.G2, e)][1]
    return c[(control, d1.G2, (1, 0))][1] / d1.TWO_PI, path((1, 0)) / path((2, 0))


def page_content():
    o = O.load(RESULTS, "optimum.json")
    PROBLEM.settings(np.array(o["refinement"]["x"]))                 # the model at the field of the optimum
    blocks, readme, vblocks, vvalues = pages.manifold_content(PROBLEM, RESULTS, PREVIOUS, CHAPTER, split=True)
    s = o["settings"]
    prev = O.load(PREVIOUS, "optimum.json")
    readme.update(B=pages.field_text(s["B_G"]), B_prev=pages.field_text(prev["settings"]["B_G"]), delta_prev=pages.signed(prev["settings"]["delta_kHz"], 1),
                  second="%.0f" % (1e3 * abs(second_detuning(PROBLEM.model))), hfs="%.2f" % constants.EXCITED_HFS_MHZ)
    f = spectrum.of(PROBLEM, PROBLEM.settings(np.array(o["refinement"]["x"])))
    r2, r1 = f.ratios()                                          # the coupling ratios of the paths through F' = 2 and F' = 1
    readme.update(r2=pages.signed(r2, 4).lstrip("+"), r1=pages.signed(r1, 4))
    detuning, coupling = f1_path(PROBLEM.settings(np.array(o["refinement"]["x"])))
    readme.update(f1_detuning="%.0f" % detuning, coupling_cut="%.1f" % (100 * abs(coupling)))
    x6 = np.array(O.load(PREVIOUS, "optimum.json")["refinement"]["x"])
    others = o["refinement"]["other_searches"]
    other = next(q for q in others if q["x"][4] > 0)            # the search with the shift f_A of the opposite sign
    high = min((q for q in others if abs(q["x"][6]) > 10.0), key=lambda q: q["n_10ms"])   # the search from chapter 6's optimum at high field
    readme.update(depth_closed=pages.sci(f.without_decay().cancellation()["depth"], 1),
                  depth_closed_prev=pages.depth_text(previous_fano().without_decay().cancellation()["depth"]),
                  red="%.3f" % f.metrics()["red"], red_prev_here="%.3f" % spectrum.of(PROBLEM, MF.previous_settings(PROBLEM, x6, chapter6())[0]).metrics()["red"],
                  aom_other=pages.signed(other["x"][4], 0), drive_other="%.0f" % (abs(other["x"][4]) / 2), n10_other=pages.nval(other["n_10ms"]),
                  other_factor=pages.factor(other["n_10ms"] / o["n_10ms"]), other_iterations="%d" % other["iterations"],
                  eps_other=pages.signed(other["x"][2], 0), deff_other=pages.signed(other["x"][3], 0),
                  deff_gap="%.1f" % (o["omega_z_kHz"] - other["x"][3]), omega_z="%.2f" % o["omega_z_kHz"],
                  hf_B=pages.field_text(high["x"][6]), hf_n10=pages.nval(high["n_10ms"]), hf_factor=pages.factor(high["n_10ms"] / o["n_10ms"]),
                  hf_iterations="%d" % high["iterations"], B_range="%g" % PROBLEM.B_RANGE_G)
    # the searches of the opposite sign end on the bounds of epsilon and delta_eff, which the text names
    assert abs(other["x"][2] - PROBLEM.lower[2]) < 1e-9 and abs(other["x"][3] - PROBLEM.upper[3]) < 1e-9, other["x"]
    p6 = chapter6()                                              # the probe that the coordinates of chapter 6 place in each model
    probe = lambda p: (lambda t: t[0][t[1]].f_MHz)(p.settings(x6).tones(p.model))
    readme.update(delta_shift="%.0f" % (1e3 * (probe(p6) - probe(PROBLEM))))
    # the map (its grid and its lowest stationary <n>) and the times of the axial populations of Fig. 7.4b
    m = O.load(RESULTS, "map.json")
    low = min(m["points"], key=lambda p: p["n_ss"])
    times = ["%g" % (1e-3 * t) for t in o["dynamics_times_us"]]
    readme.update(map_grid="%d × %d" % (len(m["detunings"]), len(m["ratios"])), ss_low=pages.nval(low["n_ss"]), ss_low_ratio="%.4f" % low["ratio"],
                  dynamics_times=", ".join(times[:-1]) + " and " + times[-1])
    f2 = spectrum.d1(PROBLEM, PROBLEM.settings(np.array(o["refinement"]["x"])), 1)
    blocks.update(pages.interference_block(f, f2, weights(o), CHAPTER, 6, "fig6_interference", paths=True, split=True))
    # the figures in place of the tables of the light shifts, of the optima of the initial temperatures and of the validation
    blocks.update(pages.processes_block(pages.clock_processes(PROBLEM, o), CHAPTER, *FIGURES["processes"]))
    if os.path.exists(os.path.join(RESULTS, "far.json")):        # the couplings to the other ground hyperfine level (run.py far)
        PROBLEM.settings(np.array(o["refinement"]["x"]))
        blocks["far"] = pages.far_block(PROBLEM, RESULTS, CHAPTER, FIGURES["processes"][0])
    optima, validations = optima_and_validations()
    blocks.update(pages.starts_block(optima, CHAPTER, *FIGURES["starts"], high=os.path.exists(os.path.join(RESULTS, "optimum_highfield.json"))))
    convergence, bounds = pages.convergence_blocks(optima, validations, CHAPTER, FIGURES["truncation"], FIGURES["routes"])
    vblocks.update(convergence)
    vvalues.update(bounds)
    if os.path.exists(os.path.join(RESULTS, "start_states.json")):
        st = O.load(RESULTS, "start_states.json")
        blocks.update(pages.start_states_block(st, CHAPTER, *FIGURES["start_states"]))
        ch = pages.start_state_changes(st)
        readme.update(start_low=pages.signed(min(ch.values()), 0), start_high=pages.signed(max(ch.values()), 0))
    PROBLEM.settings(np.array(o["refinement"]["x"]))
    if os.path.exists(os.path.join(RESULTS, "field.json")):
        blocks.update(pages.field_block(field(), f, par.CLOCK_FIELD_G, CHAPTER, 7, "fig7_field", split=True, table=False, f2=f2))
        # the rms of a quasi-static field noise that doubles <n> after 10 ms with the tones held, here and in chapter 6, and the largest
        # relative difference between the two chapters
        # the isotropic noise only where both field studies carry the coherent model of a tilted field (core.pages.tilt_coherent)
        doubling, studies = {}, (("", RESULTS, o["n_10ms"]), ("_prev", PREVIOUS, prev["n_10ms"]))
        kinds = ("isotropic", "axial") if all(pages.tilt_coherent(O.load(r, "field.json")) for _, r, _ in studies) else ("axial",)
        for key, results, n0 in studies:
            fd = O.load(results, "field.json")
            for kind in kinds:
                doubling[kind + key] = pages.noise_doubling(fd, n0, kind)
        change = pages.up(100 * max(abs(doubling[k] / doubling[k + "_prev"] - 1) for k in kinds), 0)
        link6 = "[chapter 6](../../06_second_dark_state/README.md)"
        if "isotropic" in kinds:
            tilted = O.load(RESULTS, "field.json")["tilted"]
            readme["doubling_text"] = ("With the tones held at their frequencies at the optimum, ⟨n⟩ after 10 ms doubles under a quasi-static field "
                                       "noise of %.1f mG rms in each Cartesian component or %.1f mG rms along the axis. In %s the values are %.1f "
                                       "and %.1f mG. The paths through F′ = 1 thus change the tolerance to field noise by less than %s percent. "
                                       "These tolerances are model estimates. With a field across the fiber the model keeps the axial emission "
                                       "pattern and computes %d axial levels. The result is scaled by the ratio of the results with %d and %d "
                                       "levels at zero tilt "
                                       "([Known limitations](../../../docs/LIMITATIONS.md#effects-omitted-from-the-cooling-models))."
                                       % (doubling["isotropic"], doubling["axial"], link6, doubling["isotropic_prev"], doubling["axial_prev"],
                                          change, tilted["levels"], tilted["N"], tilted["levels"]))
        else:
            readme["doubling_text"] = ("With the tones held at their frequencies at the optimum, ⟨n⟩ after 10 ms doubles under a quasi-static field "
                                       "noise of %.1f mG rms along the axis, against %.1f mG in %s: the paths through F′ = 1 change the tolerance "
                                       "to field noise along the axis by less than %s percent." % (doubling["axial"], doubling["axial_prev"], link6,
                                                                                                   change))
    if os.path.exists(os.path.join(RESULTS, "optimum_highfield.json")):
        blocks.update(pages.highfield_block(PROBLEM, RESULTS, CHAPTER, HIGH_NUMBERS, HIGH_NAMES,
                                            "that begins at the optimum at high field of chapter 6, within ±%g G," % PROBLEM.B_RANGE_G))
    PROBLEM.settings(np.array(o["refinement"]["x"]))
    readme["annotations"] = pages.annotation_caption(HERE, list(PAGES), "fig1_scheme", CLAUSES)
    blocks["far_note"] = pages.far_note(PROBLEM, RESULTS, CHAPTER)      # the couplings the scheme lists and does not draw
    content = {page: ({name: blocks[name] for name in names if name in blocks}, readme) for page, names in PAGES.items()}
    if os.path.exists(os.path.join(RESULTS, "refined_field.json")):         # the field and delta_eff refined (run.py refine)
        vvalues.update(pages.refine_values(RESULTS))
    content["details/VALIDATION.md"] = (vblocks, vvalues)
    content = pages.form_content(HERE, content, PROBLEM, RESULTS, PREVIOUS, CHAPTER)        # navigation, result, contents
    PROBLEM.settings(np.array(o["refinement"]["x"]))
    return pages.restrict(HERE, content)


if __name__ == "__main__":
    figures.manifold_figures(PROBLEM, RESULTS, IMAGES, previous=("optimum of chapter 6", os.path.join(PREVIOUS, "optimum.json")),
                             table_apart=True, annotations=ANNOTATIONS)
    o = O.load(RESULTS, "optimum.json")
    s = PROBLEM.settings(np.array(o["refinement"]["x"]))
    figures.interference_figure(spectrum.d1(PROBLEM, s, 0), spectrum.d1(PROBLEM, s, 1), weights(o), IMAGES,
                                [os.path.join(RESULTS, "optimum.json")], "fig6_interference", paths=True)
    if os.path.exists(os.path.join(RESULTS, "field.json")):
        figures.field_figure(field(), par.CLOCK_FIELD_G, IMAGES, [os.path.join(RESULTS, "field.json")], "fig7_field")
    path = lambda name: os.path.join(RESULTS, name)
    figures.processes_figure(pages.clock_processes(PROBLEM, o), IMAGES, [path("optimum.json")], FIGURES["processes"][1])
    optima, validations = optima_and_validations()
    transfer = O.load(RESULTS, "transfer.json") if os.path.exists(path("transfer.json")) else None
    high = O.load(RESULTS, "optimum_highfield.json") if os.path.exists(path("optimum_highfield.json")) else None
    figures.starts_figure(optima, transfer, IMAGES, [path(O.filename("optimum", st)) for st in optima] +
                          ([path("transfer.json")] if transfer else []) + ([path("optimum_highfield.json")] if high else []),
                          FIGURES["starts"][1], high=high)
    if os.path.exists(path("start_states.json")):
        figures.start_states_figure(O.load(RESULTS, "start_states.json"), IMAGES, [path("start_states.json")], FIGURES["start_states"][1])
    sources = [path(O.filename(kind, st)) for st in optima for kind in ("optimum", "validation")]
    figures.truncation_figure(optima, validations, IMAGES, sources, FIGURES["truncation"])
    figures.routes_figure(optima, validations, IMAGES, sources, FIGURES["routes"])
    if os.path.exists(os.path.join(RESULTS, "optimum_highfield.json")):
        figures.highfield_figures(PROBLEM, RESULTS, IMAGES, HIGH_NAMES)
    pages.sync_all(HERE, page_content())
    print("figures and pages written")
