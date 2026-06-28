# Sample Inputs & Outputs

This document showcases the execution traces of the **E-Commerce AI Support Agent** for various customer support scenarios.

---

## 1. Track Order (Simple Retrieval)

*   **User Question:** `Where is ORD-1002?`
*   **Detected Intent:** `track_order`
*   **Tool Execution Chain:**
    1.  `get_order(order_id="ORD-1002")` -> Fetches order details.
    2.  `get_product(product_id="PRD-1001")` -> Fetches the product information for the item in the order.
*   **Agent Response:**
    > "Good news! Maya, your order ORD-1002 for Nike Pegasus Trail Runner has been shipped via Delhivery (Tracking: TRK-28473) and is expected to arrive on 29 June 2026."

---

## 2. Product Details & Availability (Simple Search)

*   **User Question:** `Is PRD-2002 available?`
*   **Detected Intent:** `product_details`
*   **Tool Execution Chain:**
    1.  `get_product(product_id="PRD-2002")` -> Fetches product specifications and stock status.
*   **Agent Response:**
    > "I found the product details for Minimal Laptop Backpack. Unfortunately, this item is currently out of stock."

---

## 3. Product Keyword Search (Search Indexing)

*   **User Question:** `Find headphones`
*   **Detected Intent:** `search_product`
*   **Tool Execution Chain:**
    1.  `search_products(query="headphones")` -> Queries matching keywords in descriptions, categories, or brands.
*   **Agent Response:**
    > "I found 3 products matching your search: Sony WH-1000XM4 Wireless, JBL Tune 760NC Noise Canceling, and boAt Rockerz 550 Over-Ear. Let me know if you would like details or comparisons on any of these!"

---

## 4. Price Comparison & Tool Chaining (Sequential Chaining)

*   **Context (Session Memory):** The user previously tracked order `ORD-1002` (product: `PRD-1001` - Nike Pegasus Trail Runner at Rs. 5,999).
*   **User Question:** `Find cheaper alternatives`
*   **Detected Intent:** `price_comparison` (utilizing active product context `PRD-1001` from memory)
*   **Tool Execution Chain:**
    1.  `search_products(category="Running Shoes", max_price=5999, exclude_product_id="PRD-1001")` -> Searches for items in the same category that cost less.
*   **Agent Response:**
    > "I found 2 similar options. The best upfront saving is Rs. 2,500 with Puma Velocity Nitro (Rs. 3,499, Rated: 4.6/5). You can also save Rs. 2,000 with Adidas Run Lite (Rs. 3,999, Rated: 4.2/5)."

---

## 5. Error Handling (Invalid Order ID)

*   **User Question:** `Track ORD-9999`
*   **Detected Intent:** `track_order`
*   **Tool Execution Chain:**
    1.  `get_order(order_id="ORD-9999")` -> Returns empty/null result.
*   **Agent Response:**
    > "I couldn't find an order with ID ORD-9999. Please check the Order ID and try again."

---

## 6. Error Handling (Empty Search Results)

*   **User Question:** `Find velvet moon boots`
*   **Detected Intent:** `search_product`
*   **Tool Execution Chain:**
    1.  `search_products(query="velvet moon boots")` -> Returns empty list.
*   **Agent Response:**
    > "No products matched your search. Try searching with different keywords."
