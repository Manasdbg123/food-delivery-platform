package com.platform.restaurant.controller;

import com.platform.restaurant.entity.Restaurant;
import com.platform.restaurant.repository.RestaurantRepository;
import org.springframework.cache.annotation.Cacheable;
import org.springframework.web.bind.annotation.GetMapping;
import org.springframework.web.bind.annotation.RequestMapping;
import org.springframework.web.bind.annotation.RestController;

import java.util.List;

@RestController
@RequestMapping("/api/restaurants")
public class RestaurantController {

    private final RestaurantRepository restaurantRepository;

    public RestaurantController(RestaurantRepository restaurantRepository) {
        this.restaurantRepository = restaurantRepository;
    }

    @GetMapping
    @Cacheable(value = "allRestaurants")
    public List<Restaurant> getAllRestaurants() {
        System.out.println("⚠️ CACHE MISS: Fetching restaurants from MySQL Database...");

        // Return the raw list directly so Redis can serialize it perfectly
        return restaurantRepository.findAll();
    }
}