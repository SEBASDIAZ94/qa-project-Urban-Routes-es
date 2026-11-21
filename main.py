import data

from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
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
    # Dirección
    from_field = (By.ID, "from")
    to_field = (By.ID, "to")

    # Botón inicial "Pedir un taxi" (despliega las tarifas)
    call_taxi_button = (By.CSS_SELECTOR, ".button.round")

    # Tarifa Comfort
    comfort_card = (By.XPATH, "//div[contains(@class,'tcard')][.//div[text()='Comfort']]")
    active_tariff_title = (By.CSS_SELECTOR, ".tcard.active .tcard-title")

    # Teléfono
    phone_button = (By.CSS_SELECTOR, ".np-button")  # abre el modal
    phone_saved_text = (By.CSS_SELECTOR, ".np-button.filled .np-text")  # número guardado
    phone_field = (By.ID, "phone")
    next_button = (By.XPATH, "//button[text()='Siguiente']")
    sms_code_field = (By.CSS_SELECTOR, ".section.active input#code")
    confirm_code_button = (By.XPATH, "//button[text()='Confirmar']")

    # Método de pago
    card_button = (By.CSS_SELECTOR, ".pp-button")
    add_card_option = (By.CSS_SELECTOR, ".pp-plus-container")
    card_number_field = (By.ID, "number")
    card_code_field = (By.CSS_SELECTOR, ".card-code-input input#code")
    add_card_button = (By.XPATH, "//button[text()='Agregar']")
    close_payment_button = (By.CSS_SELECTOR, ".payment-picker.open .close-button")
    payment_value_text = (By.CSS_SELECTOR, ".pp-value-text")

    # Mensaje al conductor
    message_field = (By.ID, "comment")

    # Manta y pañuelos
    blanket_switch = (
        By.XPATH,
        "//div[text()='Manta y pañuelos']/following::div[contains(@class,'switch')][1]"
    )
    blanket_input = (
        By.XPATH,
        "//div[text()='Manta y pañuelos']/following::input[contains(@class,'switch-input')][1]"
    )

    # Helados
    icecream_plus = (By.CSS_SELECTOR, ".counter-plus")
    icecream_count = (By.CSS_SELECTOR, ".counter-value")

    # Botón final "Pedir un taxi"
    order_button = (By.CSS_SELECTOR, ".smart-button")

    # Modal de búsqueda
    search_modal_title = (By.CSS_SELECTOR, ".order-header-title")

    # Información del conductor
    driver_info = (By.CSS_SELECTOR, ".order-number .number")

    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 15)

    # ---------- Ruta ----------
    def set_route(self, address_from, address_to):
        from_el = self.wait.until(EC.visibility_of_element_located(self.from_field))
        from_el.clear()
        from_el.send_keys(address_from)
        to_el = self.wait.until(EC.visibility_of_element_located(self.to_field))
        to_el.clear()
        to_el.send_keys(address_to)

    def get_from(self):
        return self.driver.find_element(*self.from_field).get_attribute("value")

    def get_to(self):
        return self.driver.find_element(*self.to_field).get_attribute("value")

    def call_taxi(self):
        self.wait.until(EC.element_to_be_clickable(self.call_taxi_button)).click()

    # ---------- Tarifa ----------
    def select_comfort(self):
        self.wait.until(EC.element_to_be_clickable(self.comfort_card)).click()

    def get_active_tariff(self):
        return self.wait.until(
            EC.visibility_of_element_located(self.active_tariff_title)
        ).text

    # ---------- Teléfono ----------
    def set_phone_number(self, phone):
        self.wait.until(EC.element_to_be_clickable(self.phone_button)).click()
        self.wait.until(EC.visibility_of_element_located(self.phone_field)).send_keys(phone)
        self.wait.until(EC.element_to_be_clickable(self.next_button)).click()
        code = retrieve_phone_code(self.driver)
        self.wait.until(EC.visibility_of_element_located(self.sms_code_field)).send_keys(code)
        self.wait.until(EC.element_to_be_clickable(self.confirm_code_button)).click()
        self.wait.until(EC.visibility_of_element_located(self.phone_saved_text))

    def get_saved_phone(self):
        return self.wait.until(
            EC.visibility_of_element_located(self.phone_saved_text)
        ).text

    # ---------- Tarjeta ----------
    def add_card(self, number, code):
        self.wait.until(EC.element_to_be_clickable(self.card_button)).click()
        self.wait.until(EC.element_to_be_clickable(self.add_card_option)).click()
        self.wait.until(EC.visibility_of_element_located(self.card_number_field)).send_keys(number)
        code_el = self.wait.until(EC.visibility_of_element_located(self.card_code_field))
        code_el.send_keys(code)
        code_el.send_keys(Keys.TAB)  # pierde el foco para habilitar "Agregar"
        self.wait.until(EC.element_to_be_clickable(self.add_card_button)).click()
        self.wait.until(EC.element_to_be_clickable(self.close_payment_button)).click()

    def get_payment_method(self):
        return self.wait.until(
            EC.visibility_of_element_located(self.payment_value_text)
        ).text

    # ---------- Mensaje ----------
    def set_driver_message(self, message):
        field = self.wait.until(EC.visibility_of_element_located(self.message_field))
        field.clear()
        field.send_keys(message)

    def get_driver_message(self):
        return self.driver.find_element(*self.message_field).get_attribute("value")

    # ---------- Manta y pañuelos ----------
    def order_blanket_and_tissues(self):
        self.wait.until(EC.element_to_be_clickable(self.blanket_switch)).click()

    def is_blanket_selected(self):
        return self.driver.find_element(*self.blanket_input).is_selected()

    # ---------- Helados ----------
    def add_ice_cream(self, times=2):
        plus = self.wait.until(EC.element_to_be_clickable(self.icecream_plus))
        for _ in range(times):
            plus.click()

    def get_ice_cream_count(self):
        return self.driver.find_element(*self.icecream_count).text

    # ---------- Pedido ----------
    def order_taxi(self):
        self.wait.until(EC.element_to_be_clickable(self.order_button)).click()

    def get_search_modal_title(self):
        return self.wait.until(
            EC.visibility_of_element_located(self.search_modal_title)
        ).text

    def wait_driver_info(self, timeout=60):
        WebDriverWait(self.driver, timeout).until(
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

    def _open_with_route(self):
        self.driver.get(data.urban_routes_url)
        page = UrbanRoutesPage(self.driver)
        page.set_route(data.address_from, data.address_to)
        return page

    def _open_with_comfort(self):
        page = self._open_with_route()
        page.call_taxi()
        page.select_comfort()
        return page

    def test_1_set_route(self):
        page = self._open_with_route()

        assert page.get_from() == data.address_from
        assert page.get_to() == data.address_to

    def test_2_select_comfort(self):
        page = self._open_with_comfort()

        assert page.get_active_tariff() == "Comfort"

    def test_3_set_phone_number(self):
        page = self._open_with_comfort()

        page.set_phone_number(data.phone_number)

        assert page.get_saved_phone() == data.phone_number

    def test_4_add_card(self):
        page = self._open_with_comfort()

        page.add_card(data.card_number, data.card_code)

        assert page.get_payment_method() == "Tarjeta"

    def test_5_set_driver_message(self):
        page = self._open_with_comfort()

        page.set_driver_message(data.message_for_driver)

        assert page.get_driver_message() == data.message_for_driver

    def test_6_order_blanket_and_tissues(self):
        page = self._open_with_comfort()

        page.order_blanket_and_tissues()

        assert page.is_blanket_selected() is True

    def test_7_add_ice_cream(self):
        page = self._open_with_comfort()

        page.add_ice_cream()

        assert page.get_ice_cream_count() == "2"

    def test_8_order_taxi(self):
        page = self._open_with_comfort()
        page.set_phone_number(data.phone_number)
        page.add_card(data.card_number, data.card_code)
        page.set_driver_message(data.message_for_driver)

        page.order_taxi()

        assert page.get_search_modal_title() == "Buscar automóvil"

    def test_9_wait_driver_info(self):
        page = self._open_with_comfort()
        page.set_phone_number(data.phone_number)
        page.add_card(data.card_number, data.card_code)
        page.set_driver_message(data.message_for_driver)
        page.order_taxi()

        page.wait_driver_info()

        assert self.driver.find_element(*page.driver_info).is_displayed()

    @classmethod
    def teardown_class(cls):
        cls.driver.quit()
