# Optima of the chapters

[← README](../README.md) · [Index](INDEX.md)

Each chapter adds one physical effect or one change of the apparatus to the model and optimizes the settings again. Fig. 1 shows what this changes in the mean axial occupation ⟨n⟩ after 10 ms of cooling. An open square gives ⟨n⟩ at the optimum of the previous chapter in the model of this chapter. The filled circle gives it at the chapter's own optimum. The arrow between them is the gain from optimizing again. The step from a filled circle to the next open square is the cost of the refinement at fixed settings.

![⟨n⟩ after 10 ms through the chapters](../images/headline.png)

*__Fig. 1. Axial occupation before and after reoptimization.__ ⟨n⟩ at the optimum of each chapter (filled circles) and at the previous optimum evaluated in the current model (open squares).*

Up to chapter 7 one atom sits on the fiber axis. Chapter 7 is its full model. Chapters 8 to 10 give means over the cloud. The search of chapter 10 kept the settings of chapter 9.

## Optimal settings through the chapters

The settings move with each refinement (Fig. 2). Once the second dark resonance enters in chapter 6, the optimal field leaves the clock field of <!--v:clock_field3-->3.229<!--/v--> G that chapter 5 holds. It moves to <!--v:track_B_low-->52<!--/v--> to <!--v:track_B_high-->59<!--/v--> mG along the axis. This shifts the two-photon resonance of the second Λ system. Its narrow resonance then lies on the red sideband, like that of the clock pair. The back-reflection reaches its upper bound R = <!--v:R_max-->0.5<!--/v--> in every chapter that optimizes it (chapters <!--v:track_R-->4 to 9<!--/v-->). Chapter 10 holds it there together with the acousto-optic frequency shift. A lower initial temperature moves the optimum to a larger detuning and a weaker probe in every chapter where it is computed. The optimum at high field keeps nearly the detuning and the Rabi frequencies of the optimum near zero field. It moves the frequencies of the two modulators.

![The optimal settings from chapter to chapter](../images/tracking.png)

*__Fig. 2. The optimal settings from chapter to chapter.__ Circles joined by a line give the optimum of each chapter from 200/30 µK. Triangles pointing down and up give those from 100/15 and 400/60 µK, joined by dotted and dash-dotted lines. Diamonds joined by a dashed line give the optimum at high field. Chapters 8 to 10 are optimized from 200/30 µK only. (a) The detuning of the control. (b) The Rabi frequencies of the control and the probe. (c) The two-photon detunings of the tones and between the light-shifted clock states. (d) The magnetic field along the fiber axis. (e) The frequency and (f) the index of the electro-optic modulator. (g) The forward power at the atoms. (h) The shift f_A of the acousto-optic modulator. The backward beam passes it twice in the order −1. Its drive frequency −f_A/2 is on the right axis. Open markers are settings a chapter holds: the field of chapters 3 to 5 and the acousto-optic frequency shift of chapter 10. The back-reflection is at its bound in every chapter from 4 on and is not drawn.*

## Worth of each model

Every chapter from the fourth on ends with settings that one laser, one EOM and one AOM can make. Each model leaves something out, so that the ⟨n⟩ it predicts is not the one that the atoms would reach. Fig. 3 follows the settings of each chapter in the most complete model of the study, the quantum trajectories of chapter 10. All the clouds hold the same atoms with the same random numbers. Chapters 1 to 3 choose their tones without the constraint of one laser and are left out.

![The mean occupation that each model predicts and that its settings reach in the quantum trajectories, and the time of each search](../images/worth.png)

*__Fig. 3. The worth of each model.__ (a) ⟨n⟩ after 10 ms that the model of each chapter predicts at its own optimum (open squares), and ⟨n⟩ of the moving cloud at the same settings (filled circles). (b) The computing time of the search of each chapter on ten cores.*

Only the models that move the atoms find the right settings. The optimum of chapter 7, for one atom on the axis, takes the cloud to ⟨n⟩ = <!--v:worth_axis_n-->(16.2 ± 0.9) × 10⁻²<!--/v-->. That is <!--v:worth_axis-->10.4<!--/v--> ± <!--v:worth_axis_err-->1.1<!--/v--> times the value at the settings of chapter 10, and <!--v:worth_axis_factor-->31<!--/v--> times what the model of chapter 7 predicts. The settings of chapters 4 and 5, which leave out the second Λ system, end <!--v:worth_early-->6 to 19<!--/v--> times higher. The frozen cloud of chapter 8 finds settings that give <!--v:worth_frozen_n-->(5.37 ± 0.27) × 10⁻²<!--/v-->, and predicts <!--v:worth_frozen-->1.9<!--/v--> times more, since its atoms never leave the edge of the core. The orbits of chapter 9 reach the settings of chapter 10 in a shorter search.

## Frozen, orbit-averaged and trajectory models

Chapters 8 to 10 cool the same atoms in three descriptions. Chapter 8 freezes them at thermal radial positions, while a real atom crosses the core tens of times in 10 ms. Chapter 9 moves each atom on its orbit under the radial force of its axial levels. At every instant the atom cools as an atom at rest at its present position would. Chapter 10 follows the whole state of each atom, trajectory by trajectory, with the transverse recoil of the photons.

Frozen across the core, the cloud reaches ⟨n⟩ = <!--v:c8_prev-->1.1<!--/v--> at the settings of one atom on the axis and <!--v:c8_n10-->1.0 × 10⁻¹<!--/v--> at its own optimum. With the radial motion it cools to <!--v:c9_n10-->2.9 × 10⁻²<!--/v-->. The quantum trajectories give <!--v:c10_n10-->1.8 × 10⁻²<!--/v--> at the same settings, with a standard error of <!--v:c10_sem-->2<!--/v--> percent. Tests of the numerical parameters change this value by at most <!--v:c10_change_max-->1.7<!--/v--> percent ([validation](../chapters/10_trajectories/VALIDATION.md#numerical-parameters)). The description of chapter 9 lies <!--v:c10_qs-->68 percent above<!--/v--> them ([the comparison](../chapters/10_trajectories/README.md#validation-of-the-quasi-static-approximation)). Chapter 9 leaves out the state that each atom carries from one place to the next and the loss of atoms that enter shallower sites.
