import os
import json

project = "frontend/src"

# Generate 50 Unique Restaurants (10 per city)
cities = ['Bangalore', 'Mumbai', 'Delhi', 'Hyderabad', 'Chennai']
cuisines = [
    ("Biryani, Mughlai", "₹150 OFF ABOVE ₹299", 4.5, "30 min", "https://images.unsplash.com/photo-1631515243349-e0cb75fb8d3a?w=500", True),
    ("Burgers, American", "FREE DELIVERY", 4.2, "25 min", "https://images.unsplash.com/photo-1568901346375-23c9450c58cd?w=500", False),
    ("South Indian, Veg", "20% OFF UPTO ₹50", 4.6, "20 min", "https://images.unsplash.com/photo-1610192244261-3f33de3f55e4?w=500", True),
    ("Italian, Pizzas", "₹100 OFF ABOVE ₹499", 4.0, "40 min", "https://images.unsplash.com/photo-1513104890138-7c749659a591?w=500", True),
    ("Desserts, Bakery", "BUY 1 GET 1 FREE", 4.7, "15 min", "https://images.unsplash.com/photo-1557142046-c704a3adf364?w=500", True),
    ("North Indian, Thali", "₹120 OFF ABOVE ₹399", 4.1, "35 min", "https://images.unsplash.com/photo-1610970881699-44a5587cbd0f?w=500", True),
    ("Chinese, Asian", "10% OFF", 3.9, "30 min", "https://images.unsplash.com/photo-1563245372-f21724e3856d?w=500", False),
    ("Fast Food, Snacks", "FREE ITEM", 4.3, "25 min", "https://images.unsplash.com/photo-1606755962773-d324e0a13086?w=500", False),
    ("Healthy Food, Salads", "GUILT FREE OPTIONS", 4.4, "20 min", "https://images.unsplash.com/photo-1512621776951-a57141f2eefd?w=500", True),
    ("Seafood, Regional", "₹200 OFF ABOVE ₹999", 4.5, "45 min", "https://images.unsplash.com/photo-1615141982883-c7da0e69f58f?w=500", False)
]

restaurant_names = {
    'Bangalore': ["Meghana Foods", "Truffles", "Rameshwaram Cafe", "Empire", "Corner House", "Nagarjuna", "Toit", "Leon Grill", "A2B", "Hole in the Wall"],
    'Mumbai': ["Leopold Cafe", "Bademiya", "Britannia & Co", "Gajalee", "Kyani & Co", "Theobroma", "Burger King", "Pizza Express", "Yauatcha", "Bastian"],
    'Delhi': ["Karims", "Bukhara", "Big Chill", "Rajinder Da Dhaba", "Haldirams", "Nirulas", "Indian Accent", "Diggin", "Social", "Kake Da Hotel"],
    'Hyderabad': ["Paradise", "Bawarchi", "Cafe Bahar", "Shah Ghouse", "Karachi Bakery", "Chutneys", "Pista House", "Minerva Coffee", "Absolute Barbecues", "Flechazo"],
    'Chennai': ["Murugan Idli", "Anjappar", "Saravana Bhavan", "Sangeetha", "Ambur Star", "Nair Mess", "Writers Cafe", "Ente Keralam", "Dindigul Thalappakatti", "Absolute Barbecues"]
}

db = []
id_counter = 1
for city in cities:
    for i in range(10):
        c_data = cuisines[i]
        db.append({
            "id": id_counter, "city": city, "name": restaurant_names[city][i], 
            "cuisine": c_data[0], "offer": c_data[1], "rating": c_data[2], 
            "time": c_data[3], "img": c_data[4], "veg": c_data[5]
        })
        id_counter += 1

db_json = json.dumps(db)

# 2. Advanced Professional Dashboard UI
dashboard_page = f"""import React, { useState, useEffect } from 'react';
import { useNavigate } from 'react-router-dom';
import { useLocationState } from '../context/LocationContext';
import { SlidersHorizontal, ChevronDown, Star } from 'lucide-react';

const Dashboard = () => {{
  const navigate = useNavigate();
  const {{ city }} = useLocationState();
  const [restaurants, setRestaurants] = useState([]);
  const [activeFilter, setActiveFilter] = useState('Relevance');

  const allRestaurants = {db_json};

  useEffect(() => {{
    let filtered = allRestaurants.filter(r => r.city === city);
    if (activeFilter === 'Rating 4.0+') filtered = filtered.filter(r => r.rating >= 4.0);
    if (activeFilter === 'Pure Veg') filtered = filtered.filter(r => r.veg === true);
    if (activeFilter === 'Fast Delivery') filtered = filtered.filter(r => parseInt(r.time) <= 25);
    setRestaurants(filtered);
  }}, [city, activeFilter]);

  const categories = [
    {{ name: 'Biryani', img: 'https://media-assets.swiggy.com/swiggy/image/upload/fl_lossy,f_auto,q_auto,w_288,h_360/v1675667625/PC_Creative%20refresh/Biryani_2.png' }},
    {{ name: 'Pizzas', img: 'https://media-assets.swiggy.com/swiggy/image/upload/fl_lossy,f_auto,q_auto,w_288,h_360/v1674029856/PC_Creative%20refresh/3D_bau/banners_new/Pizza.png' }},
    {{ name: 'Burgers', img: 'https://media-assets.swiggy.com/swiggy/image/upload/fl_lossy,f_auto,q_auto,w_288,h_360/v1674029845/PC_Creative%20refresh/3D_bau/banners_new/Burger.png' }},
    {{ name: 'South Indian', img: 'https://media-assets.swiggy.com/swiggy/image/upload/fl_lossy,f_auto,q_auto,w_288,h_360/v1675667625/PC_Creative%20refresh/South_Indian_4.png' }},
    {{ name: 'Cakes', img: 'https://media-assets.swiggy.com/swiggy/image/upload/fl_lossy,f_auto,q_auto,w_288,h_360/v1674029845/PC_Creative%20refresh/3D_bau/banners_new/Cakes.png' }},
    {{ name: 'Chinese', img: 'https://media-assets.swiggy.com/swiggy/image/upload/fl_lossy,f_auto,q_auto,w_288,h_360/v1674029848/PC_Creative%20refresh/3D_bau/banners_new/Chinese.png' }}
  ];

  return (
    <div style={{ padding: '2rem', maxWidth: '1200px', margin: '0 auto', fontFamily: 'sans-serif' }}>
      
      {/* 1. What's on your mind carousel */}
      <div style={{ marginBottom: '40px', borderBottom: '1px solid #f0f0f5', paddingBottom: '30px' }}>
        <h2 style={{ fontSize: '24px', fontWeight: 'bold', color: '#02060c', marginBottom: '20px' }}>What's on your mind?</h2>
        <div style={{ display: 'flex', gap: '20px', overflowX: 'auto', paddingBottom: '10px', scrollbarWidth: 'none' }}>
          {categories.map(cat => (
            <div key={cat.name} style={{ minWidth: '130px', cursor: 'pointer', textAlign: 'center' }} onMouseOver={(e) => e.currentTarget.style.transform = 'scale(1.05)'} onMouseOut={(e) => e.currentTarget.style.transform = 'scale(1)'}>
              <img src={cat.img} alt={cat.name} style={{ width: '100%', borderRadius: '50%' }} />
            </div>
          ))}
        </div>
      </div>

      {/* 2. Restaurant Filters */}
      <h2 style={{ fontSize: '24px', fontWeight: 'bold', color: '#02060c', marginBottom: '20px' }}>Restaurants with online food delivery in {city}</h2>
      <div style={{ display: 'flex', gap: '12px', marginBottom: '30px', flexWrap: 'wrap' }}>
        <FilterPill label="Filter" icon={<SlidersHorizontal size={14} />} active={false} onClick={() => {{}}} />
        <FilterPill label="Sort By" icon={<ChevronDown size={14} />} active={false} onClick={() => {{}}} />
        {['Fast Delivery', 'Rating 4.0+', 'Pure Veg'].map(filter => (
          <FilterPill key={filter} label={filter} active={activeFilter === filter} onClick={() => setActiveFilter(activeFilter === filter ? 'Relevance' : filter)} />
        ))}
      </div>
      
      {/* 3. Professional Grid with Offer Badges */}
      {restaurants.length === 0 ? (
        <div style={{ textAlign: 'center', padding: '50px', color: '#686b78' }}>No restaurants match your filters in {city}.</div>
      ) : (
        <div style={{ display: 'grid', gridTemplateColumns: 'repeat(auto-fill, minmax(260px, 1fr))', gap: '32px' }}>
          {restaurants.map((res) => (
            <div key={res.id} onClick={() => navigate(`/restaurant/${res.id}`, { state: res })} style={{ cursor: 'pointer', transition: 'transform 0.1s' }} onMouseOver={(e) => e.currentTarget.style.transform = 'scale(0.96)'} onMouseOut={(e) => e.currentTarget.style.transform = 'scale(1)'}>
              <div style={{ position: 'relative', borderRadius: '16px', overflow: 'hidden', height: '180px', boxShadow: '0 2px 8px rgba(0,0,0,0.1)' }}>
                <img src={res.img} alt={res.name} style={{ width: '100%', height: '100%', objectFit: 'cover' }} />
                {/* Signature Swiggy Gradient Offer Overlay */}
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
}};

const FilterPill = ({ label, icon, active, onClick }) => (
  <button onClick={onClick} style={{ display: 'flex', alignItems: 'center', gap: '6px', padding: '8px 14px', backgroundColor: active ? '#e5f3ea' : '#fff', color: active ? '#24963f' : '#02060c', border: `1px solid ${active ? '#24963f' : '#e2e2e7'}`, borderRadius: '18px', fontSize: '14px', fontWeight: '500', cursor: 'pointer', transition: 'all 0.2s', boxShadow: '0 2px 4px rgba(0,0,0,0.02)' }}>
    {label} {icon}
  </button>
);
export default Dashboard;
"""

with open(f"{project}/pages/Dashboard.jsx", "w", encoding="utf-8") as f: f.write(dashboard_page)

print("[✓] 50 Restaurants Injected. Pro Dashboard UX Applied.")
