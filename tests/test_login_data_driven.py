import time
from playwright.sync_api import expect
import pytest
from pages.homepage import HomePage
from pages.loginpage import LoginPage
from pages.myaccountpage import MyAccountPage
from utilities.data_reader_util import read_csv_data,read_excel_data,read_json_data

csv_data = read_csv_data("testdata/logindata.csv")
csv_json = read_json_data("testdata/logindata.csv")



@pytest.mark.parametrize("testName,email,password,expected",csv_json)
def test_data_driven_login(page,testName,email,password,expected):
    """
       Automated Test Case: Verify that login fails for invalid user credentials.
       """
    # Page object initialization--
    home_page = HomePage(page)
    login_page = LoginPage(page)
    my_account_page = MyAccountPage(page)


    home_page.click_on_my_account_link()
    home_page.click_login_link()
    login_page.login(email, password)
    time.sleep(30)

    if expected =="success":
        expect(my_account_page.get_my_account_page_heading()).to_be_visible()
    else:
        expect(login_page.get_login_error()).to_be_visible()

