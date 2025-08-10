import allure
from pages.base_page import BasePage
from locators.locators import ProfilePageLocators

class ProfilePage(BasePage):

    def __init__(self, driver):
        self.driver = driver

    @allure.step("Проверить, что открыта страница профиля")
    def is_profile_page_opened(self):
        return self.find_element_with_wait(ProfilePageLocators.PROFILE_PAGE_HEADER)
    
    @allure.step("Кликнуть на кнопку История заказов")
    def click_order_history_tab(self):
        self.click_on_element(ProfilePageLocators.ORDER_HISTORY_TAB)
        self.is_element_visible(ProfilePageLocators.HISTORY_ORDER)

    @allure.step("Проверить, что кнопка История заказов активна")
    def is_history_tab_active(self):
        cls = self.find_element_with_wait(ProfilePageLocators.ORDER_HISTORY_TAB).get_attribute("class")
        return "Account_link_active" in cls

    @allure.step("Кликнуть на кнопку Выход")
    def click_logout_button(self):
        self.click_on_element(ProfilePageLocators.LOGOUT_BUTTON)

    @allure.step("Проверка, отображается ли заказ по номеру")
    def is_order_in_history(self, order_number):
        locator = ProfilePageLocators.ORDER_NUMBER_ITEM(order_number)
        return self.is_element_visible(locator)

