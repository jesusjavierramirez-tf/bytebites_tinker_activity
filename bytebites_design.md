# ByteBites Final UML Class Diagram

## System Architecture

```
╔════════════════════════════════════════════════════════════════════════════╗
║                          BYTEBITES SYSTEM DESIGN                           ║
╚════════════════════════════════════════════════════════════════════════════╝

┌─────────────────────────────────────────┐
│            CUSTOMER                     │
├─────────────────────────────────────────┤
│ Attributes:                             │
│  - name: str                            │
│  - purchase_history: List[Order]        │
├─────────────────────────────────────────┤
│ Methods:                                │
│  + __init__(name: str)                  │
│  + add_order(order: Order) → None       │
│  + get_purchase_history() → List[Order] │
│  + get_name() → str                     │
└──────────────────┬──────────────────────┘
                   │
                   │ 1 ──→ * (places many)
                   │
                   ▼
┌─────────────────────────────────────────┐
│             ORDER                       │
├─────────────────────────────────────────┤
│ Attributes:                             │
│  - items: List[MenuItem]                │
│  - total_cost: float                    │
├─────────────────────────────────────────┤
│ Methods:                                │
│  + __init__()                           │
│  + add_item(item: MenuItem) → None      │
│  + calculate_total() → float            │
│  + get_items() → List[MenuItem]         │
│  + get_total() → float                  │
└──────────────────┬──────────────────────┘
                   │
                   │ 1 ──→ * (contains)
                   │
                   ▼
      ┌────────────────────────────┐
      │      MENUITEM              │
      ├────────────────────────────┤
      │ Attributes:                │
      │  - name: str               │
      │  - price: float            │
      │  - category: str           │
      │  - popularity_rating: float│
      ├────────────────────────────┤
      │ Methods:                   │
      │  + __init__(...)           │
      │  + get_name() → str        │
      │  + get_price() → float     │
      │  + get_category() → str    │
      │  + get_rating() → float    │
      └────────┬───────────────────┘
               │
               │ * ←─ 1 (managed by)
               │
      ┌────────▼───────────────────┐
      │        MENU                │
      ├────────────────────────────┤
      │ Attributes:                │
      │  - items: List[MenuItem]   │
      ├────────────────────────────┤
      │ Methods:                   │
      │  + __init__()              │
      │  + add_item(item) → None   │
      │  + get_all_items()         │
      │    → List[MenuItem]        │
      │  + filter_by_category(    │
      │    cat: str)               │
      │    → List[MenuItem]        │
      └────────────────────────────┘
```

---

## Detailed Class Specifications

### 1. **Customer**
**Purpose:** Represents a user of the ByteBites app; enables user verification and personalization through purchase history tracking.

**Attributes:**
| Name | Type | Description |
|:--|:--|:--|
| `name` | `str` | The customer's name (identifies the user) |
| `purchase_history` | `List[Order]` | All orders the customer has placed |

**Methods:**
| Method | Parameters | Returns | Purpose |
|:--|:--|:--|:--|
| `__init__` | `name: str` | — | Initialize a new customer with a name |
| `add_order` | `order: Order` | `None` | Add a completed order to purchase history |
| `get_purchase_history` | — | `List[Order]` | Retrieve all past orders |
| `get_name` | — | `str` | Get the customer's name |

**Design Notes:**
- Stores identity and historical data
- Simple design for user verification and personalization
- No validation logic (that would be in a service layer)

---

### 2. **MenuItem**
**Purpose:** Represents a single food item available for purchase; stores all metadata needed for browsing and ordering.

**Attributes:**
| Name | Type | Description |
|:--|:--|:--|
| `name` | `str` | Name of the food item (e.g., "Spicy Burger") |
| `price` | `float` | Cost in dollars |
| `category` | `str` | Category name (e.g., "Drinks", "Desserts") |
| `popularity_rating` | `float` | Popularity score (typically 0-5 or 0-100) |

**Methods:**
| Method | Parameters | Returns | Purpose |
|:--|:--|:--|:--|
| `__init__` | `name, price, category, rating` | — | Create a new menu item with all attributes |
| `get_name` | — | `str` | Return the item name |
| `get_price` | — | `float` | Return the item price |
| `get_category` | — | `str` | Return the item category |
| `get_rating` | — | `float` | Return the popularity rating |

**Design Notes:**
- Immutable after creation (getters only)
- All attributes required by the spec
- Ready for sorting/filtering operations

---

### 3. **Menu**
**Purpose:** Manages the full collection of food items; provides browsing and filtering capabilities.

**Attributes:**
| Name | Type | Description |
|:--|:--|:--|
| `items` | `List[MenuItem]` | All available menu items |

**Methods:**
| Method | Parameters | Returns | Purpose |
|:--|:--|:--|:--|
| `__init__` | — | — | Initialize an empty menu |
| `add_item` | `item: MenuItem` | `None` | Add a menu item to the collection |
| `get_all_items` | — | `List[MenuItem]` | Return all menu items |
| `filter_by_category` | `category: str` | `List[MenuItem]` | Return items matching a specific category |

**Design Notes:**
- Central registry for all food items
- Supports category filtering (core feature)
- Enables browsing and search functionality

---

### 4. **Order**
**Purpose:** Represents a single customer transaction; groups items and computes total cost.

**Attributes:**
| Name | Type | Description |
|:--|:--|:--|
| `items` | `List[MenuItem]` | Menu items selected by the customer |
| `total_cost` | `float` | Computed total price of all items |

**Methods:**
| Method | Parameters | Returns | Purpose |
|:--|:--|:--|:--|
| `__init__` | — | — | Create a new empty order |
| `add_item` | `item: MenuItem` | `None` | Add a menu item to the order |
| `calculate_total` | — | `float` | Compute total cost and update `total_cost` |
| `get_items` | — | `List[MenuItem]` | Return all items in the order |
| `get_total` | — | `float` | Return the current total cost |

**Design Notes:**
- Accumulates items during ordering
- Computes cost on demand
- Ready for checkout/payment processing

---

## System Relationships

```
CUSTOMER ──(1:many)──> ORDER ──(1:many)──> MENUITEM
   ▲                                            △
   │                                            │
   └──────── has many purchases ────────────────┘

MENU ──(1:many)──> MENUITEM
 △                    │
 │                    │
 └────── manages ─────┘
```

### Key Relationships Explained:

1. **Customer → Order (1:many)**
   - One customer can place multiple orders
   - Each order belongs to one customer
   - Used to track purchase history

2. **Order → MenuItem (1:many)**
   - One order contains multiple menu items
   - Each menu item can appear in multiple orders
   - Represents a shopping cart transaction

3. **Menu → MenuItem (1:many)**
   - One menu contains all available items
   - Each item belongs to one menu
   - Enables centralized inventory management

---

## Design Verification Against Spec

| Spec Requirement | Implementation | Status |
|:--|:--|:--|
| Manage customers with names | `Customer.name` | ✅ |
| Track purchase history | `Customer.purchase_history` | ✅ |
| Verify real users | `Customer.add_order()` | ✅ |
| Browse food items | `MenuItem` class | ✅ |
| Track name, price, category, rating | `MenuItem` attributes | ✅ |
| Manage full item collection | `Menu.items` | ✅ |
| Filter by category | `Menu.filter_by_category()` | ✅ |
| Group items into transaction | `Order.items` | ✅ |
| Store selected items | `Order.add_item()` | ✅ |
| Compute total cost | `Order.calculate_total()` | ✅ |

**Result:** ✅ **100% aligned with specification**

---

## Design Principles Applied

1. **Simplicity:** Four focused classes, each with a single responsibility
2. **Completeness:** All spec requirements represented
3. **No Over-Engineering:** No extra classes, patterns, or features
4. **Clear Contracts:** Methods have clear inputs and outputs
5. **Data-Driven:** Focus on storing and retrieving data; logic kept minimal
6. **Testability:** Simple structure makes testing straightforward

---

## Notes for Implementation (Part 2)

When implementing these classes in Python:
- Use `__init__` for initialization
- Use property decorators sparingly (getters can be simple methods)
- Keep methods focused and non-overlapping
- Use type hints in method signatures
- Add docstrings to classes and methods
- Consider list operations for filtering and totaling in Order

---

**Status:** ✅ **FINAL UML DESIGN COMPLETE**

This design is ready to be translated into Python class scaffolds in Part 2.
