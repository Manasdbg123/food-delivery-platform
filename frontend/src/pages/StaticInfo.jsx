import React from 'react';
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
