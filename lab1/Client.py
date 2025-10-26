import socket
import cv2
import numpy as np

image_path = 'img/cat2.jpg'  # Path to your image
host = '127.0.0.1'
port = 8008

def add_impuls_noise(image, amount=0.02):
    noisy_image = np.copy(image)
    h, w, c = image.shape
    num_pixels = int(amount * h * w)

    # Генерируем случайные координаты для соли (белые пиксели)
    coords_salt = [np.random.randint(0, i - 1, num_pixels) for i in (h, w)]
    # Генерируем случайные координаты для перца (черные пиксели)
    coords_pepper = [np.random.randint(0, i - 1, num_pixels) for i in (h, w)]

    # Добавляем белые пиксели (соль)
    noisy_image[coords_salt[0], coords_salt[1], :] = 255
    # Добавляем черные пиксели (перец)
    noisy_image[coords_pepper[0], coords_pepper[1], :] = 0

    # Сохраняем результат
    cv2.imwrite("img/cat2_noise.jpg", noisy_image)
    
    return noisy_image


def client():
    image = cv2.imread(image_path)
    if image is None:
        raise ValueError(f"Не удалось загрузить изображение: {image_path}")
    noisy_image = add_impuls_noise(image)

    # Encode image to binary format
    _, encoded_image = cv2.imencode('.jpg', noisy_image)
    image_bytes = encoded_image.tobytes()
    try:
        with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as soc:
            soc.connect((host, port))
            print(f"Соединение с сервером {host}:{port} установлено.")

            # Send image data
            soc.sendall(image_bytes)            
            
    except socket.error as e:
        print(f"При подключнии возникла ошибка: {e}")

if __name__ == "__main__":
    client()