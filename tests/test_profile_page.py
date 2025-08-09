import allure
from pages.login_page import LoginPage

class TestProfilePage:

    @allure.title('Вход в личный кабинет')
    @allure.description('Авторизация пользователя и открытие личного кабинета')
    def test_profile_cabinet_open_true(self, authorised_profile):
        assert authorised_profile.is_profile_page_opened()

    @allure.title('История заказов в профиле пользователя')
    @allure.description('Открыть профиль пользователя и зайти в историю')
    def test_profile_open_history_true(self, authorised_profile):
        authorised_profile.click_order_history_tab()
        assert authorised_profile.is_history_tab_active() is True

    @allure.title('Выход из профиля')
    @allure.description('Выйти из профиля и попасть в окно авторизации')
    def test_quit_from_profile(self, driver, authorised_profile):
        authorised_profile.click_logout_button()
        login_page = LoginPage(driver)
        assert login_page.login_form_visible()
         