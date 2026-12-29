from calendar import month_abbr, month_name
from pathlib import Path

import matplotlib.pyplot as plt
import pandas as pd
import seaborn as sns
from pandas.plotting import register_matplotlib_converters

register_matplotlib_converters()

df = pd.read_csv(Path(__file__).with_name("fcc-forum-pageviews.csv"),
                 index_col="date", parse_dates=["date"])
low, high = df["value"].quantile([0.025, 0.975])
df = df[df["value"].between(low, high)].sort_index()


def draw_line_plot():
    daily = df.copy()
    fig, ax = plt.subplots(figsize=(15, 5), constrained_layout=True)
    ax.plot(daily.index, daily["value"], color="#bd343a", linewidth=1)
    ax.set(title="Daily freeCodeCamp Forum Page Views 5/2016-12/2019",
           xlabel="Date", ylabel="Page Views")
    ax.grid(axis="y", alpha=0.2)
    fig.savefig('line_plot.png')
    return fig


def draw_bar_plot():
    df_bar = df.copy()
    df_bar["year"] = df_bar.index.year
    df_bar["month"] = df_bar.index.month
    monthly = df_bar.groupby(["year", "month"])["value"].mean().unstack()
    monthly = monthly.rename(columns=lambda number: month_name[number])

    fig, ax = plt.subplots(figsize=(12, 7), constrained_layout=True)
    monthly.plot.bar(ax=ax, rot=0, width=0.85, color=sns.color_palette("Paired", 12))
    ax.set(xlabel="Years", ylabel="Average Page Views")
    ax.legend(title="Months", loc="upper left", bbox_to_anchor=(1, 1))
    fig.savefig('bar_plot.png')
    return fig


def draw_box_plot():
