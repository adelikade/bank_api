from src.main.ui.steps.catalog_steps import CatalogSteps


class TestCatalog:
    def test_count_catalog(self, page):
        steps = CatalogSteps(page)
        steps.login("standard_user", "secret_sauce")
        assert  steps.get_products_count() == 6

    def test_sorted_by_name(self, page):
        steps = CatalogSteps(page)
        steps.login("standard_user", "secret_sauce")
        steps.sort_items("az")
        assert steps.get_product_names() == sorted(
            steps.get_product_names()), "Товары не отсортированы по имени A-Z"

        steps.sort_items("za")
        assert steps.get_product_names() == sorted(
            steps.get_product_names(), reverse=True), "Товары не отсортированы по имени Z-A"

    def test_sorted_by_price(self, page):
        steps = CatalogSteps(page)
        steps.login("standard_user", "secret_sauce")
        steps.sort_items("lohi")
        assert steps.get_product_prices() == sorted(
            steps.get_product_prices()), "Товары не отсортированы по цене low → high"

        steps.sort_items("hilo")
        assert steps.get_product_prices() == sorted(
            steps.get_product_prices(), reverse=True), "Товары не отсортированы по цене high → low"

    def test_add_to_cart(self, page):
        steps = CatalogSteps(page)
        steps.login("standard_user", "secret_sauce")

        steps.add_to_cart("Sauce Labs Bike Light")
        assert steps.get_cart_count() == 1

    def test_add_to_cart_and_remove_onesie(self, page):
        steps = CatalogSteps(page)
        steps.login("standard_user", "secret_sauce")

        steps.add_to_cart("Sauce Labs Onesie")
        assert steps.get_cart_count() == 1

        steps.remove_from_cart("Sauce Labs Onesie")
        assert steps.get_cart_count() == 0

    def test_product_details_onesie(self, page):
        steps = CatalogSteps(page)
        steps.login("standard_user", "secret_sauce")

        name, price, detail_name, detail_price = steps.open_product_details("Sauce Labs Onesie")
        assert name == detail_name
        assert price == detail_price

    def test_product_details_fleece_jacket(self, page):
        steps = CatalogSteps(page)
        steps.login("standard_user", "secret_sauce")

        name, price, detail_name, detail_price = steps.open_product_details("Sauce Labs Fleece Jacket")
        assert name == detail_name
        assert price == detail_price


    def test_remove_item_from_catalog(self, page):
        steps = CatalogSteps(page)
        steps.login("standard_user", "secret_sauce")

        steps.remove_from_cart("Test.allTheThings() T-Shirt (Red)")
