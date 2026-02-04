import sys
import os

# Add current directory to path
sys.path.append(os.getcwd())

try:
    from backend.app.main import app
    print("Import Success")
except Exception as e:
    print(f"Import Failed: {e}")
    import traceback
    traceback.print_exc()
