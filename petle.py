#pętla for

#program ma liste z ocenami, pętla przechodzi przez kazy element i wykonuje print czyli x = 4 nastepnie x = 5 itd
oceny = [4, 5, 2, 1, 3]
for x in oceny:
    print(x)

#pętla ta wykona sie tyle razy ile jest znakow w danym słowie, końcówka end= pozwoli nam zeby wszytskie litery stały w jednej linii
miasto = "Warszawa"
for znak in miasto:
    print(znak, end=" ")

print()

#range() jest dobre kiedy potrzebujemy aby petla wykonala iles powtorzen, a nie mamy elementow listy
#range z jednym argumentem zwraca liczby od 0 do 3
#range z dwoma argumentami zwraca liczby a, b-1 (na przyklad 1, 5 - wypisze od 1 do 4)
for i in range(4):
    print(i)

print()

for j in range(1, 5):
    print(j)

print()
#przykładowy program który wypisze kwadraty liczb z pentli

for y in range(1, 5):
    print(y * y)

print()

#trzeci argument to krok, czyli liczba o którą zmienna rośnie w każdym obrocie
for t in range(0, 10, 3):
    print(t)

print()

for z in range(5, 0, -1):
    print(z)

print()
#przykładowy program który dodaje wszytskie liczby z tabeli do siebie, nastepnie zlicza ile jest liczb które spelniaja warunek

liczby = [20, 30, 10, 2, 5, 7, 17]
suma = 0
ile = 0

for i in liczby:
    suma += i
    if i >= 18:
        ile += 1
    else:
        continue

print(suma)
print(ile)

# dziesietna = int(input("Podaj dziesietna: "))
# binarna = ""
#
# while dziesietna > 0:
#     if dziesietna % 2 != 0:
#         dziesietna = dziesietna // 2
#         binarna = "1" + binarna
#     else:
#         dziesietna = dziesietna // 2
#         binarna = "0" + binarna
# print(binarna)