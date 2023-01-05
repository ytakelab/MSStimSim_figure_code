def voltage_trace(celltypeA, celltypeB, A_id, B_id, title, stim):
    """depict and compare voltage traces(up and down), between A_id of celltypeA and B_id of celltypeB"""
    # cell id starts from 0.
    
    fig = plt.figure()
    
    tv_A = celltypeA[0]
    tv_B = celltypeB[0]
    
    vv_A = celltypeA[A_id + 1]
    vv_B = celltypeA[B_id + 1]

    ax1 = fig.add_subplot(2,1,1)
    ax1.plot(tv_A, vv_A)
    ax2 = fig.add_subplot(2,1,2)
    ax2.plot(tv_B, vv_B)

    ax1.set_title("Control (mV)", x = -0.1, y = 0.4)
    ax2.set_title(f"{stim}", x = -0.1, y = 0.4)
    ax2.set_xlabel("Time (ms)")
    plt.suptitle(f"{title}", y = 0.955)
    plt.show()


# Glu 55 , GABA 15, ACH 35  LS_GABA 30 cells
import matplotlib.pyplot as plt
import numpy as np

plt.rcParams["font.size"] = 16

V_GABA_CON = np.loadtxt(f'./p176/GABA/ctrl/v_gaba_ctrl.csv', delimiter=',')
V_ACh_CON = np.loadtxt(f'./p176/ACh/ctrl/v_ach_ctrl.csv', delimiter=',')
V_Glu_CON = np.loadtxt(f'./p176/Glu/ctrl/v_glu_ctrl.csv', delimiter=',')

V_GABA_CON2 = np.loadtxt(f'./p176/GABA/ctrl/v_gaba_ctrl2.csv', delimiter=',')
V_ACh_CON2 = np.loadtxt(f'./p176/ACh/ctrl/v_ach_ctrl2.csv', delimiter=',')
V_Glu_CON2 = np.loadtxt(f'./p176/Glu/ctrl/v_glu_ctrl2.csv', delimiter=',')

V_GABA_OL = np.loadtxt(f'./p176/GABA/OL/v_gaba_OL.csv', delimiter=',')
V_ACh_OL = np.loadtxt(f'./p176/ACh/OL/v_ach_OL.csv', delimiter=',')
V_Glu_OL = np.loadtxt(f'./p176/Glu/OL/v_glu_OL.csv', delimiter=',')

V_GABA_CL = np.loadtxt(f'./p176/GABA/CL/v_gaba_CL.csv', delimiter=',')
V_ACh_CL = np.loadtxt(f'./p176/ACh/CL/v_ach_CL.csv', delimiter=',')
V_Glu_CL = np.loadtxt(f'./p176/Glu/CL/v_glu_CL.csv', delimiter=',')



V_LS_GABA_CON = np.loadtxt(f'./p176/LS_GABA/ctrl/v_gaba(LS)_ctrl.csv', delimiter=',')
V_LS_GABA_OL = np.loadtxt(f'./p176/LS_GABA/OL/v_gaba(LS)_OL.csv', delimiter=',')



### OL

voltage_trace(V_GABA_CON, V_GABA_OL, 1, 2, "Voltage of MS_GABA cells", "OL  (mV)\nACh(+)")
voltage_trace(V_ACh_CON, V_ACh_OL, 0, 8, "Voltage of MS_ACh cells", "OL  (mV)\nGlu(+)")

voltage_trace(V_Glu_CON, V_Glu_OL, 6, 2, "Voltage of MS_Glu cells", "OL  (mV)\nGABA(+)\nACh(+)")


#voltage_trace(V_LS_GABA_CON, V_LS_GABA_OL, 7, 1, "Voltage of LS_GABA cells", "OL  (mV)\nGABA(+)\nACh(+)")



### CL

voltage_trace(V_GABA_CON2, V_GABA_CL, 7, 12, "Voltage of MS_GABA cells", "CL  (mV)\nACh(+)")

voltage_trace(V_ACh_CON2, V_ACh_CL, 1, 33, "Voltage of MS_ACh cells", "CL  (mV)\nGlu(+)")


voltage_trace(V_Glu_CON2, V_Glu_CL, 4, 3, "Voltage of MS_Glu cells", "CL  (mV)\nGABA(+)\nACh(+)")



