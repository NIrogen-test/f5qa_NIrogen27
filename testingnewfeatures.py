from playwright.sync_api import  Page, expect
import time
import random
from datetime import datetime


def test_ui_demoqa(page: Page):

    page.goto("https://demoqa.com/text-box")

    username_locator = "#userName"

    page.fill(username_locator, "testQa")
    page.fill('#userEmail', 'test@qa.com')
    page.fill('#currentAddress', 'Phuket, Thalang 99')
    page.fill('#permanentAddress', 'Moscow, Mashkova 1')

    page.click("button#submit")

    expect(page.locator('#output #name')).to_have_text('Name:testQa')
    expect(page.locator('#output #email')).to_have_text('Email:test@qa.com')
    expect(page.locator('#output #currentAddress')).to_have_text('Current Address :Phuket, Thalang 99')
    expect(page.locator('#output #permanentAddress')).to_have_text('Permananet Address :Moscow, Mashkova 1')

def test_ui_cinescope(page: Page):
    page.goto('https://dev-cinescope.f5qa.ru/register')

    # вариант №1
    username_locator = '[data-qa-id="register_full_name_input"]'
    email_locator = '[data-qa-id="register_email_input"]'
    password_locator = '[data-qa-id="register_password_input"]'
    repeat_password_locator = '[data-qa-id="register_password_repeat_input"]'

    user_email = f'test{random.randint(1, 9999)}-admin@email.qa'

    page.fill(username_locator, 'Жмышенко Валерий Альбертович')
    page.fill(email_locator, user_email)
    page.fill(password_locator, 'qwerty123Q')
    page.fill(repeat_password_locator, 'qwerty123Q')

    page.click('[data-qa-id="register_submit_button"]')

    page.wait_for_url('https://dev-cinescope.f5qa.ru/login')
    expect(page.get_by_text("Подтвердите свою почту")).to_be_visible(visible=True)

def test_codegen(page: Page):
    page.goto("https://demoqa.com/text-box")
    page.get_by_role("textbox", name="Full Name").click()
    page.get_by_role("textbox", name="Full Name").fill("roman")
    page.get_by_role("textbox", name="name@example.com").click()
    page.get_by_role("textbox", name="name@example.com").fill("roman@gmail.com")
    page.get_by_role("textbox", name="Current Address").click()
    page.get_by_role("textbox", name="Current Address").fill("yoyoyoyoyoyo")
    page.locator("#permanentAddress").click()
    page.locator("#permanentAddress").fill("yayayayya")
    expect(page.get_by_role("textbox", name="Full Name")).to_be_visible()
    expect(page.get_by_role("textbox", name="Full Name")).to_have_value("roman")
    expect(page.get_by_role("textbox", name="name@example.com")).to_have_value("roman@gmail.com")
    expect(page.get_by_role("textbox", name="Current Address")).to_have_value("yoyoyoyoyoyo")
    expect(page.locator("#permanentAddress")).to_have_value("yayayayya")

def test_demoqa(page: Page):
    page.goto("https://demoqa.com/webtables")
    page.get_by_role("button", name="Add").click()
    page.get_by_text("Registration FormFirst").is_visible()
    expect(page.get_by_text("Registration Form")).to_be_visible()
    page.get_by_placeholder("First Name").fill("Roman")
    page.get_by_placeholder("Last Name").fill("Romanov")
    page.get_by_placeholder("name@example.com").fill("yo@yo.com")
    page.get_by_placeholder("Age").fill("22")
    page.get_by_placeholder("Salary").fill("20000")
    page.get_by_placeholder("Department").fill("Department")
    page.get_by_role("button", name="Submit").click()

def test_demoqa_form(page: Page):
    page.goto("https://demoqa.com/automation-practice-form")
    page.get_by_placeholder("First Name").fill("Roman")
    page.get_by_placeholder("Last Name").fill("Romanov")
    page.get_by_placeholder("name@example.com"). fill("roma@ro.com")
    page.check("#gender-radio-1")
    page.get_by_placeholder("Mobile Number").fill("1234567890")
    page.check("#hobbies-checkbox-1")
    page.get_by_placeholder("Current Address").fill("street 27")
    page.locator("#react-select-3-input").click()
    page.get_by_role("option", name="NCR").click()
    page.locator("#react-select-4-input").click()
    page.get_by_role("option", name="Gurgaon").click()
    age = page.get_attribute("#dateOfBirthInput", "value")
    assert age == datetime.today().strftime("%d %b %Y")
    assert page.locator("footer span").inner_text() == "© 2013-2026 TOOLSQA.COM | ALL RIGHTS RESERVED."



