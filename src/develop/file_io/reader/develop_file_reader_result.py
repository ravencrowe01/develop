from develop.file_io.reader import DevelopFileReaderError

class DevelopFileReaderResult:
    def __init__ (self, error: DevelopFileReaderError, content: object | None, exception: Exception | None):
        self.error = error
        self.content = content
        self.exception = exception
    
    def is_success (self):
        return self.error == DevelopFileReaderError.SUCCESS
