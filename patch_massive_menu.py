import os

project = "frontend/src"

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

  // Massive Categorized Menu Data (12 Items)
  const menuCategories = [
    {
      title: "Recommended",
      items: [
        { id: 901, name: "Special Boneless Chicken Biryani", price: 340, desc: "Aromatic basmati rice cooked with secret spices and tender boneless chicken.", v: false, img: "https://images.unsplash.com/photo-1589302168068-964664d93cb0?w=200" },
        { id: 902, name: "Paneer Butter Masala", price: 290, desc: "Soft paneer cubes simmered in a rich, creamy tomato gravy.", v: true, img: "https://images.unsplash.com/photo-1631452180519-c014fe946bc0?w=200" },
        { id: 903, name: "Crispy Fried Chicken Wings", price: 220, desc: "Spicy and crunchy chicken wings served with a fiery hot garlic dip.", v: false, img: "https://images.unsplash.com/photo-1527477396000-e27163b481c2?w=200" }
      ]
    },
    {
      title: "Main Course",
      items: [
        { id: 904, name: "Mutton Rogan Josh", price: 450, desc: "Classic Kashmiri dish cooked in a rich onion and yogurt gravy.", v: false, img: "https://images.unsplash.com/photo-1585937421612-70a008356fbe?w=200" },
        { id: 905, name: "Dal Makhani", price: 210, desc: "Slow-cooked black lentils with fresh cream and butter.", v: true, img: "https://images.unsplash.com/photo-1546833999-b9f581a1996d?w=200" },
        { id: 906, name: "Garlic Butter Naan", price: 55, desc: "Soft Indian flatbread topped with chopped garlic and melted butter.", v: true, img: "https://images.unsplash.com/photo-1601050690597-df0568f70950?w=200" },
        { id: 907, name: "Jeera Rice", price: 120, desc: "Aromatic basmati rice tempered with roasted cumin seeds.", v: true, img: "https://images.unsplash.com/photo-1516684732162-798a0062be99?w=200" }
      ]
    },
    {
      title: "Desserts & Sweet Cravings",
      items: [
        { id: 908, name: "Sizzling Brownie with Ice Cream", price: 180, desc: "Hot chocolate brownie topped with vanilla ice cream and hot fudge.", v: true, img: "https://images.unsplash.com/photo-1606313564200-e75d5e30476c?w=200" },
        { id: 909, name: "Classic Gulab Jamun (2 pcs)", price: 90, desc: "Deep-fried milk solid balls soaked in cardamom flavored sugar syrup.", v: true, img: "https://images.unsplash.com/photo-1596803244618-8dbee441d70b?w=200" },
        { id: 910, name: "Rasmalai", price: 120, desc: "Soft cottage cheese dumplings immersed in sweetened, thickened milk.", v: true, img: "https://images.unsplash.com/photo-1605197132836-ce06c8cba3e5?w=200" }
      ]
    },
    {
      title: "Beverages",
      items: [
        { id: 911, name: "Fresh Lime Soda", price: 80, desc: "Refreshing sweet and salt lime soda perfect for summer.", v: true, img: "https://images.unsplash.com/photo-1513558161293-cdaf765ed2fd?w=200" },
        { id: 912, name: "Cold Coffee with Ice Cream", price: 150, desc: "Blended cold coffee topped with a generous scoop of vanilla ice cream.", v: true, img: "https://images.unsplash.com/photo-1461023058943-07cb1ce13d10?w=200" }
      ]
    }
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
           <div><p style={{ margin: 0, fontWeight: 'bold', color: '#3d4152' }}>{state.offer || '20% OFF'}</p><p style={{ margin: '4px 0 0 0', fontSize: '11px', color: '#93959f' }}>USE CODE WELCOME</p></div>
        </div>
      </div>

      <hr style={{ border: 'none', height: '10px', backgroundColor: '#f1f1f6', margin: '20px -2rem' }} />

      {/* Interactive Categorized Menu List */}
      <div style={{ display: 'flex', flexDirection: 'column' }}>
        {menuCategories.map((category, idx) => (
          <div key={idx} style={{ paddingBottom: '20px' }}>
            <h2 style={{ fontSize: '20px', fontWeight: 'bold', color: '#3d4152', margin: '20px 0', display: 'flex', justifyContent: 'space-between' }}>
              {category.title} ({category.items.length})
              <ChevronDownIcon />
            </h2>
            
            {category.items.map((item) => (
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
            
            <hr style={{ border: 'none', height: '10px', backgroundColor: '#f1f1f6', margin: '20px -2rem' }} />
          </div>
        ))}
      </div>
    </div>
  );
};

const ChevronDownIcon = () => (
  <svg xmlns="http://www.w3.org/2000/svg" width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" strokeWidth="2" strokeLinecap="round" strokeLinejoin="round"><path d="m6 9 6 6 6-6"/></svg>
);

export default RestaurantMenu;
"""

with open(f"{project}/pages/RestaurantMenu.jsx", "w", encoding="utf-8") as f: f.write(menu_page)

print("[✓] Massive 12-item categorized menu with Desserts injected.")
