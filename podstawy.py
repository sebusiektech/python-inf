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