package com.platform.restaurant.entity;

import jakarta.persistence.*;
import lombok.Data;
import java.io.Serializable; // <-- Add the import

@Data
@Entity
@Table(name = "restaurants")
public class Restaurant implements Serializable { // <-- Add the interface here
    @Id
    @GeneratedValue(strategy = GenerationType.IDENTITY)
    private Long id;

    private String name;
    private String city;
    private String cuisine;
    private Double rating;
    private String deliveryTime;
    private String imageUrl;

    @Column(name = "is_open")
    private Boolean isOpen = true;
}