import time

from _pytest.config import Config
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.chrome.options import Options


class BaseDriver:
    def __init__(self, driver):
        self.driver = driver
        # self.wait = WebDriverWait(driver, Config.EXPLICIT_WAIT)

    def page_scroll(self):
        pageLenght = self.driver.execute_script(
            "window.scrollTo(0, document.body.scrollHeight); var pageLenght = document.body.scrollHeight; return pageLenght;"
        )
        match = False
        while (match == False):
            lastCount = pageLenght
            time.sleep(3)
            pageLenght = self.driver.execute_script(
                "window.scrollTo(0, document.body.scrollHeight); var pageLenght = document.body.scrollHeight; return pageLenght;"
            )
            if lastCount == pageLenght:
                match = True
        time.sleep(3)

    def wait_for_presence_of_all_elements(self, locator_type, locator):
        wait = WebDriverWait(self.driver, 10)
        list_of_elements = wait.until(
            EC.presence_of_all_elements_located(
                (locator_type, locator)
            )

        )
        return list_of_elements

    def wait_until_element_is_clickable(self, locator_type, locator):
        wait = WebDriverWait(self.driver, 10)
        element = wait.until(
            EC.element_to_be_clickable(
                (locator_type, locator)
            )
        )
        return element

    # chat gpt method to disable the browser pop-ups

    # @staticmethod
    # def get_driver():
    #     if Config.BROWSER.lower() == "chrome":
    #         chrome_options = Options()
    #         chrome_options.add_experimental_option("prefs", Config.CHROME_PREFS)
    #         chrome_options.add_argument("--disable-infobars")
    #         chrome_options.add_argument("--start-maximized")
    #
    #         driver = WebDriverWait.Chrome(options=chrome_options)
    #
    #     else:
    #         raise Exception("Browser not supported")
    #
    #     driver.implicitly_wait(Config.IMPLICIT_WAIT)
    #     return driver


