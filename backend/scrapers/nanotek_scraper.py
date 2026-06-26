from typing import List
from .base_scraper import BaseScraper
from models import Product

class NanotekScraper(BaseScraper):
    def __init__(self):
        super().__init__("https://www.nanotek.lk/")
    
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
            base_url = f"{self.base_url}category/laptop"
            soup = self.get_page(base_url)
            
            if soup:
                total_pages = self._get_total_pages(soup)
                print(f"Nanotek laptops: Found {total_pages} pages")
                
                for page in range(1, total_pages + 1):
                    url = base_url  # Nanotek doesn't use standard pagination
                    print(f"  Scraping page {page}/{total_pages}...")
                    
                    soup = self.get_page(url)
                    if soup:
                        product_cards = soup.select('.ty-catPage-productListItem')
                        
                        for card in product_cards:
                            try:
                                name_elem = card.select_one('.ty-productBlock-title')
                                price_elem = card.select_one('.ty-productBlock-price-retail')
                                link_elem = card.select_one('a[href*="product"]')
                                img_elem = card.select_one('img')
                                
                                if name_elem and price_elem:
                                    name = name_elem.get_text(strip=True)
                                    price = price_elem.get_text(strip=True)
                                    product_url = link_elem.get('href') if link_elem else None
                                    image = img_elem.get('src') if img_elem else None
                                    
                                    products.append(Product(
                                        name=name,
                                        price=price,
                                        url=product_url,
                                        image=image,
                                        source="Nanotek"
                                    ))
                            except Exception as e:
                                print(f"Error parsing product card: {e}")
                                continue
                        break  # Only one page for Nanotek
        except Exception as e:
            print(f"Error scraping Nanotek laptops: {e}")
        
        return products
    
    def scrape_desktops(self) -> List[Product]:
        products = []
        try:
            base_url = f"{self.base_url}product-category/desktops/"
            soup = self.get_page(base_url)
            
            if soup:
                total_pages = self._get_total_pages(soup)
                print(f"Nanotek desktops: Found {total_pages} pages")
                
                for page in range(1, total_pages + 1):
                    url = base_url
                    print(f"  Scraping page {page}/{total_pages}...")
                    
                    soup = self.get_page(url)
                    if soup:
                        product_cards = soup.select('.ty-productBlock-wrap')
                        
                        for card in product_cards:
                            try:
                                name_elem = card.select_one('h1')
                                price_elem = card.select_one('.ty-productBlock-price')
                                link_elem = card.select_one('a[href*="product"]')
                                img_elem = card.select_one('img')
                                
                                if name_elem and price_elem:
                                    name = name_elem.get_text(strip=True)
                                    price = price_elem.get_text(strip=True)
                                    product_url = link_elem.get('href') if link_elem else None
                                    image = img_elem.get('src') if img_elem else None
                                    
                                    products.append(Product(
                                        name=name,
                                        price=price,
                                        url=product_url,
                                        image=image,
                                        source="Nanotek"
                                    ))
                            except Exception as e:
                                print(f"Error parsing product card: {e}")
                                continue
                        break
        except Exception as e:
            print(f"Error scraping Nanotek desktops: {e}")
        
        return products
