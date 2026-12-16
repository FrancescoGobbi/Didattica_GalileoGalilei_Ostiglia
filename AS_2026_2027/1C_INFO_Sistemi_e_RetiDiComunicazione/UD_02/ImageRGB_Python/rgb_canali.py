# Separare un'immagine nei tre canali: rosso, verde e blu
import numpy as np
import matplotlib.pyplot as plt
from PIL import Image

# 1. Aprire l'immagine (per provarne un'altra basta cambiare il nome)
nome = "gatto"
img = np.array(Image.open("immagini/" + nome + ".png").convert("RGB"))

# 2. Creare tre immagini nere e copiare in ognuna un solo canale
rosso = np.zeros_like(img)
rosso[:, :, 0] = img[:, :, 0] # Copiare il canale rosso

verde = np.zeros_like(img)
verde[:, :, 1] = img[:, :, 1] # Copiare il canale verde

blu = np.zeros_like(img)
blu[:, :, 2] = img[:, :, 2] # Copiare il canale blu

# 3. Salvare le tre immagini
Image.fromarray(rosso).save("risultati/" + nome + "_rosso.png")
Image.fromarray(verde).save("risultati/" + nome + "_verde.png")
Image.fromarray(blu).save("risultati/" + nome + "_blu.png")

# 4. Mostrare le quattro immagini una accanto all'altra, con una descrizione
immagini = [img, rosso, verde, blu]
titoli = ["Originale", "Canale rosso", "Canale verde", "Canale blu"]
descrizioni = [
    "I tre canali insieme",
    "Più è acceso,\npiù rosso c'è",
    "Più è acceso,\npiù verde c'è",
    "Più è acceso,\npiù blu c'è",
]

# 5. Salvare la figura con le quattro immagini
plt.figure(figsize=(14, 4))
for i in range(4):
    plt.subplot(1, 4, i + 1)
    plt.imshow(immagini[i])
    plt.title(titoli[i])
    plt.xlabel(descrizioni[i])
    plt.xticks([])
    plt.yticks([])
plt.tight_layout() # per evitare che le etichette si sovrappongano
plt.savefig("risultati/" + nome + "_canali.png") # salvare la figura con le quattro immagini
plt.show() # mostrare la figura con le quattro immagini
