/**
 * Aushadi Frontend - Shop Page Component
 */
import React, { useState, useEffect } from 'react';
import axios from 'axios';

export const ShopPage = () => {
  const [medicines, setMedicines] = useState([]);
  const [loading, setLoading] = useState(true);
  const [filter, setFilter] = useState({
    category: '',
    minPrice: 0,
    maxPrice: 10000,
    minRating: 0,
  });

  useEffect(() => {
    fetchMedicines();
  }, [filter]);

  const fetchMedicines = async () => {
    try {
      const response = await axios.post('/api/medications/filter/', filter);
      setMedicines(response.data.results);
      setLoading(false);
    } catch (error) {
      console.error('Error fetching medicines:', error);
      setLoading(false);
    }
  };

  const handleAddToCart = (medicineId) => {
    // Add to cart logic
    console.log('Added to cart:', medicineId);
  };

  if (loading) return <div className="text-center py-8">Loading...</div>;

  return (
    <div className="container mx-auto px-4 py-8">
      <h1 className="text-3xl font-bold mb-8">Shop Medicines</h1>

      <div className="grid grid-cols-4 gap-8">
        {/* Filters */}
        <div className="col-span-1 bg-gray-100 p-6 rounded-lg h-fit">
          <h3 className="font-bold mb-4">Filters</h3>
          
          <div className="mb-4">
            <label className="block text-sm font-medium mb-2">Price Range</label>
            <input 
              type="range" 
              min="0" 
              max="10000" 
              value={filter.maxPrice}
              onChange={(e) => setFilter({...filter, maxPrice: e.target.value})}
              className="w-full"
            />
            <p className="text-sm mt-2">₹0 - ₹{filter.maxPrice}</p>
          </div>

          <div className="mb-4">
            <label className="block text-sm font-medium mb-2">Minimum Rating</label>
            <select 
              value={filter.minRating}
              onChange={(e) => setFilter({...filter, minRating: e.target.value})}
              className="w-full border rounded p-2"
            >
              <option value="0">All</option>
              <option value="3">3+ Stars</option>
              <option value="4">4+ Stars</option>
              <option value="5">5 Stars</option>
            </select>
          </div>

          <button 
            onClick={() => fetchMedicines()}
            className="w-full bg-green-600 text-white py-2 rounded hover:bg-green-700"
          >
            Apply Filters
          </button>
        </div>

        {/* Medicines Grid */}
        <div className="col-span-3">
          <div className="grid grid-cols-1 md:grid-cols-3 gap-6">
            {medicines.map((medicine) => (
              <div key={medicine.id} className="border rounded-lg overflow-hidden shadow-md hover:shadow-lg transition">
                <img src={medicine.image} alt={medicine.name} className="w-full h-48 object-cover" />
                
                <div className="p-4">
                  <h4 className="font-bold text-lg mb-2">{medicine.name}</h4>
                  <p className="text-sm text-gray-600 mb-2">{medicine.generic_name}</p>
                  
                  <div className="flex justify-between items-center mb-4">
                    <div>
                      <p className="text-2xl font-bold text-green-600">₹{medicine.discounted_price}</p>
                      {medicine.discount_percentage > 0 && (
                        <p className="text-sm text-gray-500 line-through">₹{medicine.price}</p>
                      )}
                    </div>
                    <div className="text-yellow-500">⭐ {medicine.rating}</div>
                  </div>

                  <p className="text-xs text-gray-500 mb-4">{medicine.strength} - {medicine.form}</p>

                  <button 
                    onClick={() => handleAddToCart(medicine.id)}
                    className="w-full bg-green-600 text-white py-2 rounded hover:bg-green-700"
                  >
                    Add to Cart
                  </button>
                </div>
              </div>
            ))}
          </div>
        </div>
      </div>
    </div>
  );
};

export default ShopPage;
