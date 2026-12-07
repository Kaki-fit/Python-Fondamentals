import sys
import typing


def main() -> None:
    if len(sys.argv) == 1:
        print(f"Usage: {sys.argv[0]} <file>")
    elif len(sys.argv) >= 2:
        print("=== Cyber Archives Recovery ===")
        print(f"accesing file: '{sys.argv[1]}'")
        try:
            fichier: typing.IO = open(sys.argv[1], "r", encoding="utf-8")
            contenu = fichier.read()
            fichier.close()
            print("---\n")
            print(contenu)
            print("\n---")
            print(f"File '{sys.argv[1]}' closed")
        except Exception as Error:
            print(f"Error opening file '{sys.argv[1]}: {Error}'")


if __name__ == "__main__":
    main()
