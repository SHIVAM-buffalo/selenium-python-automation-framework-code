import time

import pytest
import softest
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from pages.search_flight_results_page import SearchFlightResults
from pages.yatra_launch_page import LaunchPage
from utilities.utils import Utils
from ddt import ddt, data, file_data,  unpack

@pytest.mark.usefixtures("setup")
@ddt()
class TestSearchAndVerifyFilter(softest.TestCase):
    log = Utils.custom_logger()

    @pytest.fixture(autouse=True)
    def class_setup(self, setup):
        self.lp = LaunchPage(self.driver)
        self.ut = Utils()

    # pytest --browser chrome --html=reports/report4.html --self-contained-html

    # @data(("New Delhi", "Bangalore", "March 20th, 2026", "1 Stop"))
    # @unpack
    @file_data("../testdata/test_scenarios.json")
    # @file_data("../testdata/testyml.yaml")
    # @data(*Utils.read_data_from_excel("C:\\Users\\shiva\\PycharmProjects\\TestFrameworkDemo\\testdata\\Book.xlsx", "Sheet1"))
    # @data(*Utils.read_data_from_csv("C:\\Users\\shiva\\PycharmProjects\\TestFrameworkDemo\\testdata\\test_data_csv.csv"))
    @unpack
    # @pytest.mark.parametrize(
    #     "goingfrom,goingto,date,stops",
    #     Utils.read_data_from_csv(r"C:\\Users\\shiva\\PycharmProjects\\TestFrameworkDemo\\testdata\\test_data_csv.csv")
    # )
    def test_search_flights_1_stop(self, goingfrom, goingto, date, stops):
        search_flight_result = self.lp.searchFlights(goingfrom, goingto, date)
        self.lp.page_scroll()
        search_flight_result.filter_flights_by_stop(stops)
        allstops1 = search_flight_result.get_search_flight_results()
        self.log.info(len(allstops1))
        self.ut.assertListItemText(allstops1, stops)


# chat GPT optimized pure pytest refactoring code

# import pytest
# from pages.search_flight_results_page import SearchFlightResults
# from pages.yatra_launch_page import LaunchPage
# from utilities.utils import Utils
# import time
#
# import pytest
# import softest
# from selenium.webdriver.common.by import By
# from selenium.webdriver.support import expected_conditions as EC
# from pages.search_flight_results_page import SearchFlightResults
# from pages.yatra_launch_page import LaunchPage
# from utilities.utils import Utils
#
# @pytest.mark.usefixtures("setup")
# class TestSearchAndVerifyFilter:
#     log = Utils.custom_logger()
#
#     @pytest.fixture(autouse=True)
#     def class_setup(self, setup):
#         self.driver = setup
#         self.lp = LaunchPage(self.driver)
#         self.ut = Utils()
#
#     @pytest.mark.parametrize(
#         "goingfrom,goingto,date,stops",
#         Utils.read_data_from_csv(
#             r"C:\\Users\\shiva\\PycharmProjects\\TestFrameworkDemo\\testdata\\flight_data_csv.csv"
#         )
#     )
#     def test_search_flights_1_stop(self, goingfrom, goingto, date, stops):
#         search_flight_result = self.lp.searchFlights(goingfrom, goingto, date)
#         self.lp.page_scroll()
#         search_flight_result.filter_flights_by_stop(stops)
#         allstops1 = search_flight_result.get_search_flight_results()
#         self.log.info(len(allstops1))
#         self.ut.assertListItemText(allstops1, stops)
#

    # def test_search_flights_1_stop(self, goingfrom, goingto, date, stops):
    #     """
    #     Test flights with 1 Stop.
    #     Pure business logic only.
    #     """
    #     # Search for flights
    #     search_result = self.lp.searchFlights(goingfrom, goingto, date)
    #
    #     # Validations are delegated to utility functions
    #     flight_assertions.assert_flights_present(search_result)
    #     flight_assertions.assert_flights_have_stops(search_result, stops)






