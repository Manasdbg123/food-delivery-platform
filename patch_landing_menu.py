import os

project = "frontend/src"

# 1. New Public Landing Page (Swiggy-style Hero Section)
landing_page = """import React from 'react';
import { useNavigate } from 'react-router-dom';
import { Utensils } from 'lucide-react';

const Landing = () => {
  const navigate = useNavigate();

  return (
    <div style={{ minHeight: '100vh', display: 'flex', flexDirection: 'column', fontFamily: 'sans-serif' }}>
      {/* Top Bar */}
      <div style={{ display: 'flex', justifyContent: 'space-between', alignItems: 'center', padding: '20px 40px' }}>
        <div style={{ display: 'flex', alignItems: 'center', gap: '10px' }}>
          <div style={{ backgroundColor: '#fc8019', padding: '8px', borderRadius: '12px', display: 'flex', alignItems: 'center', justifyContent: 'center' }}>
            <Utensils color="white" size={24} />
          </div>
          <span style={{ fontSize: '28px', fontWeight: '900', letterSpacing: '-1px', color: '#fc8019' }}>FoodExpress</span>
        </div>
        <div style={{ display: 'flex', gap: '20px' }}>
          <button onClick={() => navigate('/login')} style={{ padding: '12px 24px', backgroundColor: 'transparent', border: 'none', fontSize: '16px', fontWeight: 'bold', cursor: 'pointer', color: '#3d4152' }}>Login</button>
          <button onClick={() => navigate('/register')} style={{ padding: '12px 24px', backgroundColor: '#000', color: '#fff', border: 'none', borderRadius: '4px', fontSize: '16px', fontWeight: 'bold', cursor: 'pointer' }}>Sign up</button>
        </div>
      </div>

      {/* Hero Section */}
      <div style={{ display: 'flex', flex: 1, padding: '0 40px' }}>
        <div style={{ flex: 1, display: 'flex', flexDirection: 'column', justifyContent: 'center', paddingRight: '40px' }}>
          <h1 style={{ fontSize: '48px', color: '#282c3f', fontWeight: 'bold', margin: '0 0 10px 0', lineHeight: '1.2' }}>Unexpected guests?</h1>
          <h2 style={{ fontSize: '36px', color: '#686b78', fontWeight: 'normal', margin: '0 0 40px 0' }}>Order food from favourite restaurants near you.</h2>
          
          <div style={{ display: 'flex', height: '60px', boxShadow: '0 2px 12px rgba(0,0,0,0.1)' }}>
            <input 
              type="text" 
              placeholder="Enter your delivery location" 
              style={{ flex: 1, padding: '0 20px', fontSize: '18px', border: '1px solid #d4d5d9', borderRight: 'none', outline: 'none' }} 
            />
            <button onClick={() => navigate('/login')} style={{ padding: '0 30px', backgroundColor: '#fc8019', color: '#fff', border: 'none', fontSize: '16px', fontWeight: 'bold', cursor: 'pointer' }}>
              FIND FOOD
            </button>
          </div>
          <p style={{ color: '#a3a5af', marginTop: '30px', fontSize: '14px' }}>POPULAR CITIES IN INDIA</p>
          <p style={{ color: '#686b78', fontWeight: 'bold', fontSize: '14px', lineHeight: '1.8' }}>
            Ahmedabad • Bangalore • Chennai • Delhi • Gurgaon • Hyderabad • Kolkata • Mumbai • Pune & more.
          </p>
        </div>
        <div style={{ flex: 1, backgroundImage: 'url(https://images.unsplash.com/photo-1504674900247-0877df9cc836?w=1000)', backgroundSize: 'cover', backgroundPosition: 'center', borderRadius: '40px 0 0 40px' }}>
        </div>
      </div>
    </div>
  );
};
export default Landing;
"""

# 2. Updated Navbar (Bulletproof CSS Logo)
navbar = """import React, { useState } from 'react';
import { useNavigate } from 'react-router-dom';
import { Search, Percent, HelpCircle, User, ShoppingCart, ChevronDown, Utensils } from 'lucide-react';
import { useCart } from '../context/CartContext';
import { useLocationState } from '../context/LocationContext';

const Navbar = () => {
  const navigate = useNavigate();
  const { cart } = useCart();
  const { city, setCity } = useLocationState();
  const [showLoc, setShowLoc] = useState(false);

  return (
    <header style={{ boxShadow: '0 15px 40px -20px rgba(40,44,63,.15)', position: 'sticky', top: 0, backgroundColor: '#fff', zIndex: 1000 }}>
      <div style={{ maxWidth: '1200px', margin: '0 auto', display: 'flex', alignItems: 'center', justifyContent: 'space-between', padding: '0 20px', height: '80px' }}>
        <div style={{ display: 'flex', alignItems: 'center', gap: '40px' }}>
          
          {/* BULLETPROOF LOGO */}
          <div onClick={() => navigate('/dashboard')} style={{ cursor: 'pointer', display: 'flex', alignItems: 'center', gap: '8px' }}>
            <div style={{ backgroundColor: '#fc8019', padding: '6px', borderRadius: '10px', display: 'flex', alignItems: 'center' }}>
              <Utensils color="white" size={20} />
            </div>
            <span style={{ fontSize: '22px', fontWeight: '900', letterSpacing: '-0.5px', color: '#fc8019' }}>FoodExpress</span>
          </div>

          <div style={{ position: 'relative' }}>
            <div onClick={() => setShowLoc(!showLoc)} style={{ cursor: 'pointer', display: 'flex', alignItems: 'center', gap: '5px', fontSize: '14px' }}>
              <span style={{ fontWeight: 'bold', color: '#3d4152', borderBottom: '2px solid #3d4152' }}>Home</span>
              <span style={{ color: '#686b78', marginLeft: '5px' }}>{city}</span> <ChevronDown size={16} color="#fc8019" />
            </div>
            {showLoc && (
              <div style={{ position: 'absolute', top: '40px', left: 0, background: 'white', padding: '10px', border: '1px solid #e9e9eb', borderRadius: '12px', boxShadow: '0 10px 20px rgba(0,0,0,0.1)', width: '200px' }}>
                {['Bangalore', 'Mumbai', 'Delhi', 'Hyderabad', 'Chennai'].map(c => (
                  <div key={c} onClick={() => { setCity(c); setShowLoc(false); navigate('/dashboard'); }} style={{ padding: '10px', cursor: 'pointer', borderRadius: '8px', color: city === c ? '#fc8019' : '#3d4152', fontWeight: city === c ? 'bold' : 'normal' }}>
                    {c}
                  </div>
                ))}
              </div>
            )}
          </div>
        </div>
        <div style={{ display: 'flex', gap: '35px', fontSize: '16px', fontWeight: '500', color: '#3d4152' }}>
          <div onClick={() => navigate('/search')} style={{ cursor: 'pointer', display: 'flex', alignItems: 'center', gap: '8px' }}><Search size={18} /> Search</div>
          <div onClick={() => navigate('/offers')} style={{ cursor: 'pointer', display: 'flex', alignItems: 'center', gap: '8px' }}><Percent size={18} /> Offers</div>
          <div onClick={() => navigate('/support')} style={{ cursor: 'pointer', display: 'flex', alignItems: 'center', gap: '8px' }}><HelpCircle size={18} /> Help</div>
          <div onClick={() => navigate('/profile')} style={{ cursor: 'pointer', display: 'flex', alignItems: 'center', gap: '8px' }}><User size={18} /> Account</div>
          <div onClick={() => navigate('/cart')} style={{ cursor: 'pointer', display: 'flex', alignItems: 'center', gap: '8px' }}>
            <ShoppingCart size={18} /> Cart {cart.length > 0 && <span style={{ backgroundColor: '#60b246', color: 'white', padding: '2px 6px', borderRadius: '50%', fontSize: '12px' }}>{cart.length}</span>}
          </div>
        </div>
      </div>
    </header>
  );
};
export default Navbar;
"""

# 3. Interactive, Professional Restaurant Menu
menu_page = """import React, { useState } from 'react';
import { useLocation, useNavigate } from 'react-router-dom';
import { useCart } from '../context/CartContext';
import { Star, Clock, Bike, Search } from 'lucide-react';

const RestaurantMenu = () => {
  const { state } = useLocation();
  const navigate = useNavigate();
  const { addToCart } = useCart();
  const [addedItems, setAddedItems] = useState({});

  const handleAdd = (item) => {
    addToCart(item);
    setAddedItems({ ...addedItems, [item.id]: true });
    setTimeout(() => setAddedItems((prev) => ({ ...prev, [item.id]: false })), 2000);
  };

  if (!state) return <div style={{ padding: '40px', textAlign: 'center' }}>Restaurant not found. <button onClick={() => navigate('/dashboard')}>Go Back</button></div>;

  const items = [
    { id: 901, name: "Special Boneless Chicken Biryani", price: 340, desc: "Aromatic basmati rice cooked with secret spices and tender boneless chicken.", v: false, img: "https://images.unsplash.com/photo-1589302168068-964664d93cb0?w=200" },
    { id: 902, name: "Paneer Butter Masala", price: 290, desc: "Soft paneer cubes simmered in a rich, creamy tomato gravy.", v: true, img: "https://images.unsplash.com/photo-1631452180519-c014fe946bc0?w=200" },
    { id: 903, name: "Tandoori Roti", price: 35, desc: "Classic whole wheat bread baked in a clay oven.", v: true, img: "https://images.unsplash.com/photo-1601050690597-df0568f70950?w=200" }
  ];

  return (
    <div style={{ padding: '2rem', maxWidth: '800px', margin: '0 auto', fontFamily: 'sans-serif' }}>
      
      {/* Breadcrumbs */}
      <p style={{ fontSize: '12px', color: '#93959f', marginBottom: '30px' }}>Home / {state.city} / <span style={{ color: '#3d4152' }}>{state.name}</span></p>

      {/* Restaurant Header Card */}
      <div style={{ display: 'flex', justifyContent: 'space-between', alignItems: 'center', paddingBottom: '20px', borderBottom: '1px dashed #d4d5d9' }}>
        <div>
          <h1 style={{ margin: '0 0 8px 0', fontSize: '24px', color: '#282c3f', fontWeight: 'bold' }}>{state.name}</h1>
          <p style={{ margin: '0 0 4px 0', color: '#7e808c', fontSize: '14px' }}>{state.cuisine}</p>
          <p style={{ margin: '0', color: '#7e808c', fontSize: '14px' }}>{state.city} | 2.5 km</p>
        </div>
        <div style={{ border: '1px solid #e9e9eb', borderRadius: '8px', padding: '8px', textAlign: 'center', boxShadow: '0 1px 4px rgba(0,0,0,0.05)' }}>
          <div style={{ display: 'flex', alignItems: 'center', justifyContent: 'center', gap: '4px', color: '#24963f', fontWeight: 'bold', paddingBottom: '8px', borderBottom: '1px solid #e9e9eb' }}>
            <Star size={14} fill="#24963f" /> {state.rating}
          </div>
          <div style={{ fontSize: '11px', color: '#8b8d97', paddingTop: '8px', fontWeight: 'bold' }}>10K+ ratings</div>
        </div>
      </div>

      <div style={{ display: 'flex', alignItems: 'center', gap: '15px', padding: '20px 0', color: '#3e4152', fontWeight: 'bold' }}>
        <div style={{ display: 'flex', alignItems: 'center', gap: '8px' }}><Clock size={18} /> {state.time}</div>
        <div style={{ display: 'flex', alignItems: 'center', gap: '8px' }}><Bike size={18} /> ₹40 Delivery fee will apply</div>
      </div>

      {/* Offers Section */}
      <div style={{ display: 'flex', gap: '15px', overflowX: 'auto', paddingBottom: '20px' }}>
        <div style={{ border: '1px solid #e9e9eb', borderRadius: '8px', padding: '12px', minWidth: '200px', display: 'flex', alignItems: 'center', gap: '10px' }}>
           <div style={{ writingMode: 'vertical-rl', transform: 'rotate(180deg)', fontWeight: 'bold', color: '#fc8019', fontSize: '12px' }}>OFFER</div>
           <div><p style={{ margin: 0, fontWeight: 'bold', color: '#3d4152' }}>{state.offer}</p><p style={{ margin: '4px 0 0 0', fontSize: '11px', color: '#93959f' }}>USE CODE WELCOME</p></div>
        </div>
      </div>

      <hr style={{ border: 'none', height: '10px', backgroundColor: '#f1f1f6', margin: '20px -2rem' }} />

      {/* Menu Filter */}
      <div style={{ display: 'flex', justifyContent: 'space-between', alignItems: 'center', marginBottom: '20px' }}>
        <h3 style={{ margin: 0 }}>Recommended</h3>
        <Search size={20} color="#3d4152" style={{ cursor: 'pointer' }} />
      </div>

      {/* Interactive Menu List */}
      <div style={{ display: 'flex', flexDirection: 'column' }}>
        {items.map((item) => (
          <div key={item.id} style={{ display: 'flex', justifyContent: 'space-between', padding: '30px 0', borderBottom: '1px solid #e9e9eb' }}>
            <div style={{ flex: 1, paddingRight: '40px' }}>
              <div style={{ width: '16px', height: '16px', border: `1px solid ${item.v ? '#0f8a65' : '#e43b4f'}`, display: 'flex', alignItems: 'center', justifyContent: 'center', borderRadius: '4px', marginBottom: '8px' }}>
                <div style={{ width: '8px', height: '8px', backgroundColor: item.v ? '#0f8a65' : '#e43b4f', borderRadius: item.v ? '50%' : '2px' }}></div>
              </div>
              <h3 style={{ margin: '0 0 5px 0', color: '#3d4152', fontSize: '18px' }}>{item.name}</h3>
              <span style={{ color: '#3e4152', fontWeight: '500', fontSize: '15px' }}>₹{item.price}</span>
              <p style={{ margin: '15px 0 0 0', color: '#282c3f', opacity: 0.6, fontSize: '14px', lineHeight: '1.4' }}>{item.desc}</p>
            </div>
            
            <div style={{ position: 'relative', width: '130px', height: '120px' }}>
              <img src={item.img} alt={item.name} style={{ width: '100%', height: '100%', objectFit: 'cover', borderRadius: '12px' }} />
              <button 
                onClick={() => handleAdd(item)}
                style={{ position: 'absolute', bottom: '-10px', left: '50%', transform: 'translateX(-50%)', width: '100px', height: '36px', backgroundColor: '#fff', color: addedItems[item.id] ? '#fc8019' : '#1ba672', border: '1px solid #d4d5d9', borderRadius: '4px', fontWeight: 'bold', cursor: 'pointer', boxShadow: '0 2px 8px rgba(0,0,0,0.1)', fontSize: '14px', transition: 'all 0.2s' }}
              >
                {addedItems[item.id] ? 'ADDED ✓' : 'ADD'}
              </button>
            </div>
          </div>
        ))}
      </div>
    </div>
  );
};
export default RestaurantMenu;
"""

# 4. Patching App.js to set Landing Page as default Route
app_js = """import React from 'react';
import { BrowserRouter as Router, Routes, Route } from 'react-router-dom';
import { CartProvider } from './context/CartContext';
import { LocationProvider } from './context/LocationContext';
import Landing from './pages/Landing';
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
            {/* Public Landing & Auth Routes */}
            <Route path="/" element={<Landing />} />
            <Route path="/login" element={<Login />} />
            <Route path="/register" element={<Register />} />
            
            {/* Protected Platform Routes */}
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
with open(f"{project}/pages/Landing.jsx", "w", encoding="utf-8") as f: f.write(landing_page)
with open(f"{project}/components/Navbar.jsx", "w", encoding="utf-8") as f: f.write(navbar)
with open(f"{project}/pages/RestaurantMenu.jsx", "w", encoding="utf-8") as f: f.write(menu_page)
with open(f"{project}/App.jsx", "w", encoding="utf-8") as f: f.write(app_js)

print("[✓] Public Landing Page added. CSS Logo fixed. Restaurant Menu upgraded.")
