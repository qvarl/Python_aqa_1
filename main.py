import re
from playwright.sync_api import Page, expect


def test_duckduckgo_search(page: Page):
    # 1. Открываем главную страницу Duckduckgo
    page.goto("https://duckduckgo.com")

    # 2. Находим поисковую строку и вводим запрос
    search_input = page.locator("[name='q']")
    search_input.fill("Playwright Python")
    search_input.press("Enter")

    # 3. Проверяем, что заголовок вкладки теперь содержит наш запрос
    expect(page).to_have_title(re.compile("Playwright Python"))
