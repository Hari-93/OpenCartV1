import time

import pytest

from pageObjects.HomePage import HomePage
from pageObjects.LoginPage import LoginPage
from pageObjects.MyAccountPage import MyAccountPage
from utilities import XLUtils
from utilities.readyProperties import ReadConfig
from utilities.customLogger import LogGen
import os

class Test_Login_DDT():
    baseURL=ReadConfig.getApplicationURL()
    logger=LogGen.loggen()

    path = os.path.abspath(os.curdir)+"\\testdata\\Opencart_LoginData.xlsx"

    @pytest.mark.regression
    def test_login_ddt(self,setup):
        self.logger.info("*** Starting test_003_login_DataDriven***")
        self.rows=XLUtils.getRowCount(self.path,'Sheet1')
        lst_status=[]

        self.driver=setup
        self.driver.get(self.baseURL)
        self.driver.maximize_window()

        self.hp = HomePage(self.driver) #Homepage Page Object
        self.lp = LoginPage(self.driver) #Loginpage Page Object
        self.ma = MyAccountPage(self.driver) #MyAccountpage Page Object

        for r in range(2,self.rows+1):
            self.hp.clickMyAccount()
            self.hp.clickLogin()

            self.email=XLUtils.readData(self.path,"Sheet1",r,1)
            self.password=XLUtils.readData(self.path,"Sheet1",r,2)
            self.exp=XLUtils.readData(self.path,"Sheet1",r,3)
            self.lp.setEmail(self.email)
            self.lp.setPassword(self.password)
            self.lp.clickLogin()
            time.sleep(3)
            self.targetpage=self.lp.isMyAccountPageExists()

            if self.exp=='Valid':
                if self.targetpage:
                    lst_status.append('Pass')
                    self.ma.clickLogout()

                else:
                    lst_status.append('Fail')

            elif self.exp=='Invalid':
                if self.targetpage:
                    lst_status.append('Fail')
                    self.ma.clickLogout()

                else:
                    lst_status.append('Pass')
        self.driver.close()

        #Final Validation

        self.logger.info(f"DDT Results: {lst_status}")
        assert "Fail" not in lst_status