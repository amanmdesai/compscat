"""
Copyright (c) 2022-2023 Aman Desai. All rights reserved.

"""

import numpy as np

import compscat.constants
from compscat.cross_section import CrossSection

BATCH = 100_000


class GENEvents:
    """Unweighted Compton events: photon of energy E (GeV) moving along -z."""

    def __init__(self, Nevent: int, w_max: float, E: float, seed: int | None = None):
        self.delta = compscat.constants.delta
        self.m = compscat.constants.m

        self.Nevent = Nevent
        self.w_max = w_max
        self.E = E
        self.seed = seed

    def gen_events(self) -> tuple[np.ndarray, ...]:
        rng = np.random.default_rng(self.seed)
        xsec = CrossSection(self.E / self.m)
        # dsigma peaks at costh = 1; a sampled w_max can fall below it and bias events
        w_max = max(self.w_max, xsec.dsigma(1) * self.delta)

        accepted = [np.empty(0)]
        n_accepted = 0
        while n_accepted < self.Nevent:
            costh = rng.uniform(-1, -1 + self.delta, BATCH)
            keep = rng.random(BATCH) * w_max < xsec.dsigma(costh) * self.delta
            accepted.append(costh[keep])
            n_accepted += keep.sum()
        costh = np.concatenate(accepted)[: self.Nevent]

        phi = rng.uniform(0, 2 * np.pi, self.Nevent)
        sinth = np.sqrt(1 - costh**2)
        ph_e = self.m * self.E / (self.E * (1 - costh) + self.m)
        ph_px = ph_e * sinth * np.cos(phi)
        ph_py = ph_e * sinth * np.sin(phi)
        ph_pz = -ph_e * costh

        el_e = self.E + self.m - ph_e
        el_px = -ph_px
        el_py = -ph_py
        el_pz = -self.E - ph_pz
        return ph_e, ph_px, ph_py, ph_pz, el_e, el_px, el_py, el_pz
