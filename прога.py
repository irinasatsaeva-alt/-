from tkinter import *
from datetime import datetime

cars = ["Веста пахана Кости", "Феррари Аланы Кащбековны", "Мазератти Изабеллы", "Велосипед Кулаева"]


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



