import numpy as np
import matplotlib.pyplot as plt
from ModulationsNumeriques import *
# Paramètres de base
F_MESSAGE = 1000       # Fréquence du signal NRZ
F_PORTEUSE = 50000     # Fréquence de la porteuse pour ASK
DUREE = 0.01           # Durée en secondes du signal
ECHANTILLONNAGE = 1e6  # Fréquence d'échantillonnage

# Générer le temps avec le bon nombre d'échantillons pour la durée totale
t = np.arange(0, DUREE, 1 / ECHANTILLONNAGE)

# Fonction pour générer un signal NRZ aléatoire
def generer_NRZ(frequence, duree, echantillonnage):
    nb_symboles = int(duree * frequence)
    symboles = np.random.choice([0, 1], nb_symboles) * 2 - 1  # -1 pour 0, +1 pour 1
    signal = np.repeat(symboles, int(echantillonnage / frequence))
    return signal[:len(t)]

# Génération du signal NRZ
signal_nrz = generer_NRZ(F_MESSAGE, DUREE, ECHANTILLONNAGE)

# Affichage du signal NRZ (représentation temporelle)
plt.figure()
plt.plot(t[:1000], signal_nrz[:1000])
plt.title("Signal NRZ (Zoom)")
plt.xlabel("Temps (s)")
plt.ylabel("Amplitude")
plt.grid()
plt.show()

# Fonction de modulation d'amplitude (ASK)
def modulation_ASK(signal, frequence_porteuse, t):
    porteuse = np.cos(2 * np.pi * frequence_porteuse * t)
    return signal * porteuse

# Modulation ASK avec une porteuse de même longueur que le signal
signal_ask = modulation_ASK(signal_nrz, F_PORTEUSE, t)

# Affichage du signal ASK (représentation temporelle)
plt.figure()
plt.plot(t[:1000], signal_ask[:1000])
plt.title("Signal ASK (Zoom)")
plt.xlabel("Temps (s)")
plt.ylabel("Amplitude")
plt.grid()
plt.show()

# Calcul de la transformée de Fourier et affichage
def calculer_tf(signal, echantillonnage):
    tf = np.fft.fft(signal)
    freqs = np.fft.fftfreq(len(tf), d=1/echantillonnage)
    return freqs, 20 * np.log10(np.abs(tf))

# Transformée de Fourier pour le signal NRZ
freqs_nrz, tf_nrz = calculer_tf(signal_nrz, ECHANTILLONNAGE)
plt.figure()
plt.plot(freqs_nrz[(freqs_nrz >= 0) & (freqs_nrz <= 25000)], tf_nrz[(freqs_nrz >= 0) & (freqs_nrz <= 25000)])
plt.title("Transformée de Fourier du Signal NRZ")
plt.xlabel("Fréquence (Hz)")
plt.ylabel("Amplitude (dB)")
plt.grid()
plt.show()

# Transformée de Fourier pour le signal modulé ASK
freqs_ask, tf_ask = calculer_tf(signal_ask, ECHANTILLONNAGE)
plt.figure()
plt.plot(freqs_ask[(freqs_ask >= 30000) & (freqs_ask <= 70000)], tf_ask[(freqs_ask >= 30000) & (freqs_ask <= 70000)])
plt.title("Transformée de Fourier du Signal ASK")
plt.xlabel("Fréquence (Hz)")
plt.ylabel("Amplitude (dB)")
plt.grid()
plt.show()
