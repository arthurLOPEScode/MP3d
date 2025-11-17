import cv2
import numpy as np
import pygame

from Content import Content
from ImportImage import ChargeurVideo


class FonctionClass:
    @staticmethod
    def lectureVideo(
        videosStart, listVideo, dimensions_ciblesVideo, largeur, hauteur, ecran, M
    ):
        # --- MODIFICATION 1 ---
        # Définir une couleur-clé (un "chroma key") qui n'existe
        # probablement pas dans vos vidéos.
        # Le magenta est un choix standard.

        # En BGR (pour OpenCV)
        COULEUR_FOND_OPENCV = (255, 0, 255)
        # En RGB (pour Pygame)
        COULEUR_FOND_PYGAME = (255, 0, 255)

        for index in enumerate(videosStart):
            index_boucle = index[0]  # L'index de la boucle (0, 1, 2...)
            index_video = index[1]  # L'index de la vidéo (ex: 0, 2, 1...)

            ret, frame_cv = listVideo[index_video].video.read()

            if not ret:
                listVideo[index_video].video.set(cv2.CAP_PROP_POS_FRAMES, 0)
                ret, frame_cv = listVideo[index_video].video.read()

            if ret:
                frame_cv_resized = cv2.resize(
                    frame_cv, dimensions_ciblesVideo, interpolation=cv2.INTER_AREA
                )

                # --- MODIFICATION 2 ---
                # On dit à warpPerspective de remplir tout ce qui n'est pas
                # l'image avec notre couleur-clé (COULEUR_FOND_OPENCV)
                # au lieu du noir par défaut.
                frame_cv_warped = cv2.warpPerspective(
                    frame_cv_resized,
                    M[index_boucle],
                    (largeur, hauteur),
                    borderMode=cv2.BORDER_CONSTANT,  # Dire d'utiliser une couleur fixe
                    borderValue=COULEUR_FOND_OPENCV,  # Spécifier cette couleur
                )

                # La conversion BGR -> RGB se fait sur l'image déformée
                frame_rgb = cv2.cvtColor(frame_cv_warped, cv2.COLOR_BGR2RGB)

                image_pygame = pygame.image.frombuffer(
                    frame_rgb.tobytes(), frame_rgb.shape[1::-1], "RGB"
                )

                # --- MODIFICATION 3 ---
                # On dit à Pygame de rendre transparente la couleur-clé
                # (COULEUR_FOND_PYGAME) et NON PLUS le noir.
                image_pygame.set_colorkey(COULEUR_FOND_PYGAME)

                ecran.blit(image_pygame, (0, 0))
