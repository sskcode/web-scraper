# PC Price List - Sri Lanka

A web application to scrape and compare PC prices from local Sri Lankan electronics stores.

## Features

- **Laptop Prices**: Compare laptop prices from 6 local stores
  - IT Galaxy
  - Barclays
  - Nanotek
  - Techzone
  - Sense
  - Chama Computers

- **Desktop Prices**: Compare desktop prices from 4 local stores
  - Barclays
  - Nanotek
  - Sense
  - Lio Computers

- **Modern UI**: Clean, responsive interface built with React and TailwindCSS
- **Real-time Scraping**: Fetches latest prices directly from store websites
- **Filter by Source**: View prices from specific stores or all at once

## Tech Stack

### Backend
- Python 3.8+
- Flask (Web framework)
- BeautifulSoup4 (Web scraping)
- Requests (HTTP library)
- Flask-CORS (Cross-origin resource sharing)

### Frontend
- React 18
- TailwindCSS (Styling)
- Axios (HTTP client)

## Project Structure

```
realtime_pc_price_list/
├── backend/
│   ├── app.py                 # Flask application with API endpoints
│   ├── models.py              # Data models
│   ├── requirements.txt      # Python dependencies
│   └── scrapers/
│       ├── __init__.py
│       ├── base_scraper.py    # Base scraper class
│       ├── itgalaxy_scraper.py
│       ├── barclays_scraper.py
│       ├── nanotek_scraper.py
│       ├── techzone_scraper.py
│       ├── sense_scraper.py
│       ├── chamacomputers_scraper.py
│       └── liocomputers_scraper.py
└── frontend/
    ├── package.json
    ├── tailwind.config.js
    ├── postcss.config.js
    ├── public/
    │   └── index.html
    └── src/
        ├── index.js
        ├── index.css
        └── App.jsx
```

## Setup Instructions

### Backend Setup

1. Navigate to the backend directory:
```bash
cd backend
```

2. Create a virtual environment (recommended):
```bash
python -m venv venv
```

3. Activate the virtual environment:
- Windows:
```bash
venv\Scripts\activate
```
- Linux/Mac:
```bash
source venv/bin/activate
```

4. Install dependencies:
```bash
pip install -r requirements.txt
```

5. Run the Flask server:
```bash
python app.py
```

The backend will run on `http://localhost:5000`

### Frontend Setup

1. Navigate to the frontend directory:
```bash
cd frontend
```

2. Install dependencies:
```bash
npm install
```

3. Start the React development server:
```bash
npm start
```

The frontend will run on `http://localhost:3000`

## API Endpoints

- `GET /api/laptops` - Get all laptop prices
- `GET /api/laptops/<source>` - Get laptop prices from specific source
- `GET /api/desktops` - Get all desktop prices
- `GET /api/desktops/<source>` - Get desktop prices from specific source
- `GET /api/sources` - Get list of available sources
- `GET /api/health` - Health check

## Usage

1. Start both the backend and frontend servers
2. Open your browser to `http://localhost:3000`
3. Switch between Laptops and Desktops tabs
4. Filter by specific store or view all stores
5. Click "Refresh" to fetch latest prices
6. Click "View Product" to visit the original store page

## Notes

- Scraping may take some time as it fetches data from multiple websites
- Some websites may block scraping or have anti-bot measures
- Prices may not be real-time and should be verified with the actual store
- The scrapers use generic selectors that may need adjustment if website structures change

## Troubleshooting

If no products are displayed:
1. Check that the backend is running on port 5000
2. Check browser console for errors
3. Some websites may be temporarily down or blocking requests
4. Try refreshing the page

## Future Improvements

- Add caching to reduce scraping frequency
- Implement price history tracking
- Add price comparison features
- Support for more product categories
- Email alerts for price drops
