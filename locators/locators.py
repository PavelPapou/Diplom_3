from selenium.webdriver.common.by import By


class MainPageLocators:
    CONSTRUCT_BUTTON = (By.XPATH, "//*[text()='Конструктор']")
    ORDER_FEED_BUTTON = (By.XPATH, "//*[(text()='Лента Заказов')]")
    PERSONAL_ACCOUNT_BUTTON = (By.XPATH, "//*[text()='Личный Кабинет']")

    BURGER_SECTOR = (By.XPATH, "//section[@class='BurgerIngredients_ingredients__1N8v2']")
    
    INGR_R2D3_BUN = (By.XPATH, "//img[@alt='Флюоресцентная булка R2-D3']")    
    INGR_COUNTER = (By.XPATH, "//p[@class='counter_counter__num__3nue1']")
    INGR_DETAILS = (By.XPATH, "//h2[@class='Modal_modal__title_modified__3Hjkd Modal_modal__title__2L34m text text_type_main-large pl-10']")

    ORDER_TARGET_TOP = (By.XPATH, "//img[@alt='Перетяните булочку сюда (верх)']")
    MAKE_ORDER_BUTTON = (By.XPATH, "//button[text()='Оформить заказ']")
    ORDER_NUMBER = (By.XPATH, "//h2[contains(@class, 'text_type_digits-large')]")
    GENERATE_ORDER_NUMBER = (By.XPATH, "//h2[contains(@class, 'Modal_modal__title_shadow__3ikwq Modal_modal__title__2L34m text text_type_digits-large mb-8')]")
    CLOSE_ORDER_NUMBER_BUTTON = (By.XPATH, "//button[@class='Modal_modal__close_modified__3V5XS Modal_modal__close__TnseK']")


class LoginPageLocators:
    ENTER_FORM = (By.XPATH, "//h2[text()='Вход']")
    EMAIL_INPUT= (By.XPATH, '//label[text()="Email"]/following::input')
    PASSWORD_INPUT = (By.XPATH, '//label[text()="Пароль"]/following::input')
    LOGIN_BUTTON = (By.XPATH, "//*[text() = 'Войти']")
    RESTORE_PASSWORD_LINK = (By.XPATH, "//a[contains(@href, 'forgot-password')]")

class ProfilePageLocators:
    PROFILE_PAGE_HEADER = (By.XPATH, "//*[text() = 'Профиль']")
    ORDER_HISTORY_TAB = (By.XPATH, "//*[text()='История заказов']")
    HISTORY_ORDER = (By.XPATH, "//*[@class='OrderHistory_profileList__374GU OrderHistory_list__KcLDB']")
    ORDER_NUMBER_ITEM = lambda order_number: (By.XPATH, f'//p[contains(text(), "{order_number.zfill(7)}")]')
    LOGOUT_BUTTON = (By.XPATH, "//*[text() = 'Выход']")


class FeedPageLocators:
    FEED_TITLE = (By.XPATH, "//p[text()='Лента Заказов']")
    PERSONAL_ACCOUNT_BUTTON = (By.XPATH, "//p[text()='Личный Кабинет']")
    ORDER_ID = (By.XPATH, "//h2[contains(@class, 'Modal_modal__title') and normalize-space(text())]")
    ORDER_DETAILS = (By.XPATH, "//div[@class='Modal_orderBox__1xWdi Modal_modal__contentBox__sCy8X p-10']")
    TOTAL_ORDERS_COUNTER = (By.XPATH, "//div[p[text()='Выполнено за все время:']]/p[contains(@class, 'OrderFeed_number__2MbrQ')]")
    TODAY_COMPLETED_COUNTER = (By.XPATH, "//div[p[text()='Выполнено за сегодня:']]/p[contains(@class, 'OrderFeed_number__2MbrQ')]")
    ORDERS_READY = (By.CSS_SELECTOR, "ul.OrderFeed_orderList__cBvyi")
    LAST_ORDER = (By.XPATH, "//li[contains(@class, 'OrderHistory_listItem_')]")

class ResetPasswordPageLocators:
    PAGE_HEADER = (By.XPATH, "//h2[text()='Восстановление пароля']")
    EMAIL_INPUT = (By.XPATH, "//input[@name='name']")
    RESTORE_BUTTON = (By.XPATH, "//button[text() = 'Восстановить']")
    RESET_PASSWORD_FORM = (By.XPATH, "//h2[text()='Восстановление пароля']")
    SHOW_PASSWORD_BUTTON = (By.CSS_SELECTOR, "div.input__icon-action")
    PWD_FIELD_HIGHLIGHTED = (By.XPATH, ".//*[contains(@class, 'input_status_active')]")