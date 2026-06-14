import React from 'react';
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
