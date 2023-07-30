"""
This is depicting bar graph of CL stim (+, +, +) various delay.
Most left is CL stim off(-, -, -), and others are delay 10ms-70ms.  (or, 0ms, 20ms, 40ms, 60ms)

These LFP and spike data were came from main_work_NewCLoff, main_work_NewCL0, - main_work_NewCL70.py . 

"""

#from lib import FFT
#FFT.FFT_VariousDelay()  # CLoff, 10ms, 20ms, 30ms, ... 70ms

from lib import FR
#FR.FR_VariousDelay()   # CLoff, 10ms, 20ms, 30ms, ... 70ms
FR.FR_VariousDelay_0_20_40_60()  # CLoff, 0ms, 20ms, 40ms, 60ms

