from typing import List
from .base_scraper import BaseScraper
from models import Product

class LioComputersScraper(BaseScraper):
    def __init__(self):
        super().__init__("https://liocomputers.com/")
    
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
        # Lio Computers focuses on desktops
        return []
    
    def scrape_desktops(self) -> List[Product]:
        products = []
        try:
            base_url = f"{self.base_url}product-category/desktops/desktop-pcs/office-desktops/"
            soup = self.get_page(base_url)
            
            if soup:
                total_pages = self._get_total_pages(soup)
                print(f"Lio Computers desktops: Found {total_pages} pages")
                
                for page in range(1, total_pages + 1):
                    url = f"{base_url}page/{page}/" if page > 1 else base_url
                    print(f"  Scraping page {page}/{total_pages}...")
                    
                    soup = self.get_page(url)
                    if soup:
                        # Use ul.products li.product structure for WooCommerce
                        product_cards = soup.select('ul.products li.product')
                        
                        for card in product_cards:
                            try:
                                name_elem = card.select_one('.woocommerce-loop-product__title')
                                price_elem = card.select_one('.woocommerce-Price-amount')
                                link_elem = card.select_one('a.woocommerce-LoopProduct-link')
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
                                        source="Lio Computers"
                                    ))
                            except Exception as e:
                                print(f"Error parsing product card: {e}")
                                continue
        except Exception as e:
            print(f"Error scraping Lio Computers desktops: {e}")
        
        return products
