from selenium import webdriver
from selenium.webdriver.edge.service import Service
from selenium.webdriver.common.by import By 
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support.ui import Select
import time

service = Service(executable_path="msedgedriver.exe")
driver = webdriver.Edge(service=service)

#Parte 1 — Login ------------------------------------------------------------------------------------

driver.get("https://webdriveruniversity.com/")

time.sleep(2)

botton_login = driver.find_element(By.XPATH, "/html/body/div/div[2]/div[2]/a/div/div[1]/h1")
botton_login.click()

time.sleep(2)

driver.switch_to.window(driver.window_handles[1])

time.sleep(2)

# La lista de los usuarios y contraseñas son: Penelope, penelope21; headrick, Hirick23; 
# Mark, 123456; Fhilip, Friday23

credenciales = [("Penelope", "penelope21"), ("Headrick", "Hirick23"), ("Mark", "123456"), 
("Fhilip", "Friday23")
]

for user, pwd in credenciales:
    input_username = driver.find_element(By.XPATH, "//input[@id='text']")
    input_username.clear()
    input_username.send_keys(user)

    input_password = driver.find_element(By.XPATH, "//input[@id='password']")
    input_password.clear()
    input_password.send_keys(pwd)

    submit_button = driver.find_element(By.XPATH, "//button[@id='login-button']")
    submit_button.click()

    WebDriverWait(driver, 8).until(EC.alert_is_present())
    alert_obj = driver.switch_to.alert
    time.sleep(2)
    alert_obj.accept()

#Parte 2 — To Do List -----------------------------------------------------------------------------

driver.get("https://webdriveruniversity.com/To-Do-List/index.html")

WebDriverWait(driver, 10).until(
    EC.presence_of_element_located((By.XPATH, "//input[@type='text']"))
)

contar_inicial = len(driver.find_elements(By.XPATH, "//ul//li"))
time.sleep(2)

task_input_field = driver.find_element(By.XPATH, "//input[@type='text']")
task_input_field.clear()
task_input_field.send_keys("Completar informe práctico")
task_input_field.send_keys(Keys.ENTER)

WebDriverWait(driver, 5).until(
    lambda b: len(b.find_elements(By.XPATH, "//ul//li")) > contar_inicial
)
time.sleep(2)

added_task = driver.find_element(By.XPATH, "//li[normalize-space() = 'Completar informe práctico']")
added_task.click()
time.sleep(2)

driver.execute_script("arguments[0].remove();", added_task)
time.sleep(2)

final_count = len(driver.find_elements(By.XPATH, "//ul//li"))

if final_count == contar_inicial:

    driver.execute_script("alert('Resultado: comprobación OK — elementos restaurados');")
else:
    driver.execute_script(f"alert('Resultado: discrepancia detectada: {contar_inicial} != {final_count}');")

WebDriverWait(driver, 10).until(EC.alert_is_present())
time.sleep(1)
driver.switch_to.alert.accept()
time.sleep(3)

#Parte 3 — Dropdown-----------------------------------------------------------------------------

driver.get("https://webdriveruniversity.com/Dropdown-Checkboxes-RadioButtons/index.html")

WebDriverWait(driver, 10).until(
    EC.presence_of_element_located((By.ID, "dropdowm-menu-1"))
)

menu1 = Select(driver.find_element(By.ID, "dropdowm-menu-1"))
menu1.select_by_visible_text("Python")
time.sleep(0.6)

menu2 = Select(driver.find_element(By.ID, "dropdowm-menu-2"))
menu2.select_by_value("maven")
time.sleep(0.6)

menu3 = Select(driver.find_element(By.ID, "dropdowm-menu-3"))
menu3.select_by_index(2)
time.sleep(0.6)

#Parte 4 — Iframes -------------------------------------------------------------------------------------

driver.get("https://webdriveruniversity.com/IFrame/index.html")

WebDriverWait(driver, 10).until(
    EC.frame_to_be_available_and_switch_to_it((By.ID, "frame"))
)
producto_link = WebDriverWait(driver, 10).until(
    EC.element_to_be_clickable((By.XPATH, "//a[text()='Our Products']")))
time.sleep(0.6)
producto_link.click()
time.sleep(0.6)

opcion_laptops = WebDriverWait(driver, 10).until(
    EC.element_to_be_clickable((By.XPATH, "//p[text()='New Laptops']")))
time.sleep(0.6)
opcion_laptops.click()
time.sleep(0.6)

btn_cerrar_modal = WebDriverWait(driver, 5).until(
    EC.element_to_be_clickable((By.XPATH, "//button[contains(normalize-space(.), 'Close')]")))
time.sleep(0.6)
btn_cerrar_modal.click()
time.sleep(0.6)

driver.get("https://webdriveruniversity.com/")
time.sleep(0.8)

driver.get("https://webdriveruniversity.com/Popup-Alerts/index.html")
time.sleep(0.8)

btn_alert = WebDriverWait(driver, 10).until(
    EC.element_to_be_clickable((By.ID, "button1")))
time.sleep(0.6)
btn_alert.click()
time.sleep(0.6)

WebDriverWait(driver, 10).until(EC.alert_is_present())
alerto = driver.switch_to.alert
texto_alerto = alerto.text.strip()
expected_alert_text = "I am an alert box!"
time.sleep(0.6)
alerto.accept()

if texto_alerto == expected_alert_text:
    driver.execute_script("alert('Verificación de alerta: texto correcto');")
else:
    driver.execute_script("alert('Verificación de alerta: texto inesperado');")

WebDriverWait(driver, 10).until(EC.alert_is_present())
driver.switch_to.alert.accept()
time.sleep(0.6)

btn_confirm = WebDriverWait(driver, 10).until(
    EC.element_to_be_clickable((By.ID, "button4")))
time.sleep(0.6)
btn_confirm.click()
time.sleep(0.6)

WebDriverWait(driver, 10).until(EC.alert_is_present())
confirmo = driver.switch_to.alert
texto_confirm = confirmo.text.strip()
expected_confirm_text = "Press a button!"
time.sleep(0.6)
confirmo.accept()

if texto_confirm == expected_confirm_text:
    driver.execute_script("alert('Confirmación: el texto coincide');")
else:
    driver.execute_script("alert('Confirmación: texto distinto al esperado');")

WebDriverWait(driver, 10).until(EC.alert_is_present())
driver.switch_to.alert.accept()
time.sleep(0.6)

btn_prompt = WebDriverWait(driver, 10).until(
    EC.element_to_be_clickable((By.ID, "button2")))
time.sleep(0.6)
btn_prompt.click()
time.sleep(0.6)

modal_contenido = WebDriverWait(driver, 10).until(
    EC.visibility_of_element_located((By.CLASS_NAME, "modal-content")))
texto_modal = modal_contenido.text

if "We can inject" in texto_modal:
    driver.execute_script("alert('Comprobación modal: contenido esperado presente');")
else:
    driver.execute_script("alert('Comprobación modal: contenido no encontrado');")

WebDriverWait(driver, 10).until(EC.alert_is_present())
time.sleep(0.6)
driver.switch_to.alert.accept()

btn_cerrar = WebDriverWait(driver, 10).until(
    EC.element_to_be_clickable((By.XPATH, "//button[text()='Close']")))
time.sleep(0.6)
btn_cerrar.click()
time.sleep(0.6)

driver.quit()

#time.sleep(5)