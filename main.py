from kivy.app import App
from kivy.uix.screenmanager import ScreenManager, Screen
from kivy.clock import Clock
import sqlite3, json, os, shutil

CONFIG_FILE = "config.json"
DB_FILE = "database.db"
IMAGE_FOLDER = "images"

if not os.path.exists(IMAGE_FOLDER):
    os.makedirs(IMAGE_FOLDER)

if os.path.exists(CONFIG_FILE):
    with open(CONFIG_FILE, "r", encoding="utf-8") as f:
        config = json.load(f)
else:
    config = {"app_name": "KSMB App", "store_logo": "logo.png"}
    with open(CONFIG_FILE, "w", encoding="utf-8") as f:
        json.dump(config, f, ensure_ascii=False, indent=4)

conn = sqlite3.connect(DB_FILE)
cursor = conn.cursor()
cursor.execute("""CREATE TABLE IF NOT EXISTS products (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    name TEXT,
                    sku TEXT,
                    price REAL,
                    stock INTEGER,
                    image TEXT
                )""")
conn.commit()

class HomeScreen(Screen): pass
class ProductsScreen(Screen): pass
class AddProductScreen(Screen): pass
class SettingsScreen(Screen): pass

sm = ScreenManager()
sm.add_widget(HomeScreen(name="home"))
sm.add_widget(ProductsScreen(name="products"))
sm.add_widget(AddProductScreen(name="add_product"))
sm.add_widget(SettingsScreen(name="settings"))

class KSMBApp(App):
    def build(self):
        Clock.schedule_interval(self.check_stock_alerts, 60)
        return sm

    def check_stock_alerts(self, dt):
        cursor.execute("SELECT name, stock FROM products WHERE stock < 5")
        for name, stock in cursor.fetchall():
            print(f"تنبيه: المنتج '{name}' مخزونه منخفض ({stock} قطعة)")

    def add_product(self, name, sku, price, stock, image_path):
        dest_path = os.path.join(IMAGE_FOLDER, os.path.basename(image_path))
        shutil.copy(image_path, dest_path)
        cursor.execute("INSERT INTO products (name, sku, price, stock, image) VALUES (?, ?, ?, ?, ?)",
                       (name, sku, price, stock, dest_path))
        conn.commit()

    def save_settings(self, app_name, logo_path):
        config["app_name"] = app_name
        config["store_logo"] = logo_path
        with open(CONFIG_FILE, "w", encoding="utf-8") as f:
            json.dump(config, f, ensure_ascii=False, indent=4)
        print("تم حفظ الإعدادات!")
