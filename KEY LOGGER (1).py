from pynput import keyboard
from datetime import datetime

log_file = "key_log.txt"

def on_press(key):
    try:
        with open(log_file, "a") as f:
            f.write(f"{key.char}")
    except AttributeError:
        with open(log_file, "a") as f:
            f.write(f" [{key}] ")

def on_release(key):
    # Stop listener when ESC is pressed
    if key == keyboard.Key.esc:
        with open(log_file, "a") as f:
            f.write("\n\nLogging stopped.\n")
        return False


# ===== Main Program =====
print("=== Educational Key Logger ===")
print("This program logs keystrokes locally with user consent.")
print("Press ESC to stop logging.\n")

with open(log_file, "a") as f:
    f.write(f"\n--- Logging started at {datetime.now()} ---\n")

with keyboard.Listener(on_press=on_press, on_release=on_release) as listener:
    listener.join()
