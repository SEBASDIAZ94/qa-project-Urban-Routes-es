import data

from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
# no modificar
def retrieve_phone_code(driver) -> str:
    """Este código devuelve un número de confirmación de teléfono y lo devuelve como un string.
    Utilízalo cuando la aplicación espere el código de confirmación para pasarlo a tus pruebas.
    El código de confirmación del teléfono solo se puede obtener después de haberlo solicitado en la aplicación."""

    import json
    import time
    from selenium.common import WebDriverException
    code = None
    for i in range(10):
        try:
            logs = [log["message"] for log in driver.get_log('performance') if log.get("message")
                    and 'api/v1/number?number' in log.get("message")]
            for log in reversed(logs):
                message_data = json.loads(log)["message"]
                body = driver.execute_cdp_cmd('Network.getResponseBody',
                                              {'requestId': message_data["params"]["requestId"]})
                code = ''.join([x for x in body['body'] if x.isdigit()])
        except WebDriverException:
            time.sleep(1)
            continue
        if not code:
            raise Exception("No se encontró el código de confirmación del teléfono.\n"
                            "Utiliza 'retrieve_phone_code' solo después de haber solicitado el código en tu aplicación.")
        return code


class UrbanRoutesPage:
    from_field = (By.ID, "from")
    to_field = (By.ID, "to")

    # REEMPLAZAR POR LOS LOCALIZADORES REALES
    comfort_button = (By.XPATH, "")
    phone_button = (By.XPATH, "")
    phone_field = (By.XPATH, "")
    next_button = (By.XPATH, "")
    card_button = (By.XPATH, "")
    card_number_field = (By.XPATH, "")
    card_code_field = (By.ID, "code")
    message_field = (By.XPATH, "")
    blanket_switch = (By.XPATH, "")
    icecream_plus = (By.XPATH, "")
    order_button = (By.XPATH, "")
    driver_info = (By.XPATH, "")

    def __init__(self, driver):
        self.driver = driver

    def set_from(self, from_address):
        self.driver.find_element(*self.from_field).send_keys(from_address)

    def set_to(self, to_address):
        self.driver.find_element(*self.to_field).send_keys(to_address)

    def set_route(self, from_address, to_address):
        self.set_from(from_address)
        self.set_to(to_address)

    def get_from(self):
        return self.driver.find_element(*self.from_field).get_property("value")

    def get_to(self):
        return self.driver.find_element(*self.to_field).get_property("value")

    def select_comfort(self):
        self.driver.find_element(*self.comfort_button).click()

    def set_phone_number(self, phone):
        self.driver.find_element(*self.phone_button).click()
        self.driver.find_element(*self.phone_field).send_keys(phone)
        self.driver.find_element(*self.next_button).click()

    def add_card(self, number, cvv):
        self.driver.find_element(*self.card_button).click()
        self.driver.find_element(*self.card_number_field).send_keys(number)
        self.driver.find_element(*self.card_code_field).send_keys(cvv)

    def set_driver_message(self, message):
        self.driver.find_element(*self.message_field).send_keys(message)

    def order_blanket_and_tissues(self):
        self.driver.find_element(*self.blanket_switch).click()

    def add_ice_cream(self):
        plus = self.driver.find_element(*self.icecream_plus)
        plus.click()
        plus.click()

    def order_taxi(self):
        self.driver.find_element(*self.order_button).click()

    def wait_driver_info(self):
        return WebDriverWait(self.driver, 40).until(
            EC.visibility_of_element_located(self.driver_info)
        )


class TestUrbanRoutes:
    driver = None

    @classmethod
    def setup_class(cls):
        chrome_options = Options()
        chrome_options.set_capability(
            "goog:loggingPrefs",
            {"performance": "ALL"}
        )

        cls.driver = webdriver.Chrome(
            service=Service(),
            options=chrome_options
        )

    def test_1_set_route(self):
        self.driver.get(data.urban_routes_url)

        routes_page = UrbanRoutesPage(self.driver)

        routes_page.set_route(
            data.address_from,
            data.address_to
        )

        assert routes_page.get_from() == data.address_from
        assert routes_page.get_to() == data.address_to

    @classmethod
    def teardown_class(cls):
        cls.driver.quit()
