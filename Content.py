from ImportImage import ChargeurVideo
import pygame
class Content:
    def __init__(self,lien):
        self.lien = lien
        self.video = ChargeurVideo.chargerVideo(lien)
        self.image = pygame.transform.scale(ChargeurVideo.chargerImageVideo(self.video), [188,94])
        print("creation de la video avec le lien : "+self.lien)