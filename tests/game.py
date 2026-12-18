import nikocraft as nc
import pygame as pg


class GameScene(nc.Scene):

    def __init__(self, window, args):

        super(GameScene, self).__init__(window, args)

        self.add_event_hook(pg.WINDOWRESIZED, lambda event, win, data: self.logger.debug("42"))

    def render(self) -> None:

        self.screen.fill(nc.RGB.BLUE)

    def event(self, event: pg.event.Event) -> None:

        if event.type == pg.KEYDOWN:
            if event.key == pg.K_SPACE:
                self.window.change_scene("menu", transition_duration=0)
