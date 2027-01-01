"""
Copyright (c) 2022-2023 Aman Desai. All rights reserved.

"""

from dataclasses import dataclass

import numpy as np

import compscat.constants


@dataclass(frozen=True)
class Resolution:
    """Gaussian detector resolution of one particle.

    sigma_E / E = a / sqrt(E) (+) b (+) c / E, added in quadrature, with E the
    kinetic energy in GeV. theta and phi are angular resolutions in radians.
    """

    a: float = 0.0
    b: float = 0.0
    c: float = 0.0
    theta: float = 0.0
    phi: float = 0.0

    def smear(
        self,
        energy: np.ndarray,
        px: np.ndarray,
        py: np.ndarray,
        pz: np.ndarray,
        mass: float,
        rng: np.random.Generator,
    ) -> tuple[np.ndarray, ...]:
        """Return the reconstructed energy, px, py and pz."""
        kinetic = energy - mass
        sigma = np.sqrt(self.a**2 * kinetic + (self.b * kinetic) ** 2 + self.c**2)
        kinetic = np.maximum(rng.normal(kinetic, sigma), 0)
        theta = rng.normal(np.arctan2(np.hypot(px, py), pz), self.theta)
        phi = rng.normal(np.arctan2(py, px), self.phi)
        p = np.sqrt(kinetic * (kinetic + 2 * mass))
        return (
            kinetic + mass,
            p * np.sin(theta) * np.cos(phi),
            p * np.sin(theta) * np.sin(phi),
            p * np.cos(theta),
        )


def smear_events(
    events: tuple[np.ndarray, ...],
    photon: Resolution,
    electron: Resolution,
    seed: int | None = None,
) -> tuple[np.ndarray, ...]:
    """Apply detector resolution to the output of GENEvents.gen_events."""
    # a separate stream, so smearing is independent of the generation with the same seed
    rng = np.random.default_rng(None if seed is None else [seed, 1])
    return (
        *photon.smear(*events[:4], 0.0, rng),
        *electron.smear(*events[4:], compscat.constants.m, rng),
    )
