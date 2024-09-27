# p148

import matplotlib.pyplot as plt
plt.rcParams["font.family"] = "Arial"
plt.rcParams["font.size"] = 12
plt.rcParams['figure.subplot.bottom'] = 0.15

def FFT():

	loop = 800

	import matplotlib.pyplot as plt
	import numpy as np
	from scipy import signal
	import scipy.stats as stats
	import csv
	from statsmodels.sandbox.stats.multicomp import multipletests

	delta_amp_list = [[] for i in range(8)]
	theta_amp_list = [[] for i in range(8)]
	beta_amp_list = [[] for i in range(8)]
	gamma_amp_list = [[] for i in range(8)]
	delta_theta_amp_list = [[] for i in range(8)]

	for id in range(1, loop + 1):
		V_csv = np.loadtxt(f'./tmp/LFP/LFP{id}.csv', delimiter=',')

		tv = V_csv[0][2000:]                  # time    [tstart(NEURON) / h.dt(NEURON) :]
		LFP = V_csv[1][2000:]

		#print(f"{len(LFP) = }")

		N = 2 ** 13                    # number of sample      N should be 2 ** x    and    N < len(LFP)
		dt = 0.0001                    # Sampling time [s]     h.dt(NEURON) / 1000
		fn = 1/(dt * 2)                # Nyquist frequency

		#print(f"{N = }")

		LFP = LFP[:N]

		# anti aliasing filter (low pass filter)
		fp = 4500                      
		fs = 5000                     
		gpass = 1                     
		gstop = 40                     

		Wp = fp/fn                     
		Ws = fs/fn


		Nn, Wn = signal.buttord(Wp, Ws, gpass, gstop)
		Nn = 3                                                    # Nn is Order of Butterworth filter.
		b1, a1 = signal.butter(Nn, Wn, "low")
		LFP_after_filter = signal.filtfilt(b1, a1, LFP)

		# window function process
		window_func = signal.windows.hann(N)
		LFP_after_window = LFP_after_filter * window_func


		# FFT
		F = np.fft.fft(LFP_after_window)            
		freq = np.fft.fftfreq(N, d=dt)     
		Amp = np.abs(F/(N/2))       

		# record amplitude of each frequency zone
		freq = freq[1:int(N/2)]
		Amp = Amp[1:int(N/2)]
		
		delta_index = np.where((1 <= freq) & (freq <= 3))[0]
		theta_index = np.where((3 <= freq) & (freq <= 14))[0]
		beta_index = np.where((14 <= freq) & (freq <= 30))[0]
		gamma_index = np.where((30 <= freq) & (freq <= 100))[0]
		delta_theta_index = np.where((1 <= freq) & (freq <= 13))[0]

		delta_amp = sum(Amp[np.min(delta_index) : np.max(delta_index) + 1])
		theta_amp = sum(Amp[np.min(theta_index) : np.max(theta_index) + 1])
		beta_amp = sum(Amp[np.min(beta_index) : np.max(beta_index) + 1])
		gamma_amp = sum(Amp[np.min(gamma_index) : np.max(gamma_index) + 1])
		delta_theta_amp = sum(Amp[np.min(delta_theta_index) : np.max(delta_theta_index) + 1])

		# save each frequnency Amplitude in each projection pattern
		delta_amp_list[(id - 1) % 8].append(delta_amp)
		theta_amp_list[(id - 1) % 8].append(theta_amp)
		beta_amp_list[(id - 1) % 8].append(beta_amp)
		gamma_amp_list[(id - 1) % 8].append(gamma_amp)
		delta_theta_amp_list[(id - 1) % 8].append(delta_theta_amp)

        
		# FigS4cを書くために必要なだけの、各8パターンにおけるデルタ波＆シータ波のAmplitude
		with open(f"figS4c_delta_theta.csv", 'w', newline='') as csvfile:
			csvwriter = csv.writer(csvfile)
			for row in delta_theta_amp_list:
				csvwriter.writerow(row)





	#calculate mean and SD

	delta_mean = [np.mean(delta_amp_list[i]) for i in range(8)]
	theta_mean = [np.mean(theta_amp_list[i]) for i in range(8)]
	beta_mean = [np.mean(beta_amp_list[i]) for i in range(8)]
	gamma_mean = [np.mean(gamma_amp_list[i]) for i in range(8)]
	delta_theta_mean = [np.mean(delta_theta_amp_list[i]) for i in range(8)]

	delta_std = [np.std(delta_amp_list[i]) for i in range(8)]
	theta_std = [np.std(theta_amp_list[i]) for i in range(8)]
	beta_std = [np.std(beta_amp_list[i]) for i in range(8)]
	gamma_std = [np.std(gamma_amp_list[i]) for i in range(8)]
	delta_theta_std = [np.std(delta_theta_mean[i]) for i in range(8)]
	
	error_bar_set = dict(lw = 1, capthick = 1, capsize = 20)
	
	
	# t-test and bonferroni
	p_value_delta = []
	p_value_theta = []
	p_value_beta = []
	p_value_gamma = []
	p_value_delta_theta = []

	t_value_delta = []
	t_value_theta = []
	t_value_beta = []
	t_value_gamma = []
	t_value_delta_theta = []
	
	free_delta = []  # degree of freedom
	free_theta = []
	free_beta = []
	free_gamma = []
	free_delta_theta = []
	
	def t_test(p_value_list, t_value_list, free, F_amp_list):
		for i in range(1, 8):
			p_value_list.append(stats.ttest_ind(F_amp_list[0], F_amp_list[i])[1])
			t_value_list.append(stats.ttest_ind(F_amp_list[0], F_amp_list[i])[0])
			free.append(len(F_amp_list[0]) + len(F_amp_list[i]) - 2)
			
	
	def bonferroni(p_value_list):
		result = multipletests(p_value_list, method = "bonferroni")
		return result[1]  # this is np.array consisted of p-value(after bonferroni)
		
	t_test(p_value_delta, t_value_delta, free_delta, delta_amp_list)
	t_test(p_value_theta, t_value_theta, free_theta, theta_amp_list)
	t_test(p_value_beta, t_value_beta, free_beta, beta_amp_list)
	t_test(p_value_gamma, t_value_gamma, free_gamma, gamma_amp_list)
	t_test(p_value_delta_theta, t_value_delta_theta, free_delta_theta, delta_theta_amp_list)
	
	p_delta_bon = bonferroni(p_value_delta)    # p-value of after bonferroni test (delta) 
	p_theta_bon = bonferroni(p_value_theta)
	p_beta_bon = bonferroni(p_value_beta)
	p_gamma_bon = bonferroni(p_value_gamma)
	p_delta_theta_bon = bonferroni(p_value_delta_theta)
	
	with open(f"./tmp/FFT/delta_ttest.csv", "w", newline = "") as f:
		csv.writer(f).writerow(p_delta_bon)
		csv.writer(f).writerow(t_value_delta)
		csv.writer(f).writerow(free_delta)
	with open(f"./tmp/FFT/theta_ttest.csv", "w", newline = "") as f:
		csv.writer(f).writerow(p_theta_bon)
		csv.writer(f).writerow(t_value_theta)
		csv.writer(f).writerow(free_theta)
	with open(f"./tmp/FFT/beta_ttest.csv", "w", newline = "") as f:
		csv.writer(f).writerow(p_beta_bon)
		csv.writer(f).writerow(t_value_beta)
		csv.writer(f).writerow(free_beta)
	with open(f"./tmp/FFT/gamma_ttest.csv", "w", newline = "") as f:
		csv.writer(f).writerow(p_gamma_bon)
		csv.writer(f).writerow(t_value_gamma)
		csv.writer(f).writerow(free_gamma)
	with open(f"./tmp/FFT/delta_theta_ttest.csv", "w", newline = "") as f:
		csv.writer(f).writerow(p_delta_theta_bon)
		csv.writer(f).writerow(t_value_delta_theta)
		csv.writer(f).writerow(free_delta_theta)




	
	# prepare * mark according to p-value
	def prepare_mark(p_value_list):
		mark = []
		for p in p_value_list:
			if p <= 0.001:
				mark.append("*\n*\n*")
			elif p <= 0.01:
				mark.append("*\n*")
			elif p <= 0.05:
				mark.append("*")
			else:
				mark.append("")
		
		return mark
	
	mark_d = prepare_mark(p_delta_bon)
	mark_t = prepare_mark(p_theta_bon)
	mark_b = prepare_mark(p_beta_bon)
	mark_g = prepare_mark(p_gamma_bon)
	mark_dt = prepare_mark(p_delta_theta_bon)



	# depict bar graph
	def depict_bar(mean, std, filename, mark):
		fig, ax = plt.subplots()
		colors = ["white", "gray", "gray","gray","gray","gray","gray","gray"]
		x = np.arange(8)
		label = np.array(["+\n+\n+", "+\n-\n+", "+\n+\n-", "+\n-\n-", "-\n+\n+", "-\n-\n+", "-\n+\n-", "-\n-\n-"])
		ax.text(-0.1, -0.02, "Glu\nGABA\nACh", verticalalignment='top', transform=ax.transAxes)
		
		y = np.array([mean[i] for i in range(8)])
		e = np.array([std[i] for i in range(8)])
		plt.bar(x, y, 
		        yerr = e, 
		        tick_label = label,
		        error_kw = error_bar_set,
		        align = "center",
		        color = colors,
		        edgecolor = "black")
		
		
		loc_x = 0.95   # location of * mark
		loc_y = (max(y) + max(e)) * 1.025   # location of * mark
		for m in mark:
			plt.text(loc_x, loc_y, m)
			loc_x += 1
		
		y_height = (max(y) + max(e)) * 1.2   # y_axis limit
		plt.ylim(0, y_height)
		
		plt.gca().spines['right'].set_visible(False)
		plt.gca().spines['top'].set_visible(False)
		
		plt.title(f"{filename.capitalize()} band activity", y = 1.0)
		plt.ylabel("Amplitude (a.u)")
		plt.savefig(f"./tmp/FFT/HPC_FFT_{filename}.png", facecolor = "white", edgecolor = "coral")
		plt.savefig(f"./tmp/FFT/HPC_FFT_{filename}.svg", facecolor = "white", edgecolor = "coral")
		#plt.show()
		plt.close()

		with open(f"./tmp/FFT/{filename}_param.csv", "w", newline = "") as f:
			csv.writer(f).writerow(y)
			csv.writer(f).writerow(e)


	depict_bar(delta_mean, delta_std, "delta", mark_d)
	depict_bar(theta_mean, theta_std, "theta", mark_t)
	depict_bar(beta_mean, beta_std, "beta", mark_b)
	depict_bar(gamma_mean, gamma_std, "gamma", mark_g)
	depict_bar(delta_theta_mean, delta_theta_std, "delta_theta", mark_dt)
