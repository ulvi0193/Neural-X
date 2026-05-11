import requests
import re
import ollama
import concurrent.futures
from bs4 import BeautifulSoup
import time
import os
import sys

# Professional Terminal Aesthetics
C = '\033[38;5;51m'   # Electric Cyan
G = '\033[38;5;46m'   # Bio-Green
Y = '\033[38;5;226m'  # Warning Gold
R = '\033[38;5;196m'  # Alert Red
B = '\033[38;5;21m'   # Deep Blue
X = '\033[0m'          # Terminal Reset

class NeuralX_Ghost:
    def __init__(self, target_url):
        self.target_url = target_url
        self.session = requests.Session()
        self.session.headers = {
            "User-Agent": "Mozilla/5.0 (X11; Linux x86_64; rv:109.0) Gecko/20100101 Firefox/115.0",
            "Accept": "text/html,application/xhtml+xml,application/xml;q=0.9,image/avif,image/webp,*/*;q=0.8"
        }
        self.intelligence_vault = []
        self.report_file = f"NEURAL_X_DOSSIER_{int(time.time())}.txt"

    def banner(self):
        os.system('cls' if os.name == 'nt' else 'clear')
        print(f"{C}")
        print(r"      _   __                      __      _  __")
        print(r"     / | / /__  __  ___________ _/ /     | |/ /")
        print(r"    /  |/ / _ \/ / / / ___/ __ `/ /      |   / ")
        print(r"   / /|  /  __/ /_/ / /  / /_/ / /      /   |  ")
        print(r"  /_/ |_/\___/\__,_/_/   \__,_/_/      /_/|_|  ")
        print(f"\n{G}  [+] GHOST PROTOCOL ACTIVATED | VERSION 6.0{X}")
        print(f"{Y}  [!] INTEL: DEEP ENTITY EXTRACTION & NEURAL RECONNAISSANCE{X}")
        print(f"{C}" + "-"*65 + f"{X}\n")

    def deep_crawl(self):
        """Recursive scanning of visible and hidden DOM elements."""
        print(f"{Y}[*] PHASE 01: Deep-Scanning Metadata & DOM Structures...{X}")
        try:
            response = self.session.get(self.target_url, timeout=15)
            soup = BeautifulSoup(response.text, 'html.parser')
            
            # Extract Emails using refined regex
            raw_text = response.text
            email_pattern = r'[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}'
            found_emails = list(set(re.findall(email_pattern, raw_text)))
            
            entities = []
            for email in found_emails:
                uid = email.split('@')[0]
                full_name = uid.replace('.', ' ').replace('_', ' ').title()
                entities.append({"name": full_name, "email": email, "handle": uid})
            
            print(f"{G}[+] Successfully extracted {len(entities)} unique identities.{X}")
            return entities
        except Exception as e:
            print(f"{R}[-!-] Critical Connection Failure: {e}{X}")
            return []

    def platform_recon(self, entity):
        """High-speed parallel trace across major digital nodes."""
        print(f"{C}[RECON]{X} Targeting: {entity['name']} (@{entity['handle']})")
        platforms = {
            "LinkedIn": "https://www.linkedin.com/in/{}",
            "GitHub": "https://github.com/{}",
            "Twitter": "https://twitter.com/{}",
            "Instagram": "https://instagram.com/{}",
            "Reddit": "https://reddit.com/user/{}",
            "StackOverflow": "https://stackoverflow.com/users/{}"
        }
        
        footprints = []
        for p_name, p_url in platforms.items():
            try:
                check_url = p_url.format(entity['handle'])
                r = self.session.get(check_url, timeout=4, allow_redirects=True)
                if r.status_code == 200:
                    footprints.append(f"{p_name}: {check_url}")
            except: continue
        
        entity['footprints'] = footprints
        return entity

    def neural_synthesis(self, final_data):
        """AI-driven identity reconstruction and dossier formatting."""
        print(f"\n{Y}[*] PHASE 03: Neural Synthesis & Risk Profiling...{X}")
        
        with open(self.report_file, "w", encoding="utf-8") as f:
            f.write(f"NEURAL-X GHOST PROTOCOL REPORT\nTARGET: {self.target_url}\n")
            f.write("="*60 + "\n\n")

            for item in final_data:
                dossier_text = f"IDENTIFIED ENTITY: {item['name']}\nEMAIL: {item['email']}\n"
                dossier_text += "SOCIAL FOOTPRINTS:\n" + "\n".join([f" - {x}" for x in item['footprints']]) if item['footprints'] else " - No Public Presence Found.\n"
                
                # Safe AI Call
                try:
                    prompt = f"Analyze this identity: {item['name']}. Found links: {item['footprints']}. Provide a short professional summary and risk score (1-10)."
                    ai_response = ollama.chat(model='llama3', messages=[{'role': 'user', 'content': prompt}])
                    analysis = ai_response['message']['content']
                    dossier_text += f"\nNEURAL ANALYSIS:\n{analysis}\n"
                except:
                    dossier_text += "\nNEURAL ANALYSIS: [OFFLINE] Ollama Engine not detected.\n"
                
                dossier_text += "\n" + "-"*40 + "\n"
                f.write(dossier_text)
                print(f"{G}[+] Dossier Compiled for {item['name']}{X}")

        print(f"\n{G}[FINAL] All intelligence saved to: {os.path.abspath(self.report_file)}{X}")

    def boot(self):
        self.banner()
        raw_entities = self.deep_crawl()
        
        if not raw_entities:
            print(f"{R}[!] No targets found on surface. Scan aborted.{X}")
            return

        with concurrent.futures.ThreadPoolExecutor(max_workers=8) as executor:
            processed_intelligence = list(executor.map(self.platform_recon, raw_entities))
        
        self.neural_synthesis(processed_intelligence)

if __name__ == "__main__":
    target = input(f"{C}Input Target Domain (e.g., domain.com): {X}").strip()
    if not target.startswith("http"):
        target = "https://" + target
    
    canavar = NeuralX_Ghost(target)
    canavar.boot()
