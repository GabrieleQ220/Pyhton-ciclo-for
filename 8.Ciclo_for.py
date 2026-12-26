#Scrivi un programma che: 
# - Ha una lista di nomi 
# - Stampa ogni nome proceduto dal propio numero d'ordine (es. 1.Alice)
# - Usa enumerate() per ottenere numero e nome 

Nomi = ["Luca", "Simona", "Marco", "Gabriele", "Martina"]

for i, nome in enumerate (Nomi,start=1): 
    print (i, nome)