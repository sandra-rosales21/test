import os
import pyrealsense2 as rs
import numpy as np
import cv2 
import datetime

os.environ["QT_QPA_PLATFORM"] = "wayland"

clase = "pieza_A"

pipeline = rs.pipeline()
config = rs.config()

config.enable_stream(
    rs.stream.color,
    640,
    480,
    rs.format.bgr8,
    30
)

context = rs.context()

if len(context.devices) == 0:
    raise RuntimeError("No se detectó dispositivo. Conecta la cámara")

pipeline.start(config)

try:
    while True:

        frames = pipeline.wait_for_frames()
        color_frame = frames.get_color_frame()

        if not color_frame:
            continue

        image = np.asanyarray(color_frame.get_data())

        cv2.putText(
            image,
            f"Clase: {clase}",
            (10, 30),
            cv2.FONT_HERSHEY_SIMPLEX,
            1,
            (0, 255, 0),
            2
        )

        cv2.imshow("Piezas", image)

        key = cv2.waitKey(1) & 0xFF

        if key == ord('q'):
            break

        elif key == ord('f'):

            timestamp = datetime.datetime.now().strftime('%Y%m%d_%H%M%S')

            output_dir = f'/home/iimas/Documents/R1/piezas/{clase}'
            os.makedirs(output_dir, exist_ok=True)

            filename = f'{output_dir}/foto_{timestamp}.png'

            cv2.imwrite(filename, image)

            print(f"Foto guardada: {filename}")

finally:
    pipeline.stop()
    cv2.destroyAllWindows()
