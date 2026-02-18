import random

class Bohater:
    def __init__(self, imie):
        self.hp_aktualne = 100
        self.hp_max = 100
        self.xp = 0
        self._imie = imie
        self.poziom = 0
        self.sila_ataku = 10 + (self.poziom*2)
        self.xp_wymagane = 100

    def pokaz_statystyki(self):
        print (f"Statystyki - {self._imie}:")
        print(f"stan zdrowia: {self.hp_aktualne} HP / {self.hp_max} HP")
        print(f"poziom: LVL {self.poziom}")
        print(f"doswiadczenie: {self.xp} XP / {self.xp_wymagane} XP")
        print(f"sila ataku: {self.sila_ataku}")

    def atak(self, przeciwnik):
        obrazenia = self.sila_ataku
        print(f"{self._imie} zadał atak {self.sila_ataku} na przeciwniku {przeciwnik.gatunek}")
        los = random.randint(1,5)
        if los == 5:
            obrazenia *= 2
        przeciwnik.otrzymaj_obrazenia(obrazenia)
        #print(f"Stan zdrowia przeciwnika {przeciwnik.gatunek} to {przeciwnik.hp}")

    def otrzymaj_obrazenia(self, obrazenia):
        self.hp_aktualne -= obrazenia
        if self.hp_aktualne <= 0:
            self.hp_aktualne = 0
            print(f"{self._imie} został pokonany!")

    def zdobadz_xp(self, punkty_xp):
        self.xp += punkty_xp
        while self.xp >= self.xp_wymagane:
            self.awansuj()

    def awansuj(self):
        self.xp -= self.xp_wymagane
        self.poziom += 1
        self.sila_ataku += 5
        self.hp_max = 100 + (self.poziom * 10)
        self.hp_aktualne = self.hp_max
        self.xp_wymagane = 100+(self.poziom*1.5)
        print(f"Gracz {self._imie} awansował na poziom {self.poziom}!")
        self.pokaz_statystyki()

    def leczenie(self):
        print(f"Gracz {self._imie} uleczył się o {self.hp_max - self.hp_aktualne} pkt HP.")
        self.hp_aktualne = self.hp_max

    def __str__(self):
        return f"Nazwa: {self._imie}"

class Mob:
    def __init__(self, gatunek, atak, sila_ataku=10):
        self.gatunek = gatunek
        self.atak = atak
        self.hp = 50
        self.hp_start = 50
        self.sila_ataku = sila_ataku

    def pokaz_statystyki_moba(self):
        print(f"Statystyki - {self.gatunek}:")
        print(f"stan zdrowia: {self.hp} HP")
        print(f"rodzaj ataku: {self.atak}")
        print(f"sila ataku: {self.sila_ataku}")

    def otrzymaj_obrazenia(self, obrazenia):
        self.hp -= obrazenia
        if self.hp <= 0:
            self.hp = 0
            print(f"{self.gatunek} został pokonany!")

    def zadaj_obrazenia(self, przeciwnik):
        obrazenia = self.sila_ataku
        print(f"Mob {self.gatunek} zaatakował gracza {przeciwnik._imie}.")
        przeciwnik.otrzymaj_obrazenia(obrazenia)
        #print(f"Stan zdrowia gracza {przeciwnik.imie} to {przeciwnik.hp}.")

def walka(gracz, mob):
    print(f"Rozpoczela sie bitka miedzy graczem {gracz._imie} a mobem {mob.gatunek}.")
    while gracz.hp_aktualne>0 and mob.hp>0:
        gracz.atak(mob)
        if mob.hp<=0:
            print(f"Gracz {gracz._imie} zwyciezyl i pokonal moba {mob.gatunek}!")
            los = random.randrange(30,80,10)
            gracz.zdobadz_xp(los)
            print(f"Gracz {gracz._imie} zdobywa {los} xp.")
            mob.hp = mob.hp_start
            break
        mob.zadaj_obrazenia(gracz)
        if gracz.hp_aktualne<=0:
            print(f"{gracz._imie} walczyl dzielnie, ale {mob.gatunek} go pokonal...")

class Menu:
    def __init__(self, bohaterowie):
        self.bohaterowie = bohaterowie
        self.aktualny = bohaterowie[0]
        moby = (mob_szkielet, mob_zombie, mob_creeper)
        self.moby = moby

    def pokaz_menu(self):
        while True:
            print("\n=== MENU ===")
            print(f"Aktualna postać: {self.aktualny._imie} ({self.aktualny.hp_aktualne} HP / {self.aktualny.hp_max} HP)")
            print("1. Walka (losuj przeciwnika)")
            print("2. Pokaż statystyki")
            print("3. Leczenie")
            print("4. Zmień postać")
            print("5. Opuść grę")

            wybor = input("Wybór (1-5): ").strip()

            if wybor == "1":
                mob = random.choice(self.moby)
                print(f"Losujesz przeciwnika: {mob.gatunek}")
                walka(self.aktualny, mob)

            elif wybor == "2":
                self.aktualny.pokaz_statystyki()

            elif wybor == "3":
                self.aktualny.leczenie()

            elif wybor == "4":
                self.zmien_postac()

            elif wybor == "5":
                print("Koniec gry!")
                break

            else:
                print("Zły wybór. Wpisz 1-5.")

    def zmien_postac(self):
        print("\nWybierz postać:")
        for i, p in enumerate(self.bohaterowie, start=1):
            print(f"{i}. {p._imie} (HP {p.hp_aktualne}/{p.hp_max}, ATK {p.sila_ataku})")

        wybor_postac = input("Numer postaci: ").strip()
        if not wybor_postac.isdigit():
            print("Podaj numer.")
            return

        indeks = int(wybor_postac) - 1
        if 0 <= indeks < len(self.bohaterowie):
            self.aktualny = self.bohaterowie[indeks]
            print(f"Zmieniono postać na: {self.aktualny._imie}")
        else:
            print("Nie ma takiej postaci.")

mob_creeper = Mob('Creeper','wybuch', 25)
mob_zombie = Mob('Zombie','uderzenie')
mob_szkielet = Mob('Szkielet','strzal z luku')

postacie = [Bohater('Marian'), Bohater('Tadek'), Bohater('Heniek'), Bohater('Staszek')]

menu = Menu(postacie)
menu.pokaz_menu()




