import time
from doctest import OPTIONFLAGS_BY_NAME

from selenium.common import StaleElementReferenceException, TimeoutException
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.by import By
from selenium.common.exceptions import StaleElementReferenceException

from selenium.webdriver import Keys
from webdriver_manager.core.driver import Driver

from base.base_driver import BaseDriver
from pages.search_flight_results_page import SearchFlightResults
from utilities.utils import Utils


class LaunchPage(BaseDriver):
    log = Utils.custom_logger()
    def __init__(self, driver):
        super().__init__(driver)
        # self.wait = wait
        self.driver = driver

    # Locators
    DEPART_FROM_FIELD = "//input[@id='input-with-icon-adornment']"
    DEPART_FROM_FIELD_AUTO_DROPDOWN = "//ul/div[contains(@class, 'MuiBox-root')]"
    GOING_TO_FIELD = "//input[@id='input-with-icon-adornment']"
    GOING_TO_RESULT_LIST = "//ul//li[@tabindex='0']"
    SELECT_DATE_FIELD = ".css-13lub7m"
    ALL_DATES = "//div[contains(@class, 'react-datepicker__day')]"
    SEARCH_BUTTON = "//button[normalize-space()='Search']"

    def close_login(self):

        try:
            close_login_button = self.wait_until_element_is_clickable(
                By.CSS_SELECTOR, "span[class='style_cross__q1ZoV'] img[alt='cross']"
            )
            close_login_button.click()
        except TimeoutException:
            pass
        # self.wait_until_element_is_clickable(By.XPATH, "//img[@aria-label='Yatra Logo']").click()


    def close_iframe(self):
       self.driver.switch_to.frame(self.driver.find_element(By.XPATH, "//*[name()='iframe' and @id='webklipper-publisher-widget-container-notification-frame']"))
       self.wait_until_element_is_clickable(By.XPATH, "//button[contains(@name, 'close')]").click()


       self.driver.switch_to.default_content()




    def getDepartFromField(self):
        return self.wait_until_element_is_clickable(By.XPATH, self.DEPART_FROM_FIELD)

    def getGoingToField(self):
        return self.wait_until_element_is_clickable(By.XPATH, self.GOING_TO_FIELD)

    def getGoingToResults(self):
        return self.wait_for_presence_of_all_elements(By.XPATH, self.GOING_TO_RESULT_LIST)

    def getDepartureDateField(self):
        return self.wait_until_element_is_clickable(By.CSS_SELECTOR, self.SELECT_DATE_FIELD)

    def getAllDatesField(self):
        return self.wait_until_element_is_clickable(By.XPATH, self.ALL_DATES)

    def getSearchButton(self):
        return self.wait_until_element_is_clickable(By.XPATH, self.SEARCH_BUTTON)






    def enterDepartFromLocation(self, departlocation):
        # Click default city (DEL)
        self.wait_until_element_is_clickable(
            By.XPATH, "//p[normalize-space()='DEL, Indira Gandhi International']"
        ).click()

        # Type departure location
        depart_field = self.getDepartFromField()
        depart_field.click()
        depart_field.clear()
        depart_field.send_keys(departlocation)

        # Retry logic for stale elements
        for _ in range(3):  # retry max 3 times
            try:
                departure_options = self.wait_for_presence_of_all_elements(
                    By.XPATH, self.DEPART_FROM_FIELD_AUTO_DROPDOWN
                )

                for option in departure_options:
                    if departlocation.lower() in option.text.lower():
                        option.click()
                        return

            except StaleElementReferenceException:
                continue  # re-fetch elements

        raise Exception(f"Departure location '{departlocation}' not found")

    def enterGoingToLocation(self, goingtolocation):
        self.wait_until_element_is_clickable(By.XPATH, "//p[normalize-space()='BOM, Chhatrapati Shivaji International']").click()
        self.getGoingToField().click()
        self.log.info("Clicked on going to")
        time.sleep(2)
        self.getGoingToField().send_keys(goingtolocation)
        self.log.info("Typed text into going to field successfully")
        going_to_options = self.wait_for_presence_of_all_elements(By.XPATH, self.DEPART_FROM_FIELD_AUTO_DROPDOWN)
        for option in going_to_options:
            if goingtolocation in option.text:
                option.click()
                break

    def enterDepartureDate(self, departuredate):
        self.getDepartureDateField().click()
        all_dates = self.wait_for_presence_of_all_elements(By.XPATH, self.ALL_DATES)
        for date in all_dates:
            date_text = date.get_attribute("aria-label")
            if date_text and departuredate in date_text:
                date.click()
                break



    def clickSearchFlightsButton(self):
        self.getSearchButton().click()
        time.sleep(2)





    def searchFlights(self, departlocation, goingtolocation, departuredate):
        self.close_login()
        self.enterDepartFromLocation(departlocation)
        self.enterGoingToLocation(goingtolocation)
        self.enterDepartureDate(departuredate)
        self.clickSearchFlightsButton()
        time.sleep(60)
        search_flights_result = SearchFlightResults(self.driver)
        return search_flights_result






