def secure_archive(
    filename: str,
    action: str = "read",
    content: str = ""
) -> tuple[bool, str]:
    if action == "read":
        try:
            with open(filename, "r", encoding="utf-8") as fichier:
                contenu: str = fichier.read()
            return (True, contenu)
        except Exception as Error:
            return (False, str(Error))
    elif action == "write":
        try:
            with open(filename, "w", encoding="utf-8") as fichier:
                fichier.write(content)
            return (True, "Content successfully written to file")
        except Exception as Error:
            return (False, str(Error))
    else:
        return (False, "Invalid action")


def main() -> None:
    print("=== Cyber Archives Security ===\n")

    print("Using 'secure_archive' to read from a nonexistent file:")
    result = secure_archive("/not/existing/file", "read")
    print(result, "\n")

    print("Using 'secure_archive' to read from an inaccessible file:")
    result = secure_archive("/etc/master.passwd", "read")
    print(result, "\n")

    print("Using 'secure_archive' to read from a regular file:")
    success, contenu = secure_archive("ancient_fragment.txt", "read")
    print((success, contenu), "\n")

    print("Using 'secure_archive' to write previous content to a new file:")
    result = secure_archive("new_fragment.txt", "write", contenu)
    print(result)


if __name__ == "__main__":
    main()
