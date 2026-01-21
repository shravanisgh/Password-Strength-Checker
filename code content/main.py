from strength import analyze

def load_wordlist():
    with open("wordlist.txt", "r") as f:
        words = [w.strip() for w in f.readlines()]
    return words

def main():
    print("🔐 Password Strength Checker (Red Team Edition)")
    password = input("Enter a password to test: ")

    wordlist = load_wordlist()
    result = analyze(password, wordlist)

    print("\n--- Result ---")
    print(f"Score: {result['score']}/10")
    print(f"Strength: {result['label']}")
    print(f"Feedback: {result['feedback']}")

if __name__ == "__main__":
    main()
