from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


def test_session_storage_auth():
    driver = webdriver.Chrome()
    driver.maximize_window()
    wait = WebDriverWait(driver, 10)
    driver.get("https://gitflic.ru/")

    driver.add_cookie({
      "name": "SESSION",
      "value": "Yzg0MzU2OTYtOTg3ZC00ZWEwLWEwZmQtMjk0NDQwMTVlY2U5",
      "domain": "gitflic.ru"
      })
    driver.refresh()

    user_btn_1 = wait.until(
        EC.element_to_be_clickable((By.CLASS_NAME, "header-username"))
        )
    user_btn_1.click()

    wait.until(EC.url_changes("https://gitflic.ru/"))
    user_1_url = driver.current_url
    print("URL user 1:", user_1_url)

    driver.delete_all_cookies()
    driver.get("https://gitflic.ru/")

    driver.add_cookie({
        "name": "SESSION",
        "value": "YmQ5NWUzMWItYjdkZS00ZWEyLThjNjEtNmZkMzdlODRlMjU0",
        "domain": "gitflic.ru"
     })
    driver.refresh()

    user_btn_2 = wait.until(
        EC.element_to_be_clickable((By.CLASS_NAME, "header-username"))
        )
    user_btn_2.click()

    wait.until(EC.url_changes("https://gitflic.ru/"))
    user_2_url = driver.current_url
    print("URL user 2:", user_2_url)

    assert user_1_url != user_2_url, \
        f"Данные {user_1_url} и {user_2_url} не должны совпадать!"

    driver.quit()
