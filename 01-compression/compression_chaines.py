import random


ch = "ctgtcgtcgcaatgatacgtacagtctcgcaatga"
def construire_chaine(nb=1000):
    ch = ""
    lettres = ["a","c","g","t"]
    for i in range(nb):
        ch += random.choice(lettres)
    return ch

def construire_sequences(nb=100):
    ch = ""
    lettres = ["a","c","g","t"]
    for i in range(nb):
        repetitions = random.randint(5,25)
        ch += random.choice(lettres)*repetitions
    return ch

#1.1
def compression_LZW(msg):
    dict = ['a', 'c', 'g', 't']
    tmp = ""
    dst = []

    for c in msg:
        if tmp + c in dict:
            tmp += c
        else:
            dst.append(dict.index(tmp))
            dict.append(tmp + c)
            tmp = c

    dst.append(dict.index(tmp))

    return dst

msg = "ctgtcgtcgcaatgatacgtacagtctcgcaatga"
resultat = compression_LZW(msg)
print(resultat)

#1.2.1
def calcul_taux_compression(src, dst):
    a = len(src)
    b = len(dst)
    taux = 1 - (b / a)
    return taux

print(f"Taux de compression message normal: {calcul_taux_compression(msg, resultat)*100:.2f}%")

#1.2.2

chaine_aleatoire = construire_chaine(1000)
chaine_seq = construire_sequences(100)
chaine_aleatoire_dst = compression_LZW(chaine_aleatoire)
chaine_seq_dst = compression_LZW(chaine_seq)

print(f"Taux de compression aléatoire sans sequence: {calcul_taux_compression(chaine_aleatoire, chaine_aleatoire_dst)*100:.2f}%")
print(f"Taux de compression aléatoire avec sequence: {calcul_taux_compression(chaine_seq, chaine_seq_dst)*100:.2f}%")
#2

def compression_LZW_256(msg):
    dict = [chr(i) for i in range(256)]
    tmp = ""
    dst = []

    for c in msg:
        if tmp + c in dict:
            tmp += c
        else:
            dst.append(dict.index(tmp))
            dict.append(tmp + c)
            tmp = c

    if tmp:
        dst.append(dict.index(tmp))

    return dst,dict

def lire_et_comprimer(nom_fichier):
    with open(nom_fichier, 'r') as file:
        data = file.read().replace('\n', '')
    data_compression, dico = compression_LZW_256(data)
    return data,data_compression, dico

def compressed_taux(src, data_compression):
    taille_src = len(src)
    if len(data_compression) < 65536:
        taille_dst = len(data_compression)*2
    result = 1 - (taille_dst / taille_src)
    return result

def recherche_perso(personnages,dico):
    positions_personnages = {}
    for perso in personnages:
        index = dico.index(perso)
        positions_personnages[index] = perso
    return positions_personnages


personnages = ["Harpagon", "Valère", "Élise", "Cléante"]
nom_fichier = "LAvare_iso.txt"
src, compressed_data, dico = lire_et_comprimer(nom_fichier)

resultat_taux = compressed_taux(src, compressed_data)
print(f"Taux de compression du fichier: {resultat_taux * 100:.2f}%")

perso_position = recherche_perso(personnages,dico)
print("Positions des personnages dans le dictionnaire :", perso_position)