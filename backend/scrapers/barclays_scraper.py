from typing import List
from .base_scraper import BaseScraper
from models import Product

class BarclaysScraper(BaseScraper):
    def __init__(self):
        super().__init__("https://www.barclays.lk/")
    
    def _get_total_pages(self, soup) -> int:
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
    
    def scrape_laptops(self) -> List[Product]:
        products = []
        try:
            base_url = f"{self.base_url}items.asp?Cc=257"
            soup = self.get_page(base_url)
            
            if soup:
                total_pages = self._get_total_pages(soup)
                print(f"Barclays laptops: Found {total_pages} pages")
                
                for page in range(1, total_pages + 1):
                    url = base_url  # Barclays doesn't use standard pagination
                    print(f"  Scraping page {page}/{total_pages}...")
                    
                    soup = self.get_page(url)
                    if soup:
                        product_cards = soup.select('.product-item')
                        
                        for card in product_cards:
                            try:
                                name_elem = card.select_one('a')
                                price_elem = card.select_one('.item-price')
                                link_elem = card.select_one('a')
                                img_elem = card.select_one('img')
                                
                                if name_elem and price_elem:
                                    name = name_elem.get_text(strip=True)
                                    
                                    raw_price = price_elem.get_text(strip=True)
                                    price = raw_price.split("per")[0].strip() if "per" in raw_price else raw_price
                                    
                                    product_url = link_elem.get('href') if link_elem else None
                                    if product_url and not product_url.startswith('http'):
                                        product_url = f"{self.base_url}{product_url.lstrip('/')}"
                                        
                                    image = img_elem.get('src') if img_elem else None
                                    if image and not image.startswith('http'):
                                        image = f"{self.base_url}{image.lstrip('/')}"
                                    
                                    products.append(Product(
                                        name=name,
                                        price=price,
                                        url=product_url,
                                        image=image,
                                        source="Barclays"
                                    ))
                            except Exception as e:
                                print(f"Error parsing product card: {e}")
                                continue
                        break  # Only one page for Barclays
        except Exception as e:
            print(f"Error scraping Barclays laptops: {e}")
        
        return products
    
    def scrape_desktops(self) -> List[Product]:
        products = []
        try:
            base_url = f"{self.base_url}items.asp?Cc=223"
            soup = self.get_page(base_url)
            
            if soup:
                total_pages = self._get_total_pages(soup)
                print(f"Barclays desktops: Found {total_pages} pages")
                
                for page in range(1, total_pages + 1):
                    url = base_url
                    print(f"  Scraping page {page}/{total_pages}...")
                    
                    soup = self.get_page(url)
                    if soup:
                        product_cards = soup.select('.product-item')
                        
                        for card in product_cards:
                            try:
                                name_elem = card.select_one('a')
                                price_elem = card.select_one('.item-price')
                                link_elem = card.select_one('a')
                                img_elem = card.select_one('img')
                                
                                if name_elem and price_elem:
                                    name = name_elem.get_text(strip=True)
                                    
                                    raw_price = price_elem.get_text(strip=True)
                                    price = raw_price.split("per")[0].strip() if "per" in raw_price else raw_price
                                    
                                    product_url = link_elem.get('href') if link_elem else None
                                    if product_url and not product_url.startswith('http'):
                                        product_url = f"{self.base_url}{product_url.lstrip('/')}"
                                        
                                    image = img_elem.get('src') if img_elem else None
                                    if image and not image.startswith('http'):
                                        image = f"{self.base_url}{image.lstrip('/')}"
                                    
                                    products.append(Product(
                                        name=name,
                                        price=price,
                                        url=product_url,
                                        image=image,
                                        source="Barclays"
                                    ))
                            except Exception as e:
                                print(f"Error parsing desktop card: {e}")
                                continue
                        break
        except Exception as e:
            print(f"Error scraping Barclays desktops: {e}")
        
        return products