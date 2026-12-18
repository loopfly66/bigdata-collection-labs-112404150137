from selenium import webdriver
from selenium.webdriver.edge.service import Service as EdgeService
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from webdriver_manager.microsoft import EdgeChromiumDriverManager
import time

service = EdgeService(EdgeChromiumDriverManager().install())
driver = webdriver.Edge(service=service)

try:
    driver.get("https://www.baidu.com")
    driver.maximize_window()
    wait = WebDriverWait(driver, 15)

    # 改用可交互的搜索框（class=s_ipt），先等待可点击
    input_elem = wait.until(EC.element_to_be_clickable((By.CLASS_NAME, "s_ipt")))
    input_elem.click()
    input_elem.send_keys("大数据采集与处理")

    search_btn = wait.until(EC.element_to_be_clickable((By.ID, "su")))
    search_btn.click()

    time.sleep(2)
    print("页面标题：", driver.title)

    results = driver.find_elements(By.CLASS_NAME, "result-title")
    for r in results[:5]:
        print(r.text)

    time.sleep(3)

finally:
    driver.quit()
