import os
import subprocess

from . import DevelopProjectState
from . import DevelopProject

class DevelopProjectManager:
    def __init__ (self, command):
        self.projects: list[DevelopProject] = []
        self.pinned_projects: list[DevelopProject] = []
        self.hidden_projects: list[DevelopProject] = []
        self.hidden_pinned_projects: list[DevelopProject] = []
        self.command = command
    
    def create_and_add_project (self, path):
        self.__create_and_add (path, DevelopProjectState.PROJECT, self.projects)
    
    def create_and_add_pinned_project (self, path):
        self.__create_and_add (path, DevelopProjectState.PINNED, self.pinned_projects)
    
    def create_and_add_hidden_project (self, path):
        self.__create_and_add (path, DevelopProjectState.HIDDEN_PROJECT, self.hidden_projects)
    
    def create_and_add_hiddne_pinned_project (self, path):
        self.__create_and_add (path, DevelopProjectState.HIDDEN_PINNED_PROJECT, self.hidden_pinned_projects)
    
    def __create_and_add (self, path: str, state: DevelopProjectState, project_list: list[DevelopProject]):
        index = len (project_list)

        project = DevelopProject (path, index, state)

        project_list.append (project)

        return project
    
    def find_pinnable_projects (self) -> list[DevelopProject]:
        pinnable = []

        for project in self.projects:
            matched = False

            for pinned in self.pinned_projects:
                if project.path == pinned.path:
                    matched = True
                    break

            if not matched:
                pinnable.append (project)

        return pinnable
    
    def pin_project (self, index: int) -> DevelopProject:
        project = self.find_pinnable_projects () [index]

        pinned_index = len (self.pinned_projects)

        pin = DevelopProject (project.path, pinned_index, DevelopProjectState.PINNED)

        self.pinned_projects.append (pin)

        return pin
    
    def unpin_project (self, index: int) -> DevelopProject:
        popped = self.pinned_projects.pop (index)

        for i in range (index, len (self.pinned_projects)):
            self.pinned_projects [i].index = i

        popped.index = -1

        return popped
    
    def hide_project (self, index: int) -> DevelopProject:
        return self.__update_project_state (index, self.projects, self.hidden_projects, self.__hide_project)
    
    def unhide_project (self, index: int) -> DevelopProject:
        return self.__update_project_state (index, self.hidden_projects, self.projects, self.__unhide_project)
    
    def hide_pin (self, index: int) -> DevelopProject:
        return self.__update_project_state (index, self.pinned_projects, self.hidden_pinned_projects, self.__hide_project)
    
    def unhide_pin (self, index: int) -> DevelopProject:
        return self.__update_project_state (index, self.pinned_projects, self.hidden_pinned_projects, self.__unhide_project)

    def __update_project_state (self, from_index: int, from_list: list[DevelopProject], to_list: list[DevelopProject], state_toggler, pop: bool = True) -> DevelopProject:
        popped = from_list.pop (from_index)

        new_index = len (to_list)

        for i in range (from_index, len (from_list)):
            from_list [i].index = i

        popped.index = new_index

        state_toggler (popped)

        to_list.append (popped)

        return popped
    
    def __pin_project (self, project):
        project.pin ()

    def __unpin_project (self, project):
        project.unpin ()
    
    def __hide_project (self, project):
        project.hide ()
    
    def __unhide_project (self, project):
        project.unhide ()

    def launch_project (self, index: int):
        if index < len (self.projects):
            self.__launch (self.projects [index])
    
    def launch_pinned_project (self, index: int):
        if index < len (self.pinned_projects):
            self.__launch (self.pinned_projects [index])

    def __launch (self, project: DevelopProject) -> None:
        if os.path.isdir (project.path):
            subprocess.Popen ([ self.command, project.path ])

    def serialize_pinned_projects (self):
        return self.__serialize (self.pinned_projects)
    
    def serialize_hidden_projects (self):
        return self.__serialize (self.hidden_projects)
    
    def serialize_hidden_pinned_projects (self):
        return self.__serialize (self.hidden_pinned_projects)
    
    def __serialize (self, projects: list[DevelopProject]):
        paths = []

        for project in projects:
            paths.append (project.path)

        return os.linesep.join (paths)
