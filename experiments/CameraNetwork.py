import logging


from IntersectionCamera_withOOP import IntersectionCamera

logger=logging.getLogger(__name__)

class CameraNetwork:
    def __init__(self) -> None:
        self._cameras = {}
       
    
    
    def add_camera(self, camera: IntersectionCamera) -> None:
        if camera.camera_id not in self._cameras:
            self._cameras[camera.camera_id]=camera
            
            logger.info(f"Kamera {camera.camera_id} eklendi")
        else:
            logger.warning(f"{camera.camera_id} numaralı Kamera sistemde mevcut bundan dolayı eklenemedi")

    def get_camera(self, camera_id: int) -> IntersectionCamera | None:
        if camera_id in self._cameras:
            return self._cameras[camera_id]
        else:
            logger.warning("Böyle bir kamera yok")
            return None
    def list_cameras(self) -> list[int]:
       
        return list(self._cameras.keys())

    def remove_camera(self, camera_id: int) -> None:
        if camera_id in self._cameras:
            del self._cameras[camera_id]
            logger.info(f"{camera_id} silindi !!!")
        else:
            logger.warning("Mevcutta böyle kamara yok")
      

    def count(self) -> int:
        return len(self._cameras)
        # _cameras'taki eleman sayısını döndür   
if __name__ == "__main__":
    logging.basicConfig(level=logging.INFO)
    kamera_1 = IntersectionCamera(camera_id=1, location="Osmangazi")
    kamera_2 = IntersectionCamera(camera_id=2, location="Nilüfer")

    ag = CameraNetwork()
    ag.add_camera(kamera_1)
    ag.add_camera(kamera_2)

    ag.get_camera(1)       
    ag.list_cameras()      
    ag.count()             
    ag.remove_camera(1)    
    ag.get_camera(99)      
 





    

            



  