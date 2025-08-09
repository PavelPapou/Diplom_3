import allure
from pages.base_page import BasePage
from locators.locators import LoginPageLocators, ResetPasswordPageLocators
from data import AUTHORISED_PROFILE_EMAIL, AUTHORISED_PROFILE_PASSWORD, LOGIN_URL

class LoginPage(BasePage):

    def __init__(self, driver):
        self.driver = driver

    @allure.step("Проверить отображение формы для входа на сайт")
    def login_form_visible(self):
        return self.is_element_visible(LoginPageLocators.ENTER_FORM)

    @allure.step("Нажать на кнопку Войти")
    def click_login_button(self):
        self.click_on_element_js(LoginPageLocators.LOGIN_BUTTON)

    @allure.step("Авторизовать пользователя с тестовыми данными")
    def authorised_profile(self):
        self.navigate_to(LOGIN_URL)
        self.login_form_visible()
        self.set_text_in_element(LoginPageLocators.EMAIL_INPUT, AUTHORISED_PROFILE_EMAIL)
        self.set_text_in_element(LoginPageLocators.PASSWORD_INPUT, AUTHORISED_PROFILE_PASSWORD)
        self.click_login_button()
        return LoginPage(self.driver)        

    @allure.step("Нажать на кнопку восстановить пароль")
    def click_restore_password_button(self):
        self.click_on_element(LoginPageLocators.RESTORE_PASSWORD_LINK)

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
        self.click_on_element(ResetPasswordPageLocators.SHOW_PASSWORD_BUTTON)
        return self.is_element_visible(ResetPasswordPageLocators.PWD_FIELD_HIGHLIGHTED)