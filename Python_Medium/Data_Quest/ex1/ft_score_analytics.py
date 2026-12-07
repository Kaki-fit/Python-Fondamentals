import sys


def main():
    print("=== Player Score Analytics ===")
    if len(sys.argv) == 1:
        print("No scores provided. Usage: python3 "
              "ft_score_analytics.py <score1> <score2> ...")
    elif len(sys.argv) > 1:
        liste = []
        for i in sys.argv[1:]:
            try:
                liste.append(int(i))
            except ValueError:
                print(f"Invalid parameter: '{i}'")
        if len(liste) == 0:
            print("No scores provided. Usage: python3 "
                  "ft_score_analytics.py <score1> <score2> ...")
            return
        print(f"Scores processed:{liste}")
        print("Arguments received :", len(liste))
        total = 0
        for arg in liste:
            total = total + int(arg)
        print(f"Total: {total}")
        print(f"Average score: {total / len(sys.argv[1:])}")
        num = max(int(x) for x in liste)
        print(f"High score: {num}")
        numm = min(int(x) for x in liste)
        print(f"Low score: {numm}")
        resul = num - numm
        print(f"Score range: {resul}")


if __name__ == "__main__":
    main()
