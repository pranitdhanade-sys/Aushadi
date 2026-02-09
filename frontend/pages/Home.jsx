/**
 * Aushadi Frontend - Home Page Component
 */
import React from 'react';

export const HomePage = () => {
  return (
    <div className="bg-gradient-to-r from-green-50 to-cyan-50 min-h-screen">
      {/* Navigation */}
      <nav className="bg-white shadow-md sticky top-0 z-50">
        <div className="container mx-auto px-4 py-4 flex justify-between items-center">
          <h1 className="text-2xl font-bold text-green-600">Aushadi</h1>
          <ul className="flex gap-6">
            <li><a href="/" className="hover:text-green-600">Home</a></li>
            <li><a href="/shop" className="hover:text-green-600">Shop</a></li>
            <li><a href="/blog" className="hover:text-green-600">Blog</a></li>
            <li><a href="/dashboard" className="hover:text-green-600">Dashboard</a></li>
            <li><a href="/cart" className="hover:text-green-600">Cart</a></li>
          </ul>
        </div>
      </nav>

      {/* Hero Section */}
      <section className="container mx-auto px-4 py-16 text-center">
        <h2 className="text-4xl font-bold text-gray-800 mb-4">
          Your Health, Our Priority
        </h2>
        <p className="text-xl text-gray-600 mb-8">
          Buy medicines online with age-wise recommendations and AI prescriber
        </p>
        <button className="bg-green-600 text-white px-8 py-3 rounded-lg hover:bg-green-700">
          Shop Now
        </button>
      </section>

      {/* Features Section */}
      <section className="bg-white py-16">
        <div className="container mx-auto px-4">
          <h3 className="text-3xl font-bold text-center mb-12">Why Choose Aushadi?</h3>
          <div className="grid grid-cols-1 md:grid-cols-3 gap-8">
            <div className="text-center p-6">
              <div className="text-4xl mb-4">🔒</div>
              <h4 className="text-xl font-bold mb-2">Secure & Encrypted</h4>
              <p>SSL encryption, hashed passwords, XSS protection</p>
            </div>
            <div className="text-center p-6">
              <div className="text-4xl mb-4">🧠</div>
              <h4 className="text-xl font-bold mb-2">AI Prescriber</h4>
              <p>Computer vision for prescription reading & AI recommendations</p>
            </div>
            <div className="text-center p-6">
              <div className="text-4xl mb-4">📱</div>
              <h4 className="text-xl font-bold mb-2">SMS & WhatsApp</h4>
              <p>Real-time order updates via SMS and WhatsApp</p>
            </div>
          </div>
        </div>
      </section>

      {/* Footer */}
      <footer className="bg-gray-800 text-white py-8 mt-16">
        <div className="container mx-auto px-4 text-center">
          <p>&copy; 2026 Aushadi. All rights reserved.</p>
        </div>
      </footer>
    </div>
  );
};

export default HomePage;
