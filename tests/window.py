import nikocraft as nc
import pygame as pg

from game import GameScene
from menu import MenuScene


class Window(nc.Window):

    def __init__(self, app):

        super(Window, self).__init__(app, flags=pg.RESIZABLE, scene_mode=True, start_scene="game")

        self.register_scene("menu", MenuScene)
        self.register_scene("game", GameScene)

        self.debug_screen = nc.DebugScreen(self)

        self.add_event_hook(pg.KEYDOWN, lambda event, win, data: self.logger.debug(pg.key.name(event.key)))

    def render(self) -> None:

        self.render_scene()

        self.debug_screen.render()
