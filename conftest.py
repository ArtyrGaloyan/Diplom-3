import allure
import pytest
from selenium import webdriver
from data import _browser, RESPONSE_KEYS
from helpers.helpers_on_register_user import HelpersOnRegisterUser as u
from locators import MainPageLocators
from pages.constructor_page import ConstructorPage
from pages.login_page import LoginPage
@allure.title('Открываем окно веб-браузера')
@pytest.fixture
def get_browser():
    if _browser == 'Chrome':
        driver = webdriver.Chrome()
        driver.set_window_size(1920, 1080)
        driver.maximize_window()
    else:
        driver = webdriver.Firefox()
        driver.maximize_window()
    yield driver
    driver.quit()
@allure.title('Входим под новым пользователем на сайт')
@pytest.fixture
def login_new_user(get_browser, create_new_user_by_api):
    user_data = create_new_user_by_api
    email = user_data['email']
    password = user_data['password']
    driver = get_browser
    login_page = LoginPage(driver)
    login_page.open_login_page()
    login_page.enter_user_data(email, password)
    login_page.click_login_button()
    login_page.wait_for_load_element(MainPageLocators.ORDER_BUTTON)
    return driver
@allure.title('Создаем заказ для авторизованного пользователя')
@pytest.fixture
def create_order(get_browser, create_new_user_by_api, login_new_user):
    driver = get_browser
    constructor_page = ConstructorPage(driver)
    order = constructor_page.create_order()
    return order
@allure.title('Создаем нового пользователя с помощью API')
@pytest.fixture
def create_new_user_by_api():
    """
    Вспомогательный метод создания и удаления нового пользователя с помощью API
    """
    user_data = u.generate_random_user_data()
    response = u.try_to_create_user(user_data)
    received_body = response.json()
    auth_token = received_body[RESPONSE_KEYS.ACCESS_TOKEN]
    yield user_data
    u.try_to_delete_user(auth_token)

