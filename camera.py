import cv2
import numpy as np


def draw_heart(frame, center_x, center_y, size, color=(130, 80, 255), alpha=1.0):
    pattern = (
        "01100110",
        "11111111",
        "11111111",
        "01111110",
        "00111100",
        "00011000",
    )
    block_size = max(1, int(round(size / 4)))
    left = center_x - len(pattern[0]) * block_size // 2
    top = center_y - len(pattern) * block_size // 2
    heart = np.zeros(
        (len(pattern) * block_size, len(pattern[0]) * block_size, 3),
        dtype=np.uint8,
    )
    heart_mask = np.zeros(heart.shape[:2], dtype=bool)

    for row, pixels in enumerate(pattern):
        for column, pixel in enumerate(pixels):
            if pixel == "1":
                x = column * block_size
                y = row * block_size
                cv2.rectangle(
                    heart,
                    (x, y),
                    (x + block_size - 1, y + block_size - 1),
                    color,
                    thickness=cv2.FILLED,
                )
                heart_mask[
                    y:y + block_size,
                    x:x + block_size,
                ] = True

    frame_height, frame_width = frame.shape[:2]
    x1, y1 = max(0, left), max(0, top)
    x2 = min(frame_width, left + heart.shape[1])
    y2 = min(frame_height, top + heart.shape[0])
    if x1 >= x2 or y1 >= y2:
        return

    heart_crop = heart[y1 - top:y2 - top, x1 - left:x2 - left]
    mask_crop = heart_mask[y1 - top:y2 - top, x1 - left:x2 - left]
    frame_crop = frame[y1:y2, x1:x2]
    if alpha >= 1:
        frame_crop[mask_crop] = heart_crop[mask_crop]
    elif alpha > 0:
        frame_crop[mask_crop] = cv2.addWeighted(
            heart_crop[mask_crop],
            alpha,
            frame_crop[mask_crop],
            1 - alpha,
            0,
        )


def draw_heart_arc(frame, face_x, face_y, face_width, face_height, time):
    center_x = face_x + face_width // 2
    arc_y = face_y - int(face_height * 0.12)
    arc_width = int(face_width * 0.72)
    heart_count = 7

    for index in range(heart_count):
        position = index / (heart_count - 1)
        angle = np.pi * (0.15 + position * 0.70)
        x = int(center_x + np.cos(angle) * arc_width * 0.48)
        y = int(arc_y - np.sin(angle) * face_height * 0.16)
        y -= int(5 * np.sin(time * 2.2 - index * 0.7))

        pulse = 1 + 0.12 * np.sin(time * 3.0 - index * 0.5)
        size = int(max(8, face_width * 0.055) * pulse)
        if index in (1, 5):
            size = int(size * 0.82)
        elif index in (0, 6):
            size = int(size * 0.68)

        glow_size = size + 4
        draw_heart(frame, x, y, glow_size, (90, 35, 170))
        draw_heart(frame, x, y, size, (185, 90, 255))


def draw_floating_hearts(frame, face_x, face_y, face_width, face_height, time):
    center_x = face_x + face_width // 2
    lifetime = 2.4

    for index in range(6):
        progress = (time + index * 0.4) % lifetime / lifetime
        x = center_x + int(
            np.sin(time * 2 + index * 1.7) * face_width * 0.36
        )
        y = face_y - int(face_height * (0.08 + progress * 0.72))
        size = max(6, int(face_width * 0.035))
        fade_in = min(1.0, progress * 8)
        alpha = fade_in * (1 - progress)
        draw_heart(frame, x, y, size, (190, 75, 255), alpha)


def main():
    camera = cv2.VideoCapture(0)
    if not camera.isOpened():
        raise RuntimeError("Kamera tidak dapat dibuka. Periksa koneksi atau izin kamera.")

    face_cascade = cv2.CascadeClassifier(
        cv2.data.haarcascades + "haarcascade_frontalface_default.xml"
    )
    if face_cascade.empty():
        raise RuntimeError("Model deteksi wajah OpenCV tidak dapat dimuat.")

    try:
        cv2.namedWindow("Kamera", cv2.WINDOW_NORMAL)
        cv2.resizeWindow("Kamera", 960, 720)
        start_time = cv2.getTickCount() / cv2.getTickFrequency()
        while True:
            success, frame = camera.read()
            if not success:
                raise RuntimeError("Gagal membaca gambar dari kamera.")

            frame = cv2.flip(frame, 1)
            elapsed_time = cv2.getTickCount() / cv2.getTickFrequency() - start_time
            gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
            faces = face_cascade.detectMultiScale(
                gray,
                scaleFactor=1.1,
                minNeighbors=5,
                minSize=(80, 80),
            )

            for x, y, width, height in faces:
                draw_heart_arc(frame, x, y, width, height, elapsed_time)
                draw_floating_hearts(frame, x, y, width, height, elapsed_time)

            cv2.imshow("Kamera", frame)
            if cv2.waitKey(1) & 0xFF in (ord("q"), 27):
                break
    finally:
        camera.release()
        cv2.destroyAllWindows()


if __name__ == "__main__":
    main()
