"""
Voice Controlled YouTube (Improved Edition)
=========================================
Author: Antigravity Code Assistant
Features:
  - Multi-language/Accent support (optimized for Pakistan/India with en-IN/en-US).
  - Robust command matching (Urdu/Hindi/English keywords).
  - Interactive, colored console dashboard.
  - FailSafe and Connection Timeout protection.
"""

import os
import speech_recognition as sr
import pyautogui
import time
import sys

# Enable ANSI Escape sequences in Windows Console
os.system('')

# Force stdout and stderr to UTF-8 to prevent UnicodeEncodeError on Windows Command Prompt/PowerShell
if sys.stdout.encoding != 'utf-8':
    try:
        sys.stdout.reconfigure(encoding='utf-8')
    except Exception:
        pass
if sys.stderr.encoding != 'utf-8':
    try:
        sys.stderr.reconfigure(encoding='utf-8')
    except Exception:
        pass

# Colors
GREEN = "\033[92m"
YELLOW = "\033[93m"
RED = "\033[91m"
BLUE = "\033[94m"
CYAN = "\033[96m"
WHITE = "\033[97m"
RESET = "\033[0m"
BOLD = "\033[1m"

pyautogui.PAUSE = 0.1
pyautogui.FAILSAFE = False  # Avoid crashing when mouse is in corner

def clean_print(text, color=RESET, is_bold=False):
    style = BOLD if is_bold else ""
    try:
        print(f"{style}{color}{text}{RESET}")
    except UnicodeEncodeError:
        # Fallback if UTF-8 reconfigure failed and terminal doesn't support the character
        safe_text = text.encode('ascii', errors='replace').decode('ascii')
        print(f"{style}{color}{safe_text}{RESET}")

def print_dashboard():
    os.system('cls' if os.name == 'nt' else 'clear')
    clean_print("==================================================", CYAN, True)
    clean_print("        [+] VOICE CONTROL FOR YOUTUBE [+]         ", CYAN, True)
    clean_print("==================================================", CYAN, True)
    clean_print(" [*] HOW TO USE:", YELLOW, True)
    print(" 1. Open YouTube in your browser.")
    print(" 2. Click once on the video player to make it active/focused.")
    print(" 3. Speak your command clearly near the microphone.")
    print("\n ✨ SUPPORTED COMMANDS (English & Roman Urdu):")
    
    commands_list = [
        ("Next Video", "next / next video / agli video / aage"),
        ("Previous Video", "previous / pichli video / peeche"),
        ("Play/Pause", "play / pause / stop / roko / chalao"),
        ("Forward 10s", "forward / plus / aage karo / +10"),
        ("Backward 10s", "backward / minus / peeche karo / -10"),
        ("Volume Up", "volume up / awaz tez / awaz barhao"),
        ("Volume Down", "volume down / awaz kam / volume kam"),
        ("Mute/Unmute", "mute / silent / awaz band"),
        ("Full Screen", "fullscreen / full screen / badi screen"),
        ("Exit Program", "close / exit / band karo / stop")
    ]
    
    for action, triggers in commands_list:
        print(f"   • {BOLD}{WHITE}{action:<16}{RESET} ->  {GREEN}{triggers}{RESET}")
    clean_print("==================================================", CYAN, True)

def do_action(command):
    cmd = command.lower().strip()
    clean_print(f"🎙️ Heard: \"{command}\"", WHITE, True)

    # Keywords definition
    next_kw = ["next video", "next", "agli video", "aage", "skip", "nex", "nest"]
    prev_kw = ["previous video", "previous", "pichli video", "peeche", "piche", "prev", "back video"]
    play_pause_kw = ["play", "pause", "stop", "rok", "roko", "ruko", "chalao", "chalo", "resume", "start", "pose", "pauz", "plei"]
    vol_up_kw = ["volume up", "increase volume", "awaz tez", "awaz barhao", "volume barhao", "loud", "louder", "up", "barhao", "awaz tej"]
    vol_down_kw = ["volume down", "decrease volume", "awaz kam", "volume kam", "slow down", "down", "kam karo", "kam"]
    mute_kw = ["mute", "unmute", "silent", "awaz band", "mewt", "mut"]
    fullscreen_kw = ["fullscreen", "full screen", "badi screen", "bari screen", "screen bari", "screen badi", "maximize"]
    forward_kw = ["forward", "plus", "aage karo", "forward ten", "ten seconds", "forward 10", "forwards", "10 second aage"]
    backward_kw = ["backward", "minus", "peeche karo", "piche karo", "backward ten", "backward 10", "backwards", "10 second peeche"]
    exit_kw = ["close", "exit", "band karo", "stop program", "shutdown"]

    # Helper function to check keywords
    def matches(keywords):
        return any(kw in cmd for kw in keywords)

    # Action Matching (Priority-based)
    if matches(exit_kw):
        clean_print(">> Action: CLOSING PROGRAM...", RED, True)
        return False
        
    elif matches(next_kw):
        pyautogui.hotkey("shift", "n")
        clean_print(">> Action: NEXT VIDEO ⏭️", GREEN, True)
        
    elif matches(prev_kw):
        pyautogui.hotkey("shift", "p")
        clean_print(">> Action: PREVIOUS VIDEO ⏮️", GREEN, True)
        
    elif matches(vol_up_kw):
        # Press Up multiple times for a noticeable change
        for _ in range(3):
            pyautogui.press("up")
        clean_print(">> Action: VOLUME UP 🔊", GREEN, True)
        
    elif matches(vol_down_kw):
        for _ in range(3):
            pyautogui.press("down")
        clean_print(">> Action: VOLUME DOWN 🔉", GREEN, True)
        
    elif matches(mute_kw):
        pyautogui.press("m")
        clean_print(">> Action: MUTE/UNMUTE 🔇", GREEN, True)
        
    elif matches(fullscreen_kw):
        pyautogui.press("f")
        clean_print(">> Action: FULL SCREEN 📺", GREEN, True)
        
    elif matches(forward_kw):
        pyautogui.press("l")
        clean_print(">> Action: +10 SECONDS ⏩", GREEN, True)
        
    elif matches(backward_kw):
        pyautogui.press("j")
        clean_print(">> Action: -10 SECONDS ⏪", GREEN, True)
        
    elif matches(play_pause_kw):
        pyautogui.press("k")
        clean_print(">> Action: PLAY/PAUSE (toggle) ⏯️", GREEN, True)
        
    else:
        clean_print(f"❓ Command not recognized: \"{command}\"", YELLOW)
        
    return True

def main():
    print_dashboard()
    
    recognizer = sr.Recognizer()
    mic = sr.Microphone()

    clean_print("Calibrating microphone for background noise...", YELLOW)
    with mic as source:
        recognizer.adjust_for_ambient_noise(source, duration=1.0)
    
    clean_print("\n🎙️ READY! Start speaking your commands...", GREEN, True)
    
    running = True
    network_errors = 0
    
    while running:
        try:
            with mic as source:
                # Dynamic adjustment
                recognizer.dynamic_energy_threshold = True
                recognizer.pause_threshold = 0.8
                
                audio = recognizer.listen(source, timeout=4, phrase_time_limit=3)

            # Use en-IN for Urdu/Hindi accent and mixed language recognition
            text = recognizer.recognize_google(audio, language="en-IN")
            network_errors = 0  # Reset counter
            running = do_action(text)

        except sr.WaitTimeoutError:
            # Just keep listening silently
            continue
        except sr.UnknownValueError:
            # Heard something but couldn't decode
            continue
        except (sr.RequestError, TimeoutError, OSError) as e:
            network_errors += 1
            clean_print(f"⚠️ [Network Issue #{network_errors}] Google connection failed. Retrying... ({e})", RED)
            time.sleep(2)
            continue
        except pyautogui.FailSafeException:
            clean_print("⚠️ FailSafe triggered but bypassed.", YELLOW)
            continue
        except KeyboardInterrupt:
            clean_print("\nStopped by user (Ctrl+C).", RED, True)
            break
        except Exception as e:
            clean_print(f"⚠️ Error: {e}", RED)
            time.sleep(1)
            continue

    clean_print("\nProgram closed successfully. Khuda Hafiz! 👋", CYAN, True)

if __name__ == "__main__":
    main()
