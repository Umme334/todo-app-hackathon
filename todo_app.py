import sys
import os
# Add the current directory to the path so we can import the modules
sys.path.insert(0, os.path.dirname(__file__))

from src.main import main

if __name__ == "__main__":
    main()