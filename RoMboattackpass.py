import os
import time
import random
from rich.console import Console
from rich.panel import Panel
from rich.text import Text
from rich.align import Align
from rich.progress import Progress, BarColumn, TextColumn

console = Console()

# ================= CLEAR =================
def clear():
    os.system("cls" if os.name == "nt" else "clear")

# ================= TYPE EFFECT =================
def hacker_type(text, speed=0.03):
    for c in text:
        console.print(c, style="bold red", end="")
        time.sleep(speed)
    print()

# ================= MATRIX RED =================
def matrix(duration=2):
    chars = "01@#$%&"
    start = time.time()
    while time.time() - start < duration:
        line = "".join(random.choice(chars) for _ in range(console.width))
        console.print(line, style="red")
        time.sleep(0.04)

# ================= BANNER =================
banner = """
██████╗  ██████╗ ███╗   ███╗██████╗  ██████╗ 
██╔══██╗██╔═══██╗████╗ ████║██╔══██╗██╔═══██╗
██████╔╝██║   ██║██╔████╔██║██████╔╝██║   ██║
██╔══██╗██║   ██║██║╚██╔╝██║██╔══██╗██║   ██║
██║  ██║╚██████╔╝██║ ╚═╝ ██║██████╔╝╚██████╔╝
╚═╝  ╚═╝ ╚═════╝ ╚═╝     ╚═╝╚═════╝  ╚═════╝
"""

# ================= LOGIN =================
def login():
    while True:
        clear()
        console.print(Panel("[bold red]SECURE TERMINAL By RoMboo[/bold red]", border_style="red"))
        u = console.input("[red]Login > [/red]")
        p = console.input("[red]Password > [/red]", password=True)

        if u == "rombo" and p == "15x3":
            hacker_type(">> Uesr SaFe")
            time.sleep(1)
            break
        else:
            hacker_type(">> ACCESS DENIED")
            time.sleep(1)

# ================= FAKE PASSWORD GUESS =================
def fake_password_guess(username):
    clear()
    matrix(1)

    console.print(Panel(
        f"[bold red]PASSWORD GUESSING[/bold red]\nTarget: {username}",
        border_style="red"
    ))

    base = username.lower()
    passwords = [
        base,
        base + "123",
        base + "2024",
        base + "@123",
        base + "prof",
        base[::-1]
    ]

    for pwd in passwords:
        console.print(f"[red][TRYING][/red] {pwd}")
        time.sleep(random.uniform(0.3, 0.6))

    found = random.choice(passwords)

    console.print(Panel(
        f"[bold red]PASSWORD FOUND[/bold red]\n\n"
        f"User: {username}\n"
        f"Pass: [white]{found}[/white]",
        border_style="red"
    ))
    input("\nPress ENTER...")

# ================= MENU =================
def menu():
    console.print(Panel("""
[red]1[/red] Guess Password HaKing
[red]clear[/red]
[red]exit[/red]
""", border_style="red"))

# ================= MAIN =================
def main():
    login()
    clear()
    console.print(Align.center(Text(banner, style="bold red")))
    menu()

    while True:
        cmd = console.input("[red][rombo@redhack]$ [/red]")

        if cmd == "exit":
            break
        elif cmd == "clear":
            clear()
            console.print(Align.center(Text(banner, style="bold red")))
            menu()
        elif cmd == "1":
            user = console.input("[red]Username: [/red]")
            fake_password_guess(user)
            clear()
            menu()
        else:
            console.print("[bold red]Unknown command[/bold red]")

if __name__ == "__main__":
    main()