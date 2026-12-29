from playwright.sync_api import Page,expect

class HomePage:
    def __init__(self,page:Page):
        self.page = page
        self.my_account_link = self.page.get_by_title("My Account")  #xpath - //a[@title='My Account']
        self.register_link = self.page.locator("a:has-text('Register')")
        self.login_link = self.page.locator("a:has-text('Login')")
        self.search_box = self.page.locator("input[placeholder='Search']")
        self.search_button = self.page.locator("button[class ='btn btn-default btn-lg']")

    #action methods
    # Each method represents a user interaction on the page


    def get_home_page_title(self) -> str:
        """Return the title of the Home Page."""
        title = self.page.title()
        return title


    def click_on_my_account_link(self):
        """Click on the 'My Account' link."""
        try:

            self.my_account_link.click()
        except Exception as e:
            print(f"Exception while clicking 'My Account':{e}")
            raise

    def click_on_register_link(self):
        """Click on the register link under my account"""
        try:
            self.register_link.click()
        except Exception as e:
            print(f"Exception while clicking 'Register':{e}")
            raise

    def click_login_link(self):
        """Click on the login link under my account"""
        try:
            self.login_link.click()
        except Exception as e:
            print(f"Exception while clicking 'Login':{e}")
            raise

    def enter_product_name(self,product_name):
        """Enter the product name in search box"""
        try:
            self.search_box.fill(product_name)
        except Exception as e:
            print(f"Exception while enter 'Product_name':{e}")
            raise

    def search_product(self):
        """Click on the search icon to find product"""
        try:
            self.search_button.click()
        except Exception as e:
            print(f"Exception while Searching 'Product_name':{e}")
            raise








