from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from webdriver_manager.chrome import ChromeDriverManager
import time

# === SETTING CHROME PROFILE 5 ===
options = Options()
options.add_argument(r"--user-data-dir=C:/Users/DELL/AppData/Local/Google/Chrome/User Data")
options.add_argument("--profile-directory=Profile 5")

# Perbaikan crash "DevToolsActivePort doesn't exist"
options.add_argument("--no-sandbox")
options.add_argument("--disable-gpu")
options.add_argument("--disable-dev-shm-usage")
options.add_argument("--remote-debugging-port=9222")
options.add_argument("--disable-software-rasterizer")
options.add_argument("--disable-features=VizDisplayCompositor")
options.add_argument("--disable-extensions")

# Jalankan Chrome
driver = webdriver.Chrome(
    service=Service(ChromeDriverManager().install()),
    options=options
)

# ==============================
# 1. Buka Website
driver.get("https://monev.maganghub.kemnaker.go.id/dashboard")
time.sleep(3)

# 2. Login
driver.find_element(By.NAME, "email").send_keys("email_kamu")
driver.find_element(By.NAME, "password").send_keys("password_kamu")
driver.find_element(By.CSS_SELECTOR, "button[type=submit]").click()
time.sleep(3)

# 3. Buka Form Laporan
driver.get("https://monev.maganghub.kemnaker.go.id/dashboard/laporan")
time.sleep(2)

# 4. Isi Otomatis
driver.find_element(By.NAME, "laporan").send_keys(
    paragraf1 + "\n\n" + paragraf2 + "\n\n" + paragraf3
)

# 5. Submit
driver.find_element(By.CSS_SELECTOR, "button.submit-btn").click()
# ==============================
