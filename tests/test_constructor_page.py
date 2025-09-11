import allure
from data import Urls
from pages.constructor_page import ConstructorPage
from pages.feed_page import FeedPage

class TestConstructorPage:
    @allure.title('Проверяем переход по клику на «Конструктор»')
    def test_open_constructor_by_link(self, get_browser):
        driver = get_browser
        feed_page = FeedPage(driver)
        feed_page.open_feed_page()
        feed_page.click_constructor_link()
        constructor_page = ConstructorPage(driver)
        
        # Вместо прямого обращения к локатору используем метод страницы
        constructor_page.wait_for_login_button_visible()
        
        assert constructor_page.constructor_is_active()
        assert constructor_page.get_current_url() == Urls.MAIN_PAGE_URL + '/'

    @allure.title('Проверяем переход по клику на «Лента заказов»')
    def test_open_feed_by_link(self, get_browser):
        driver = get_browser
        constructor_page = ConstructorPage(driver)
        constructor_page.open_constructor_page()
        constructor_page.click_feed_link()
        feed_page = FeedPage(driver)
        
        # Вместо прямого обращения к локатору используем метод страницы
        feed_page.wait_for_total_today_visible()
        
        assert feed_page.feed_is_active()
        assert feed_page.get_current_url() == Urls.FEED_PAGE_URL

    @allure.title('Проверяем, что если кликнуть на ингредиент, появится всплывающее окно с деталями')
    def test_click_ingredient(self, get_browser):
        driver = get_browser
        constructor_page = ConstructorPage(driver)
        constructor_page.open_constructor_page()
        constructor_page.click_ingredient_link()
        constructor_page.ingredient_details_is_opened()
        assert constructor_page.details_title_is_visible()

    @allure.title('Проверяем, что всплывающее окно закрывается кликом по крестику')
    def test_close_ingredient_details(self, get_browser):
        driver = get_browser
        constructor_page = ConstructorPage(driver)
        constructor_page.open_constructor_page()
        constructor_page.click_ingredient_link()
        constructor_page.ingredient_details_is_opened()  # Проверяем открытие
        constructor_page.click_details_close_link()
        constructor_page.ingredient_details_is_closed()  # Проверяем закрытие
        # Все проверки уже выполнены в методах ingredient_details_is_opened() и ingredient_details_is_closed()

    @allure.title('Проверяем, что при добавлении ингредиента в заказ счётчик этого ингридиента увеличивается')
    def test_append_ingredient_in_order(self, get_browser):
        driver = get_browser
        constructor_page = ConstructorPage(driver)
        constructor_page.open_constructor_page()
        counter_before = constructor_page.get_buns_counter()
        constructor_page.drag_and_drop_bun()
        counter_after = constructor_page.get_buns_counter()
        assert counter_after > counter_before

    @allure.title('Проверяем, что залогиненный пользователь может оформить заказ')
    def test_checkout_order_by_user(self, get_browser, create_new_user_by_api, login_new_user):
        driver = login_new_user
        constructor_page = ConstructorPage(driver)
        constructor_page._create_order()
        assert constructor_page.order_details_is_visible()