#!/usr/bin/env python3
import sys

def kalkulator():
    print("--- Prosty Kalkulator (Projekt SO) ---")
    try:
        num1 = float(input("Podaj pierwszą liczbę: "))
        operacja = input("Wybierz operację (+, -, *, /): ")
        num2 = float(input("Podaj drugą liczbę: "))

        if operacja == "+":
            wynik = num1 + num2
        elif operacja == "-":
            wynik = num1 - num2
        elif operacja == "*":
            wynik = num1 * num2
        elif operacja == "/":
            if num2 == 0:
                print("Błąd: Nie można dzielić przez zero!")
                return
            wynik = num1 / num2
        else:
            print("Błąd: Nieznana operacja!")
            return

        print(f"Wynik operacji: {wynik}")
    except ValueError:
        print("Błąd: Musisz podać poprawną liczbę!")

if __name__ == "__main__":
    kalkulator()
