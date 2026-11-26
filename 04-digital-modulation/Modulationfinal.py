from ModulationsNumeriques import *

# Génération du signal NRZ et modulation ASK
message = generer_NRZ()
signal_modulé = modulation_4_ASK(message)

# Affichage du signal dans le domaine temporel (zoom)
plt.figure(figsize=(10, 4))
plt.plot(temps[:1000], signal_modulé[:1000]) # Afficher les premiers échantillons pour zoomer
plt.xlabel("Temps (s)")
plt.ylabel("Amplitude")
plt.title("Signal modulé ASK (zoom temporel)")
plt.show()

# Calcul et affichage de la transformée de Fourier du signal modulé
frequences, gain_db = calculer_tf(signal_modulé)
plt.figure(figsize=(10, 4))
plt.plot(frequences, gain_db)
plt.xlim(0, 25000) # Limiter l'affichage à 25 kHz
plt.xlabel("Fréquence (Hz)")
plt.ylabel("Amplitude (dB)")
plt.title("Transformée de Fourier du signal modulé ASK")
plt.show()

# Calcul et affichage de la transformée de Fourier du signal modulé
frequences, gain_db = calculer_tf(signal_modulé)
plt.figure(figsize=(10, 4))
plt.plot(frequences, gain_db)
plt.xlim(30000, 70000) # Limiter l'affichage de 30 kHz à 70 kHz
plt.xlabel("Fréquence (Hz)")
plt.ylabel("Amplitude (dB)")
plt.title("Transformée de Fourier du signal modulé ASK")
plt.show()

# Appliquer un filtre passe-bas sur le message modulé
signal_filtree = filtre_passe_bas(signal_modulé, frequence_coupure=F_MESSAGE)

# Affichage du signal filtré dans le domaine temporel (zoom)
plt.figure(figsize=(10, 4))
plt.plot(temps[:1000], signal_filtree[:1000]) # Afficher les premiers échantillons pour zoomer
plt.xlabel("Temps (s)")
plt.ylabel("Amplitude")
plt.title("Signal modulé ASK filtré (zoom temporel)")
plt.show()

# Calcul et affichage de la transformée de Fourier du signal filtré
frequences, gain_db_filtree = calculer_tf(signal_filtree)
plt.figure(figsize=(10, 4))
plt.plot(frequences, gain_db_filtree)
plt.xlim(0, 25000) # Limiter l'affichage à 25 kHz
plt.xlabel("Fréquence (Hz)")
plt.ylabel("Amplitude (dB)")
plt.title("Transformée de Fourier du signal modulé ASK (filtré)")
plt.show()

# Calcul et affichage de la transformée de Fourier du signal filtré
frequences, gain_db_filtree = calculer_tf(signal_filtree)
plt.figure(figsize=(10, 4))
plt.plot(frequences, gain_db_filtree)
plt.xlim(30000, 70000) # Limiter l'affichage de 30 à 70 kHz
plt.xlabel("Fréquence (Hz)")
plt.ylabel("Amplitude (dB)")
plt.title("Transformée de Fourier du signal modulé ASK (filtré)")
plt.show()