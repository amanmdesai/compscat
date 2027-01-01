"""
Copyright (c) 2022-2023 Aman Desai. All rights reserved.

"""

import matplotlib.pyplot as plt
import pandas as pd
import uproot


class PlotData:
    @staticmethod
    def plot(data, key):
        plt.figure()
        plt.hist(data, bins=40, color=None)
        label = key.replace("_", " ")
        plt.xlabel(label + " [keV]")
        plt.ylabel("Counts")
        plt.savefig(key + ".png")
        plt.show()
        plt.close()

    @staticmethod
    def file(filename="MC_compton.root"):
        if filename.endswith(".root"):
            with uproot.open(filename) as file:
                branches = file["events"].arrays(library="np")
            for key, values in branches.items():
                PlotData.plot(values, key)
        elif filename.endswith(".csv"):
            df = pd.read_csv(filename)
            for col in df.columns:
                PlotData.plot(df[col], col)
