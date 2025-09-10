from selenium.webdriver.common.by import By
class MainPageLocators:
    ORDER_BUTTON = (By.XPATH, ".//button[text()='Оформить заказ']") 
    LOGIN_BUTTON = (By.XPATH, ".//button[text()='Войти в аккаунт']") 
    PROFILE_LINK = (By.XPATH, ".//a[@href='/account']")  
    CONSTRUCTOR_LINK = (By.XPATH, ".//a[@href='/']")  
    FEED_LINK = (By.XPATH, ".//a[@href='/feed']")  
    ACTIVE_TEXT = 'link_active'  
    TOTAL_TODAY = (By.XPATH, ".//p[text()='Выполнено за сегодня:']")  
    ANY_BUTTON = (By.XPATH, ".//button")  
    INGREDIENT_LINK = (By.XPATH, '//*[contains(@href,"/ingredient/")]')  
    DETAILS_OPENED_LINK = (By.XPATH, './/section[contains(@class,"Modal_modal_opened")]')
    DETAILS_TITLE_LINK = (By.XPATH, ".//h2[text()='Детали ингредиента']")
    DETAILS_CLOSE_LINK = (By.XPATH, './/section[contains(@class,"Modal_modal_opened")]//button')
    DETAILS_LINK_CLASS = 'Modal_modal__P3_V5'
    DRAGNDROP_BUN_TARGET = (By.XPATH, './/span[text()="Перетяните булочку сюда (верх)"]')
    INGREDIENT_COUNTER_LINK = (
    By.XPATH, '//*[contains(@href,"/ingredient/")]//p[contains(@class,"counter_counter__num")]') 
    INGREDIENT_3_LINK = (By.XPATH, '(//*[contains(@href,"/ingredient/")])[3]')  
    INGREDIENT_7_LINK = (By.XPATH, '(//*[contains(@href,"/ingredient/")])[7]')  
    DRAGNDROP_BURGER_TARGET = (By.XPATH, '//*[contains(@class,"BurgerConstructor_basket__list")]')
    ORDER_ID_LINK = (By.XPATH, './/p[text()="Ваш заказ начали готовить"]')
    ORDER_MODAL_LINK = (By.XPATH, './/section[contains(@class,"Modal_modal_")]')   
    ORDER_MODAL_OPENED_LINK = (By.XPATH, './/section[contains(@class,"Modal_modal_opened__3ISw4")]')   
    ORDER_CLOSE_BUTTON = (By.XPATH, './/button[contains(@class,"Modal_modal__close")]')   
    ORDER_MODAL_ORDER_NUMBER = (By.XPATH, './/h2[contains(@class,"Modal_modal__title_shadow")]')   
class FeedPageLocators:
    ORDER_LINK = (By.XPATH, '//*[contains(@href,"/feed/")]')
    ORDER_DETAILS_OPENED = (By.XPATH, './/section[contains(@class,"Modal_modal_opened")]')
    ORDER_LIST_ITEM = (By.XPATH, './/li[contains(@class,"OrderHistory_listItem")]')
    ORDER_LIST_ORDER_NUMBER = (By.XPATH, './/p[@class="text text_type_digits-default"]')
    ORDER_STATUS_BOX = (By.XPATH, './/div[contains(@class,"OrderFeed_orderStatusBox")]')
    ORDER_STATUS_BOX_LIST = (By.XPATH, './/ul[contains(@class,"OrderFeed_orderList")]')
    ORDER_STATUS_BOX_LIST1 = (By.XPATH, '(.//ul[contains(@class,"OrderFeed_orderList")])[1]')
    ORDER_STATUS_BOX_LIST2 = (By.XPATH, '(.//ul[contains(@class,"OrderFeed_orderList")])[2]')
    ORDER_STATUS_BOX_LIST1_ITEM = (By.XPATH, '(.//ul[contains(@class,"OrderFeed_orderList")])[1]/li')
    ORDER_STATUS_BOX_LIST2_ITEM = (By.XPATH, '(.//ul[contains(@class,"OrderFeed_orderList")])[2]/li')
    ORDER_STATUS_BOX_LIST2_ITEM_DIGIT = (By.XPATH,
                                         '(.//ul[contains(@class,"OrderFeed_orderList")])[2]/li[contains(@class,"digits")]')
    ORDER_FEED_NUMBER = (By.XPATH, './/p[contains(@class,"OrderFeed_number")]')
class ProfilePageLocators:
    SAVE_BUTTON = (By.XPATH, ".//button[text()='Сохранить']") 
    ORDER_HISTORY_LINK = (By.XPATH, ".//a[@href='/account/order-history']")  
    ORDER_HISTORY_IS_ACTIVE = 'Account_link_active' 
    EXIT_BUTTON = (By.XPATH, ".//button[text()='Выход']")  
    ORDER_HISTORY_ORDER_NUMBER = (By.XPATH,
                                  './/li[contains(@class,"OrderHistory_listItem")]/a/div/p[contains(@class,"digits")]')
class LoginPageLocators:
    FORGOT_PAGE_LINK = (
    By.XPATH, ".//a[text()='Восстановить пароль']") 
    LOGIN_BUTTON = (By.XPATH, ".//button[text()='Войти']") 
    EMAIL_FIELD = (By.XPATH, ".//input[@type='text']")  
    PASSWORD_FIELD = (By.XPATH, ".//input[@type='password']")  
class ForgotPasswordPageLocators:
    RECOVER_TITLE = (By.XPATH, ".//h2[text()='Восстановление пароля']") 
    RECOVER_BUTTON = (By.XPATH, ".//button[text()='Восстановить']")  
    EMAIL_FIELD = (By.XPATH, ".//input[@type='text']")  
class ResetPasswordPageLocators:
    SAVE_BUTTON = (By.XPATH, ".//button[text()='Сохранить']")  
    EYE_ICON = (By.XPATH, '//*[contains(@class,"input__icon")]')
    PASSWORD_PLACEHOLDER = (By.XPATH, ".//label[text()='Пароль']") 
    FOCUSED_FIELD = (By.XPATH, '//*[contains(@class,"input__placeholder")]')  
    FOCUSED_TEXT = 'input__placeholder-focused'

