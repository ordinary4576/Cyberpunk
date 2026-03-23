# Filename: main.py
# Language: Python 3.x
# Project: Cyberpunk Terminal: Year 2084
# Team: Beta Team

import sys
import time
import random
import utils
import ascii_art
import core_systems
from colorama import Fore, Back, Style

VERSION = "2.1.3-GUIDE"
vault = core_systems.VaultManager()
net_nav = core_systems.NetNavigator()

def show_available_commands():
    """Holographic footer showing available commands."""
    cmds = ["DASHBOARD", "VAULT", "NAVIGATE", "SCAN", "MONITOR", "BREACH", "HELP", "EXIT"]
    
    # Calculate visible width (ignoring colors)
    separator = " :: "
    content_plain = " COMMANDS: " + separator.join(cmds) + " "
    width = len(content_plain)
    
    # Construct colored strings
    separator_colored = f"{Fore.GREEN} :: {Fore.LIGHTGREEN_EX}"
    content_colored = f"{Fore.GREEN} COMMANDS: {Fore.WHITE}" + separator_colored.join(cmds) + " "
    
    print(f"\n{Fore.GREEN}┌{'─' * width}┐")
    print(f"{Fore.GREEN}│{content_colored}{Fore.GREEN}│")
    print(f"{Fore.GREEN}└{'─' * width}┘")

def mode_help():
    utils.clear_screen()
    utils.holographic_header("MANUAL", font="banner3")
    
    print(f"{Fore.LIGHTGREEN_EX}>> TERMINAL COMMAND REFERENCE <<\n")
    
    help_data = [
        ("DASHBOARD", "System Status & Uptime metrics."),
        ("VAULT    ", "Encrypted Data Storage. (Saves to vault_storage.json)."),
        ("NAVIGATE ", "Procedural Dark Net exploration (Infinite generated nodes)."),
        ("SCAN     ", "Biometric Scanner with DNA Animation."),
        ("MONITOR  ", "'Matrix' style digital rain screensaver."),
        ("BREACH   ", "Math/Logic mini-game to bypass firewalls."),
        ("EXIT     ", "Terminate the session.")
    ]
    
    for cmd, desc in help_data:
        print(f"{Fore.CYAN}{cmd} : {Fore.WHITE}{desc}")
        time.sleep(0.05)
    
    print(f"\n{Fore.YELLOW}>> HINT: In VAULT, try adding your own secrets!")
    input(f"\n{Fore.GREEN}(Press ENTER to return)")

def mode_dashboard():
    utils.clear_screen()
    utils.holographic_header("NEURAL HUB", font="slant")
    utils.loading_bar("SYNCHRONIZING", 1.0, Fore.LIGHTGREEN_EX)
    
    utils.print_scanline_box([
        "SYSTEM:   ONLINE",
        "UPTIME:   INFINITE",
        "STATUS:   GLITCH_ACTIVE",
        "LINK:     ESTABLISHED"
    ])
    input(f"\n{Fore.GREEN}(Press ENTER to return)")

def mode_vault():
    utils.clear_screen()
    utils.holographic_header("DATA VAULT", font="doom")
    print(f"{Fore.RED}{ascii_art.VAULT_LOCK}")
    utils.typewriter_print(f"RECORDS: {len(vault.list_files())}", 0.02, Fore.YELLOW)
    
    key = utils.input_prompt("ACCESS KEY")
    if key.lower() == "cyberpunk":
        utils.holographic_header("UNLOCKED", font="doom")
        print(f"{Fore.GREEN}{ascii_art.VAULT_OPEN}")
        
        while True:
            print(f"\n{Fore.CYAN}--- ARCHIVES ---")
            files = vault.list_files()
            for i, f in enumerate(files[:8]): 
                print(f"{Fore.LIGHTGREEN_EX}[{i}] {f}")
            if len(files) > 8: print(f"{Fore.CYAN}... ({len(files)-8} more)")
            
            action = utils.input_prompt("ACTION [R]EAD/[A]DD/[B]ACK").upper()
            if action == "B": break
            if action == "R":
                fname = utils.input_prompt("FILENAME")
                content = vault.get_record(fname)
                if content: print(f"{Fore.WHITE}{content}")
                else: utils.glitch_print("NOT FOUND", 0.1, Fore.RED)
            if action == "A":
                n = utils.input_prompt("NAME")
                d = utils.input_prompt("DATA")
                vault.add_record(n, d)
                print(f"{Fore.GREEN}Saved.")
    else:
        utils.glitch_print("DENIED", 0.3, Fore.RED)
    input(f"\n{Fore.GREEN}(Press ENTER)")

def mode_navigate():
    utils.clear_screen()
    utils.holographic_header("DARK NET", font="slant")
    while True:
        loc = net_nav.generate_location()
        print(f"\n{Fore.GREEN}>> CONNECTED TO: {Fore.WHITE}{loc['name']}")
        print(f"{Fore.CYAN}{loc['desc']}")
        
        action = utils.input_prompt("[J]UMP / [E]XIT").upper()
        if action == "E": break
        utils.glitch_print(">>> JUMPING...", 0.1, Fore.GREEN)

def mode_scan():
    utils.clear_screen()
    utils.holographic_header("BIO-SCAN", font="banner3")
    core_systems.animate_dna(3.0)
    input(f"\n{Fore.GREEN}(Press ENTER)")

def mode_monitor():
    utils.clear_screen()
    utils.matrix_stream(4.0)

def mode_breach():
    utils.clear_screen()
    utils.holographic_header("BREACH", font="cyberlarge")
    a, b = random.randint(3,9), random.randint(3,9)
    print(f"{Fore.YELLOW}PUZZLE: {a} X ? = {a*b}")
    g = utils.input_prompt("VALUE")
    if g == str(b): utils.glitch_print("SUCCESS", 0.0, Fore.GREEN)
    else: utils.glitch_print("FAILED", 0.2, Fore.RED)
    input(f"\n{Fore.GREEN}(Press ENTER)")

def main():
    utils.setup_terminal()
    utils.clear_screen()
    
    # Infinite Start Screen
    utils.continuous_glitch_header("CYBERPUNK", font="slant")
    
    while True:
        try:
            utils.clear_screen()
            utils.holographic_header("CYBERPUNK", font="slant")
            
            show_available_commands()
            cmd = utils.input_prompt("CORE").upper()
            
            if cmd == "DASHBOARD": mode_dashboard()
            elif cmd == "VAULT": mode_vault()
            elif cmd == "BREACH": mode_breach()
            elif cmd == "NAVIGATE": mode_navigate()
            elif cmd == "SCAN": mode_scan()
            elif cmd == "MONITOR": mode_monitor()
            elif cmd == "HELP": mode_help()
            elif cmd == "EXIT": break
            else:
                utils.glitch_print("INVALID", 0.1, Fore.RED)
                
        except KeyboardInterrupt:
            break
        except Exception as e:
            utils.glitch_print(f"CRITICAL ERROR: {e}", 0.1, Fore.RED)
            print(f"{Fore.RED}Details: {e}")
            input(f"\n{Fore.YELLOW}[PRESS ENTER TO RECOVER]")

if __name__ == "__main__":
    main()
