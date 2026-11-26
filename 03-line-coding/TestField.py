import numpy as np
from matplotlib import pyplot as plt
from functions import *

# Paramètres de simulation
image_path = "Lune_small.png"  # Chemin vers l'image
noise_levels = np.arange(0.2, 1.1, 0.1)  # Niveaux de bruit sigma (de 0.2 à 1.0)
ber_values = []
psnr_values = []

# Charger l'image et la convertir en octets
pixels, width, height = convert_image_to_bytes(image_path)
original_bits = bytes_to_bits(pixels)

# Fonction pour ajouter du bruit et calculer les métriques
for sigma in noise_levels:
    # Générer le signal NRZ à partir des bits
    nrz_signal = generer_signal_NRZ(original_bits)
    
    # Ajouter un bruit gaussien
    noisy_signal = ajouter_bruit(nrz_signal, sigma)
    
    # Décoder le signal bruité
    decoded_bits = decode_nrz(noisy_signal)
    
    # Calcul du BER entre les bits originaux et décodés
    ber = compute_BER(original_bits, decoded_bits)
    ber_values.append(ber)
    
    # Reconvertir les bits décodés en octets
    decoded_bytes = bits_to_bytes(decoded_bits)
    
    # Calcul du PSNR entre l'image originale et reconstruite
    psnr_value = calcul_psnr(pixels, decoded_bytes)
    psnr_values.append(psnr_value)

    # Affichage de l'image reconstruite pour voir l'effet du bruit
    reconstructed_image = convert_bytes_to_image(decoded_bytes, width, height)
    plt.figure()
    plt.imshow(reconstructed_image, cmap='gray')
    plt.title(f"Image reconstruite (sigma = {sigma})")
    plt.show()

# Tracer l'évolution du BER en fonction de sigma
plt.figure()
plt.plot(noise_levels, ber_values, marker='o')
plt.title("Évolution du BER en fonction du niveau de bruit (sigma)")
plt.xlabel("Niveau de bruit (sigma)")
plt.ylabel("Taux d'erreur binaire (BER)")
plt.grid(True)
plt.show()

# Tracer l'évolution du PSNR en fonction de sigma
plt.figure()
plt.plot(noise_levels, psnr_values, marker='o', color='orange')
plt.title("Évolution du PSNR en fonction du niveau de bruit (sigma)")
plt.xlabel("Niveau de bruit (sigma)")
plt.ylabel("PSNR (dB)")
plt.grid(True)
plt.show()
