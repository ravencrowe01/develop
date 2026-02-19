import os

from develop.file_io.manager import DevelopFileManagerError
from develop.file_io.manager import DevelopFileManagerResult
from develop.file_io.manager import DevelopFileManagerContent
from develop.file_io.reader import DevelopFileReaderError
from develop.file_io.reader import DevelopFileReaderResult
from develop.file_io.reader import DevelopFileReader
from develop.file_io.writer import DevelopFileWriterError
from develop.file_io.writer import DevelopFileWriterResult
from develop.file_io.writer import DevelopFileWriter

SETTINGS_FILE = "settings.json"
DIRECTORIES_FILE = "directories"
PINNED_FILE = "pinned"

class DevelopFileManager:
    def __init__ (self, config_dir) -> None:
        self.__config_dir = config_dir
        self.__settings_file_path = f"{self.__config_dir}/{SETTINGS_FILE}"
        self.__directories_file_path = f"{self.__config_dir}/{DIRECTORIES_FILE}"
        self.__pinned_file_path = f"{self.__config_dir}/{PINNED_FILE}"
        self.__writer: DevelopFileWriter = DevelopFileWriter (self.__settings_file_path, self.__directories_file_path, self.__pinned_file_path)
        self.__reader: DevelopFileReader = DevelopFileReader (self.__settings_file_path, self.__directories_file_path, self.__pinned_file_path)
    
    def setup_config_dir (self, force_setup = False) -> DevelopFileManagerResult:
        if not self.does_config_dir_require_setup () and not force_setup:
            return DevelopFileManagerResult (DevelopFileManagerError.NO_SETUP_NEEDED, None, None)

        dir_create_result = self.create_config_dir ()

        if not dir_create_result.is_success ():
            return dir_create_result
        
        settings_create_result = self.create_settings_file ()

        if not settings_create_result.is_success ():
            return settings_create_result
        
        directories_create_result = self.create_directories_file ()
        
        if not directories_create_result.is_success ():
            return directories_create_result
        
        pinned_create_result = self.create_pinned_file ()
        
        if not pinned_create_result.is_success ():
            return directories_create_result
        
        return DevelopFileManagerResult (DevelopFileManagerError.SUCCESS, None, None)
    
    def create_config_dir (self) -> DevelopFileManagerResult:
        try:
            os.makedirs (self.__config_dir)
        except PermissionError as pe:
            return DevelopFileManagerResult (DevelopFileManagerError.DIRECTORY_READ_ERROR | DevelopFileManagerError.PERMISSION_ERROR, None, pe)
        except Exception as e:
            return DevelopFileManagerResult (DevelopFileManagerError.UNKNOWN, None, e)
        
        return DevelopFileManagerResult (DevelopFileManagerError.SUCCESS, None, None)

    def create_settings_file (self) -> DevelopFileManagerResult:
        return self.write_settings ({
            "command": ""
        })
    
    def create_directories_file (self, directories) -> DevelopFileManagerResult:
        return self.write_directories ([])
    
    def create_pinned_file (self, pinned) -> DevelopFileManagerResult:
        return self.write_pinned ([])

    def does_config_dir_require_setup (self) -> bool:
        return not (self.does_config_dir_exist () \
                    and self.does_settings_file_exist () \
                    and self.does_directories_file_exist () \
                    and self.does_pinned_file_exist ())

    def does_config_dir_exist (self) -> bool:
        return os.path.isdir (self.__config_dir)

    def does_settings_file_exist (self) -> bool:
        return os.path.isfile (self.__settings_file_path)
    
    def does_directories_file_exist (self) -> bool:
        return os.path.isfile (self.__directories_file_path)

    def does_pinned_file_exist (self) -> bool:
        return os.path.isfile (self.__pinned_file_path)
    
    def read_all_files (self, reload = False):
        settings_read_result = self.read_settings (reload)

        if not settings_read_result.is_success ():
            return settings_read_result
        
        directories_read_result = self.read_directories (reload)
        
        if not directories_read_result.is_success ():
            return directories_read_result

        pinned_read_result = self.read_pinned (reload)

        if not pinned_read_result.is_success ():
            return pinned_read_result

        content = DevelopFileManagerContent (settings_read_result.content, directories_read_result.content, pinned_read_result.content)

        return DevelopFileManagerResult (DevelopFileManagerError.SUCCESS, content, None)
    
    def read_settings (self, reload = False) -> DevelopFileManagerResult:
        read_result = self.__read (self.__reader.read_settings_content, reload)

        return read_result
    
    def read_directories (self, reload = False) -> DevelopFileManagerResult:
        read_result = self.__read (self.__reader.read_directories_content, reload)
            
        return read_result
    
    def read_pinned (self, reload = False) -> DevelopFileManagerResult:
        read_result = self.__read (self.__reader.read_pinned_content, reload)

        return read_result
    
    def __read (self, reader, reload = False) -> DevelopFileManagerResult:
        read_result = reader (reload)

        if read_result.is_success ():
            return DevelopFileManagerResult (DevelopFileManagerError.SUCCESS, read_result.content, None)
        else:
            return DevelopFileManagerResult (DevelopFileManagerError.READER_ERROR, read_result, read_result.exception)
    
    def write_settings (self, settings) -> DevelopFileManagerResult:
        return self.__write (self.__writer.write_to_settings_file, settings)
    
    def write_directories (self, directories) -> DevelopFileManagerResult:
        return self.__write (self.__writer.write_to_directories_file, directories)
    
    def write_pinned (self, pinned: list[str]) -> DevelopFileManagerResult:
        return self.__write (self.__writer.write_to_pinned_file, pinned)

    def __write (self, writer, content) -> DevelopFileManagerResult:
        result = writer (content)

        if result.is_success ():
            return DevelopFileManagerResult (DevelopFileManagerError.SUCCESS, None, None)
        else:
            return DevelopFileManagerResult (DevelopFileManagerError.WRITER_ERROR, result, result.exception)