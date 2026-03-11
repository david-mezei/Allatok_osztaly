from allat import Allat
from emlos import *

allat_1 = Allat("Bodri", "kutya", 5, "kert", "közepes")
allat_2 = Allat("Cirmi", "macska", 3, "ház", "közepes")

print("\nÁllatok")
print(allat_1)
print(allat_2)

print("\nEmlősök")
emlos_1 = Emlos("Morzsi", "kutya", 5, "ház", "barna")
emlos_2 = Emlos("Cirmi", "macska", 3, "ház", "barna")

print(emlos_1)
print(emlos_2)

print("\nKutya, Macska")
morzsi = Kutya("Morzsi", 5, "ház", "barna")
hubert = Macska("Hubert", 6, "kert", "fekete")

print(hubert)
hubert.dorombol()
print(morzsi)
morzsi.ugat()