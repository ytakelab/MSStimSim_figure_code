"""
This is depicting bar graph of CL stim (+, +, +) various delay.
Most left is CL stim off(-, -, -), and others are delay 10ms-70ms.

These LFP and spike data were came from main_work_NewCLoff, main_work_NewCL10, - main_work_NewCL70.py . 

"""

from lib import FFT
FFT.FFT_VariousDelay()

from lib import FR
FR.FR_VariousDelay()

