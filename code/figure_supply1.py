import main_work
import cross_spike
import cv

main_work.main_go()               # Run simulation according to seed values of purposed magnification weight
cross_spike.cross_correlogram()   # Based on connection and spike data, do cross_correlogram
cv.three_three_images()           # concatenate images 3×3
