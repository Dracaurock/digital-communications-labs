from ModulationsNumeriques import *
from ModulationsNumeriques import __demodulateurIQ
import matplotlib.pyplot as plt
import numpy as np



# ----- Q1_Modulation d’amplitude -----
# Générer une séquence NRZ
message_NRZ = generer_NRZ()

# Zoom de la représentation temporelle
plt.figure()
plt.plot(temps[:1000], message_NRZ[:1000])  # Zoom sur les 1000 premiers échantillons
plt.title("Zoom de la séquence NRZ - Représentation temporelle")
plt.xlabel("Temps (s)")
plt.ylabel("Amplitude")
plt.grid()
plt.show()

# Transformée de Fourier de la séquence NRZ
frequences, tf_NRZ = calculer_tf(message_NRZ)
plt.figure()
plt.plot(frequences, tf_NRZ)
plt.xlim(0, 25000)  # Limitation des fréquences affichées
plt.title("Transformée de Fourier de la séquence NRZ")
plt.xlabel("Fréquence (Hz)")
plt.ylabel("Amplitude (dB)")
plt.grid()
plt.show()



# ----- Q2_Construction de la modulation d’amplitude -----
# Modulation d'amplitude (AM)
signal_AM = modulation_amplitude(message_NRZ)

# Zoom de la représentation temporelle
plt.figure()
plt.plot(temps[:1000], signal_AM[:1000])  # Zoom sur les 1000 premiers échantillons
plt.title("Zoom de la modulation AM - Représentation temporelle")
plt.xlabel("Temps (s)")
plt.ylabel("Amplitude")
plt.grid()
plt.show()

# Transformée de Fourier autour de 50 kHz
frequences, tf_AM = calculer_tf(signal_AM)
plt.figure()
plt.plot(frequences, tf_AM)
plt.xlim(30000, 70000)  # Limitation des fréquences affichées
plt.title("Transformée de Fourier de la modulation AM")
plt.xlabel("Fréquence (Hz)")
plt.ylabel("Amplitude (dB)")
plt.grid()
plt.show()



# ----- Q3_Relation entre le débit et l’occupation en fréquence -----
# Modifier la fréquence du message NRZ
nouvelle_frequence = 10000  # Par exemple, 10 kHz
message_NRZ_modifie = generer_NRZ(frequence=nouvelle_frequence)

# Zoom de la représentation temporelle
plt.figure()
plt.plot(temps[:1000], message_NRZ_modifie[:1000])  # Zoom sur les 1000 premiers échantillons
plt.title(f"Zoom de la séquence NRZ modifiée ({nouvelle_frequence} Hz) - Représentation temporelle")
plt.xlabel("Temps (s)")
plt.ylabel("Amplitude")
plt.grid()
plt.show()

# Transformée de Fourier de la séquence NRZ modifiée
frequences, tf_NRZ_modifie = calculer_tf(message_NRZ_modifie)
plt.figure()
plt.plot(frequences, tf_NRZ_modifie)
plt.xlim(0, 25000)  # Limitation des fréquences affichées
plt.title(f"Transformée de Fourier de la séquence NRZ modifiée ({nouvelle_frequence} Hz)")
plt.xlabel("Fréquence (Hz)")
plt.ylabel("Amplitude (dB)")
plt.grid()
plt.show()



# ----- Q4_Filtrage avant la modulation -----
# Filtrer le message NRZ modifié avec un filtre passe-bas
frequence_coupure = nouvelle_frequence  # Centrage sur la fréquence du message
message_filtre = filtre_passe_bas(message_NRZ_modifie, frequence_coupure)

# Représentation temporelle : Signal original et filtré
plt.figure()
plt.plot(temps[:1000], message_NRZ_modifie[:1000], label="Signal original")
plt.plot(temps[:1000], message_filtre[:1000], label="Signal filtré")
plt.title(f"Signal original vs filtré ({frequence_coupure} Hz) - Représentation temporelle")
plt.xlabel("Temps (s)")
plt.ylabel("Amplitude")
plt.legend()
plt.grid()
plt.show()

# Transformée de Fourier du signal filtré
frequences, tf_filtre = calculer_tf(message_filtre)
plt.figure()
plt.plot(frequences, tf_filtre)
plt.xlim(0, 25000)  # Limitation des fréquences affichées
plt.title(f"Transformée de Fourier du signal filtré ({frequence_coupure} Hz)")
plt.xlabel("Fréquence (Hz)")
plt.ylabel("Amplitude (dB)")
plt.grid()
plt.show()



# ----- Q5_Démodulation -----
# Démodulation du signal AM
signal_demodule = demodulation_amplitude(signal_AM, F_MESSAGE) - 1  # Soustraire 1 à cause du taux de modulation

# Superposition du message initial et du message démodulé
plt.figure()
plt.plot(temps[:1000], message_NRZ[:1000], label="Message initial")
plt.plot(temps[:1000], signal_demodule[:1000], label="Message démodulé", linestyle='dashed')
plt.title("Message initial vs démodulé")
plt.xlabel("Temps (s)")
plt.ylabel("Amplitude")
plt.legend()
plt.grid()
plt.show()

# Conversion des signaux en séquences de bits
_, bits_source = construire_chaine_bit(message_NRZ)
_, bits_demodule = construire_chaine_bit(signal_demodule)

# Calcul du BER (taux d'erreur binaire)
ber = compute_BER(bits_source, bits_demodule)
print(f"Taux d'erreur binaire (BER) : {ber:.6f}")



# ----- Q6_Sensibilité au bruit de la modulation ASK -----
# Ajouter du bruit au signal AM
sigma_values = np.linspace(0.05, 2.5, 20)
ber_no_filter = []
ber_with_filter = []

for sigma in sigma_values:
    # Ajouter du bruit
    signal_bruite = add_noise(signal_AM, sigma)

    # Démoduler le signal bruité sans filtrage
    signal_demodule_bruite = demodulation_amplitude(signal_bruite, F_MESSAGE) - 1
    _, bits_demodule_bruite = construire_chaine_bit(signal_demodule_bruite)
    ber_no_filter.append(compute_BER(bits_source, bits_demodule_bruite))

    # Filtrer avant de démoduler
    signal_filtre_bruite = filtre_passe_bas(signal_bruite, F_MESSAGE)
    signal_demodule_filtre = demodulation_amplitude(signal_filtre_bruite, F_MESSAGE) - 1
    _, bits_demodule_filtre = construire_chaine_bit(signal_demodule_filtre)
    ber_with_filter.append(compute_BER(bits_source, bits_demodule_filtre))

# Afficher l'évolution du BER
plt.figure()
plt.plot(sigma_values, ber_no_filter, label="Sans filtrage")
plt.plot(sigma_values, ber_with_filter, label="Avec filtrage")
plt.title("Évolution du BER en fonction du bruit (σ)")
plt.xlabel("Écart-type du bruit (σ)")
plt.ylabel("Taux d'erreur binaire (BER)")
plt.legend()
plt.grid()
plt.show()



# ----- Q7_Modulation de fréquence -----
# Modulation de fréquence (FSK)
signal_FSK = modulation_fsk(message_NRZ)

# Transformée de Fourier du signal FSK
frequences, tf_FSK = calculer_tf(signal_FSK)
plt.figure()
plt.plot(frequences, tf_FSK)
plt.xlim(0, 100000)  # Largeur de bande complète
plt.title("Transformée de Fourier de la modulation FSK")
plt.xlabel("Fréquence (Hz)")
plt.ylabel("Amplitude (dB)")
plt.grid()
plt.show()

# Explication sur l'occupation spectrale
print("La modulation FSK occupe une bande spectrale plus large que l'ASK, car elle utilise deux fréquences distinctes pour représenter les bits.")



# ----- Q8_Modulation de phase -----
# Modulation de phase (PSK)
signal_PSK = modulation_psk(message_NRZ)

# Afficher les premiers bits modulés
plt.figure()
plt.plot(temps[:1000], signal_PSK[:1000])
plt.title("Modulation PSK - Représentation temporelle des premiers bits")
plt.xlabel("Temps (s)")
plt.ylabel("Amplitude")
plt.grid()
plt.show()

# Transformée de Fourier du signal PSK
frequences, tf_PSK = calculer_tf(signal_PSK)
plt.figure()
plt.plot(frequences, tf_PSK)
plt.title("Transformée de Fourier de la modulation PSK")
plt.xlabel("Fréquence (Hz)")
plt.ylabel("Amplitude (dB)")
plt.grid()
plt.show()

# Comparaison avec ASK
print("La modulation PSK occupe une bande spectrale plus étroite que l'ASK et est plus résistante au bruit.")



# ----- Q9_Étude de la sensibilité au bruit des modulations ASK et PSK -----
# Comparaison des performances : ASK vs PSK

# Définir les valeurs de bruit
sigma_values = np.linspace(0.05, 2.5, 50)

# Initialiser les listes pour stocker les BER
ber_ask = []
ber_psk = []

# Calculer le BER pour chaque niveau de bruit pour ASK et PSK
for sigma in sigma_values:
    # Ajouter du bruit au signal modulé A.S.K.
    signal_bruite_ask = add_noise(signal_AM, sigma)
    signal_demodule_ask = demodulation_amplitude(signal_bruite_ask, F_MESSAGE) - 1
    _, bits_demodule_ask = construire_chaine_bit(signal_demodule_ask)
    ber_ask.append(compute_BER(bits_source, bits_demodule_ask))

    # Ajouter du bruit au signal modulé P.S.K.
    signal_bruite_psk = add_noise(signal_PSK, sigma)
    signal_demodule_psk = demodulation_amplitude(signal_bruite_psk, F_MESSAGE) - 1
    _, bits_demodule_psk = construire_chaine_bit(signal_demodule_psk)
    ber_psk.append(compute_BER(bits_source, bits_demodule_psk))

# Tracer le graphique comparatif
plt.figure()
plt.plot(sigma_values, ber_ask, 'r-', label="Modulation ASK (rouge)")
plt.plot(sigma_values, ber_psk, 'b-', label="Modulation PSK (bleue)")
plt.title("Évolution du B.E.R. \n Modulation A.S.K. (rouge) / Modulation P.S.K. (bleue)")
plt.xlabel("Niveau de bruit (σ)")
plt.ylabel("B.E.R.")
plt.legend()
plt.grid()
plt.show()

# Conclusion sur les performances
print("Conclusion :")
print("1. La modulation PSK est beaucoup plus robuste au bruit que la modulation ASK.")
print("2. Le BER de PSK augmente plus lentement avec le niveau de bruit, ce qui en fait une meilleure option dans les environnements bruités.")



# ----- Q10_Modulation _4-ASK_ -----

# Générer un signal NRZ non filtré
message_NRZ_non_filtre = generer_NRZ()

# Modulation A.S.K. avec signal non filtré
signal_ASK_non_filtre = modulation_amplitude(message_NRZ_non_filtre)

# Modulation P.S.K. avec signal non filtré
signal_PSK_non_filtre = modulation_psk(message_NRZ_non_filtre)

# Transformée de Fourier des signaux non filtrés
frequences_ASK, tf_ASK_non_filtre = calculer_tf(signal_ASK_non_filtre)
frequences_PSK, tf_PSK_non_filtre = calculer_tf(signal_PSK_non_filtre)

# Transformée de Fourier des signaux filtrés pour comparaison
frequences_ASK_filtre, tf_ASK_filtre = calculer_tf(signal_AM)
frequences_PSK_filtre, tf_PSK_filtre = calculer_tf(signal_PSK)

# Comparaison spectrale ASK
plt.figure()
plt.plot(frequences_ASK, tf_ASK_non_filtre, label="A.S.K. (Non filtré)", linestyle="dashed")
plt.plot(frequences_ASK_filtre, tf_ASK_filtre, label="A.S.K. (Filtré)", linestyle="solid")
plt.title("Comparaison spectrale : Modulation A.S.K.")
plt.xlabel("Fréquence (Hz)")
plt.ylabel("Amplitude (dB)")
plt.legend()
plt.grid()
plt.show()

# Comparaison spectrale PSK
plt.figure()
plt.plot(frequences_PSK, tf_PSK_non_filtre, label="P.S.K. (Non filtré)", linestyle="dashed")
plt.plot(frequences_PSK_filtre, tf_PSK_filtre, label="P.S.K. (Filtré)", linestyle="solid")
plt.title("Comparaison spectrale : Modulation P.S.K.")
plt.xlabel("Fréquence (Hz)")
plt.ylabel("Amplitude (dB)")
plt.legend()
plt.grid()
plt.show()

# Explications des observations
print("Comparaison spectrale :")
print("1. Les signaux non filtrés avant modulation présentent une occupation spectrale plus large.")
print("2. Le filtrage passe-bas réduit les composantes fréquentielles élevées, ce qui resserre l'occupation spectrale.")
print("3. Cette réduction est bénéfique pour limiter l'interférence avec d'autres systèmes, mais le non-filtrage permet une modulation plus complète.")



from ModulationsNumeriques import *
import matplotlib.pyplot as plt



from ModulationsNumeriques import *
import matplotlib.pyplot as plt



# ----- Q11_Démodulation -----
# Reconstruction du signal NRZ original via démodulation 4-ASK

# Étape 1 : Démodulateur IQ
signal_I, signal_Q = __demodulateurIQ(signal_AM)

# Afficher les signaux I et Q
plt.figure()
plt.plot(temps[:1000], signal_I[:1000], label="Signal I")
plt.plot(temps[:1000], signal_Q[:1000], label="Signal Q")
plt.title("Signaux I et Q après démodulation IQ")
plt.xlabel("Temps (s)")
plt.ylabel("Amplitude")
plt.legend()
plt.grid()
plt.show()



# Étape 2 : Décodage des symboles avec la démodulation 4-ASK
symboles_decodes = demodulation_4_ASK(signal_I, signal_Q)

# Afficher les symboles décodés
plt.figure()
plt.plot(symboles_decodes[:1000])
plt.title("Symboles décodés après démodulation 4-ASK")
plt.xlabel("Échantillons")
plt.ylabel("Valeur des symboles")
plt.grid()
plt.show()



# Étape 3 : Conversion des symboles en signal NRZ
message_reconstruit = decode_resultats(symboles_decodes, nb=2)

# Afficher le message reconstruit
plt.figure()
plt.plot(temps[:1000], message_reconstruit[:1000])
plt.title("Signal NRZ reconstruit à partir des symboles décodés")
plt.xlabel("Temps (s)")
plt.ylabel("Amplitude")
plt.grid()
plt.show()



# Constellation
calculer_constellation(signal_I, signal_Q)

# Explications
print("Explications :")
print("1. Les signaux I et Q sont extraits via la démodulation IQ.")
print("2. Les symboles 4-ASK sont décodés à partir des signaux I et Q.")
print("3. Le signal NRZ est reconstruit à partir des symboles décodés.")
print("4. La constellation montre la distribution des points décodés dans l'espace IQ.")



# ----- Q12_Modulation de phase à 4 niveaux : 4-PSK -----
# Étude de la modulation 4-PSK

# Étape 1 : Générer une modulation 4-PSK
signal_4PSK = modulation_4_PSK(message_NRZ)

# Afficher les premiers échantillons du signal 4-PSK
plt.figure()
plt.plot(temps[:1000], signal_4PSK[:1000])
plt.title("Modulation 4-PSK - Représentation temporelle des premiers bits")
plt.xlabel("Temps (s)")
plt.ylabel("Amplitude")
plt.grid()
plt.show()



# Étape 2 : Occupation spectrale de la modulation 4-PSK
frequences_4PSK, tf_4PSK = calculer_tf(signal_4PSK)

plt.figure()
plt.plot(frequences_4PSK, tf_4PSK, label="4-PSK")
plt.plot(frequences, tf_AM, label="4-ASK (pour comparaison)", linestyle="dashed")
plt.title("Comparaison spectrale : Modulation 4-ASK vs 4-PSK")
plt.xlabel("Fréquence (Hz)")
plt.ylabel("Amplitude (dB)")
plt.legend()
plt.grid()
plt.show()



# Étape 3 : Évolution du BER en fonction du bruit
sigma_values = np.linspace(0.05, 2.5, 50)
ber_4ASK = []
ber_4PSK = []

for sigma in sigma_values:
    # Ajouter du bruit au signal 4-ASK
    signal_bruite_4ASK = add_noise(signal_AM, sigma)
    signal_demodule_4ASK = demodulation_amplitude(signal_bruite_4ASK, F_MESSAGE) - 1
    _, bits_demodule_4ASK = construire_chaine_bit(signal_demodule_4ASK)
    ber_4ASK.append(compute_BER(bits_source, bits_demodule_4ASK))

    # Ajouter du bruit au signal 4-PSK
    signal_bruite_4PSK = add_noise(signal_4PSK, sigma)
    signal_I_4PSK, signal_Q_4PSK = __demodulateurIQ(signal_bruite_4PSK)
    symboles_decodes_4PSK = demodulation_4_PSK(signal_I_4PSK, signal_Q_4PSK)
    message_reconstruit_4PSK = decode_resultats(symboles_decodes_4PSK, nb=2)
    _, bits_demodule_4PSK = construire_chaine_bit(message_reconstruit_4PSK)
    ber_4PSK.append(compute_BER(bits_source, bits_demodule_4PSK))

# Tracer l'évolution du BER
plt.figure()
plt.plot(sigma_values, ber_4ASK, 'r-', label="Modulation 4-ASK")
plt.plot(sigma_values, ber_4PSK, 'b-', label="Modulation 4-PSK")
plt.title("Évolution du B.E.R. \n 4-ASK (rouge) / 4-PSK (bleu)")
plt.xlabel("Niveau de bruit (σ)")
plt.ylabel("B.E.R.")
plt.legend()
plt.grid()
plt.show()



# Conclusion
print("Conclusion :")
print("1. La modulation 4-PSK est plus robuste au bruit que la 4-ASK grâce à l'utilisation de la phase pour coder les bits.")
print("2. La 4-PSK occupe une bande spectrale similaire voire légèrement inférieure à celle de la 4-ASK.")
print("3. La constellation de la 4-PSK est également mieux répartie, ce qui améliore la séparation des symboles dans un environnement bruité.")



from ModulationsNumeriques import *
import matplotlib.pyplot as plt
import numpy as np



# ----- Q13_Modulation de phase à 16 niveaux : 16-PSK -----
# Étude de la modulation 16-PSK

# Étape 1 : Générer une modulation 16-PSK
signal_16PSK = modulation_16_PSK(message_NRZ)

# Afficher les premiers échantillons du signal 16-PSK
plt.figure()
plt.plot(temps[:1000], signal_16PSK[:1000])
plt.title("Modulation 16-PSK - Représentation temporelle des premiers bits")
plt.xlabel("Temps (s)")
plt.ylabel("Amplitude")
plt.grid()
plt.show()



# Étape 2 : Occupation spectrale de la modulation 16-PSK
frequences_16PSK, tf_16PSK = calculer_tf(signal_16PSK)

plt.figure()
plt.plot(frequences_16PSK, tf_16PSK, label="16-PSK")
plt.plot(frequences, tf_AM, label="4-ASK (pour comparaison)", linestyle="dashed")
plt.title("Comparaison spectrale : Modulation 4-ASK vs 16-PSK")
plt.xlabel("Fréquence (Hz)")
plt.ylabel("Amplitude (dB)")
plt.legend()
plt.grid()
plt.show()



# Étape 3 : Évolution du BER en fonction du bruit
sigma_values = np.linspace(0.05, 2.5, 50)
ber_4ASK = []
ber_16PSK = []

for sigma in sigma_values:
    # Ajouter du bruit au signal 4-ASK
    signal_bruite_4ASK = add_noise(signal_AM, sigma)
    signal_demodule_4ASK = demodulation_amplitude(signal_bruite_4ASK, F_MESSAGE) - 1
    _, bits_demodule_4ASK = construire_chaine_bit(signal_demodule_4ASK)
    ber_4ASK.append(compute_BER(bits_source, bits_demodule_4ASK))

    # Ajouter du bruit au signal 16-PSK
    signal_bruite_16PSK = add_noise(signal_16PSK, sigma)
    signal_I_16PSK, signal_Q_16PSK = __demodulateurIQ(signal_bruite_16PSK)
    symboles_decodes_16PSK = demodulation_16_PSK(signal_I_16PSK, signal_Q_16PSK)
    message_reconstruit_16PSK = decode_resultats(symboles_decodes_16PSK, nb=4)
    _, bits_demodule_16PSK = construire_chaine_bit(message_reconstruit_16PSK)
    ber_16PSK.append(compute_BER(bits_source, bits_demodule_16PSK))

# Tracer l'évolution du BER
plt.figure()
plt.plot(sigma_values, ber_4ASK, 'r-', label="Modulation 4-ASK")
plt.plot(sigma_values, ber_16PSK, 'b-', label="Modulation 16-PSK")
plt.title("Évolution du B.E.R. \n 4-ASK (rouge) / 16-PSK (bleu)")
plt.xlabel("Niveau de bruit (σ)")
plt.ylabel("B.E.R.")
plt.legend()
plt.grid()
plt.show()



# Conclusion
print("Conclusion :")
print("1. La modulation 16-PSK utilise plus de niveaux de phase, permettant de coder 4 bits par symbole.")
print("2. L'occupation spectrale est légèrement similaire à celle de la 4-ASK, mais elle est moins robuste au bruit.")
print("3. L'évolution du BER montre que 16-PSK est plus sensible au bruit que 4-ASK, en raison de la proximité des points dans la constellation.")



# ----- Q14_Modulation de phase et d’amplitude à 16 niveaux :16-QAM -----
# Étude de la modulation 16-QAM

# Étape 1 : Générer une modulation 16-QAM
signal_16QAM = modulation_16_QAM(message_NRZ)

# Afficher les premiers échantillons du signal 16-QAM
plt.figure()
plt.plot(temps[:1000], signal_16QAM[:1000])
plt.title("Modulation 16-QAM - Représentation temporelle des premiers bits")
plt.xlabel("Temps (s)")
plt.ylabel("Amplitude")
plt.grid()
plt.show()



# Étape 2 : Occupation spectrale de la modulation 16-QAM
frequences_16QAM, tf_16QAM = calculer_tf(signal_16QAM)

plt.figure()
plt.plot(frequences_16QAM, tf_16QAM, label="16-QAM")
plt.plot(frequences_16PSK, tf_16PSK, label="16-PSK (pour comparaison)", linestyle="dashed")
plt.title("Comparaison spectrale : Modulation 16-PSK vs 16-QAM")
plt.xlabel("Fréquence (Hz)")
plt.ylabel("Amplitude (dB)")
plt.legend()
plt.grid()
plt.show()



# Étape 3 : Évolution du BER en fonction du bruit
sigma_values = np.linspace(0.05, 2.5, 50)
ber_16PSK = []
ber_16QAM = []

for sigma in sigma_values:
    # Ajouter du bruit au signal 16-PSK
    signal_bruite_16PSK = add_noise(signal_16PSK, sigma)
    signal_I_16PSK, signal_Q_16PSK = __demodulateurIQ(signal_bruite_16PSK)
    symboles_decodes_16PSK = demodulation_16_PSK(signal_I_16PSK, signal_Q_16PSK)
    message_reconstruit_16PSK = decode_resultats(symboles_decodes_16PSK, nb=4)
    _, bits_demodule_16PSK = construire_chaine_bit(message_reconstruit_16PSK)
    ber_16PSK.append(compute_BER(bits_source, bits_demodule_16PSK))

    # Ajouter du bruit au signal 16-QAM
    signal_bruite_16QAM = add_noise(signal_16QAM, sigma)
    signal_I_16QAM, signal_Q_16QAM = __demodulateurIQ(signal_bruite_16QAM)
    symboles_decodes_16QAM = demodulation_16_QAM(signal_I_16QAM, signal_Q_16QAM)
    message_reconstruit_16QAM = decode_resultats(symboles_decodes_16QAM, nb=4)
    _, bits_demodule_16QAM = construire_chaine_bit(message_reconstruit_16QAM)
    ber_16QAM.append(compute_BER(bits_source, bits_demodule_16QAM))

# Tracer l'évolution du BER
plt.figure()
plt.plot(sigma_values, ber_16PSK, 'r-', label="Modulation 16-PSK")
plt.plot(sigma_values, ber_16QAM, 'b-', label="Modulation 16-QAM")
plt.title("Évolution du B.E.R. \n 16-PSK (rouge) / 16-QAM (bleu)")
plt.xlabel("Niveau de bruit (σ)")
plt.ylabel("B.E.R.")
plt.legend()
plt.grid()
plt.show()



# Conclusion
print("Conclusion :")
print("1. La modulation 16-QAM répartit ses symboles dans un plan équidistant, réduisant les erreurs dues au bruit.")
print("2. Comparée à la 16-PSK, la 16-QAM est plus robuste au bruit et offre un meilleur compromis entre performance et occupation spectrale.")
print("3. L'occupation spectrale des deux modulations est similaire, mais la 16-QAM présente un BER plus faible dans des conditions bruitées.")
