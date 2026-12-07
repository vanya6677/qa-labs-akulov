from playwright.sync_api import Page, expect
from test_smoke import login


def test_sort_by_name_z_to_a(page: Page):
    login(page)
    page.get_by_test_id("product-sort-container").select_option("za")
    names = page.locator(".inventory_item_name").all_text_contents()
    expected = sorted(names, reverse=True)
    assert names == expected, (
        f"Товари не відсортовані за назвою Z–A. Отримано: {names}, очікувалося: {expected}"
    )


def test_product_page_price_matches_catalog(page: Page):
    login(page)
    first_item = page.locator(".inventory_item").first
    catalog_price = first_item.locator(".inventory_item_price").inner_text()
    first_item.locator(".inventory_item_name").click()
    details_price_locator = page.locator(".inventory_details_price")
    expect(details_price_locator).to_be_visible()
    details_price = details_price_locator.inner_text()
    assert details_price == catalog_price, (
        f"Ціна на сторінці товару ({details_price}) не збігається з ціною в каталозі ({catalog_price})"
    )
