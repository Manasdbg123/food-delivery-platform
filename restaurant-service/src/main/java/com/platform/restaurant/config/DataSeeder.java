package com.platform.restaurant.config;

import com.platform.restaurant.entity.Restaurant;
import com.platform.restaurant.repository.RestaurantRepository;
import org.springframework.boot.CommandLineRunner;
import org.springframework.stereotype.Component;

import java.util.List;

@Component
public class DataSeeder implements CommandLineRunner {

    private final RestaurantRepository repository;

    public DataSeeder(RestaurantRepository repository) {
        this.repository = repository;
    }

    @Override
    public void run(String... args) throws Exception {
        // Only insert data if the database is currently empty
        if (repository.count() == 0) {
            Restaurant r1 = new Restaurant();
            r1.setName("The Spice Route");
            r1.setCity("Bengaluru");
            r1.setCuisine("North Indian, Biryani");
            r1.setRating(4.5);
            r1.setDeliveryTime("30-40 mins");
            r1.setImageUrl("https://media-assets.swiggy.com/swiggy/image/upload/fl_lossy,f_auto,q_auto,w_660/e0839ff574213e6f35b3899ebf1fc597");
            r1.setIsOpen(true);

            Restaurant r2 = new Restaurant();
            r2.setName("Oven Story Pizza");
            r2.setCity("Bengaluru");
            r2.setCuisine("Pizzas, Italian");
            r2.setRating(4.3);
            r2.setDeliveryTime("25-35 mins");
            r2.setImageUrl("https://media-assets.swiggy.com/swiggy/image/upload/fl_lossy,f_auto,q_auto,w_660/RX_THUMB/DIALOGUE/b05fb312-d27d-4780-ac6b-9689dfa8ebf8_4");
            r2.setIsOpen(true);

            Restaurant r3 = new Restaurant();
            r3.setName("Leon's Burgers & Wings");
            r3.setCity("Bengaluru");
            r3.setCuisine("American, Fast Food");
            r3.setRating(4.6);
            r3.setDeliveryTime("20-30 mins");
            r3.setImageUrl("https://media-assets.swiggy.com/swiggy/image/upload/fl_lossy,f_auto,q_auto,w_660/RX_THUMB/DIALOGUE/198b1695-1f91-4cf1-839f-ad3d0a80e1ec_1");
            r3.setIsOpen(true);

            repository.saveAll(List.of(r1, r2, r3));
            System.out.println("✅ Database Seeded with 3 Restaurants!");
        }
    }
}