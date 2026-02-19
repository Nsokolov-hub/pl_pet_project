from playwright.sync_api import sync_playwright, expect

\
with sync_playwright() as playwright:
    # Запуск браузера
    browser = playwright.chromium.launch(headless=False)
    page = browser.new_page()
    
    # Переход на страницу
    page.goto("https://nikita-filonov.github.io/qa-automation-engineer-ui-course/#/auth/login")
    
    # Заполнение формы
    email_input = page.locator('//div[@data-testid="login-form-email-input"]//div//input')
    email_input.fill("user.name@gmail.com")
    
    password_input = page.locator('//div[@data-testid="login-form-password-input"]//div//input')
    password_input.fill("password")
    
    # Клик по кнопке
    login_button = page.locator('//button[@data-testid="login-page-login-button"]')
    login_button.click()
    
    # Проверка результата
    alert = page.locator('//div[@data-testid="login-page-wrong-email-or-password-alert"]')
    expect(alert).to_be_visible()
    expect(alert).to_have_text("Wrong email or password")
    
    # Пауза для наглядности
    page.wait_for_timeout(5000)