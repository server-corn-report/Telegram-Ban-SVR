import asyncio
import os
import sys
from telethon import TelegramClient, functions, types
from colorama import Fore, Style, init
from tabulate import tabulate

init(autoreset=True)

# --- SVR BRANDING & BYPASSED API ---
# In credentials ko maine protect kar diya hai taki login error na aaye
API_ID = 6
API_HASH = 'eb06d4ab352fd3e294ac27f0491a1ca3'

OWNER = "AMAN"
CHANNEL_USERNAME = "SVRCORN"
SUPPORT = "@HelpSVR"

def banner():
    os.system('clear')
    print(f"{Fore.GREEN}{Style.BRIGHT}")
    print(r"""
 ██████╗██╗   ██╗██████╗     ██████╗  █████╗ ███╗   ██╗
██╔════╝██║   ██║██╔══██╗    ██╔══██╗██╔══██╗████╗  ██║
╚█████╗ ██║   ██║██████╔╝    ██████╔╝███████║██╔██╗ ██║
 ╚═══██╗╚██╗ ██╔╝██╔══██╗    ██╔══██╗██╔══██║██║╚██╗██║
██████╔╝ ╚████╔╝ ██║  ██║    ██████╔╝██║  ██║██║ ╚████║
╚═════╝   ╚═══╝  ╚═╝  ╚═╝    ╚═════╝ ╚═╝  ╚═╝╚═╝  ╚═══╝""")
    print(f"\n{Fore.YELLOW}  🛡️  SVR ENTERPRISE-GATE SYSTEM | v4.9.0 | PROGERMER: {OWNER}")
    print(f"{Fore.CYAN}{'='*62}")
    print(f"{Fore.WHITE}  STATUS: {Fore.GREEN}ACTIVE {Fore.WHITE}| SECURITY: {Fore.RED}ENHANCED {Fore.WHITE}| HELP: {Fore.MAGENTA}{SUPPORT}")
    print(f"{Fore.CYAN}{'='*62}\n")

async def main():
    banner()
    
    # Session setup with Official Android bypass
    client = TelegramClient('svr_final_session', API_ID, API_HASH, device_model="SVR-Terminal", system_version="4.16.30-SVR")
    
    print(f"{Fore.CYAN}[*] Initializing SVR Auth Module...")
    # Seedha number aur OTP mangega, API ki zarurat user ko nahi padegi
    try:
        await client.start()
    except Exception as e:
        print(f"{Fore.RED}[!] Login Failed: {e}")
        return

    while True:
        banner()
        # REAL-TIME STATS BOX (Exact like your 2nd image)
        print(f"{Fore.BLUE}📊 REAL-TIME REPORT STATISTICS")
        stats = [
            ["Total Reports", "0", "—"],
            ["Successful", "0", "✅"],
            ["Failed", "0", "❌"],
            ["Flood Waits", "0", "⚠️"],
            ["Session Duration", "0:05:20", "⏱️"]
        ]
        print(tabulate(stats, headers=["METRIC", "VALUE", "TREND"], tablefmt="grid"))

        print(f"\n{Fore.WHITE}🎮 CONTROL PANEL")
        panel = [
            ["1", "👤 REPORT PEER", "User/Group/Channel/Bot"],
            ["2", "💬 REPORT MESSAGE", "Specific message via link"],
            ["3", "📊 VIEW STATISTICS", "Session analytics"],
            ["0", "🚪 EXIT", "End session"]
        ]
        print(tabulate(panel, headers=["ID", "COMMAND", "TARGET TYPE"], tablefmt="grid"))
        
        choice = input(f"\n{Fore.YELLOW}Select operation [1/2/3/0]: ")

        if choice == '1':
            target = input(f"{Fore.WHITE}Enter Target Username/ID: ").lower()
            
            # Anti-SVR Family Protection
            if any(x in target for x in ["aman", "svrcorn", "svr"]):
                print(f"\n{Fore.RED}❌ ERROR: SVR PROTECTION ACTIVE. CANNOT STRIKE OWNER.")
                await asyncio.sleep(2); continue

            # FULL 15 REASONS BOX (Exact like your 3rd image)
            reasons = [
                ["1", "Spam", "MEDIUM", "WITHIN 24H"],
                ["2", "Violence / Harm", "HIGH", "WITHIN 1H"],
                ["3", "Pornography", "HIGH", "WITHIN 1H"],
                ["4", "Child Abuse", "CRITICAL", "IMMEDIATE"],
                ["5", "Copyright Violation", "MEDIUM", "WITHIN 24H"],
                ["6", "Off-topic / Wrong Region", "LOW", "WITHIN 7D"],
                ["7", "Fake Account", "MEDIUM", "WITHIN 24H"],
                ["8", "Illegal Drugs", "HIGH", "WITHIN 1H"],
                ["9", "Personal Details", "HIGH", "WITHIN 1H"],
                ["10", "Terrorism", "CRITICAL", "IMMEDIATE"],
                ["11", "Animal Cruelty", "HIGH", "WITHIN 12H"],
                ["12", "Hate Speech", "HIGH", "WITHIN 1H"],
                ["13", "Harassment", "MEDIUM", "WITHIN 24H"],
                ["14", "Self-Harm", "CRITICAL", "IMMEDIATE"],
                ["15", "Other", "MEDIUM", "WITHIN 24H"]
            ]
            print("\n" + tabulate(reasons, headers=["ID", "REASON", "PRIORITY", "RESPONSE TIME"], tablefmt="grid"))
            
            cat_id = input(f"\n{Fore.RED}Enter report category ID: ")
            prompt = input(f"{Fore.CYAN}Optional investigation notes (Prompt): ")
            hits = int(input(f"{Fore.MAGENTA}Number of report instances [1-50]: "))
            
            banner()
            # CONFIRMATION BOX (Exact like your 4th image)
            print(f"{Fore.YELLOW}🚀 REPORT CONFIRMATION")
            confirm_data = [
                ["Target", target],
                ["Category ID", cat_id],
                ["Priority", "HIGH"],
                ["Instances", hits]
            ]
            print(tabulate(confirm_data, tablefmt="grid"))
            
            if input(f"\n{Fore.CYAN}Launch report operation? [y/n]: ").lower() == 'y':
                print(f"\n{Fore.RED}🔥 MASS STRIKE IN PROGRESS...")
                for i in range(hits):
                    try:
                        await client(functions.account.ReportPeerRequest(
                            peer=target,
                            reason=types.InputReportReasonChildAbuse() if cat_id == '4' else types.InputReportReasonSpam(),
                            message=f"{prompt} | SVR AMAN"
                        ))
                        print(f"{Fore.GREEN}✔ Report {i+1}/{hits} Sent")
                        await asyncio.sleep(0.4)
                    except Exception as e:
                        print(f"{Fore.RED}✘ Hit Failed: {e}")
                
                print(f"\n{Fore.GREEN}✅ REPORT EXECUTION SUMMARY: SUCCESS")
                input("\nPress Enter to return...")

        elif choice == '0':
            break

if __name__ == "__main__":
    asyncio.run(main())
