import allure
from pages.login_page import LoginPage
from pages.profile_page import ProfilePage
from pages.feed_page import FeedPage
from pages.main_page import MainPage

class TestFeedPage:

    @allure.title('Открытие окна с деталями заказа в ленте заказов')
    @allure.description('Открыть окно с деталями заказа по клику на заказ в ленте')
    def test_open_order_details(self, driver):
        driver = FeedPage(driver)
        driver.open_feed_page()
        driver.is_orders_page_opened()
        driver.click_last_order()
        assert driver.order_details_opened()
    
    @allure.title('Проверка счетчика общего количества заказов')
    @allure.description('Проверяем, что счетчик общего количества заказов увеличивается после создания заказа')
    def test_total_orders_counter(self, driver):
        order_feed_page = FeedPage(driver)
        with allure.step('Получаем начальное значение счетчика'):
            order_feed_page.open_feed_page()
            initial_count = order_feed_page.get_total_orders_counter()
        with allure.step('Авторизируемся и создаем новый заказ'):
            LoginPage(driver).authorised_profile()
            MainPage(driver).make_order()
        with allure.step('Проверяем увеличение счетчика'):
            order_feed_page.open_feed_page()
            order_feed_page.wait_until_counter_update(initial_count)
            updated_count = order_feed_page.get_total_orders_counter()
            assert updated_count > initial_count

    @allure.title('Проверка счетчика заказов за день')
    @allure.description('Проверяем, что счетчик заказов за день увеличивается после создания заказа')
    def test_today_orders_counter(self, driver):
        order_feed_page = FeedPage(driver)
        with allure.step('Получаем начальное значение счетчика'):
            order_feed_page.open_feed_page()
            initial_count = order_feed_page.get_today_completed_counter()
        with allure.step('Авторизируемся и создаем новый заказ'):
            LoginPage(driver).authorised_profile()
            MainPage(driver).make_order()
        with allure.step('Проверяем увеличение счетчика'):
            order_feed_page.open_feed_page()
            order_feed_page.wait_until_counter_update(initial_count)
            updated_count = order_feed_page.get_today_completed_counter()
            assert updated_count > initial_count

    @allure.title('Отображения номера заказа «В работе»')
    @allure.description('После создания заказа и получения его номера проверяем, что он отображается в ленте заказов как «В работе»')
    def test_order_in_work(self, driver):
        order_feed_page = FeedPage(driver)
        with allure.step('Авторизируемся и создаем новый заказ'):
            LoginPage(driver).authorised_profile()
            MainPage(driver).make_order()
        order_id = order_feed_page.id_order_details()
        order_feed_page.open_feed_page()
        assert order_feed_page.is_order_in_progress(order_id)

    @allure.title('Заказы пользователя из раздела «История заказов» отображаются на странице «Лента заказов»')
    @allure.description('Проверяем, что заказы пользователя из раздела «История заказов» отображаются на странице «Лента заказов»')
    def test_orders_from_history(self, driver):
        order_feed_page = FeedPage(driver)
        with allure.step('Авторизируемся и создаем новый заказ'):
            LoginPage(driver).authorised_profile()
            MainPage(driver).make_order()
        order_id = order_feed_page.id_order_details()
        order_feed_page.open_feed_page()
        order_feed_page.is_order_in_progress(order_id)
        order_feed_page.open_profile_history_list()
        profile_page = ProfilePage(driver)
        profile_page.click_order_history_tab()
        assert profile_page.is_order_in_history(order_id)
        