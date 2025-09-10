import allure
from data import Urls
from locators import LoginPageLocators
from pages.constructor_page import ConstructorPage
from pages.profile_page import ProfilePage
class TestProfilePage:
    @allure.step('Открываем Личный кабинет по ссылке на Главной странице')
    def __open_profile_page(self, driver):
        constructor_page = ConstructorPage(driver)
        constructor_page.open_profile_page_by_link()
    @allure.title('Проверяем переход по клику на «Личный кабинет»')
    @allure.description('')
    def test_profile_link(self, get_browser, create_new_user_by_api, login_new_user):
        driver = login_new_user
        profile_page = ProfilePage(driver)
        profile_page.open_profile_page()
        assert driver.current_url == Urls.PROFILE_PAGE_URL
    @allure.title('Проверяем переход в раздел «История заказов»')
    @allure.description('')
    def test_order_history_link(self, get_browser, create_new_user_by_api, login_new_user):
        driver = login_new_user
        profile_page = ProfilePage(driver)
        profile_page.open_profile_page()
        profile_page.click_order_history_link()
        assert profile_page.order_history_is_active()
        assert profile_page.get_current_url() == Urls.ORDER_HISTORY_URL
    @allure.title('Проверяем выход из аккаунта')
    @allure.description('')
    def test_exit_button(self, get_browser, create_new_user_by_api, login_new_user):
        driver = login_new_user
        profile_page = ProfilePage(driver)
        profile_page.open_profile_page()
        profile_page.click_exit_button()
        profile_page.wait_for_load_element(LoginPageLocators.LOGIN_BUTTON)
        assert profile_page.get_current_url() == Urls.LOGIN_PAGE_URL

