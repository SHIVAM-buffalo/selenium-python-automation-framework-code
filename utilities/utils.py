import csv
import inspect
import logging
from openpyxl import load_workbook, Workbook
import softest


class Utils(softest.TestCase):
    def assertListItemText(self, list, value):
        for stop in list:
            actual_text = stop.text
            self.soft_assert(self.assertIn,value, actual_text)
            if value in stop.text:
                print("assertion passed")
            else:
                print("assertion failed")
        self.assert_all()

# class Utils:
#     @staticmethod
#     def assertListItemText(elements, expected_value):
#         """
#         Assert that each element's text contains the expected value.
#         Fails immediately on first mismatch (pytest style).
#         """
#         for element in elements:
#             actual_text = element.text.strip()
#
#             assert expected_value in actual_text, (
#                 f"Assertion failed: Expected '{expected_value}' "
#                 f"to be in '{actual_text}'"
#             )
#
#         print("All assertions passed")


    def custom_logger(logLevel=logging.DEBUG):
        # Set class/method name from where its called
        logger_name = inspect.stack()[1][3]
        #create logger
        logger = logging.getLogger(logger_name)
        logger.setLevel(logLevel)
        # create console handler or file handler and set the log level
        fh = logging.FileHandler("automation.log")
        # create formatter - how you want your logs to be formatted
        formatter = logging.Formatter('%(asctime)s - %(name)s - %(levelname)s - %(message)s', datefmt='%d-%b-%y %H:%M:%S')
        # add formatter to console or file handler
        fh.setFormatter(formatter)
        # add console handler to logger
        logger.addHandler(fh)
        return logger

    def read_data_from_excel(file_name, sheet):
        datalist = []
        wb = load_workbook(filename=file_name)
        sh = wb[sheet]
        row_ct = sh.max_row
        col_ct = sh.max_column

        for i in range(2, row_ct + 1):
            row = []
            for j in range(1, col_ct + 1):
                row.append(sh.cell(row=i, column=j).value)
            datalist.append(row)
        return datalist

    def read_data_from_csv(filename):
        # create an empty list
        datalist = []
        # open the CSV file
        csvdata = open(filename, 'r')
        # create CSV reader
        reader = csv.reader(csvdata)
        # skip header
        next(reader)
        # add CSV rows to list
        for row in reader:
            datalist.append(row)
        return datalist

    # def read_data_from_csv(filename):
    #     datalist = []
    #     with open(filename, 'r', newline='', encoding='utf-8') as file:
    #         reader = csv.DictReader(file)
    #         for row in reader:
    #             datalist.append(row)
    #     return datalist

    # @staticmethod
    # def read_data_from_csv(file_path):
    #     data = []
    #     with open(file_path, newline="", encoding="utf-8") as f:
    #         reader = csv.DictReader(f)
    #         for row in reader:
    #             data.append(
    #                 (
    #                     row["goingfrom"],
    #                     row["goingto"],
    #                     row["date"],
    #                     row["stops"]
    #                 )
    #             )
    #     return data
    #
    # def assert_flights_present(search_flight_result):
    #     """Assert that at least one flight is returned"""
    #     flights = search_flight_result.get_all_flights()
    #     if not flights:
    #         raise AssertionError("No flights found")
    #     return flights
    #
    # def assert_flights_have_stops(search_flight_result, stops):
    #     """Assert all flights match the stops filter"""
    #     flights = search_flight_result.get_all_flights()
    #     for flight in flights:
    #         if flight.stops != stops:
    #             raise AssertionError(f"Flight {flight.name} does not match stops filter")













