import time
import undetected_chromedriver as uc
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

class BrainParser:
    def __init__(self):
        print("🚀 driver(v 144)...")
        options = uc.ChromeOptions()
        options.add_argument("--start-maximized")
        options.add_argument("--disable-blink-features=AutomationControlled")
        self.driver = uc.Chrome(options=options, version_main=144)
        self.wait = WebDriverWait(self.driver, 10)

    def parse_product(self, search_query):
        try:
            print("🌍 Enter url...")
            self.driver.get("https://brain.com.ua/")
            time.sleep(5)

            print("⌨️ search input...")
            search_selector = "input.quick-search-input"
            self.wait.until(EC.presence_of_element_located((By.CSS_SELECTOR, search_selector)))

            search_fields = self.driver.find_elements(By.CSS_SELECTOR, search_selector)
            search_field = next((f for f in search_fields if f.is_displayed()), None)

            if not search_field:
                print("⚠️ not found, test JS...")
                search_field = self.driver.execute_script("return document.querySelector('input.quick-search-input')")

            self.driver.execute_script("""
                arguments[0].value = arguments[1];
                arguments[0].dispatchEvent(new Event('input', { bubbles: true }));
                arguments[0].dispatchEvent(new Event('change', { bubbles: true }));
                arguments[0].focus();
            """, search_field, search_query)

            time.sleep(2)
            print("⌨️ click Enter...")
            search_field.send_keys(Keys.ENTER)

            # --- STEP 2: choice ---
            print("⏳ waiting...")
            time.sleep(5)

            item_selector = ".product-wrapper"
            self.wait.until(EC.visibility_of_any_elements_located((By.CSS_SELECTOR, item_selector)))

            cards = self.driver.find_elements(By.CSS_SELECTOR, item_selector)
            target_link = None

            for card in cards:
                if "iphone" in card.text.lower():
                    target_link = card.find_element(By.TAG_NAME, "a")
                    print(f"✅ Find: {card.text.splitlines()[0]}")
                    break

            if not target_link:
                target_link = cards[0].find_element(By.TAG_NAME, "a")

            self.driver.execute_script("arguments[0].click();", target_link)

            # --- STEP 3: DATA ---
            print("📊 Download page...")
            time.sleep(5)

            wrapper = self.wait.until(EC.presence_of_element_located((By.CLASS_NAME, "product-content-wrapper")))

            result_data = {
                "full_name": wrapper.get_attribute("data-name"),
                "brand": wrapper.get_attribute("data-vendor"),
                "price": wrapper.get_attribute("data-price"),
                "code": wrapper.get_attribute("data-code"),
                "specs": {},
                "images": []
            }

            # --- STEP 4: SPEC ---
            print("🔘 Spec...")
            self.driver.execute_script("window.scrollBy(0, 600);")
            time.sleep(2)

            try:
                btn = self.driver.find_element(By.XPATH,
                                          "//button[contains(text(), 'Всі характеристики')] | //button[contains(@class, 'br-prs-button')]")
                self.driver.execute_script("arguments[0].click();", btn)
                time.sleep(2)
            except:
                print("⚠️ Btn not found")


            specs_script = """
            let res = {};
            document.querySelectorAll('.br-pr-chr-item div > div').forEach(item => {
                let spans = item.querySelectorAll('span');
                if (spans.length >= 2) res[spans[0].innerText.trim().replace(':', '')] = spans[1].innerText.trim();
            });
            return res;
            """
            result_data["specs"] = self.driver.execute_script(specs_script)

            # Photo
            img_tags = self.driver.find_elements(By.CSS_SELECTOR, ".br-image-links img")
            for img in img_tags:
                src = img.get_attribute("data-src") or img.get_attribute("src")
                if src:
                    url = "https://brain.com.ua" + src if src.startswith('/') else src
                    if url not in result_data["images"]:
                        result_data["images"].append(url)

            print(f"🏁 all done  {len(result_data['specs'])} spec.")
            return result_data

        except Exception as e:
            print(f"❌ Error: {e}")
            self.driver.save_screenshot("fatal_error.png")
            return None
        finally:
            print("🔌 Close driver...")
            self.driver.quit()