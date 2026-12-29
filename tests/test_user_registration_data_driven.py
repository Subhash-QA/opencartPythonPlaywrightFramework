import pytest

from playwright.sync_api import expect
from pages.homepage import HomePage
from pages.registrationpage import RegistrationPage
from utilities.random_data_util import RandomDataUtil


def test_data_driven_user_registration(page):
    """
        Automated Test Case: Verify that a new user can successfully register an account.
        """
    # --- Step 1: Create Page Object Instances ---
    home_page = HomePage(page)
    registration_page = RegistrationPage(page)

    #--- Step 2: Navigate to Registration Page ---
    home_page.click_on_my_account_link()
    home_page.click_on_register_link()

    # --- Step 3: Generate Random Test Data ---

    # Using RandomDataUtil to generate random user details

    random_data = RandomDataUtil()

    first_name = random_data.get_first_name()
    last_name = random_data.get_last_name()
    email = random_data.get_email()
    phone = random_data.get_phone_number()
    password = random_data.get_password()

    # --- Step 4: Fill Registration Form ---

    registration_page.enter_first_name(first_name)
    registration_page.enter_last_name(last_name)
    registration_page.enter_email(email)
    registration_page.enter_telephone_numer(phone)
    registration_page.enter_password(password)
    registration_page.enter_confirm_password(password)

    # --- Step 5: Accept Privacy Policy and Submit ---

    registration_page.click_on_policy_checkbox()
    registration_page.click_continue_button()

    # --- Step 6: Verify Account Creation Confirmation ---

    confirmation_msg = registration_page.get_confirmation_msg()
    expect(confirmation_msg).to_have_text("Your Account Has Been Created!")












