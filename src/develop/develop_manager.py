import os
import subprocess

from develop.file_io.manager import DevelopFileManager
from develop.file_io.manager import DevelopFileManagerContent
from develop.file_io.manager import DevelopFileManagerResult
from develop.project import DevelopProjectManager
from develop.cli import DevelopCLIManager
from develop.settings import DevelopSettingsManager
from develop.settings.develop_settings_constants import *

class DevelopManager:
    COMMAND_SETTING_KEY = "command"

    MAIN_MENU_PROMPT = "Type a number, p to pin a project, u to unpin a project, or q to quit: "

    ALLOWED_COMMANDS = [ "p", "u"]

    def __init__ (self, config_dir: str, version: str):
        self.__version = version

        self.__config_dir = config_dir
        self.__directories_file_path = f"{self.__config_dir}/directories"
        
        self.__file_manager = DevelopFileManager (config_dir)
        self.__cli_manager = DevelopCLIManager (self.__version)
        self.__settings_manager = None
        self.__project_manager = None

    def run (self) -> None:
        if self.__file_manager.does_config_dir_require_setup ():
            self.__file_manager.setup_config_dir ()

            self.__cli_manager.print_initial_setup_message (self.__directories_file_path)

            return

        self.__load_config ()

        command = self.__get_command ()

        while command != "q":
            if command == "p":
                self.__pin_project ()
            
            if command == "u":
                self.__unpin_project ()
            
            if self.__is_command_pinned_project (command):
                command_digit = int (command[1:])

                self.__launch_pinned_project (command_digit)
            
            if self.__is_command_project (command):
                command_digit = int (command)

                self.__launch_project (command_digit)

            command = self.__get_command ()
    
        self.__cli_manager.clear ()

    def __load_config (self) -> None:
        read_result = self.__file_manager.read_all_files ()

        if not read_result.is_success ():
            return read_result
        
        content = read_result.content

        self.__settings_manager = DevelopSettingsManager (content.settings)

        self.__project_manager = DevelopProjectManager (self.__settings_manager.get_setting (DEVELOP_COMMAND_KEY))

        self.__parse_projects (content.directories)

        self.__parse_pinned_projects (content.pinned)
        
        return read_result
    
    def __parse_projects (self, directories: list[str]):
        paths = self.__search_directories (directories)

        for path in paths:
            self.__project_manager.create_and_add_project (path)
    
    def __search_directories (self, directories):
        project_paths = []

        for directory in directories:
             self.__search_directory (directory, project_paths)
        
        return project_paths
    
    def __search_directory (self, dir: str, project_paths: list[str]):
        dir_contents = os.listdir (dir)

        for content in dir_contents:
            proj_dir = f"{dir}{content}".strip ()

            if os.path.isdir (proj_dir) and content [0] != ".":
                project_paths.append (proj_dir)
        
        return project_paths
    
    def __parse_pinned_projects (self, paths: list[str]):
        for path in paths:
            self.__project_manager.create_and_add_pinned_project (path)
    
    def __parse_hidden_projects (self, paths: list[str]):
        for path in paths: 
            self.__project_manager.__create_and_add_hidden_project (path)
    
    def __parse_hidden_pinned_projects (self, paths: list[str]):
        for path in paths:
            self.__project_manager.__create_and_add_hidden_pinned_project (path)
    
    def __get_command (self) -> str:
        self.__cli_manager.print_main_menu (self.__project_manager.pinned_projects, self.__project_manager.projects)

        return self.__cli_manager.get_main_menu_input ()

    def __is_command_pinned_project (self, command: str) -> None:
        if command[0] != "p":
            return False
        
        if not command[1:].isdigit():
            return False
        
        return True
    
    def __is_command_project (self, command: str) -> None:
        if not command.isdigit ():
            return False
        
        return True
    
    def __pin_project (self) -> None:
        pinables = self.__project_manager.find_pinnable_projects ()

        choice = self.__get_project_to_pin (pinables)

        while choice != "q":
            if not choice.isdigit ():
                choice = self.__get_project_to_pin (pinables)
                continue

            index = int (choice) - 1

            if index > len (pinables):
                choice = self.__get_project_to_pin (pinables)
                continue

            self.__project_manager.pin_project (index)
            
            choice = "q"

        serialized_pins = self.__project_manager.serialize_pinned_projects ()

        self.__file_manager.write_pinned (serialized_pins)

    def __get_project_to_pin (self, pinables: list) -> int:
        self.__cli_manager.print_pin_menu (pinables)

        return self.__cli_manager.get_pin_menu_input ()
    
    def __unpin_project (self) -> None:
        choice = self.__get_project_to_unpin ()

        while choice != "q":
            if not choice.isdigit ():
                choice = self.__get_project_to_unpin ()
                continue

            index = int (choice) - 1

            if index > len (self.__project_manager.pinned_projects):
                choice = self.__get_project_to_unpin ()
                continue

            self.__project_manager.unpin_project (index)

            break

        return self.__update_pinned_projects ()

    def __update_pinned_projects (self) -> DevelopFileManagerResult:
        return self.__file_manager.write_pinned (self.__project_manager.serialize_pinned_projects ())
    
    def __get_project_to_unpin (self) -> int:
        self.__cli_manager.print_unpin_menu (self.__project_manager.pinned_projects)

        return self.__cli_manager.get_unpin_menu_input ()
    
    def __launch_pinned_project (self, project: int) -> None:
        self.__launch (project, self.__project_manager.launch_pinned_project)

    def __launch_project (self, project: int):
        self.__launch (project, self.__project_manager.launch_project)

    def __launch (self, project_index_str: int, launcher):
        project_index = int (project_index_str) - 1
        
        launcher (project_index)
