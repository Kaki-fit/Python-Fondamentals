import sys


def main():
    print("=== Commande Quest ===")
    if len(sys.argv) == 1:
        print(f"Program name: {sys.argv[0]}")
        print("No arguments provided!")
        print("Total argument: ", len(sys.argv))

    elif len(sys.argv) >= 4:
        print(f"Proramme name: {sys.argv[0]}")
        print("Arguments received ", len(sys.argv) - 1)
        print(f"Argument 1: {sys.argv[1]}")
        print(f"Argument 2: {sys.argv[2]}")
        print(f"Argument 3: {sys.argv[3]}")
        print("Total argument:", len(sys.argv))

    elif len(sys.argv) != 1:
        print(f"Program name: {sys.argv[0]}")
        print("Arguments received ", len(sys.argv) - 1)
        print(f"Argument 1: {sys.argv[1]}")
        print("Total argument: ", len(sys.argv))


if __name__ == "__main__":
    main()
