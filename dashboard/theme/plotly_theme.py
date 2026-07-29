"""
============================================================
Plotly Theme
============================================================
"""

from .colors import *


def apply_plotly_theme(fig):

    fig.update_layout(

        paper_bgcolor=BACKGROUND,

        plot_bgcolor=BACKGROUND,

        font=dict(

            color=TEXT,

            size=14

        ),

        margin=dict(

            l=20,

            r=20,

            t=60,

            b=20

        ),

        xaxis=dict(

            showgrid=False,

            zeroline=False

        ),

        yaxis=dict(

            gridcolor=GRID,

            zeroline=False

        )

    )

    return fig