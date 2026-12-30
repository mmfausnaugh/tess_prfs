#!/usr/bin/env python
import scipy as sp
from scipy.ndimage import gaussian_filter
from astropy.io import fits
import glob

#imlist = sp.genfromtxt('dates',usecols=(0),dtype=str) 
imlist = glob.glob('tess-prf-phot*fits')

for im in imlist:
    print(im)
    data = fits.open(im)[0].data
#    sdata = gaussian_filter(data,0.45,mode='constant')
    sdata = gaussian_filter(data,0.9,mode='constant')
#    sdata = gaussian_filter(data,1.8,mode='constant')
    fits.writeto('smooth_'+im,sdata,overwrite=True)
