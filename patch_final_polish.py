import os

project = "frontend/src"

# 1. Universal Information Page (Handles About, Careers, Terms, etc.)
static_page = """import React from 'react';
import { useParams, useNavigate } from 'react-router-dom';
import { ArrowLeft } from 'lucide-react';

const StaticInfo = () => {
  const { pageId } = useParams();
  const navigate = useNavigate();

  const pageData = {
    'about': { title: 'About FoodExpress', subtitle: 'Driving the future of food delivery.', content: 'FoodExpress is a technology platform that connects customers, restaurant partners, and delivery partners, serving their multiple needs. Customers use our platform to search and discover restaurants, read and write customer generated reviews and view and upload photos, order food delivery, book a table and make payments while dining-out at restaurants.' },
    'careers': { title: 'Careers at FoodExpress', subtitle: 'Join our team.', content: 'We are a team of passionate, driven, and ambitious people who are always looking to solve complex problems. If you are someone who loves to take ownership, learn quickly, and impact millions of lives, check out our open positions on LinkedIn!' },
    'team': { title: 'Our Leadership Team', subtitle: 'The minds behind the magic.', content: 'Our leadership team comprises industry veterans from top tech companies, dedicated to building a sustainable and highly efficient logistics network across India.' },
    'terms': { title: 'Terms & Conditions', subtitle: 'Legal guidelines and platform usage.', content: 'By accessing or using our platform, you agree to be bound by these terms. All restaurant menus, prices, and delivery times are estimates and may vary based on real-world conditions. FoodExpress is not liable for kitchen preparation delays.' },
    'privacy': { title: 'Privacy Policy', subtitle: 'How we handle your data.', content: 'Your privacy is critical to us. We securely encrypt all payment data and do not sell your personal browsing history or location data to third-party marketing agencies.' }
  };

  const data = pageData[pageId] || { title: 'Page Not Found', subtitle: '', content: 'The page you are looking for does not exist.' };

  return (
    <div style={{ backgroundColor: '#f3f4f6', minHeight: 'calc(100vh - 80px)', padding: '40px 20px', fontFamily: 'sans-serif' }}>
      <div style={{ maxWidth: '800px', margin: '0 auto', backgroundColor: '#fff', padding: '40px', borderRadius: '16px', boxShadow: '0 4px 12px rgba(0,0,0,0.05)' }}>
        <button onClick={() => navigate(-1)} style={{ display: 'flex', alignItems: 'center', gap: '8px', padding: '8px 16px', backgroundColor: '#fff', border: '1px solid #d4d5d9', borderRadius: '8px', cursor: 'pointer', marginBottom: '30px', fontWeight: 'bold', color: '#3d4152' }}>
          <ArrowLeft size={18} /> Back
        </button>
        <h1 style={{ fontSize: '40px', color: '#282c3f', margin: '0 0 10px 0', letterSpacing: '-1px' }}>{data.title}</h1>
        <h3 style={{ color: '#fc8019', margin: '0 0 30px 0', fontWeight: 'normal' }}>{data.subtitle}</h3>
        <hr style={{ border: 'none', borderTop: '1px solid #e9e9eb', marginBottom: '30px' }} />
        <p style={{ fontSize: '16px', color: '#686b78', lineHeight: '1.8' }}>{data.content}</p>
      </div>
    </div>
  );
};
export default StaticInfo;
"""

# 2. Fully Clickable Footer
footer = """import React from 'react';
import { useNavigate } from 'react-router-dom';

const Footer = () => {
  const navigate = useNavigate();
  
  const linkStyle = { color: '#808080', fontSize: '15px', lineHeight: '2.5', cursor: 'pointer', transition: 'color 0.2s' };

  return (
    <footer style={{ backgroundColor: '#02060c', color: '#fff', padding: '60px 0', marginTop: 'auto', fontFamily: 'sans-serif' }}>
      <div style={{ maxWidth: '1200px', margin: '0 auto', display: 'grid', gridTemplateColumns: 'repeat(4, 1fr)', gap: '40px', padding: '0 20px' }}>
        <div>
          <div style={{ display: 'flex', alignItems: 'center', gap: '10px', marginBottom: '20px' }}>
            {/* Reliable Logo Fallback */}
            <div style={{ backgroundColor: '#fc8019', color: '#fff', fontWeight: 'bold', fontSize: '24px', padding: '4px 12px', borderRadius: '8px' }}>F</div>
            <span style={{ fontSize: '24px', fontWeight: 'bold', letterSpacing: '-1px' }}>FoodExpress</span>
          </div>
          <p style={{ color: '#808080', fontSize: '14px' }}>© 2026 FoodExpress Technologies</p>
        </div>
        <div>
          <h4 style={{ color: '#fff', marginBottom: '20px', fontSize: '18px' }}>Company</h4>
          <ul style={{ listStyle: 'none', padding: 0 }}>
            <li style={linkStyle} onClick={() => navigate('/info/about')} onMouseOver={(e) => e.target.style.color = '#fff'} onMouseOut={(e) => e.target.style.color = '#808080'}>About Us</li>
            <li style={linkStyle} onClick={() => navigate('/info/careers')} onMouseOver={(e) => e.target.style.color = '#fff'} onMouseOut={(e) => e.target.style.color = '#808080'}>Careers</li>
            <li style={linkStyle} onClick={() => navigate('/info/team')} onMouseOver={(e) => e.target.style.color = '#fff'} onMouseOut={(e) => e.target.style.color = '#808080'}>Team</li>
          </ul>
        </div>
        <div>
          <h4 style={{ color: '#fff', marginBottom: '20px', fontSize: '18px' }}>Contact us</h4>
          <ul style={{ listStyle: 'none', padding: 0 }}>
            <li style={linkStyle} onClick={() => navigate('/support')} onMouseOver={(e) => e.target.style.color = '#fff'} onMouseOut={(e) => e.target.style.color = '#808080'}>Help & Support</li>
            <li style={linkStyle} onClick={() => navigate('/info/partner')} onMouseOver={(e) => e.target.style.color = '#fff'} onMouseOut={(e) => e.target.style.color = '#808080'}>Partner with us</li>
          </ul>
        </div>
        <div>
          <h4 style={{ color: '#fff', marginBottom: '20px', fontSize: '18px' }}>Legal</h4>
          <ul style={{ listStyle: 'none', padding: 0 }}>
            <li style={linkStyle} onClick={() => navigate('/info/terms')} onMouseOver={(e) => e.target.style.color = '#fff'} onMouseOut={(e) => e.target.style.color = '#808080'}>Terms & Conditions</li>
            <li style={linkStyle} onClick={() => navigate('/info/privacy')} onMouseOver={(e) => e.target.style.color = '#fff'} onMouseOut={(e) => e.target.style.color = '#808080'}>Privacy Policy</li>
          </ul>
        </div>
      </div>
    </footer>
  );
};
export default Footer;
"""

# 3. Fixed Dashboard (Reliable Images + Functional Category Clicks)
dashboard_page = """import React, { useState, useEffect } from 'react';
import { useNavigate } from 'react-router-dom';
import { useLocationState } from '../context/LocationContext';
import { SlidersHorizontal, ChevronDown, Star } from 'lucide-react';

const Dashboard = () => {
  const navigate = useNavigate();
  const { city } = useLocationState();
  const [restaurants, setRestaurants] = useState([]);
  const [activeFilter, setActiveFilter] = useState('Relevance');

  // Load from LocalStorage if available, else use fallback
  const [allRestaurants, setAllRestaurants] = useState([
    {"id": 1, "city": "Bangalore", "name": "Meghana Foods", "cuisine": "Biryani, Andhra", "offer": "₹150 OFF", "rating": 4.5, "time": "30 min", "img": "https://images.unsplash.com/photo-1631515243349-e0cb75fb8d3a?w=500", "veg": false},
    {"id": 2, "city": "Bangalore", "name": "Truffles", "cuisine": "Burgers, American", "offer": "FREE DELIVERY", "rating": 4.2, "time": "25 min", "img": "https://images.unsplash.com/photo-1568901346375-23c9450c58cd?w=500", "veg": false},
    {"id": 3, "city": "Bangalore", "name": "Rameshwaram Cafe", "cuisine": "South Indian, Veg", "offer": "20% OFF", "rating": 4.6, "time": "20 min", "img": "https://images.unsplash.com/photo-1610192244261-3f33de3f55e4?w=500", "veg": true},
    {"id": 7, "city": "Delhi", "name": "Karim's", "cuisine": "Mughlai, North Indian", "offer": "10% OFF", "rating": 4.7, "time": "40 min", "img": "https://images.unsplash.com/photo-1610970881699-44a5587cbd0f?w=500", "veg": false},
    {"id": 9, "city": "Delhi", "name": "Big Chill", "cuisine": "Italian, Pizzas", "offer": "GUILT FREE", "rating": 4.6, "time": "35 min", "img": "https://images.unsplash.com/photo-1513104890138-7c749659a591?w=500", "veg": true}
  ]);

  useEffect(() => {
    let filtered = allRestaurants.filter(r => r.city === city);
    if (activeFilter === 'Rating 4.0+') filtered = filtered.filter(r => r.rating >= 4.0);
    if (activeFilter === 'Pure Veg') filtered = filtered.filter(r => r.veg === true);
    if (activeFilter === 'Fast Delivery') filtered = filtered.filter(r => parseInt(r.time) <= 25);
    
    // Check if the filter is a specific category (e.g. Biryani)
    if (['Biryani', 'Pizzas', 'Burgers', 'South Indian'].includes(activeFilter)) {
        filtered = filtered.filter(r => r.cuisine.includes(activeFilter));
    }
    
    setRestaurants(filtered);
  }, [city, activeFilter, allRestaurants]);

  // Reliable Unsplash URLs for Categories (No hotlink blocking)
  const categories = [
    { name: 'Biryani', img: 'https://images.unsplash.com/photo-1589302168068-964664d93cb0?w=200&h=200&fit=crop' },
    { name: 'Pizzas', img: 'https://images.unsplash.com/photo-1513104890138-7c749659a591?w=200&h=200&fit=crop' },
    { name: 'Burgers', img: 'https://images.unsplash.com/photo-1568901346375-23c9450c58cd?w=200&h=200&fit=crop' },
    { name: 'South Indian', img: 'https://images.unsplash.com/photo-1610192244261-3f33de3f55e4?w=200&h=200&fit=crop' }
  ];

  return (
    <div style={{ padding: '2rem', maxWidth: '1200px', margin: '0 auto', fontFamily: 'sans-serif' }}>
      
      {/* 1. Functional Category Filter Carousel */}
      <div style={{ marginBottom: '40px', borderBottom: '1px solid #f0f0f5', paddingBottom: '30px' }}>
        <h2 style={{ fontSize: '24px', fontWeight: 'bold', color: '#02060c', marginBottom: '20px' }}>What's on your mind?</h2>
        <div style={{ display: 'flex', gap: '30px', overflowX: 'auto', paddingBottom: '10px' }}>
          {categories.map(cat => (
            <div 
              key={cat.name} 
              onClick={() => setActiveFilter(activeFilter === cat.name ? 'Relevance' : cat.name)}
              style={{ minWidth: '120px', cursor: 'pointer', textAlign: 'center', transition: 'transform 0.2s', opacity: activeFilter === cat.name ? 1 : 0.8 }} 
              onMouseOver={(e) => e.currentTarget.style.transform = 'scale(1.05)'} 
              onMouseOut={(e) => e.currentTarget.style.transform = 'scale(1)'}
            >
              <img src={cat.img} alt={cat.name} style={{ width: '100px', height: '100px', borderRadius: '50%', objectFit: 'cover', border: activeFilter === cat.name ? '4px solid #fc8019' : 'none' }} />
              <p style={{ marginTop: '10px', fontWeight: 'bold', color: '#3d4152' }}>{cat.name}</p>
            </div>
          ))}
        </div>
      </div>

      {/* 2. Restaurant Filters */}
      <h2 style={{ fontSize: '24px', fontWeight: 'bold', color: '#02060c', marginBottom: '20px' }}>Restaurants with online food delivery in {city}</h2>
      <div style={{ display: 'flex', gap: '12px', marginBottom: '30px', flexWrap: 'wrap' }}>
        {['Relevance', 'Fast Delivery', 'Rating 4.0+', 'Pure Veg'].map(filter => (
          <FilterPill key={filter} label={filter} active={activeFilter === filter} onClick={() => setActiveFilter(filter)} />
        ))}
      </div>
      
      {/* 3. Professional Grid */}
      {restaurants.length === 0 ? (
        <div style={{ textAlign: 'center', padding: '50px', color: '#686b78', border: '1px dashed #d4d5d9', borderRadius: '12px' }}>
           <h3>No {activeFilter !== 'Relevance' ? activeFilter : ''} restaurants available in {city}.</h3>
           <p>Try changing your location or resetting filters.</p>
           <button onClick={() => setActiveFilter('Relevance')} style={{ marginTop: '15px', padding: '10px 20px', backgroundColor: '#fc8019', color: '#fff', border: 'none', borderRadius: '8px', cursor: 'pointer', fontWeight: 'bold' }}>Clear Filters</button>
        </div>
      ) : (
        <div style={{ display: 'grid', gridTemplateColumns: 'repeat(auto-fill, minmax(260px, 1fr))', gap: '32px' }}>
          {restaurants.map((res) => (
            <div key={res.id} onClick={() => navigate(`/restaurant/${res.id}`, { state: res })} style={{ cursor: 'pointer', transition: 'transform 0.1s' }} onMouseOver={(e) => e.currentTarget.style.transform = 'scale(0.96)'} onMouseOut={(e) => e.currentTarget.style.transform = 'scale(1)'}>
              <div style={{ position: 'relative', borderRadius: '16px', overflow: 'hidden', height: '180px', boxShadow: '0 2px 8px rgba(0,0,0,0.1)' }}>
                <img src={res.img} alt={res.name} style={{ width: '100%', height: '100%', objectFit: 'cover' }} />
                <div style={{ position: 'absolute', bottom: 0, left: 0, right: 0, background: 'linear-gradient(rgba(0,0,0,0), rgba(0,0,0,0.9))', padding: '25px 12px 8px 12px' }}>
                  <span style={{ color: '#fff', fontSize: '18px', fontWeight: '900', letterSpacing: '-0.5px' }}>{res.offer}</span>
                </div>
              </div>
              <div style={{ padding: '12px 4px' }}>
                <h3 style={{ margin: '0 0 4px 0', fontSize: '18px', color: '#02060c', fontWeight: 'bold' }}>{res.name}</h3>
                <div style={{ display: 'flex', alignItems: 'center', gap: '8px', fontSize: '15px', fontWeight: 'bold', color: '#02060c' }}>
                  <div style={{ backgroundColor: '#24963f', color: 'white', borderRadius: '50%', width: '20px', height: '20px', display: 'flex', alignItems: 'center', justifyContent: 'center' }}>
                    <Star size={12} fill="white" />
                  </div>
                  <span>{res.rating}</span>
                  <span style={{ color: '#02060c', fontWeight: 'bold' }}>• {res.time}</span>
                </div>
                <p style={{ margin: '4px 0 0 0', color: '#02060c', opacity: 0.6, fontSize: '15px', overflow: 'hidden', textOverflow: 'ellipsis', whiteSpace: 'nowrap' }}>{res.cuisine}</p>
              </div>
            </div>
          ))}
        </div>
      )}
    </div>
  );
};

const FilterPill = ({ label, active, onClick }) => (
  <button onClick={onClick} style={{ padding: '8px 16px', backgroundColor: active ? '#3d4152' : '#fff', color: active ? '#fff' : '#3d4152', border: `1px solid ${active ? '#3d4152' : '#d4d5d9'}`, borderRadius: '18px', fontSize: '14px', fontWeight: '600', cursor: 'pointer', transition: 'all 0.2s', boxShadow: '0 2px 4px rgba(0,0,0,0.02)' }}>
    {label}
  </button>
);
export default Dashboard;
"""

# 4. App Router Patch (Add Dynamic Route for StaticInfo)
app_js = """import React from 'react';
import { BrowserRouter as Router, Routes, Route, Navigate } from 'react-router-dom';
import { CartProvider } from './context/CartContext';
import { LocationProvider } from './context/LocationContext';
import Navbar from './components/Navbar';
import Dashboard from './pages/Dashboard';
import RestaurantMenu from './pages/RestaurantMenu';
import Search from './pages/Search';
import Offers from './pages/Offers';
import Profile from './pages/Profile';
import Cart from './pages/Cart';
import Login from './pages/Login';
import Register from './pages/Register';
import Dineout from './pages/Dineout';
import Help from './pages/Help';
import OrderTracking from './pages/OrderTracking';
import StaticInfo from './pages/StaticInfo';
import Footer from './components/Footer';

function App() {
  return (
    <LocationProvider>
      <CartProvider>
        <Router>
          <Routes>
            <Route path="/login" element={<Login />} />
            <Route path="/register" element={<Register />} />
            <Route path="/*" element={
              <div style={{ backgroundColor: '#f3f4f6', minHeight: '100vh', display: 'flex', flexDirection: 'column' }}>
                <Navbar />
                <div style={{ backgroundColor: '#fff', flex: 1 }}>
                  <Routes>
                    <Route path="/dashboard" element={<Dashboard />} />
                    <Route path="/dineout" element={<Dineout />} />
                    <Route path="/support" element={<Help />} />
                    <Route path="/tracking" element={<OrderTracking />} />
                    <Route path="/restaurant/:id" element={<RestaurantMenu />} />
                    <Route path="/search" element={<Search />} />
                    <Route path="/offers" element={<Offers />} />
                    <Route path="/profile" element={<Profile />} />
                    <Route path="/cart" element={<Cart />} />
                    <Route path="/info/:pageId" element={<StaticInfo />} />
                    <Route path="/" element={<Navigate to="/login" replace />} />
                  </Routes>
                </div>
                <Footer />
              </div>
            } />
          </Routes>
        </Router>
      </CartProvider>
    </LocationProvider>
  );
}
export default App;
"""

os.makedirs(f"{project}/pages", exist_ok=True)
with open(f"{project}/pages/StaticInfo.jsx", "w", encoding="utf-8") as f: f.write(static_page)
with open(f"{project}/components/Footer.jsx", "w", encoding="utf-8") as f: f.write(footer)
with open(f"{project}/pages/Dashboard.jsx", "w", encoding="utf-8") as f: f.write(dashboard_page)
with open(f"{project}/App.jsx", "w", encoding="utf-8") as f: f.write(app_js)

print("[✓] Broken images replaced. Categories are now clickable filters. Footer routed to dynamic info pages.")
