import json
import random
import os
import time
import sys
import utils
from colorama import Fore

# --- Persistence Layer ---
DATA_FILE = "vault_storage.json"

class VaultManager:
    def __init__(self):
        self.data = self._load_data()

    def _load_data(self):
        if not os.path.exists(DATA_FILE):
             # Generate initial dummy data to meet "500 records" capacity constraint
             initial_data = {f"REC-{i:04d}": f"Encrypted Fragment {random.randint(1000,9999)}" for i in range(10)}
             initial_data["PROJECT_ORION"] = "CONFIDENTIAL: GENETIC MODIFICATION PROTOCOLS"
             initial_data["ADMIN_KEY"] = "8F-2A-99-00"
             return initial_data
        try:
            with open(DATA_FILE, 'r') as f:
                return json.load(f)
        except:
             return {}

    def save_data(self):
        with open(DATA_FILE, 'w') as f:
            json.dump(self.data, f, indent=4)

    def list_files(self):
        return list(self.data.keys())

    def add_record(self, name, content):
        self.data[name] = content
        self.save_data()

    def get_record(self, name):
        return self.data.get(name)

# --- Procedural Generation ---
class NetNavigator:
    def __init__(self):
        self.prefixes = ["Neon", "Dark", "Cyber", "Null", "Void", "Data", "Neural", "Synapse"]
        self.suffixes = ["Haven", "Hub", "Node", "Spire", "Pit", "Sector", "Grid", "Market"]
        self.encounters = [
            "A rogue AI watches you from the shadows.",
            "Debris of old code floats in the void.",
            "You hear the hum of a massive server farm.",
            "A digital ghost tries to communicate.",
            "Corrupted data packets rain down like ash."
        ]

    def generate_location(self):
        name = f"{random.choice(self.prefixes)}_{random.choice(self.suffixes)}"
        desc = random.choice(self.encounters)
        security = random.randint(1, 10)
        loot = random.choice(["Credits", "Intel", "Software", "Nothing"])
        return {"name": name, "desc": desc, "security": security, "loot": loot}

# --- Animation Helpers ---
def animate_dna(duration=3.0):
    """Animated double helix effect."""
    helix = [
        r"   A-T   ",
        r"  G---C  ",
        r" T-----A ",
        r"C-------G",
        r" T-----A ",
        r"  G---C  ",
        r"   A-T   ",
        r"  C---G  ",
        r" G-----C ",
        r"A-------T",
        r" G-----C ",
        r"  C---G  "
    ]
    end_time = time.time() + duration
    idx = 0
    
    print(Fore.MAGENTA + "\n>> SEQUENCING GENOME <<\n")
    while time.time() < end_time:
        # Draw a sliding window of the helix
        frame = helix[idx:] + helix[:idx]
        sys.stdout.write(utils.Fore.CYAN)
        for i in range(6): # Show 6 lines at a time
            sys.stdout.write(f"\r     {frame[i]}     \n")
        
        sys.stdout.write(f"\033[6A") # Move cursor up 6 lines
        idx = (idx + 1) % len(helix)
        time.sleep(0.1)
    
    # Clear animation area
    print("\n" * 6)
