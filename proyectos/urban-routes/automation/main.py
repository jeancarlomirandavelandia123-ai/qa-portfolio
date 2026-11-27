import data
from selenium import webdriver
from selenium.webdriver import Keys
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions
from selenium.webdriver.support.wait import WebDriverWait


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
    from_field = (By.ID, 'from')
    to_field = (By.ID, 'to')
    comfort_card = (
        By.XPATH,
        "//div[contains(concat(' ', normalize-space(@class), ' '), ' tcard ')][.//div[@class='tcard-title' and normalize-space()='Comfort']]"
    )
    order_taxi_button = (
        By.XPATH,
        "//button[@type='button' and normalize-space()='Pedir un taxi']"
    )
    phone_input = (By.ID, 'phone')
    phone_next_button = (
        By.CSS_SELECTOR,
        ".number-picker .section.active button[type='submit']"
    )
    phone_code_input = (
        By.CSS_SELECTOR,
        ".number-picker .section.active input#code"
    )
    phone_confirm_button = (
        By.XPATH,
        "//div[contains(@class, 'number-picker')]//div[@class='section active']//button[@type='submit' and normalize-space()='Confirmar']"
    )
    phone_open_button = (
        By.XPATH,
        "//div[contains(@class, 'np-button')][./div[@class='np-text' and normalize-space()='Número de teléfono']]"
    )
    card_number_input = (By.ID, "number")
    card_code_input = (
        By.CSS_SELECTOR,
        ".payment-picker.open input#code.card-input"
    )
    card_add_button = (
        By.CSS_SELECTOR,
        ".payment-picker.open .pp-buttons button[type='submit']"
    )
    add_card_option = (
        By.XPATH,
        "//div[contains(@class, 'pp-row')][.//div[@class='pp-title' and normalize-space()='Agregar tarjeta']]"
    )
    payment_method_button = (
        By.XPATH,
        "//div[contains(@class, 'pp-button')][.//div[@class='pp-text' and normalize-space()='Método de pago']]"
    )
    message_input = (By.ID, "comment")
    blanket_switch = (
        By.XPATH,
        "//div[@class='r-sw-container'][.//div[@class='r-sw-label' "
        "and normalize-space()='Manta y pañuelos']]"
        "//span[contains(@class, 'slider')]"
    )

    blanket_checkbox = (
        By.XPATH,
        "//div[@class='r-sw-container'][.//div[@class='r-sw-label' "
        "and normalize-space()='Manta y pañuelos']]"
        "//input[@type='checkbox']"
    )

    ice_cream_plus = (
        By.XPATH,
        "//div[contains(@class, 'r-type-counter')]"
        "[.//div[@class='r-counter-label' and normalize-space()='Helado']]"
        "//div[contains(@class, 'counter-plus')]"
    )

    ice_cream_counter = (
        By.XPATH,
        "//div[contains(@class, 'r-type-counter')]"
        "[.//div[@class='r-counter-label' and normalize-space()='Helado']]"
        "//div[contains(@class, 'counter-value')]"
    )

    driver_info_title = (
        By.CSS_SELECTOR,
        ".order.show .order-header-title"
    )

    taxi_search_title = (
        By.XPATH,
        "//*[normalize-space(text())='Buscar automóvil']"
    )

    taxi_request_button = (
        By.XPATH,
        "//button[starts-with(normalize-space(.), 'Pedir un taxi') "
        "and contains(normalize-space(.), 'El recorrido')]"
    )

    def __init__(self, driver):
        self.driver = driver

    def set_from(self, from_address):
        WebDriverWait(self.driver, 15).until(
            expected_conditions.visibility_of_element_located(self.from_field)
        ).send_keys(from_address)

    def set_to(self, to_address):
        WebDriverWait(self.driver, 15).until(
            expected_conditions.visibility_of_element_located(self.to_field)
        ).send_keys(to_address)

    def set_route(self, from_address, to_address):
        self.set_from(from_address)
        self.set_to(to_address)

    def open_taxi_tariffs(self):
        WebDriverWait(self.driver, 15).until(
            expected_conditions.element_to_be_clickable(self.order_taxi_button)
        ).click()

    def select_comfort(self):
        WebDriverWait(self.driver, 15).until(
            expected_conditions.element_to_be_clickable(self.comfort_card)
        ).click()

    def set_phone(self, phone_number):
        phone_number = phone_number.replace(" ", "")

        WebDriverWait(self.driver, 15).until(
            expected_conditions.visibility_of_element_located(self.phone_input)
        ).send_keys(phone_number)

    def click_phone_next(self):
        WebDriverWait(self.driver, 15).until(
            expected_conditions.element_to_be_clickable(self.phone_next_button)
        ).click()

    def set_phone_code(self, code):
        WebDriverWait(self.driver, 15).until(
            expected_conditions.visibility_of_element_located(self.phone_code_input)
        ).send_keys(code)

    def open_phone_form(self):
        WebDriverWait(self.driver, 15).until(
            expected_conditions.element_to_be_clickable(self.phone_open_button)
        ).click()

    def click_phone_confirm(self):
        WebDriverWait(self.driver, 15).until(
            expected_conditions.element_to_be_clickable(
                self.phone_confirm_button
            )
        ).click()

    def is_comfort_selected(self):
        comfort = self.driver.find_element(*self.comfort_card)
        return "active" in comfort.get_attribute("class").split()

    def set_card_number(self, card_number):
        WebDriverWait(self.driver, 15).until(
            expected_conditions.visibility_of_element_located(
                self.card_number_input
            )
        ).send_keys(card_number)

    def set_card_code(self, card_code):
        code_input = WebDriverWait(self.driver, 15).until(
            expected_conditions.visibility_of_element_located(
                self.card_code_input
            )
        )
        code_input.send_keys(card_code)
        code_input.send_keys(Keys.TAB)

    def click_add_card(self):
        WebDriverWait(self.driver, 15).until(
            expected_conditions.element_to_be_clickable(
                self.card_add_button
            )
        ).click()

    def open_add_card_form(self):
        option = WebDriverWait(self.driver, 15).until(
            expected_conditions.element_to_be_clickable(
                self.add_card_option
            )
        )

        option.click()

        WebDriverWait(self.driver, 15).until(
            expected_conditions.visibility_of_element_located(
                self.card_number_input
            )
        )

    def open_payment_method(self):
        WebDriverWait(self.driver, 15).until(
            expected_conditions.element_to_be_clickable(
                self.payment_method_button
            )
        ).click()

    def close_payment_modal(self):
        WebDriverWait(self.driver, 15).until(
            expected_conditions.element_to_be_clickable(
                (
                    By.CSS_SELECTOR,
                    ".payment-picker.open .section.active .section-close"
                )
            )
        ).click()

        WebDriverWait(self.driver, 15).until(
            expected_conditions.invisibility_of_element_located(
                (By.CSS_SELECTOR, ".payment-picker.open")
            )
        )

    def set_message_for_driver(self, message):
        WebDriverWait(self.driver, 15).until(
            expected_conditions.visibility_of_element_located(
                self.message_input
            )
        ).send_keys(message)

    def get_message_for_driver(self):
        return WebDriverWait(self.driver, 15).until(
            expected_conditions.visibility_of_element_located(
                self.message_input
            )
        ).get_property("value")

    def request_blanket_and_tissues(self):
        checkbox = WebDriverWait(self.driver, 15).until(
            expected_conditions.presence_of_element_located(
                self.blanket_checkbox
            )
        )

        if not checkbox.is_selected():
            WebDriverWait(self.driver, 15).until(
                expected_conditions.element_to_be_clickable(
                    self.blanket_switch
                )
            ).click()

    def is_blanket_and_tissues_selected(self):
        checkbox = WebDriverWait(self.driver, 15).until(
            expected_conditions.presence_of_element_located(
                self.blanket_checkbox
            )
        )

        return checkbox.is_selected()

    def add_two_ice_creams(self):
        for _ in range(2):
            WebDriverWait(self.driver, 15).until(
                expected_conditions.element_to_be_clickable(
                    self.ice_cream_plus
                )
            ).click()

    def get_ice_cream_count(self):
        counter = WebDriverWait(self.driver, 15).until(
            expected_conditions.visibility_of_element_located(
                self.ice_cream_counter
            )
        )

        return int(counter.text)

    def wait_for_driver_information(self):
        return WebDriverWait(self.driver, 60).until(
            expected_conditions.text_to_be_present_in_element(
                self.driver_info_title,
                "El conductor llegará"
            )
        )

    def wait_for_taxi_search(self):
        return WebDriverWait(self.driver, 15).until(
            expected_conditions.visibility_of_element_located(
                self.taxi_search_title
            )
        ).is_displayed()

    def request_taxi(self):
        WebDriverWait(self.driver, 15).until(
            expected_conditions.element_to_be_clickable(
                self.taxi_request_button
            )
        ).click()

    def get_from(self):
        return self.driver.find_element(*self.from_field).get_property('value')

    def get_to(self):
        return self.driver.find_element(*self.to_field).get_property('value')



class TestUrbanRoutes:

    driver = None

    @classmethod
    def setup_class(cls):
        data.validate_configuration()
        options = webdriver.ChromeOptions()
        options.set_capability("goog:loggingPrefs", {"performance": "ALL"})
        cls.driver = webdriver.Chrome(options=options)

    def test_set_route(self):
        self.driver.get(data.urban_routes_url)
        routes_page = UrbanRoutesPage(self.driver)
        address_from = data.address_from
        address_to = data.address_to
        routes_page.set_route(address_from, address_to)
        assert routes_page.get_from() == address_from
        assert routes_page.get_to() == address_to

    def test_select_comfort(self):
        self.driver.get(data.urban_routes_url)
        routes_page = UrbanRoutesPage(self.driver)

        routes_page.set_route(data.address_from, data.address_to)
        routes_page.open_taxi_tariffs()
        routes_page.select_comfort()

        assert routes_page.is_comfort_selected(), "No se seleccionó la tarifa Comfort"

        assert routes_page.is_comfort_selected(), "No se seleccionó la tarifa Comfort"

    def test_set_phone(self):
        self.driver.get(data.urban_routes_url)
        routes_page = UrbanRoutesPage(self.driver)

        # Configurar el recorrido
        routes_page.set_route(data.address_from, data.address_to)

        # Seleccionar Comfort
        routes_page.open_taxi_tariffs()
        routes_page.select_comfort()

        # Introducir el teléfono
        routes_page.open_phone_form()
        routes_page.set_phone(data.phone_number)
        routes_page.click_phone_next()

        # Recuperar el código SMS
        phone_code = retrieve_phone_code(self.driver)

        # Confirmar el teléfono
        routes_page.set_phone_code(phone_code)
        routes_page.click_phone_confirm()

        # Comprobar que se cierre el formulario de confirmación
        assert WebDriverWait(self.driver, 15).until(
            expected_conditions.invisibility_of_element_located(
                (By.CSS_SELECTOR, ".number-picker.open")
            )
        ), "No se cerró el formulario de confirmación"

    def test_add_card(self):
        self.driver.get(data.urban_routes_url)
        routes_page = UrbanRoutesPage(self.driver)

        # Configurar las direcciones
        routes_page.set_route(data.address_from, data.address_to)

        # Seleccionar la tarifa Comfort
        routes_page.open_taxi_tariffs()
        routes_page.select_comfort()

        routes_page.open_payment_method()
        routes_page.open_add_card_form()

        # Introducir los datos de la tarjeta
        routes_page.set_card_number(data.card_number)
        routes_page.set_card_code(data.card_code)

        # Agregar la tarjeta
        routes_page.click_add_card()

        # Verificar que el método de pago sea Tarjeta
        assert WebDriverWait(self.driver, 15).until(
            expected_conditions.text_to_be_present_in_element(
                (By.CSS_SELECTOR, ".pp-button .pp-value"),
                "Tarjeta"
            )
        ), "La tarjeta no quedó seleccionada como método de pago"

    def test_message_for_driver(self):
        self.driver.get(data.urban_routes_url)
        routes_page = UrbanRoutesPage(self.driver)

        # Configurar las direcciones
        routes_page.set_route(data.address_from, data.address_to)

        # Seleccionar la tarifa Comfort
        routes_page.open_taxi_tariffs()
        routes_page.select_comfort()

        # Introducir el mensaje para el conductor
        routes_page.set_message_for_driver(data.message_for_driver)

        # Verificar que el mensaje se haya introducido correctamente
        assert routes_page.get_message_for_driver() == data.message_for_driver, \
            "El mensaje para el conductor no coincide con el esperado"

    def test_blanket_and_tissues(self):
        self.driver.get(data.urban_routes_url)
        routes_page = UrbanRoutesPage(self.driver)

        # Configurar las direcciones
        routes_page.set_route(data.address_from, data.address_to)

        # Seleccionar la tarifa Comfort
        routes_page.open_taxi_tariffs()
        routes_page.select_comfort()

        # Solicitar manta y pañuelos
        routes_page.request_blanket_and_tissues()

        # Verificar que la opción esté activada
        assert routes_page.is_blanket_and_tissues_selected(), \
            "La opción Manta y pañuelos no está activada"

    def test_two_ice_creams(self):
        self.driver.get(data.urban_routes_url)
        routes_page = UrbanRoutesPage(self.driver)

        # Configurar las direcciones
        routes_page.set_route(data.address_from, data.address_to)

        # Seleccionar la tarifa Comfort
        routes_page.open_taxi_tariffs()
        routes_page.select_comfort()

        # Solicitar dos helados
        routes_page.add_two_ice_creams()

        # Verificar que la cantidad de helados sea 2
        assert routes_page.get_ice_cream_count() == 2, \
            "La cantidad de helados no es igual a 2"

    def test_request_taxi(self):
        self.driver.get(data.urban_routes_url)
        routes_page = UrbanRoutesPage(self.driver)

        # Configurar las direcciones
        routes_page.set_route(data.address_from, data.address_to)

        # Seleccionar la tarifa Comfort
        routes_page.open_taxi_tariffs()
        routes_page.select_comfort()

        # Introducir el número de teléfono
        routes_page.open_phone_form()
        phone_number = data.phone_number.replace(" ", "")
        routes_page.set_phone(phone_number)
        routes_page.click_phone_next()

        # Recuperar e introducir el código SMS
        phone_code = retrieve_phone_code(self.driver)
        routes_page.set_phone_code(phone_code)
        routes_page.click_phone_confirm()

        # Solicitar el taxi
        routes_page.request_taxi()

        # Verificar que aparece el modal de búsqueda
        assert routes_page.wait_for_taxi_search(), \
            "No apareció el modal Buscar automóvil"

    def test_complete_taxi_order(self):
        # 1. Abrir Urban Routes
        self.driver.get(data.urban_routes_url)
        routes_page = UrbanRoutesPage(self.driver)

        # 2. Configurar las direcciones
        routes_page.set_route(data.address_from, data.address_to)

        assert routes_page.get_from() == data.address_from
        assert routes_page.get_to() == data.address_to

        # 3. Seleccionar Comfort
        routes_page.open_taxi_tariffs()
        routes_page.select_comfort()

        assert routes_page.is_comfort_selected(), \
            "No se seleccionó Comfort"

        # 4. Introducir el número de teléfono
        routes_page.open_phone_form()
        phone_number = data.phone_number.replace(" ", "")
        routes_page.set_phone(phone_number)
        routes_page.click_phone_next()

        # Recuperar el código SMS
        phone_code = retrieve_phone_code(self.driver)
        routes_page.set_phone_code(phone_code)
        routes_page.click_phone_confirm()

        assert WebDriverWait(self.driver, 15).until(
            expected_conditions.invisibility_of_element_located(
                (By.CSS_SELECTOR, ".number-picker.open")
            )
        ), "No se confirmó el teléfono"

        # 5. Agregar tarjeta de crédito
        routes_page.open_payment_method()
        routes_page.open_add_card_form()

        routes_page.set_card_number(data.card_number)
        routes_page.set_card_code(data.card_code)
        routes_page.click_add_card()

        assert WebDriverWait(self.driver, 15).until(
            expected_conditions.text_to_be_present_in_element(
                (By.CSS_SELECTOR, ".pp-button .pp-value"),
                "Tarjeta"
            )
        ), "La tarjeta no quedó seleccionada"

        # Cerrar el modal de pago antes de continuar
        routes_page.close_payment_modal()

        # 6. Escribir mensaje para el conductor
        routes_page.set_message_for_driver(data.message_for_driver)

        assert routes_page.get_message_for_driver() == data.message_for_driver, \
            "El mensaje del conductor no coincide"

        # 7. Solicitar manta y pañuelos
        routes_page.request_blanket_and_tissues()

        assert routes_page.is_blanket_and_tissues_selected(), \
            "No se activó Manta y pañuelos"

        # 8. Solicitar dos helados
        routes_page.add_two_ice_creams()

        assert routes_page.get_ice_cream_count() == 2, \
            "La cantidad de helados no es 2"

        # 9. Pedir el taxi
        routes_page.request_taxi()

        # 10. Comprobar el modal de búsqueda
        assert routes_page.wait_for_taxi_search(), \
            "No apareció el modal Buscar automóvil"


    @classmethod
    def teardown_class(cls):
        cls.driver.quit()
