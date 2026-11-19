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
    from selenium.webdriver.common.by import By

    # Dirección
    from_field = (By.ID, "from")
    to_field = (By.ID, "to")

    # Tarifa Comfort
    comfort_button = (
        By.CSS_SELECTOR,
        "button[data-for='tariff-card-4']"
    )

    # Teléfono
    phone_button = (
        By.CSS_SELECTOR,
        ".np-button.filled"
    )

    phone_field = (
        By.ID,
        "phone"
    )

    next_button = (
        By.XPATH,
        "//button[text()='Siguiente']"
    )

    code_field = (
        By.ID,
        "code"
    )

    confirm_code_button = (
        By.XPATH,
        "//button[text()='Confirmar']"
    )

    #  Método de pago
    card_button = (
        By.XPATH,
        "//div[text()='Método de pago']/ancestor::div[contains(@class,'pp-button')]"
    )

    card_number_field = (
        By.ID,
        "number"
    )

    card_code_field = (
        By.ID,
        "code"
    )

    add_card_button = (
        By.XPATH,
        "//button[text()='Agregar']"
    )

    # Mensaje al conductor
    message_field = (
        By.ID,
        "comment"
    )

    # Manta y pañuelos
    blanket_switch = (
        By.XPATH,
        "//div[text()='Manta y pañuelos']/following::div[contains(@class,'switch')][1]"
    )

    # Helados
    icecream_plus = (
        By.CSS_SELECTOR,
        ".counter-plus"
    )

    icecream_count = (
        By.CSS_SELECTOR,
        ".counter-value"
    )

    # Pedir taxi
    order_button = (
        By.XPATH,
        "//span[text()='Pedir un taxi']/ancestor::button"
    )

    # Información del conductor
    driver_info = (
        By.CSS_SELECTOR,
        ".order-number .number"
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

    def test_2_select_comfort(self):
            self.driver.get(data.urban_routes_url)

            page = UrbanRoutesPage(self.driver)

            page.set_route(
                data.address_from,
                data.address_to
            )

            page.select_comfort()

            assert self.driver.find_element(
                *page.comfort_button
            ).is_displayed()

    def test_3_set_phone_number(self):
                self.driver.get(data.urban_routes_url)

                page = UrbanRoutesPage(self.driver)

                page.set_route(
                    data.address_from,
                    data.address_to
                )

                page.select_comfort()

                page.set_phone_number(
                    data.phone_number
                )

                assert self.driver.find_element(
                    *page.phone_button
                ).is_displayed()

    def test_4_add_card(self):
                    self.driver.get(data.urban_routes_url)

                    page = UrbanRoutesPage(self.driver)

                    page.set_route(
                        data.address_from,
                        data.address_to
                    )

                    page.select_comfort()

                    page.add_card(
                        data.card_number,
                        data.card_code
                    )

                    assert self.driver.find_element(
                        *page.card_button
                    ).is_displayed()

    def test_5_set_driver_message(self):
                        self.driver.get(data.urban_routes_url)

                        page = UrbanRoutesPage(self.driver)

                        page.set_route(
                            data.address_from,
                            data.address_to
                        )

                        page.select_comfort()

                        page.set_driver_message(
                            data.message_for_driver
                        )

                        assert self.driver.find_element(
                            *page.message_field
                        ).get_attribute("value") == data.message_for_driver

    def test_6_order_blanket_and_tissues(self):
                            self.driver.get(data.urban_routes_url)

                            page = UrbanRoutesPage(self.driver)

                            page.set_route(
                                data.address_from,
                                data.address_to
                            )

                            page.select_comfort()

                            page.order_blanket_and_tissues()

                            assert self.driver.find_element(
                                *page.blanket_switch
                            ).is_displayed()

    def test_7_add_ice_cream(self):
        self.driver.get(data.urban_routes_url)

        page = UrbanRoutesPage(self.driver)

        page.set_route(
            data.address_from,
            data.address_to
        )

        page.select_comfort()

        page.add_ice_cream()

        assert self.driver.find_element(
            *page.icecream_count
        ).text == "2"

    def test_8_order_taxi(self):
        self.driver.get(data.urban_routes_url)

        page = UrbanRoutesPage(self.driver)

        page.set_route(
            data.address_from,
            data.address_to
        )

        page.select_comfort()

        page.order_taxi()

    def test_9_wait_driver_info(self):
            self.driver.get(data.urban_routes_url)

            page = UrbanRoutesPage(self.driver)

            page.set_route(
                data.address_from,
                data.address_to
            )

            page.select_comfort()

            page.order_taxi()

            page.wait_driver_info()

            assert self.driver.find_element(
                *page.driver_info
            ).is_displayed()

            assert self.driver.find_element(
            *page.order_button
            ).is_displayed()



    @classmethod
    def teardown_class(cls):
        cls.driver.quit()
       
