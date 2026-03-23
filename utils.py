import sys
import time
import random
import os
import shutil

# Windows-specific keyboard input for non-blocking checks
try:
    import msvcrt
except ImportError:
    msvcrt = None

# Dependency check
try:
    import colorama
    from colorama import Fore, Back, Style
    colorama.init(autoreset=True)
except ImportError:
    class MockColor:
        def __getattr__(self, name): return ""
    Fore = Back = Style = MockColor()

try:
    import pyfiglet
except ImportError:
    pyfiglet = None

# --- Config ---
# Expanded Neon Palette
COLORS = [
    Fore.GREEN, 
    Fore.LIGHTGREEN_EX, 
    Fore.CYAN, 
    Fore.LIGHTCYAN_EX, 
    Fore.WHITE,
    "\033[92m", # Intense Green (ANSI)
    "\033[32m"  # Darker Green (ANSI)
]

def setup_terminal():
    os.system('cls' if os.name == 'nt' else 'clear')
    if os.name == 'nt':
        os.system('title Cyberpunk Terminal: Year 2084')

def clear_screen():
    os.system('cls' if os.name == 'nt' else 'clear')

def typewriter_print(text, speed=0.01, color=Fore.GREEN, end='\n'):
    sys.stdout.write(color)
    for char in text:
        sys.stdout.write(char)
        sys.stdout.flush()
        time.sleep(speed)
    sys.stdout.write(Style.RESET_ALL + end)

def glitch_print(text, corruption_level=0.15, final_color=Fore.CYAN):
    """Prints text with aggressive glitching."""
    chars = "X0#@%&?!/\\<>"
    for _ in range(4):
        corrupted = ""
        for char in text:
            if random.random() < corruption_level:
                corrupted += random.choice(chars)
            else:
                corrupted += char
        sys.stdout.write(f"\r{random.choice(COLORS)}{corrupted}")
        sys.stdout.flush()
        time.sleep(0.04)
    sys.stdout.write(f"\r{final_color}{text}{Style.RESET_ALL}\n")

def holographic_header(text, font="slant"):
    """Simulates a holographic projection with scanlines."""
    if pyfiglet:
        ascii_text = pyfiglet.figlet_format(text, font=font)
    else:
        ascii_text = text
    
    lines = ascii_text.split('\n')
    for line in lines:
        if not line.strip(): continue
        sys.stdout.write(f"\r{Fore.BLUE}----------------------------------------")
        time.sleep(0.01)
        sys.stdout.write(f"\r{Fore.CYAN}{line}")
        print()
        time.sleep(0.01)
    print(Style.RESET_ALL)

def continuous_glitch_header(text, font="slant"):
    """
    Renders the header in an infinite glitch loop until a key is pressed.
    This satisfies the 'continuous' and 'constant' glitch requirement.
    """
    if pyfiglet:
        ascii_text = pyfiglet.figlet_format(text, font=font)
    else:
        ascii_text = text
    
    lines = ascii_text.split('\n')
    
    # Hide cursor
    sys.stdout.write("\033[?25l")
    
    print(f"{Fore.GREEN}>> SYSTEM READY. PRESS ANY KEY TO INITIALIZE INTERFACE <<")
    time.sleep(1.0)

    # Infinite Loop
    while True:
        # Check for keypress to exit loop
        if msvcrt and msvcrt.kbhit():
            msvcrt.getch() # Consume key
            break

        frame = "\033[H" # Move cursor to top (home) instead of clearing fully to reduce flicker
        
        # Random offset properties for this frame
        shift_x = random.randint(0, 3)
        
        # Color flicker: Mostly green/neon
        frame_color = random.choice(COLORS)
        
        for line in lines:
            # Per-line jitter (tearing effect)
            line_shift = shift_x + random.randint(-1, 2)
            if line_shift < 0: line_shift = 0
            
            # Occasional line corruption (visual noise, not digits)
            if random.random() < 0.02:
                frame += f"{Fore.WHITE}{'-' * len(line)}\n"
            else:
                frame += f"{frame_color}{' ' * line_shift}{line}\n"

        sys.stdout.write(frame)
        sys.stdout.flush()
        time.sleep(0.05) # Fast update rate

    # Restore cursor and finalize
    sys.stdout.write("\033[?25h")
    clear_screen()
    print(Fore.LIGHTGREEN_EX + ascii_text)

def print_scanline_box(text_lines):
    width = 60
    print(f"{Fore.BLUE}╔" + "═"*(width-2) + "╗")
    for line in text_lines:
        print(f"{Fore.BLUE}║ {Fore.CYAN}{line:<{width-4}} {Fore.BLUE}║")
    print(f"{Fore.BLUE}╚" + "═"*(width-2) + "╝{Style.RESET_ALL}")

def matrix_stream(duration=2.0):
    end = time.time() + duration
    while time.time() < end:
        line = ""
        for _ in range(shutil.get_terminal_size().columns):
            if random.random() < 0.2:
                line += f"{Fore.GREEN}{random.randint(0,1)}"
            else:
                line += " "
        print(line)
        time.sleep(0.01)

def input_prompt(prompt_text="CMD"):
    sys.stdout.write(f"\n{Fore.LIGHTGREEN_EX}[{Fore.CYAN}{os.getlogin()}{Fore.LIGHTGREEN_EX}]::{Fore.MAGENTA}{prompt_text}{Fore.LIGHTGREEN_EX} >> {Fore.WHITE}")
    return input().strip()
