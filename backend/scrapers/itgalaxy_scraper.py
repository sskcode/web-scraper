from typing import List
from bs4 import BeautifulSoup
from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from models import Product

class ItGalaxyScraper:
    def __init__(self):
        self.base_url = "https://itgalaxy.lk/"
    
    def _get_page_with_selenium(self, url: str) -> BeautifulSoup:
        """Render JavaScript-heavy pages using Selenium"""
        try:
            chrome_options = Options()
            chrome_options.add_argument('--headless')
            chrome_options.add_argument('--no-sandbox')
            chrome_options.add_argument('--disable-dev-shm-usage')
            
            driver = webdriver.Chrome(options=chrome_options)
            driver.get(url)
            
            # Wait for products to load
            WebDriverWait(driver, 15).until(
                EC.presence_of_element_located((By.CSS_SELECTOR, '.product-col'))
            )
            
            rendered_html = driver.page_source
            driver.quit()
            
            return BeautifulSoup(rendered_html, 'html.parser')
        except Exception as e:
            print(f"Error fetching {url} with Selenium: {e}")
            return None
    
    def _get_total_pages(self, soup: BeautifulSoup) -> int:
        """Get total number of pages from pagination"""
        page_numbers = soup.select('a.page-numbers')
        max_page = 1
        for link in page_numbers:
            href = link.get('href', '')
            if '/page/' in href:
                try:
                    page_num = int(href.split('/page/')[-1].rstrip('/'))
                    if page_num > max_page:
                        max_page = page_num
                except:
                    pass
        return max_page
    
    def _extract_price(self, price_elem) -> str:
        """Extract current price from price element that may contain sale info"""
        # Look for the current price in <ins> tag (sale price) or regular price
        current_price = price_elem.select_one('ins .woocommerce-Price-amount')
        if current_price:
            return current_price.get_text(strip=True)
        
        # If no sale price, get regular price
        regular_price = price_elem.select_one('.woocommerce-Price-amount')
        if regular_price:
            return regular_price.get_text(strip=True)
        
        # Fallback to text
        return price_elem.get_text(strip=True)
    
    def scrape_laptops(self) -> List[Product]:
        products = []
        try:
            base_url = "https://itgalaxy.lk/product-category/laptops/"
            soup = self._get_page_with_selenium(base_url)
            
            if soup:
                # Get total pages
                total_pages = self._get_total_pages(soup)
                print(f"ItGalaxy laptops: Found {total_pages} pages")
                
                # Scrape all pages
                for page in range(1, total_pages + 1):
                    url = f"{base_url}page/{page}/" if page > 1 else base_url
                    print(f"  Scraping page {page}/{total_pages}...")
                    
                    soup = self._get_page_with_selenium(url)
                    if soup:
                        product_cards = soup.select('.product-col')
                        
                        for card in product_cards:
                            try:
                                name_elem = card.select_one('.woocommerce-loop-product__title')
                                price_elem = card.select_one('.price')
                                link_elem = card.select_one('.product-image a')
                                img_elem = card.select_one('.wp-post-image')
                                
                                if name_elem and price_elem:
                                    name = name_elem.get_text(strip=True)
                                    price = self._extract_price(price_elem)
                                    product_url = link_elem.get('href') if link_elem else None
                                    image = img_elem.get('src') if img_elem else None
                                    
                                    products.append(Product(
                                        name=name,
                                        price=price,
                                        url=product_url,
                                        image=image,
                                        source="ItGalaxy"
                                    ))
                            except Exception as e:
                                print(f"Error parsing product card: {e}")
                                continue
        except Exception as e:
            print(f"Error scraping ItGalaxy laptops: {e}")
        
        return products
    
    def scrape_desktops(self) -> List[Product]:
        products = []
        try:
            base_url = "https://itgalaxy.lk/product-category/desktops/"
            soup = self._get_page_with_selenium(base_url)
            
            if soup:
                # Get total pages
                total_pages = self._get_total_pages(soup)
                print(f"ItGalaxy desktops: Found {total_pages} pages")
                
                # Scrape all pages
                for page in range(1, total_pages + 1):
                    url = f"{base_url}page/{page}/" if page > 1 else base_url
                    print(f"  Scraping page {page}/{total_pages}...")
                    
                    soup = self._get_page_with_selenium(url)
                    if soup:
                        product_cards = soup.select('.product-col')
                        
                        for card in product_cards:
                            try:
                                name_elem = card.select_one('.woocommerce-loop-product__title')
                                price_elem = card.select_one('.price')
                                link_elem = card.select_one('.product-image a')
                                img_elem = card.select_one('.wp-post-image')
                                
                                if name_elem and price_elem:
                                    name = name_elem.get_text(strip=True)
                                    price = self._extract_price(price_elem)
                                    product_url = link_elem.get('href') if link_elem else None
                                    image = img_elem.get('src') if img_elem else None
                                    
                                    products.append(Product(
                                        name=name,
                                        price=price,
                                        url=product_url,
                                        image=image,
                                        source="ItGalaxy"
                                    ))
                            except Exception as e:
                                print(f"Error parsing product card: {e}")
                                continue
        except Exception as e:
            print(f"Error scraping ItGalaxy desktops: {e}")
        
        return products
