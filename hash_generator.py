import hashlib

def generate_hash(text):
    print("\n===== HASH VALUES =====\n")

    md5_hash = hashlib.md5(text.encode()).hexdigest()
    sha1_hash = hashlib.sha1(text.encode()).hexdigest()
    sha256_hash = hashlib.sha256(text.encode()).hexdigest()
    sha512_hash = hashlib.sha512(text.encode()).hexdigest()

    print("MD5    :", md5_hash)
    print("SHA-1  :", sha1_hash)
    print("SHA-256:", sha256_hash)
    print("SHA-512:", sha512_hash)


def main():
    print("=" * 40)
    print("      TEXT HASH GENERATOR")
    print("=" * 40)

    while True:
        text = input("\nEnter text to hash: ")

        if text.strip() == "":
            print("Text cannot be empty!")
            continue

        generate_hash(text)

        choice = input("\nGenerate another hash? (y/n): ").lower()

        if choice != "y":
            print("\nThank you for using Hash Generator!")
            break


if __name__ == "__main__":
    main()