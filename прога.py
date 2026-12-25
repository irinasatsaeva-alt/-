from tkinter import *
from datetime import datetime

cars = ["Веста пахана Кости", "Феррари Аланы Казбековны", "Мазератти Изабеллы", "Велосипед Кулаева"]


class Trip:
    def __init__(self, car):
        self.car = car
        self.start = datetime.now()
        self.end = None

    def na_vyezde(self):
        return self.end == None

    def sekundy(self):
    
        if self.na_vyezde():
            return (datetime.now() - self.start).total_seconds()
        return (self.end - self.start).total_seconds()

    def stroka_itogo(self):
        if self.na_vyezde():
            text = str(self.start) + "  -  в рейсе"
        else:
            text = str(self.start) + "  -  " + str(self.end)
        return text + "  (" + vremya(self.sekundy()) + ")"


class CarPark:
    def __init__(self):
        self.trips = []

    def na_vyezde(self, car):
        for t in self.trips:
            if t.car == car and t.na_vyezde():
                return True
        return False

    def vyezd(self, car):
        if not self.na_vyezde(car):
            self.trips.append(Trip(car))

    def vezd(self, car):
        for t in self.trips:
            if t.car == car and t.na_vyezde():
                t.end = datetime.now()

    def vsego_sek(self, car):
        vsego = 0
        for t in self.trips:
            if t.car == car:
                vsego = vsego + t.sekundy()
        return vsego

    def poezdki(self, car):
        rez = []
        for t in self.trips:
            if t.car == car:
                rez.append(t)
        return rez
    
class Form1:
    def __init__(self, park):
        self.park = park

        self.okno = Tk()
        self.okno.title("Таксопарк")
        self.okno.geometry("520x300")

        Label(self.okno, text="Машины:").grid(row=0, column=0)
        Label(self.okno, text="На выезде:").grid(row=0, column=1)

        self.spisok1 = Listbox(self.okno, width=30)
        for c in cars:
            self.spisok1.insert(END, c)
        self.spisok1.grid(row=1, column=0)

        self.spisok2 = Listbox(self.okno, width=45)
        self.spisok2.grid(row=1, column=1)

        Button(self.okno, text="Выезд", command=self.vyezd).grid(row=2, column=0, sticky=W)
        Button(self.okno, text="Въезд", command=self.vezd).grid(row=2, column=0, sticky=E)
        Button(self.okno, text="Итого", command=self.itogo).grid(row=2, column=1)

        self.obnovit()

    def vybrannaya(self):
        n = self.spisok1.curselection()
        if len(n) == 0:
            return None
        return cars[n[0]]

    def obnovit(self):
        self.spisok2.delete(0, END)
        for car in cars:
            if self.park.na_vyezde(car):
                self.spisok2.insert(END, car + "  всего: " + vremya(self.park.vsego_sek(car)))

    def vyezd(self):
        car = self.vybrannaya()
        if car != None:
            self.park.vyezd(car)
            self.obnovit()

    def vezd(self):
        car = self.vybrannaya()
        if car != None:
            self.park.vezd(car)
            self.obnovit()

    def itogo(self):
        n = self.spisok2.curselection()
        if len(n) == 0:
            return
        stroka = self.spisok2.get(n[0])
        car = stroka[:stroka.index("  всего:")]
        f2 = Form2(self.okno, car, self.park.poezdki(car))

    def zapustit(self):
        self.okno.mainloop()
class Form2:
    def __init__(self, roditel, car, poezdki):
        self.okno = Toplevel(roditel)
        self.okno.title("Поездки: " + car)
        self.okno.geometry("500x300")

        Label(self.okno, text="Все поездки машины " + car).pack()

        self.spisok = Listbox(self.okno, width=60)
        self.spisok.pack()
        for t in poezdki:
            self.spisok.insert(END, t.stroka_itogo())


def vremya(sek):
    sek = int(sek)
    return str(sek // 3600) + ":" + str((sek % 3600) // 60) + ":" + str(sek % 60)


park = CarPark()
f1 = Form1(park)
f1.zapustit()




