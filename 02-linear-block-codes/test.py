#!/usr/bin/env python
# coding=utf-8

import numpy as np
from itertools import combinations
import matplotlib.pyplot as plt
from scipy.special import erfc

G_Hamming = np.array(
    [[1, 0, 0, 0, 1, 1, 0],
     [0, 1, 0, 0, 1, 0, 1],
     [0, 0, 1, 0, 0, 1, 1],
     [0, 0, 0, 1, 1, 1, 1]])

G_Golay = np.array(
    [[1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1],
     [0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 1, 1, 0, 1, 1, 1, 0, 0, 0, 1, 0],
     [0, 0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 1, 0, 1, 1, 1, 0, 0, 0, 1, 0, 1],
     [0, 0, 0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 1, 0, 1, 1, 1, 0, 0, 0, 1, 0, 1, 1],
     [0, 0, 0, 0, 1, 0, 0, 0, 0, 0, 0, 0, 1, 1, 1, 1, 0, 0, 0, 1, 0, 1, 1, 0],
     [0, 0, 0, 0, 0, 1, 0, 0, 0, 0, 0, 0, 1, 1, 1, 0, 0, 0, 1, 0, 1, 1, 0, 1],
     [0, 0, 0, 0, 0, 0, 1, 0, 0, 0, 0, 0, 1, 1, 0, 0, 0, 1, 0, 1, 1, 0, 1, 1],
     [0, 0, 0, 0, 0, 0, 0, 1, 0, 0, 0, 0, 1, 0, 0, 0, 1, 0, 1, 1, 0, 1, 1, 1],
     [0, 0, 0, 0, 0, 0, 0, 0, 1, 0, 0, 0, 1, 0, 0, 1, 0, 1, 1, 0, 1, 1, 1, 0],
     [0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 0, 0, 1, 0, 1, 0, 1, 1, 0, 1, 1, 1, 0, 0],
     [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 0, 1, 1, 0, 1, 1, 0, 1, 1, 1, 0, 0, 0],
     [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 1, 0, 1, 1, 0, 1, 1, 1, 0, 0, 0, 1]])




def __calcul_matrice_decodage(matrice_g):
    d = matrice_g.shape[0]
    p_t = matrice_g[:, d:].T
    i = np.eye(p_t.shape[0])
    H = np.concatenate((p_t, i), axis=1)
    return H


def __calculer_syndromes_Hamming(H):
    '''
    Calcul tous les syndromes possibles avec une seule erreur possible représenté sur un vecteur de taille donnée
    ici on l'utilise pour le décodage de Hamming
    '''
    taille = 3
    syndromes = [ [0]*7 for _ in range(2**taille)]
    for i in range(7):
        e = [0, 0, 0, 0, 0, 0, 0]
        e[i] = 1
        erreur = np.array(e)
        s = np.dot(H, erreur.T) % 2
        # Conversion du syndrome en binaire pour trouver la position dans le tableau
        v = sum([2**(taille - i - 1) for i, v in enumerate(s) if v == 1])
        syndromes[v] = e
    return (syndromes)



def __calculer_syndromes_Golay(H):
    '''
    Calcul tous les syndromes possibles avec une à trois erreurs possibles représenté sur un vecteur de taille donnée
    ici on l'utilise pour le décodage de Golay
    '''
    syndromes = [[0] * 24] * (2**12) # les syndromes impossibles (pour les erreurs de tailles 1,2,3) seront considérés comme des message sans erreur
    positions_erreurs = list(combinations(range(24), 1))
    positions_erreurs += list(combinations(range(24), 2))
    positions_erreurs += list(combinations(range(24), 3))

    for p_e in positions_erreurs:
        erreur = np.zeros(24)
        for pos in p_e:
            erreur[pos] = 1
        s = np.dot(H, erreur.T) % 2
        v = sum([2**(12 - i - 1) for i, v in enumerate(s) if v == 1])
        syndromes[v] = erreur
    return syndromes


def __encode_message(u, G):
    c = np.dot(u, G) % 2
    return(c)


def __decode_message(c, H, syndromes, taille):
    syndrome = np.dot(H, c.T) % 2
    if np.sum(syndrome) == 0:
        return(c[0:taille])
    else:
        # Conversion du syndrome en binaire pour trouver la position dans le
        # tableau
        v = sum([2**(len(syndrome) - i - 1)
                 for i, v in enumerate(syndrome) if v == 1])
        # Correction du message
        correction = (c + syndromes[v]) % 2
        return(correction[0:taille])


def encode_Hamming(message):
    copie_message = np.array(message)
    # Ajout des zéros nécessaire si le message n'est pas multiple de 4
    if len(message) % 4 != 0:
        taille = len(message) + 4 - (len(message) % 4)
        copie_message.resize((taille), refcheck=False)
    # Découpage en morceaux de 4 bits
    copie_message = copie_message.reshape((len(copie_message) // 4, 4))
    message_code = np.array([])
    for mots in copie_message:
        tmp = __encode_message(mots, G_Hamming)
        message_code = np.append(message_code, tmp)
    return(message_code)


def decode_Hamming(recu):
    # Découpage en bloc de 7
    copie_recu = recu.reshape((len(recu) // 7, 7))
    message_decode = np.array([])
    for mots in copie_recu:
        tmp = __decode_message(mots, H_Hamming, syndromes_connus_Hamming, 4)
        message_decode = np.append(message_decode, tmp)
    return(message_decode)


def encode_Golay(message):
    copie_message = np.array(message)
    # Ajout des zéros nécessaire si le message n'est pas multiple de 4
    if len(message) % 12 != 0:
        taille = len(message) + 12 - (len(message) % 12)
        copie_message.resize((taille), refcheck=False)
    # Découpage en morceaux de 4 bits
    copie_message = copie_message.reshape((len(copie_message) // 12, 12))
    message_code = np.array([])
    for mots in copie_message:
        tmp = __encode_message(mots, G_Golay)
        message_code = np.append(message_code, tmp)
    return(message_code)


def decode_Golay(recu):
    # Découpage en bloc de 24
    copie_recu = recu.reshape((len(recu) // 24, 24))
    message_decode = np.array([])
    for mots in copie_recu:
        tmp = __decode_message(mots, H_Golay, syndromes_connus_Golay, 12)
        message_decode = np.append(message_decode, tmp)
    return(message_decode)


H_Hamming = __calcul_matrice_decodage(G_Hamming)
H_Golay = __calcul_matrice_decodage(G_Golay)

syndromes_connus_Hamming = __calculer_syndromes_Hamming(H_Hamming)
syndromes_connus_Golay = __calculer_syndromes_Golay(H_Golay)




#################################
# Fonctions générales
#################################


def generate_random_message(length=256):
    return (np.random.rand(length) > 0.5) * 1.0


def add_noise(message, sigma=0.1):
    return message + np.random.normal(0, sigma, message.shape[0])


def receive_message(message):
    return message > 0.5


def compute_BER(reference, message):
    return ( (reference > 0.5) != (message > 0.5) ).sum() / float(reference.shape[0])

""" Partie 2 """
def theorie_BER(snr_db):
    return 0.5 * erfc(np.sqrt(10 ** (snr_db / 10)) / np.sqrt(2))  #np.sqrt veux dire racine carré.


""" Partie 3 """

def generer_sequence_aleatoire(l=30):
    return (np.random.rand(l) > 0.5) * 1.0

sequence = generer_sequence_aleatoire()
print("Séquence initiale :", sequence)

sequence_codee_hamming = encode_Hamming(sequence)
sequence_codee_golay = encode_Golay(sequence)
print("Séquence codée Hamming :", sequence_codee_hamming)
print("Séquence codée Golay :", sequence_codee_golay)

def modifier_bits(seq, nbr_bits=1):
    seq_modif = seq.copy()
    a = np.random.choice(len(seq), nbr_bits, replace=False)
    for index in a:
        seq_modif[index] = 1 - seq_modif[index]
    return seq_modif

sequence_mod_hamming = modifier_bits(sequence_codee_hamming, nbr_bits=1)
sequence_mod_golay = modifier_bits(sequence_codee_golay, nbr_bits=3)
print("Séquence Hamming modifiée :", sequence_mod_hamming)
print("Séquence Golay modifiée :", sequence_mod_golay)

sequence_decodee_hamming = decode_Hamming(sequence_mod_hamming)
sequence_decodee_golay = decode_Golay(sequence_mod_golay)
print("Séquence Hamming décodée :", sequence_decodee_hamming)
print("Séquence Golay décodée :", sequence_decodee_golay)

# Partie 3.1 : Prise en main des fonctions de codage
sequence = generate_random_message(30)
sequence_codee_hamming = encode_Hamming(sequence)
sequence_codee_golay = encode_Golay(sequence)

# Modifier 1 à 3 bits dans chaque séquence
sequence_modifiee_hamming = modifier_bits(sequence_codee_hamming.copy(), 1)
sequence_modifiee_golay = modifier_bits(sequence_codee_golay.copy(), 3)

print("Séquence initiale :", sequence)
print("Séquence codée Hamming :", sequence_codee_hamming)
print("Séquence modifiée Hamming :", sequence_modifiee_hamming)
print("Séquence codée Golay :", sequence_codee_golay)
print("Séquence modifiée Golay :", sequence_modifiee_golay)

# Partie 3.2 : Construction du graphique
snr_db_vals = np.linspace(-5, 15, 21)
ber_theorique, ber_sans_code, ber_hamming, ber_golay = [], [], [], []

for snr_db in snr_db_vals:
    snr_linear = 10 ** (snr_db / 10)
    sigma = np.sqrt(1 / (2 * snr_linear))
    message = generate_random_message(500)
    noisy_message = add_noise(message, sigma)
    received_message = receive_message(noisy_message)
    ber_sans_code.append(compute_BER(message, received_message))
    encoded_hamming = encode_Hamming(message)
    noisy_hamming = add_noise(encoded_hamming, sigma)
    received_hamming = receive_message(noisy_hamming)
    ber_hamming.append(compute_BER(message, received_hamming[:len(message)]))
    encoded_golay = encode_Golay(message)
    noisy_golay = add_noise(encoded_golay, sigma)
    received_golay = receive_message(noisy_golay)
    ber_golay.append(compute_BER(message, received_golay[:len(message)]))
    ber_theorique.append(0.5 * erfc(np.sqrt(snr_linear)))

# Tracer le graphique
plt.figure(figsize=(10, 6))
plt.semilogy(snr_db_vals, ber_sans_code, label="Sans code")
plt.semilogy(snr_db_vals, ber_hamming, label="Code Hamming")
plt.semilogy(snr_db_vals, ber_golay, label="Code Golay")
plt.semilogy(snr_db_vals, ber_theorique, label="Théorique (canal AWGN)", linestyle="--")
plt.xlabel("Rapport Signal sur Bruit (SNR) [dB]")
plt.ylabel("Taux d'Erreur Binaire (BER)")
plt.title("Évolution du BER en fonction du SNR avec codes correcteurs")
plt.legend()
plt.grid(True, which="both")
plt.show()
