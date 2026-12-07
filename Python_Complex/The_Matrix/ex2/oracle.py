import os
from dotenv import load_dotenv


package: dict[str, str] = {
    "MATRIX_MODE": "Mode",
    "DATABASE_URL": "Database",
    "API_KEY": "API Access",
    "LOG_LEVEL": "Log Level",
    "ZION_ENDPOINT": "Zion Network"
}


def main() -> None:
    print("\nLOADING STATUS: Loading programs...\n")
    print("Configuration loaded:")
    setting_pass = True
    env_loaded = load_dotenv()
    for setting in package:
        value = os.getenv(setting)
        if not value:
            print(f"[MISSING] No configuration for {setting}")
            setting_pass = False
            continue
        elif setting == "DATABASE_URL":
            print(f"{package[setting]}: Configured")
        elif setting == "API_KEY":
            print(f"{package[setting]}: Configured")
        elif setting == "LOG_LEVEL":
            print(f"{package[setting]}: {value}")
        elif setting == "ZION_ENDPOINT":
            print(f"{package[setting]}: Configured")

    print("\nEnvironment security check:")
    if env_loaded:
        print("[OK] .env values loaded")
    else:
        print("[INFO] No .env values loaded")
    if setting_pass:
        print("[OK] Required configuration is valid")
    else:
        print("[WARNING] Configuration is incomplete or invalid")

    print("\nThe Oracle sees all configurations.")


if __name__ == "__main__":
    main()
