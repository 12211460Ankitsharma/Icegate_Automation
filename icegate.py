import time
import json
import os
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


# ------------------------------------------
# 🔑 AUTO-LOAD LOGIN DETAILS
# ------------------------------------------
def load_credentials():
    base_path = os.path.dirname(os.path.abspath(__file__))
    file_path = os.path.join(base_path, "login_credentials.json")

    if not os.path.exists(file_path):
        # Console turant band hone se rokne ke liye, error ke baad bhi console ko pause karein
        print(f"Error: Credentials file not found at {file_path}.")
        print("Press Enter to close.")
        input()
        exit() # Script ko rok dega
        

    with open(file_path, "r") as f:
        data = json.load(f)

    return data["username"], data["password"]


# ------------------------------------------
# 🚀 START EDGE
# ------------------------------------------
def start_edge():
    options = webdriver.EdgeOptions()
    options.add_argument("--disable-gpu")
    options.add_argument("--disable-extensions")
    options.add_argument("--start-maximized")

    try:
        driver = webdriver.Edge(options=options)
        driver.maximize_window()
        return driver
    except Exception as e:
        print(f"❌ Error starting Edge Driver. Ensure Edge is installed and msedgedriver is in PATH.")
        print(e)
        print("Press Enter to close.")
        input()
        exit() # Script ko rok dega


# ------------------------------------------
# 🖱️ SAFE CLICK
# ------------------------------------------
def safe_click(driver, element):
    driver.execute_script("arguments[0].scrollIntoView({block:'center'});", element)
    time.sleep(0.2)
    try:
        element.click()
    except:
        driver.execute_script("arguments[0].click();", element)


# ------------------------------------------
# 🔒 LOGIN
# ------------------------------------------
def login(driver, wait, username, password):
    # ... (login logic remains the same) ...
    driver.get("https://foservices.icegate.gov.in/#/login")
    print("🌐 Opening Login Page...")
    wait.until(EC.presence_of_element_located((By.ID, "icegateId"))).send_keys(username)
    wait.until(EC.presence_of_element_located((By.ID, "password"))).send_keys(password)
    login_btn = wait.until(
        EC.element_to_be_clickable((By.XPATH, "//button[contains(text(),'LOGIN')]"))
    )
    login_btn.click()
    print("✅ Logged in!")
    time.sleep(5) 


# ------------------------------------------
# 1️⃣ CLICK SERVICES
# ------------------------------------------
def click_services(driver, wait):
    print("➡ Clicking Services...")
    services_absolute_xpath = "/html/body/app-root/app-layout/div/div[2]/app-role-dashboard-layout/div[2]/app-role-dashboard-view-layout/mat-tab-group/div/mat-tab-body/div/div/div[1]/div[5]/app-role-dashboard-services/div/mat-accordion/mat-expansion-panel/mat-expansion-panel-header/span[2]"
    services_btn = wait.until(
        EC.element_to_be_clickable((By.XPATH, services_absolute_xpath))
    )
    safe_click(driver, services_btn)
    print("✔ SERVICES OPENED SUCCESSFULLY!")
    time.sleep(2)


# ------------------------------------------
# 2️⃣ CLICK SEZ
# ------------------------------------------
def click_sez(driver, wait):
    print("➡ Clicking SEZ...")
    sez_absolute_xpath = "/html/body/app-root/app-layout/div/div[2]/app-role-dashboard-layout/div[2]/app-role-dashboard-view-layout/mat-tab-group/div/mat-tab-body/div/div/div[1]/div[5]/app-role-dashboard-services/div/mat-accordion/mat-expansion-panel/div/div/div/mat-tree/mat-nested-tree-node[9]/li/div/button/span/mat-icon"
    sez_node = wait.until(
        EC.element_to_be_clickable((By.XPATH, sez_absolute_xpath))
    )
    safe_click(driver, sez_node)
    print("🎉 SEZ CLICKED SUCCESSFULLY!")
    time.sleep(2)


# ------------------------------------------
# 3️⃣ CLICK SEZ-DTA
# ------------------------------------------
def click_sez_dta(driver, wait):
    print("➡ Clicking SEZ-DTA...")
    sez_dta_absolute_xpath = "/html/body/app-root/app-layout/div/div[2]/app-role-dashboard-layout/div[2]/app-role-dashboard-view-layout/mat-tab-group/div/mat-tab-body/div/div/div[1]/div[5]/app-role-dashboard-services/div/mat-accordion/mat-expansion-panel/div/div/div/mat-tree/mat-nested-tree-node[9]/li/ul/mat-tree-node[2]/li/a"
    sez_dta_node = wait.until(
        EC.element_to_be_clickable((By.XPATH, sez_dta_absolute_xpath))
    )
    safe_click(driver, sez_dta_node)
    print("✨ SEZ-DTA clicked successfully!")
    time.sleep(4)


# ------------------------------------------
# 🏁 MAIN (Final version to prevent auto-close)
# ------------------------------------------
def main():
    driver = None # Driver ko initialize karo
    
    try:
        username, password = load_credentials()
        driver = start_edge()
        wait = WebDriverWait(driver, 30) 

        # --- Automation Steps ---
        login(driver, wait, username, password)
        click_services(driver, wait)
        click_sez(driver, wait)
        click_sez_dta(driver, wait)

        print("\n🔥 AUTOMATION FINISHED SUCCESSFULLY! 🔥")
        
        # 🛑 Final Pause: Agar automation success ho toh ruk jaao
        print("\n⏳ Browser ab open rahega. Jab kaam poora ho jaaye, toh yahan Enter dabaiye...")
        input() 

    except Exception as e:
        print(f"\n❌ CRITICAL ERROR DURING AUTOMATION: {e}")
        # Agar koi bhi error aati hai toh console ko open rakho
        print("\nPress Enter to close the console.")
        input()

    finally:
        # Browser ko hamesha band karo, chahe error aaye ya na aaye
        if driver:
            driver.quit()
            print("Browser closed.")


main()