import os
import time
from sys import executable

import pytest
from selenium import webdriver
from selenium.webdriver.chrome.service import Service as ChromeService
from selenium.webdriver.firefox.service import Service as FirefoxService
from selenium.webdriver.edge.service import Service as EdgeService
from selenium.webdriver.support.wait import WebDriverWait
from webdriver_manager.chrome import ChromeDriverManager
# from webdriver_manager.core import driver
from webdriver_manager.firefox import GeckoDriverManager
from webdriver_manager.microsoft import EdgeChromiumDriverManager
import pytest
from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.chrome.options import Options
from pages.yatra_launch_page import LaunchPage



@pytest.fixture(scope="function")
def setup(request, browser):
    if browser == "chrome":
        driver = webdriver.Chrome(service=ChromeService(executable_path=ChromeDriverManager().install()))
    elif browser == "firefox":
        driver = webdriver.Firefox(service=FirefoxService(executable_path=GeckoDriverManager().install()))
    elif browser == "edge":
        driver = webdriver.Edge(service=EdgeService(executable_path=EdgeChromiumDriverManager().install()))
    # wait = WebDriverWait(driver, 10)
    driver.get("https://www.yatra.com/")
    driver.maximize_window()
    request.cls.driver = driver
    request.node.driver = driver
    # request.cls.wait = wait
    yield
    driver.quit()

def pytest_addoption(parser):
    parser.addoption("--browser")

@pytest.fixture(scope="function", autouse=True)
def browser(request):
    return request.config.getoption("--browser")

@pytest.hookimpl(hookwrapper=True)
def pytest_runtest_makereport(item):
    pytest_html = item.config.pluginmanager.getplugin("html")
    outcome = yield
    report = outcome.get_result()
    driver = getattr(item, "driver", None)
    extra = getattr(report, "extra", [])
    if report.when == "call":
        extra.append(pytest_html.extras.url("https://www.yatra.com"))
        xfail = hasattr(report, "xfail")
        if (report.skipped and xfail) or (report.failed and not xfail):
            if driver:
                report_directory = os.path.dirname(item.config.option.htmlpath)
                file_name = str(int(round(time.time() * 1000))) + ".png"
                destinationFile = os.path.join(report_directory, file_name)
                driver.save_screenshot(destinationFile)
            # if file_name:
                html = (
                           '<div>'
                           '<img src="%s" alt="screenshot" '
                           'style="width:600px;height:300px;" '
                           'onclick="window.open(this.src)" '
                           'align="right"/>'
                           '</div>'
                       ) % file_name

                extra.append(pytest_html.extras.html(html))

            report.extra = extra


    def pytest_html_report_title(report):
        report_title = "Shivam Yadav | Selenium Python Automation Framework"






# chat gpt version

# def pytest_addoption(parser):
#     parser.addoption("--browser", action="store", default="chrome")
#
#
# @pytest.fixture(scope="function")
# def setup(request, browser):
#     if browser == "chrome":
#         driver = webdriver.Chrome(
#             service=ChromeService(ChromeDriverManager().install())
#         )
#     elif browser == "firefox":
#         driver = webdriver.Firefox(
#             service=FirefoxService(GeckoDriverManager().install())
#         )
#     elif browser == "edge":
#         driver = webdriver.Edge(
#             service=EdgeService(EdgeChromiumDriverManager().install())
#         )
#     else:
#         raise ValueError(f"Unsupported browser: {browser}")
#
#     driver.maximize_window()
#     driver.get("https://www.yatra.com")
#
#     request.cls.driver = driver
#     yield
#     driver.quit()
#
#
# @pytest.fixture(scope="function", autouse=True)
# def browser(request):
#     return request.config.getoption("--browser")
#
# @pytest.fixture(scope="class")
# def driver_init(request):
#     """Create WebDriver instance for Chrome/Firefox"""
#     browser = getattr(request.cls, "browser", "chrome")
#
#     if browser.lower() == "chrome":
#         options = Options()
#         options.add_argument("--start-maximized")
#         driver = webdriver.Chrome(service=Service(), options=options)
#     elif browser.lower() == "firefox":
#         from selenium.webdriver.firefox.service import Service as FFService
#         from selenium.webdriver.firefox.options import Options as FFOptions
#         options = FFOptions()
#         options.add_argument("--start-maximized")
#         driver = webdriver.Firefox(service=FFService(), options=options)
#     else:
#         raise Exception(f"Unsupported browser: {browser}")
#
#     request.cls.driver = driver
#     yield driver
#     driver.quit()
#
# @pytest.fixture(scope="class")
# def launch_page(driver_init, request):
#     """Inject LaunchPage with driver"""
#     lp = LaunchPage(driver_init)
#     request.cls.lp = lp
#     return lp



