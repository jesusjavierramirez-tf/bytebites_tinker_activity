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


if __name__ == "__main__":
    # Create some menu items
    burger = MenuItem("Spicy Burger", 10.99, "Main", 4.5)
    soda = MenuItem("Large Soda", 2.99, "Drinks", 4.0)
    ice_cream = MenuItem("Vanilla Ice Cream", 5.99, "Desserts", 4.8)
    
    # Create a menu and add items
    menu = Menu()
    menu.add_item(burger)
    menu.add_item(soda)
    menu.add_item(ice_cream)
    
    print("=== MENU TEST ===")
    print(f"Total items in menu: {len(menu.get_all_items())}")
    print(f"Drinks in menu: {len(menu.filter_by_category('Drinks'))}")
    print(f"Desserts in menu: {len(menu.filter_by_category('Desserts'))}")
    
    # Create an order and add items
    order = Order()
    order.add_item(burger)
    order.add_item(soda)
    order.calculate_total()
    
    print("\n=== ORDER TEST ===")
    print(f"Items in order: {len(order.get_items())}")
    print(f"Order total: ${order.get_total():.2f}")
    
    # Create a customer and add an order
    customer = Customer("Alice")
    customer.add_order(order)
    
    print("\n=== CUSTOMER TEST ===")
    print(f"Customer name: {customer.get_name()}")
    print(f"Orders placed: {len(customer.get_purchase_history())}")
    
    print("\n✅ All scaffolds working correctly!")

