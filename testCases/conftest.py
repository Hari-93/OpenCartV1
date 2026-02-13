
import os.path
from datetime import datetime

import pytest
from selenium import webdriver
from selenium.webdriver.chrome.service import Service as ChromeService
from selenium.webdriver.firefox.service import Service as FirefoxService
from selenium.webdriver.edge.service import Service as EdgeService
from webdriver_manager.chrome import ChromeDriverManager
from webdriver_manager.microsoft import EdgeChromiumDriverManager
from webdriver_manager.firefox import GeckoDriverManager

def pytest_addoption(parser): #This will get the value from CLI/hooks
    parser.addoption("--browser", action="store", default="chrome")

@pytest.fixture()
def browser(request): #This will return Browser value to setup method
    return request.config.getoption("--browser")

@pytest.fixture()
def setup(browser):
    if browser == 'edge':
        driver= webdriver.Edge(
            service=EdgeService(EdgeChromiumDriverManager().install())
        )
        print("Launching Edge Browser...")

    elif browser == 'firefox':
        driver=webdriver.Firefox(
            service=FirefoxService(GeckoDriverManager().install())
        )
        print("Launching Firefox Browser...")

    else: #chrome(Default)
        driver=webdriver.Chrome(
            service=ChromeService(ChromeDriverManager().install())
        )
        print("Launching Chrome Browser...")

    driver.maximize_window()
    yield driver
    driver.quit()

######pytest HTML Report #######

#It is hook for Adding Environment info to HTML Report
def pytest_configure(config):
    config._metadata['Project Name']='Opencart'
    config._metadata['Module Name']='CustRegistration'
    config._metadata['QA Person']='Hari Sankar'

#It is hook for delete/Modify Environment info to HTML Report
@pytest.mark.optionalhook
def pytest_metadata(metadata):
    metadata.pop("JAVA_HOME", None)
    metadata.pop("Plugins", None)

#Specifying report to folder location and save report with time stamp
@pytest.hookimpl(tryfirst=True)
def pytest_configure(config):
    config.option.htmlpath = os.path.abspath(os.curdir)+"\\reports\\"+datetime.now().strftime("%Y%m%d%H%M%S")+".html"

