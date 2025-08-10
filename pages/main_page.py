import allure
from pages.base_page import BasePage
from locators.locators import MainPageLocators

class MainPage(BasePage):

    def __init__(self, driver):
        self.driver = driver

    @allure.step("Нажать на кнопку Конструктор")
    def click_constructor_button(self):
        self.find_element(MainPageLocators.CONSTRUCT_BUTTON)
        self.click_on_element(MainPageLocators.CONSTRUCT_BUTTON)

    @allure.step("Нажать на кнопку Лента Заказов")
    def click_order_button(self):
        self.click_on_element(MainPageLocators.ORDER_FEED_BUTTON)

    @allure.step("Нажать на кнопку Личный Кабинет")
    def click_personal_account_button(self):
        self.click_on_element(MainPageLocators.PERSONAL_ACCOUNT_BUTTON)
    
    @allure.step("Проверить видимость секции Булки")
    def is_bun_sector_visible(self):
        return self.is_element_visible(MainPageLocators.BURGER_SECTOR)

    @allure.step("Нажать на кнопку Войти в аккаунт")
    def click_login_button(self):
        self.click_on_element(MainPageLocators.PERSONAL_ACCOUNT_BUTTON)

    @allure.step("Открыть детали ингредиента")
    def open_ingredient_details(self):
        self.click_on_element(MainPageLocators.INGR_R2D3_BUN)

    @allure.step("Проверить открытие окна с деталями ингредиента")
    def ingredient_details_opened(self):
        self.wait_element_visible(MainPageLocators.INGR_DETAILS)
        return self.is_element_visible(MainPageLocators.INGR_DETAILS)

    @allure.step("Закрыть детали ингредиента")
    def close_ingredient_details(self):
        self.press_esc()

    @allure.step("Получить текст из счетчика ингредиентов")
    def get_ingredient_counter(self):
        return self.get_text_from_element(MainPageLocators.INGR_COUNTER)

    @allure.step("Перетащить ингредиент в заказ")
    def drag_and_drop_bun_to_order(self):
        self.drag_and_drop_ingr()

    @allure.step("Нажать на кнопку Оформить заказ")
    def click_make_order_button(self):
        self.click_on_element(MainPageLocators.MAKE_ORDER_BUTTON)

    @allure.step("Проверить наличие номера заказа")
    def order_number_visible(self):
        return self.is_element_visible(MainPageLocators.ORDER_NUMBER)
    
    @allure.step("Получить номер заказа")
    def get_order_number(self):
        self.wait_until_condition(
            lambda d: d.find_element(*MainPageLocators.GENERATE_ORDER_NUMBER).text != "9999")
        return self.get_text_from_element(MainPageLocators.ORDER_NUMBER)
    
    @allure.step("Закрыть окно с номером заказа")
    def close_order_number(self):
        self.wait_until_condition(
            lambda d: d.find_element(*MainPageLocators.GENERATE_ORDER_NUMBER).text != "9999")
        self.click_on_element_js(MainPageLocators.CLOSE_ORDER_NUMBER_BUTTON)

    @allure.step("Оформить заказ и получить номер заказа")
    def make_order(self):
        self.is_bun_sector_visible()
        self.drag_and_drop_bun_to_order()
        self.click_make_order_button()
        self.get_order_number()
        self.close_order_number()

    @allure.step("Перетащить ингредиент в конструктор")
    def drag_and_drop_ingr(self):
        self.drag_and_drop(
            MainPageLocators.INGR_R2D3_BUN,
            MainPageLocators.ORDER_TARGET_TOP
        )
        self.wait_until_condition(
            lambda d: self.get_ingr_counter() > 0
        )

    @allure.step("Получить счетчик ингредиентов")
    def get_ingr_counter(self):
        counter_text = self.get_text_from_element(MainPageLocators.INGR_COUNTER)
        return int(counter_text) if counter_text else 0