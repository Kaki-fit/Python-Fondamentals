import sys
import importlib
import importlib.metadata

packages = {
    "pandas": "Data manipulation ready",
    "numpy": "Numerical computation ready",
    "matplotlib": "Visualization ready",
}


def check_dependencies() -> bool:
    success: bool = True
    print("Checking dependencies:")
    for x, desc in packages.items():
        try:
            importlib.import_module(x)
            version = importlib.metadata.version(x)
            print(f"[OK] {x} ({version}) - {desc}")
        except ImportError:
            print(f"[KO] {x} is not installed")
            success = False
    return success


def show_install_instruction() -> None:
    print("\nMissing dependencies! Install them with:")
    print("pip install -r requirements.txt")
    print("or")
    print("poetry install")
    print("poetry run python loading.py")


def show_pip_vs_poetry() -> None:
    env = "poetry" if "pypoetry" in sys.prefix else "pip"
    print(f"\nEnvironment: {env} ({sys.prefix})")
    print("pip: requirements.txt | poetry:pyproject.toml + poetry.lock")


def analyze_matrix() -> None:
    import numpy as np
    import pandas as pd
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt

    print("\nAnalyzing Matrix data...")
    rng = np.random.default_rng()
    df = pd.DataFrame({
        "player_hp": rng.integers(50, 250, size=1000),
        "boss_hp": rng.integers(350, 650, size=1000),
    })
    df["win_rate"] = (df["player_hp"] + 100) / df["boss_hp"]*100
    print(f"Processing {len(df)} data points...")
    print(f"Average win rate: {df['win_rate'].mean():.1f}%")
    print("Generating visualization...")
    plt.scatter(df["player_hp"], df["win_rate"], s=10)
    plt.title("Player vs boss")
    plt.xlabel("Player HP")
    plt.savefig("matrix_analysis.png")
    plt.close()
    print("\nAnalysis complete!")
    print("Results saved to: matrix_analysis.png")


def main():
    print("LOADING STATUS: Loading programs...\n")
    if not check_dependencies():
        show_install_instruction()
        sys.exit(1)
        show_pip_vs_poetry()
    analyze_matrix()


if __name__ == "__main__":
    main()
