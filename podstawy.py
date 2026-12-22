from sys import float_repr_style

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

#funkcja int() zmienia liczby zmienno przecinkowe tak ze usuwa to co stoi po kropce, dopiero funkcja round() zaokrągla
typ_float = 3.9
Typ_float = -3.9
print(int(typ_float))
print(int(Typ_float))
print(round(typ_float))

#aby zamienić taki przypadek na int najpierw trzeba przekształcić zmienną na float potem na int
TypFloat = "3.5"
print(int(float(TypFloat)))

#napisy porównuje się od lewej do prawej, od pierwszego znaku wszystko zaleźy
print("12" < "9") #python porównuje 1 z 9 dlatego bedzie True
print(12 < 9)

#przed zrobieniem instrukcji warunkowej można sprawdzić porównanie czy będzie true czy false
zmienna = 17
print(zmienna >= 19)
print(not zmienna >= 19)    #zwróci true ponieważ not odwraca porównanie na znak przeciwny

#przykladowa intrukcja warunkowa, ostatnia linia jest bez wcięcia więc wypisze sie w kazdym przypadku
prog_punktow = 30
if prog_punktow >= 30:
    print("Zdane")
else:
    print("Nie zdane")
print("koniec instrukcji warunkowej")

wynik = 90
if wynik >= 90:
    print("bardzo dobry")
elif wynik >= 75:
    print("dobry")
elif wynik >= 50:
    print("dostateczny")
else:
    print("Niezaliczone")

#% modulo sprawdza reszte z dzielenia, mozna w ten sposób sobie zobaczyc np czy liczba jest parzysta czy nieparzysta
n = 7
if n % 2 == 0:
    print("parzyste")
else:
    print("nieparzyste")

#czasem musza byc spelnione dwa warunki naraz w tym przypadku stosujemy and, wykona się jeśli będą spełnione dwa warunki na raz
srednia = 4.85
zachowanie = 5
if srednia >= 4.75 and zachowanie >= 5:
    print("wyroznienie")
else:
    print("bez wyroznienia")

#operatorowi or wystarczy jeden prawdziwy warunek, po obu stronach musi jednak stać to samo porównanie
#po prawej stronie stoi sam napis niedziela wiec wiadomo ze python wypluje prawdę choć dzien ma wartosc srodaś
dzien = "sroda"
if dzien == "sobota" or "niedziela":
    print("weekend")
else:
    print("dzien roboczy")

#zamiast porównań możemy zapisać łańcuch porównan tak jak w matematyce
wartosc = 4
print(7 > wartosc < 10)
print(wartosc < 7 and wartosc < 10)

#zmienna imie dostaje wartość z inputa, w takim stanie dostaje tym string
imie = input("Podaj imie: ")
print(f"Cześć! {imie}")
print(type(imie))

#żeby przypisać z inputa do zmiennej na przykład liczbe calkowita trzeba przed nim postawic int()
#najpierw wykona sie input a nastepnie zmieni typ zmiennej na int
liczba = int(input("Podaj liczbe: "))
print(f"Następna liczba to: {liczba + 1}")
print(type(liczba))

#przykładowy kalkulator dodawania z użyciem inputa
pierwsza = int(input("Podaj pierwsza liczbe: "))
druga = int(input("Podaj druga liczbe: "))
print(pierwsza + druga)

#Jeśli program przyjmuje tylko pewne liczby z zakresu, mozna uzyc ifa po wczytaniu liczby przez uzytkownika
rzut = int(input("Podaj liczbe od 3 do 10: "))

if rzut < 3 or rzut > 10:
    print("liczba jest spoza przedzialu!")
else:
    print(f"Wybrana liczba to {rzut}, ktora miesci sie w przedziale")

#jeśli chcemy na przyklad dodac liczby zmienno przecinkowe wybrane przez uzytkownika mozemy uzyc float i reszta tak samo
liczba1 = float(input("Podaj pierwsza liczbe: "))
liczba2 = float(input("Podaj druga liczbe: "))
print(liczba1 + liczba2)