import os
import subprocess

from enum import Flag

class DevelopProjectState (Flag):
    NONE = 0
    PROJECT = 1
    PINNED = 2
    HIDDEN_PROJECT = 4
    HIDDEN_PINNED_PROJECT = 8

class DevelopProject:
    def __init__ (self, path: str, index: int, state: DevelopProjectState = DevelopProjectState.NONE) -> None:
        self.path = self.__normpath (path)
        self.index = index
        self.state = state
    
    def __normpath (self, path: str) -> str:
        if not os.path.isdir (path):
            raise ValueError (f"{path} is not a directory.")

        return os.path.normpath (path).strip ()

    def pin (self):
        if DevelopProjectState.HIDDEN_PROJECT in self.state:
            self.state = DevelopProjectState.HIDDEN_PINNED_PROJECT
        else:
            self.state = DevelopProjectState.PINNED
    
    def unpin (self):
        if DevelopProjectState.HIDDEN_PROJECT in self.state:
            self.state = DevelopProjectState.HIDDEN_PROJECT
        else:
            self.state = DevelopProjectState.PROJECT
    
    def hide (self):
        if DevelopProjectState.PINNED in self.state:
            self.state = DevelopProjectState.HIDDEN_PINNED_PROJECT
        else:
            self.state = DevelopProjectState.HIDDEN_PROJECT

    def unhide (self):
        if DevelopProjectState.PINNED in self.state:
            self.state = DevelopProjectState.PINNED
        else:
            self.state = DevelopProjectState.PROJECT
    
    def launch (self, command: str) -> subprocess.Popen:
        return subprocess.Popen ([ command, self.path ])

