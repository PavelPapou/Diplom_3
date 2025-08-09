from selenium.webdriver.common.action_chains import ActionChains
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.keys import Keys
from selenium.common.exceptions import TimeoutException


import allure

from locators.locators import MainPageLocators


class BasePage():

    def __init__(self, driver):
        self.driver = driver

    @allure.step("Найти элемент на странице")
    def find_element(self, locator):
        self.driver.find_element(*locator)

    def wait_element_visible(self, locator):
        return WebDriverWait(self.driver, 10).until(EC.visibility_of_element_located(locator))

    @allure.step("Кликнуть на элемент")
    def click_on_element_js(self, locator, timeout=10):
        element = WebDriverWait(self.driver, timeout).until(EC.presence_of_element_located(locator))
        self.driver.execute_script("arguments[0].click();", element)

    @allure.step("Кликнуть на элемент")
    def click_on_element(self, locator):
        WebDriverWait(self.driver, 10).until(EC.element_to_be_clickable(locator))
        WebDriverWait(self.driver, 10).until(EC.element_to_be_clickable(locator)).click()

    @allure.step("Проверить видимость элемента")
    def is_element_visible(self, locator, timeout=25):
        try:
            WebDriverWait(self.driver, timeout).until(
                EC.visibility_of_element_located(locator))
            return True
        except TimeoutException:
            return False
        
    @allure.step("Совершить переход на страницу")
    def navigate_to(self, url):
        self.driver.get(url)
        WebDriverWait(self.driver, 2).until(EC.url_to_be(url))

    @allure.step("Получить текст из элемента")
    def get_text_from_element(self, locator):
        try:
            element = WebDriverWait(self.driver, 10).until(EC.visibility_of_element_located(locator)        )
            return element.text
        except Exception:
            return None
    
    @allure.step("Установить текст в элемент")
    def set_text_in_element(self, locator, text):
        self.driver.find_element(*locator).clear()
        self.driver.find_element(*locator).send_keys(text)

    @allure.step("Перетащить ингредиент в конструктор")
    def drag_and_drop_ingr(self):
        self.drag_and_drop(
            MainPageLocators.INGR_R2D3_BUN,
            MainPageLocators.ORDER_TARGET_TOP
        )
        self.wait_until_condition(
            lambda d: self.get_ingr_counter() > 0
        )
    
    @allure.step("Перетащить элемент на элемент")
    def drag_and_drop(self, source_locator, target_locator, timeout=5):
        element_from = self.find_element_with_wait(source_locator, timeout)
        element_to = self.find_element_with_wait(target_locator, timeout)
        self.driver.execute_script("""
            var source = arguments[0];
            var target = arguments[1];
            var evt = document.createEvent("DragEvent");
            evt.initMouseEvent("dragstart", true, true, window, 0, 0, 0, 0, 0, false, false, false, false, 0, null);
            source.dispatchEvent(evt);
            evt = document.createEvent("DragEvent");
            evt.initMouseEvent("dragenter", true, true, window, 0, 0, 0, 0, 0, false, false, false, false, 0, null);
            target.dispatchEvent(evt);
            evt = document.createEvent("DragEvent");
            evt.initMouseEvent("dragover", true, true, window, 0, 0, 0, 0, 0, false, false, false, false, 0, null);
            target.dispatchEvent(evt);
            evt = document.createEvent("DragEvent");
            evt.initMouseEvent("drop", true, true, window, 0, 0, 0, 0, 0, false, false, false, false, 0, null);
            target.dispatchEvent(evt);
            evt = document.createEvent("DragEvent");
            evt.initMouseEvent("dragend", true, true, window, 0, 0, 0, 0, 0, false, false, false, false, 0, null);
            source.dispatchEvent(evt);
        """, element_from, element_to)
        
    @allure.step("Ожидать выполнения условия")
    def wait_until_condition(self, condition, timeout=15):
        WebDriverWait(self.driver, timeout).until(condition)

    @allure.step("Получить счетчик ингредиентов")
    def get_ingr_counter(self):
        counter_text = self.get_text_from_element(MainPageLocators.INGR_COUNTER)
        return int(counter_text) if counter_text else 0
    
    @allure.step("Найти элемент с ожиданием его видимости")
    def find_element_with_wait(self, locator, timeout=10):
        return WebDriverWait(self.driver, timeout).until(
            EC.visibility_of_element_located(locator)
        )

    @allure.step('Закрывает всплывающее окно нажатием ESC')
    def press_esc(self):
        action = ActionChains(self.driver)
        action.send_keys(Keys.ESCAPE).perform()