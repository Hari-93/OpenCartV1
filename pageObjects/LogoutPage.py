import driver
from selenium.webdriver.common.by import By

class LogoutPage():
    btn_Logout_xpath="//a[@class='list-group-item'][13]"

    def init__(self):
        self.driver=driver

    def setLogout(self):
        self.driver.find_element(By.XPATH,self.btn_Logout_xpath).click()

