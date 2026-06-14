import React, { useState, useEffect } from 'react';
import { useNavigate } from 'react-router-dom';
import { useLocationState } from '../context/LocationContext';
import { SlidersHorizontal, ChevronDown, Star } from 'lucide-react';

const Dashboard = () => {
  const navigate = useNavigate();
  const { city } = useLocationState();
  const [restaurants, setRestaurants] = useState([]);
  const [activeFilter, setActiveFilter] = useState('Relevance');

  // The Full 50-Restaurant Database (10 per city)
  const allRestaurants = [
    // BANGALORE
    { id: 1, city: "Bangalore", name: "Meghana Foods", cuisine: "Biryani, Mughlai", offer: "₹150 OFF ABOVE ₹299", rating: 4.5, time: "30 min", img: "https://images.unsplash.com/photo-1631515243349-e0cb75fb8d3a?w=500", veg: false },
    { id: 2, city: "Bangalore", name: "Truffles", cuisine: "Burgers, American", offer: "FREE DELIVERY", rating: 4.2, time: "25 min", img: "https://images.unsplash.com/photo-1568901346375-23c9450c58cd?w=500", veg: false },
    { id: 3, city: "Bangalore", name: "Rameshwaram Cafe", cuisine: "South Indian, Veg", offer: "20% OFF UPTO ₹50", rating: 4.6, time: "20 min", img: "https://images.unsplash.com/photo-1610192244261-3f33de3f55e4?w=500", veg: true },
    { id: 4, city: "Bangalore", name: "Empire", cuisine: "Italian, Pizzas", offer: "₹100 OFF ABOVE ₹499", rating: 4.0, time: "40 min", img: "https://images.unsplash.com/photo-1513104890138-7c749659a591?w=500", veg: false },
    { id: 5, city: "Bangalore", name: "Corner House", cuisine: "Desserts, Bakery", offer: "BUY 1 GET 1 FREE", rating: 4.7, time: "15 min", img: "https://images.unsplash.com/photo-1557142046-c704a3adf364?w=500", veg: true },
    { id: 6, city: "Bangalore", name: "Nagarjuna", cuisine: "North Indian, Thali", offer: "₹120 OFF ABOVE ₹399", rating: 4.1, time: "35 min", img: "https://images.unsplash.com/photo-1610970881699-44a5587cbd0f?w=500", veg: false },
    { id: 7, city: "Bangalore", name: "Toit", cuisine: "Chinese, Asian", offer: "10% OFF", rating: 3.9, time: "30 min", img: "https://images.unsplash.com/photo-1563245372-f21724e3856d?w=500", veg: false },
    { id: 8, city: "Bangalore", name: "Leon Grill", cuisine: "Fast Food, Snacks", offer: "FREE ITEM", rating: 4.3, time: "25 min", img: "https://images.unsplash.com/photo-1606755962773-d324e0a13086?w=500", veg: false },
    { id: 9, city: "Bangalore", name: "A2B", cuisine: "Healthy Food, Salads", offer: "GUILT FREE OPTIONS", rating: 4.4, time: "20 min", img: "https://images.unsplash.com/photo-1512621776951-a57141f2eefd?w=500", veg: true },
    { id: 10, city: "Bangalore", name: "Hole in the Wall", cuisine: "Seafood, Regional", offer: "₹200 OFF ABOVE ₹999", rating: 4.5, time: "45 min", img: "https://images.unsplash.com/photo-1615141982883-c7da0e69f58f?w=500", veg: false },

    // MUMBAI
    { id: 11, city: "Mumbai", name: "Leopold Cafe", cuisine: "Biryani, Mughlai", offer: "₹150 OFF ABOVE ₹299", rating: 4.5, time: "30 min", img: "https://images.unsplash.com/photo-1633945274405-b6c8069047b0?w=500", veg: false },
    { id: 12, city: "Mumbai", name: "Bademiya", cuisine: "Burgers, American", offer: "FREE DELIVERY", rating: 4.2, time: "25 min", img: "https://images.unsplash.com/photo-1555396273-367ea4eb4db5?w=500", veg: false },
    { id: 13, city: "Mumbai", name: "Britannia & Co", cuisine: "South Indian, Veg", offer: "20% OFF UPTO ₹50", rating: 4.6, time: "20 min", img: "https://images.unsplash.com/photo-1563379091339-03b21ab4a4f8?w=500", veg: false },
    { id: 14, city: "Mumbai", name: "Gajalee", cuisine: "Italian, Pizzas", offer: "₹100 OFF ABOVE ₹499", rating: 4.0, time: "40 min", img: "https://images.unsplash.com/photo-1513104890138-7c749659a591?w=500", veg: false },
    { id: 15, city: "Mumbai", name: "Kyani & Co", cuisine: "Desserts, Bakery", offer: "BUY 1 GET 1 FREE", rating: 4.7, time: "15 min", img: "https://images.unsplash.com/photo-1605197132836-ce06c8cba3e5?w=500", veg: true },
    { id: 16, city: "Mumbai", name: "Theobroma", cuisine: "North Indian, Thali", offer: "₹120 OFF ABOVE ₹399", rating: 4.1, time: "35 min", img: "https://images.unsplash.com/photo-1546833999-b9f581a1996d?w=500", veg: true },
    { id: 17, city: "Mumbai", name: "Burger King", cuisine: "Chinese, Asian", offer: "10% OFF", rating: 3.9, time: "30 min", img: "https://images.unsplash.com/photo-1563245372-f21724e3856d?w=500", veg: false },
    { id: 18, city: "Mumbai", name: "Pizza Express", cuisine: "Fast Food, Snacks", offer: "FREE ITEM", rating: 4.3, time: "25 min", img: "https://images.unsplash.com/photo-1606755962773-d324e0a13086?w=500", veg: true },
    { id: 19, city: "Mumbai", name: "Yauatcha", cuisine: "Healthy Food, Salads", offer: "GUILT FREE OPTIONS", rating: 4.4, time: "20 min", img: "https://images.unsplash.com/photo-1512621776951-a57141f2eefd?w=500", veg: true },
    { id: 20, city: "Mumbai", name: "Bastian", cuisine: "Seafood, Regional", offer: "₹200 OFF ABOVE ₹999", rating: 4.5, time: "45 min", img: "https://images.unsplash.com/photo-1615141982883-c7da0e69f58f?w=500", veg: false },

    // DELHI
    { id: 21, city: "Delhi", name: "Karims", cuisine: "Biryani, Mughlai", offer: "₹150 OFF ABOVE ₹299", rating: 4.7, time: "30 min", img: "https://images.unsplash.com/photo-1589302168068-964664d93cb0?w=500", veg: false },
    { id: 22, city: "Delhi", name: "Bukhara", cuisine: "North Indian", offer: "FREE DELIVERY", rating: 4.8, time: "45 min", img: "https://images.unsplash.com/photo-1610970881699-44a5587cbd0f?w=500", veg: false },
    { id: 23, city: "Delhi", name: "Big Chill", cuisine: "Italian, Desserts", offer: "20% OFF UPTO ₹50", rating: 4.6, time: "35 min", img: "https://images.unsplash.com/photo-1513104890138-7c749659a591?w=500", veg: false },
    { id: 24, city: "Delhi", name: "Rajinder Da Dhaba", cuisine: "North Indian, Fast Food", offer: "₹100 OFF ABOVE ₹499", rating: 4.3, time: "40 min", img: "https://images.unsplash.com/photo-1606755962773-d324e0a13086?w=500", veg: false },
    { id: 25, city: "Delhi", name: "Haldirams", cuisine: "Desserts, Bakery, Veg", offer: "BUY 1 GET 1 FREE", rating: 4.4, time: "25 min", img: "https://images.unsplash.com/photo-1557142046-c704a3adf364?w=500", veg: true },
    { id: 26, city: "Delhi", name: "Nirulas", cuisine: "Fast Food, Snacks", offer: "₹120 OFF ABOVE ₹399", rating: 4.1, time: "30 min", img: "https://images.unsplash.com/photo-1568901346375-23c9450c58cd?w=500", veg: true },
    { id: 27, city: "Delhi", name: "Indian Accent", cuisine: "Modern Indian", offer: "10% OFF", rating: 4.9, time: "50 min", img: "https://images.unsplash.com/photo-1546833999-b9f581a1996d?w=500", veg: false },
    { id: 28, city: "Delhi", name: "Diggin", cuisine: "Italian, Continental", offer: "FREE ITEM", rating: 4.5, time: "35 min", img: "https://images.unsplash.com/photo-1604908176997-125f25cc6f3d?w=500", veg: true },
    { id: 29, city: "Delhi", name: "Social", cuisine: "Continental, Asian", offer: "GUILT FREE OPTIONS", rating: 4.2, time: "40 min", img: "https://images.unsplash.com/photo-1512621776951-a57141f2eefd?w=500", veg: false },
    { id: 30, city: "Delhi", name: "Kake Da Hotel", cuisine: "North Indian, Mughlai", offer: "₹200 OFF ABOVE ₹999", rating: 4.3, time: "30 min", img: "https://images.unsplash.com/photo-1585937421612-70a008356fbe?w=500", veg: false },

    // HYDERABAD
    { id: 31, city: "Hyderabad", name: "Paradise", cuisine: "Biryani, Mughlai", offer: "₹150 OFF ABOVE ₹299", rating: 4.1, time: "30 min", img: "https://images.unsplash.com/photo-1631515243349-e0cb75fb8d3a?w=500", veg: false },
    { id: 32, city: "Hyderabad", name: "Bawarchi", cuisine: "Biryani, Indian", offer: "FREE DELIVERY", rating: 4.3, time: "35 min", img: "https://images.unsplash.com/photo-1589302168068-964664d93cb0?w=500", veg: false },
    { id: 33, city: "Hyderabad", name: "Cafe Bahar", cuisine: "Biryani, Desserts", offer: "20% OFF UPTO ₹50", rating: 4.4, time: "25 min", img: "https://images.unsplash.com/photo-1563379091339-03b21ab4a4f8?w=500", veg: false },
    { id: 34, city: "Hyderabad", name: "Shah Ghouse", cuisine: "Mughlai, Biryani", offer: "₹100 OFF ABOVE ₹499", rating: 4.2, time: "40 min", img: "https://images.unsplash.com/photo-1610970881699-44a5587cbd0f?w=500", veg: false },
    { id: 35, city: "Hyderabad", name: "Karachi Bakery", cuisine: "Desserts, Bakery", offer: "BUY 1 GET 1 FREE", rating: 4.6, time: "20 min", img: "https://images.unsplash.com/photo-1557142046-c704a3adf364?w=500", veg: true },
    { id: 36, city: "Hyderabad", name: "Chutneys", cuisine: "South Indian, Veg", offer: "₹120 OFF ABOVE ₹399", rating: 4.5, time: "30 min", img: "https://images.unsplash.com/photo-1610192244261-3f33de3f55e4?w=500", veg: true },
    { id: 37, city: "Hyderabad", name: "Pista House", cuisine: "Biryani, Desserts", offer: "10% OFF", rating: 4.3, time: "35 min", img: "https://images.unsplash.com/photo-1596803244618-8dbee441d70b?w=500", veg: false },
    { id: 38, city: "Hyderabad", name: "Minerva Coffee", cuisine: "South Indian, Beverages", offer: "FREE ITEM", rating: 4.4, time: "25 min", img: "https://images.unsplash.com/photo-1461023058943-07cb1ce13d10?w=500", veg: true },
    { id: 39, city: "Hyderabad", name: "Absolute Barbecues", cuisine: "BBQ, North Indian", offer: "GUILT FREE OPTIONS", rating: 4.5, time: "45 min", img: "https://images.unsplash.com/photo-1546833999-b9f581a1996d?w=500", veg: false },
    { id: 40, city: "Hyderabad", name: "Flechazo", cuisine: "Asian, Mediterranean", offer: "₹200 OFF ABOVE ₹999", rating: 4.4, time: "40 min", img: "https://images.unsplash.com/photo-1513104890138-7c749659a591?w=500", veg: false },

    // CHENNAI
    { id: 41, city: "Chennai", name: "Murugan Idli", cuisine: "South Indian, Veg", offer: "₹150 OFF ABOVE ₹299", rating: 4.6, time: "25 min", img: "https://images.unsplash.com/photo-1610192244261-3f33de3f55e4?w=500", veg: true },
    { id: 42, city: "Chennai", name: "Anjappar", cuisine: "Chettinad, Biryani", offer: "FREE DELIVERY", rating: 4.2, time: "35 min", img: "https://images.unsplash.com/photo-1631515243349-e0cb75fb8d3a?w=500", veg: false },
    { id: 43, city: "Chennai", name: "Saravana Bhavan", cuisine: "South Indian, Veg", offer: "20% OFF UPTO ₹50", rating: 4.4, time: "30 min", img: "https://images.unsplash.com/photo-1589301760014-d929f39ce9b1?w=500", veg: true },
    { id: 44, city: "Chennai", name: "Sangeetha", cuisine: "South Indian, Veg", offer: "₹100 OFF ABOVE ₹499", rating: 4.5, time: "25 min", img: "https://images.unsplash.com/photo-1601050690597-df0568f70950?w=500", veg: true },
    { id: 45, city: "Chennai", name: "Ambur Star", cuisine: "Biryani, Regional", offer: "BUY 1 GET 1 FREE", rating: 4.3, time: "40 min", img: "https://images.unsplash.com/photo-1563379091339-03b21ab4a4f8?w=500", veg: false },
    { id: 46, city: "Chennai", name: "Nair Mess", cuisine: "South Indian, Seafood", offer: "₹120 OFF ABOVE ₹399", rating: 4.6, time: "35 min", img: "https://images.unsplash.com/photo-1615141982883-c7da0e69f58f?w=500", veg: false },
    { id: 47, city: "Chennai", name: "Writers Cafe", cuisine: "Continental, Bakery", offer: "10% OFF", rating: 4.5, time: "30 min", img: "https://images.unsplash.com/photo-1557142046-c704a3adf364?w=500", veg: false },
    { id: 48, city: "Chennai", name: "Ente Keralam", cuisine: "Kerala, South Indian", offer: "FREE ITEM", rating: 4.4, time: "45 min", img: "https://images.unsplash.com/photo-1604908176997-125f25cc6f3d?w=500", veg: false },
    { id: 49, city: "Chennai", name: "Dindigul Thalappakatti", cuisine: "Biryani, South Indian", offer: "GUILT FREE OPTIONS", rating: 4.2, time: "40 min", img: "https://images.unsplash.com/photo-1585937421612-70a008356fbe?w=500", veg: false },
    { id: 50, city: "Chennai", name: "Absolute Barbecues", cuisine: "BBQ, North Indian", offer: "₹200 OFF ABOVE ₹999", rating: 4.5, time: "50 min", img: "https://images.unsplash.com/photo-1546833999-b9f581a1996d?w=500", veg: false }
  ];

  useEffect(() => {
    let filtered = allRestaurants.filter(r => r.city === city);
    if (activeFilter === 'Rating 4.0+') filtered = filtered.filter(r => r.rating >= 4.0);
    if (activeFilter === 'Pure Veg') filtered = filtered.filter(r => r.veg === true);
    if (activeFilter === 'Fast Delivery') filtered = filtered.filter(r => parseInt(r.time) <= 25);

    // Category Filter logic
    if (['Biryani', 'Pizzas', 'Burgers', 'South Indian'].includes(activeFilter)) {
      filtered = filtered.filter(r => r.cuisine.includes(activeFilter));
    }

    setRestaurants(filtered);
  }, [city, activeFilter]);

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
              <h3>No {activeFilter !== 'Relevance' ? activeFilter : ''} restaurants available right now.</h3>
              <p>Try resetting your filters.</p>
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