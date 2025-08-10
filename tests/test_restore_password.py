import allure
from pages.main_page import MainPage
from pages.login_page import LoginPage
from pages.reset_password_page import ResetPasswordPage

class TestRestorePassword:

    @allure.title('Переход на страницу восстановления пароля по кнопке «Восстановить пароль»')
    @allure.description('Открытие страницы восстановления пароля')
    def test_open_restore_page(self, driver):
        MainPage(driver).click_login_button()
        LoginPage(driver).click_restore_password_button()
        reset_password = ResetPasswordPage(driver)
        assert reset_password.reset_password_form_visible()

    @allure.title('Ввод почты и клик по кнопке «Восстановить»,')
    @allure.description('Открыть страницу восстановления пароля, ввести почту и кликнуть по кнопке «Восстановить»')
    def test_enter_email_and_click_restore_true(self, driver):
        MainPage(driver).click_login_button()
        LoginPage(driver).click_restore_password_button()
        reset_password = ResetPasswordPage(driver)
        reset_password.enter_email_in_reset_password("test@test")
        reset_password.click_reset_password_button()
        assert reset_password.new_password_form_visible()

    @allure.title('Клик по кнопке показать/скрыть пароль делает поле активным — подсвечивает его')
    @allure.description('Поле ввода пароля становится активным при клике по кнопке показать/скрыть пароль')
    def test_show_password_in_restore(self, driver):
        MainPage(driver).click_login_button()
        LoginPage(driver).click_restore_password_button()
        reset_password = ResetPasswordPage(driver)
        reset_password.enter_email_in_reset_password("test@test")
        reset_password.click_reset_password_button()
        reset_password.new_password_form_visible()
        expected_result = reset_password.check_pwd_field_behaviour()
        assert expected_result is True