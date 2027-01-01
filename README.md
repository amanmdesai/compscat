# CompScat
[![License](https://img.shields.io/github/license/amanmdesai/compscat)](https://github.com/amanmdesai/compscat/blob/master/LICENSE)
[![Python package](https://github.com/amanmdesai/compscat/actions/workflows/test.yaml/badge.svg?branch=master)](https://github.com/amanmdesai/compscat/actions/workflows/test.yaml)
[![GH Pages](https://github.com/amanmdesai/compscat/actions/workflows/pages/pages-build-deployment/badge.svg?branch=master)](https://amanmdesai.github.io/compscat/)
[![PyPI Package latest release](https://img.shields.io/pypi/v/compscat.svg)](https://pypi.python.org/pypi/compscat)
[![Supported versions](https://img.shields.io/pypi/pyversions/compscat.svg)](https://pypi.python.org/pypi/compscat)
[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.7096017.svg)](https://doi.org/10.5281/zenodo.7096017)
[![JBI](https://img.shields.io/badge/Journal_of_Brief_Ideas-10.5281/zenodo.8260067-red.svg)](https://beta.briefideas.org/ideas/d923d6ecd55209cc8bf28a03f08d3b5c)

## Author

Aman Desai

##  Description

Monte Carlo simulation of fixed-target Compton scattering. The study has been compared with Madgraph5amc_NLO MC event generator. The full analysis can be found here [Link](https://github.com/amanmdesai/compscat/tree/master/analysis). The analysis is currently done in C++ (ROOT Framework). To analyse the Madgraph LHE file, an LHE reader deverloped [here](https://github.com/amanmdesai/LHE-Reader) is used.

## Physics

Representative Feynman diagrams for compton scattering
<p align="center">
<img alt="compton-feynman diagram 2" src="https://raw.githubusercontent.com/amanmdesai/compscat/master/analysis/images/compton.png" width="200"/>
<img alt="compton-feynman diagram 2" src="https://raw.githubusercontent.com/amanmdesai/compscat/master/analysis/images/compton2.png" width="200"/>
</p>


## Validation of CompScat

The following plots compare the final states for CompScat with the Madgraph5amc_NLO final states.

### Cross section

Evaluated using $10^6$ phase points with CompScat and using the Madgraph file as given in analysis folder.

Plot showing the cross section versus energy (with error bars):
<p align="center">
<img alt="xsec_vs_energy" src="https://raw.githubusercontent.com/amanmdesai/compscat/master/analysis/images/xsec_vs_energy.jpg" width="350"/>
</p>


| Initial Photon Energy | CompScat $\sigma$ (milibarn) | Madgraph $\sigma$ (milibarn)|
| ----------------------| --------- | ------|
|  50 MeV  | 14.638 $\pm$ 0.046  |  14.558 $\pm$ 0.035  |
| 100 MeV  |  8.174 $\pm$ 0.033  |  8.227 $\pm$ 0.026   |
| 200 MeV  |  4.515 $\pm$ 0.024  |  4.553 $\pm$ 0.018   |
| 300 MeV  |  3.197 $\pm$ 0.019  |  3.207 $\pm$ 0.0076  |
| 400 MeV  |  2.499 $\pm$ 0.017  |  2.491 $\pm$ 0.0048  |
| 500 MeV  |  2.068 $\pm$ 0.015  |  2.060 $\pm$ 0.0041  |

Both use $\alpha = 1/137.036$. The MadGraph values were generated with $\alpha = 1/132.507$ and rescaled by $\alpha^2$.

In the following, the initial photon energy is set to 0.1 GeV (electron is at rest).

### Photon final state kinematics

<p align="center">
<img src="https://raw.githubusercontent.com/amanmdesai/compscat/master/analysis/images/photon_energy.png" width="250" title="photon_energy" />
<img src="https://raw.githubusercontent.com/amanmdesai/compscat/master/analysis/images/photon_px.png" width="250" title="photon_px"/>
</p>

<p align="center">
<img src="https://raw.githubusercontent.com/amanmdesai/compscat/master/analysis/images/photon_py.png" width="250" title="photon_py"/>
<img src="https://raw.githubusercontent.com/amanmdesai/compscat/master/analysis/images/photon_pz.png" width="250" title="photon_pz"/>
</p>



### Electron final state kinematics

<p align="center">
<img src="https://raw.githubusercontent.com/amanmdesai/compscat/master/analysis/images/electron_energy.png" width="250" title="photon_energy">
<img src="https://raw.githubusercontent.com/amanmdesai/compscat/master/analysis/images/electron_px.png" width="250" title="photon_px">
</p>

<p align="center">
<img src="https://raw.githubusercontent.com/amanmdesai/compscat/master/analysis/images/electron_py.png" width="250" title="photon_py">
<img src="https://raw.githubusercontent.com/amanmdesai/compscat/master/analysis/images/electron_pz.png" width="250" title="photon_pz">
</p>


## Installation

Requires Python 3.11 or newer.

```bash
pip install compscat                                          # latest release
pip install git+https://github.com/amanmdesai/compscat.git    # latest from GitHub
```

If your system Python is older, [uv](https://docs.astral.sh/uv/) downloads a suitable one for you:

```bash
uv venv --python 3.13
source .venv/bin/activate
uv pip install git+https://github.com/amanmdesai/compscat.git
```

With conda (includes ROOT, needed for the analysis):

```bash
git clone https://github.com/amanmdesai/compscat.git
cd compscat
conda env create -f environment.yml
conda activate compscat-binder
```

## Command line

Generate 10000 events into `MC_compton.root`, for a photon energy given in MeV:

```bash
compscat --energy 100
```

## Run the generator!

Description of the example in notebooks:

To import the library use
```python
from compscat import CrossSection, SaveEvent,constants,PlotData
```

and then set the energy of the incoming photon in GeV:

```python
E = 0.1
```

The step below is the crucial step as the Cross Section is evaluated here. Only the energy is passed as an argument.
```python
w_sum, w_square, w_max = CrossSection(
    E / constants.m
).integrate_xsec()
```

The script below will generate the events according to the w_max obtained above and Energy specified by the user. Moreover, the below class will also save the events (either as root or in a csv file). To save in root format use:

```python
SaveEvent(10000, w_max, E).to_root()
```
else to save them in a csv file use:
```python
SaveEvent(10000, w_max, E).to_csv()
```
Pass `seed=...` to `SaveEvent` or `integrate_xsec` to get reproducible results.
Finally the scripts below will plot the data and store it as png. If you have saved the events in a root format use:
```python
PlotData.file("MC_compton.root")
```
else if you are using csv file, use:
```python
PlotData.file("MC_compton.csv")
```

## Detector effects

Energy and angular resolution can be applied separately to the photon and the electron. The energy resolution is $\sigma_E/E = a/\sqrt{E} \oplus b \oplus c/E$, with $E$ the kinetic energy in GeV, and `theta` and `phi` are in radians. The values below are only an example.

```python
from compscat import Resolution

photon = Resolution(a=0.03, b=0.01, c=0.001, theta=0.005, phi=0.005)
electron = Resolution(a=0.05, b=0.02, theta=0.02, phi=0.02)

SaveEvent(10000, w_max, E, photon=photon, electron=electron).to_root()
```

The output then holds the true values and the smeared ones, in columns ending in `_Reco`. To smear the arrays from `GENEvents` directly, use `smear_events(events, photon, electron)`.

## Tutorials

* [test-compscat.ipynb](notebooks/test-compscat.ipynb): generate events, check them against theory and save them.
* [cross-section.ipynb](notebooks/cross-section.ipynb): the Klein-Nishina cross section, Monte Carlo integration and comparison with MadGraph.

To run them:

```bash
git clone https://github.com/amanmdesai/compscat.git
cd compscat
python3 -m venv .venv
source .venv/bin/activate
pip install ".[tutorial]"
jupyter lab notebooks
```

## Exercises

* Evaluate the cross section of compton scattering using the `CrossSection` module for different initial photon energies. Plot the same.

* Study the final states at different energies and plot them on the same plot.

* Find the angles $\phi$ and $\theta$ of scattering.

* Make a 2D plot of the energy of photon/electron with the angle of scattering ( $\phi$ and $\theta$).


## Acknowledgements

We would like to thank Dr. Olivier Mattelaer (UCLouvain, Belgium), whose suggestion on applying cuts in the Madgraph configuration file was helpful in validation of the final states predicted by the CompScat package. We are grateful to Dr. Kilian Lieret (Princeton University, USA), whose suggestion to me about pre-commit config/python packaging (cookiecutter) was helpful in the overall formatting/structuring of the python package.

## References

1. For physics involved in the calculation, see for example, _Introduction to Elementary Particles_, David Griffiths.
2. For monte carlo techniques: _Statistical data analysis_, Glen Cowan, 1998.
3. For the equations used by the simulator see for example,
[Link](http://www.personal.soton.ac.uk/ab1u06/teaching/qft/qft1/christmas_problems/2014/XmasProb_DMillar.pdf)
4. Also see: Papaefstathiou, A. How-to: write a parton-level Monte Carlo particle physics event generator. Eur. Phys. J. Plus 135, 497 (2020).
5. Alwall, J. and others, The automated computation of tree-level and next-to-leading order differential cross sections, and their matching to parton shower simulations.
