import React from 'react';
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
