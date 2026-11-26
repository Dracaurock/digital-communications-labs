import numpy as np
import scipy.misc
import numpy as np
import scipy.signal.windows
import matplotlib.pyplot as plt
from scipy.signal import butter, lfilter

import random
import itertools

SAMPLE_PER_SYMBOL = 10
FECH = 10000 

def read_image(filename="Tux_NB_small.png"):
    return plt.imread(filename)[:,:,0]

def convert_image_to_bytes(filename="Tux_NB_small.png"):
    image = plt.imread(filename)
    image =np.round(image*255)
    image = image.astype('uint8')
    return np.reshape(image[:,:,0], image.shape[0] * image.shape[1]), image.shape[0], image.shape[1]

def bytes_to_bits(byte_array):
    return np.unpackbits(byte_array.view(np.uint8))

def binarize_message(message):
    return (message>0).astype(np.bool_)

def bits_to_bytes(bit_array):
    if bit_array.dtype!=bool:
        bit_array = binarize_message(bit_array)
    tmp_uint8 = np.packbits(bit_array.view(np.uint8))
    return np.array(tmp_uint8)

def convert_bytes_to_image(line,Y,X):
    line = line/255
    if (Y*X)>line.shape[0]:
        line = np.append(line, np.zeros( (Y*X) - line.shape[0] ) )
    if (Y*X)<line.shape[0]:
        line = line[0:X*Y]
    return np.reshape(line, (Y,X) )

def generer_signal_NRZ(msg, sps=SAMPLE_PER_SYMBOL):
    x = np.array([])
    pulse = np.zeros(sps)
    pulse_one = np.ones(sps)
    pulse_minus_one = -np.ones(sps)
    for bit in msg:        
        if bit == 0:
            pulse = pulse_minus_one
        else:
            pulse = pulse_one
        x = np.concatenate((x, pulse)) # ajouter les échantillons au signal
    return x

def generer_signal_NRZ_IES(msg, sps=SAMPLE_PER_SYMBOL):
    # Mise en forme du signal à parti du message
    x = np.array([])
    for bit in msg:
        pulse = np.zeros(sps) # remplcaer periode pas SAMPLES_PER_SYMBOLE, beaucoup plus clair
        pulse[0] = bit*2-1 # définir la première valeur à 1 ou -1
        x = np.concatenate((x, pulse)) # ajouter les 8 échantillons au signal
    # Filtrage du signal
    # filter = srrcDesign(sps, 2, 0.35)
    filter = srrcDesign(sps, 2, 0.35)
    x_shaped = np.convolve(x, filter, 'same')    
    return x_shaped


def decode_nrz(signal, sps=SAMPLE_PER_SYMBOL):
    message = []
    for s in signal[int(sps/2)::sps]:
        if(s>0.0):
            message.append(1)
        else:
            message.append(0)
    return np.array(message)

def decode_nrz_ies(signal, sps=SAMPLE_PER_SYMBOL):
    message = []
    for s in signal[::sps]:
        if(s>0.0):
            message.append(1)
        else:
            message.append(0)
    return np.array(message)

def calculer_tf(signal):
    tf = (np.fft.rfft(signal*scipy.signal.windows.hamming(signal.shape[0])))/signal.shape[0]    
    module_tf = 20*np.log10(np.abs(tf))
    frequences = np.fft.rfftfreq(2*len(tf)-1,1.0/FECH)
    return  frequences,module_tf

def filtre_passe_bas(signal_entree,frequence_coupure ,ordre=2):
    b,a = scipy.signal.iirfilter(ordre, (2*frequence_coupure/FECH),btype='lowpass')
    signal_sortie = scipy.signal.filtfilt(b, a, signal_entree)
    return signal_sortie

def ajouter_bruit(message, sigma=0.1):
    return message + np.random.normal(0, sigma, message.shape[0])


def calcul_psnr(ref, img):
    err = np.sum(np.square(ref-img))
    energy = np.sum(np.square(ref))
    return 10*np.log10(energy/err)    


def compute_BER(reference, message):
    return ( (reference > 0.5) != (message > 0.5) ).sum() / float(reference.shape[0])

def butter_bandpass(lowcut, highcut, fs, order=2):
    return butter(order, [lowcut, highcut], fs=fs, btype='band')

def butter_bandpass_filter(data, lowcut, highcut, fs, order=5):
    b, a = butter_bandpass(lowcut, highcut, fs=FECH, order=order)
    y = lfilter(b, a, data)
    return y    

def filtrage_canal(message, highcut=3000):
    return butter_bandpass_filter(message, 10, highcut, FECH, 3)


def srrcDesign ( SPS, span, beta):
    # build the time indexing
    nList = np.arange(-span*SPS,(span*SPS)+1)
    # pre-allocate memory for weights
    weights = np.zeros(len(nList))
    # compute the weights on a sample by sample basis
    for index in range(len(nList)):
        # select the time index
        n = nList[index]
        # design equations
        if (n == 0):
            weights[index] = (1/np.sqrt(SPS))*((1-beta) + (4*beta/np.pi))
        elif (np.abs(n*4*beta) == SPS):
            weights[index] = (beta/np.sqrt(2*SPS))*( (1+(2/np.pi))*np.sin(np.pi/(4*beta)) + (1-(2/np.pi))*np.cos(np.pi/(4*beta)) )
        else:
            weights[index] = (1/np.sqrt(SPS))*( (np.sin(np.pi*n*(1-beta)/SPS)) + (4*beta*n/SPS)*(np.cos(np.pi*n*(1+beta)/SPS)) ) / ( (np.pi*n/SPS) * (1 - (4*beta*n/SPS)**2) )

    # scale the weights to 0 dB gain at f=0
    weights = weights/np.sqrt(SPS)

    return weights





# # Creation du filtre
# num_taps = 51
# beta = 0.35
# Ts = SAMPLE_PER_SYMBOL # Supposons que la fréquence d'échantillonnage soit de 1 Hz, donc que la période d'échantillonnage soit de 1, donc que la période du symbole soit de 8.
# t = np.arange(-24, 25) # n'oubliez pas que le nombre final n'est pas inclus
# h = 1/Ts*np.sinc(t/Ts) * np.cos(np.pi*beta*t/Ts) / (1 - (2*beta*t/Ts)**2)
