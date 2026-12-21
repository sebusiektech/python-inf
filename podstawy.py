print("Hello World")

print("Hello", 67)

print(12, 30, sep=":")  #separator dodajemy po wartościach

#parametr end ustala co stoi na końcu printa, przydaje się gdy liczby wypisywane osobno mają stać w jednym wierszu
print(1, end=" ")
print(2, end=" ")
print(3, end=" ")
print()
print("Koniec")

#f-string pozwala na wpisywanie zmiennych do printa nie ważne czy to będzie int czy string
imie = "Seba"
wiek = 19
print(f"{imie} ma lat {wiek}")

#w f-stringu można zrobić także całe działanie
a = 7
b = 2
print(f"{a} / {b} lub {a / b}")

#zapis .2f zaokrągla liczbę do dwóch miejsc po przecinku program wypisze zaokrągloną średnią
srednia = 13 / 3
print(f"{srednia:.2f}")

#zaokrągla w górę lub w dół to zależy
print(round(srednia))

#wypisywanie zmiennych
print(imie, wiek)

#druga taka sama zmienna nie tworzy nowej zmiennej tylko zmienia wartość tej samej
ocena = 4
ocena = 6
print(ocena)

#zapis ten to polecenie, wykonuje 0 + 1 a nastepnie 1 + 1
licznik = 0
licznik = licznik + 1
licznik = licznik + 1
print(licznik)

#zwiększenie zmiennej można zapisać krócej i lepiej
cena = 10
cena += 5
cena -= 2
print(cena)

#kolejność przypisań jest bardzo ważna!!! gdy jedna zmienna dostaje wartosc od drugiej
x = 5
y = x
x = 10
print(x, y)

#wystarczy jedno przypisanie aby zmienić wartości zmiennych, nastepuje to od lewej do prawej
a = 3
b = 8
a, b = b, a
print(a, b)

#poleceniem type() możemy sprawdzić typ zmiennej, czy jest to int, str, float itd...
p = 7   #int
q = 6.7 #float
w = "17" #str
r = True  #bool
print(type(w))

#gdy wartosc to str operator + skleja go, natomiast jak jest int dodaje tylko trzeba to zamienić
lata = "17"
print(lata + "1")
print(int(lata) + 1)

#można również zrobić odwrotnie czyli int na str
punkty = 17
print("Punkty: " + str(punkty))

#typ wyniku zależy od typu dzielenia, dla / wypisze typ float nawet jak nie ma reszty // zwraca dzielenie całkowite
print(10 / 2)
print(10 // 2)