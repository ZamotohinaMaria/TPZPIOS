import socket
import cv2
import numpy as np

from skimage.metrics import peak_signal_noise_ratio, structural_similarity


def calculate_mse(image_a, image_b):
    err = np.sum((image_a.astype("float") - image_b.astype("float")) ** 2)
    err /= float(image_a.shape[0] * image_a.shape[1] * image_a.shape[2])
    return err


def calculate_metrics(original_path, processed_path):

    original = cv2.imread(original_path)
    processed = cv2.imread(processed_path)
    if original is None:
            raise ValueError(f"Не удалось загрузить оригинальное изображение: {original_path}")
    if processed is None:
        raise ValueError(f"Не удалось загрузить обработанное изображение: {processed_path}")

    if original.shape != processed.shape:
        processed = cv2.resize(processed, (original.shape[1], original.shape[0]))
        print("Размеры изображений не совпадают.")

    # считаем среднеквадратичную ошибку MSE
    mse_value = calculate_mse(original, processed)

    # считаем отношение сигнал/шум PSNR
    psnr_value = peak_signal_noise_ratio(original, processed, data_range=255)

    # Считаем индекс структурного сходства SSIM
    ssim_value = structural_similarity(original, processed, channel_axis=2, data_range=255, win_size=3)

    return mse_value, psnr_value, ssim_value

def print_metrics(original_path, noisy_path, restored_path):
    # Метрики для зашумленного изображения
    metrics_noisy = calculate_metrics(original_path, noisy_path)
    print("\nМетрики зашумленного изображения:\n")
    print(f"MSE: {metrics_noisy[0]}")
    print(f"PSNR: {metrics_noisy[1]} dB")
    print(f"SSIM: {metrics_noisy[2]}")

    # Metrics for restored image
    metrics_restored = calculate_metrics(original_path, restored_path)
    print("\nМетрики восстановленного изображения:\n")
    print(f"MSE: {metrics_restored[0]}")
    print(f"PSNR: {metrics_restored[1]} dB")
    print(f"SSIM: {metrics_restored[2]}")

    
    return metrics_noisy, metrics_restored


image_path = 'img/cat2.jpg'
noisy_image_path = 'img/cat2_noise.jpg'
restored_image_path = 'img/cat2_restored.jpg'


def server():
    host = '127.0.0.1'
    port = 8008
    
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as soc:
        soc.bind((host, port))
        soc.listen(1)
        print(f"Сервер заупщен по адресу {host}:{port}")
        print(f"Ожидиние подключения...")
        

        try:
            conn, addr = soc.accept()
        except socket.error as e:
            print(f"Ошибка подключения: {e}")
            return

        with conn:
            print(f"Пользователь {addr} подключился к серверу")

            data = b''
            try:
                while True:
                    packet = conn.recv(4096)
                    if not packet:
                        break
                    data += packet

            except socket.error as e:
                print(f"Ошибка при принятии данных: {e}")

            print("Изображение получено!")
            
            with open(restored_image_path, "wb") as f:
                f.write(data)

            get_image = cv2.imdecode(np.frombuffer(data, np.uint8), cv2.IMREAD_COLOR)
            restored_image = cv2.medianBlur(get_image, ksize=3)
            cv2.imwrite(restored_image_path, restored_image)
            
            print_metrics(image_path, noisy_image_path, restored_image_path)
            

if __name__ == "__main__":
    server()