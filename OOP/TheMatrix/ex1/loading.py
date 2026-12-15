import importlib
import sys

DEPS: dict[str, str] = {
    "pandas": "Data manipulation ready",
    "numpy": "Numerical computation ready",
    "matplotlib": "Visualization ready",
}


def check_deps() -> bool:
    missing: list[str] = []
    for name, desc in DEPS.items():
        try:
            mod = importlib.import_module(name)
            print(f"[OK] {name} ({mod.__version__}) - {desc}")
        except ImportError:
            print(f"[MISSING] {name}")
            missing.append(name)
    if missing:
        print("\npip: pip install -r requirements.txt")
        print("Poetry: poetry install")
        return False
    return True


def main() -> None:
    print("LOADING STATUS: Loading programs...")

    manager = "Poetry" if "pypoetry" in sys.prefix else "pip"
    print(
        "Poetry: deps resolved and locked in poetry.lock"
        if manager == "Poetry"
        else "pip: deps installed from requirements.txt"
    )

    print("Checking dependencies:")
    if not check_deps():
        sys.exit(1)

    import matplotlib

    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    import numpy as np
    import pandas as pd

    print("Analyzing Matrix data...")
    print("Processing 1000 data points...")
    rng = np.random.default_rng()
    t = np.arange(1000)
    signal = rng.normal(0, 1, 1000).cumsum()
    df = pd.DataFrame({"t": t, "signal": signal})
    df["smooth"] = df["signal"].rolling(50).mean()
    print(df.describe())

    print("Generating visualization...")
    plt.plot(df["t"], df["signal"], label="signal")
    plt.plot(df["t"], df["smooth"], label="smooth")
    plt.legend()
    plt.savefig("matrix_analysis.png")

    print("Analysis complete!")
    print("Results saved to: matrix_analysis.png")


if __name__ == "__main__":
    main()
