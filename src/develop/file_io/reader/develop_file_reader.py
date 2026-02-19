import os

from develop.file_io.reader import DevelopFileReaderError
from develop.file_io.reader import DevelopFileReaderResult

class DevelopFileReader:
    def __init__ (self, settings_path: str, directories_path: str, pinned_path: str) -> None:
        self.__settings_path = settings_path
        self.__directories_path = directories_path
        self.__pinned_path = pinned_path
        self.__settings_content = ""
        self.__directories_content = []
        self.__pinned_content = []
    
    def read_settings_content (self, reload = False) -> DevelopFileReaderResult:
        if len (self.__settings_content) == 0 or reload:
            result = self.__read_file_as_string (self.__settings_path)

            if DevelopFileReaderError.SUCCESS in result.error:
                self.__settings_content = result.content
            else:
                result.error |= DevelopFileReaderError.SETTINGS_FILE_ERROR
                return result
        
        return DevelopFileReaderResult (DevelopFileReaderError.SUCCESS, self.__settings_content, None)
    
    def read_directories_content (self, reload = False) -> DevelopFileReaderResult:
        if len (self.__directories_content) == 0 or reload:
            result = self.__read_and_parse_file_as_list (self.__directories_path)

            if result.error == DevelopFileReaderError.SUCCESS:
                self.__directories_content = result.content
            else:
                result.error |= DevelopFileReaderError.DIRECTORIES_FILE_ERROR
                return result
        
        return DevelopFileReaderResult (DevelopFileReaderError.SUCCESS, self.__directories_content, None)
    
    def read_pinned_content (self, reload = False) -> DevelopFileReaderResult:
        if len (self.__pinned_content) == 0 or reload:
            result = self.__read_and_parse_file_as_list (self.__pinned_path)

            if result.error == DevelopFileReaderError.SUCCESS:
                self.__pinned_content = result.content
            else:
                result.error |= DevelopFileReaderError.PINNED_FILE_ERROR
                return result
        
        return DevelopFileReaderResult (DevelopFileReaderError.SUCCESS, self.__pinned_content, None)

    def __read_and_parse_file_as_list (self, path: str) -> DevelopFileReaderResult:
        read_result = self.__read_file_as_string (path)

        if read_result.error != DevelopFileReaderError.SUCCESS:
            return read_result
        
        parse_result = self.__parse_file_contents_as_list (read_result.content)

        if parse_result.is_success ():
            return parse_result

        contents_list = parse_result.content

        return DevelopFileReaderResult (DevelopFileReaderError.SUCCESS, contents_list, None)
    
    def __parse_file_contents_as_list (self, contents: str) -> DevelopFileReaderResult:
        if len (contents) == 0:
            return DevelopFileReaderResult (DevelopFileReaderError.EMPTY_CONTENT_ERROR, None, None)
        
        split = contents.split (os.linesep)

        entries = []

        for line in split:
            if len (line) > 0:
                entries.append (f"{line.strip ()}")

        if len (entries) == 0:
            return DevelopFileReaderResult (DevelopFileReaderError.CONTENT_PARSE_ERROR, None, None)

        return DevelopFileReaderResult (DevelopFileReaderError.SUCCESS, entries, None)
    
    def __read_file_as_string (self, path: str) -> DevelopFileReaderResult:
        if not os.path.isfile (path):
            return DevelopFileReaderResult (DevelopFileReaderError.FILE_NOT_FOUND_ERROR, None, None)
        
        contents = ""

        try:
            with open (path, "r") as file:
                contents = f"{file.read ()}"
        except PermissionError as pe:
            return DevelopFileReaderResult (DevelopFileReaderError.PERMISSION_ERROR, None, pe)
        except Exception as e:
            return DevelopFileReaderResult (DevelopFileReaderError.UNKNOWN, None, e)

        if len (contents) == 0:
            return DevelopFileReaderResult (DevelopFileReaderError.EMPTY_FILE_ERROR, None, None)

        return DevelopFileReaderResult (DevelopFileReaderError.SUCCESS, contents, None)
