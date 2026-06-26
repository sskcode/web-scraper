import React, { useState, useEffect } from 'react';
import axios from 'axios';

const API_BASE_URL = 'http://localhost:5000/api';

function App() {
  const [activeTab, setActiveTab] = useState('laptops');
  const [products, setProducts] = useState([]);
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState(null);
  const [selectedSource, setSelectedSource] = useState('all');

  const sources = {
    laptops: ['all', 'itgalaxy', 'barclays', 'nanotek', 'techzone', 'sense', 'chamacomputers'],
    desktops: ['all', 'barclays', 'nanotek', 'sense', 'liocomputers']
  };

  const sourceLabels = {
    all: 'All Sources',
    itgalaxy: 'IT Galaxy',
    barclays: 'Barclays',
    nanotek: 'Nanotek',
    techzone: 'Techzone',
    sense: 'Sense',
    chamacomputers: 'Chama Computers',
    liocomputers: 'Lio Computers'
  };

  useEffect(() => {
    fetchProducts();
    // eslint-disable-next-line react-hooks/exhaustive-deps
  }, [activeTab, selectedSource]);

  const fetchProducts = async () => {
    setLoading(true);
    setError(null);
    
    try {
      let url;
      if (selectedSource === 'all') {
        url = `${API_BASE_URL}/${activeTab}`;
      } else {
        url = `${API_BASE_URL}/${activeTab}/${selectedSource}`;
      }
      
      const response = await axios.get(url);
      setProducts(response.data.products || []);
    } catch (err) {
      const backendError = err.response?.data?.error;
      const message = backendError
        ? `Backend error: ${backendError}`
        : err.message || 'Failed to fetch products. Please make sure the backend is running.';
      setError(message);
      console.error('Error fetching products:', err.response || err);
    } finally {
      setLoading(false);
    }
  };

  const handleRefresh = () => {
    fetchProducts();
  };

  return (
    <div className="min-h-screen bg-gradient-to-br from-slate-900 via-blue-900 to-slate-900">
      {/* Header */}
      <header className="bg-slate-800/50 backdrop-blur-sm border-b border-slate-700 sticky top-0 z-50">
        <div className="max-w-7xl mx-auto px-4 py-4">
          <div className="flex flex-col md:flex-row md:items-center md:justify-between gap-4">
            <div>
              <h1 className="text-2xl font-bold text-white">PC & Laptops Price List</h1>
              <p className="text-slate-400 text-sm">Compare prices from local Sri Lankan stores</p>
            </div>
            <button
              onClick={handleRefresh}
              disabled={loading}
              className="px-4 py-2 bg-blue-600 hover:bg-blue-700 text-white rounded-lg font-medium transition-colors disabled:opacity-50 disabled:cursor-not-allowed flex items-center gap-2"
            >
              <svg className="w-5 h-5" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                {loading ? (
                  <path strokeLinecap="round" strokeLinejoin="round" strokeWidth={2} d="M4 4v5h.582m15.356 2A8.001 8.001 0 004.582 9m0 0H9m11 11v-5h-.581m0 0a8.003 8.003 0 01-15.357-2m15.357 2H15" />
                ) : (
                  <path strokeLinecap="round" strokeLinejoin="round" strokeWidth={2} d="M4 4v5h.582m15.356 2A8.001 8.001 0 004.582 9m0 0H9m11 11v-5h-.581m0 0a8.003 8.003 0 01-15.357-2m15.357 2H15" />
                )}
              </svg>
              {loading ? 'Loading...' : 'Refresh'}
            </button>
          </div>
        </div>
      </header>

      <main className="max-w-7xl mx-auto px-4 py-8">
        {/* Tabs */}
        <div className="flex gap-2 mb-6">
          <button
            onClick={() => {
              setActiveTab('laptops');
              setSelectedSource('all');
            }}
            className={`px-6 py-3 rounded-lg font-medium transition-colors ${
              activeTab === 'laptops'
                ? 'bg-blue-600 text-white'
                : 'bg-slate-700 text-slate-300 hover:bg-slate-600'
            }`}
          >
            Laptops
          </button>
          <button
            onClick={() => {
              setActiveTab('desktops');
              setSelectedSource('all');
            }}
            className={`px-6 py-3 rounded-lg font-medium transition-colors ${
              activeTab === 'desktops'
                ? 'bg-blue-600 text-white'
                : 'bg-slate-700 text-slate-300 hover:bg-slate-600'
            }`}
          >
            Desktops
          </button>
        </div>

        {/* Source Filter */}
        <div className="mb-6">
          <label className="block text-slate-400 text-sm mb-2">Filter by Source:</label>
          <div className="flex flex-wrap gap-2">
            {sources[activeTab].map((source) => (
              <button
                key={source}
                onClick={() => setSelectedSource(source)}
                className={`px-4 py-2 rounded-lg text-sm font-medium transition-colors ${
                  selectedSource === source
                    ? 'bg-emerald-600 text-white'
                    : 'bg-slate-700 text-slate-300 hover:bg-slate-600'
                }`}
              >
                {sourceLabels[source]}
              </button>
            ))}
          </div>
        </div>

        {/* Error Message */}
        {error && (
          <div className="bg-red-900/50 border border-red-700 text-red-200 px-4 py-3 rounded-lg mb-6">
            {error}
          </div>
        )}

        {/* Products Grid */}
        {loading ? (
          <div className="text-center py-12">
            <div className="inline-block animate-spin rounded-full h-12 w-12 border-4 border-slate-600 border-t-blue-500"></div>
            <p className="text-slate-400 mt-4">Loading prices...</p>
          </div>
        ) : products.length === 0 ? (
          <div className="text-center py-12">
            <svg className="w-16 h-16 text-slate-600 mx-auto mb-4" fill="none" stroke="currentColor" viewBox="0 0 24 24">
              <path strokeLinecap="round" strokeLinejoin="round" strokeWidth={2} d="M9.172 16.172a4 4 0 015.656 0M9 10h.01M15 10h.01M21 12a9 9 0 11-18 0 9 9 0 0118 0z" />
            </svg>
            <p className="text-slate-400 text-lg">No products found</p>
            <p className="text-slate-500 text-sm mt-2">Try refreshing or selecting a different source</p>
          </div>
        ) : (
          <>
            <div className="mb-4 text-slate-400">
              Found {products.length} {activeTab}
            </div>
            <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-6">
              {products.map((product, index) => (
                <div
                  key={index}
                  className="bg-slate-800/50 backdrop-blur-sm border border-slate-700 rounded-xl overflow-hidden hover:border-blue-500 transition-colors"
                >
                  {product.image && (
                    <div className="aspect-video bg-slate-900 flex items-center justify-center overflow-hidden">
                      <img
                        src={product.image}
                        alt={product.name}
                        className="max-w-full max-h-full object-contain"
                        onError={(e) => {
                          e.target.style.display = 'none';
                        }}
                      />
                    </div>
                  )}
                  <div className="p-4">
                    <div className="flex items-start justify-between gap-2 mb-2">
                      <span className="text-xs font-medium px-2 py-1 bg-blue-600/20 text-blue-400 rounded-full">
                        {product.source}
                      </span>
                    </div>
                    <h3 className="text-white font-semibold mb-2 line-clamp-2" title={product.name}>
                      {product.name}
                    </h3>
                    <p className="text-2xl font-bold text-emerald-400 mb-3">
                      {product.price}
                    </p>
                    {product.url && (
                      <a
                        href={product.url}
                        target="_blank"
                        rel="noopener noreferrer"
                        className="inline-flex items-center gap-2 text-blue-400 hover:text-blue-300 text-sm font-medium"
                      >
                        View Product
                        <svg className="w-4 h-4" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                          <path strokeLinecap="round" strokeLinejoin="round" strokeWidth={2} d="M10 6H6a2 2 0 00-2 2v10a2 2 0 002 2h10a2 2 0 002-2v-4M14 4h6m0 0v6m0-6L10 14" />
                        </svg>
                      </a>
                    )}
                  </div>
                </div>
              ))}
            </div>
          </>
        )}
      </main>

      {/* Footer */}
      <footer className="bg-slate-800/50 backdrop-blur-sm border-t border-slate-700 mt-12">
        <div className="max-w-7xl mx-auto px-4 py-6 text-center text-slate-400 text-sm">
          <p>Prices are scraped from local websites and may not be accurate. Please verify with the actual store.</p>
        </div>
      </footer>
    </div>
  );
}

export default App;
