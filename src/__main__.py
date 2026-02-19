import os

from develop import DevelopManager

def start () -> None:
    path = os.path.expanduser ("~/.config/develop")
    version = "0.2"

    developManager = DevelopManager (path, version)
    
    developManager.run ()

if __name__ == "__main__":
    start()