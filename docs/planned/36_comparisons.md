# 36. Comparison with free space and with other fiber experiments

[← All chapters](../../README.md#chapters) · [Index](../INDEX.md) · [Planned chapters](README.md)

**Research objective.** How do the predictions of this design compare with EIT cooling in free space, and with the cooling achieved so far with atoms inside hollow-core fibers? Where does the fiber cost? Where does the design add to what exists? Which measurement would establish it?

**Physical model.** EIT cooling was first demonstrated with a trapped ion. It has since cooled long strings of ions ([Sect. T.1 of the theory](../../theory/two_level_atom.md#t1-motivation)). It was also proposed for trapped neutral atoms [1]. In a standing-wave dipole trap it brought small ensembles of Cs atoms to an axial ground-state population of 0.78 [2]. It has since cooled neutral atoms in optical lattices [3–5]. In free space the beams cross at any angle. Their wave-vector difference can then project on every axis of the trap, as in the experiment with a trapped ion [1]. A beam perpendicular to the field carries π light, and the beams are much larger than the cloud. In a hollow-core fiber the beams are only co- or counter-propagating ([Sect. T.8](../../theory/motion.md#t8-the-coupling-of-the-dark-state-to-the-motion)). Their polarization is transverse to the axis ([Sect. T.17](../../theory/d1_line.md#t17-light-along-the-fiber-and-its-selection-rules)). The cooling light and the lattice share the profile of the guided mode ([chapter 8](../../chapters/08_cloud/README.md#the-dressed-states-across-the-core)). The radial motion is not cooled ([Sect. T.9](../../theory/motion.md#t9-axial-selectivity-of-the-cooling-force)). The cost of the shared profile is already visible. ⟨n⟩ after 10 ms of the cloud is several times that of one atom on the axis. Inside hollow-core fibers, atoms have been held in a lattice for Lamb–Dicke spectroscopy toward a fiber-based lattice clock [6]. That work also applied laser cooling during the transport. Doppler and sideband cooling on the 689 nm line of ⁸⁸Sr then resettled the atoms into the lattice inside the fiber. Atoms in the fiber have also been used for atom interferometry [7]. Raman sideband cooling brought their axial motion to ⟨n⟩ = 0.25 [8], and gray molasses with delta-kick cooling their radial motion to about 1 µK [9]. Near an optical nanofiber EIT cooling with guided light lengthened the storage of trapped Cs atoms [10].

**Numerical protocol.** Three comparisons follow, each from the results of Parts IV to VI:

| Comparison | Content |
| --- | --- |
| First | The model of the cloud with every beam much larger than the cloud. This is the limit of free space along one axis. It isolates the cost of the guided mode, and the flat profiles of Part VI approach it. |
| Second | The experiments in fibers. The temperatures, trap frequencies and times that each reports are converted to ⟨n⟩ through the thermal distribution of the bound levels at its own trap frequency. The conversion is stated for each. |
| Third | The hardware that each method needs: lasers, modulators, fields and powers. |

One table gathers ⟨n⟩ or the temperature, the cooling time, the survival and the hardware. It covers the published results and this design. Each conversion is recomputed from the parameters of its own paper, and the free-space limit must approach the result for one atom on the axis at the same depth.

**Experimental decision.** What the first measurement must show to establish ground-state cooling inside the fiber. It needs a sideband asymmetry that gives ⟨n⟩ well below one. It also needs the survival, which with the initial occupations bounds the effect of losing hot atoms ([Measurements](../MEASUREMENT.md#selective-loss-and-the-axial-occupation)). The chapter also states what the fiber costs against free space, which guides the design of the next apparatus. It needs no change of the present one.

## References

1. F. Schmidt-Kaler, J. Eschner, G. Morigi, C. F. Roos, D. Leibfried, A. Mundt, and R. Blatt, Appl. Phys. B **73**, 807 (2001).
2. T. Kampschulte, W. Alt, S. Manz, M. Martinez-Dorantes, R. Reimann, S. Yoon, D. Meschede, M. Bienert, and G. Morigi, Phys. Rev. A **89**, 033404 (2014).
3. E. Haller, J. Hudson, A. Kelly, D. A. Cotta, B. Peaudecerf, G. D. Bruce, and S. Kuhr, Nat. Phys. **11**, 738 (2015).
4. C. Huang, S. Chai, and S.-Y. Lan, Phys. Rev. A **103**, 013305 (2021).
5. M. Xin, W. S. Leong, Z. Chen, Y. Wang, and S.-Y. Lan, Nat. Phys. **21**, 63 (2025).
6. S. Okaba, T. Takano, F. Benabid, T. Bradley, L. Vincetti, Z. Maizelis, V. Yampol'skii, F. Nori, and H. Katori, Nat. Commun. **5**, 4096 (2014).
7. M. Xin, W. S. Leong, Z. Chen, and S.-Y. Lan, Sci. Adv. **4**, e1701723 (2018).
8. W. S. Leong, M. Xin, Z. Chen, S. Chai, Y. Wang, and S.-Y. Lan, Nat. Commun. **11**, 5295 (2020).
9. Y. Wang, S. Chai, T. Billotte, Z. Chen, M. Xin, W. S. Leong, F. Amrani, B. Debord, F. Benabid, and S.-Y. Lan, Phys. Rev. Research **4**, L022058 (2022).
10. L. Pache, A. Glicenstein, P. Schneeweiss, J. Volz, A. Rauschenbeutel, and R. Pennetta, PRX Quantum **7**, 043010 (2026).
