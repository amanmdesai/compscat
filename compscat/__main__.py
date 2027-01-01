"""
Copyright (c) 2022-2023 Aman Desai. All rights reserved.

"""

import argparse

import compscat.constants
from compscat.cross_section import CrossSection
from compscat.save_events import SaveEvent


def main():

    parser = argparse.ArgumentParser(
        prog="compscat",
        description="Monte Carlo Simulation of Compton Scattering",
    )
    parser.add_argument(
        "--energy",
        type=float,
        required=True,
        help="Energy of the Photon in MeV",
    )
    arguments = parser.parse_args()

    if arguments.energy <= 0.1:
        parser.error("energy must be greater than 0.1 MeV")

    E = arguments.energy * 1e-3

    w_sum, w_square, w_max = CrossSection(E / compscat.constants.m).integrate_xsec()

    SaveEvent(10000, w_max, E).to_root()


if __name__ == "__main__":
    main()
