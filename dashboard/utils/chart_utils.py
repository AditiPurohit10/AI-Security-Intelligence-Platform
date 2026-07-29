"""
============================================================
Chart Utilities
============================================================
"""

from theme.colors import *


def get_bar_colors(length, best_index):

    colors = []

    for i in range(length):

        if i == best_index:

            colors.append(BEST_BAR)

        else:

            colors.append(BAR)

    return colors