package com.platform.order.entity;

import jakarta.persistence.*;
import lombok.Data;
import java.time.LocalDateTime;

@Data
@Entity
@Table(name = "orders")
public class Order {
    @Id
    @GeneratedValue(strategy = GenerationType.UUID)
    private String id;

    private String userId;
    private String userEmail;
    private String restaurantName;
    private Double totalAmount;
    private String status; // PENDING, PAID, FAILED

    private LocalDateTime orderTime = LocalDateTime.now();
}