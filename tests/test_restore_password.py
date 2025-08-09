import allure
from pages.main_page import MainPage
from pages.login_page import LoginPage

class TestRestorePassword:

    @allure.title('Переход на страницу восстановления пароля по кнопке «Восстановить пароль»')
    @allure.description('Открытие страницы восстановления пароля')
    def test_(self, driver):
        main_page = MainPage(driver)
        main_page.click_login_button()
        login_page = LoginPage(driver)
        login_page.click_restore_password_button()
        assert login_page.reset_password_form_visible()

    @allure.title('Ввод почты и клик по кнопке «Восстановить»,')
    @allure.description('Открыть страницу восстановления пароля, ввести почту и кликнуть по кнопке «Восстановить»')
    def test_enter_email_and_click_restore_true(self, driver):
        main_page = MainPage(driver)
        main_page.click_login_button()
        login_page = LoginPage(driver)
        login_page.click_restore_password_button()
        login_page.enter_email_in_reset_password("test@test")
        login_page.click_reset_password_button()
        assert login_page.new_password_form_visible()

    @allure.title('Клик по кнопке показать/скрыть пароль делает поле активным — подсвечивает его')
    @allure.description('Поле ввода пароля становится активным при клике по кнопке показать/скрыть пароль')
    def test_show_password_in_restore(self, driver):
        main_page = MainPage(driver)
        main_page.click_login_button()
        login_page = LoginPage(driver)
        login_page.click_restore_password_button()
        login_page.enter_email_in_reset_password("test@test")
        login_page.click_reset_password_button()
        login_page.new_password_form_visible()
        expected_result = login_page.check_pwd_field_behaviour()
        assert expected_result is True