# MSStimSim_figure_code

OL-CL stimulation experiment into epilepsy by using NEURON simulator

## Getting Started

### Prerequisites
- [Python](https://www.python.org/)
- [NEURON](https://www.neuron.yale.edu/neuron/)

The codes have been tested with Python ver 3.8.5 and NEURON ver 8.0  
OS is Windows10.


### Installing
1. Install Python and NEURON.  
Python can be installed from one of the following page.  
https://www.python.org/  
https://www.anaconda.com/  (Anaconda)  
https://docs.conda.io/projects/miniconda/en/latest/  (Miniconda)  
NEURON can be installed this page.  
https://www.neuron.yale.edu/neuron/  
</br>

2. Clone [MSStimSim_figure_code](https://github.com/ytakelab/MSStimSim_figure_code). 

</br>  

- When *ModuleNotFoundError* occurs, you need to install required libraries by using pip or conda.
- If you want to add new .mod files, you have to do *mknrndll* in the directory where all .mod files exists and remake nrnmech.dll, and replace old nrnmech.dll with new one.

### How to use
Launch \code\main_work_**.py

( Caution )
- nrnmech.dll must be located in the same directory as main_work_**.py
- default setting  

  h.dt = 0.1   
  tstop = 2000ms  
  analysis 1000ms-2000ms

  (Baseline) n ＝ 1  
  (OL, CL stim into Baseline) n ＝ 50 × 8 pattern  
  (OL, CL stim into epilepsy) n ＝ 50 × 8 pattern  

  If you change these setting or n (simulation trials) from default, you should be careful of consistency with analysis code setting (FFT.py, FR.py).

### Regenerate paper figures
Your experiment data will be stored in /code/tmp/spike or /LFP. And, you run analysis codes in /code/lib folder, FFT or firingrate analysis result will be stored in tmp folder. If you want to regenerate figures of paper, after finishing experiments of each figure, you should move those raw data(spike and LFP) into /code/fig_generate/fig{fig_num}/OL or CL folder. So, you run fig{fig_num}.py in the directory, figures will be stored in result folder. 

### .mod files from other researchers
- Ih.mod(https://senselab.med.yale.edu/ModelDB/ShowModel?model=102288&file=%2fRichyandStarfish%2fIh.mod#tabs-2)
- SAC2RGCexc.mod(https://senselab.med.yale.edu/ModelDB/ShowModel?model=189347&file=%2fDSGC%2fSAC2RGCexc.mod#tabs-2)

<br>
<br>

(https://senselab.med.yale.edu/ModelDB/showmodel.cshtml?model=139421#tabs-2)
- kdrbwb.mod
- nafbwb.mod
- icaolmw.mod
- iholmw.mod
- kcaolmw.mod
- caolmw.mod
- CA1ika.mod
- CA1ih.mod
- CA1ina.mod
- CA1ikdr.mod
- MyExp2SynBB.mod
- MyExp2SynNMDA.mod
- MyExp2SynNMDABB.mod


<br>
<br>


(https://senselab.med.yale.edu/ModelDB/ShowModel?model=114047&file=/Basketcell/gap.mod#tabs-2)
- gap.mod
- revgap.mod (this was made from gap.mod)


## How to check validity of code

Since the code that I made should not show wrong behavior, I checked the validity of my code by passing it through the judge on Atcoder (https://atcoder.jp/), a world-renowned competitive programming site.<br>
(Strongly connected component decomposition) https://atcoder.jp/contests/practice2/submissions/44402458<br>
(Floyd–Warshall Algorithm) https://atcoder.jp/contests/typical-algorithm/submissions/36781149<br>
As confirmed by the above URL, it is confirmed that the code is performed correctly in all test cases.

## Tips of C++ speed up
When the Floyd-Warshall experiment was conducted later with C++, the calculation time was only about 1 minute and 30 seconds, which was about 10 times faster than Python.<br>
Unlike Python, which is an interpreted language, C++ is a compiled language and is known for its fast speed.<br>
We confirmed that the calculation results obtained with C++ were consistent with results obtained with Python.

## Authors

- **Yuichi Takeuchi PhD** - *Concept, Supervising* - [GitHub](https://github.com/yuichi-takeuchi)
- **Kota Itagaki** - *Initial work* - [GitHub](https://github.com/Itagaki-Kota)
- Affiliation: Faculty of Pharmaceutical Sciences, Hokkaido University, Japan
- E-mail: ytake@phar.kindai.ac.jp

## License
This project is licensed under the MIT License.

## References

- 	Neymotin SA, Lazarewicz MT, Sherif M, Contreras D, Finkel LH, Lytton WW. Ketamine Disrupts Theta Modulation of Gamma in a Computer Model of Hippocampus. Journal of Neuroscience. 2011 Aug;31(32):11733–43. 
- 	Takeuchi Y, Harangozó M, Pedraza L, Földi T, Kozák G, Li Q, et al. Closed-loop stimulation of the medial septum terminates epileptic seizures. Brain. 2021 Apr;144(3):885–908. 
- 	Sanjay M, Neymotin SA, Krothapalli SB. Impaired dendritic inhibition leads to epileptic activity in a computer model of CA3. Hippocampus. 2015 Nov;25(11):1336–50. 

- 	Poleg-Polsky A, Diamond JS. NMDA Receptors Multiplicatively Scale Visual Signals and Enhance Directional Motion Discrimination in Retinal Ganglion Cells. Neuron. 2016 Mar;89(6):1277–90. 
- 	Takeuchi Y, Nagy AJ, Barcsai L, Li Q, Ohsawa M, Mizuseki K, et al. The Medial Septum as a Potential Target for Treating Brain Disorders Associated With Oscillopathies. Frontiers in Neural Circuits. 2021;15. 
- 	Tsanov M. Differential and complementary roles of medial and lateral septum in the orchestration of limbic oscillations and signal integration. The European Journal of Neuroscience. 2018 Oct;48(8):2783–94. 
- 	Müller C, Remy S. Septo-hippocampal interaction. Cell and Tissue Research. 2018 Sep;373(3):565–75. 
- 	Lawrence JJ, Saraga F, Churchill JF, Statland JM, Travis KE, Skinner FK, et al. Somatodendritic Kv7/KCNQ/M channels control interspike interval in hippocampal interneurons. The Journal of Neuroscience: The Official Journal of the Society for Neuroscience. 2006 Nov;26(47):12325–38. 
- 	Saraga F, Ng L, Skinner FK. Distal gap junctions and active dendrites can tune network dynamics. Journal of Neurophysiology. 2006 Mar;95(3):1669–82. 
