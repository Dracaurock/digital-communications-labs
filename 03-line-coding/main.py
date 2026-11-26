import numpy as np
from matplotlib import pyplot as plt
from functions import *


# Charger l'image et la convertir en octets
image_path = "Lune_small.png"
pixels, width, height = convert_image_to_bytes(image_path)

# Conversion des octets en bits
bits = bytes_to_bits(pixels)

# Génération du signal NRZ
nrz_signal = generer_signal_NRZ(bits)

# Décodage du signal NRZ
decoded_bits = decode_nrz(nrz_signal)

# Reconvertir les bits en octets
decoded_bytes = bits_to_bytes(decoded_bits)

# Recréer l'image à partir des octets
reconstructed_image = convert_bytes_to_image(decoded_bytes, width, height)

# Affichage de l'image reconstruite
plt.imshow(reconstructed_image, cmap='gray')
plt.title("Image reconstruite à partir du signal NRZ")
plt.show()

# Calcul du BER entre les bits originaux et décodés
ber = compute_BER(bits, decoded_bits)
print(f"Taux d'erreur binaire (BER) : {ber}")

# Calcul du PSNR entre l'image originale et reconstruite
psnr_value = calcul_psnr(pixels, decoded_bytes)
print(f"PSNR entre l'image originale et reconstruite : {psnr_value} dB")
