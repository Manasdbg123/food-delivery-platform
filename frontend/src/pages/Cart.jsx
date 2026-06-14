import React, { useState } from 'react';
import { useNavigate } from 'react-router-dom';
import { useCart } from '../context/CartContext';

const Cart = () => {
    const { cart, removeFromCart, clearCart } = useCart();
    const navigate = useNavigate();
    const [isProcessing, setIsProcessing] = useState(false);

    const total = cart.reduce((sum, item) => sum + item.price, 0);

    const handleCheckout = async () => {
        if (cart.length === 0) return;

        setIsProcessing(true);

        try {
            // 1. Call your new Spring Boot Order Service!
            const response = await fetch('http://localhost:8083/api/orders/checkout', {
                method: 'POST',
                headers: { 'Content-Type': 'application/json' },
                body: JSON.stringify({
                    userId: "Kaustuk-123", // In a real app, this comes from your Login context
                    restaurantName: "FoodExpress Partner Kitchen",
                    total: total
                })
            });

            const data = await response.json();

            // 2. Clear the local cart because the order is placed
            clearCart();

            // 3. Redirect the user to the secure Stripe Hosted Checkout page
            if (data.checkoutUrl) {
                window.location.href = data.checkoutUrl;
            } else {
                alert("Error: Stripe did not return a checkout URL.");
                setIsProcessing(false);
            }
        } catch (error) {
            console.error("Payment Gateway Error:", error);
            alert("Could not connect to the Order Service. Make sure your Spring Boot app is running on port 8083!");
            setIsProcessing(false);
        }
    };

    return (
        <div style={{ padding: '4rem 2rem', maxWidth: '800px', margin: '0 auto', fontFamily: 'sans-serif' }}>
            <h1 style={{ fontSize: '32px', color: '#282c3f', marginBottom: '30px' }}>Secure Checkout</h1>

            {cart.length === 0 ? (
                <div style={{ textAlign: 'center', padding: '50px', backgroundColor: '#fff', border: '1px solid #e9e9eb', borderRadius: '16px' }}>
                    <img src="https://media-assets.swiggy.com/swiggy/image/upload/fl_lossy,f_auto,q_auto/2xempty_cart_yfxml0" alt="Empty Cart" style={{ width: '250px', marginBottom: '20px' }} />
                    <h3 style={{ color: '#535665', margin: '0 0 10px 0' }}>Your cart is empty</h3>
                    <p style={{ color: '#7e808c', margin: '0 0 20px 0' }}>You can go to the home page to view more restaurants</p>
                    <button onClick={() => navigate('/dashboard')} style={{ padding: '12px 24px', backgroundColor: '#fc8019', color: 'white', border: 'none', fontWeight: 'bold', cursor: 'pointer' }}>SEE RESTAURANTS NEAR YOU</button>
                </div>
            ) : (
                <div style={{ display: 'flex', gap: '30px', alignItems: 'flex-start' }}>

                    {/* Order Summary */}
                    <div style={{ flex: 2, backgroundColor: '#fff', border: '1px solid #e9e9eb', borderRadius: '16px', padding: '24px' }}>
                        <h3 style={{ margin: '0 0 20px 0', borderBottom: '1px solid #e9e9eb', paddingBottom: '10px' }}>Order Summary</h3>
                        {cart.map((item, index) => (
                            <div key={index} style={{ display: 'flex', justifyContent: 'space-between', alignItems: 'center', marginBottom: '15px' }}>
                                <div style={{ display: 'flex', alignItems: 'center', gap: '10px' }}>
                                    <div style={{ width: '12px', height: '12px', border: `1px solid ${item.v ? '#0f8a65' : '#e43b4f'}`, display: 'flex', alignItems: 'center', justifyContent: 'center', borderRadius: '2px' }}>
                                        <div style={{ width: '6px', height: '6px', backgroundColor: item.v ? '#0f8a65' : '#e43b4f', borderRadius: item.v ? '50%' : '2px' }}></div>
                                    </div>
                                    <span>{item.name}</span>
                                </div>
                                <div style={{ display: 'flex', alignItems: 'center', gap: '15px' }}>
                                    <span style={{ color: '#3e4152', fontWeight: '500' }}>₹{item.price}</span>
                                    <button onClick={() => removeFromCart(item.id)} style={{ backgroundColor: '#fff', border: '1px solid #d4d5d9', color: '#e43b4f', cursor: 'pointer', padding: '4px 8px', borderRadius: '4px', fontSize: '12px', fontWeight: 'bold' }}>REMOVE</button>
                                </div>
                            </div>
                        ))}
                    </div>

                    {/* Bill Details & Payment Button */}
                    <div style={{ flex: 1, backgroundColor: '#fff', border: '1px solid #e9e9eb', borderRadius: '16px', padding: '24px', position: 'sticky', top: '100px' }}>
                        <h3 style={{ margin: '0 0 20px 0' }}>Bill Details</h3>
                        <div style={{ display: 'flex', justifyContent: 'space-between', marginBottom: '10px', color: '#686b78', fontSize: '14px' }}><span>Item Total</span><span>₹{total}</span></div>
                        <div style={{ display: 'flex', justifyContent: 'space-between', marginBottom: '10px', color: '#686b78', fontSize: '14px' }}><span>Delivery Fee</span><span>₹40</span></div>
                        <div style={{ display: 'flex', justifyContent: 'space-between', marginBottom: '20px', color: '#686b78', fontSize: '14px', borderBottom: '1px solid #e9e9eb', paddingBottom: '15px' }}><span>Platform Fee</span><span>₹5</span></div>
                        <div style={{ display: 'flex', justifyContent: 'space-between', marginBottom: '20px', color: '#3d4152', fontWeight: 'bold', fontSize: '18px' }}><span>TO PAY</span><span>₹{total + 45}</span></div>

                        <button
                            onClick={handleCheckout}
                            disabled={isProcessing}
                            style={{ width: '100%', padding: '16px', backgroundColor: isProcessing ? '#a3a5af' : '#60b246', color: 'white', border: 'none', borderRadius: '8px', fontWeight: 'bold', fontSize: '16px', cursor: isProcessing ? 'not-allowed' : 'pointer', transition: 'background-color 0.2s' }}
                        >
                            {isProcessing ? 'CONNECTING TO BANK...' : 'PROCEED TO PAY'}
                        </button>
                        <div style={{ textAlign: 'center', marginTop: '15px' }}>
                            <span style={{ fontSize: '11px', color: '#93959f', fontWeight: 'bold', letterSpacing: '1px' }}>SECURE PAYMENT VIA STRIPE</span>
                        </div>
                    </div>
                </div>
            )}
        </div>
    );
};

export default Cart;