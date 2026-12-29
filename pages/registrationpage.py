from playwright.sync_api import Page,expect

class RegistrationPage:
    """
    Page object page Model class for the registration page.
    This class contains web element locators and methods(actions)
    to interact with registration page
    """

    def __init__(self,page:Page):
        self.page = page
        # ===== Locators =====
        # Input fields

        self.first_name = self.page.locator("#input-firstname")
        self.last_name = self.page.locator("#input-lastname")
        self.email_input = self.page.locator("#input-email")
        self.telephone_number = self.page.locator("#input-telephone")
        self.password = self.page.locator("#input-password")
        self.confirm_password = self.page.locator("#input-confirm")

        # Checkbox and buttons
        self.check_policy = self.page.locator("input[name = 'agree']")
        self.continue_button = self.page.locator("input[value = 'Continue']")

        # Confirmation message (displayed after successful registration)
        self.msg_confirmation= page.locator('h1:has-text("Your Account Has Been Created!")')


       #Action methods

    def enter_first_name(self,fname:str):
        """Enter the user's first name into the 'First Name' field."""
        self.first_name.fill(fname)

    def enter_last_name(self,lname:str):
        """Enter the user's last name into the 'Last Name' field."""
        self.last_name.fill(lname)

    def enter_email(self,email:str):
        """Enter the user's email into the 'Email' field."""
        self.email_input.fill(email)

    def enter_telephone_numer(self,tphone:str):
        """Enter the user's telephone number into the 'Telephone' field."""
        self.telephone_number.fill(tphone)
    def enter_password(self,pwd:str):
        """"Enter the password"""
        self.password.fill(pwd)

    def enter_confirm_password(self,cpwd:str):
        """"Enter the confirm password"""
        self.confirm_password.fill(cpwd)

    def click_on_policy_checkbox(self):
        """Click the check box"""
        self.check_policy.click()

    def click_continue_button(self):
        """Click the continue button"""
        self.continue_button.click()

    def get_confirmation_msg(self):
        """
        Return the confirmation message locator.
        This can be used to verify successful registration.
        """
        return self.msg_confirmation

    # ===== Combined Workflow =====

    def complete_registration(self, user_data: dict):
        """
        Complete the full registration process using provided user data.

        Example:

        user_data = {
            "firstName": "John",
            "lastName": "Doe",
            "email": "john.doe@example.com",
            "telephone": "9876543210",
            "password": "Test@123"
        }
        """
        self.first_name(user_data["firstName"])
        self.last_name(user_data["lastName"])
        self.email_input(user_data["email"])
        self.telephone_number(user_data["telephone"])
        self.password(user_data["password"])
        self.confirm_password(user_data["password"])
        self.check_policy()
        self.continue_button()

        # Return confirmation message element for validation
        return self.msg_confirmation
