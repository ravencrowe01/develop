from enum import Flag

class DevelopFileWriterError (Flag):
    SUCCESS = 0
    PERMISSION_ERROR = 1
    UNKNOWN = 1 << 31
