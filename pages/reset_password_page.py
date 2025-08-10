import allure
from locators.locators import ResetPasswordPageLocators
from pages.base_page import BasePage
from data import AUTHORISED_PROFILE_EMAIL

class ResetPasswordPage(BasePage):

    def __init__(self, driver):
        self.driver = driver

    @allure.step("Проверить, что открылась форма восстановления пароля")
    def reset_password_form_visible(self):
        return self.is_element_visible(ResetPasswordPageLocators.PAGE_HEADER)

    @allure.step("Ввести email в поле восстановления пароля")
    def enter_email_in_reset_password(self, email):
        self.set_text_in_element(ResetPasswordPageLocators.EMAIL_INPUT, AUTHORISED_PROFILE_EMAIL)

    @allure.step("Нажать на кнопку восстановить пароль")
    def click_reset_password_button(self):
        self.click_on_element(ResetPasswordPageLocators.RESTORE_BUTTON)

    @allure.step("Проверить, что открылась страница ввода нового пароля")
    def new_password_form_visible(self):
        return self.find_element_with_wait(ResetPasswordPageLocators.RESET_PASSWORD_FORM)
        
    @allure.step('Проверяем подсветку поля ввода пароля')
    def check_pwd_field_behaviour(self):
        self.click_on_element_js(ResetPasswordPageLocators.SHOW_PASSWORD_BUTTON)
        return self.is_element_visible(ResetPasswordPageLocators.PWD_FIELD_HIGHLIGHTED)