# The images of the guided light before and after the fringe filter

[← The apparatus and the guided mode](../../../docs/APPARATUS.md#guided-mode-imaging)

Left, each image as recorded. Right, the same image after the fringe filter of [`tools/fringe_filter.py`](../../../tools/fringe_filter.py) (method local). A reflecting surface in front of the sensor superimposes interference fringes on the coherent 1064 nm light. The filter estimates the fringes at each of their wave vectors. It uses the image divided by its smooth envelope, with an amplitude and a phase that vary slowly across the image. It divides the image by the fringes. Where the scene itself puts as much power beside a wave vector as at it, the filter removes nothing. Examples are a dust ring and the edge of the light. The rings of the dust specks therefore stay. The file `*_peaks.json` beside each image lists the following.

- The wave vectors removed, in cycles per pixel.
- Those of the second pass, which catches what a drift of the fringes moved out of the first bands.
- The width of each band.
- The settings that repeat the filtering exactly.

These are the two images of Fig. 3 of [The apparatus and the guided mode](../../../docs/APPARATUS.md#guided-mode-imaging).

<p><img src="guided_mode_in_core.png" alt="Before the fringe filter" width="45%"> <img src="../guided_mode_in_core.png" alt="After the fringe filter" width="45%"></p>

*__Fig. 3, top. 1064 nm light guided in the hollow core, with the kagome region lit around it__, in the false colors of the camera. This image is Fig. 2a of [the apparatus](../../../docs/APPARATUS.md#the-guided-mode).*

<p><img src="guided_mode_closeup.jpg" alt="Before the fringe filter" width="45%"> <img src="../guided_mode_closeup.jpg" alt="After the fringe filter" width="45%"></p>

*__Fig. 3, bottom. A closer image of the guided light.__*

## The face of the test fiber

`test_fiber_core_flir.png` is a photograph of the face of the test fiber taken with the FLIR camera. The light in the core is the 1064 nm light guided by the fiber. The kagome region around it is lit by an LED whose light reaches the face at 20 degrees. The processed image ([`../test_fiber_core_flir.png`](../test_fiber_core_flir.png)) comes from `python tools/fiber_figures.py test-fiber` in four steps. Each step is recorded with its numbers in `test_fiber_core_flir_processing.json`.

| Step | What is done |
|---|---|
| 1 | The fringe filter removes the grid of the camera's fringes within the core, where the coherent light is. The grid has three wave vectors with periods of 30 to 44 pixels, which do not form a lattice of two generators. A fourth that a further pass finds beside them is removed too. The removal continues until no wave vector stands five times above the local level of the spectrum. The strongest falls from 24 to 4.9 times that level and the others to 1.7 to 2.3 times. Away from the core the LED light carries no fringes, and none stands more than 3.1 times above it. The walls and the cells outside the core are thus left exactly as they were |
| 2 | The noise is reduced by an edge-preserving (bilateral) filter of the square root of the counts, in which the shot noise of the camera is nearly the same at every level. Each pixel becomes the mean of its neighbors within 2 pixels, weighted by a Gaussian of 0.7 pixel in distance and of 1.5 times the noise in level. The noise falls from 1.3 to 0.85 counts. The contrast of the rings around four dust specks keeps 91 to 96 percent of its value |
| 3 | The uneven illumination by the LED is divided out. A plane is fitted to the logarithm of the image beyond the core, where the LED alone lights the face. It changes the brightness by a factor of 0.75 to 1.37 across the frame and by 1 at the center of the core. The brightness of the walls then varies by 13 percent across the frame, against 23 percent before |
| 4 | A linear contrast stretch maps the 0.5th and the 99.9th percentiles of the result to black and white |

No step retouches the image. The dust specks, their rings and the scratches stay. The scale is 9.50 pixels per µm to within 2.5 percent. The scale and the center of the core are in [`../calibration.json`](../calibration.json). They come from the circle through the six nearest apices of the core, 49 µm across. The processed image is Fig. 5b of [The apparatus and the guided mode](../../../docs/APPARATUS.md#independent-imaging-of-the-test-fiber). Over the widest crop centered on the core and in false colors, it is Fig. 2b of the same page.

<p><img src="test_fiber_core_flir.png" alt="The face of the test fiber as recorded" width="45%"> <img src="../test_fiber_core_flir.png" alt="The face of the test fiber after processing" width="45%"></p>
