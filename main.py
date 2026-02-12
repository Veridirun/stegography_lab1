from stego_bmp import *
import sys

def main():
    # --- Настройки ---
    p="5"
    input_path = p + ".bmp"          # исходное изображение
    output_embedded = "stego2.bmp"         # после внедрения
    output_plane = "plane_"+p+"_"         # битовая плоскость
    message_file = "message.txt"          # ≥30 КБ текста
    k = 1                                 # номер битовой плоскости

    #  Загрузка изображения
    img = read_image(input_path)

    # Извлечение битовой плоскости
    # for k1 in range(1,9):
    #     plane = extract_bitplane(img, k1)
    #     save_image(plane, output_plane + f"{k1}.bmp")
    #     print(f"Битовая плоскость k={k1} сохранена в {output_plane}")

    # 3. Чтение и внедрение сообщения
    with open(message_file, "r", encoding="utf-8") as f:
        text = f.read()
        text = text[:32768]
    if len(text.encode('utf-8')) < 30_000:
        print("Сообщение меньше 30 КБ!")
    bits = text_to_bits(text)
    stego_img, written = embed_message(img, k, bits)
    save_image(stego_img, output_embedded)
    print(f"Внедрено {written} бит в плоскость k={k}")

    # 4. Извлечение и проверка
    extracted_bits = extract_message(stego_img, k, len(bits))
    recovered_text = bits_to_text(extracted_bits)
    print("Восстановление успешно!" if recovered_text == text else "Ошибка восстановления!")

if __name__ == "__main__":
    
    main()