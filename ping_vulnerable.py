import subprocess


def ping_host(target: str) -> None:
    # VULNERABLE: User input is concatenated directly into a shell command string.
    # On Windows, shell=True passes the entire string to cmd.exe /c,
    # which interprets shell metacharacters like &, &&, |, and >.
    command = f"ping -n 2 {target}"
    print(f"\n[DEBUG] Executing command: {command}\n")

    subprocess.run(command, shell=True)


def main() -> None:
    print("=== Network Ping Utility (Vulnerable Version) ===")
    while True:
        target = input("\nEnter an IP address to ping (or 'q' to quit): ").strip()
        if target.lower() == "q":
            print("Exiting.")
            break
        if not target:
            print("Please enter a value.")
            continue

        ping_host(target)


if __name__ == "__main__":
    main()