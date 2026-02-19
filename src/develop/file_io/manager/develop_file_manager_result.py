from develop.file_io.manager import DevelopFileManagerError

class DevelopFileManagerResult:
    def __init__ (self, error: DevelopFileManagerError, content: object | None, exception: Exception | None):
        self.error = error
        self.content = content
        self.exception = exception
    
    def is_success (self) -> bool:
        return self.error == DevelopFileManagerError.SUCCESS
