import math

# // zaokrągla wynik z dzielenia w dół do najblizszej liczby całkowitej nie większej od a / b
#a % b zwracia reszte z dzielenia
#potęgi zapisujemy tak: a ** b
#kolejność działań jest ważna: 1. nawiasy 2. potegowanie 3. mnozenie 4. / 5. // 6. %, na koncu + -
import math

#prosty przykład: a podzielic na b to 5 i reszta 3 to wlasnie wypluje nam kod
a = 23
b = 4
print(a // b)
print(a % b)

#liczba jest podzielna przez pewna liczbe, gdy reszta z dzielenia jest równa 0, mozna napisac prosty program który wypluje wynik logiczny
x = 27
print(x % 3 == 0)
print(x % 5 == 0)
print(x % 9 == 0)

#przy liczbach ujemnych // i int() wypluwaja inne wyniki
# // zaokrągla w dół do -4, int() obcina końcówkę i zostaje -3, a % daje wynik 1 bo: -4 * 2 + 1 = -7
print(-7 // 2, int(-7 / 2), -7 % 2)

# jeśli chcesz żeby od razu mieć dwa wyniki: iloraz i reszta mozna uzyc wbudowanej funkcji divmod()
#200 podzielic na 60 to 3 i reszta 20 dlatego taki wynik
sekundy = 200
funkcja = divmod(sekundy, 60)
print(funkcja)

#to samo można także zapisać tak. Wynik przez to nie jest w nawiasie, do jednej zmiennej przypisuje sie wynik z dzielenia a drugije reszta
s = 200
dzielenie , reszta = divmod(s, 60)
print(dzielenie, reszta)

#potęgowanie możemy zapisać na dwa sposoby: pętlą i **
wynik = 1
for i in range(10):
    wynik = wynik * 2
print(wynik, 2 ** 10)

#kolejność działań ma duze znaczenie przy obliczaniu sredniej -> trzeba zrobić to zgodnie z kolejnością działan
p = 5
j = 7
print((5 + 7) / 2)
print(5 + 7 / 2) #żle!!!

#funkcje matematyczne w pythonie
#abs() -> wartość bezwzględna, min(), max(), sum(), round() są wbudowane i nie wymagają od nas import math
#pozostałe funkcje stoją w module math, ich funkcje wywołujemy przedrostkiem math.

#przykładowe wykorzystanie trzech pierwszych funckji
u = -7
y = 4
print(abs(u), min(u, y), max(u, y))

#gdy liczby staja w jakiejś liście, tabelce to podajemy do funkcji całe tabelki
tabela = [45, 2, 5, 99, 24]
print(sum(tabela), max(tabela))
print(sum(tabela) / len(tabela)) #funkcja len liczy dlugosc!! np. 'Warszawa' -> 8 znaków

print()
#round robi to troche inaczej round(x, n)
print(round(3.5679, 2))
print(round(2.5), round(3.5))   #zaokrągla troche inaczej bo zawsze do najbizszej parzystej liczby całkowitej!!

#jeśli chcemy zaokraglic liczbe normalnie tak jak na matmie np. 2.5 do 3 to możemy zrobić to tak
print(math.floor(2.5 + 0.5))

#sqrt to pierwiastek, zwykly sqrt zwroci nam float czyli bedzie 4.0 a jeśli chcemy zeby byla calkowita mozemy uzyc isqrt
print(math.sqrt(16), math.isqrt(16))

#isqrt daje liczbe calkowita rowniez jak nie ma pierwiastka liczby, zwraca on najblizszy pierwiastek czyli:
print(math.isqrt(17))   #wypluje to 4 bo to pierwszy najblizszy pierwiastek bo 4*4=16, 5*5=25
print(math.isqrt(26))

#jeśli chcemy zaokrąglić w dół mozemy uzyc math.floor a jak w gore to math.ceil
#int() obcina koncowke

print(math.floor(3.5), math.ceil(3.5))
print(math.floor(-3.7), int(-3.7))

#najwiekszy wspólny dzielnik (NWD) zwraca gcd(), nwd jest zawsze nieujemny
print((math.gcd(84, 12)))
print(math.gcd(-12, 6))
print(math.gcd(7, 0))

#w tym programie sprawdzamy czy liczba 91 jest liczbą pierwszą. Program wykonuje się do momentu kiedy d * d bedzie wieksze od n
#jesli liczba jest pierwsza, zmienna pierwsza = 1 a jak nie jest pierwsza to bedzie 0
#program działa do momentu kiedy dzielenie bedzie bez reszty
n = 91
d = 2
pierwsza = 0

while d * d <= n:
    if n % d == 0:
        pierwsza = 0
    d = d + 1
print(pierwsza)

#rozkład na czynniki pierwsze, bardzo wazny program do maturki z infy
#to jest robione tak jak normalnie sie robi na kartce jak sie wyciaga z pierwiastka elegancko
#ile zlicza nam to na ile czynników rozłożyliśmy ta liczbę
liczba = 360
dzielnik = 2
ile = 0

while liczba > 1:
    if liczba % dzielnik == 0:
        print(dzielnik, end=" ")
        ile = ile + 1
        liczba = liczba // dzielnik
    else:
        dzielnik = dzielnik + 1

print()
print(ile)