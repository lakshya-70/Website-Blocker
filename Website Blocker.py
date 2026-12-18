#82th github project --> Website Blocker
print('----------Website Blocker----------')
import os
import ctypes

REDIRECT = "127.0.0.1"
BLOCK_START = "# --- PYTHON BLOCKER START ---"
BLOCK_END = "# --- PYTHON BLOCKER END ---"

HOSTS_PATH = (
    r"C:\Windows\System32\drivers\etc\hosts"
    if os.name == "nt"
    else "/etc/hosts"
)


def is_admin():
    try:
        if os.name == "nt":
            return ctypes.windll.shell32.IsUserAnAdmin() != 0
        return os.geteuid() == 0
    except Exception:
        return False


def read_hosts():
    with open(HOSTS_PATH, "r", encoding="utf-8") as f:
        return f.read()


def write_hosts(content):
    with open(HOSTS_PATH, "w", encoding="utf-8") as f:
        f.write(content)


def remove_existing_block(content):
    if BLOCK_START in content and BLOCK_END in content:
        before = content.split(BLOCK_START)[0]
        after = content.split(BLOCK_END)[1]
        return before + after
    return content


def block_sites(sites):
    content = remove_existing_block(read_hosts())

    block = f"\n{BLOCK_START}\n"
    for site in sites:
        block += f"{REDIRECT} {site}\n"
        block += f"{REDIRECT} www.{site}\n"
    block += f"{BLOCK_END}\n"

    write_hosts(content + block)
    print(f"Blocked {len(sites)} site(s).")
    print("Tip: Run 'ipconfig /flushdns' in terminal if sites still load.")


def unblock_sites():
    content = read_hosts()
    if BLOCK_START not in content:
        print("No blocked sites found.")
        return

    write_hosts(remove_existing_block(content))
    print("All sites unblocked.")


def main():
    print("WEBSITE BLOCKER")
    print(f"Hosts file: {HOSTS_PATH}\n")

    if not is_admin():
        print("Please run VS Code / Terminal as Administrator to edit the hosts file.")
        return

    print("1. Block sites")
    print("2. Unblock all")
    print("3. Quit")
    choice = input("Choose: ").strip()

    try:
        if choice == "1":
            raw = input("Sites to block (comma-separated): ").strip()
            sites = [
                s.strip().lower()
                .replace("https://", "")
                .replace("http://", "")
                .replace("www.", "")
                for s in raw.split(",")
                if s.strip()
            ]
            if sites:
                block_sites(sites)
        elif choice == "2":
            unblock_sites()
        elif choice == "3":
            print("Goodbye!")
    except PermissionError:
        print("Permission denied. Make sure you are running as Administrator.")

main()