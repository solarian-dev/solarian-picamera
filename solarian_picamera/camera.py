from solarian.core.camera import Camera
from solarian.core.data import ImageData
from solarian_picamera.bus import PiCameraBus


class PiCamera(Camera):
    """Raspberry Pi CSI camera (IMX477 HQ, etc.) via picamera2.

    ``port`` on the camera config is the libcamera CSI index (``0`` / ``1``),
    not a ``/dev/video*`` path. Requires the system ``python3-picamera2``
    package and a venv with ``--system-site-packages``.
    """

    bus_class = PiCameraBus

    rgb_image = ImageData()
