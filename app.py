from flask import Flask, render_template, request
import time

app = Flask(__name__)

# Полная база данных iPhone: Базовые, Plus, Pro, Max и 17-я серия
phones_db = {
    # Ранние модели
    "iphone_2g": {"name": "iPhone 2G", "specs": {"Процессор": "Samsung ARM 11", "ОЗУ": "128MB", "Экран": "3.5\" LCD", "АКБ": "1400 mAh", "Камера": "2MP"}},
    "iphone_3g": {"name": "iPhone 3G", "specs": {"Процессор": "Samsung ARM 11", "ОЗУ": "128MB", "Экран": "3.5\" LCD", "АКБ": "1150 mAh", "Связь": "3G, GPS"}},
    "iphone_3gs": {"name": "iPhone 3GS", "specs": {"Процессор": "Samsung Cortex-A8", "ОЗУ": "256MB", "Экран": "3.5\"", "АКБ": "1219 mAh", "Камера": "3MP (Видео)"}},
    "iphone_4": {"name": "iPhone 4", "specs": {"Процессор": "Apple A4", "ОЗУ": "512MB", "Экран": "3.5\" Retina", "АКБ": "1420 mAh", "Корпус": "Стекло/Сталь"}},
    "iphone_4s": {"name": "iPhone 4s", "specs": {"Процессор": "Apple A5", "ОЗУ": "512MB", "Экран": "3.5\"", "АКБ": "1432 mAh", "Фишка": "Siri"}},
    "iphone_5": {"name": "iPhone 5", "specs": {"Процессор": "Apple A6", "ОЗУ": "1GB", "Экран": "4.0\"", "АКБ": "1440 mAh", "Разъем": "Lightning"}},
    "iphone_5c": {"name": "iPhone 5c", "specs": {"Процессор": "Apple A6", "ОЗУ": "1GB", "Экран": "4.0\"", "АКБ": "1510 mAh", "Корпус": "Пластик"}},
    "iphone_5s": {"name": "iPhone 5s", "specs": {"Процессор": "Apple A7 (64-bit)", "ОЗУ": "1GB", "Экран": "4.0\"", "АКБ": "1560 mAh", "Датчик": "Touch ID"}},
    
    # Эпоха 6 - 8
    "iphone_6": {"name": "iPhone 6", "specs": {"Процессор": "Apple A8", "ОЗУ": "1GB", "Экран": "4.7\"", "АКБ": "1810 mAh", "NFC": "Apple Pay"}},
    "iphone_6_plus": {"name": "iPhone 6 Plus", "specs": {"Процессор": "Apple A8", "ОЗУ": "1GB", "Экран": "5.5\"", "АКБ": "2915 mAh", "Камера": "8MP OIS"}},
    "iphone_6s": {"name": "iPhone 6s", "specs": {"Процессор": "Apple A9", "ОЗУ": "2GB", "Экран": "4.7\"", "АКБ": "1715 mAh", "Фишка": "3D Touch"}},
    "iphone_6s_plus": {"name": "iPhone 6s Plus", "specs": {"Процессор": "Apple A9", "ОЗУ": "2GB", "Экран": "5.5\"", "АКБ": "2750 mAh", "Камера": "12MP 4K"}},
    "iphone_se_1": {"name": "iPhone SE (2016)", "specs": {"Процессор": "Apple A9", "ОЗУ": "2GB", "Экран": "4.0\"", "АКБ": "1624 mAh"}},
    "iphone_7": {"name": "iPhone 7", "specs": {"Процессор": "Apple A10", "ОЗУ": "2GB", "Экран": "4.7\"", "АКБ": "1960 mAh", "Защита": "IP67"}},
    "iphone_7_plus": {"name": "iPhone 7 Plus", "specs": {"Процессор": "Apple A10", "ОЗУ": "3GB", "Экран": "5.5\"", "АКБ": "2900 mAh", "Камера": "Двойная 12MP"}},
    "iphone_8": {"name": "iPhone 8", "specs": {"Процессор": "Apple A11", "ОЗУ": "2GB", "Экран": "4.7\"", "АКБ": "1821 mAh", "Зарядка": "Qi"}},
    "iphone_8_plus": {"name": "iPhone 8 Plus", "specs": {"Процессор": "Apple A11", "ОЗУ": "3GB", "Экран": "5.5\"", "АКБ": "2691 mAh", "Портрет": "Portrait Lighting"}},
    
    # Безрамочные и XR/XS
    "iphone_x": {"name": "iPhone X", "specs": {"Процессор": "Apple A11", "ОЗУ": "3GB", "Экран": "5.8\" OLED", "АКБ": "2716 mAh", "Биометрия": "Face ID"}},
    "iphone_xr": {"name": "iPhone XR", "specs": {"Процессор": "Apple A12", "ОЗУ": "3GB", "Экран": "6.1\" LCD", "АКБ": "2942 mAh", "Камера": "12MP"}},
    "iphone_xs": {"name": "iPhone XS", "specs": {"Процессор": "Apple A12", "ОЗУ": "4GB", "Экран": "5.8\" OLED", "АКБ": "2658 mAh", "Связь": "eSIM"}},
    "iphone_xs_max": {"name": "iPhone XS Max", "specs": {"Процессор": "Apple A12", "ОЗУ": "4GB", "Экран": "6.5\" OLED", "АКБ": "3174 mAh"}},
    
    # Линейки 11 - 13
    "iphone_11": {"name": "iPhone 11", "specs": {"Процессор": "Apple A13", "ОЗУ": "4GB", "Экран": "6.1\"", "АКБ": "3110 mAh", "Камера": "12+12MP"}},
    "iphone_11_pro": {"name": "iPhone 11 Pro", "specs": {"Процессор": "Apple A13", "ОЗУ": "4GB", "Экран": "5.8\"", "АКБ": "3046 mAh", "Камера": "Тройная"}},
    "iphone_11_pro_max": {"name": "iPhone 11 Pro Max", "specs": {"Процессор": "Apple A13", "ОЗУ": "4GB", "Экран": "6.5\"", "АКБ": "3969 mAh"}},
    "iphone_12": {"name": "iPhone 12", "specs": {"Процессор": "Apple A14", "ОЗУ": "4GB", "Экран": "6.1\" OLED", "АКБ": "2815 mAh", "Сеть": "5G"}},
    "iphone_12_pro_max": {"name": "iPhone 12 Pro Max", "specs": {"Процессор": "Apple A14", "ОЗУ": "6GB", "Экран": "6.7\"", "АКБ": "3687 mAh"}},
    "iphone_13": {"name": "iPhone 13", "specs": {"Процессор": "Apple A15", "ОЗУ": "4GB", "Экран": "6.1\"", "АКБ": "3227 mAh"}},
    "iphone_13_pro_max": {"name": "iPhone 13 Pro Max", "specs": {"Процессор": "Apple A15", "ОЗУ": "6GB", "Экран": "120Hz ProMotion", "АКБ": "4352 mAh"}},
    
    # Линейки 14 - 16
    "iphone_14_pro_max": {"name": "iPhone 14 Pro Max", "specs": {"Процессор": "Apple A16", "ОЗУ": "6GB", "Экран": "Dynamic Island", "АКБ": "4323 mAh", "Камера": "48MP"}},
    "iphone_15_pro_max": {"name": "iPhone 15 Pro Max", "specs": {"Процессор": "Apple A17 Pro", "ОЗУ": "8GB", "Корпус": "Титан", "АКБ": "4441 mAh", "Разъем": "USB-C"}},
    "iphone_16_pro_max": {"name": "iPhone 16 Pro Max", "specs": {"Процессор": "Apple A18 Pro", "ОЗУ": "8GB", "Экран": "6.9\"", "АКБ": "4676 mAh", "Кнопка": "Camera Control"}},
    
    # 17 Линейка (Ожидаемые характеристики 2025-2026)
    "iphone_17": {"name": "iPhone 17", "specs": {"Процессор": "Apple A19", "ОЗУ": "8GB", "Экран": "6.1\" 120Hz", "АКБ": "~3500 mAh", "Статус": "В разработке"}},
    "iphone_17_slim": {"name": "iPhone 17 Slim (Air)", "specs": {"Процессор": "Apple A19", "ОЗУ": "8GB", "Экран": "6.6\" Ultra-Thin", "Корпус": "Сверхтонкий алюминий"}},
    "iphone_17_pro": {"name": "iPhone 17 Pro", "specs": {"Процессор": "Apple A19 Pro", "ОЗУ": "12GB", "Экран": "Under-display Face ID", "Камера": "48+48+48MP"}},
    "iphone_17_pro_max": {"name": "iPhone 17 Pro Max", "specs": {"Процессор": "Apple A19 Pro", "ОЗУ": "12GB LPDDR6", "Экран": "6.9\"", "АКБ": "~4800 mAh", "Зум": "10x Tetraprism"}}
}

@app.route('/')
def index():
    # На главной выводим самые мощные и интересные модели
    featured = ["iphone_17_pro_max", "iphone_16_pro_max", "iphone_15_pro_max", "iphone_xs_max", "iphone_2g"]
    display_phones = {k: phones_db[k] for k in featured if k in phones_db}
    return render_template('index.html', phones=display_phones)

@app.route('/search')
def search():
    query = request.args.get('q', '').lower().strip().replace(" ", "_")
    result = phones_db.get(query)
    
    if not result:
        search_query = query.replace("_", " ")
        for key, data in phones_db.items():
            if search_query in data['name'].lower():
                result = data
                break

    time.sleep(1.2)
    return render_template('results.html', result=result)

if __name__ == '__main__':
    app.run(debug=True)