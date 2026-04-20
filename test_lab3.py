import pytest
from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

@pytest.fixture
@pytest.fixture
def driver():
    chrome_options = Options()
    chrome_options.add_argument("--headless") 
    chrome_options.add_argument("--no-sandbox")
    chrome_options.add_argument("--disable-dev-shm-usage")
    
    driver = webdriver.Chrome(options=chrome_options)
    driver.maximize_window()
    yield driver
    driver.quit()

def test_login_success(driver):
    driver.get("https://opensource-demo.orangehrmlive.com/web/index.php/auth/login")
    
    wait = WebDriverWait(driver, 10)
    wait.until(EC.presence_of_element_located((By.NAME, "username")))
    
    driver.find_element(By.NAME, "username").send_keys("Admin")
    driver.find_element(By.NAME, "password").send_keys("admin123")
    driver.find_element(By.CSS_SELECTOR, "button[type='submit']").click()
    
    header = wait.until(EC.presence_of_element_located((By.TAG_NAME, "h6")))
    assert header.text == "Dashboard", "Заголовок сторінки не Dashboard"

def test_login_failure(driver):
    driver.get("https://opensource-demo.orangehrmlive.com/web/index.php/auth/login")
    
    wait = WebDriverWait(driver, 10)
    wait.until(EC.presence_of_element_located((By.NAME, "username")))
    
    driver.find_element(By.NAME, "username").send_keys("Admin")
    driver.find_element(By.NAME, "password").send_keys("wrong_password")
    driver.find_element(By.CSS_SELECTOR, "button[type='submit']").click()
    
    error_msg = wait.until(EC.presence_of_element_located((By.CLASS_NAME, "oxd-alert-content-text")))
    assert error_msg.text == "Invalid credentials", "Повідомлення про помилку не збігається"

def test_navigation_to_admin(driver):
    driver.get("https://opensource-demo.orangehrmlive.com/web/index.php/auth/login")
    wait = WebDriverWait(driver, 10)
    
    wait.until(EC.presence_of_element_located((By.NAME, "username"))).send_keys("Admin")
    driver.find_element(By.NAME, "password").send_keys("admin123")
    driver.find_element(By.CSS_SELECTOR, "button[type='submit']").click()
    
    admin_menu = wait.until(EC.element_to_be_clickable((By.XPATH, "//span[text()='Admin']")))
    admin_menu.click()
    
    wait.until(EC.url_contains("admin/viewSystemUsers"))
    assert "admin/viewSystemUsers" in driver.current_url, "URL не змінився на сторінку Admin"