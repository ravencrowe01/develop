import os

from develop.project.develop_project import DevelopProject

from .develop_cli_message_templates import *

class DevelopCLIManager:
    def __init__ (self, version):
        self.__version = version
    
    def print_initial_setup_message (self, directories_file_path: str) -> None:
        message = self.__format_message (INITIAL_SETUP, path=directories_file_path)
        
        print (message)
    
    def print_main_menu (self, pins: list[DevelopProject], projects: list[DevelopProject], with_count: bool = True):
        self.clear ()

        print (f"develop v{self.__version}{os.linesep}")

        self.__print_pinned_projects_menu (pins, with_count)

        self.__print_projects_menu (projects, with_count)

    def get_main_menu_input (self) -> str:
        return input (MAIN_MENU_PROMPT)
    
    def print_pin_menu (self, projects: list[DevelopProject]):
        self.clear ()

        self.__print_projects_header ()

        self.__print_projects (projects)
    
    def get_pin_menu_input (self):
        return input (PIN_MENU_PROMP)
    
    def print_unpin_menu (self, pins: list[DevelopProject]):
        self.clear ()
        
        self.__print_unpin_project_header ()
        
        self.__print_projects (pins)
    
    def get_unpin_menu_input (self):
        return input (UNPIN_MENU_PROMPT)
    
    def __print_pinned_projects_menu (self, pins: list[DevelopProject], with_count: bool = True):
        count = len (pins) if with_count else -1

        self.__print_pinned_projects_header (count)

        self.__print_pinned_projects (pins)
    
    def __print_projects_menu (self, projects: list[DevelopProject], with_count: bool = True):
        count = len (projects) if with_count else -1

        self.__print_projects_header (count)

        self.__print_projects (projects)
    
    def __print_pinned_projects_header (self, count: int = -1):
        self.__print_selection_header (PINNED_PROJECTS_HEADER, count)
    
    def __print_projects_header (self, count: int = -1):
        self.__print_selection_header (PROJECTS_HEADER, count)
    
    def __print_pin_project_header (self):
        print ("Project Pinning")

        self.__print_projects_header ()
    
    def __print_unpin_project_header (self):
        print ("Project Unpinning")

        self.__print_pinned_projects_header ()
    
    def __print_pinned_projects (self, projects: list[DevelopProject]):
        self.__print_selection_lines (PINNED_PROJECT_LINE, list (projects))
    
    def __print_projects (self, projects: list[DevelopProject]):
        self.__print_selection_lines (PROJECT_LINE, list (projects))

    def __print_selection_header (self, header_template: str, count: int = -1):
        count = f" ({count})" if count > 1 else ""

        message = self.__format_message (header_template, count=count)

        print (message)

    def __print_selection_lines (self, project_template: str, selections: list[DevelopProject]) -> None:
        pinned_lines = ""

        for i in range (0, len (selections)):
            selection = selections [i]

            selection_name = selection.path.split ("/")[-1]

            pinned_lines += self.__format_message (project_template, index=i + 1, project=selection_name)
        
        print (pinned_lines)
    
    def __format_message (self, message: str, **kwargs):
        return message.format (newline=os.linesep, tab="    ", **kwargs)
    
    def clear (self) -> None:
        os.system ("clear")
