import cv2
import pygame

class ChargeurVideo:
   
    def chargerVideo(chemin_fichier):
        # Ouvre le fichier vidéo
        cap = cv2.VideoCapture(chemin_fichier)
        
        # Vérifie si l'ouverture a réussi
        if not cap.isOpened():
            print(f"Erreur : Impossible d'ouvrir le fichier vidéo : '{chemin_fichier}'")
            return None
            
        # Récupère quelques infos (optionnel)
        width = int(cap.get(cv2.CAP_PROP_FRAME_WIDTH))
        height = int(cap.get(cv2.CAP_PROP_FRAME_HEIGHT))
        fps = cap.get(cv2.CAP_PROP_FPS)
        print(f"Succès : Vidéo '{chemin_fichier}' ouverte (Taille: {width}x{height}, FPS: {fps:.2f}).")
        
        return cap
    
    def chargerImageVideo(video):
        ret, first_frame = video.read()
        image_rgb = cv2.cvtColor(first_frame, cv2.COLOR_BGR2RGB)
        taille = image_rgb.shape[1::-1] 
        image_pygame = pygame.image.frombuffer(image_rgb.tobytes(), taille, "RGB")
        return image_pygame

    