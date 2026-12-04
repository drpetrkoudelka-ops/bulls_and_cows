import random
import time


DELKA_CISLA = 4
CISLICE = "0123456789"
CARA = "-" * 47


def vytvor_cislo() -> str:
    """Vytvoří tajné číslo s různými číslicemi a nenulovým začátkem."""
    cislo = random.choice(CISLICE[1:])
    while len(cislo) < DELKA_CISLA:
        cislice = random.choice(CISLICE)
        if cislice not in cislo:
            cislo += cislice
    return cislo


def zkontroluj_tip(tip: str) -> str:
    """Vrátí popis chyby nebo prázdný řetězec pro platný tip."""
    if len(tip) != DELKA_CISLA:
        return f"Enter exactly {DELKA_CISLA} digits."
    for znak in tip:
        if znak not in CISLICE:
            return "Use only digits from 0 to 9."
    if tip.startswith("0"):
        return "The number cannot start with zero."
    if len(set(tip)) != len(tip):
        return "Each digit must be different."
    return ""


def vyhodnot_tip(tajne: str, tip: str) -> tuple:
    """Vrátí počet bulls a cows pro platný tip."""
    bulls = 0
    cows = 0
    for index, cislice in enumerate(tip):
        if cislice == tajne[index]:
            bulls += 1
        elif cislice in tajne:
            cows += 1
    return bulls, cows


def pocet_se_slovem(pocet: int, jednotne: str, mnozne: str) -> str:
    """Připojí k počtu správný tvar slova."""
    if pocet == 1:
        return f"{pocet} {jednotne}"
    return f"{pocet} {mnozne}"


def hraj_kolo(tajne: str) -> int:
    """Odehraje jednu hru a vrátí počet platných pokusů."""
    print("Hi there!", CARA, sep="\n")
    print(f"I've generated a random {DELKA_CISLA} digit number for you.")
    print("Let's play a bulls and cows game.")
    print(CARA, "Enter a number:", CARA, sep="\n")
    zacatek = time.monotonic()
    pokusy = 0
    while True:
        tip = input(">>> ")
        chyba = zkontroluj_tip(tip)
        if chyba:
            print(chyba, CARA, sep="\n")
            continue

        pokusy += 1
        bulls, cows = vyhodnot_tip(tajne, tip)
        if bulls == DELKA_CISLA:
            doba = round(time.monotonic() - zacatek, 1)
            print("Correct, you've guessed the right number")
            print("in", pocet_se_slovem(pokusy, "guess", "guesses") + "!")
            print(CARA, "That's amazing!", sep="\n")
            print(f"Time: {doba} seconds")
            return pokusy

        print(pocet_se_slovem(bulls, "bull", "bulls"),
              pocet_se_slovem(cows, "cow", "cows"), sep=", ")
        print(CARA)


def hlavni() -> None:
    """Spouští hry a vypisuje počty pokusů od spuštění programu."""
    statistiky = []
    while True:
        statistiky.append(hraj_kolo(vytvor_cislo()))
        print("Game statistics:")
        for hra, pokusy in enumerate(statistiky, 1):
            print(f"Game {hra}:", pocet_se_slovem(pokusy, "guess", "guesses"))

        odpoved = input("Play again? (y/n): ").strip().lower()
        while odpoved not in ("y", "n"):
            odpoved = input("Please enter y or n: ").strip().lower()
        if odpoved == "n":
            break


if __name__ == "__main__":
    hlavni()
