import nikocraft as nc
import pygame as pg


class MenuScene(nc.Scene):

    def __init__(self, window, args):

        super(MenuScene, self).__init__(window, args)

        self.add_event_hook(pg.WINDOWRESIZED, lambda event, win, data: self.logger.debug("Hello World"))

    def render(self) -> None:

        self.screen.fill(nc.RGB.BROWN)

    def event(self, event: pg.event.Event) -> None:

        if event.type == pg.KEYDOWN:
            if event.key == pg.K_SPACE:
                self.window.change_scene("game", transition_duration=10)
