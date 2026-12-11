
import subprocess  # Lets Python execute operating system commands, such as ping.
import ipaddress  # Lets Python validate whether an input is a legitimate IP address.


def ping_host(target: str) -> None:
    try:
        ip = ipaddress.ip_address(target)  # Prevents inputs like 127.0.0.1 & whoami
        command = ["ping", "-n", "2", str(ip)]  # ping runs the ping utility, -n specifies the number of requests on Windows, 2 is the number of requests, str(ip) converts the IP address into a string

        print(f"\n[DEBUG] Executing command: {command}\n")

        subprocess.run(command, shell=False, timeout=10)  # Executes the command safely without using the Windows command shell.

    except ValueError:
        print("Invalid input. Please enter a valid IP address.")  # Rejects input that is not a valid IP address.

    except subprocess.TimeoutExpired:
        print("The ping operation timed out.")  # Handles commands that take longer than 10 seconds.


def main() -> None:
    print("=== Network Ping Utility (Patched Version) ===")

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

# test values
# 127.0.0.1
# 127.0.0.1 & whoami
# 127.0.0.1 && hostname && dir
# 127.0.0.1 & echo COMMAND_INJECTION_PROOF > proof.txt & type proof.txt