"""
Copyright (c) 2022-2023 Aman Desai. All rights reserved.

"""

import numpy as np

import compscat.constants


class CrossSection:
    """Klein-Nishina cross section for a photon of energy w (in electron masses)."""

    def __init__(self, w: float):
        self.pi = compscat.constants.pi
        self.alpha = compscat.constants.alpha
        self.delta = compscat.constants.delta
        self.m = compscat.constants.m
        self.w = w

    def dsigma(self, costh: float | np.ndarray) -> float | np.ndarray:
        """dsigma/dcos(theta) in GeV^-2."""
        k = self.w * (1 - costh)
        pre_fact = self.pi * (self.alpha / self.m) ** 2 / (1 + k) ** 2
        return pre_fact * (1 / (1 + k) + k + costh**2)

    def integrate_xsec(
        self, N: int = 10000, seed: int | None = None
    ) -> tuple[float, float, float]:
        """Return the sum, sum of squares and maximum of N Monte Carlo weights."""
        rng = np.random.default_rng(seed)
        weights = self.dsigma(rng.uniform(-1, -1 + self.delta, N)) * self.delta
        return weights.sum(), (weights**2).sum(), weights.max()
