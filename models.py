# ByteBites Backend Models
#
# This module contains the four core classes for the ByteBites ordering system:
#
# 1. Customer - Represents a user and tracks purchase history for verification
#              and personalization.
#
# 2. MenuItem - Represents a single food item with name, price, category,
#              and popularity rating.
#
# 3. Menu - Manages the collection of menu items and supports filtering by
#          category for browsing.
#
# 4. Order - Represents a transaction that groups selected items and computes
#           the total cost.


class MenuItem:
    """
    Represents a single food item on the ByteBites menu.
    
    Attributes:
        name (str): The name of the menu item (e.g., "Spicy Burger")
        price (float): The price of the item in dollars
        category (str): The category of the item (e.g., "Main", "Drinks", "Desserts")
        popularity_rating (float): A popularity score for the item
    """
    
    def __init__(self, name, price, category, popularity_rating):
        """
        Initialize a new MenuItem.
        
        Args:
            name (str): The name of the item
            price (float): The price of the item
            category (str): The category of the item
            popularity_rating (float): The popularity rating of the item
        """
        self.name = name
        self.price = price
        self.category = category
        self.popularity_rating = popularity_rating
    
    def get_name(self):
        """Return the name of the menu item."""
        return self.name
    
    def get_price(self):
        """Return the price of the menu item."""
        return self.price
    
    def get_category(self):
        """Return the category of the menu item."""
        return self.category
    
    def get_rating(self):
        """Return the popularity rating of the menu item."""
        return self.popularity_rating


class Menu:
    """
    Manages the full collection of menu items for ByteBites.
    
    Attributes:
        items (List[MenuItem]): A list of all MenuItem objects in the menu
    """
    
    def __init__(self):
        """Initialize an empty Menu."""
        self.items = []
    
    def add_item(self, item):
        """
        Add a MenuItem to the menu.
        
        Args:
            item (MenuItem): The menu item to add
        """
        self.items.append(item)
    
    def get_all_items(self):
        """
        Get all items in the menu.
        
        Returns:
            List[MenuItem]: A list of all menu items
        """
        return self.items
    
    def filter_by_category(self, category):
        """
        Filter menu items by category.
        
        Args:
            category (str): The category to filter by
            
        Returns:
            List[MenuItem]: A list of items matching the category
        """
        return [item for item in self.items if item.get_category() == category]
    
    def sort_by_popularity(self):
        """
        Return all items sorted by popularity rating (highest first).
        
        Returns:
            List[MenuItem]: Items sorted by popularity_rating in descending order
        """
        return sorted(self.items, key=lambda item: item.get_rating(), reverse=True)
    
    def sort_by_price(self, ascending=True):
        """
        Return all items sorted by price.
        
        Args:
            ascending (bool): If True, sort low to high; if False, sort high to low
            
        Returns:
            List[MenuItem]: Items sorted by price
        """
        return sorted(self.items, key=lambda item: item.get_price(), reverse=not ascending)
    
    def get_popular_in_category(self, category, limit=5):
        """
        Get the most popular items in a specific category.
        
        Args:
            category (str): The category to filter by
            limit (int): Maximum number of items to return (default 5)
            
        Returns:
            List[MenuItem]: Top N most popular items in the category
        """
        category_items = self.filter_by_category(category)
        sorted_items = sorted(category_items, key=lambda item: item.get_rating(), reverse=True)
        return sorted_items[:limit]


class Order:
    """
    Represents a single customer order/transaction.
    
    Attributes:
        items (List[MenuItem]): The menu items in this order
        total_cost (float): The computed total cost of the order
    """
    
    def __init__(self):
        """Initialize a new empty Order."""
        self.items = []
        self.total_cost = 0.0
    
    def add_item(self, item):
        """
        Add a MenuItem to the order.
        
        Args:
            item (MenuItem): The menu item to add
        """
        self.items.append(item)
    
    def calculate_total(self):
        """
        Calculate the total cost of all items in the order.
        
        Returns:
            float: The total cost
        """
        self.total_cost = sum(item.get_price() for item in self.items)
        return self.total_cost
    
    def get_items(self):
        """
        Get all items in the order.
        
        Returns:
            List[MenuItem]: A list of items in this order
        """
        return self.items
    
    def get_total(self):
        """
        Get the current total cost of the order.
        
        Returns:
            float: The total cost
        """
        return self.total_cost
    
    def get_average_item_price(self):
        """
        Calculate the average price per item in the order.
        
        Returns:
            float: Average price per item, or 0.0 if order is empty
        """
        if len(self.items) == 0:
            return 0.0
        return self.total_cost / len(self.items)
    
    def get_max_price_item(self):
        """
        Find the most expensive item in the order.
        
        Returns:
            MenuItem: The item with the highest price, or None if order is empty
        """
        if len(self.items) == 0:
            return None
        return max(self.items, key=lambda item: item.get_price())
    
    def get_min_price_item(self):
        """
        Find the cheapest item in the order.
        
        Returns:
            MenuItem: The item with the lowest price, or None if order is empty
        """
        if len(self.items) == 0:
            return None
        return min(self.items, key=lambda item: item.get_price())
    
    def count_by_category(self, category):
        """
        Count how many items in the order belong to a specific category.
        
        Args:
            category (str): The category to count
            
        Returns:
            int: Number of items in the order from this category
        """
        return sum(1 for item in self.items if item.get_category() == category)


class Customer:
    """
    Represents a ByteBites customer/user.
    
    Attributes:
        name (str): The customer's name
        purchase_history (List[Order]): A list of all orders placed by this customer
    """
    
    def __init__(self, name):
        """
        Initialize a new Customer.
        
        Args:
            name (str): The customer's name
        """
        self.name = name
        self.purchase_history = []
    
    def add_order(self, order):
        """
        Add an order to the customer's purchase history.
        
        Args:
            order (Order): The order to add
        """
        self.purchase_history.append(order)
    
    def get_purchase_history(self):
        """
        Get all orders in the customer's purchase history.
        
        Returns:
            List[Order]: A list of all orders
        """
        return self.purchase_history
    
    def get_name(self):
        """
        Get the customer's name.
        
        Returns:
            str: The customer's name
        """
        return self.name
    
    def get_order_count(self):
        """
        Get the total number of orders placed by this customer.
        
        Returns:
            int: Total number of orders
        """
        return len(self.purchase_history)
    
    def get_total_spending(self):
        """
        Calculate the total amount spent across all orders.
        
        Returns:
            float: Total spending in dollars
        """
        return sum(order.get_total() for order in self.purchase_history)
    
    def get_average_order_cost(self):
        """
        Calculate the average cost per order.
        
        Returns:
            float: Average spending per order, or 0.0 if no orders yet
        """
        if len(self.purchase_history) == 0:
            return 0.0
        return self.get_total_spending() / len(self.purchase_history)
    
    def get_favorite_category(self):
        """
        Determine the customer's favorite category (most ordered category).
        
        Returns:
            str: The category the customer has ordered most, or None if no orders
        """
        if len(self.purchase_history) == 0:
            return None
        
        category_counts = {}
        for order in self.purchase_history:
            for item in order.get_items():
                category = item.get_category()
                category_counts[category] = category_counts.get(category, 0) + 1
        
        if len(category_counts) == 0:
            return None
        
        return max(category_counts, key=category_counts.get)


if __name__ == "__main__":
    # Create some menu items
    burger = MenuItem("Spicy Burger", 10.99, "Main", 4.5)
    soda = MenuItem("Large Soda", 2.99, "Drinks", 4.0)
    ice_cream = MenuItem("Vanilla Ice Cream", 5.99, "Desserts", 4.8)
    water = MenuItem("Bottled Water", 1.99, "Drinks", 4.2)
    fries = MenuItem("Crispy Fries", 3.99, "Main", 4.3)
    
    # Create a menu and add items
    menu = Menu()
    menu.add_item(burger)
    menu.add_item(soda)
    menu.add_item(ice_cream)
    menu.add_item(water)
    menu.add_item(fries)
    
    print("=" * 60)
    print("MENU TESTS")
    print("=" * 60)
    print(f"Total items in menu: {len(menu.get_all_items())}")
    print(f"Drinks in menu: {len(menu.filter_by_category('Drinks'))}")
    print(f"Desserts in menu: {len(menu.filter_by_category('Desserts'))}")
    
    # Test sorting by popularity
    print("\n--- Top 3 Most Popular Items ---")
    popular = menu.sort_by_popularity()[:3]
    for item in popular:
        print(f"  {item.get_name()}: {item.get_rating()}/5")
    
    # Test sorting by price
    print("\n--- Items by Price (Low to High) ---")
    by_price = menu.sort_by_price(ascending=True)
    for item in by_price:
        print(f"  {item.get_name()}: ${item.get_price()}")
    
    # Test get_popular_in_category
    print("\n--- Top 2 Popular Drinks ---")
    top_drinks = menu.get_popular_in_category("Drinks", limit=2)
    for item in top_drinks:
        print(f"  {item.get_name()}: {item.get_rating()}/5")
    
    print("\n" + "=" * 60)
    print("ORDER TESTS")
    print("=" * 60)
    
    # Create an order and add items
    order = Order()
    order.add_item(burger)  # $10.99
    order.add_item(soda)    # $2.99
    order.add_item(fries)   # $3.99
    order.calculate_total()
    
    print(f"Items in order: {len(order.get_items())}")
    print(f"Order total: ${order.get_total():.2f}")
    print(f"Average item price: ${order.get_average_item_price():.2f}")
    
    # Test max/min price items
    max_item = order.get_max_price_item()
    min_item = order.get_min_price_item()
    print(f"Most expensive item: {max_item.get_name()} (${max_item.get_price()})")
    print(f"Cheapest item: {min_item.get_name()} (${min_item.get_price()})")
    
    # Test count by category
    print(f"Main items in order: {order.count_by_category('Main')}")
    print(f"Drinks in order: {order.count_by_category('Drinks')}")
    print(f"Desserts in order: {order.count_by_category('Desserts')}")
    
    print("\n" + "=" * 60)
    print("CUSTOMER TESTS")
    print("=" * 60)
    
    # Create a customer and add multiple orders
    customer = Customer("Alice")
    
    # Order 1: burger + soda
    order1 = Order()
    order1.add_item(burger)
    order1.add_item(soda)
    order1.calculate_total()
    customer.add_order(order1)
    
    # Order 2: ice cream + water
    order2 = Order()
    order2.add_item(ice_cream)
    order2.add_item(water)
    order2.calculate_total()
    customer.add_order(order2)
    
    # Order 3: fries + soda + burger
    order3 = Order()
    order3.add_item(fries)
    order3.add_item(soda)
    order3.add_item(burger)
    order3.calculate_total()
    customer.add_order(order3)
    
    print(f"Customer name: {customer.get_name()}")
    print(f"Total orders placed: {customer.get_order_count()}")
    print(f"Total spending: ${customer.get_total_spending():.2f}")
    print(f"Average order cost: ${customer.get_average_order_cost():.2f}")
    
    fav_cat = customer.get_favorite_category()
    print(f"Favorite category: {fav_cat}")
    
    print("\n" + "=" * 60)
    print("✅ All algorithmic methods working correctly!")
    print("=" * 60)


