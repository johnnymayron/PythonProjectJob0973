from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.by import By
from selenium.webdriver.support.wait import WebDriverWait
from selenium import webdriver
import chromedriver_autoinstaller
import requests
import time
"""1 In a single test, perform the following combined validation:
2 Navigate to https://demoqa.com/text-box.
3 Programmatically fill the form with the following values: - Full Name: 'John Doe' -
Email: 'john.doe@example.com' - Current Address: '123 Main St' - Permanent
Address: '456 Secondary St'
4 Submit the form and verify that the output section displays the entered values
correctly.
5 Send an HTTP request to https://jsonplaceholder.typicode.com/posts/1 and verify that:
- The response status is 200 - The JSON contains the keys: userId, id, title, body - The
id field equals 1
6 If all validations pass, print exactly: All tests passed.
7 If any validation fails, throw an assertion error with a clear message."""

# This is a sample Python script.

# Press Shift+F10 to execute it or replace it with your code.
# Press Double Shift to search everywhere for classes, files, tool windows, actions, and settings.


def print_hi(name):
    final_message = ""
    chromedriver_autoinstaller.install()
    chrome_options = webdriver.ChromeOptions()
    browser = webdriver.Chrome(options=chrome_options)
    browser.get(f"https://demoqa.com/text-box")
    browser.wait = WebDriverWait(browser, 10)
    browser.find_element(By.CSS_SELECTOR, "[id='userName']").send_keys("John Doe")
    browser.find_element(By.CSS_SELECTOR, '[id="userEmail"]').send_keys("john.doe@example.com")
    browser.find_element(By.CSS_SELECTOR, '[id="currentAddress"]').send_keys("123 Main St")
    browser.find_element(By.CSS_SELECTOR, '[id="permanentAddress"]').send_keys("456 Secondary St")
    browser.find_element(By.CSS_SELECTOR, '[id="submit"]').click()

    time.sleep(5)


    api_url = "https://jsonplaceholder.typicode.com/posts/1"
    request = requests.get(api_url)
    response_elements = ["userId", "id", "title", "body"]
    if request.status_code != 200:
        final_message += f"\n status code from api request to {api_url} is {request.status_code}"
    response  = request.json()
    for element in response:
        if element in response_elements:
            continue
        else:
            final_message+=f"\n{element} is not present in the response"
    if response["id"] != 1:
        final_message += f"\n response id field is not 1"


    # Use a breakpoint in the code line below to debug your script.
    if final_message:
        print(final_message)
    else:
        print("All tests passed.")


# Press the green button in the gutter to run the script.
if __name__ == '__main__':
    print_hi('PyCharm')

# See PyCharm help at https://www.jetbrains.com/help/pycharm/
