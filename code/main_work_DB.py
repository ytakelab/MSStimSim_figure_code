# -*- coding: utf-8 -*-
"""
main_template.py for NEURON simulator
normal script with direct main function
Copyright (C) 2022 Takeuchi lab
"""

def main_go():
    # import libraries
    import sys
    sys.path.append("../code/helper")
    sys.path.append("../code/lib")
    import Kmodel
    from neuron import h
    import neuron
    import numpy as np
    import matplotlib.pyplot as plt
    import csv
    import time
    from func import initialize_connection_file
    from func import connection_save
    from func import connection_save_mag
    from func import boot_weight
    from random import choice
    import random
    
    
    # inputs and outputs
    data_fldr = "../data/"
    result_fldr = "../results/"
    fig_file_name = "fig_template.pdf"

    """
    # import seed values of purposed magnification connection
    seed_tmp = np.loadtxt('tmp/connection_mag/seed_purposedmag/seed_purposedmag.csv', delimiter = ',', dtype = 'int64')
    seed_tmp = [list(i) for i in seed_tmp]
    seed_list = []
    for i in seed_tmp:
        if i not in seed_list:
            seed_list.append(i)
    """
    
    # loop setting
    #simnum = len(seed_list)
    simnum = 1
    prep_sum = 0
    calc_sum = 0
    data_sum = 0
    print()
    print(f"Loop is repeated {simnum} times." )
    print()
    print()




    
    
    for sim_count in range(simnum):

        start = time.time()
        print(f"start {sim_count + 1} simulation")

        # general parameters
        tstop = 2000
        tstart = 200  # just a min of x-axis
        v_init = -65.0

        # seed setting
        seed_con, seed_wei, seed_poisson_timing = np.random.randint(1,10000000), np.random.randint(1,10000000), np.random.randint(1,10000000)
        #seed_con = seed_list[sim_count][0]  
        print(f"seed_connection = {seed_con}")
        np.random.seed(seed_con)
        
        #seed_wei = seed_list[sim_count][1]  
        print(f"seed_weight = {seed_wei}")
        random.seed(seed_wei)


        # settings
        h.dt = 0.1

        # cell paramerters
        ncells_p = 800
        input_num_pp = 25
        input_num_pb = 100
        input_num_po = 10
        input_pyr_ls = 1
        pyr_neuron = [Kmodel.Pyramidal() for i in range(ncells_p)]

        ncells_b = 200
        input_num_bp = 50
        input_num_bb = 60
        bas_neuron = [Kmodel.Basket() for i in range(ncells_b)]

        ncells_o = 200
        input_num_op = 20
        olm_neuron = [Kmodel.OLM() for i in range(ncells_o)]


        LFP_neuron = Kmodel.LFP_cell()
        LFP_neuron2 = Kmodel.LFP_cell()


        ncells_ms_gaba = 15
        input_gaba_ach = 10
        input_gaba_glu = 10
        input_gaba_olm = 174
        input_gaba_bas = 174
        ms_gaba = [Kmodel.ms_gaba() for i in range(ncells_ms_gaba)]


        ncells_ms_ach = 35
        input_ach_gaba = 10
        input_ach_glu = 10
        input_ach_olm = 31
        input_ach_bas = 31
        input_ach_pyr = 171
        ms_ach = [Kmodel.ms_ach() for i in range(ncells_ms_ach)]


        ncells_ms_glu = 55
        input_glu_gaba = 10
        input_glu_ach = 10
        input_glu_olm = 54
        input_glu_bas = 54
        input_glu_pyr = 18

        ms_glu = [Kmodel.ms_glu() for i in range(ncells_ms_glu)]


        ncells_ls = 30
        input_ls_gaba = 10
        input_ls_ach = 10
        ls = [Kmodel.LS() for i in range(ncells_ls)]




        # initilize connection csv file
        connection_pattern = ["PYR_PYR", "PYR_BAS", "PYR_OLM", "BAS_PYR", "BAS_BAS", "OLM_PYR",
                              "GABA_ACh", "GABA_Glu", "ACh_GABA", "ACh_Glu", "Glu_GABA", "Glu_Ach",
                              "ACh_OLM", "ACh_BAS", "ACh_PYR", "GABA_OLM", "GABA_BAS", "Glu_OLM", "Glu_BAS", "Glu_PYR",
                              "PYR_LS", "LS_GABA", "LS_ACh" ]
        #for filename in connection_pattern:
            #initialize_connection_file(filename, sim_count)




        # connection settings
        nclist = []
        nclist_MS = []
        nclist_LS = []

        # connections for raster plot

        for i in range(ncells_p):
            nclist.append(h.NetCon(pyr_neuron[i].soma(0.5)._ref_v, None ,10 , 0 , 0 , sec = pyr_neuron[i].soma))

        for i in range(ncells_b):
            nclist.append(h.NetCon(bas_neuron[i].soma(0.5)._ref_v, None ,10 , 0 , 0 , sec = bas_neuron[i].soma))

        for i in range(ncells_o):
            nclist.append(h.NetCon(olm_neuron[i].soma(0.5)._ref_v, None ,10 , 0 , 0 , sec = olm_neuron[i].soma))



        for i in range(ncells_ms_gaba):
            nclist_MS.append(h.NetCon(ms_gaba[i].soma(0.5)._ref_v, None ,10 , 0 , 0 , sec = ms_gaba[i].soma))


        for i in range(ncells_ms_ach):
            nclist_MS.append(h.NetCon(ms_ach[i].soma(0.5)._ref_v, None ,10 , 0 , 0 , sec = ms_ach[i].soma))


        for i in range(ncells_ms_glu):
            nclist_MS.append(h.NetCon(ms_glu[i].soma(0.5)._ref_v, None ,10 , 0 , 0 , sec = ms_glu[i].soma))



        for i in range(ncells_ls):
            nclist_LS.append(h.NetCon(ls[i].soma(0.5)._ref_v, None ,10 , 0 , 0 , sec = ls[i].soma))






        dist = [100, 50, 50, 20, 20, 5, 5, 2, 2]
        weight_list = [1, 1/3, 3, 1/10, 10, 1/30, 30, 1/100, 100]
        boot = []
        for i in range(len(dist)):
            for j in range(dist[i]):
                boot.append(weight_list[i])   # boot is magnification

        purpose_magA = 100
        purpose_magB = 100




        # connections from pyramidal to pyramidal
        for i in range(ncells_p):
            cell_num = np.random.randint(0,ncells_p,input_num_pp)
            for j in cell_num:
                mag1, mag2 = choice(boot), choice(boot)
                nclist.append(h.NetCon(pyr_neuron[i].soma(0.5)._ref_v, pyr_neuron[j].esyn_AMPA ,10 , 2 , 0.02e-3 * mag1 , sec = pyr_neuron[i].soma))
                nclist.append(h.NetCon(pyr_neuron[i].soma(0.5)._ref_v, pyr_neuron[j].esyn_NMDA ,10 , 2 , 0.004e-3 * mag2 , sec = pyr_neuron[i].soma))
                if mag1 == mag2 == purpose_magA:
                    connection_save_mag("PYR_PYR", purpose_magA, i, j, sim_count, seed_con, seed_wei)
                if mag1 == mag2 == purpose_magB:
                    connection_save_mag("PYR_PYR", purpose_magB, i, j, sim_count, seed_con, seed_wei)
            #connection_save("PYR_PYR", cell_num, sim_count)
           
        # connections from pyramidal to basket
        for i in range(ncells_p):
            cell_num = np.random.randint(0,ncells_b,input_num_pb)
            for j in cell_num:
                mag1, mag2 = choice(boot), choice(boot)
                nclist.append(h.NetCon(pyr_neuron[i].soma(0.5)._ref_v, bas_neuron[j].esyn_AMPA ,10 , 2 , 0.36e-3 * mag1 , sec = pyr_neuron[i].soma))  # baseline 0.36e-3
                nclist.append(h.NetCon(pyr_neuron[i].soma(0.5)._ref_v, bas_neuron[j].esyn_NMDA ,10 , 2 , 1.38e-5 * mag2 , sec = pyr_neuron[i].soma))  # baseline 1.38e-5
                if mag1 == mag2 == purpose_magA:
                    connection_save_mag("PYR_BAS", purpose_magA, i, j, sim_count, seed_con, seed_wei)
                if mag1 == mag2 == purpose_magB:
                    connection_save_mag("PYR_BAS", purpose_magB, i, j, sim_count, seed_con, seed_wei)
            #connection_save("PYR_BAS", cell_num, sim_count)

        # connections from pyramidal to OLM
        for i in range(ncells_p):
            cell_num = np.random.randint(0,ncells_o,input_num_po)
            for j in cell_num:
                mag1, mag2 = choice(boot), choice(boot)
                nclist.append(h.NetCon(pyr_neuron[i].soma(0.5)._ref_v, olm_neuron[j].esyn_AMPA ,10 , 2 , 0.36e-3 * mag1 , sec = pyr_neuron[i].soma))
                nclist.append(h.NetCon(pyr_neuron[i].soma(0.5)._ref_v, olm_neuron[j].esyn_NMDA ,10 , 2 , 0.7e-3 * mag2 , sec = pyr_neuron[i].soma))
                if mag1 == mag2 == purpose_magA:
                    connection_save_mag("PYR_OLM", purpose_magA, i, j, sim_count, seed_con, seed_wei)
                if mag1 == mag2 == purpose_magB:
                    connection_save_mag("PYR_OLM", purpose_magB, i, j, sim_count, seed_con, seed_wei)
            #connection_save("PYR_OLM", cell_num, sim_count)

        # connections from basket to pyramidal
        for i in range(ncells_b):
            cell_num = np.random.randint(0,ncells_p,input_num_bp)
            for j in cell_num:
                mag1 = choice(boot)
                nclist.append(h.NetCon(bas_neuron[i].soma(0.5)._ref_v, pyr_neuron[j].isyn_GABA ,10 , 2 , 0.72e-3 * mag1 , sec = bas_neuron[i].soma))
                if mag1 == purpose_magA:
                    connection_save_mag("BAS_PYR", purpose_magA, i, j, sim_count, seed_con, seed_wei)
                if mag1 == purpose_magB:
                    connection_save_mag("BAS_PYR", purpose_magB, i, j, sim_count, seed_con, seed_wei)
            #connection_save("BAS_PYR", cell_num, sim_count)

        # connections from basket to basket
        for i in range(ncells_b):
            cell_num = np.random.randint(0,ncells_b,input_num_bb)
            for j in cell_num:
                mag1 = choice(boot)
                nclist.append(h.NetCon(bas_neuron[i].soma(0.5)._ref_v, bas_neuron[j].isyn_GABA ,10 , 2 , 4.5e-3 * mag1 , sec = bas_neuron[i].soma))
                if mag1 == purpose_magA:
                    connection_save_mag("BAS_BAS", purpose_magA, i, j, sim_count, seed_con, seed_wei)
                if mag1 == purpose_magB:
                    connection_save_mag("BAS_BAS", purpose_magB, i, j, sim_count, seed_con, seed_wei)
            #connection_save("BAS_BAS", cell_num, sim_count)

        # connections from OLM to pyramidal
        for i in range(ncells_o):
            cell_num = np.random.randint(0,ncells_p,input_num_op)
            for j in cell_num:
                mag1 = choice(boot)
                nclist.append(h.NetCon(olm_neuron[i].soma(0.5)._ref_v, pyr_neuron[j].isyn_GABA2 ,10 , 2 , 72e-3 * mag1 , sec = olm_neuron[i].soma))  # baseline 72e-3
                if mag1 == purpose_magA:
                    connection_save_mag("OLM_PYR", purpose_magA, i, j, sim_count, seed_con, seed_wei)
                if mag1 == purpose_magB:
                    connection_save_mag("OLM_PYR", purpose_magB, i, j, sim_count, seed_con, seed_wei)
            #connection_save("OLM_PYR", cell_num, sim_count)




        # connections from GABA to Ach
        for i in range(ncells_ms_gaba):
            cell_num = np.random.randint(0,ncells_ms_ach,input_gaba_ach)
            for j in cell_num:
                mag1 = choice(boot)
                nclist.append(h.NetCon(ms_gaba[i].soma(0.5)._ref_v, ms_ach[j].isyn_GABA ,10 , 2 , 1.0e-5 * mag1 , sec = ms_gaba[i].soma))
                if mag1 == purpose_magA:
                    connection_save_mag("GABA_ACh", purpose_magA, i, j, sim_count, seed_con, seed_wei)
                if mag1 == purpose_magB:
                    connection_save_mag("GABA_ACh", purpose_magB, i, j, sim_count, seed_con, seed_wei)
            #connection_save("GABA_ACh", cell_num, sim_count)

        # connections from GABA to Glu
        for i in range(ncells_ms_gaba):
            cell_num = np.random.randint(0,ncells_ms_glu,input_gaba_glu)
            for j in cell_num:
                mag1 = choice(boot)
                nclist.append(h.NetCon(ms_gaba[i].soma(0.5)._ref_v, ms_glu[j].isyn_GABA ,10 , 2 , 1.0e-5 * mag1 , sec = ms_gaba[i].soma))
                if mag1 == purpose_magA:
                    connection_save_mag("GABA_Glu", purpose_magA, i, j, sim_count, seed_con, seed_wei)
                if mag1 == purpose_magB:
                    connection_save_mag("GABA_Glu", purpose_magB, i, j, sim_count, seed_con, seed_wei)
            #connection_save("GABA_Glu", cell_num, sim_count)

        # connections from Ach to GABA
        for i in range(ncells_ms_ach):
            cell_num = np.random.randint(0,ncells_ms_gaba,input_ach_gaba)
            for j in cell_num:
                mag1, mag2 = choice(boot), choice(boot)
                nclist.append(h.NetCon(ms_ach[i].soma(0.5)._ref_v, ms_gaba[j].esyn_Nicotine ,10 , 2 , 23.8e-6 * mag1 , sec = ms_ach[i].soma))
                nclist.append(h.NetCon(ms_ach[i].soma(0.5)._ref_v, ms_gaba[j].esyn_Muscarine ,10 , 2 , 6.71e-6 * mag2 , sec = ms_ach[i].soma)) 
                if mag1 == mag2 == purpose_magA:
                    connection_save_mag("ACh_GABA", purpose_magA, i, j, sim_count, seed_con, seed_wei)
                if mag1 == mag2 == purpose_magB:
                    connection_save_mag("ACh_GABA", purpose_magB, i, j, sim_count, seed_con, seed_wei) 
            #connection_save("ACh_GABA", cell_num, sim_count) 

        # connections from Ach to Glu
        for i in range(ncells_ms_ach):
            cell_num = np.random.randint(0,ncells_ms_glu,input_ach_glu)
            for j in cell_num:
                mag1, mag2 = choice(boot), choice(boot)
                nclist.append(h.NetCon(ms_ach[i].soma(0.5)._ref_v, ms_glu[j].esyn_Nicotine ,10 , 2 , 23.8e-6 * mag1 , sec = ms_ach[i].soma))
                nclist.append(h.NetCon(ms_ach[i].soma(0.5)._ref_v, ms_glu[j].esyn_Muscarine ,10 , 2 , 6.71e-6 * mag2 , sec = ms_ach[i].soma)) 
                if mag1 == mag2 == purpose_magA:
                    connection_save_mag("ACh_Glu", purpose_magA, i, j, sim_count, seed_con, seed_wei)
                if mag1 == mag2 == purpose_magB:
                    connection_save_mag("ACh_Glu", purpose_magB, i, j, sim_count, seed_con, seed_wei) 
            #connection_save("ACh_Glu", cell_num, sim_count)   

        # connections from Glu to GABA
        for i in range(ncells_ms_glu):
            cell_num = np.random.randint(0,ncells_ms_gaba,input_glu_gaba)
            for j in cell_num:
                mag1, mag2 = choice(boot), choice(boot)
                nclist.append(h.NetCon(ms_glu[i].soma(0.5)._ref_v, ms_gaba[j].esyn_NMDA ,10 , 2 , 2.0e-5 * mag1 , sec = ms_glu[i].soma))
                nclist.append(h.NetCon(ms_glu[i].soma(0.5)._ref_v, ms_gaba[j].esyn_AMPA ,10 , 2 , 2.0e-5 * mag2 , sec = ms_glu[i].soma))
                if mag1 == mag2 == purpose_magA:
                    connection_save_mag("Glu_GABA", purpose_magA, i, j, sim_count, seed_con, seed_wei)
                if mag1 == mag2 == purpose_magB:
                    connection_save_mag("Glu_GABA", purpose_magB, i, j, sim_count, seed_con, seed_wei) 
            #connection_save("Glu_GABA", cell_num, sim_count)

        # connections from Glu to Ach
        for i in range(ncells_ms_glu):
            cell_num = np.random.randint(0,ncells_ms_ach,input_glu_ach)
            for j in cell_num:
                mag1, mag2 = choice(boot), choice(boot)
                nclist.append(h.NetCon(ms_glu[i].soma(0.5)._ref_v, ms_ach[j].esyn_NMDA ,10 , 2 , 2.0e-5 * mag1 , sec = ms_glu[i].soma))
                nclist.append(h.NetCon(ms_glu[i].soma(0.5)._ref_v, ms_ach[j].esyn_AMPA ,10 , 2 , 2.0e-3 * mag2 , sec = ms_glu[i].soma))
                if mag1 == mag2 == purpose_magA:
                    connection_save_mag("Glu_ACh", purpose_magA, i, j, sim_count, seed_con, seed_wei)
                if mag1 == mag2 == purpose_magB:
                    connection_save_mag("Glu_ACh", purpose_magB, i, j, sim_count, seed_con, seed_wei) 
            #connection_save("Glu_ACh", cell_num, sim_count)




        # connections from Ach to OLM
        for i in range(ncells_ms_ach):
            cell_num = np.random.randint(0,ncells_o,input_ach_olm)
            for j in cell_num:
                mag1, mag2 = choice(boot), choice(boot)
                nclist.append(h.NetCon(ms_ach[i].soma(0.5)._ref_v, olm_neuron[j].esyn_Nicotine ,10 , 2 , 23.8e-5 * mag1 , sec = ms_ach[i].soma))
                nclist.append(h.NetCon(ms_ach[i].soma(0.5)._ref_v, olm_neuron[j].esyn_Muscarine ,10 , 2 , 6.71e-5 * mag2 , sec = ms_ach[i].soma)) 
                if mag1 == mag2 == purpose_magA:
                    connection_save_mag("ACh_OLM", purpose_magA, i, j, sim_count, seed_con, seed_wei)
                if mag1 == mag2 == purpose_magB:
                    connection_save_mag("ACh_OLM", purpose_magB, i, j, sim_count, seed_con, seed_wei) 
            #connection_save("ACh_OLM", cell_num, sim_count) 

        # connections from Ach to BAS
        for i in range(ncells_ms_ach):
            cell_num = np.random.randint(0,ncells_b,input_ach_bas)
            for j in cell_num:
                mag1, mag2 = choice(boot), choice(boot)
                nclist.append(h.NetCon(ms_ach[i].soma(0.5)._ref_v, bas_neuron[j].esyn_Nicotine ,10 , 2 , 23.8e-5 * mag1 , sec = ms_ach[i].soma))
                nclist.append(h.NetCon(ms_ach[i].soma(0.5)._ref_v, bas_neuron[j].esyn_Muscarine ,10 , 2 , 6.71e-5 * mag2 , sec = ms_ach[i].soma))  
                if mag1 == mag2 == purpose_magA:
                    connection_save_mag("ACh_BAS", purpose_magA, i, j, sim_count, seed_con, seed_wei)
                if mag1 == mag2 == purpose_magB:
                    connection_save_mag("ACh_BAS", purpose_magB, i, j, sim_count, seed_con, seed_wei) 
            #connection_save("ACh_BAS", cell_num, sim_count)

        # connections from Ach to PYR
        for i in range(ncells_ms_ach):
            cell_num = np.random.randint(0,ncells_p,input_ach_pyr)
            for j in cell_num:
                mag1, mag2 = choice(boot), choice(boot)
                nclist.append(h.NetCon(ms_ach[i].soma(0.5)._ref_v, pyr_neuron[j].esyn_Nicotine ,10 , 2 , 23.8e-4 * mag1 , sec = ms_ach[i].soma))
                nclist.append(h.NetCon(ms_ach[i].soma(0.5)._ref_v, pyr_neuron[j].esyn_Muscarine ,10 , 2 , 6.71e-4 * mag2 , sec = ms_ach[i].soma))
                if mag1 == mag2 == purpose_magA:
                    connection_save_mag("ACh_PYR", purpose_magA, i, j, sim_count, seed_con, seed_wei)
                if mag1 == mag2 == purpose_magB:
                    connection_save_mag("ACh_PYR", purpose_magB, i, j, sim_count, seed_con, seed_wei) 
            #connection_save("ACh_PYR", cell_num, sim_count)

        # connections from GABA to OLM
        for i in range(ncells_ms_gaba):
            cell_num = np.random.randint(0,ncells_o,input_gaba_olm)
            for j in cell_num:
                mag1 = choice(boot)
                nclist.append(h.NetCon(ms_gaba[i].soma(0.5)._ref_v, olm_neuron[j].isyn_GABA ,10 , 2 , 2.0e-4 * mag1 , sec = ms_gaba[i].soma))  # baseline 2.0e-4
                if mag1 == purpose_magA:
                    connection_save_mag("GABA_OLM", purpose_magA, i, j, sim_count, seed_con, seed_wei)
                if mag1 == purpose_magB:
                    connection_save_mag("GABA_OLM", purpose_magB, i, j, sim_count, seed_con, seed_wei)
            #connection_save("GABA_OLM", cell_num, sim_count)

        # connections from GABA to BAS
        for i in range(ncells_ms_gaba):
            cell_num = np.random.randint(0,ncells_b,input_gaba_bas)
            for j in cell_num:
                mag1 = choice(boot)
                nclist.append(h.NetCon(ms_gaba[i].soma(0.5)._ref_v, bas_neuron[j].isyn_GABA2 ,10 , 2 , 2.0e-4 * mag1 , sec = ms_gaba[i].soma))  # baseline 2.0e-4
                if mag1 == purpose_magA:
                    connection_save_mag("GABA_BAS", purpose_magA, i, j, sim_count, seed_con, seed_wei)
                if mag1 == purpose_magB:
                    connection_save_mag("GABA_BAS", purpose_magB, i, j, sim_count, seed_con, seed_wei)
            #connection_save("GABA_BAS", cell_num, sim_count)

        # connections from Glu to OLM
        for i in range(ncells_ms_glu):
            cell_num = np.random.randint(0,ncells_o,input_glu_olm)
            for j in cell_num:
                mag1, mag2 = choice(boot), choice(boot)
                nclist.append(h.NetCon(ms_glu[i].soma(0.5)._ref_v, olm_neuron[j].esyn_NMDA ,10 , 2 , 2.0e-5 * mag1 , sec = ms_glu[i].soma))
                nclist.append(h.NetCon(ms_glu[i].soma(0.5)._ref_v, olm_neuron[j].esyn_AMPA ,10 , 2 , 2.0e-4 * mag2 , sec = ms_glu[i].soma))
                if mag1 == mag2 == purpose_magA:
                    connection_save_mag("Glu_OLM", purpose_magA, i, j, sim_count, seed_con, seed_wei)
                if mag1 == mag2 == purpose_magB:
                    connection_save_mag("Glu_OLM", purpose_magB, i, j, sim_count, seed_con, seed_wei) 
            #connection_save("Glu_OLM", cell_num, sim_count)

        # connections from Glu to BAS
        for i in range(ncells_ms_glu):
            cell_num = np.random.randint(0,ncells_b,input_glu_bas)
            for j in cell_num:
                mag1, mag2 = choice(boot), choice(boot)
                nclist.append(h.NetCon(ms_glu[i].soma(0.5)._ref_v, bas_neuron[j].esyn_NMDA ,10 , 2 , 2.0e-5 * mag1 , sec = ms_glu[i].soma))
                nclist.append(h.NetCon(ms_glu[i].soma(0.5)._ref_v, bas_neuron[j].esyn_AMPA ,10 , 2 , 2.0e-5 * mag2 , sec = ms_glu[i].soma))
                if mag1 == mag2 == purpose_magA:
                    connection_save_mag("Glu_BAS", purpose_magA, i, j, sim_count, seed_con, seed_wei)
                if mag1 == mag2 == purpose_magB:
                    connection_save_mag("Glu_BAS", purpose_magB, i, j, sim_count, seed_con, seed_wei) 
            #connection_save("Glu_BAS", cell_num, sim_count)

        # connections from Glu to PYR
        for i in range(ncells_ms_glu):
            cell_num = np.random.randint(0,ncells_p,input_glu_pyr)
            for j in cell_num:
                mag1, mag2 = choice(boot), choice(boot)
                nclist.append(h.NetCon(ms_glu[i].soma(0.5)._ref_v, pyr_neuron[j].esyn_NMDA_MS ,10 , 2 , 2.0e-5 * mag1 , sec = ms_glu[i].soma))
                nclist.append(h.NetCon(ms_glu[i].soma(0.5)._ref_v, pyr_neuron[j].esyn_AMPA_MS ,10 , 2 , 2.0e-5 * mag2 , sec = ms_glu[i].soma))
                if mag1 == mag2 == purpose_magA:
                    connection_save_mag("Glu_PYR", purpose_magA, i, j, sim_count, seed_con, seed_wei)
                if mag1 == mag2 == purpose_magB:
                    connection_save_mag("Glu_PYR", purpose_magB, i, j, sim_count, seed_con, seed_wei) 
            #connection_save("Glu_PYR", cell_num, sim_count)



        # connections from pyramidal to LS
        for i in range(ncells_p):
            cell_num = np.random.randint(0,ncells_ls,input_pyr_ls)
            for j in cell_num:
                mag1, mag2 = choice(boot), choice(boot)
                nclist.append(h.NetCon(pyr_neuron[i].soma(0.5)._ref_v, ls[j].esyn_AMPA ,10 , 2 , 2.0e-4 * mag1 , sec = pyr_neuron[i].soma))
                nclist.append(h.NetCon(pyr_neuron[i].soma(0.5)._ref_v, ls[j].esyn_NMDA ,10 , 2 , 2.0e-4 * mag2 , sec = pyr_neuron[i].soma))
                if mag1 == mag2 == purpose_magA:
                    connection_save_mag("PYR_LS", purpose_magA, i, j, sim_count, seed_con, seed_wei)
                if mag1 == mag2 == purpose_magB:
                    connection_save_mag("PYR_LS", purpose_magB, i, j, sim_count, seed_con, seed_wei) 
            #connection_save("PYR_LS", cell_num, sim_count)

        # connections from LS to GABA
        for i in range(ncells_ls):
            cell_num = np.random.randint(0,ncells_ms_gaba,input_ls_gaba)
            for j in cell_num:
                mag1 = choice(boot)
                nclist.append(h.NetCon(ls[i].soma(0.5)._ref_v, ms_gaba[j].isyn_GABA ,10 , 2 , 1.0e-6 * mag1 , sec = ls[i].soma))
                if mag1 == purpose_magA:
                    connection_save_mag("LS_GABA", purpose_magA, i, j, sim_count, seed_con, seed_wei)
                if mag1 == purpose_magB:
                    connection_save_mag("LS_GABA", purpose_magB, i, j, sim_count, seed_con, seed_wei) 
            #connection_save("LS_GABA", cell_num, sim_count)

        # connections from LS to Ach
        for i in range(ncells_ls):
            cell_num = np.random.randint(0,ncells_ms_ach,input_ls_ach)
            for j in cell_num:
                mag1 = choice(boot)
                nclist.append(h.NetCon(ls[i].soma(0.5)._ref_v, ms_ach[j].isyn_GABA ,10 , 2 , 1.0e-5 * mag1 , sec = ls[i].soma))
                if mag1 == purpose_magA:
                    connection_save_mag("LS_ACh", purpose_magA, i, j, sim_count, seed_con, seed_wei)
                if mag1 == purpose_magB:
                    connection_save_mag("LS_ACh", purpose_magB, i, j, sim_count, seed_con, seed_wei) 
            #connection_save("LS_ACh", cell_num, sim_count)







        
        # preparation for LFP

        gap_junction = [h.gap(1, sec = LFP_neuron.soma) for i in range(ncells_p)]
        for i in range(ncells_p):
            gap_junction[i].r = 100
            h.setpointer(pyr_neuron[i].ap_dend3(1)._ref_v, 'vgap', gap_junction[i])

        revgap_junction = [h.revgap(1, sec = LFP_neuron.soma) for i in range(ncells_p)]
        for i in range(ncells_p):
            revgap_junction[i].r = 100
            h.setpointer(pyr_neuron[i].ba_dend(0)._ref_v, 'vgap', revgap_junction[i])

        revgap_junction2 = h.revgap(1, sec = LFP_neuron2.soma)
        revgap_junction2.r = 100
        h.setpointer(LFP_neuron.soma(0)._ref_v, 'vgap', revgap_junction2)
              





        seed = seed_poisson_timing
        #seed = 6574487
        print(f"seed_poisson_timing = {seed}")

        # random backgroud activity according to Poisson process ( HPC )

        stim1 = [Kmodel.Poistim1(tstop) for i in range(ncells_p)]
        random_weight = boot_weight(0.012e-3)
        for j in range(ncells_p):
            nclist.append(h.NetCon(stim1[j].poistim, pyr_neuron[j].isyn_GABA_back1 ,0 , 0 , choice(random_weight)))

        rds1 = [h.Random() for i in range(ncells_p)]
        for j in range(ncells_p):
            rds1[j].negexp(1)           
            rds1[j].MCellRan4(seed + j ,seed + j)		
            stim1[j].poistim.noiseFromRandom(rds1[j])

        stim2 = [Kmodel.Poistim2(tstop) for i in range(ncells_p)]
        random_weight = boot_weight(6.5e-3)  # baseline 6.5e-3
        for j in range(ncells_p):
            nclist.append(h.NetCon(stim2[j].poistim, pyr_neuron[j].esyn_NMDA_back1 ,0 , 0 , choice(random_weight)))

        rds2 = [h.Random() for i in range(ncells_p)]
        for j in range(ncells_p):
            rds2[j].negexp(1)           
            rds2[j].MCellRan4(seed + 1000 + j, seed + 1000 + j)		
            stim2[j].poistim.noiseFromRandom(rds2[j])

        stim3 = [Kmodel.Poistim1(tstop) for i in range(ncells_p)]
        random_weight = boot_weight(0.05e-3)  # baseline 0.05e-3
        for j in range(ncells_p):
            nclist.append(h.NetCon(stim3[j].poistim, pyr_neuron[j].esyn_AMPA_back1 ,0 , 0 , choice(random_weight)))

        rds3 = [h.Random() for i in range(ncells_p)]
        for j in range(ncells_p):
            rds3[j].negexp(1)           
            rds3[j].MCellRan4(seed + 2000 + j, seed + 2000 + j)		
            stim3[j].poistim.noiseFromRandom(rds3[j])

        stim4 = [Kmodel.Poistim1(tstop) for i in range(ncells_p)]
        random_weight = boot_weight(0.012e-3)
        for j in range(ncells_p):
            nclist.append(h.NetCon(stim4[j].poistim, pyr_neuron[j].isyn_GABA_back2 ,0 , 0 , choice(random_weight)))

        rds4 = [h.Random() for i in range(ncells_p)]
        for j in range(ncells_p):
            rds4[j].negexp(1)           
            rds4[j].MCellRan4(seed + 3000 + j,seed + 3000 + j)		
            stim4[j].poistim.noiseFromRandom(rds4[j])

        stim5 = [Kmodel.Poistim1(tstop) for i in range(ncells_p)]
        random_weight = boot_weight(0.05e-3)
        for j in range(ncells_p):
            nclist.append(h.NetCon(stim5[j].poistim, pyr_neuron[j].esyn_AMPA_back2 ,0 , 0 , choice(random_weight)))

        rds5 = [h.Random() for i in range(ncells_p)]
        for j in range(ncells_p):
            rds5[j].negexp(1)           
            rds5[j].MCellRan4(seed + 4000 + j, seed + 4000 + j)		
            stim5[j].poistim.noiseFromRandom(rds5[j])

        stim6 =  [Kmodel.Poistim1(tstop) for i in range(ncells_b)]
        random_weight = boot_weight(0.02e-3)
        for j in range(ncells_b):
            nclist.append(h.NetCon(stim6[j].poistim, bas_neuron[j].esyn_AMPA_back ,0 , 0 , choice(random_weight)))

        rds6 = [h.Random() for i in range(ncells_b)]
        for j in range(ncells_b):
            rds6[j].negexp(1)           
            rds6[j].MCellRan4(seed + 5000 + j,seed + 5000 + j)		
            stim6[j].poistim.noiseFromRandom(rds6[j])

        stim7 =  [Kmodel.Poistim1(tstop) for i in range(ncells_b)]
        random_weight = boot_weight(0.2e-3)
        for j in range(ncells_b):
            nclist.append(h.NetCon(stim7[j].poistim, bas_neuron[j].isyn_GABA_back ,0 , 0 , choice(random_weight)))

        rds7 = [h.Random() for i in range(ncells_b)]
        for j in range(ncells_b):
            rds7[j].negexp(1)           
            rds7[j].MCellRan4(seed + 6000 + j, seed + 6000 + j)		
            stim7[j].poistim.noiseFromRandom(rds7[j])

        stim8 = [Kmodel.Poistim1(tstop) for i in range(ncells_o)]
        random_weight = boot_weight(0.0625e-3)
        for j in range(ncells_o):
            nclist.append(h.NetCon(stim8[j].poistim, olm_neuron[j].esyn_AMPA_back ,0 , 0 , choice(random_weight)))

        rds8 = [h.Random() for i in range(ncells_o)]
        for j in range(ncells_o):
            rds8[j].negexp(1)           
            rds8[j].MCellRan4(seed + 7000 + j, seed + 7000 + j)		
            stim8[j].poistim.noiseFromRandom(rds8[j])

        stim9 =  [Kmodel.Poistim1(tstop) for i in range(ncells_o)]
        random_weight = boot_weight(0.2e-3)
        for j in range(ncells_o):
            nclist.append(h.NetCon(stim9[j].poistim, olm_neuron[j].isyn_GABA_back ,0 , 0 , choice(random_weight)))

        rds9 = [h.Random() for i in range(ncells_o)]
        for j in range(ncells_o):
            rds9[j].negexp(1)           
            rds9[j].MCellRan4(seed + 8000 + j, seed + 8000 + j)		
            stim9[j].poistim.noiseFromRandom(rds9[j])






        # random backgroud activity according to Poisson process ( LS )

        stim10 = [Kmodel.Poistim1(tstop) for i in range(ncells_ls)]
        random_weight = boot_weight(0.05e-3)
        for j in range(ncells_ls):
            nclist.append(h.NetCon(stim10[j].poistim, ls[j].esyn_AMPA_back ,0 , 0 , choice(random_weight)))

        rds10 = [h.Random() for i in range(ncells_ls)]
        for j in range(ncells_ls):
            rds10[j].negexp(1)           
            rds10[j].MCellRan4(seed + 9000 + j, seed + 9000 + j)		
            stim10[j].poistim.noiseFromRandom(rds10[j])

        stim11 =  [Kmodel.Poistim2(tstop) for i in range(ncells_ls)]
        random_weight = boot_weight(6.5e-3)
        for j in range(ncells_ls):
            nclist.append(h.NetCon(stim11[j].poistim, ls[j].esyn_NMDA_back ,0 , 0 , choice(random_weight)))

        rds11 = [h.Random() for i in range(ncells_ls)]
        for j in range(ncells_ls):
            rds11[j].negexp(1)           
            rds11[j].MCellRan4(seed + 10000 + j, seed + 10000 + j)		
            stim11[j].poistim.noiseFromRandom(rds11[j])







        # random backgroud activity according to Poisson process ( MS )

        stim12 = [Kmodel.Poistim1(tstop) for i in range(ncells_ms_glu)]
        random_weight = boot_weight(0.02e-1)
        for j in range(ncells_ms_glu):
            nclist.append(h.NetCon(stim12[j].poistim, ms_glu[j].esyn_AMPA_back ,0 , 0 , choice(random_weight)))

        rds12 = [h.Random() for i in range(ncells_ms_glu)]
        for j in range(ncells_ms_glu):
            rds12[j].negexp(1)           
            rds12[j].MCellRan4(seed + 11000 + j, seed + 11000 + j)		
            stim12[j].poistim.noiseFromRandom(rds12[j])

        stim13 =  [Kmodel.Poistim1(tstop) for i in range(ncells_ms_glu)]
        random_weight = boot_weight(0.02e-3)
        for j in range(ncells_ms_glu):
            nclist.append(h.NetCon(stim13[j].poistim, ms_glu[j].isyn_GABA_back ,0 , 0 , choice(random_weight)))

        rds13 = [h.Random() for i in range(ncells_ms_glu)]
        for j in range(ncells_ms_glu):
            rds13[j].negexp(1)           
            rds13[j].MCellRan4(seed + 12000 + j, seed + 12000 + j)		
            stim13[j].poistim.noiseFromRandom(rds13[j])

        stim14 = [Kmodel.Poistim1(tstop) for i in range(ncells_ms_gaba)]
        random_weight = boot_weight(0.02e-3)
        for j in range(ncells_ms_gaba):
            nclist.append(h.NetCon(stim14[j].poistim, ms_gaba[j].esyn_AMPA_back ,0 , 0 , choice(random_weight)))

        rds14 = [h.Random() for i in range(ncells_ms_gaba)]
        for j in range(ncells_ms_gaba):
            rds14[j].negexp(1)           
            rds14[j].MCellRan4(seed + 13000 + j, seed + 13000 + j)		
            stim14[j].poistim.noiseFromRandom(rds14[j])

        stim15 =  [Kmodel.Poistim1(tstop) for i in range(ncells_ms_gaba)]
        random_weight = boot_weight(0.00002e-3)
        for j in range(ncells_ms_gaba):
            nclist.append(h.NetCon(stim15[j].poistim, ms_gaba[j].isyn_GABA_back ,0 , 0 , choice(random_weight)))

        rds15 = [h.Random() for i in range(ncells_ms_gaba)]
        for j in range(ncells_ms_gaba):
            rds15[j].negexp(1)           
            rds15[j].MCellRan4(seed + 14000 + j, seed + 14000 + j)		
            stim15[j].poistim.noiseFromRandom(rds15[j])

        stim16 = [Kmodel.Poistim1(tstop) for i in range(ncells_ms_ach)]
        random_weight = boot_weight(0.02e-3)
        for j in range(ncells_ms_ach):
            nclist.append(h.NetCon(stim16[j].poistim, ms_ach[j].esyn_AMPA_back ,0 , 0 , choice(random_weight)))

        rds16 = [h.Random() for i in range(ncells_ms_ach)]
        for j in range(ncells_ms_ach):
            rds16[j].negexp(1)           
            rds16[j].MCellRan4(seed + 15000 + j, seed + 15000 + j)		
            stim16[j].poistim.noiseFromRandom(rds16[j])

        stim17 =  [Kmodel.Poistim1(tstop) for i in range(ncells_ms_ach)]
        random_weight = boot_weight(0.000002e-3)
        for j in range(ncells_ms_ach):
            nclist.append(h.NetCon(stim17[j].poistim, ms_ach[j].isyn_GABA_back ,0 , 0 , choice(random_weight)))

        rds17 = [h.Random() for i in range(ncells_ms_ach)]
        for j in range(ncells_ms_ach):
            rds17[j].negexp(1)           
            rds17[j].MCellRan4(seed + 16000 + j, seed + 16000 + j)		
            stim17[j].poistim.noiseFromRandom(rds17[j])





        # MS input (implemented as a external input)
        stimMSinp1 = [Kmodel.Msinput(tstop) for i in range(ncells_b)]
        #random_weight = boot_weight(1.6e-3)
        for j in range(ncells_b):
            #nclist.append(h.NetCon(stim10[j].poistim, bas_neuron[j].isyn_GABA2, 0 , 0 , choice(random_weight)))
            nclist.append(h.NetCon(stimMSinp1[j].poistim, bas_neuron[j].isyn_GABA2, 0 , 0 , 1.6))  # Table 1.6e-3

        """
        rds10 = [h.Random() for i in range(ncells_b)]
        for j in range(ncells_b):
            rds1[j].negexp(1)           
            rds1[j].MCellRan4(seed + 9000 + j, seed + 9000 + j)		
            stim1[j].poistim.noiseFromRandom(rds1[j])
        """

        stimMSinp2 = [Kmodel.Msinput(tstop) for i in range(ncells_o)]
        #random_weight = boot_weight(1.6e-3)
        for j in range(ncells_o):
            #nclist.append(h.NetCon(stim11[j].poistim, olm_neuron[j].isyn_GABA, 0 , 0 , choice(random_weight)))
            nclist.append(h.NetCon(stimMSinp2[j].poistim, olm_neuron[j].isyn_GABA, 0 , 0 , 1.6))  # Table 1.6e-3

        """
        rds11 = [h.Random() for i in range(ncells_o)]
        for j in range(ncells_o):
            rds2[j].negexp(1)           
            rds2[j].MCellRan4(seed + 10000 + j, seed + 10000 + j)		
            stim2[j].poistim.noiseFromRandom(rds2[j])
        """






        # Current injection for baseline activity
        ic = [h.IClamp(0.5, sec = pyr_neuron[i].soma) for i in range(ncells_p)]

        for j in range(ncells_p):
            ic[j].delay = 0.0
            ic[j].dur = tstop
            ic[j].amp = 0.5 #nA

        ic2 = [h.IClamp(0.5, sec = olm_neuron[i].soma) for i in range(ncells_o)]

        for j in range(ncells_o):
            ic2[j].delay = 0.0
            ic2[j].dur = tstop
            ic2[j].amp = -0.025 #nA






        # simulation settings
        tv = h.Vector()
        tv.record(h._ref_t)

        tvec = h.Vector()
        idvec = h.Vector()

        tvec_LFP = h.Vector()
        idvec_LFP = h.Vector()

        tvec_ms = h.Vector()
        idvec_ms = h.Vector()

        tvec_ls = h.Vector()
        idvec_ls = h.Vector()




        # recording spike (raster)
        for i in range(ncells_p + ncells_b + ncells_o):
            nc = nclist[i]
            nc.record(tvec, idvec, i)

        for i in range(ncells_ms_gaba + ncells_ms_ach + ncells_ms_glu):
            nc_ms = nclist_MS[i]
            nc_ms.record(tvec_ms, idvec_ms, i)

        for i in range(ncells_ls):
            nc_ls = nclist_LS[i]
            nc_ls.record(tvec_ls, idvec_ls, i)





        """
        # recording soma Voltage
        vs_pyr = [h.Vector() for i in range(ncells_p)]
        for i in range(ncells_p):
            vs_pyr[i].record(pyr_neuron[i].soma(0.5)._ref_v)

        vs_bas = [h.Vector() for i in range(ncells_b)]
        for i in range(ncells_b):
            vs_bas[i].record(bas_neuron[i].soma(0.5)._ref_v)

        vs_olm = [h.Vector() for i in range(ncells_o)]
        for i in range(ncells_o):
            vs_olm[i].record(olm_neuron[i].soma(0.5)._ref_v)


        vs_gaba = [h.Vector() for i in range(ncells_ms_gaba)]
        for i in range(ncells_ms_gaba):
            vs_gaba[i].record(ms_gaba[i].soma(0.5)._ref_v)

        vs_ach = [h.Vector() for i in range(ncells_ms_ach)]
        for i in range(ncells_ms_ach):
            vs_ach[i].record(ms_ach[i].soma(0.5)._ref_v)

        vs_glu = [h.Vector() for i in range(ncells_ms_glu)]
        for i in range(ncells_ms_glu):
            vs_glu[i].record(ms_glu[i].soma(0.5)._ref_v)


        vs_ls = [h.Vector() for i in range(ncells_ls)]
        for i in range(ncells_ls):
            vs_ls[i].record(ls[i].soma(0.5)._ref_v)
        """


        vs_LFP = h.Vector()
        vs_LFP.record(LFP_neuron2.soma(0.5)._ref_v)



        """
        # recording dend Voltage
        vs_ap1 = [h.Vector() for i in range(ncells_p)]
        for i in range(ncells_p):
            vs_ap1[i].record(pyr_neuron[i].ap_dend1(0.5)._ref_v)

        vs_ap2 = [h.Vector() for i in range(ncells_p)]
        for i in range(ncells_p):
            vs_ap2[i].record(pyr_neuron[i].ap_dend2(0.5)._ref_v)

        vs_ap3 = [h.Vector() for i in range(ncells_p)]
        for i in range(ncells_p):
            vs_ap3[i].record(pyr_neuron[i].ap_dend3(0.5)._ref_v)

        vs_ba = [h.Vector() for i in range(ncells_p)]
        for i in range(ncells_p):
            vs_ba[i].record(pyr_neuron[i].ba_dend(0.5)._ref_v)
        """

        end = time.time()
        dif = end - start
        print(f"preparation : {dif // 60} minutes  {dif % 60 : .2f} seconds")
        prep_sum += dif



        # calculation
        print("calculating...")
        h.finitialize(v_init)
        start = time.time()
        neuron.run(tstop)
        end = time.time()
        dif = end - start
        print(f"calculation : {dif // 60} minutes  {dif % 60 : .2f} seconds")
        calc_sum += dif












        
        # analysis and visualization
        
        spikes = [np.empty(0) for i in range(ncells_p + ncells_b + ncells_o)]
        for i in range(int(tvec.size())):
            j = int(idvec.x[i])
            spikes[j] = np.append(spikes[j], tvec.x[i])

        f, ax = plt.subplots(3, sharex = True)
        colors_p = [[1,0,0] for i in range(ncells_p)]
        colors_b = [[0,0,1] for i in range(ncells_b)]
        colors_o = [[0,1,0] for i in range(ncells_o)]
        colors_pbo = colors_p + colors_b + colors_o
        ax[0].eventplot(spikes, colors = colors_pbo)



        tbin = 0.2
        nbin = int((tstop / tbin)) + 1
        ht = np.linspace(0, tstop, nbin)

        idvec_p_index = [i for i, x in enumerate(idvec) if 0 <= x <= 799]
        tvec_p = []
        for i in idvec_p_index:
            tvec_p.append(tvec[i])

        idvec_b_index = [i for i, x in enumerate(idvec) if 800 <= x <= 999]
        tvec_b = []
        for i in idvec_b_index:
            tvec_b.append(tvec[i])

        idvec_o_index = [i for i, x in enumerate(idvec) if 1000 <= x <= 1199]
        tvec_o = []
        for i in idvec_o_index:
            tvec_o.append(tvec[i])

        hg_p = np.zeros(nbin, dtype = int)
        for i in range(int(len(tvec_p))):
            ix = int(tvec_p[i]/ tbin)
            hg_p[ix] = hg_p[ix] + 1

        hg_b = np.zeros(nbin, dtype = int)
        for i in range(int(len(tvec_b))):
            ix = int(tvec_b[i]/ tbin)
            hg_b[ix] = hg_b[ix] + 1

        hg_o = np.zeros(nbin, dtype = int)
        for i in range(int(len(tvec_o))):
            ix = int(tvec_o[i]/ tbin)
            hg_o[ix] = hg_o[ix] + 1

        ax[1].plot(ht, hg_p, color = "red", label = "PYR")
        ax[1].plot(ht, hg_b, color = "blue", label = "BAS")
        ax[1].plot(ht, hg_o, color = "green", label = "OLM")
        ax[1].set_ylim(0,30)

        ax[2].plot(tv.as_numpy(), vs_LFP.as_numpy()/ncells_p)
        ax[2].set_xlim(tstart,tstop)
        #ax[2].set_ylim(0,2)  # Focus on little change of LFP.
        #ax[2].set_ylim(0.8, 3)



        ax[0].set_title("Raster", x = -0.1, y = 0.4, size = 25)
        ax[1].set_title("Histogram",  x = -0.1, y = 0.4, size = 10)
        ax[2].set_title("LFP\n(mV)",  x = -0.1, y = 0.4, size = 25) 

        plt.suptitle("HPC activity", size = 25, y = 0.955)
        plt.xlabel("Time (ms)", size = 25)
        ax[1].legend()
        plt.show()
        #plt.savefig(result_fldr + fig_file_name)



        """
        fig = plt.figure()

        ax1 = fig.add_subplot(3,3,1)
        ax1.plot(tv.as_numpy(), vs_pyr[200].as_numpy())
        ax2 = fig.add_subplot(3,3,2)
        ax2.plot(tv.as_numpy(), vs_pyr[400].as_numpy())
        ax3 = fig.add_subplot(3,3,3)
        ax3.plot(tv.as_numpy(), vs_pyr[600].as_numpy())


        ax4 = fig.add_subplot(3,3,4)
        ax4.plot(tv.as_numpy(), vs_bas[50].as_numpy())
        ax5 = fig.add_subplot(3,3,5)
        ax5.plot(tv.as_numpy(), vs_bas[100].as_numpy())
        ax6 = fig.add_subplot(3,3,6)
        ax6.plot(tv.as_numpy(), vs_bas[150].as_numpy())


        ax7 = fig.add_subplot(3,3,7)
        ax7.plot(tv.as_numpy(), vs_olm[50].as_numpy())
        ax8 = fig.add_subplot(3,3,8)
        ax8.plot(tv.as_numpy(), vs_olm[100].as_numpy())
        ax9 = fig.add_subplot(3,3,9)
        ax9.plot(tv.as_numpy(), vs_olm[150].as_numpy())


        ax1.set_title("pyr", x = -0.3, y = 0.4)
        ax4.set_title("bas", x = -0.3, y = 0.4)
        ax7.set_title("olm", x = -0.3, y = 0.4)
        plt.suptitle("Voltage of HPC cells", size = 25, y = 0.955)
        plt.show()
        """












        spikes_ms = [np.empty(0) for i in range(ncells_ms_gaba + ncells_ms_ach + ncells_ms_glu)]
        for i in range(int(tvec_ms.size())):
            j = int(idvec_ms.x[i])
            spikes_ms[j] = np.append(spikes_ms[j], tvec_ms.x[i])

        f, ax = plt.subplots(2, sharex = True)
        colors_gaba = [[0,1,0] for i in range(ncells_ms_gaba)]
        colors_ach = [[0,0,1] for i in range(ncells_ms_ach)]
        colors_glu = [[1,0,0] for i in range(ncells_ms_glu)]
        colors_ms = colors_gaba + colors_ach + colors_glu
        ax[0].eventplot(spikes_ms, colors = colors_ms)



        tbin = 0.2
        nbin = int((tstop / tbin)) + 1
        ht = np.linspace(0, tstop, nbin)

        idvec_gaba_index = [i for i, x in enumerate(idvec_ms) if 0 <= x <= ncells_ms_gaba - 1]
        tvec_gaba = []
        for i in idvec_gaba_index:
            tvec_gaba.append(tvec_ms[i])

        idvec_ach_index = [i for i, x in enumerate(idvec_ms) if ncells_ms_gaba <= x <= ncells_ms_gaba + ncells_ms_ach - 1]
        tvec_ach = []
        for i in idvec_ach_index:
            tvec_ach.append(tvec_ms[i])

        idvec_glu_index = [i for i, x in enumerate(idvec_ms) if ncells_ms_gaba + ncells_ms_ach <= x <= ncells_ms_gaba + ncells_ms_ach + ncells_ms_glu - 1]
        tvec_glu = []
        for i in idvec_glu_index:
            tvec_glu.append(tvec_ms[i])

        hg_gaba = np.zeros(nbin, dtype = int)
        for i in range(int(len(tvec_gaba))):
            ix = int(tvec_gaba[i]/ tbin)
            hg_gaba[ix] = hg_gaba[ix] + 1

        hg_ach = np.zeros(nbin, dtype = int)
        for i in range(int(len(tvec_ach))):
            ix = int(tvec_ach[i]/ tbin)
            hg_ach[ix] = hg_ach[ix] + 1

        hg_glu = np.zeros(nbin, dtype = int)
        for i in range(int(len(tvec_glu))):
            ix = int(tvec_glu[i]/ tbin)
            hg_glu[ix] = hg_glu[ix] + 1

        ax[1].plot(ht, hg_gaba, color = "green", label = "GABA")
        ax[1].plot(ht, hg_ach, color = "blue", label = "Ach")
        ax[1].plot(ht, hg_glu, color = "red", label = "Glu")


        ax[0].set_title("Raster", x = -0.1, y = 0.4, size = 25)
        ax[1].set_title("Histogram",  x = -0.1, y = 0.4, size = 10)

        plt.suptitle("MS activity", size = 25, y = 0.955)
        ax[1].legend()
        plt.xlabel("Time (ms)", size = 25)
        plt.show()




        """
        fig = plt.figure()

        ax1 = fig.add_subplot(3,3,1)
        ax1.plot(tv.as_numpy(), vs_gaba[1].as_numpy())
        ax2 = fig.add_subplot(3,3,2)
        ax2.plot(tv.as_numpy(), vs_gaba[5].as_numpy())
        ax3 = fig.add_subplot(3,3,3)
        ax3.plot(tv.as_numpy(), vs_gaba[10].as_numpy())


        ax4 = fig.add_subplot(3,3,4)
        ax4.plot(tv.as_numpy(), vs_ach[10].as_numpy())
        ax5 = fig.add_subplot(3,3,5)
        ax5.plot(tv.as_numpy(), vs_ach[20].as_numpy())
        ax6 = fig.add_subplot(3,3,6)
        ax6.plot(tv.as_numpy(), vs_ach[30].as_numpy())


        ax7 = fig.add_subplot(3,3,7)
        ax7.plot(tv.as_numpy(), vs_glu[15].as_numpy())
        ax8 = fig.add_subplot(3,3,8)
        ax8.plot(tv.as_numpy(), vs_glu[30].as_numpy())
        ax9 = fig.add_subplot(3,3,9)
        ax9.plot(tv.as_numpy(), vs_glu[45].as_numpy())


        ax1.set_title("GABA", x = -0.3, y = 0.4)
        ax4.set_title("Ach", x = -0.3, y = 0.4)
        ax7.set_title("Glu", x = -0.3, y = 0.4)
        plt.suptitle("Voltage of MS cells", size = 25, y = 0.955)
        plt.show()
        """












        spikes_ls = [np.empty(0) for i in range(ncells_ls)]
        for i in range(int(tvec_ls.size())):
            j = int(idvec_ls.x[i])
            spikes_ls[j] = np.append(spikes_ls[j], tvec_ls.x[i])

        f, ax = plt.subplots(2, sharex = True)
        colors_ls = [[0,1,0] for i in range(ncells_ls)]
        ax[0].eventplot(spikes_ls, colors = colors_ls)



        tbin = 0.2
        nbin = int((tstop / tbin)) + 1
        ht = np.linspace(0, tstop, nbin)

        idvec_ls_index = [i for i, x in enumerate(idvec_ls) if 0 <= x <= ncells_ls - 1]
        tvec_ls_gaba = []
        for i in idvec_ls_index:
            tvec_ls_gaba.append(tvec_ls[i])

        hg_ls = np.zeros(nbin, dtype = int)
        for i in range(int(len(tvec_ls_gaba))):
            ix = int(tvec_ls_gaba[i]/ tbin)
            hg_ls[ix] = hg_ls[ix] + 1


        ax[1].plot(ht, hg_ls, color = "green")


        ax[0].set_title("Raster", x = -0.1, y = 0.4, size = 25)
        ax[1].set_title("Histogram",  x = -0.1, y = 0.4, size = 15)

        plt.suptitle("LS activity", size = 25, y = 0.955)
        plt.xlabel("Time (ms)", size = 25)
        plt.show()




        """
        fig = plt.figure()

        ax1 = fig.add_subplot(3,3,1)
        ax1.plot(tv.as_numpy(), vs_ls[1].as_numpy())
        ax2 = fig.add_subplot(3,3,2)
        ax2.plot(tv.as_numpy(), vs_ls[4].as_numpy())
        ax3 = fig.add_subplot(3,3,3)
        ax3.plot(tv.as_numpy(), vs_ls[7].as_numpy())
        ax4 = fig.add_subplot(3,3,4)
        ax4.plot(tv.as_numpy(), vs_ls[10].as_numpy())
        ax5 = fig.add_subplot(3,3,5)
        ax5.plot(tv.as_numpy(), vs_ls[13].as_numpy())
        ax6 = fig.add_subplot(3,3,6)
        ax6.plot(tv.as_numpy(), vs_ls[16].as_numpy())
        ax7 = fig.add_subplot(3,3,7)
        ax7.plot(tv.as_numpy(), vs_ls[19].as_numpy())
        ax8 = fig.add_subplot(3,3,8)
        ax8.plot(tv.as_numpy(), vs_ls[22].as_numpy())
        ax9 = fig.add_subplot(3,3,9)
        ax9.plot(tv.as_numpy(), vs_ls[25].as_numpy())

        plt.suptitle("Voltage of LS cells (GABA)", size = 25, y = 0.955)
        plt.show()

        """













        """
        fig = plt.figure()

        ax1 = fig.add_subplot(5,3,1)
        ax1.plot(tv.as_numpy(), vs_ap3[100].as_numpy())
        ax2 = fig.add_subplot(5,3,2)
        ax2.plot(tv.as_numpy(), vs_ap3[400].as_numpy())
        ax3 = fig.add_subplot(5,3,3)
        ax3.plot(tv.as_numpy(), vs_ap3[700].as_numpy())
        ax4 = fig.add_subplot(5,3,4)
        ax4.plot(tv.as_numpy(), vs_ap2[100].as_numpy())
        ax5 = fig.add_subplot(5,3,5)
        ax5.plot(tv.as_numpy(), vs_ap2[400].as_numpy())
        ax6 = fig.add_subplot(5,3,6)
        ax6.plot(tv.as_numpy(), vs_ap2[700].as_numpy())
        ax7 = fig.add_subplot(5,3,7)
        ax7.plot(tv.as_numpy(), vs_ap1[100].as_numpy())
        ax8 = fig.add_subplot(5,3,8)
        ax8.plot(tv.as_numpy(), vs_ap1[400].as_numpy())
        ax9 = fig.add_subplot(5,3,9)
        ax9.plot(tv.as_numpy(), vs_ap1[700].as_numpy())
        ax10 = fig.add_subplot(5,3,10)
        ax10.plot(tv.as_numpy(), vs_pyr[100].as_numpy())
        ax11 = fig.add_subplot(5,3,11)
        ax11.plot(tv.as_numpy(), vs_pyr[400].as_numpy())
        ax12 = fig.add_subplot(5,3,12)
        ax12.plot(tv.as_numpy(), vs_pyr[700].as_numpy())
        ax13 = fig.add_subplot(5,3,13)
        ax13.plot(tv.as_numpy(), vs_ba[100].as_numpy())
        ax14 = fig.add_subplot(5,3,14)
        ax14.plot(tv.as_numpy(), vs_ba[400].as_numpy())
        ax15 = fig.add_subplot(5,3,15)
        ax15.plot(tv.as_numpy(), vs_ba[700].as_numpy())

        ax1.set_title("ap_3", x = -0.3, y = 0.4)
        ax4.set_title("ap_2", x = -0.3, y = 0.4)
        ax7.set_title("ap_1", x = -0.3, y = 0.4)
        ax10.set_title("soma", x = -0.3, y = 0.4)
        ax13.set_title("ba_dend", x = -0.3, y = 0.4)
        plt.suptitle("Voltage of HPC dendlite and soma", size = 25, y = 0.955)

        plt.show()
        """  



        
        # data output
        print("data outputting...")
        start = time.time()


        spikes = [np.empty(0) for i in range(ncells_p + ncells_b + ncells_o)]
        for i in range(int(tvec.size())):
            j = int(idvec.x[i])
            spikes[j] = np.append(spikes[j], tvec.x[i])

        spikes_ms = [np.empty(0) for i in range(ncells_ms_gaba + ncells_ms_ach + ncells_ms_glu)]
        for i in range(int(tvec_ms.size())):
            j = int(idvec_ms.x[i])
            spikes_ms[j] = np.append(spikes_ms[j], tvec_ms.x[i])

        spikes_ls = [np.empty(0) for i in range(ncells_ls)]
        for i in range(int(tvec_ls.size())):
            j = int(idvec_ls.x[i])
            spikes_ls[j] = np.append(spikes_ls[j], tvec_ls.x[i])



        with open("tmp/LFP/" + f"LFP{sim_count + 1}.csv" , "w", newline = "") as f:
            csv.writer(f).writerow(tv)
            csv.writer(f).writerow(vs_LFP.as_numpy()/ncells_p)
        
        with open("tmp/spike/" + f"spike_HPC{sim_count + 1}.csv", "w", newline = "") as f:
            csv.writer(f).writerow(tvec)
            csv.writer(f).writerow(np.array(idvec, dtype = "int32"))

        with open("tmp/spike/" + f"spike_MS{sim_count + 1}.csv", "w", newline = "") as f:
            csv.writer(f).writerow(tvec_ms)
            csv.writer(f).writerow(np.array(idvec_ms, dtype = "int32"))

        with open("tmp/spike/" + f"spike_LS{sim_count + 1}.csv", "w", newline = "") as f:
            csv.writer(f).writerow(tvec_ls)
            csv.writer(f).writerow(np.array(idvec_ls, dtype = "int32"))




        



        end = time.time()
        dif = end - start
        print(f"data outout : {dif // 60} minutes  {dif % 60 : .2f} seconds")
        data_sum += dif
        



        print(f"end {sim_count + 1} simulation")
        print()
        print()
        print()
        time.sleep(1)
           
    

    print()
    print(f"preparation : {prep_sum // 3600} hours  {prep_sum % 3600 // 60} minutes  {int(prep_sum % 3600 % 60)}seconds")
    print(f"calculation : {calc_sum // 3600} hours  {calc_sum % 3600 // 60} minutes  {int(calc_sum % 3600 % 60)}seconds")
    print(f"data output : {data_sum // 3600} hours  {data_sum % 3600 // 60} minutes  {int(data_sum % 3600 % 60)}seconds")
    print("all done")







if __name__ == '__main__':
    main_go()
