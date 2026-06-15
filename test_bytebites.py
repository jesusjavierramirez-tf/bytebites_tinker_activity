# Test suite for ByteBites backend models
#
# This module contains pytest tests for all four ByteBites classes:
# - Customer
# - MenuItem
# - Menu
# - Order

import pytest
from models import Customer, MenuItem, Menu, Order


class TestMenuItem:
    """Test suite for the MenuItem class."""
    
    def test_create_menuitem_with_all_attributes(self):
        """Verify that MenuItem stores name, price, category, and rating correctly."""
        item = MenuItem("Spicy Burger", 10.99, "Main", 4.5)
        assert item.get_name() == "Spicy Burger"
        assert item.get_price() == 10.99
        assert item.get_category() == "Main"
        assert item.get_rating() == 4.5
    
    def test_menuitem_getters_return_correct_types(self):
        """Verify that MenuItem getters return the correct data types."""
        item = MenuItem("Soda", 2.99, "Drinks", 4.0)
        assert isinstance(item.get_name(), str)
        assert isinstance(item.get_price(), float)
        assert isinstance(item.get_category(), str)
        assert isinstance(item.get_rating(), float)


class TestMenu:
    """Test suite for the Menu class."""
    
    def test_menu_starts_empty(self):
        """Verify that a new Menu starts with no items."""
        menu = Menu()
        assert len(menu.get_all_items()) == 0
    
    def test_add_single_item_to_menu(self):
        """Verify that adding one item to Menu increases count to 1."""
        menu = Menu()
        burger = MenuItem("Burger", 10.99, "Main", 4.5)
        menu.add_item(burger)
        assert len(menu.get_all_items()) == 1
    
    def test_add_multiple_items_to_menu(self):
        """Verify that multiple items can be added to Menu."""
        menu = Menu()
        burger = MenuItem("Burger", 10.99, "Main", 4.5)
        soda = MenuItem("Soda", 2.99, "Drinks", 4.0)
        ice_cream = MenuItem("Ice Cream", 5.99, "Desserts", 4.8)
        
        menu.add_item(burger)
        menu.add_item(soda)
        menu.add_item(ice_cream)
        
        assert len(menu.get_all_items()) == 3
    
    def test_filter_menu_by_category_drinks(self):
        """Verify that filtering 'Drinks' returns only drink items."""
        menu = Menu()
        burger = MenuItem("Burger", 10.99, "Main", 4.5)
        soda = MenuItem("Soda", 2.99, "Drinks", 4.0)
        water = MenuItem("Water", 1.99, "Drinks", 4.2)
        
        menu.add_item(burger)
        menu.add_item(soda)
        menu.add_item(water)
        
        drinks = menu.filter_by_category("Drinks")
        assert len(drinks) == 2
        assert all(item.get_category() == "Drinks" for item in drinks)
    
    def test_filter_menu_by_category_with_no_matches(self):
        """Verify that filtering for a non-existent category returns empty list."""
        menu = Menu()
        burger = MenuItem("Burger", 10.99, "Main", 4.5)
        menu.add_item(burger)
        
        desserts = menu.filter_by_category("Desserts")
        assert len(desserts) == 0
    
    def test_sort_menu_by_popularity(self):
        """Verify that items are sorted by popularity rating (highest first)."""
        menu = Menu()
        burger = MenuItem("Burger", 10.99, "Main", 4.5)
        ice_cream = MenuItem("Ice Cream", 5.99, "Desserts", 4.8)
        soda = MenuItem("Soda", 2.99, "Drinks", 4.0)
        
        menu.add_item(burger)
        menu.add_item(soda)
        menu.add_item(ice_cream)
        
        sorted_items = menu.sort_by_popularity()
        assert sorted_items[0].get_rating() == 4.8  # Ice cream (highest)
        assert sorted_items[1].get_rating() == 4.5  # Burger
        assert sorted_items[2].get_rating() == 4.0  # Soda (lowest)
    
    def test_sort_menu_by_price_ascending(self):
        """Verify that items are sorted by price from low to high."""
        menu = Menu()
        burger = MenuItem("Burger", 10.99, "Main", 4.5)
        soda = MenuItem("Soda", 2.99, "Drinks", 4.0)
        water = MenuItem("Water", 1.99, "Drinks", 4.2)
        
        menu.add_item(burger)
        menu.add_item(soda)
        menu.add_item(water)
        
        sorted_items = menu.sort_by_price(ascending=True)
        assert sorted_items[0].get_price() == 1.99  # Water (cheapest)
        assert sorted_items[1].get_price() == 2.99  # Soda
        assert sorted_items[2].get_price() == 10.99  # Burger (most expensive)
    
    def test_sort_menu_by_price_descending(self):
        """Verify that items are sorted by price from high to low when descending."""
        menu = Menu()
        burger = MenuItem("Burger", 10.99, "Main", 4.5)
        soda = MenuItem("Soda", 2.99, "Drinks", 4.0)
        water = MenuItem("Water", 1.99, "Drinks", 4.2)
        
        menu.add_item(burger)
        menu.add_item(soda)
        menu.add_item(water)
        
        sorted_items = menu.sort_by_price(ascending=False)
        assert sorted_items[0].get_price() == 10.99  # Burger (most expensive)
        assert sorted_items[1].get_price() == 2.99   # Soda
        assert sorted_items[2].get_price() == 1.99   # Water (cheapest)
    
    def test_get_popular_in_category_with_limit(self):
        """Verify that get_popular_in_category returns top N items sorted by rating."""
        menu = Menu()
        drinks = [
            MenuItem("Water", 1.99, "Drinks", 4.2),
            MenuItem("Soda", 2.99, "Drinks", 4.0),
            MenuItem("Juice", 3.99, "Drinks", 4.5),
        ]
        for drink in drinks:
            menu.add_item(drink)
        
        top_drinks = menu.get_popular_in_category("Drinks", limit=2)
        assert len(top_drinks) == 2
        assert top_drinks[0].get_name() == "Juice"  # Highest rating (4.5)
        assert top_drinks[1].get_name() == "Water"  # Second highest (4.2)


# ============================================================================
# ORDER TESTS
# ============================================================================

class TestOrder:
    """Test suite for the Order class."""
    
    def test_order_starts_empty(self):
        """Verify that a new Order starts with no items and $0 total."""
        order = Order()
        assert len(order.get_items()) == 0
        assert order.get_total() == 0.0
    
    def test_add_single_item_to_order(self):
        """Verify that adding one item to an Order increases item count."""
        order = Order()
        burger = MenuItem("Burger", 10.99, "Main", 4.5)
        order.add_item(burger)
        assert len(order.get_items()) == 1
    
    def test_calculate_total_with_single_item(self):
        """Verify that order total equals the price of a single item."""
        order = Order()
        burger = MenuItem("Burger", 10.99, "Main", 4.5)
        order.add_item(burger)
        order.calculate_total()
        assert order.get_total() == 10.99
    
    def test_calculate_total_with_multiple_items(self):
        """Verify that order total is the sum of all item prices."""
        order = Order()
        burger = MenuItem("Burger", 10.99, "Main", 4.5)
        soda = MenuItem("Soda", 2.99, "Drinks", 4.0)
        order.add_item(burger)
        order.add_item(soda)
        order.calculate_total()
        assert order.get_total() == pytest.approx(13.98)
    
    def test_order_total_is_zero_when_empty(self):
        """Verify that an empty order has a total of $0."""
        order = Order()
        assert order.get_total() == 0.0
    
    def test_get_average_item_price_with_items(self):
        """Verify that average item price is calculated correctly."""
        order = Order()
        burger = MenuItem("Burger", 10.99, "Main", 4.5)
        soda = MenuItem("Soda", 2.99, "Drinks", 4.0)
        ice_cream = MenuItem("Ice Cream", 5.99, "Desserts", 4.8)
        
        order.add_item(burger)
        order.add_item(soda)
        order.add_item(ice_cream)
        order.calculate_total()
        
        avg_price = order.get_average_item_price()
        assert avg_price == pytest.approx(6.66, rel=0.01)
    
    def test_get_average_item_price_when_empty(self):
        """Verify that average price for empty order is $0."""
        order = Order()
        assert order.get_average_item_price() == 0.0
    
    def test_get_max_price_item(self):
        """Verify that get_max_price_item returns the most expensive item."""
        order = Order()
        burger = MenuItem("Burger", 10.99, "Main", 4.5)
        soda = MenuItem("Soda", 2.99, "Drinks", 4.0)
        order.add_item(burger)
        order.add_item(soda)
        
        max_item = order.get_max_price_item()
        assert max_item.get_name() == "Burger"
        assert max_item.get_price() == 10.99
    
    def test_get_max_price_item_when_empty(self):
        """Verify that get_max_price_item returns None for empty order."""
        order = Order()
        assert order.get_max_price_item() is None
    
    def test_get_min_price_item(self):
        """Verify that get_min_price_item returns the cheapest item."""
        order = Order()
        burger = MenuItem("Burger", 10.99, "Main", 4.5)
        soda = MenuItem("Soda", 2.99, "Drinks", 4.0)
        order.add_item(burger)
        order.add_item(soda)
        
        min_item = order.get_min_price_item()
        assert min_item.get_name() == "Soda"
        assert min_item.get_price() == 2.99
    
    def test_get_min_price_item_when_empty(self):
        """Verify that get_min_price_item returns None for empty order."""
        order = Order()
        assert order.get_min_price_item() is None
    
    def test_count_by_category_single_category(self):
        """Verify that count_by_category counts items correctly."""
        order = Order()
        burger = MenuItem("Burger", 10.99, "Main", 4.5)
        fries = MenuItem("Fries", 3.99, "Main", 4.3)
        soda = MenuItem("Soda", 2.99, "Drinks", 4.0)
        
        order.add_item(burger)
        order.add_item(fries)
        order.add_item(soda)
        
        assert order.count_by_category("Main") == 2
        assert order.count_by_category("Drinks") == 1
    
    def test_count_by_category_no_matches(self):
        """Verify that count_by_category returns 0 for non-existent category."""
        order = Order()
        burger = MenuItem("Burger", 10.99, "Main", 4.5)
        order.add_item(burger)
        
        assert order.count_by_category("Desserts") == 0


# ============================================================================
# CUSTOMER TESTS
# ============================================================================

class TestCustomer:
    """Test suite for the Customer class."""
    
    def test_create_customer_with_name(self):
        """Verify that Customer stores name correctly."""
        customer = Customer("Alice")
        assert customer.get_name() == "Alice"
    
    def test_customer_starts_with_empty_history(self):
        """Verify that a new Customer has no purchase history."""
        customer = Customer("Alice")
        assert len(customer.get_purchase_history()) == 0
    
    def test_add_order_to_customer(self):
        """Verify that adding an order to Customer increases order count."""
        customer = Customer("Alice")
        order = Order()
        burger = MenuItem("Burger", 10.99, "Main", 4.5)
        order.add_item(burger)
        order.calculate_total()
        
        customer.add_order(order)
        assert customer.get_order_count() == 1
    
    def test_add_multiple_orders_to_customer(self):
        """Verify that multiple orders can be added to customer's history."""
        customer = Customer("Alice")
        
        order1 = Order()
        order1.add_item(MenuItem("Burger", 10.99, "Main", 4.5))
        order1.calculate_total()
        
        order2 = Order()
        order2.add_item(MenuItem("Soda", 2.99, "Drinks", 4.0))
        order2.calculate_total()
        
        customer.add_order(order1)
        customer.add_order(order2)
        
        assert customer.get_order_count() == 2
    
    def test_get_total_spending_single_order(self):
        """Verify that total spending with one order is correct."""
        customer = Customer("Alice")
        order = Order()
        burger = MenuItem("Burger", 10.99, "Main", 4.5)
        soda = MenuItem("Soda", 2.99, "Drinks", 4.0)
        order.add_item(burger)
        order.add_item(soda)
        order.calculate_total()
        
        customer.add_order(order)
        assert customer.get_total_spending() == pytest.approx(13.98)
    
    def test_get_total_spending_multiple_orders(self):
        """Verify that total spending across multiple orders is correct."""
        customer = Customer("Alice")
        
        order1 = Order()
        order1.add_item(MenuItem("Burger", 10.99, "Main", 4.5))
        order1.calculate_total()
        
        order2 = Order()
        order2.add_item(MenuItem("Soda", 2.99, "Drinks", 4.0))
        order2.calculate_total()
        
        customer.add_order(order1)
        customer.add_order(order2)
        
        assert customer.get_total_spending() == pytest.approx(13.98)
    
    def test_get_total_spending_no_orders(self):
        """Verify that total spending with no orders is $0."""
        customer = Customer("Alice")
        assert customer.get_total_spending() == 0.0
    
    def test_get_average_order_cost_single_order(self):
        """Verify that average order cost with one order is correct."""
        customer = Customer("Alice")
        order = Order()
        order.add_item(MenuItem("Burger", 10.99, "Main", 4.5))
        order.calculate_total()
        customer.add_order(order)
        
        assert customer.get_average_order_cost() == pytest.approx(10.99)
    
    def test_get_average_order_cost_multiple_orders(self):
        """Verify that average order cost across multiple orders is correct."""
        customer = Customer("Alice")
        
        order1 = Order()
        order1.add_item(MenuItem("Burger", 10.99, "Main", 4.5))
        order1.calculate_total()
        
        order2 = Order()
        order2.add_item(MenuItem("Soda", 2.99, "Drinks", 4.0))
        order2.calculate_total()
        
        customer.add_order(order1)
        customer.add_order(order2)
        
        assert customer.get_average_order_cost() == pytest.approx(6.99)
    
    def test_get_average_order_cost_no_orders(self):
        """Verify that average order cost with no orders is $0."""
        customer = Customer("Alice")
        assert customer.get_average_order_cost() == 0.0
    
    def test_get_favorite_category_single_order(self):
        """Verify that favorite category is identified correctly."""
        customer = Customer("Alice")
        order = Order()
        order.add_item(MenuItem("Burger", 10.99, "Main", 4.5))
        order.add_item(MenuItem("Fries", 3.99, "Main", 4.3))
        order.add_item(MenuItem("Soda", 2.99, "Drinks", 4.0))
        order.calculate_total()
        
        customer.add_order(order)
        assert customer.get_favorite_category() == "Main"
    
    def test_get_favorite_category_multiple_orders(self):
        """Verify that favorite category is determined across all orders."""
        customer = Customer("Alice")
        
        order1 = Order()
        order1.add_item(MenuItem("Burger", 10.99, "Main", 4.5))
        order1.add_item(MenuItem("Soda", 2.99, "Drinks", 4.0))
        order1.calculate_total()
        
        order2 = Order()
        order2.add_item(MenuItem("Water", 1.99, "Drinks", 4.2))
        order2.add_item(MenuItem("Juice", 3.99, "Drinks", 4.5))
        order2.calculate_total()
        
        customer.add_order(order1)
        customer.add_order(order2)
        
        assert customer.get_favorite_category() == "Drinks"  # 3 drinks vs 1 main
    
    def test_get_favorite_category_no_orders(self):
        """Verify that favorite category returns None when no orders exist."""
        customer = Customer("Alice")
        assert customer.get_favorite_category() is None

