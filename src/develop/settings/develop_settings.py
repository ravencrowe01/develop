from .develop_settings_constants import *

class DevelopSettings:
    def __init__ (self) -> None:
        self.__settings_dict: dict[str, str] = self.__build_settings_dict ()

    def __build_settings_dict (self):
        dict = {}

        for key in SETTINGS_KEYS:
            dict [key] = ""
        
        return dict
    
    def get_setting (self, key: str) -> str:
        if key in self.__settings_dict:
            return self.__settings_dict [key]
        
        return ""
    
    def set_setting (self, key: str, value: str):
        self.__settings_dict [key] = value