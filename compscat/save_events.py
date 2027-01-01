"""
Copyright (c) 2022-2023 Aman Desai. All rights reserved.

"""

import numpy as np
import pandas as pd
import uproot

from compscat.generate_event import GENEvents

COLUMNS = (
    "Photon_Energy",
    "Photon_Px",
    "Photon_Py",
    "Photon_Pz",
    "Electron_E",
    "Electron_Px",
    "Electron_Py",
    "Electron_Pz",
)


class SaveEvent:
    def __init__(self, Nevent: int, w_max: float, E: float, seed: int | None = None):
        self.Nevent = Nevent
        self.w_max = w_max
        self.E = E
        self.seed = seed

    def _branches(self) -> dict[str, np.ndarray]:
        events = GENEvents(self.Nevent, self.w_max, self.E, self.seed).gen_events()
        # factor of 1e6 ensures the result is in KeV
        return {name: values * 1e6 for name, values in zip(COLUMNS, events)}

    def to_root(self) -> None:
        branches = self._branches()
        # uproot >= 5.7 writes an RNTuple on plain assignment; the analysis needs a TTree
        with uproot.recreate("MC_compton.root") as file:
            tree = file.mktree("events", {k: v.dtype for k, v in branches.items()})
            tree.extend(branches)

    def to_csv(self) -> None:
        pd.DataFrame(self._branches()).to_csv("MC_compton.csv", index=False)
