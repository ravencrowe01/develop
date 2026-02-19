class DevelopFileManagerContent:
    def __init__ (self, settings: str, directories: list[str], pinned: list[str]) -> None:
        self.settings = settings
        self.directories = directories
        self.pinned = pinned