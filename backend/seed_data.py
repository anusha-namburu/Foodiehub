from models import db, User, Restaurant, Category, FoodItem, Coupon, Review, Address


def seed_catalog(customer_id):
    """Populate Guntur-only categories, restaurants, menu items, coupons, and reviews."""
    # Categories (8 Guntur culinary categories)
    cat_biryani = Category(
        name="Biryani & Andhra",
        slug="biryani",
        image_url="https://images.unsplash.com/photo-1563379091339-03b21ab4a4f8?w=400&fit=crop",
        description="Guntur dum biryanis, gongura specials & kunda pulaos"
    )
    cat_tiffins = Category(
        name="Tiffins & South Indian",
        slug="tiffins",
        image_url="https://images.unsplash.com/photo-1668236543090-82eba5ee5976?w=400&fit=crop",
        description="Crispy Ghee Karam Dosa, Babai Idli, Vada, Poori & Filter Coffee"
    )
    cat_meals = Category(
        name="Meals & Thalis",
        slug="meals",
        image_url="https://images.unsplash.com/photo-1544025162-d76694265947?w=400&fit=crop",
        description="Authentic Andhra Bhojanam thalis and homely meals"
    )
    cat_curries = Category(
        name="Seafood & Curries",
        slug="curries",
        image_url="https://images.unsplash.com/photo-1603894584373-5ac82b2ae398?w=400&fit=crop",
        description="Spicy Royyala Vepudu, curries & butter naans"
    )
    cat_waffles = Category(
        name="Waffles & Desserts",
        slug="waffles",
        image_url="https://images.unsplash.com/photo-1562376552-0d160a2f238d?w=400&fit=crop",
        description="Warm crispy Belgian waffles, waffle cakes & sweet treats"
    )
    cat_snacks = Category(
        name="Snacks & Mirchi Bajji",
        slug="snacks",
        image_url="https://images.unsplash.com/photo-1601050690597-df0568f70950?w=400&fit=crop",
        description="Famous Guntur stuffed Mirchi Bajji & hot Punugulu"
    )
    cat_tandoor = Category(
        name="Tandoori & Kebabs",
        slug="tandoor",
        image_url="https://images.unsplash.com/photo-1599487488170-d11ec9c172f0?w=400&fit=crop",
        description="Char-grilled kebabs, Chicken 65 & Paneer Tikka"
    )
    cat_shakes = Category(
        name="Lassi & Shakes",
        slug="shakes",
        image_url="https://images.unsplash.com/photo-1505252585461-04db1eb84625?w=400&fit=crop",
        description="Chilled Alphonso Mango Lassi, Badam Milk & thick shakes"
    )

    categories = [
        cat_biryani, cat_tiffins, cat_meals, cat_curries,
        cat_waffles, cat_snacks, cat_tandoor, cat_shakes
    ]
    db.session.add_all(categories)
    db.session.flush()

    # Restaurants (Guntur-only iconic restaurants & kitchens)
    r1 = Restaurant(
        name="Subani Hotel & Mutton Dum Biryani",
        description="Legendary Guntur culinary icon established decades ago, celebrated for its signature Guntur Gongura Mutton Dum Biryani, fiery Chicken Fry, and aromatic ghee rice.",
        cuisine_type="Biryani, Andhra, Mughlai",
        rating=4.9,
        total_reviews=1420,
        delivery_time_min=25,
        delivery_fee=35.0,
        min_order=149.0,
        image_url="https://images.unsplash.com/photo-1563379091339-03b21ab4a4f8?w=600&fit=crop",
        banner_url="https://images.unsplash.com/photo-1589302168068-964664d93dc0?w=1200&fit=crop",
        address="Old Club Road, Kothapet, Guntur, AP",
        is_featured=True,
        is_active=True
    )

    r2 = Restaurant(
        name="Sankar Vilas Pure Veg Heritage",
        description="Guntur's iconic 70-year vegetarian institution since 1952, world-famous for Ghee Karam Dosa with coconut-ginger chutney, Babai Idli, and filter coffee.",
        cuisine_type="South Indian, Tiffins, Heritage",
        rating=4.9,
        total_reviews=980,
        delivery_time_min=20,
        delivery_fee=25.0,
        min_order=99.0,
        image_url="https://images.unsplash.com/photo-1668236543090-82eba5ee5976?w=600&fit=crop",
        banner_url="https://images.unsplash.com/photo-1787024231387-edccb8c44700?w=1200&fit=crop",
        address="Brodipet 3rd Lane, Guntur, AP",
        is_featured=True,
        is_active=True
    )

    r3 = Restaurant(
        name="Naidu Gari Kunda Biryani",
        description="Famous clay pot slow-cooked biryanis infused with fiery native Guntur chillies, tender Gongura chicken, and rich royal spice aromatics.",
        cuisine_type="Biryani, Andhra, Clay Pot",
        rating=4.8,
        total_reviews=640,
        delivery_time_min=30,
        delivery_fee=35.0,
        min_order=199.0,
        image_url="https://images.unsplash.com/photo-1633945274405-b6c8069047b0?w=600&fit=crop",
        banner_url="https://images.unsplash.com/photo-1546833999-b9f581a1996d?w=1200&fit=crop",
        address="Lakshmipuram Circle, Guntur, AP",
        is_featured=True,
        is_active=True
    )

    r4 = Restaurant(
        name="Hotel Mourya Grand & Andhra Meals",
        description="Premier Guntur destination for authentic spicy Andhra silver-plate thalis, fiery Royyala Vepudu (Prawns Fry), and fresh Nellore Chepala Pulusu.",
        cuisine_type="Andhra, Meals, Seafood",
        rating=4.8,
        total_reviews=720,
        delivery_time_min=28,
        delivery_fee=35.0,
        min_order=199.0,
        image_url="https://images.unsplash.com/photo-1610057099443-fde8c4d50f91?w=600&fit=crop",
        banner_url="https://images.unsplash.com/photo-1544025162-d76694265947?w=1200&fit=crop",
        address="Arundelpet Main Road, Guntur, AP",
        is_featured=True,
        is_active=True
    )

    r5 = Restaurant(
        name="The Belgian Waffle Co. - Brodipet",
        description="Guntur's favorite dessert spot in Brodipet serving freshly baked warm Belgian waffles, waffle cakes, and stroopwafels with rich Nutella and Belgian chocolate.",
        cuisine_type="Waffles, Desserts, Bakery",
        rating=4.9,
        total_reviews=820,
        delivery_time_min=20,
        delivery_fee=25.0,
        min_order=99.0,
        image_url="https://images.unsplash.com/photo-1562376552-0d160a2f238d?w=600&fit=crop",
        banner_url="https://images.unsplash.com/photo-1590080875515-8a3a8dc5735e?w=1200&fit=crop",
        address="Brodipet Main Road, Guntur, AP",
        is_featured=True,
        is_active=True
    )

    r6 = Restaurant(
        name="Sri Krishna Sweets & Hot Guntur Bajji",
        description="Crispy famous Guntur Mirchi Bajji stuffed with roasted spiced peanuts & chopped onions, hot Punugulu with allam chutney, and traditional Andhra sweets.",
        cuisine_type="Snacks, Street Food, Sweets",
        rating=4.8,
        total_reviews=580,
        delivery_time_min=18,
        delivery_fee=25.0,
        min_order=79.0,
        image_url="https://images.unsplash.com/photo-1601050690597-df0568f70950?w=600&fit=crop",
        banner_url="https://images.unsplash.com/photo-1555396273-367ea4eb4db5?w=1200&fit=crop",
        address="Station Road, Arundelpet, Guntur, AP",
        is_featured=True,
        is_active=True
    )

    r7 = Restaurant(
        name="Viceroy Family Restaurant, Guntur",
        description="Popular Guntur family dining kitchen known for smoky Tandoori kebabs, spicy Guntur Chicken 65, Paneer Butter Masala, and fragrant Ulavacharu Pulao.",
        cuisine_type="Tandoori, Curries, Andhra",
        rating=4.7,
        total_reviews=495,
        delivery_time_min=28,
        delivery_fee=35.0,
        min_order=179.0,
        image_url="https://images.unsplash.com/photo-1599487488170-d11ec9c172f0?w=600&fit=crop",
        banner_url="https://images.unsplash.com/photo-1603894584373-5ac82b2ae398?w=1200&fit=crop",
        address="Ring Road, Gujjanagundla, Guntur, AP",
        is_featured=False,
        is_active=True
    )

    r8 = Restaurant(
        name="Brodipet Creamery, Lassi & Shakes",
        description="Beloved Guntur juice and lassi junction serving chilled Alphonso Mango Lassi, Kesar Badam Milk, and rich cold-pressed fruit shakes.",
        cuisine_type="Lassi, Shakes, Desserts",
        rating=4.8,
        total_reviews=410,
        delivery_time_min=15,
        delivery_fee=20.0,
        min_order=89.0,
        image_url="https://images.unsplash.com/photo-1505252585461-04db1eb84625?w=600&fit=crop",
        banner_url="https://images.unsplash.com/photo-1544145945-f90425340c7e?w=1200&fit=crop",
        address="Lakshmipuram Main Road, Guntur, AP",
        is_featured=False,
        is_active=True
    )

    restaurants = [r1, r2, r3, r4, r5, r6, r7, r8]
    db.session.add_all(restaurants)
    db.session.flush()

    # Food Items
    food_items = [
        # 1. Subani Hotel & Mutton Dum Biryani (9 Authentic Biryanis)
        FoodItem(
            restaurant_id=r1.id,
            category_id=cat_biryani.id,
            name="Guntur Gongura Mutton Dum Biryani",
            description="Iconic Guntur delicacy: tender local mutton marinated in tangy sour gongura leaves, ghee, and roasted whole spices, slow dum-cooked with fragrant aged basmati.",
            price=320.0,
            discounted_price=289.0,
            image_url="https://images.unsplash.com/photo-1563379091339-03b21ab4a4f8?w=600&fit=crop",
            is_veg=False,
            is_spicy=True,
            is_bestseller=True,
            rating=4.9,
            preparation_time=25,
            ingredients="Tender Mutton, Gongura leaves, Aged Basmati, Pure Ghee, Guntur Spices, Saffron"
        ),
        FoodItem(
            restaurant_id=r1.id,
            category_id=cat_biryani.id,
            name="Subani Special Chicken Dum Biryani",
            description="Classic Kothapet-style dum biryani with marinated bone-in country chicken, golden caramelized onions, mint raita, and fiery mirchi ka salan.",
            price=260.0,
            discounted_price=229.0,
            image_url="https://images.unsplash.com/photo-1589302168068-964664d93dc0?w=600&fit=crop",
            is_veg=False,
            is_spicy=True,
            is_bestseller=True,
            rating=4.9,
            preparation_time=20,
            ingredients="Marinated Chicken, Aged Basmati Rice, Desi Cow Ghee, Fresh Mint, Fried Shallots, Salan"
        ),
        FoodItem(
            restaurant_id=r1.id,
            category_id=cat_biryani.id,
            name="Guntur Spicy Chicken Fry Piece Biryani",
            description="Favorite Andhra delicacy: aromatic saffron biryani rice topped with crispy, juicy chicken pieces roasted in spicy Guntur red chilli and cashew masala.",
            price=280.0,
            discounted_price=249.0,
            image_url="https://images.unsplash.com/photo-1631515243349-e0cb75fb8d3a?w=600&fit=crop",
            is_veg=False,
            is_spicy=True,
            is_bestseller=True,
            rating=4.8,
            preparation_time=20,
            ingredients="Crisp Fried Spiced Chicken, Aged Biryani Rice, Guntur Dry Chillies, Roasted Cashews, Curry Leaves"
        ),
        FoodItem(
            restaurant_id=r1.id,
            category_id=cat_biryani.id,
            name="Kothapet Mutton Keema Dum Biryani",
            description="Finely minced fresh local mutton slow-cooked with ginger-garlic, mint, cardamom, and ghee, layered with long-grain dum basmati rice.",
            price=340.0,
            discounted_price=299.0,
            image_url="https://plus.unsplash.com/premium_photo-1694141252774-c937d97641da?w=600&fit=crop",
            is_veg=False,
            is_spicy=True,
            is_bestseller=False,
            rating=4.8,
            preparation_time=25,
            ingredients="Minced Fresh Mutton Keema, Saffron Basmati, Whole Spices, Desi Ghee, Crispy Onion"
        ),
        FoodItem(
            restaurant_id=r1.id,
            category_id=cat_biryani.id,
            name="Andhra Earthen Pot Kunda Chicken Biryani",
            description="Traditional village-style biryani dum-cooked inside a sealed red clay pot over slow firewood embers, locking in rich smoky aromas and fiery spices.",
            price=300.0,
            discounted_price=269.0,
            image_url="https://images.unsplash.com/photo-1633945274405-b6c8069047b0?w=600&fit=crop",
            is_veg=False,
            is_spicy=True,
            is_bestseller=True,
            rating=4.9,
            preparation_time=30,
            ingredients="Country Chicken, Earthen Pot Dum Rice, Guntur Spices, Saffron, Clay Pot Smoked Ghee"
        ),
        FoodItem(
            restaurant_id=r1.id,
            category_id=cat_biryani.id,
            name="Royal Mughlai Mutton Dum Biryani",
            description="Grand royal Mughlai preparation made with succulent cuts of goat meat, fragrant kewra essence, saffron milk, roasted dry fruits, and shahi garam masala.",
            price=390.0,
            discounted_price=349.0,
            image_url="https://images.unsplash.com/photo-1691171047462-66025ecd5efc?w=600&fit=crop",
            is_veg=False,
            is_spicy=False,
            is_bestseller=True,
            rating=5.0,
            preparation_time=25,
            ingredients="Prime Mutton Cuts, Basmati Rice, Saffron Milk, Roasted Almonds & Cashews, Kewra Essence, Pure Ghee"
        ),
        FoodItem(
            restaurant_id=r1.id,
            category_id=cat_biryani.id,
            name="Andhra Special Prawns (Royyala) Biryani",
            description="Plump coastal Godavari prawns sauteed in curry leaves, green chillies, and freshly roasted masala, dum-cooked with long aromatic basmati grains.",
            price=360.0,
            discounted_price=329.0,
            image_url="https://plus.unsplash.com/premium_photo-1694475119892-c5ee387ccdb6?w=600&fit=crop",
            is_veg=False,
            is_spicy=True,
            is_bestseller=False,
            rating=4.9,
            preparation_time=20,
            ingredients="Fresh Bay Prawns, Basmati Rice, Guntur Spices, Coconut Milk Drizzle, Curry Leaves"
        ),
        FoodItem(
            restaurant_id=r1.id,
            category_id=cat_biryani.id,
            name="Hyderabadi Shahi Veg Dum Biryani",
            description="Layers of fragrant long-grain basmati rice and garden-fresh vegetables (beans, carrots, cauliflower, potatoes) slow-cooked on dum with saffron and cardamom.",
            price=220.0,
            discounted_price=189.0,
            image_url="https://images.unsplash.com/photo-1599043513900-ed6fe01d3833?w=600&fit=crop",
            is_veg=True,
            is_spicy=False,
            is_bestseller=False,
            rating=4.7,
            preparation_time=15,
            ingredients="Mixed Fresh Vegetables, Basmati Rice, Golden Saffron, Fried Onions, Pure Ghee, Mint Raita"
        ),
        FoodItem(
            restaurant_id=r1.id,
            category_id=cat_biryani.id,
            name="Special Paneer Tikka Dum Biryani",
            description="Tender tandoori-spiced char-grilled Malai paneer cubes layered with saffron biryani rice, topped with fresh coriander, mint, and roasted cashew nuts.",
            price=240.0,
            discounted_price=209.0,
            image_url="https://plus.unsplash.com/premium_photo-1668146932661-2c7e3608ec51?w=600&fit=crop",
            is_veg=True,
            is_spicy=False,
            is_bestseller=True,
            rating=4.8,
            preparation_time=18,
            ingredients="Char-grilled Fresh Paneer, Aged Basmati Rice, Saffron, Roasted Cashews, Mint, Ghee"
        ),

        # 2. Sankar Vilas Pure Veg Heritage (8 Authentic Indian Tiffins)
        FoodItem(
            restaurant_id=r2.id,
            category_id=cat_tiffins.id,
            name="Iconic Guntur Ghee Karam Dosa",
            description="Golden crisp fermented rice-lentil crepe smeared with fiery homemade Guntur red chilli garlic karam, generously topped with cultured desi ghee, served with fresh coconut chutney and allam pachadi.",
            price=85.0,
            discounted_price=None,
            image_url="https://images.unsplash.com/photo-1668236543090-82eba5ee5976?w=600&fit=crop",
            is_veg=True,
            is_spicy=True,
            is_bestseller=True,
            rating=5.0,
            preparation_time=12,
            ingredients="Crisp Dosa Batter, Guntur Red Chilli Karam, Desi Cow Ghee, Coconut Chutney, Allam Chutney, Sambar"
        ),
        FoodItem(
            restaurant_id=r2.id,
            category_id=cat_tiffins.id,
            name="Guntur Babai Ghee Podi Idli (3 pcs)",
            description="Pillow-soft steamed idlis drenched in melting golden ghee and roasted spiced gun powder (karam podi), served with traditional spicy ginger chutney and coconut chutney.",
            price=65.0,
            discounted_price=None,
            image_url="https://images.unsplash.com/photo-1589301760014-d929f3979dbc?w=600&fit=crop",
            is_veg=True,
            is_spicy=False,
            is_bestseller=True,
            rating=4.9,
            preparation_time=10,
            ingredients="Steamed Rice Idlis, Desi Ghee, Chana Dal Karam Podi, Fresh Coconut Chutney, Ginger Chutney"
        ),
        FoodItem(
            restaurant_id=r2.id,
            category_id=cat_tiffins.id,
            name="Crispy Guntur Sambar Vada (2 pcs)",
            description="Golden crispy medu vadas prepared from fresh urad dal batter, seasoned with curry leaves and crushed peppercorns, served dunked in fragrant piping hot sambar.",
            price=70.0,
            discounted_price=None,
            image_url="https://images.unsplash.com/photo-1730191843435-073792ba22bc?w=600&fit=crop",
            is_veg=True,
            is_spicy=False,
            is_bestseller=True,
            rating=4.8,
            preparation_time=10,
            ingredients="Urad Dal, Peppercorns, Curry Leaves, Spiced Sambar, Fresh Coconut Chutney"
        ),
        FoodItem(
            restaurant_id=r2.id,
            category_id=cat_tiffins.id,
            name="Special Poori Masala (3 pcs)",
            description="Three hot, puffed golden pooris fried to airy perfection, paired with authentic spiced potato kurma bhaji and tangy Andhra tomato-onion chutney.",
            price=80.0,
            discounted_price=None,
            image_url="https://images.unsplash.com/photo-1643892467625-65df6a500524?w=600&fit=crop",
            is_veg=True,
            is_spicy=False,
            is_bestseller=False,
            rating=4.7,
            preparation_time=12,
            ingredients="Wheat Flour Pooris, Spiced Potato Masala Bhaji, Tomato Onion Chutney"
        ),
        FoodItem(
            restaurant_id=r2.id,
            category_id=cat_tiffins.id,
            name="Andhra MLA Pesarattu Upma",
            description="Authentic whole green gram (moong dal) crepe roasted crisp in desi ghee, filled with savory ginger cashew rava upma, served with signature sweet-spicy allam pachadi.",
            price=95.0,
            discounted_price=None,
            image_url="https://images.unsplash.com/photo-1751560455942-f859f1215826?w=600&fit=crop",
            is_veg=True,
            is_spicy=True,
            is_bestseller=True,
            rating=4.9,
            preparation_time=15,
            ingredients="Green Moong Dal Batter, Semolina Rava Upma, Cashews, Desi Ghee, Ginger Allam Chutney"
        ),
        FoodItem(
            restaurant_id=r2.id,
            category_id=cat_tiffins.id,
            name="Sankar Vilas Royal Mini Tiffin Platter",
            description="The complete South Indian breakfast experience: 1 mini Ghee Karam Dosa, 1 Babai Idli, 1 Crispy Medu Vada, cup of Rava Kesari sweet, piping hot sambar, and 3 chutneys.",
            price=140.0,
            discounted_price=125.0,
            image_url="https://images.unsplash.com/photo-1787024231387-edccb8c44700?w=600&fit=crop",
            is_veg=True,
            is_spicy=False,
            is_bestseller=True,
            rating=5.0,
            preparation_time=15,
            ingredients="Mini Dosa, Steamed Idli, Medu Vada, Rava Kesari Sweet, Sambar, Coconut & Allam Chutneys"
        ),
        FoodItem(
            restaurant_id=r2.id,
            category_id=cat_tiffins.id,
            name="Ghee Roasted Onion Rava Dosa",
            description="Crispy thin net-pattern semolina crepe roasted with desi cow ghee, finely chopped sweet onions, cumin seeds, ginger, and green chillies, served with fresh coconut chutney.",
            price=90.0,
            discounted_price=None,
            image_url="https://images.unsplash.com/photo-1624374053855-39a5a1a41402?w=600&fit=crop",
            is_veg=True,
            is_spicy=True,
            is_bestseller=False,
            rating=4.8,
            preparation_time=12,
            ingredients="Rava Batter, Desi Ghee, Sauteed Onions, Cumin, Green Chillies, Coconut Chutney"
        ),
        FoodItem(
            restaurant_id=r2.id,
            category_id=cat_tiffins.id,
            name="Sankar Vilas Heritage Filter Coffee",
            description="Heritage South Indian filter coffee brewed with freshly roasted chicory-infused coffee decoction and frothed with whole boiled milk in traditional brass davarah.",
            price=35.0,
            discounted_price=None,
            image_url="https://images.unsplash.com/photo-1514432324607-a09d9b4aefdd?w=600&fit=crop",
            is_veg=True,
            is_spicy=False,
            is_bestseller=True,
            rating=4.9,
            preparation_time=5,
            ingredients="Freshly Brewed Chicory Coffee Decoction, Whole Dairy Milk, Pure Sugar"
        ),

        # 3. Naidu Gari Kunda Biryani
        FoodItem(
            restaurant_id=r3.id,
            category_id=cat_biryani.id,
            name="Earthen Pot Kunda Natukodi Biryani",
            description="Desi free-range country chicken cooked in seasoned red clay pot over slow firewood embers with roasted Guntur dry red chillies and coriander.",
            price=310.0,
            discounted_price=279.0,
            image_url="https://images.unsplash.com/photo-1633945274405-b6c8069047b0?w=600&fit=crop",
            is_veg=False,
            is_spicy=True,
            is_bestseller=True,
            rating=4.8,
            preparation_time=25,
            ingredients="Country Chicken, Earthen Clay Pot, Sona Masuri, Guntur Red Chillies, Fresh Ginger Garlic"
        ),
        FoodItem(
            restaurant_id=r3.id,
            category_id=cat_biryani.id,
            name="Clay Pot Gongura Paneer Biryani",
            description="Fresh soft paneer cubes tossed in tangy Guntur gongura paste and aromatic dum spices inside an earthen clay pot.",
            price=249.0,
            discounted_price=219.0,
            image_url="https://plus.unsplash.com/premium_photo-1668146932661-2c7e3608ec51?w=600&fit=crop",
            is_veg=True,
            is_spicy=True,
            is_bestseller=False,
            rating=4.7,
            preparation_time=20,
            ingredients="Fresh Paneer, Gongura Leaves, Aged Basmati, Desi Ghee, Whole Spices"
        ),
        FoodItem(
            restaurant_id=r3.id,
            category_id=cat_biryani.id,
            name="Kunda Konaseema Prawns Biryani",
            description="Spicy bay prawns simmered with curry leaves, green chillies, and cashew paste, slow-cooked inside clay pot with saffron rice.",
            price=369.0,
            discounted_price=329.0,
            image_url="https://plus.unsplash.com/premium_photo-1694475119892-c5ee387ccdb6?w=600&fit=crop",
            is_veg=False,
            is_spicy=True,
            is_bestseller=True,
            rating=4.9,
            preparation_time=25,
            ingredients="Coastal Prawns, Cashew Paste, Basmati Rice, Curry Leaves, Guntur Chillies"
        ),

        # 4. Hotel Mourya Grand & Andhra Meals
        FoodItem(
            restaurant_id=r4.id,
            category_id=cat_curries.id,
            name="Spicy Guntur Royyala Vepudu (Prawns Fry)",
            description="Juicy fresh prawns shallow-fried with crushed black pepper, fiery Guntur red chilli flakes, curry leaves, and fresh green chillies.",
            price=340.0,
            discounted_price=299.0,
            image_url="https://images.unsplash.com/photo-1610057099443-fde8c4d50f91?w=600&fit=crop",
            is_veg=False,
            is_spicy=True,
            is_bestseller=True,
            rating=4.9,
            preparation_time=20,
            ingredients="Fresh Bay of Bengal Prawns, Curry Leaves, Guntur Crushed Chillies, Black Pepper, Ginger Garlic"
        ),
        FoodItem(
            restaurant_id=r4.id,
            category_id=cat_meals.id,
            name="Grand Andhra Bhojanam Royal Thali",
            description="Sumptuous Andhra meal with hot steamed rice, Pappu, Gongura pachadi, Avakaya, Sambar, Rasam, Vepudu, Curd, Ghee, and Crispy Appalam.",
            price=190.0,
            discounted_price=169.0,
            image_url="https://images.unsplash.com/photo-1544025162-d76694265947?w=600&fit=crop",
            is_veg=True,
            is_spicy=True,
            is_bestseller=True,
            rating=4.8,
            preparation_time=15,
            ingredients="Steamed Rice, Tomato Pappu, Gongura Thokku, Avakaya Mango Pickle, Ghee, Sambar, Curd"
        ),
        FoodItem(
            restaurant_id=r4.id,
            category_id=cat_meals.id,
            name="Non-Veg Andhra Chicken Meals Combo",
            description="Authentic Andhra silver-plate meal served with hot rice, Kodi Kura (spicy chicken curry), Pappu, Gongura chutney, Rasam, and chilled curd.",
            price=260.0,
            discounted_price=229.0,
            image_url="https://images.unsplash.com/photo-1546833999-b9f581a1996d?w=600&fit=crop",
            is_veg=False,
            is_spicy=True,
            is_bestseller=True,
            rating=4.9,
            preparation_time=18,
            ingredients="Steamed Rice, Andhra Chicken Curry, Tomato Pappu, Gongura Pachadi, Rasam, Curd"
        ),

        # 5. The Belgian Waffle Co. - Brodipet
        FoodItem(
            restaurant_id=r5.id,
            category_id=cat_waffles.id,
            name="Triple Chocolate Belgian Waffle",
            description="Crispy warm golden waffle freshly baked and loaded with three decadent layers: melted dark, milk, and white Belgian chocolate ganache.",
            price=160.0,
            discounted_price=139.0,
            image_url="https://images.unsplash.com/photo-1580915411954-282cb1b0d780?w=600&fit=crop",
            is_veg=True,
            is_bestseller=True,
            rating=4.9,
            preparation_time=12,
            ingredients="Fresh waffle batter, Dark Belgian chocolate, White chocolate, Milk chocolate, Crispy pearl toppings"
        ),
        FoodItem(
            restaurant_id=r5.id,
            category_id=cat_waffles.id,
            name="Nutella & Roasted Almond Waffle",
            description="Freshly pressed crispy waffle layered with rich hazelnut Nutella spread, crunchy toasted California almond slivers, and dark cocoa drizzle.",
            price=175.0,
            discounted_price=155.0,
            image_url="https://images.unsplash.com/photo-1637178167586-66541ddbc547?w=600&fit=crop",
            is_veg=True,
            is_bestseller=True,
            rating=4.9,
            preparation_time=12,
            ingredients="Belgian waffle, Nutella hazelnut spread, Roasted almonds, Chocolate fudge"
        ),
        FoodItem(
            restaurant_id=r5.id,
            category_id=cat_waffles.id,
            name="Strawberry Cream Cheese Waffle",
            description="Golden crisp waffle topped with luscious sweet strawberry compote, Philadelphia cream cheese, and a light dusting of powdered sugar.",
            price=150.0,
            discounted_price=None,
            image_url="https://images.unsplash.com/photo-1558584724-0e4d32ca55a4?w=600&fit=crop",
            is_veg=True,
            is_bestseller=False,
            rating=4.8,
            preparation_time=10,
            ingredients="Crisp waffle, Strawberry fruit compote, Cream cheese, Icing sugar"
        ),
        FoodItem(
            restaurant_id=r5.id,
            category_id=cat_waffles.id,
            name="Death by Chocolate Double Waffle Cake",
            description="Two layers of dark chocolate waffle layered and crowned with warm Belgian fudge, chocolate sprinkles, and choco chips.",
            price=240.0,
            discounted_price=210.0,
            image_url="https://images.unsplash.com/photo-1685166836342-bfab63e8a095?w=600&fit=crop",
            is_veg=True,
            is_bestseller=True,
            rating=5.0,
            preparation_time=15,
            ingredients="Chocolate waffle layers, Warm fudge ganache, Dark chocolate chips, Cocoa powder"
        ),

        # 6. Sri Krishna Sweets & Hot Guntur Bajji
        FoodItem(
            restaurant_id=r6.id,
            category_id=cat_snacks.id,
            name="Hot Guntur Mirchi Bajji (Stuffed 4 pcs)",
            description="Authentic long spicy Guntur chillies battered in seasoned besan, deep-fried golden, slit open and stuffed with crunchy roasted peanuts, chopped onions, and chaat lemon juice.",
            price=50.0,
            discounted_price=45.0,
            image_url="https://images.unsplash.com/photo-1601050690597-df0568f70950?w=600&fit=crop",
            is_veg=True,
            is_spicy=True,
            is_bestseller=True,
            rating=4.9,
            preparation_time=10,
            ingredients="Fresh Guntur Mirchi, Spiced Gram Flour, Roasted Peanuts, Diced Red Onions, Fresh Lemon"
        ),
        FoodItem(
            restaurant_id=r6.id,
            category_id=cat_snacks.id,
            name="Crispy Guntur Punugulu & Allam Chutney",
            description="Crisp golden bite-sized rice-lentil fritters served piping hot with spicy Guntur ginger-chilli chutney and coconut chutney.",
            price=55.0,
            discounted_price=None,
            image_url="https://images.unsplash.com/photo-1730191843435-073792ba22bc?w=600&fit=crop",
            is_veg=True,
            is_spicy=True,
            is_bestseller=True,
            rating=4.8,
            preparation_time=10,
            ingredients="Fermented Rice Batter, Onions, Cumin, Green Chillies, Ginger Allam Chutney"
        ),

        # 7. Viceroy Family Restaurant, Guntur
        FoodItem(
            restaurant_id=r7.id,
            category_id=cat_tandoor.id,
            name="Guntur Special Chicken 65 (Boneless)",
            description="Crisp boneless chicken tossed in fiery Guntur red chillies, curry leaves, crushed garlic, and yogurt tadka.",
            price=260.0,
            discounted_price=229.0,
            image_url="https://images.unsplash.com/photo-1599487488170-d11ec9c172f0?w=600&fit=crop",
            is_veg=False,
            is_spicy=True,
            is_bestseller=True,
            rating=4.8,
            preparation_time=18,
            ingredients="Boneless Chicken, Curry Leaves, Guntur Red Chillies, Garlic, Spiced Yogurt"
        ),
        FoodItem(
            restaurant_id=r7.id,
            category_id=cat_curries.id,
            name="Paneer Butter Masala & 2 Butter Naans",
            description="Velvety tomato-cashew butter gravy simmered with soft paneer cubes, served with two tandoor-baked butter naans.",
            price=240.0,
            discounted_price=210.0,
            image_url="https://images.unsplash.com/photo-1603894584373-5ac82b2ae398?w=600&fit=crop",
            is_veg=True,
            is_spicy=False,
            is_bestseller=True,
            rating=4.8,
            preparation_time=18,
            ingredients="Fresh Paneer, Tomato Cashew Gravy, Cultured Butter, Kasuri Methi, Tandoori Naan"
        ),
        FoodItem(
            restaurant_id=r7.id,
            category_id=cat_tandoor.id,
            name="Tandoori Paneer Tikka Platter",
            description="Char-grilled smoky cottage cheese cubes marinated in hung curd, Kashmiri chilli, carom seeds, and bell peppers with mint chutney.",
            price=250.0,
            discounted_price=None,
            image_url="https://images.unsplash.com/photo-1567188040759-fb8a883dc6d8?w=600&fit=crop",
            is_veg=True,
            is_spicy=True,
            is_bestseller=False,
            rating=4.7,
            preparation_time=20,
            ingredients="Paneer Cubes, Hung Curd, Bell Peppers, Tandoori Spices, Mint Coriander Chutney"
        ),

        # 8. Brodipet Creamery, Lassi & Shakes
        FoodItem(
            restaurant_id=r8.id,
            category_id=cat_shakes.id,
            name="Alphonso Mango & Cardamom Lassi",
            description="Sun-ripened Alphonso mango pulp blended with creamy fresh yogurt, crushed green cardamom, and roasted pistachio slivers.",
            price=95.0,
            discounted_price=85.0,
            image_url="https://images.unsplash.com/photo-1505252585461-04db1eb84625?w=600&fit=crop",
            is_veg=True,
            is_bestseller=True,
            rating=4.9,
            preparation_time=8,
            ingredients="Alphonso Mango Pulp, Creamy Curd, Green Cardamom, Roasted Pistachios"
        ),
        FoodItem(
            restaurant_id=r8.id,
            category_id=cat_shakes.id,
            name="Royal Kesar Badam Cold Milk",
            description="Chilled thick milk slow-infused with Kashmiri saffron strands, crushed California almonds, and cardamom.",
            price=85.0,
            discounted_price=None,
            image_url="https://images.unsplash.com/photo-1544145945-f90425340c7e?w=600&fit=crop",
            is_veg=True,
            is_bestseller=True,
            rating=4.8,
            preparation_time=5,
            ingredients="Full Cream Milk, Kashmiri Saffron, Crushed Almonds, Cardamom"
        ),
        FoodItem(
            restaurant_id=r8.id,
            category_id=cat_shakes.id,
            name="Cold Brew Caramel Thick Shake",
            description="Chilled espresso blended with velvety vanilla ice cream, milk, and house-made salted caramel drizzle.",
            price=120.0,
            discounted_price=None,
            image_url="https://images.unsplash.com/photo-1517701604599-bb29b565090c?w=600&fit=crop",
            is_veg=True,
            is_bestseller=False,
            rating=4.8,
            preparation_time=6,
            ingredients="Cold Brew Espresso, Vanilla Ice Cream, Milk, Salted Caramel"
        )
    ]

    db.session.add_all(food_items)
    db.session.flush()

    # Coupons
    coupons = [
        Coupon(
            code="GUNTUR50",
            description="50% off on your Guntur food orders! (Max discount ₹150)",
            discount_type="percentage",
            discount_value=50.0,
            min_order_amount=199.0,
            max_discount=150.0,
            is_active=True
        ),
        Coupon(
            code="WELCOME50",
            description="50% off on your first order! (Max discount ₹150)",
            discount_type="percentage",
            discount_value=50.0,
            min_order_amount=199.0,
            max_discount=150.0,
            is_active=True
        ),
        Coupon(
            code="FOODIE20",
            description="Get 20% off on all orders over ₹299 (Max discount ₹100)",
            discount_type="percentage",
            discount_value=20.0,
            min_order_amount=299.0,
            max_discount=100.0,
            is_active=True
        ),
        Coupon(
            code="FREESHIP",
            description="Free delivery voucher across all Guntur zones (₹40 discount)",
            discount_type="fixed",
            discount_value=40.0,
            min_order_amount=149.0,
            is_active=True
        )
    ]
    db.session.add_all(coupons)

    # Guntur Reviews
    reviews = [
        Review(
            user_id=customer_id,
            restaurant_id=r1.id,
            rating=5.0,
            comment="Subani's Guntur Gongura Mutton Dum Biryani is unmatched! Rich ghee aroma and authentic Kothapet taste."
        ),
        Review(
            user_id=customer_id,
            restaurant_id=r2.id,
            rating=5.0,
            comment="Sankar Vilas Ghee Karam Dosa & Babai Podi Idli arrived piping hot in Brodipet—tastes just like dining in!"
        ),
        Review(
            user_id=customer_id,
            restaurant_id=r5.id,
            rating=4.9,
            comment="Crisp warm Triple Chocolate Belgian Waffle delivered super fast in Guntur. Loved the packaging!"
        )
    ]
    db.session.add_all(reviews)

    db.session.commit()
    print("[SEED] Successfully seeded FoodieHub with Guntur-only restaurants, foods, coupons, and reviews!")


def seed_database():
    print("[SEED] Checking existing records...")
    if User.query.first():
        print("[SEED] Database already populated. Skipping initial seed.")
        return

    print("[SEED] Seeding fresh Guntur data...")

    # 1. Users
    admin = User(
        name="Alexander Vance (Admin)",
        email="admin@foodiehub.com",
        phone="+91 9492438966",
        role="admin",
        avatar_url="https://images.unsplash.com/photo-1534528741775-53994a69daeb?w=200&h=200&fit=crop"
    )
    admin.set_password("admin123")

    customer = User(
        name="Sophia Martinez",
        email="customer@foodiehub.com",
        phone="+91 9492438966",
        role="customer",
        avatar_url="https://images.unsplash.com/photo-1494790108377-be9c29b29330?w=200&h=200&fit=crop"
    )
    customer.set_password("customer123")

    db.session.add_all([admin, customer])
    db.session.flush()

    # Customer Addresses in Guntur
    addr1 = Address(
        user_id=customer.id,
        label="Home",
        address_line="Brodipet 4th Lane, Flat 3A",
        city="Guntur",
        state="AP",
        postal_code="522002",
        phone="+91 9492438966",
        is_default=True
    )
    addr2 = Address(
        user_id=customer.id,
        label="Work",
        address_line="Arundelpet Main Road, Suite 201",
        city="Guntur",
        state="AP",
        postal_code="522002",
        phone="+91 9492438966",
        is_default=False
    )
    db.session.add_all([addr1, addr2])

    # 2. Catalog (Guntur-only restaurants, categories, foods, coupons, reviews)
    seed_catalog(customer.id)
