from develop.file_io.writer import DevelopFileWriterError

class DevelopFileWriterResult:
    def __init__ (self, error: DevelopFileWriterError, exception: Exception | None) -> None:
        self.error = error
        self.exception = exception
    
    def is_success (self):
        return self.error == DevelopFileWriterError.SUCCESS
