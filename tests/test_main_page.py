import allure
from pages.main_page import MainPage
from pages.login_page import LoginPage
from pages.feed_page import FeedPage


class TestMainPage:

    @allure.title('Проверка перехода на страницу Конструктора')
    @allure.description('Переходим на страницу Конструктора по нажатию на кнопку')
    def test_user_redirects_to_constructor_page_true(self, driver):
        main_page = MainPage(driver)
        main_page.click_constructor_button()
        assert main_page.is_bun_sector_visible()

    @allure.title('Проверка перехода на страницу Лента Заказов')
    @allure.description('Переходим на страницу Лента Заказов по нажатию на кнопку')
    def test_user_redirects_to_orders_feed_page_true(self, driver):
        main_page = MainPage(driver)
        main_page.click_order_button()
        feed_page = FeedPage(driver)
        assert feed_page.is_orders_page_opened()

    @allure.title('Если кликнуть на ингредиент, появится всплывающее окно с деталями')
    @allure.description('Открываем детали ингредиента по нажатию на него')
    def test_ingredient_windows_open_true(self, driver):
        main_page = MainPage(driver)
        main_page.open_ingredient_details()
        assert main_page.ingredient_details_opened()

    @allure.title('Окно с ингредиентами закрывается при нажатии на кнопку закрытия')
    @allure.description('Закрываем окно с деталями ингредиента по нажатию на кнопку закрытия')
    def test_ingredient_windows_close_true(self, driver):
        main_page = MainPage(driver)
        main_page.open_ingredient_details()
        main_page.close_ingredient_details()
        assert not main_page.close_ingredient_details() 

    @allure.title('При добавлении ингредиента в заказ счётчик этого ингредиента увеличивается')
    @allure.description('Проверяем, что счётчик ингредиентов увеличивается после добавления в заказ')
    def test_ingredient_counter_raise_after_add_true(self, driver):
        main_page = MainPage(driver)
        initial_counter = main_page.get_ingredient_counter()
        main_page.drag_and_drop_bun_to_order()
        updated_counter = main_page.get_ingredient_counter()
        assert updated_counter > initial_counter


    @allure.title('Залогиненный пользователь может оформить заказ.')
    @allure.description('Залогиненный пользователь перетаскивает булку в заказ и нажимает кнопку Оформить заказ')
    def test_user_can_make_order_true(self, driver):
        main_page = MainPage(driver)
        main_page.click_login_button()
        LoginPage(driver).authorised_profile()
        assert main_page.is_bun_sector_visible()
        main_page.drag_and_drop_bun_to_order()
        main_page.click_make_order_button()
        assert main_page.order_number_visible() is True