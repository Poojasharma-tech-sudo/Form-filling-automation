import time
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.common.exceptions import TimeoutException
from selenium.webdriver.support.wait import WebDriverWait

# Initialize the WebDriver
web = webdriver.Chrome()
# Open the form
web.get('https://docs.google.com/forms/d/e/1FAIpQLSc_xlVEKHoLH5gwQnXiwO9Zgx6C-Fjkjf4TwO5HWlA7fwA-Mg/viewform')
time.sleep(1)
# Maximize window to full screen
web.maximize_window()

# Define the Full Name
Full_Name = "Pooja Sharma"
# Find the Full Name input field using By.XPATH
Fullname = web.find_element(By.XPATH, '//*[@id="mG61Hd"]/div[2]/div/div[2]/div[1]/div/div/div[2]/div/div[1]/div/div[1]/input')
# Enter the Full Name into the field
Fullname.send_keys(Full_Name)

time.sleep(2)
# Define the Email_address
Email_Address = "Poojasharma.techno0@gmail.com"
# Find the Email_address input field using By.XPATH
EmailAddress = web.find_element(By.XPATH, '//*[@id="mG61Hd"]/div[2]/div/div[2]/div[2]/div/div/div[2]/div/div[1]/div/div[1]/input')
# Enter the Email_address into the field
EmailAddress.send_keys(Email_Address)

web.execute_script("window.scrollBy(0, 200);")

time.sleep(2)
# Define the Phone_Number
Phone_Number = "+91 8368948441"
# Find the Phone_Number input field using By.XPATH
PhoneNumber = web.find_element(By.XPATH, '//*[@id="mG61Hd"]/div[2]/div/div[2]/div[3]/div/div/div[2]/div/div[1]/div/div[1]/input')
# Enter the Phone into the field
PhoneNumber.send_keys(Phone_Number)

web.execute_script("window.scrollBy(0, 200);")

time.sleep(2)
# Define the Short_Bio
Short_Bio = "Hi there ,This my first automation project "
# Find the Short_Bio input field using By.XPATH
ShortBio = web.find_element(By.XPATH, '//*[@id="mG61Hd"]/div[2]/div/div[2]/div[4]/div/div/div[2]/div/div[1]/div[2]/textarea')
# Enter the Phone into the field
ShortBio.send_keys(Short_Bio)

web.execute_script("window.scrollBy(0, 200);")

time.sleep(2)
#radiobutton-------------------------------
#radio_button = web.find_element(By.XPATH, '//*[@id="i29"]/div[3]/div/div')
radio_button = web.find_element(By.XPATH,'//*[@id="mG61Hd"]/div[2]/div/div[2]/div[5]/div/div/div[2]/div/div/span/div/div[2]/label/div')
# Click the radio button
radio_button.click()

time.sleep(2)
web.execute_script("window.scrollBy(0, 200);")

#Checkboxes--------------------------------
checkboxes = web.find_elements(By.CSS_SELECTOR, '#i53 > div.uHMk6b.fsHoPb')
for checkbox in checkboxes:
    if not checkbox.is_selected():  # optional: check if it's already selected
        checkbox.click()

time.sleep(1)
checkboxes = web.find_elements(By.XPATH, '//*[@id="i50"]/div[2]')
for checkbox in checkboxes:
    if not checkbox.is_selected():  # optional: check if it's already selected
        checkbox.click()

time.sleep(1)
checkboxes = web.find_elements(By.XPATH, '//*[@id="i44"]/div[2]')
for checkbox in checkboxes:
    if not checkbox.is_selected():  # check if it's already selected
        checkbox.click()

time.sleep(2)
web.execute_script("window.scrollBy(0, 200);")

#DropDown-----------------------
# Step 1: Click the dropdown to open options
dropdown_toggle = web.find_element(By.XPATH, '//*[@id="mG61Hd"]/div[2]/div/div[2]/div[7]/div/div/div[2]/div/div[1]/div[1]/div[1]/span')
dropdown_toggle.click()

# Step 2: Wait and click the desired item
time.sleep(2)  # Can use WebDriverWait for better stability

option = web.find_element(By.XPATH, '//*[@id="mG61Hd"]/div[2]/div/div[2]/div[7]/div/div/div[2]/div/div[2]/div[3]/span')
option.click()
time.sleep(1)
#Date--------------------------------
date_input = web.find_element(By.XPATH,'//*[@id="mG61Hd"]/div[2]/div/div[2]/div[8]/div/div/div[2]/div/div/div[2]/div[1]/div/div[1]/input')
date_input.send_keys('15-12-2000')

time.sleep(2)
web.execute_script("window.scrollBy(0, 200);")

#Time--------------------------------
Time_input_Hour = web.find_element(By.XPATH,('//*[@id="mG61Hd"]/div[2]/div/div[2]/div[9]/div/div/div[2]/div/div[1]/div[2]/div[1]/div/div[1]/input'))
Time_input_Minutes = web.find_element(By.XPATH,('//*[@id="mG61Hd"]/div[2]/div/div[2]/div[9]/div/div/div[2]/div/div[3]/div/div[1]/div/div[1]/input'))
Time_input_Hour.send_keys('12')
Time_input_Minutes.send_keys('00')
time.sleep(5)

# Submit button----------------------
old_url = web.current_url
Submit = web.find_element(By.XPATH , ('//*[@id="mG61Hd"]/div[2]/div/div[3]/div[1]/div[1]/div/span/span'))
Submit.click()
try:
    WebDriverWait(web, 10).until(lambda d: d.current_url != old_url)
    print("Redirected to:", web.current_url)
except TimeoutException:
    print("No redirect occurred within 10 seconds.")
time.sleep(5)
#Quit-----------------------------------
web.quit()

