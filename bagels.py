"""Bajgle, autor: Al Sweigart"""

import random

NUM_DIGITS = 3 #(!) Spróbuj ustawić tę stałą na 1 lub 10
MAX_GUESSES = 10 #(!) Spróbuj ustawić tę stałą na 1 lub 100

def main():
    print('''Bajgle, logiczna gra na dedukcję.
          
          Mam na myśli {}-cyfrową liczbę, w której nie powtarza się żadna z cyfr.
          Spróbuj ją odgadnąć. Oto wskazówki:
          Gdy mówię:        Oznacza to:
            Piko            Jedna cyfra jest poprawna, ale jest na złej pozycji.
            Fermi           Jedna cyfra jest poprawna i znajduje się w odpowiednim miejscu.
            Bajgle          Żadna cyfra nie jest poprawna..'''.format(NUM_DIGITS))
    while True: # Pętla główna.
        # Ta zmienna przechowuję liczbę, którą gracz musi odgadnąć:
        secretNUM = getSecretNum()
        print('Mam na myśli liczbę.')
        print(f"Masz {MAX_GUESSES} prób, by odgadnąć, jaka to liczba.")

        numGuesses = 1
        while numGuesses <= MAX_GUESSES:
            guess = ''
            # Wykonanie pętli, dopóki gracz nie poda poprawnej liczby:
            # print(f"To jest ten kod {secretNUM}")# Pokazówka secredNUM 
            while len(guess) != NUM_DIGITS or not guess.isdecimal():
                print(f"Próba #{numGuesses}: ")
                guess = input('> ')

            clues = getClues(guess, secretNUM)
            print(clues)
            numGuesses += 1

            if guess == secretNUM:
                break # Podana liczba jest poprawna, zakończ pętlę.
            if numGuesses > MAX_GUESSES:
                print('Wykorzystałeś wszystkie próby.')
                print(f"Prawidłowa odpowiedź to {secretNUM}.")

        # Zapytaj gracza czy chce zagrać ponownie.
        print('Czy chcesz zagrać jeszcze raz? (tak lub nie)')
        if not input('> ').lower().startswith('t'):
            break
    print('Dziękuję za grę!')

def getSecretNum():
    """Zwraca liczbę złożoną z tylu losowych, unikatowych cyfr, ile wynosi wartość NUM_DIGITS."""
    numbers = list('0123456789')    # Utwórz listę cyfr od 0 do 9.
    random.shuffle(numbers)         # Ustaw je w losowej kolejności.

    # Dodaj kolejne cyfry do tajemniczej liczby:
    secredNum = ''
    for i in range(NUM_DIGITS):
        secredNum += str(numbers[i])
    return secredNum

def getClues(guess,secredNum):
    """Zwraca łańcuch znaków piko, fermi, bajgle dla danej próby lub informację o wygranej."""
    if guess == secredNum:
        return 'Udało się!'
    
    clues = []

    for i in range(len(guess)):
        if guess[i] == secredNum[i]:
            # Poprawna cyfra w odpowiednim miejscu.
            clues.append('Fermi')
        elif guess[i] in secredNum:
            # Poprawna cyfra w złym miejscu.
            clues.append('Piko')
    if len(clues) == 0:
        return 'Bajgle' # Brak poprawnych cyfr.
    else:
        # Ustaw wskazówki w koleności alfabetycznej,
        # by ich kolejność nie zdradzała zbyt wiele informacji.
        clues.sort()
        # Wszystkie wskazówki połącz w jeden łańcuch znaków.
        return ' '.join(clues)
    

# Jeśli program został uruchomiony (a nie zaimportowany), uruchom grę:
if __name__ == '__main__':
    main()
