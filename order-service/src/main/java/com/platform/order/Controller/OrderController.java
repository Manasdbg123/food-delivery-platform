package com.platform.order.controller;

import com.platform.order.entity.Order;
import com.platform.order.repository.OrderRepository;
import com.stripe.Stripe;
import com.stripe.model.checkout.Session;
import com.stripe.param.checkout.SessionCreateParams;
import org.springframework.beans.factory.annotation.Value;
import org.springframework.http.ResponseEntity;
import org.springframework.web.bind.annotation.*;

import java.util.Map;

@RestController
@RequestMapping("/api/orders")
@CrossOrigin(origins = "*")
public class OrderController {

    private final OrderRepository orderRepository;

    public OrderController(OrderRepository orderRepository, @Value("${stripe.secret-key}") String stripeKey) {
        this.orderRepository = orderRepository;
        Stripe.apiKey = stripeKey;
    }

    @PostMapping("/checkout")
    public ResponseEntity<?> createCheckoutSession(@RequestBody Map<String, Object> cartData) throws Exception {

        // 1. Extract data safely as Strings
        String restaurantName = cartData.getOrDefault("restaurantName", "Restaurant").toString();
        Double total = Double.parseDouble(cartData.getOrDefault("total", "0").toString());

        // Fix for your specific error: Safely pull the user ID and force it to be a String
        String userId = cartData.containsKey("userId") ? cartData.get("userId").toString() : "guest-user";

        // 2. Save a "PENDING" order to the database
        Order order = new Order();
        order.setUserId(userId);
        order.setRestaurantName(restaurantName);
        order.setTotalAmount(total);
        order.setStatus("PENDING");

        order = orderRepository.save(order);

        // 3. Build the Stripe Checkout Session
        SessionCreateParams params = SessionCreateParams.builder()
                .setMode(SessionCreateParams.Mode.PAYMENT)
                .setSuccessUrl("http://localhost:3000/tracking?session_id={CHECKOUT_SESSION_ID}")
                .setCancelUrl("http://localhost:3000/cart")
                .addLineItem(
                        SessionCreateParams.LineItem.builder()
                                .setQuantity(1L)
                                .setPriceData(
                                        SessionCreateParams.LineItem.PriceData.builder()
                                                .setCurrency("inr")
                                                .setUnitAmount((long) (total * 100)) // Stripe expects cents/paise
                                                .setProductData(
                                                        SessionCreateParams.LineItem.PriceData.ProductData.builder()
                                                                .setName("Order from " + restaurantName)
                                                                .build())
                                                .build())
                                .build())
                .build();

        Session session = Session.create(params);

        // 4. Send the Stripe URL back to React
        return ResponseEntity.ok(Map.of("checkoutUrl", session.getUrl()));
    }
}