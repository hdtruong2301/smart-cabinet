import RPi.GPIO as GPIO
import time
import Adafruit_DHT
from RPLCD.i2c import CharLCD

# ============================
# CẤU HÌNH CHÂN
# ============================
DHT_SENSOR = Adafruit_DHT.DHT11
DHT_PIN = 4
REED_PIN = 12
BUTTON_PIN = 25
TRIG = 23
ECHO = 24
lcd = CharLCD('PCF8574', 0x27)

# ============================
# CẤU HÌNH GPIO
# ============================
GPIO.setmode(GPIO.BCM)
GPIO.setwarnings(False)
GPIO.setup(REED_PIN, GPIO.IN, pull_up_down=GPIO.PUD_UP)
GPIO.setup(BUTTON_PIN, GPIO.IN, pull_up_down=GPIO.PUD_UP)
GPIO.setup(TRIG, GPIO.OUT)
GPIO.setup(ECHO, GPIO.IN)
# ============================
# HÀM TIỆN ÍCH
# ============================
def measure_distance():
    GPIO.output(TRIG, False)
    time.sleep(0.0005)

    GPIO.output(TRIG, True)
    time.sleep(0.00001)
    GPIO.output(TRIG, False)

    # chờ echo
    while GPIO.input(ECHO) == 0:
        pulse_start = time.time()
    while GPIO.input(ECHO) == 1:
        pulse_end = time.time()

    pulse_duration = pulse_end - pulse_start
    return round(pulse_duration * 17150, 2)
def show_temp_hum(temp, hum):
    """Hiển thị nhiệt độ + độ ẩm lên LCD"""
    lcd.clear()
    lcd.cursor_pos = (0, 0)
    lcd.write_string(f"Nhiet:{temp:.1f}C")
    lcd.cursor_pos = (1, 0)
    lcd.write_string(f"Do am:{hum:.1f}%")

def show_message(msg, duration=2):
    """Hiển thị thông báo ngắn rồi quay lại màn hình T/H"""
    lcd.clear()
    lcd.write_string(msg)
    time.sleep(duration)

def check_stock():
    dist = measure_distance()
    if dist < 8:
        lcd.clear()
        lcd.write_string("TINH TRANG TU")
        lcd.cursor_pos = (1, 0)
        lcd.write_string("CO HANG")
        print(f"[INFO] Có hàng (khoảng cách: {dist:.2f} cm)")
    else:
        lcd.clear()
        lcd.write_string("TINH TRANG TU")
        lcd.cursor_pos = (1, 0)
        lcd.write_string("KHONG HANG")
        print(f"[INFO] Không có hàng (khoảng cách: {dist:.2f} cm)")
    time.sleep(2)  # hiển thị 2s

# ============================
# CHƯƠNG TRÌNH CHÍNH
# ============================
try:
    lcd.clear()
    lcd.write_string("Smart Cabinet")
    time.sleep(2)
    lcd.clear()

    last_dht_time = 0
    last_door_state = GPIO.input(REED_PIN)

    humidity, temperature = Adafruit_DHT.read(DHT_SENSOR, DHT_PIN)
    if humidity is not None and temperature is not None:
        show_temp_hum(temperature, humidity)

    while True:
        now = time.time()

        # ---- Đọc DHT11 mỗi 2 giây ----
        if now - last_dht_time > 2:
            humidity, temperature = Adafruit_DHT.read(DHT_SENSOR, DHT_PIN)
            if humidity is not None and temperature is not None:
                print(f"[DHT11] Nhiệt độ: {temperature:.1f}°C | Độ ẩm: {humidity:.1f}%")
                show_temp_hum(temperature, humidity)
            else:
                print("[ERROR] Không đọc được DHT11")
            last_dht_time = now

        # ---- Kiểm tra cửa từ ----
        current_door = GPIO.input(REED_PIN)
        if current_door != last_door_state:
            if current_door == GPIO.LOW:
                print("[DOOR] Cửa đóng")
                show_message("Cua: DONG", duration=2)
            else:
                print("[DOOR] Cửa mở")
                show_message("Cua: MO", duration=2)

            # quay lại hiển thị nhiệt độ + độ ẩm
            if humidity is not None and temperature is not None:
                show_temp_hum(temperature, humidity)

            last_door_state = current_door
        # ---- Kiểm tra nút nhấn ----
        if GPIO.input(BUTTON_PIN) == GPIO.LOW:
            print("[BUTTON] Đang kiểm tra hàng...")
            check_stock()
            # quay lại hiển thị nhiệt độ + độ ẩm
            if humidity is not None and temperature is not None:
                show_temp_hum(temperature, humidity)
            time.sleep(0.3)  # debounce

        time.sleep(0.1)  # vòng lặp nhẹ

except KeyboardInterrupt:
    print("Thoát chương trình...")

finally:
    lcd.clear()
    GPIO.cleanup()