import pandas as pd
from matplotlib import pyplot as plt
import matplotlib as mpl
import seaborn as sns
import numpy as np;


#Read in data & create total column
stacked_bar_data = pd.read_csv("data.csv")
stacked_bar_data["total"] = stacked_bar_data.Passing + stacked_bar_data.Failing

#Set general plot properties
sns.set_style("white")
sns.set_context({"figure.figsize": (12, 8)})

#Plot 1 - background - "total" (top) series
top_plot = sns.barplot(x = stacked_bar_data.Group, y = stacked_bar_data.total, color = "#587cbe")

#Plot 2 - overlay - "bottom" series
bottom_plot = sns.barplot(x = stacked_bar_data.Group, y = stacked_bar_data.Passing, color = "#76be72")

topbar = plt.Rectangle((0,0),.5,1,fc="#587cbe", edgecolor = 'none')
bottombar = plt.Rectangle((0,0),.5,1,fc='#76be72',  edgecolor = 'none')
l = plt.legend(
    [bottombar, topbar], ['Passing', 'Failing'], loc='upper right', bbox_to_anchor=(.88, .55),
    bbox_transform=plt.gcf().transFigure, ncol = 1, prop={'size':16}
);
l.draw_frame(True);


#Optional code - Make plot look nicer
bottom_plot.set_ylabel("Count")
bottom_plot.set_xlabel("Test")

#Set fonts to consistent 16pt size
for item in ([bottom_plot.xaxis.label, bottom_plot.yaxis.label] +
             bottom_plot.get_xticklabels() + bottom_plot.get_yticklabels()):
    item.set_fontsize(16)


fig = bottom_plot.get_figure();

fig.savefig("flakiness.pdf", bbox_extra_artists=(l,), bbox_inches='tight');
