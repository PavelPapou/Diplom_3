import allure
from pages.base_page import BasePage
from locators.locators import FeedPageLocators
from locators.locators import ProfilePageLocators
from data import FEED_URL

class FeedPage(BasePage):

    def __init__(self, driver):
        self.driver = driver

    @allure.step("Открыть страницу ленты заказов")
    def open_feed_page(self):
        self.navigate_to(FEED_URL)
        self.is_element_visible(FeedPageLocators.FEED_TITLE)

    @allure.step("Проверить, что открыта страница Ленты Заказов")
    def is_orders_page_opened(self):
        return self.is_element_visible(FeedPageLocators.TODAY_COMPLETED_COUNTER)
    
    @allure.step("Кликнуть на последний заказ")
    def click_last_order(self):
        self.click_on_element(FeedPageLocators.LAST_ORDER)

    @allure.step("Проверить, что окно с деталями заказа открыто")
    def order_details_opened(self):
        return self.is_element_visible(FeedPageLocators.ORDER_DETAILS)

    @allure.step("Получить счетчик общего количества заказов")
    def get_total_orders_counter(self):
        counter_text = self.get_text_from_element(FeedPageLocators.TOTAL_ORDERS_COUNTER)
        return int(counter_text) if counter_text else 0

    @allure.step("Получить счетчик выполненных сегодня заказов")
    def get_today_completed_counter(self):
        counter_text = self.get_text_from_element(FeedPageLocators.TODAY_COMPLETED_COUNTER)
        return int(counter_text) if counter_text else 0

    @allure.step("Получить ID заказа из деталей")
    def id_order_details(self):
        return self.get_text_from_element(FeedPageLocators.ORDER_ID)

    @allure.step("Проверить, что заказ в процессе выполнения")
    def is_order_in_progress(self, order_id):
        clean_id = ''.join(filter(str.isdigit, order_id))
        formatted_id = f"{int(clean_id):07d}"

        in_progress_locator = (
            FeedPageLocators.ORDERS_READY[0],
            FeedPageLocators.ORDERS_READY[1].format(formatted_id)
        )
        return self.is_element_visible(in_progress_locator)
    
    @allure.step("Открыть страницы истории заказов профиля на кнопку Личный Кабинет")
    def open_profile_history_list(self):
        self.click_on_element(FeedPageLocators.PERSONAL_ACCOUNT_BUTTON)
        self.click_on_element(ProfilePageLocators.ORDER_HISTORY_TAB)
        self.is_element_visible(ProfilePageLocators.HISTORY_ORDER)
    
    @allure.step("Ждём обновление счетчика")
    def wait_until_counter_update (self, initial_count):
        self.wait_until_condition((lambda d: FeedPage(d).get_total_orders_counter() > initial_count))