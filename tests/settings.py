import nikocraft as nc


class Settings(nc.Config):

    def __init__(self, path, logger):

        super(Settings, self).__init__(path, logger)

        self.name = "Hallo"
