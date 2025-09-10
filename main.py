from selenium import webdriver
import time

from selenium.common import ElementClickInterceptedException
from selenium.webdriver.common.by import By
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions as ec

SIMILAR_ACCOUNT = "chefsteps"
USERNAME = Instagram user name
PASSWORD = Instagram password

class InstaFollowerBot:
    def __init__(self):
        self.chrome_options = webdriver.ChromeOptions()
        self.chrome_options.add_experimental_option("detach", True)
        self.driver = webdriver.Chrome(options=self.chrome_options)
        self.wait = WebDriverWait(self.driver, 5)

    def login(self):
        self.driver.get("https://www.instagram.com/accounts/login/")
        time.sleep(3)
        username_input = self.wait.until(ec.presence_of_element_located((By.XPATH, '//*[@id="loginForm"]/div[1]/div[1]/div/label/input')))
        password_input = self.driver.find_element(By.XPATH,'//*[@id="loginForm"]/div[1]/div[2]/div/label/input')
        username_input.send_keys(USERNAME)
        password_input.send_keys(PASSWORD)
        login_btn = self.driver.find_element(By.XPATH,'//*[@id="loginForm"]/div[1]/div[3]/button/div')
        login_btn.click()
        #get rid of popup asking for saving login info after login
        save_login_prompt = self.wait.until(ec.element_to_be_clickable((By.XPATH,'//div[contains(text(),"Not now")]')))
        if save_login_prompt:
            save_login_prompt.click()

    def find_followers(self):
        time.sleep(5)
        self.driver.get(f"https://www.instagram.com/{SIMILAR_ACCOUNT}/followers")
        time.sleep(2)

        # The xpath of the modal that shows the followers will change over time. Update yours accordingly.
        modal_xpath = "/html/body/div[5]/div[2]/div/div/div[1]/div/div[2]/div/div/div/div/div[2]/div/div/div[2]"
        modal = self.driver.find_element(By.XPATH, modal_xpath)
        for i in range(10):
        # In this case we're executing some Javascript, that's what the execute_script() method does.
        # The method can accept the script as well as an HTML element.
        # The modal in this case, becomes the arguments[0] in the script.
        # Then we're using Javascript to say: "scroll the top of the modal (popup) element by the height of the modal (popup)"
            self.driver.execute_script("arguments[0].scrollTop = arguments[0].scrollHeight", modal)
            time.sleep(2)

    def follow(self):
        # Check and update the (CSS) Selector for the "Follow" buttons as required.
        all_buttons = self.driver.find_elements(By.CLASS_NAME, value=' _aswp _aswr _aswu _asw_ _asx2')

        for button in all_buttons:
            try:
                button.click()
                time.sleep(1.1)
            # Clicking button for someone who is already being followed will trigger dialog to Unfollow/Cancel
            except ElementClickInterceptedException:
                cancel_button = self.driver.find_element(by=By.XPATH, value="//button[contains(text(), 'Cancel')]")
                cancel_button.click()

bot = InstaFollowerBot()
bot.login()
bot.find_followers()
bot.follow()