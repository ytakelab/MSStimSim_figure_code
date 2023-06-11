from neuron import h
import neuron


class Pyramidal():
    def __init__(self):
        self.soma = h.Section()
        self.ap_dend1 = h.Section()
        self.ap_dend2 = h.Section()
        self.ap_dend3 = h.Section()
        self.ba_dend = h.Section()

        self.soma.L = 30
        self.soma.diam = 30
        self.soma.nseg = 1
        self.soma.insert('pas')
        self.soma(0.5).pas.g = 0.0000357
        self.soma.insert('nacurrent')
        self.soma.insert('kacurrent')
        self.soma.insert('kdrcurrent')
        self.soma.insert('hcurrent')
        self.soma(0.5).pas.e = -70
        self.soma.cm = 1
        self.soma.Ra = 150


        self.ap_dend1.L = 500
        self.ap_dend1.diam = 2
        self.ap_dend1.nseg = 1
        self.ap_dend1.insert("pas")
        self.ap_dend1(0.5).pas.g = 0.0000357
        self.ap_dend1.insert('nacurrent')
        self.ap_dend1.insert('kacurrent')
        self.ap_dend1.insert('kdrcurrent')
        self.ap_dend1.insert('hcurrent')
        self.ap_dend1(0.5).pas.e = -70 
        self.ap_dend1.cm = 1
        self.ap_dend1.Ra = 150

        self.ap_dend1(0.5).nacurrent.ki = 0.5
        self.ap_dend1(0.5).kacurrent.g  = 0.072
        self.ap_dend1(0.5).hcurrent.v50 = -82
        self.ap_dend1(0.5).hcurrent.g   = 0.0002


        self.ap_dend2.L = 500
        self.ap_dend2.diam = 2
        self.ap_dend2.nseg = 1
        self.ap_dend2.insert("pas")
        self.ap_dend2(0.5).pas.g = 0.0000357
        self.ap_dend2.insert('nacurrent')
        self.ap_dend2.insert('kacurrent')
        self.ap_dend2.insert('kdrcurrent')
        self.ap_dend2.insert('hcurrent')
        self.ap_dend2(0.5).pas.e = -70 
        self.ap_dend2.cm = 1
        self.ap_dend2.Ra = 150

        self.ap_dend2(0.5).nacurrent.ki = 0.5
        self.ap_dend2(0.5).kacurrent.g  = 0
        self.ap_dend2(0.5).kacurrent.gd = 0.120
        self.ap_dend2(0.5).hcurrent.v50 = -90
        self.ap_dend2(0.5).hcurrent.g   = 0.0004



        self.ap_dend3.L = 500
        self.ap_dend3.diam = 2
        self.ap_dend3.nseg = 1
        self.ap_dend3.insert("pas")
        self.ap_dend3(0.5).pas.g = 0.0000357
        self.ap_dend3.insert('nacurrent')
        self.ap_dend3.insert('kacurrent')
        self.ap_dend3.insert('kdrcurrent')
        self.ap_dend3.insert('hcurrent')
        self.ap_dend3(0.5).pas.e = -70 
        self.ap_dend3.cm = 1
        self.ap_dend3.Ra = 150

        self.ap_dend3(0.5).cm           = 2
        self.ap_dend3(0.5).pas.g        = 0.0000714
        self.ap_dend3(0.5).nacurrent.ki = 0.5
        self.ap_dend3(0.5).kacurrent.g  = 0
        self.ap_dend3(0.5).kacurrent.gd = 0.200		
        self.ap_dend3(0.5).hcurrent.v50 = -90
        self.ap_dend3(0.5).hcurrent.g   = 0.0007



        self.ba_dend.L = 500
        self.ba_dend.diam = 2
        self.ba_dend.nseg = 1
        self.ba_dend.insert("pas")
        self.ba_dend(0.5).pas.g = 0.0000357
        self.ba_dend.insert('nacurrent')
        self.ba_dend.insert('kacurrent')
        self.ba_dend.insert('kdrcurrent')
        self.ba_dend.insert('hcurrent')
        self.ba_dend(0.5).pas.e = -70 
        self.ba_dend.cm = 1
        self.ba_dend.Ra = 150

        self.ba_dend(0.5).nacurrent.ki  = 1



        self.ba_dend.connect(self.soma,0, 0)
        self.ap_dend1.connect(self.soma,0.5, 0)
        self.ap_dend2.connect(self.ap_dend1,1, 0)
        self.ap_dend3.connect(self.ap_dend2,1, 0)

        self.esyn_NMDA = h.MyExp2SynNMDABB(1.0, sec = self.ba_dend)
        self.esyn_NMDA.tau1 = 0.05
        self.esyn_NMDA.tau2 = 5.3
        self.esyn_NMDA.tau1NMDA = 15
        self.esyn_NMDA.tau2NMDA = 150
        self.esyn_NMDA.e = 0
        self.esyn_NMDA.r = 1

        self.esyn_AMPA = h.MyExp2SynBB(1.0, sec = self.ba_dend)
        self.esyn_AMPA.tau1 = 0.05
        self.esyn_AMPA.tau2 = 5.3
        self.esyn_AMPA.e = 0

        self.isyn_GABA = h.MyExp2SynBB(0.5, sec = self.soma)
        self.isyn_GABA.tau1 = 0.07
        self.isyn_GABA.tau2 = 9.1
        self.isyn_GABA.e = -80

        self.isyn_GABA2 = h.MyExp2SynBB(0.5, sec = self.ap_dend2)
        self.isyn_GABA2.tau1 = 0.2
        self.isyn_GABA2.tau2 = 20
        self.isyn_GABA2.e = -80

        self.isyn_GABA_back1 = h.MyExp2SynBB(0.5, sec = self.ap_dend3)
        self.isyn_GABA_back1.tau1 = 0.07
        self.isyn_GABA_back1.tau2 = 9.1
        self.isyn_GABA_back1.e = -80

        self.esyn_NMDA_back1 = h.MyExp2SynNMDABB(0.5, sec = self.ap_dend3)
        self.esyn_NMDA_back1.tau1 = 0.05
        self.esyn_NMDA_back1.tau2 = 5.3
        self.esyn_NMDA_back1.tau1NMDA = 15
        self.esyn_NMDA_back1.tau2NMDA = 150
        self.esyn_NMDA_back1.e = 0
        self.esyn_NMDA_back1.r = 1

        self.esyn_AMPA_back1 = h.MyExp2SynBB(0.5, sec = self.ap_dend3)
        self.esyn_AMPA_back1.tau1 = 0.05
        self.esyn_AMPA_back1.tau2 = 5.3
        self.esyn_AMPA_back1.e = 0

        self.isyn_GABA_back2 = h.MyExp2SynBB(0.5, sec = self.soma)
        self.isyn_GABA_back2.tau1 = 0.07
        self.isyn_GABA_back2.tau2 = 9.1
        self.isyn_GABA_back2.e = -80

        self.esyn_AMPA_back2 = h.MyExp2SynBB(0.5, sec = self.soma)
        self.esyn_AMPA_back2.tau1 = 0.05
        self.esyn_AMPA_back2.tau2 = 5.3
        self.esyn_AMPA_back2.e = 0

        self.esyn_Nicotine = h.SACexc2(0.5, sec = self.ap_dend2)

        self.esyn_Muscarine = h.MyExp2SynBB(0.5, sec = self.ap_dend2) 
        self.esyn_Muscarine.tau1 = 2500
        self.esyn_Muscarine.tau2 = 27500
        self.esyn_Muscarine.e = 0

        self.esyn_NMDA_MS = h.MyExp2SynNMDABB(0.5, sec = self.soma)
        self.esyn_NMDA_MS.tau1 = 0.05
        self.esyn_NMDA_MS.tau2 = 5.3
        self.esyn_NMDA_MS.tau1NMDA = 15
        self.esyn_NMDA_MS.tau2NMDA = 150
        self.esyn_NMDA_MS.e = 0
        self.esyn_NMDA_MS.r = 1

        self.esyn_AMPA_MS = h.MyExp2SynBB(0.5, sec = self.soma)
        self.esyn_AMPA_MS.tau1 = 0.05
        self.esyn_AMPA_MS.tau2 = 5.3
        self.esyn_AMPA_MS.e = 0






class Basket():
    def __init__(self):
        self.soma = h.Section()

        self.soma.L = 300
        self.soma.diam = 30
        self.soma.nseg = 1
        self.soma.cm = 1  #uF/cm2
        self.soma.insert('pas')
        self.soma.e_pas = -65
        self.soma.g_pas = 0.1e-3    # S/cm2

        self.soma.insert('Nafbwb')
        self.soma.insert('Kdrbwb')

        self.soma.insert('nacurrent')
        self.soma.insert('kacurrent')
        self.soma.insert('kdrcurrent')

        self.esyn_NMDA = h.MyExp2SynNMDABB(0.5, sec = self.soma)
        self.esyn_NMDA.tau1 = 0.05
        self.esyn_NMDA.tau2 = 5.3
        self.esyn_NMDA.tau1NMDA = 15
        self.esyn_NMDA.tau2NMDA = 150
        self.esyn_NMDA.e = 0
        self.esyn_NMDA.r = 1

        self.esyn_AMPA = h.MyExp2SynBB(0.5, sec = self.soma)
        self.esyn_AMPA.tau1 = 0.05
        self.esyn_AMPA.tau2 = 5.3
        self.esyn_AMPA.e = 0

        self.isyn_GABA = h.MyExp2SynBB(0.5, sec = self.soma)
        self.isyn_GABA.tau1 = 0.07
        self.isyn_GABA.tau2 = 9.1
        self.isyn_GABA.e = -80

        self.isyn_GABA2 = h.MyExp2SynBB(0.5, sec = self.soma)
        self.isyn_GABA2.tau1 = 20
        self.isyn_GABA2.tau2 = 40
        self.isyn_GABA2.e = -80

        self.isyn_GABA_back = h.MyExp2SynBB(0.5, sec = self.soma)
        self.isyn_GABA_back.tau1 = 0.07
        self.isyn_GABA_back.tau2 = 9.1
        self.isyn_GABA_back.e = -80

        self.esyn_AMPA_back = h.MyExp2SynBB(0.5, sec = self.soma)
        self.esyn_AMPA_back.tau1 = 0.05
        self.esyn_AMPA_back.tau2 = 5.3
        self.esyn_AMPA_back.e = 0

        self.esyn_Nicotine = h.SACexc2(0.5, sec = self.soma)

        self.esyn_Muscarine = h.MyExp2SynBB(0.5, sec = self.soma) 
        self.esyn_Muscarine.tau1 = 2500
        self.esyn_Muscarine.tau2 = 27500
        self.esyn_Muscarine.e = 0




class OLM():
    def __init__(self):
        self.soma = h.Section()

        self.soma.L = 30
        self.soma.diam = 100
        self.soma.nseg = 1
        self.soma.cm = 1
        self.soma.insert('pas')
        self.soma.e_pas = -65
        self.soma.g_pas = 0.1e-3    # S/cm2

        self.soma.insert('Nafbwb')
        self.soma.insert('Kdrbwb')

        self.soma.insert('Iholmw')
        self.soma.insert('Caolmw')
        self.soma.insert('ICaolmw')
        self.soma.insert('KCaolmw')

        self.soma.insert('nacurrent')
        self.soma.insert('kacurrent')
        self.soma.insert('kdrcurrent')

        self.esyn_NMDA = h.MyExp2SynNMDABB(0.5, sec = self.soma)
        self.esyn_NMDA.tau1 = 0.05
        self.esyn_NMDA.tau2 = 5.3
        self.esyn_NMDA.tau1NMDA = 15
        self.esyn_NMDA.tau2NMDA = 150
        self.esyn_NMDA.e = 0
        self.esyn_NMDA.r = 1

        self.esyn_AMPA = h.MyExp2SynBB(0.5, sec = self.soma)
        self.esyn_AMPA.tau1 = 0.05
        self.esyn_AMPA.tau2 = 5.3
        self.esyn_AMPA.e = 0

        self.isyn_GABA = h.MyExp2SynBB(0.5, sec = self.soma)
        self.isyn_GABA.tau1 = 20
        self.isyn_GABA.tau2 = 40
        self.isyn_GABA.e = -80

        self.isyn_GABA_back = h.MyExp2SynBB(0.5, sec = self.soma)
        self.isyn_GABA_back.tau1 = 0.07
        self.isyn_GABA_back.tau2 = 9.1
        self.isyn_GABA_back.e = -80

        self.esyn_AMPA_back = h.MyExp2SynBB(0.5, sec = self.soma)
        self.esyn_AMPA_back.tau1 = 0.05
        self.esyn_AMPA_back.tau2 = 5.3
        self.esyn_AMPA_back.e = 0

        self.esyn_Nicotine = h.SACexc2(0.5, sec = self.soma)

        self.esyn_Muscarine = h.MyExp2SynBB(0.5, sec = self.soma) 
        self.esyn_Muscarine.tau1 = 2500
        self.esyn_Muscarine.tau2 = 27500
        self.esyn_Muscarine.e = 0


class LFP_cell():
    def __init__(self):
        self.soma = h.Section()
        self.soma.L = 30
        self.soma.diam = 30
        self.soma.nseg = 1
        self.soma.insert('pas')
        self.soma.e_pas = 0








class Poistim1():
    def __init__(self, tstop):
        self.poistim = h.NetStim(0.5)

        self.poistim.interval = 1
        self.poistim.number = tstop / self.poistim.interval 
        self.poistim.start = 0
        self.poistim.noise = 1


class Poistim2():
    def __init__(self, tstop):
        self.poistim = h.NetStim(0.5)

        self.poistim.interval = 100
        self.poistim.number = tstop / self.poistim.interval 
        self.poistim.start = 0
        self.poistim.noise = 1




class Msinput():   # implemented as a external input
    def __init__(self, tstop):
        self.poistim = h.NetStim(0.5)

        self.poistim.interval = 150
        self.poistim.number = tstop / self.poistim.interval 
        self.poistim.start = 0
        self.poistim.noise = 0  # not random










class ms_gaba():
    def __init__(self):
        self.soma = h.Section()

        self.soma.L = 30
        self.soma.diam = 30
        self.soma.nseg = 1
        self.soma.cm = 1
        self.soma.insert('hh')
        self.soma.insert("Ih")


        self.esyn_NMDA = h.MyExp2SynNMDABB(0.5, sec = self.soma)
        self.esyn_NMDA.tau1 = 0.05
        self.esyn_NMDA.tau2 = 5.3
        self.esyn_NMDA.tau1NMDA = 15
        self.esyn_NMDA.tau2NMDA = 150
        self.esyn_NMDA.e = 0
        self.esyn_NMDA.r = 1

        self.esyn_AMPA = h.Exp2Syn(0.5, sec = self.soma)
        self.esyn_AMPA.tau1 = 0.05
        self.esyn_AMPA.tau2 = 5.3
        self.esyn_AMPA.e = 0



        self.isyn_GABA = h.Exp2Syn(0.5, sec = self.soma)
        self.isyn_GABA.tau1 = 0.05
        self.isyn_GABA.tau2 = 5.3
        self.isyn_GABA.e = -80

        self.esyn_Nicotine = h.SACexc2(0.5, sec = self.soma)

        self.esyn_Muscarine = h.MyExp2SynBB(0.5, sec = self.soma) 
        self.esyn_Muscarine.tau1 = 2500
        self.esyn_Muscarine.tau2 = 27500
        self.esyn_Muscarine.e = 0


        self.esyn_AMPA_back = h.Exp2Syn(0.5, sec = self.soma)
        self.esyn_AMPA_back.tau1 = 0.05
        self.esyn_AMPA_back.tau2 = 5.3
        self.esyn_AMPA_back.e = 0

        self.isyn_GABA_back = h.Exp2Syn(0.5, sec = self.soma)
        self.isyn_GABA_back.tau1 = 0.05
        self.isyn_GABA_back.tau2 = 5.3
        self.isyn_GABA_back.e = -80




class ms_ach():
    def __init__(self):
        self.soma = h.Section()

        self.soma.L = 30
        self.soma.diam = 30
        self.soma.nseg = 1
        self.soma.cm = 1
        self.soma.insert('hh')


        self.esyn_NMDA = h.MyExp2SynNMDABB(0.5, sec = self.soma)
        self.esyn_NMDA.tau1 = 0.05
        self.esyn_NMDA.tau2 = 5.3
        self.esyn_NMDA.tau1NMDA = 15
        self.esyn_NMDA.tau2NMDA = 150
        self.esyn_NMDA.e = 0
        self.esyn_NMDA.r = 1

        self.esyn_AMPA = h.Exp2Syn(0.5, sec = self.soma)
        self.esyn_AMPA.tau1 = 0.05
        self.esyn_AMPA.tau2 = 5.3
        self.esyn_AMPA.e = 0

        self.isyn_GABA = h.Exp2Syn(0.5, sec = self.soma)
        self.isyn_GABA.tau1 = 0.05
        self.isyn_GABA.tau2 = 5.3
        self.isyn_GABA.e = -80

        self.esyn_AMPA_back = h.Exp2Syn(0.5, sec = self.soma)
        self.esyn_AMPA_back.tau1 = 0.05
        self.esyn_AMPA_back.tau2 = 5.3
        self.esyn_AMPA_back.e = 0

        self.isyn_GABA_back = h.Exp2Syn(0.5, sec = self.soma)
        self.isyn_GABA_back.tau1 = 0.05
        self.isyn_GABA_back.tau2 = 5.3
        self.isyn_GABA_back.e = -80



class ms_glu():
    def __init__(self):
        self.soma = h.Section()

        self.soma.L = 30
        self.soma.diam = 30
        self.soma.nseg = 1
        self.soma.cm = 1
        self.soma.insert('hh')


        self.esyn_Nicotine = h.SACexc2(0.5, sec = self.soma)

        self.esyn_Muscarine = h.MyExp2SynBB(0.5, sec = self.soma) 
        self.esyn_Muscarine.tau1 = 2500
        self.esyn_Muscarine.tau2 = 27500
        self.esyn_Muscarine.e = 0

        self.isyn_GABA = h.Exp2Syn(0.5, sec = self.soma)
        self.isyn_GABA.tau1 = 0.05
        self.isyn_GABA.tau2 = 5.3
        self.isyn_GABA.e = -80


        self.esyn_AMPA = h.Exp2Syn(0.5, sec = self.soma)
        self.esyn_AMPA.tau1 = 0.05
        self.esyn_AMPA.tau2 = 5.3
        self.esyn_AMPA.e = 0

        self.esyn_NMDA = h.MyExp2SynNMDABB(0.5, sec = self.soma)
        self.esyn_NMDA.tau1 = 0.05
        self.esyn_NMDA.tau2 = 5.3
        self.esyn_NMDA.tau1NMDA = 15
        self.esyn_NMDA.tau2NMDA = 150
        self.esyn_NMDA.e = 0
        self.esyn_NMDA.r = 1

        self.esyn_AMPA_back = h.Exp2Syn(0.5, sec = self.soma)
        self.esyn_AMPA_back.tau1 = 0.05
        self.esyn_AMPA_back.tau2 = 5.3
        self.esyn_AMPA_back.e = 0

        self.isyn_GABA_back = h.Exp2Syn(0.5, sec = self.soma)
        self.isyn_GABA_back.tau1 = 0.05
        self.isyn_GABA_back.tau2 = 5.3
        self.isyn_GABA_back.e = -80






class LS():    # Lateral Septum
    def __init__(self):
        self.soma = h.Section()

        self.soma.L = 30
        self.soma.diam = 30
        self.soma.nseg = 1
        self.soma.cm = 1
        self.soma.insert('hh')


        self.esyn_AMPA = h.Exp2Syn(0.5, sec = self.soma)
        self.esyn_AMPA.tau1 = 0.05
        self.esyn_AMPA.tau2 = 5.3
        self.esyn_AMPA.e = 0

        self.esyn_NMDA = h.MyExp2SynNMDABB(0.5, sec = self.soma)
        self.esyn_NMDA.tau1 = 0.05
        self.esyn_NMDA.tau2 = 5.3
        self.esyn_NMDA.tau1NMDA = 15
        self.esyn_NMDA.tau2NMDA = 150
        self.esyn_NMDA.e = 0
        self.esyn_NMDA.r = 1

        self.esyn_AMPA_back = h.Exp2Syn(0.5, sec = self.soma)
        self.esyn_AMPA_back.tau1 = 0.05
        self.esyn_AMPA_back.tau2 = 5.3
        self.esyn_AMPA_back.e = 0

        self.esyn_NMDA_back = h.MyExp2SynNMDABB(0.5, sec = self.soma)
        self.esyn_NMDA_back.tau1 = 0.05
        self.esyn_NMDA_back.tau2 = 5.3
        self.esyn_NMDA_back.tau1NMDA = 15
        self.esyn_NMDA_back.tau2NMDA = 150
        self.esyn_NMDA_back.e = 0
        self.esyn_NMDA_back.r = 1
