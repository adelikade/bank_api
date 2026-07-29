from src.main.ui.pages.catalog_page import CatalogPage
from src.main.ui.pages.login_page import LoginPage
from src.main.ui.steps.catalog_steps import CatalogSteps
from src.main.ui.steps.login_steps import LoginSteps
from utils.constants import Urls


class TestAuth:
    def test_auth_valid(self, page):
        steps = LoginSteps(page)
        steps.open_login_page().login("standard_user", "secret_sauce")

        catalog_page = CatalogPage(page)
        assert catalog_page.get_products_count() > 0, "Ожидаем товары на странице каталога"


    def test_auth_locked_out_user(self, page):
        steps = LoginSteps(page)
        steps.open_login_page().login("locked_out_user", "secret_sauce")

        error_text = steps.get_error_text()
        assert "locked out" in error_text, "Ожидаем сообщение о заблокированном пользователе"

    def test_logout_valid(self, page):
        login = LoginSteps(page)
        catalog = CatalogSteps(page)
        login.open_login_page().login("standard_user", "secret_sauce")

        assert catalog.get_products_count() > 0

        catalog.logout()
        assert page.url == Urls.BASE, "Ожидаем возврат на страницу логина"

    def test_logout_visual_user(self, page):
        login = LoginSteps(page)
        catalog = CatalogSteps(page)
        login.open_login_page().login("visual_user", "secret_sauce")

        assert catalog.get_products_count() > 0

        catalog.logout()
        assert page.url == Urls.BASE, "Ожидаем возврат на страницу логина"


