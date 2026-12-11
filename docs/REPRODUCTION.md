# Reproduction

[← README](../README.md) · [Start here](../START_HERE.md) · [Index](../INDEX.md)

The code requires Python 3.12 and the packages in [`requirements.txt`](../requirements.txt).

```bash
python3.12 -m venv .venv
```

```bash
.venv/bin/pip install -r requirements.txt
```

```bash
.venv/bin/python run_checks.py
```

[`run_checks.py`](../run_checks.py) runs the tests of the shared code in [`core/`](../core), the self-tests of the tools in [`tools/`](../tools) and the checks of every chapter. It prints one line per check. `run_checks.py core` or `run_checks.py 01` restricts it to the shared code and the tools, or to one chapter. Every chapter stores its results in `results/`. Its checks therefore take 1 to 127 s on the continuous integration of the repository. The whole suite takes about 11 to 25 min. The checks of chapters 1 to 9 recompute ⟨n⟩ at the stored optimum. The full computation takes hours. To recompute a chapter:

```bash
cd 01_three_level && ../.venv/bin/python run.py && ../.venv/bin/python plots.py && ../.venv/bin/python checks.py
```

| chapter | computation | processes | memory per process |
|---|---|---|---|
| 0 | a few seconds | 1 | 0.1 GB |
| 1 | about 80 minutes | 8 | below 0.6 GB |
| 2 | about 25 minutes | 8 | below 0.2 GB |
| 3 | about four hours | 6 | below 0.2 GB |
| 4, 5 | about six hours each | 6 to 12 | below 0.2 GB |
| 6 | about seven hours, one of them for the field study | 14 | below 0.3 GB |
| 7 | about six hours, one of them for the field study | 14 | below 0.5 GB |
| 8 | about sixteen hours for the default initial temperature | 1 to 6 | below 0.5 GB |
| 9 | about seven hours for the default initial temperature | 4 to 8 | below 0.5 GB |
| 10 | about eight hours for the default initial temperature | 8 | below 0.8 GB |

`RUN_WORKERS` sets the number of processes (default 8). The compass search evaluates 2d points in each iteration, for d coordinates ([Start here](../START_HERE.md#optimization-method)). Set `RUN_WORKERS` at or above 2d and above the number of cores. On a processor with performance and efficiency cores the processes then share all cores, and the fast ones complete more evaluations. Each `run.py` lists its stages in its docstring. Without arguments it runs them in the order that produced the stored results. A single stage runs as `python run.py optimum:hotter`. The linear algebra must use one thread per process. `run.py` enforces this through `OPENBLAS_NUM_THREADS`, `OMP_NUM_THREADS` and `VECLIB_MAXIMUM_THREADS`. The figures and the generated numbers of the README and of the pages in `docs/` come from the stored results through [`core/figures.py`](../core/figures.py) and [`core/pages.py`](../core/pages.py). The functions of the shared figures are `concept_figure`, `headline_figure`, `tracking_figure` and `setup_figure`. Every chapter's `plots.py` runs the page generator after drawing its own figures. The figures of the fiber photographs come from [`tools/fiber_figures.py`](../tools/fiber_figures.py), and the fringe filter of the photographs is [`tools/fringe_filter.py`](../tools/fringe_filter.py).

The modeling choices are in [`config.py`](../config.py). They range from the lattice power to the limits of the modulators. They may be changed to explore another configuration. The chapters must then be recomputed. Physical constants and atomic data are in [`core/constants.py`](../core/constants.py), each with its source. They are not meant to be edited. [Appendix 3F](../03_d1_manifold/APPENDIX.md#f-atomic-data) lists the atomic data with their uncertainties and primary sources, most of them through Steck's compilation [1].

## References

1. D. A. Steck, *Rubidium 87 D Line Data*, revision 2.3.4 (2025), [steck.us/alkalidata](https://steck.us/alkalidata).
