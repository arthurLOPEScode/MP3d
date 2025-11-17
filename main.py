import cv2
import numpy as np
import pygame

from ChargementFichier import Chargement
from Content import Content
from FonctionClass import FonctionClass
from ImportImage import ChargeurVideo


def ConstructionRectangleImage(listVideo):
    listRectangle = []
    i = 0
    for video in listVideo:
        listRectangle.append(video.image.get_rect(topleft=(50, 100 + i)))
        i = i + 130
    return listRectangle


pygame.init()

listVideo = Chargement.chargementVideo("assets/video")
# --- Chargement des ressources (AVANT la boucle) ---
videos = listVideo[0].video
image = listVideo[0].image
listRectangleImage = ConstructionRectangleImage(listVideo)
listMatris = []
dimensions_ciblesVideo = (560, 340)

# --- Configuration de la fenêtre (AVANT la boucle) ---


ecran = pygame.display.set_mode((1920, 1080), pygame.RESIZABLE)
video_rect = pygame.Rect(500, 100, 560, 340)
pygame.display.set_caption("Mon Logiciel de Mapping")
image_rect = image.get_rect(topleft=(50, 100))
# --- Définition des zones (AVANT la boucle) ---
sidebar_rect = pygame.Rect(0, 0, 250, 720)
COULEUR_SIDEBAR = (85, 177, 224)  # Mettre la couleur dans une variable
couleur_bordure = (255, 255, 255)  # Couleur Rouge (RGB)
epaisseur_bordure = 3
# --- Variables du jeu (AVANT la boucle) ---
points_calibration = []

points_calibrationDepart = [[0, 0], [560, 0], [0, 340], [560, 340]]

point_selectionne = None
video_index_selectionne = None

videosStart = []
estSelectionne = None
videoSelectionne = False
running = True
while running:
    largeur, hauteur = ecran.get_size()
    # --- 1. Gestion des Événements ---
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

        elif event.type == pygame.MOUSEBUTTONDOWN:
            pointClick = False
            point_selectionne = None  # Réinitialiser d'abord

            for i in enumerate(points_calibration):
                for point in enumerate(i[1]):
                    if point:
                        if pygame.Rect(
                            point[1][0] - 10, point[1][1] - 10, 20, 20
                        ).collidepoint(event.pos):
                            point_selectionne = point[0]
                            video_index_selectionne = i[0]
                            pointClick = True
                            break
            if not pointClick:
                for index, rectangleImage in enumerate(listRectangleImage):
                    if rectangleImage.collidepoint(event.pos):
                        if estSelectionne == index:
                            videosStart.append(index)
                            points_calibration.append(
                                [[500, 100], [1060, 100], [500, 440], [1060, 440]]
                            )
                            estSelectionne = None
                        else:
                            estSelectionne = index
                            break

            if video_rect.collidepoint(event.pos):
                videoSelectionne = True
            else:
                videoSelectionne = False

        elif event.type == pygame.MOUSEBUTTONUP:
            point_selectionne = None

        elif event.type == pygame.MOUSEMOTION:
            if point_selectionne is not None and video_index_selectionne is not None:
                points_calibration[video_index_selectionne][point_selectionne] = list(
                    event.pos
                )

        for i in enumerate(points_calibration):
            if i[1]:
                tableauDepart = np.array(points_calibrationDepart, dtype=np.float32)
                tableauFin = np.array(points_calibration[i[0]], dtype=np.float32)
                if i[0] < len(listMatris):
                    # L'index i[0] existe, tu peux le modifier
                    listMatris[i[0]] = cv2.getPerspectiveTransform(
                        tableauDepart, tableauFin
                    )
                else:
                    listMatris.append(
                        cv2.getPerspectiveTransform(tableauDepart, tableauFin)
                    )

    # ==== AFFICHAGE=========================================================================

    ecran.fill((0, 0, 0))  # 1. On efface tout (fond noir)

    FonctionClass.lectureVideo(
        videosStart,
        listVideo,
        dimensions_ciblesVideo,
        largeur,
        hauteur,
        ecran,
        listMatris,
    )

    # 3. ON DESSINE L'INTERFACE (UI) PAR-DESSUS LA VIDEO

    pygame.draw.rect(ecran, COULEUR_SIDEBAR, pygame.Rect(0, 0, largeur * 0.15, hauteur))

    hauteur = 100
    for video in listVideo:
        ecran.blit(video.image, (50, hauteur))
        hauteur = hauteur + 130

    if videoSelectionne:
        pygame.draw.lines(ecran, (100, 100, 100), True, points_calibration[0], 2)
        for listpoint in points_calibration:
            for point in listpoint:
                pygame.draw.circle(ecran, (255, 0, 0), point, 10)

    if estSelectionne != None:
        pygame.draw.rect(
            ecran,
            couleur_bordure,
            listRectangleImage[estSelectionne],
            epaisseur_bordure,
        )

    # (Le bloc 'if (videoLancee):' qui était ici a été déplacé en haut)
    # =========================================================================================

    pygame.display.flip()

# Quitter proprement
pygame.quit()
