import sys
# TODO: adjust absolute path for ...
sys.path.append("...\\Python-Nikocraft\\src")
import nikocraft as nc
from window import Window
from settings import Settings


class Main(nc.App):

    def __init__(self, args):

        super(Main, self).__init__(args, name="Test App")

        self.settings = Settings("./test.txt", self.logger)

        self.window = Window(self)

    def run(self) -> None:

        self.settings.load()

        self.window.open()

        self.settings.save()


if __name__ == '__main__':

    main = Main(sys.argv)
    main.start()
