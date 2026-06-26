import os
import sys

# Ensure backend scrapers can be imported whether this file is run from the repo root or the backend directory.
sys.path.append(os.path.dirname(__file__))

from flask import Flask, jsonify, request
from flask_cors import CORS
from scrapers import (
    ItGalaxyScraper,
    BarclaysScraper,
    NanotekScraper,
    TechzoneScraper,
    SenseScraper,
    ChamaComputersScraper,
    LioComputersScraper
)
from dataclasses import asdict

app = Flask(__name__)
CORS(app)

# Initialize scrapers
scrapers = {
    'itgalaxy': ItGalaxyScraper(),
    'barclays': BarclaysScraper(),
    'nanotek': NanotekScraper(),
    'techzone': TechzoneScraper(),
    'sense': SenseScraper(),
    'chamacomputers': ChamaComputersScraper(),
    'liocomputers': LioComputersScraper()
}

@app.route('/api/laptops', methods=['GET'])
def get_laptops():
    """Get laptop prices from all sources"""
    all_products = []
    source_counts = []
    
    laptop_scrapers = ['itgalaxy', 'barclays', 'nanotek', 'techzone', 'sense', 'chamacomputers']
    
    for scraper_name in laptop_scrapers:
        try:
            scraper = scrapers[scraper_name]
            products = scraper.scrape_laptops()
            all_products.extend([asdict(p) for p in products])
            source_counts.append({
                'source': scraper_name,
                'count': len(products)
            })
        except Exception as e:
            print(f"Error scraping {scraper_name}: {e}")
            source_counts.append({
                'source': scraper_name,
                'count': 0,
                'error': str(e)
            })
    
    return jsonify({
        'success': True,
        'count': len(all_products),
        'source_counts': source_counts,
        'products': all_products
    })

@app.route('/api/desktops', methods=['GET'])
def get_desktops():
    """Get desktop prices from all sources"""
    all_products = []
    
    desktop_scrapers = ['barclays', 'nanotek', 'sense', 'liocomputers']
    
    for scraper_name in desktop_scrapers:
        try:
            scraper = scrapers[scraper_name]
            products = scraper.scrape_desktops()
            all_products.extend([asdict(p) for p in products])
        except Exception as e:
            print(f"Error scraping {scraper_name}: {e}")
    
    return jsonify({
        'success': True,
        'count': len(all_products),
        'products': all_products
    })

@app.route('/api/laptops/<source>', methods=['GET'])
def get_laptops_by_source(source):
    """Get laptop prices from a specific source"""
    if source not in scrapers:
        return jsonify({'success': False, 'error': 'Invalid source'}), 400
    
    try:
        scraper = scrapers[source]
        products = scraper.scrape_laptops()
        return jsonify({
            'success': True,
            'count': len(products),
            'products': [asdict(p) for p in products]
        })
    except Exception as e:
        return jsonify({'success': False, 'error': str(e)}), 500

@app.route('/api/desktops/<source>', methods=['GET'])
def get_desktops_by_source(source):
    """Get desktop prices from a specific source"""
    if source not in scrapers:
        return jsonify({'success': False, 'error': 'Invalid source'}), 400
    
    try:
        scraper = scrapers[source]
        products = scraper.scrape_desktops()
        return jsonify({
            'success': True,
            'count': len(products),
            'products': [asdict(p) for p in products]
        })
    except Exception as e:
        return jsonify({'success': False, 'error': str(e)}), 500

@app.route('/api/sources', methods=['GET'])
def get_sources():
    """Get list of available sources"""
    return jsonify({
        'success': True,
        'sources': {
            'laptops': ['itgalaxy', 'barclays', 'nanotek', 'techzone', 'sense', 'chamacomputers'],
            'desktops': ['barclays', 'nanotek', 'sense', 'liocomputers']
        }
    })

@app.route('/api/health', methods=['GET'])
def health_check():
    """Health check endpoint"""
    return jsonify({'success': True, 'status': 'healthy'})

if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=5000)
