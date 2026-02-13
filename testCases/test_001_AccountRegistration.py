import pytest

from pageObjects.HomePage import HomePage
from pageObjects.AccountRegistrarionPage import AccountRegistrarionPage
from utilities import randomString
import os
from utilities.readyProperties import ReadConfig
from utilities.customLogger import LogGen


class Test_001_AccountRegn:
    baseURL=ReadConfig.getApplicationURL()
    logger=LogGen.loggen() #for logging

    @pytest.mark.sanity
    def test_account_reg(self,setup):
        self.logger.info("*** test_001_AccountReg Started ***")
        self.driver=setup
        self.driver.get(self.baseURL)
        self.logger.info("Launching Application")
        self.driver.maximize_window()

        self.hp=HomePage(self.driver)
        self.logger.info("Clicking on My Account --> Register")
        self.hp.clickMyAccount()
        self.hp.clickRegister()
        self.logger.info("Providing customer details for Registration")
        self.regpage=AccountRegistrarionPage(self.driver)

        self.regpage.setFirstName("Somu")
        self.regpage.setLastName("Kaka")
        self.email=randomString.random_string_generator() + '@gmail.com'
        self.regpage.setEmail(self.email)
        self.regpage.setTelephone("9878987575")
        self.regpage.setPassword("Login1234")
        self.regpage.setConfirmPassword("Login1234")
        self.regpage.setRadioSubscribe()
        self.regpage.setChkPolicy()
        self.regpage.setBtnContext()
        self.confmsg=self.regpage.getconfirmationmsg()
        self.logger.info("Verifying confirmation message")

        if self.confmsg == "Your Account Has Been Created!":
            self.driver.save_screenshot(
                os.path.abspath(os.curdir) + "\\screenshots\\" + "test_account_reg.png"
            )
            self.logger.error("Account Registration is Failed")

        assert self.confmsg == "Your Account Has Been Created!"

        self.logger.info("Account Registration is Passed")
        self.logger.info("*** test_001_AccountReg Ended ***")