import pytest
from selenium import webdriver
from data import BASE_URL
from pages.main_page import MainPage
from pages.login_page import LoginPage
from pages.profile_page import ProfilePage


@pytest.fixture(params=["chrome", "firefox"])
def driver(request):
    if request.param == "chrome":
        options = webdriver.ChromeOptions()
        driver = webdriver.Chrome(options=options)
        driver.get(BASE_URL)
    else:
        options = webdriver.FirefoxOptions()
        driver = webdriver.Firefox(options=options)
        driver.get(BASE_URL)

    yield driver
    driver.quit()

@pytest.fixture
def authorised_profile(driver):
    main_page = MainPage(driver)
    main_page.click_login_button()
    LoginPage(driver).authorised_profile()
    main_page.is_bun_sector_visible()
    main_page.click_personal_account_button()
    profile = ProfilePage(driver)
    profile.is_profile_page_opened()
    return profile

