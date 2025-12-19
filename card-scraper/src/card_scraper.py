from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.chrome.options import Options

from config import MAGIC_URL, POKEMON_URL, ONE_PIECE_URL


options = Options()
options.add_argument("--incognito")
options.add_argument("--headless=new") # modalità senza interfaccia grafica
driver = webdriver.Chrome(options=options)
wait = WebDriverWait(driver, 10)


def find_cards(URL: str, card_name: str, condition: str, language: str, max_price: float) -> list:
    try:
        driver.get(URL) # apre la pagina 

        """
        try:
            close_ad = wait.until(EC.element_to_be_clickable((By.XPATH, '//*[@id="close"]/svg')))
            close_ad.click()
        except Exception as e:
            print(f"Ad non trovato: {e}")
        """
        
        try:
            container = wait.until(EC.presence_of_element_located((By.CLASS_NAME, "iubenda-cs-content")))
            close_cookies = wait.until(EC.element_to_be_clickable((By.CLASS_NAME, 'iubenda-cs-close-btn')))                
            close_cookies.click()

        except Exception as e:
            print(f"Cookies non presenti: {e}")

        # attende che la search bar sia cliccabile
        search_bar = wait.until(EC.element_to_be_clickable((By.ID, "manasearch-input")))
        search_bar.click()
        search_bar.send_keys(card_name) # invia l'input sulla search bar
        search_bar.send_keys(Keys.RETURN) # invia l'input sulla search bar

        cards = wait.until(EC.visibility_of_all_elements_located((
            By.XPATH, 
            '//a[@class="blueprint-search-card blueprint-search__search-result-card rounded border d-flex justify-space-between text-dark p-2 h-auto overflow-hidden border-homepage-gray position-relative"]'
        )))

        cards_urls = []
        results = []

        for card in cards:
            href = card.get_attribute("href")   

            if href: 
                cards_urls.append(href) # aggiunge l'url alla lista se presente

        for url in cards_urls: # per ogni carta trovata 

            driver.get(url) # entra nella pagina della carta

            try: # prova a trovare la tabella con gli elementi in vendita
                table = wait.until(EC.presence_of_element_located((By.TAG_NAME, "tbody")))

                rows = table.find_elements( # se la tabella degli elementi in vendita è presente
                    By.TAG_NAME, "tr"
                )

                for row in rows: # trova i dati di ogni elemnto in vendita

                    try:
                        item_condition = row.find_element(
                            By.XPATH, './/span[@data-cell-title="Condition"]'
                        ).text

                        language_element = row.find_element(
                            By.XPATH, './/span[@data-cell-title="Language"]'
                        )
                        language_section = language_element.find_element(By.TAG_NAME, "span")
                        item_language = language_section.get_attribute("data-original-title")

                        price_element = row.find_element(
                            By.XPATH, './/td[@data-cell-title="Prezzo"]'
                        ).text.strip()

                        item_price = float(price_element.replace(",", ".").replace("€", ""))

                        # print(item_condition, item_language, price_element)

                        if (
                            item_condition == condition and 
                            item_language.lower() == language.lower() and 
                            item_price <= max_price
                            ):

                            results.append(
                                {
                                    "name": card_name,
                                    "condition": item_condition,
                                    "language": item_language,
                                    "price": item_price,
                                    "url": url
                                }
                            )

                        else:
                            pass
                                            
                    except:
                        # l'elemento selezionato è un header"
                        pass
        
            except:
                print("La tabella degli elementi non è presente")

        return results
        
    except:
        print("Errore nel fetch delle informazioni")
        return []
    
    finally:
        driver.quit()


if __name__ == '__main__':
    cards = find_cards(MAGIC_URL, "force of will", "NM", "italiano", 70)

    if cards:
        best_by_url = {}
        for card in cards:
            url = card["url"]
            if url not in best_by_url or card["price"] < best_by_url[url]["price"]:
                best_by_url[url] = card

        results = list(best_by_url.values())

        print("Risultati Migliori:")
        for best in results:
            print(f"{best['name']} ({best['price']}) - {best['url']}")

    else:
        print("Non sono stati trovati elementi che soddisfano la ricerca.")