import random
from helpers import LETTERS, NUMBERS, SPECIALS

def generate_password(length: int, level: int) -> str:
    if level == 1:
        chars = [random.choice(LETTERS) for _ in range(length)]
    elif level == 2:
        letters_len = random.randint(1, length - 1)
        numbers_len = length - letters_len

        chars = (
            [random.choice(LETTERS) for _ in range(letters_len)]
            + [random.choice(NUMBERS) for _ in range(numbers_len)]
        )
    elif level == 3:
        letters_len = random.randint(1, length - 2)
        numbers_len = random.randint(1, length - letters_len - 1)
        specials_len = length - letters_len - numbers_len

        chars = (
            [random.choice(LETTERS) for _ in range(letters_len)]
            + [random.choice(NUMBERS) for _ in range(numbers_len)]
            + [random.choice(SPECIALS) for _ in range(specials_len)]
        )
    else:
        chars = [random.choice(LETTERS) for _ in range(length)]

    random.shuffle(chars)
    return "".join(chars)