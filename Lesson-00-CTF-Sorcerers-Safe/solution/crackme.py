# ==========================================================
#  The Sorcerer's Lock
#  Speak the secret word, and the safe (2.zip) shall open.
#  The word is not written here - only the SEALED numbers the
#  Sorcerer left behind. Each number, unsealed, gives one letter:
#
#        letter = number * 3 + position * 5
#
#  Unseal them all and speak what they spell.
# ==========================================================

SEALED = [39, 35, 30, 32, 27, 30]

def unseal(numbers):
    word = ""
    for position, number in enumerate(numbers):
        letter_code = number * 3 + position * 5
        word += chr(letter_code)
    return word

def main():
    guess = input("Speak the secret word: ")
    if guess == unseal(SEALED):
        print("The tumblers fall - the Sorcerer's safe is yours.")
    else:
        print("Nope. The Sorcerer laughs at you.")

if __name__ == "__main__":
    main()
