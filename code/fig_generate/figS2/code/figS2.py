import main_workS2
main_workS2.main_go()


from lib import visual
visual.Visualize()

from lib import FFT_bar
FFT_bar.FFT()
#FFT_bar.FFT_multi()


from lib import firing_rate
firing_rate.FR()