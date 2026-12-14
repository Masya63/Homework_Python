from time import sleep
from selenium import webdriver
from selenium.webdriver.common.by import By


def test_form_submission():
    driver = webdriver.Chrome()
    driver.get("https://httpbin.qa-territory.online/forms/post")
    sleep(7)

    base_url = "https://httpbin.qa-territory.online/forms/post"
    driver.find_element(By.NAME, "custname").send_keys("Максим")

    driver.find_element(By.XPATH, "//button[text()='Submit']").click()
    sleep(3)

    assert driver.current_url != base_url
    f"URL не изменился: {driver.current_url}"

    driver.quit()
