import matplotlib.pyplot as plt
plt.rcParams["font.family"] = "Arial"
plt.rcParams["font.size"] = 12
plt.rcParams['figure.subplot.bottom'] = 0.15

def Vol_compare():

    from mpl_toolkits.axes_grid1.anchored_artists import AnchoredSizeBar
    import matplotlib.font_manager as fm


    def voltage_trace(celltypeA, celltypeB, A_id, B_id, title, stim):
        """depict and compare voltage traces(up and down), between A_id of celltypeA and B_id of celltypeB"""
        # cell id starts from 0.
        
        fig = plt.figure()
        
        tv_A = celltypeA[0]
        tv_B = celltypeB[0]
        
        vv_A = celltypeA[A_id + 1]
        vv_B = celltypeA[B_id + 1]

        ax1 = fig.add_subplot(2,1,1)
        ax1.plot(tv_A, vv_A, color = "black", lw = 0.25)
        
        fontprops = fm.FontProperties(size=12)
        scalebar_horizon = AnchoredSizeBar(ax1.transData,
                               250, '250 ms', 'lower right', 
                               pad = -0.95,
                               color='black',
                               frameon=False,
                               size_vertical=1,
                               fontproperties=fontprops)

        scalebar_vertical = AnchoredSizeBar(ax1.transData,
                               1.92, '', 'lower right', 
                               pad = -0.95,
                               color='black',
                               frameon=False,
                               size_vertical=20,
                               fontproperties=fontprops)

        ax1.text(0.99, 0.15, "     20mV", verticalalignment='top', transform=ax1.transAxes)
        ax1.text(-0.1, 0.15, "     -65mV", verticalalignment='top', transform=ax1.transAxes)

        ax1.add_artist(scalebar_horizon)
        ax1.add_artist(scalebar_vertical)

        plt.gca().spines['right'].set_visible(False)
        plt.gca().spines['top'].set_visible(False)
        plt.gca().spines['left'].set_visible(False)
        plt.gca().spines['bottom'].set_visible(False)

        plt.axis("off")    
        
        
        
        
        ax2 = fig.add_subplot(2,1,2)
        ax2.plot(tv_B, vv_B, color = "black", lw = 0.25)

        scalebar_horizon = AnchoredSizeBar(ax2.transData,
                               250, '250 ms', 'lower right', 
                               pad = -0.95,
                               color='black',
                               frameon=False,
                               size_vertical=1,
                               fontproperties=fontprops)

        scalebar_vertical = AnchoredSizeBar(ax2.transData,
                               1.92, '', 'lower right', 
                               pad = -0.95,
                               color='black',
                               frameon=False,
                               size_vertical=20,
                               fontproperties=fontprops)

        ax2.text(0.99, 0.15, "     20mV", verticalalignment='top', transform=ax2.transAxes)
        ax2.text(-0.1, 0.15, "     -65mV", verticalalignment='top', transform=ax2.transAxes)

        ax2.add_artist(scalebar_horizon)
        ax2.add_artist(scalebar_vertical)

        plt.gca().spines['right'].set_visible(False)
        plt.gca().spines['top'].set_visible(False)
        plt.gca().spines['left'].set_visible(False)
        plt.gca().spines['bottom'].set_visible(False)

        plt.axis("off")
        
        
        

        ax1.set_title("Control\n(mV)", x = -0.05, y = 0.4)
        ax2.set_title(f"{stim}", x = -0.05, y = 0.4)
        #ax2.text(0.45, 0, "Time (ms)", verticalalignment='top', transform=ax2.transAxes)
        #plt.suptitle(f"{title}", y = 0.955)
        plt.savefig(f"./result/Vol_trace/fig4_{A_id}_{B_id}.png", facecolor = "white", edgecolor = "coral")
        plt.savefig(f"./result/Vol_trace/fig4_{A_id}_{B_id}.svg", facecolor = "white", edgecolor = "coral")
        #plt.show()
        plt.close()


    # Glu 55 , GABA 15, ACH 35  LS_GABA 30 cells
    import matplotlib.pyplot as plt
    import numpy as np


    V_LS_GABA_CON = np.loadtxt(f'./Vol_trace/LS_GABA/ctrl/v_gaba(LS)_ctrl.csv', delimiter=',')
    V_LS_GABA_OL = np.loadtxt(f'./Vol_trace/LS_GABA/OL/v_gaba(LS)_OL.csv', delimiter=',')

    ### OL

    voltage_trace(V_LS_GABA_CON, V_LS_GABA_OL, 7, 1, "Voltage of LS_GABA cells", "Open loop\n(mV)\nGABA(+)\nACh(+)")
