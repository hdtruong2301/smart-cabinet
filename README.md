# 🗄️ Smart Cabinet với Raspberry Pi

Dự án này sử dụng **Raspberry Pi** để xây dựng tủ thông minh với các tính năng:
- Đo **nhiệt độ & độ ẩm** bằng cảm biến DHT11  
- Kiểm tra **trạng thái cửa tủ** bằng reed switch  
- Kiểm tra **tình trạng hàng hóa** bằng cảm biến siêu âm HC-SR04  
- Hiển thị thông tin lên **LCD 16x2 I²C**  
- Điều khiển & kiểm tra bằng **nút nhấn**  

---

## 📦 Chuẩn bị linh kiện
- Raspberry Pi
- Cảm biến DHT11  
- Cảm biến siêu âm HC-SR04  
- Reed switch (cửa từ)  
- Nút nhấn (push button)  
- LCD 16x2 giao tiếp I²C (PCF8574, địa chỉ `0x27`)  
- Dây cắm, breadboard  

---

## 🔌 Kết nối chân

| Linh kiện         | Chân GPIO Pi | Ghi chú       |
|-------------------|--------------|---------------|
| **DHT11**         | GPIO4        | Dữ liệu       |
| **Reed switch**   | GPIO12       | Input, PUD_UP |
| **Nút nhấn**      | GPIO25       | Input, PUD_UP |
| **HC-SR04 TRIG**  | GPIO23       | Output        |
| **HC-SR04 ECHO**  | GPIO24       | Input (qua mạch chia áp) |
| **LCD I²C SDA**   | GPIO2        | I²C SDA       |
| **LCD I²C SCL**   | GPIO3        | I²C SCL       |


---

## ⚙️ Tạo môi trường Python

```bash
# Cập nhật hệ thống
sudo apt update && sudo apt upgrade -y

# Cài Python và công cụ
sudo apt install python3 python3-venv python3-pip -y

# Tạo môi trường ảo
python3 -m venv venv
source venv/bin/activate
```
---

## 📚 Cài đặt thư viện
```bash
pip install RPi.GPIO adafruit-circuitpython-dht RPLCD
```
---

## ▶️ Chạy chương trình
```bash
git clone https://github.com/hdtruong2301/smart-cabinet.git
cd smart-cabinet
source venv/bin/activate
python main.py
```