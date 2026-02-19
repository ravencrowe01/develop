import os
import json

from develop.file_io.writer import DevelopFileWriterError
from develop.file_io.writer import DevelopFileWriterResult
from develop.settings import DevelopSettings

class DevelopFileWriter:
    def __init__ (self, settings_path: str, directories_path: str, pinned_path: str) -> None:
        self.__settings_path = settings_path
        self.__directories_path = directories_path
        self.__pinned_path = pinned_path
    
    def write_to_settings_file (self, settings: DevelopSettings) -> DevelopFileWriterResult:
        json_str = json.dumps (settings)

        return self.__write_to_file (self.__settings_path, json_str)
        # list = []

        # for key in dict.keys:
        #     value = dict [key]

        #     list.append (f"{key}={value}")

        # return self.__write_list_to_file (self.__settings_path, list)
    
    def write_to_directories_file (self, content: list) -> DevelopFileWriterResult:
        return self.__write_list_to_file (self.__directories_path, content)
    
    def write_to_pinned_file (self, content: str) -> DevelopFileWriterResult:
        return self.__write_to_file (self.__pinned_path, content)
    
    def __write_list_to_file (self, path: str, content: list) -> DevelopFileWriterResult:
        return self.__write_to_file (path, os.linesep.join (content))
    
    def __write_to_file (self, path: str, content: str) -> DevelopFileWriterResult:
        try:
            with open (path, "w+") as file:
                file.write (content)
        except PermissionError as pe:
            return DevelopFileWriterResult (DevelopFileWriterError.PERMISSION_ERROR, pe)
        except Exception as e:
            return DevelopFileWriterResult (DevelopFileWriterError.UNKNOWN, e)
        
        return DevelopFileWriterResult (DevelopFileWriterError.SUCCESS, None)
