from pathlib import Path
from Content import Content
class Chargement:
    def chargementVideo(pathDossier) :
        p = Path(pathDossier)
        listVideo = []
        for element in p.rglob('*'):
            if (element.is_file()):
                listVideo.append(Content(str(element.resolve())))
        return listVideo
