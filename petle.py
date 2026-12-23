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

print()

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

#pętla while

#pętla wykona się 3 razy wypisze 0 1 2, wypisuje t do momentu kiedy t będzie rowne 3 wtedy warunek staje sie fałszywy
t = 0
while t < 3:
    print(t)
    t += 1

print()
#warunek ma znaczenie bo jak damy <= 3 to wypisze nam od 0 do 3 a nie od 0 do 2
u = 0
while u <= 3:
    print(u)
    u += 1

print()

#program pokazujący ile razy trzeba podwoić liczbę 1 żeby przekroczyć 50, wypisze sie ile obrotów potrzebuje program i ostatnia liczbe
o = 0
p = 1
while p < 50:
    o += 1
    p = p * 2
print(p, o)

#gdy pętla od razu jest fałszywa to wypisze juz te wartosci zmiennych które były przypisane na poczatku, ominie petle od razu przejdzie do printa

ile = 0
wartosc = 80
while wartosc <= 50:
    ile += 1
    wartosc = wartosc * 2
print(ile, wartosc)

print()
#gdy szukasz pierwszej liczby z tabeli, która spełnia dany warunek możesz użyć break
#wróćmy na chwilkę do pętli for
#większe są dwie liczby 12 i 16 ale program ma za zadanie wypisac pierwsza taka liczbe która się pojawia w tabeli

tabelka = [1, 3, 4, 12, 5, 16]

for liczba in tabelka:
    if liczba > 10:
        print(liczba)
        break

print()

#while True jest zawsze prawdziwe wiec mozna ja zatrzymac tylko breakiem, mozna zrobic taki program że wypisze pierwsza liczbe podzielna przez 7
n = 38

while True:
    if n % 7 == 0:
        break
    n += 1
print(n)

print()

#w tym programie mamy pewna liczbe pod zmienna v, chcemy aby petla przeszla przez kazda liczbe od konca i dodała ją do sumy
#w takim przypadku bedzie dodawanie 2 + 7 + 0 + 4 = 13
v = 4072
suma = 0

while v > 0:
    suma += v % 10
    v = v // 10
print(suma)