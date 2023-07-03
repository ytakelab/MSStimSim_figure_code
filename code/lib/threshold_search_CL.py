"""
Search CL threshold of LFP in HPC.
Counts of CL stim should be almost same to counts of OL stim.
"""


import numpy as np
import scipy.stats as stats
import matplotlib.pyplot as plt

threshold = 0.50 # mV
n_sim = 20
ana_start = 1000 #ms
ana_end =  2000  #ms
h_dt = 0.1 # NEURON
OL_Hz = 20 # Hz (Open-Loop-Stimulation)

ana_time = (ana_end - ana_start) / 1000  # s

stim_cnt_CL = []
stim_cnt_OL = [OL_Hz for _ in range(n_sim)]


for id in range(1, n_sim + 1):

    cnt = 0  # trigger count

    LFP_csv = np.loadtxt(f'../tmp/LFP/LFP{id}.csv', delimiter=',')
    LFP = LFP_csv[1][int(ana_start / h_dt) : int(ana_end / h_dt)]     # LFP during analysis time

    for i in range(len(LFP) - 1):
        if LFP[i] < threshold and LFP[i + 1] >= threshold:
            cnt += 1

    Hz = cnt / ana_time
    stim_cnt_CL.append(Hz)


# T-test between Open loop and Closed loop
p = stats.ttest_ind(stim_cnt_OL, stim_cnt_CL)[1]

if p <= 0.001:
	mark = "*\n*\n*"
elif p <= 0.01:
	mark = "*\n*"
elif p <= 0.05:
	mark = "*"
else:
	mark = ""


# depict Box graph
fig, ax = plt.subplots()
ax.boxplot((stim_cnt_OL, stim_cnt_CL), sym = "")

loc_x = 0.775    # location of * mark
ax.text(loc_x, 0.99, mark, verticalalignment='top', transform=ax.transAxes)

ax.set_xticklabels(["Open loop", "Closed loop"])

plt.ylabel("count (Hz)")
plt.title(f"Stimulation count into MS (threshold = {threshold} mV) n = {n_sim}")
plt.savefig(f"../tmp/raster_plot/Stim_count({threshold}mV).png", facecolor = "azure", edgecolor = "coral")
plt.show()


