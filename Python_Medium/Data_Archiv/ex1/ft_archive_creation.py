import sys
import typing


def main() -> None:
    if len(sys.argv) == 1:
        print(f"Usage: {sys.argv[0]} <file>")
    elif len(sys.argv) >= 2:
        print("=== Cyber Archives Recovery ===")
        print(f"Accessing file '{sys.argv[1]}'")
        try:
            fichier: typing.IO = open(sys.argv[1], "r", encoding="utf-8")
            contenu = fichier.read()
            fichier.close()
            print("---\n")
            print(contenu)
            print("\n---")
            print(f"File '{sys.argv[1]}' closed.\n")
            print("Transform data :")
            lignes = contenu.splitlines()
            transformed = ""
            for ligne in lignes:
                transformed += ligne + "#\n"
            print("---\n")
            print(transformed)
            print("\n---")
            new = input("Entre new file name (or empty): ")
            if new == "":
                print("No saving data")
            else:
                print(f"Saving data to '{new}'")
                try:
                    fichier_new: typing.IO = open(new, "w")
                    fichier_new.write(transformed)
                    fichier_new.close()
                    print("Data not saved.")
                except Exception as Error:
                    print(f"Error opening file '{new}': {Error}")
                    print("Data not saved")
        except Exception as Error:
            print(f"Error opening file '{sys.argv[1]}': {Error}")


if __name__ == "__main__":
    main()
