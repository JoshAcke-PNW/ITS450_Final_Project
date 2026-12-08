# Controlled Attack Scenarios (Person 1 — Attack & Vulnerability Analysis)

## Target Application
- **File:** `ping_vulnerable.py`
- **Environment:** Windows (`cmd.exe` via Python `subprocess.run(..., shell=True)`)
- **Root Cause:** User input (`target`) is concatenated directly into `f"ping -n 2 {target}"` and executed with `shell=True`. On Windows, `cmd.exe /c` parses the full string and interprets shell metacharacters (`&`, `&&`, `|`, `>`) as command separators or redirection operators rather than literal IP address characters.

---

## Test Cases

### 0. Baseline — Legitimate Input
- **Input:** `127.0.0.1`
- **Command Executed:** `ping -n 2 127.0.0.1`
- **Vulnerable Result:** Sends 2 ICMP echo requests to localhost and exits cleanly.
- **Expected Patched Result (Person 2 / 3):** Identical normal ping behavior.

### 1. Unconditional Command Chaining (`&`) — User & Privilege Discovery
- **Input:** `127.0.0.1 & whoami`
- **Command Executed:** `ping -n 2 127.0.0.1 & whoami`
- **Mechanism:** In `cmd.exe`, `&` runs the second command unconditionally after the first finishes (even if `ping` fails).
- **Vulnerable Result:** Pings localhost, then prints the current Windows user and domain/machine account (`whoami`).
- **Expected Patched Result:** Rejected by IP validation; `whoami` is never executed.

### 2. Conditional Command Chaining (`&&`) — Host & Directory Enumeration
- **Input:** `127.0.0.1 && hostname && dir`
- **Command Executed:** `ping -n 2 127.0.0.1 && hostname && dir`
- **Mechanism:** `&&` executes subsequent commands if the preceding command succeeds (exit code `0`).
- **Vulnerable Result:** Pings localhost, prints the machine hostname, and lists files in the current working directory.
- **Expected Patched Result:** Rejected by IP validation; neither `hostname` nor `dir` runs.

### 3. Output Redirection (`>`) — Arbitrary File Write (Integrity Impact)
- **Input:** `127.0.0.1 & echo COMMAND_INJECTION_PROOF > proof.txt & type proof.txt`
- **Command Executed:** `ping -n 2 127.0.0.1 & echo COMMAND_INJECTION_PROOF > proof.txt & type proof.txt`
- **Mechanism:** Combines `&` chaining with `>` redirection to create or overwrite a file on disk, then reads it back with `type`.
- **Vulnerable Result:** Creates `proof.txt` in the project directory containing `COMMAND_INJECTION_PROOF` and prints its contents.
- **Expected Patched Result:** Rejected by IP validation; no file is created.
- **Cleanup Note:** Delete `proof.txt` after testing (`del proof.txt`).