import random

QUOTES = [
    ("The only way to do great work is to love what you do.", "Steve Jobs"),
    ("It always seems impossible until it's done.", "Nelson Mandela"),
    ("Whether you think you can or you think you can't, you're right.", "Henry Ford"),
    ("The best time to plant a tree was 20 years ago. The second best time is now.", "Chinese Proverb"),
    ("Do what you can, with what you have, where you are.", "Theodore Roosevelt"),
    ("Success is not final, failure is not fatal: it is the courage to continue that counts.", "Winston Churchill"),
    ("Believe you can and you're halfway there.", "Theodore Roosevelt"),
    ("Act as if what you do makes a difference. It does.", "William James"),
    ("You miss 100% of the shots you don't take.", "Wayne Gretzky"),
    ("The future belongs to those who believe in the beauty of their dreams.", "Eleanor Roosevelt"),
]


def main():
    quote, author = random.choice(QUOTES)
    print(f'"{quote}" — {author}')


if __name__ == "__main__":
    main()