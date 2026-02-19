import json

from .develop_settings import DevelopSettings
from .develop_settings_constants import *

class DevelopSettingsManager:
    def __init__ (self, settings_json: str):
        self.settings: DevelopSettings = self.__parse_settings_json (settings_json)

    def __parse_settings_json (self, settings_json: str):
        json_dict = json.loads (settings_json)

        settings = DevelopSettings ()

        for key in SETTINGS_KEYS:
            if key in json_dict:
                value = json_dict [key]

                settings.set_setting (key, value)
        
        return settings

    def get_setting (self, setting_key: str) -> str:
        return self.settings.get_setting (setting_key)


