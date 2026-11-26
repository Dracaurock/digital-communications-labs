import numpy as np
import matplotlib.pyplot as plt
import scipy
import scipy.fftpack
import scipy.misc

image_source = plt.imread("Maison.bmp")

def dct2(a):
    return scipy.fftpack.dct( scipy.fftpack.dct( a, axis=0, norm='ortho' ), axis=1, norm='ortho' )

def idct2(a):
    return scipy.fftpack.idct( scipy.fftpack.idct( a, axis=0 , norm='ortho'), axis=1 , norm='ortho')

print(idct2(image_source))

def reduction_dct(dct, seuil):
    dct_ = dct*(np.abs(dct)>seuil)
    return dct_

def compte_zeros(dct):
    nb_zeros = dct.size - np.count_nonzero(dct)
    return nb_zeros

# https://en.wikipedia.org/wiki/Peak_signal-to-noise_ratio
def calcul_psnr(ref, img):
    MSE = np.mean((ref-img)**2)
    return 20*np.log10(np.max(np.max(ref))) - 10*np.log10(MSE)
