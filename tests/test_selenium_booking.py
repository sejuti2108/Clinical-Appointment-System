import threading
import pytest
from werkzeug.serving import make_server
from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait

from app import create_app


@pytest.fixture(scope="module")
def base_url():
    app = create_app(":memory:")
    server = make_server("127.0.0.1", 5001, app)
    thread = threading.Thread(target=server.serve_forever)
    thread.start()
    yield "http://127.0.0.1:5001"
    server.shutdown()
    thread.join()


@pytest.fixture
def driver():
    options = Options()
    options.add_argument("--headless=new")
    options.add_argument("--no-sandbox")
    options.add_argument("--disable-dev-shm-usage")
    d = webdriver.Chrome(options=options)
    yield d
    d.quit()


def book(driver, patient_id, doctor_id, slot):
    for field_id, value in [("patient_id", patient_id), ("doctor_id", doctor_id), ("slot", slot)]:
        box = driver.find_element(By.ID, field_id)
        box.clear()
        box.send_keys(value)
    driver.find_element(By.ID, "book-btn").click()
    result = driver.find_element(By.ID, "result")
    WebDriverWait(driver, 5).until(lambda d: result.text != "")
    return result.text


def test_booking_flow_and_double_booking(driver, base_url):
    driver.get(base_url + "/")
    first = book(driver, "1", "1", "2026-12-01 10:00")
    assert first.startswith("Booked!")

    driver.refresh()
    second = book(driver, "2", "1", "2026-12-01 10:00")
    assert "Slot already booked" in second