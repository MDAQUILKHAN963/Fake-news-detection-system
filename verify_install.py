import sys
import os

print(f"Python executable: {sys.executable}")
print(f"User site packages might be at: {os.path.expanduser('~')}\\AppData\\Roaming\\Python\\Python313\\site-packages")

try:
    import duckduckgo_search
    print(f"Successfully imported duckduckgo_search from {duckduckgo_search.__file__}")
except ImportError as e:
    print(f"Error importing duckduckgo_search: {e}")
    print("sys.path is:")
    for p in sys.path:
        print(p)
