from pages.main_page import MainPage
from pages.login_page import LoginPage

def authorised_profile_make_order(driver):
        main_page = MainPage(driver)
        LoginPage(driver).authorised_profile()
        main_page.is_bun_sector_visible()
        main_page.drag_and_drop_bun_to_order()
        main_page.click_make_order_button()
        main_page.get_order_number()
        main_page.close_order_number()