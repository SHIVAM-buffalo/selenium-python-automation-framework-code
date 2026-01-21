import logging
import time

from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.by import By

from base.base_driver import BaseDriver
from utilities.utils import Utils


class SearchFlightResults(BaseDriver):
    log = Utils.custom_logger(logLevel=logging.WARNING)
    def __init__(self, driver):
        super().__init__(driver)
        self.driver = driver
        # self.wait = wait

    # Locators
    FILTER_By_1_STOP_ICON = "//p[normalize-space()='1']"
    FILTER_By_2_STOP_ICON = "//p[normalize-space()='2']"
    FILTER_By_NON_STOP_ICON = "//p[normalize-space()='0']"
    SEARCH_FLIGHT_RESULTS = "//div[contains(@class, 'flightItem')]"
    # SEARCH_FLIGHT_RESULTS = "//p[normalize-space()='1'] OR //p[normalize-space()='2'] OR //p[normalize-space()='0']"
    def get_filter_by_one_stop_icon(self):
        return self.driver.find_element(By.XPATH, self.FILTER_By_1_STOP_ICON)

    def get_filter_by_two_stop_icon(self):
        return self.driver.find_element(By.XPATH, self.FILTER_By_2_STOP_ICON)

    def get_filter_by_non_stop_stop_icon(self):
        return self.driver.find_element(By.XPATH, self.FILTER_By_NON_STOP_ICON)

    def get_search_flight_results(self):
        # return self.driver.wait_for_presence_of_all_elements(By.XPATH, self.SEARCH_FLIGHT_RESULTS)
        return self.wait_for_presence_of_all_elements(By.XPATH, self.SEARCH_FLIGHT_RESULTS)


    def filter_flights_by_stop(self, by_stop):
        if by_stop == "1 Stop":
            self.get_filter_by_one_stop_icon().click()
            self.log.warning("Selected flights with 1 stop")
            time.sleep(2)
        elif by_stop == "2 Stop":
            self.get_filter_by_two_stop_icon().click()
            self.log.warning("Selected flights with 2 stop")
            time.sleep(2)
        elif by_stop == "Non Stop":
            self.get_filter_by_non_stop_stop_icon().click()
            self.log.warning("Selected flights with Non stop")
            time.sleep(2)
        else:
            self.log.warning("Please provide valid filter option")



    # def filter_flights(self):
        # self.wait.until(
        #     EC.element_to_be_clickable(
        #         (By.XPATH, "//p[@class='font-lightgrey bold'][normalize-space()='1']")
        #     )
        # ).click()
        # self.wait_until_element_is_clickable(By.XPATH, "//p[@class='font-lightgrey bold'][normalize-space()='1']").click()
        # time.sleep(3)
        # allstops1 = self.wait.until(
        #     EC.presence_of_all_elements_located(
        #         (By.XPATH, "//div[contains(@class, 'js-flightItem')]")
        #     )
        # )
        # print(len(allstops1))