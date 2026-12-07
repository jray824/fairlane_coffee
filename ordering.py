
import streamlit as st
import pandas as pd
from datetime import datetime
from uuid import uuid4
from barista import render_weekly_plan
from database import save_order, load_orders


# ============================================================
# 1. SUBSCRIPTION DATA
# ============================================================

SUBSCRIPTIONS = {
    "No Subscription": {
        "price": 0.00,
        "drinks": 0,
        "description": "Pay for individual orders."
    },
    "Daily Ritual": {
        "price": 29.99,
        "drinks": 4,
        "description": (
            "Basic mood recommendations and member-only offers."
        )
    },
    "Balanced Living": {
        "price": 59.99,
        "drinks": 10,
        "description": (
            "AI personalization, one monthly wellness add-on, "
            "and priority ordering."
        )
    },
    "Whole Wellness": {
        "price": 99.99,
        "drinks": 20,
        "description": (
            "Advanced AI personalization, weekly drink plans, "
            "two monthly wellness add-ons, and seasonal drinks."
        )
    }
}


# ============================================================
# 2. INITIALIZE SESSION STATE
# ============================================================

def initialize_ordering():

    defaults = {
        "cart": {},
        "order_history": load_orders(),
        "selected_subscription": "No Subscription",
        "active_subscription": "No Subscription",
        "last_order": None
    }

    for key, value in defaults.items():

        if key not in st.session_state:
            st.session_state[key] = value


# ============================================================
# 3. SHOPPING CART FUNCTIONS
# ============================================================

def add_to_cart(item_name):

    cart = st.session_state["cart"]

    cart[item_name] = cart.get(item_name, 0) + 1

    st.session_state["last_order"] = None


def remove_from_cart(item_name):

    cart = st.session_state["cart"]

    if item_name in cart:

        cart[item_name] -= 1

        if cart[item_name] <= 0:
            del cart[item_name]


def delete_from_cart(item_name):

    st.session_state["cart"].pop(item_name, None)


def clear_cart():

    st.session_state["cart"] = {}


# ============================================================
# 4. INTERACTIVE MENU
# ============================================================

def render_ordering_menu(menu_df):

    initialize_ordering()

    st.markdown("## 🛍️ Build Your Order")

    st.write(
        "Explore our mood-inspired menu and add your "
        "favorite items to your shopping cart."
    )

    col1, col2 = st.columns(2)

    with col1:

        selected_mood = st.selectbox(
            "Shop by mood",
            ["All"] + sorted(
                menu_df["Target Mood"].unique().tolist()
            ),
            key="shop_mood"
        )

    with col2:

        selected_category = st.selectbox(
            "Shop by category",
            ["All"] + sorted(
                menu_df["Category"].unique().tolist()
            ),
            key="shop_category"
        )

    filtered_menu = menu_df.copy()

    if selected_mood != "All":

        filtered_menu = filtered_menu[
            filtered_menu["Target Mood"] == selected_mood
        ]

    if selected_category != "All":

        filtered_menu = filtered_menu[
            filtered_menu["Category"] == selected_category
        ]

    mood_icons = {
        "Focus": "🎯",
        "Calm": "🌿",
        "Energy": "⚡",
        "Recovery": "🌞"
    }

    if filtered_menu.empty:
        st.info("No menu items match these filters.")

    items = filtered_menu.to_dict("records")

    for start in range(0, len(items), 3):

        columns = st.columns(3)

        for column, item in zip(
            columns,
            items[start:start + 3]
        ):

            with column:

                with st.container(border=True):

                    mood = item["Target Mood"]

                    st.markdown(
                        f"### {mood_icons.get(mood, '☕')} "
                        f"{item['Item']}"
                    )

                    st.caption(
                        f"{item['Category']} | {mood}"
                    )

                    st.write(item["Description"])

                    st.markdown(
                        f"**Wellness ingredient:** "
                        f"{item['Key Wellness Ingredient']}"
                    )

                    st.caption(
                        f"{item['Calories']} calories"
                    )

                    st.markdown(
                        f"### ${item['Price']:.2f}"
                    )

                    st.button(
                        "Add to Cart",
                        key=f"add_{item['Item']}",
                        on_click=add_to_cart,
                        args=(item["Item"],),
                        use_container_width=True
                    )

    cart_count = sum(
        st.session_state["cart"].values()
    )

    st.caption(
        f"🛒 You currently have {cart_count} item(s) in your cart."
    )


# ============================================================
# 5. SUBSCRIPTION SELECTION
# ============================================================

def render_subscriptions(menu_df, preferences):

    initialize_ordering()

    st.markdown("## 🌱 Fairlane Wellness Memberships")

    st.write(
        "Build a consistent coffee routine with a "
        "personalized monthly subscription."
    )

    plan_names = [
        "Daily Ritual",
        "Balanced Living",
        "Whole Wellness"
    ]

    columns = st.columns(3)

    for column, plan_name in zip(columns, plan_names):

        plan = SUBSCRIPTIONS[plan_name]

        with column:

            with st.container(border=True):

                st.markdown(f"### {plan_name}")

                st.markdown(
                    f"## ${plan['price']:.2f}"
                )

                st.caption("Per month")

                st.markdown(
                    f"**{plan['drinks']} drinks per month**"
                )

                st.write(plan["description"])

                average_price = (
                    plan["price"] / plan["drinks"]
                )

                st.caption(
                    f"${average_price:.2f} per included drink, "
                    "before other membership benefits."
                )

    st.caption(
        "Active membership: "
        + st.session_state["active_subscription"]
    )

    selected_plan = st.radio(
        "Choose a subscription for your checkout",
        list(SUBSCRIPTIONS.keys()),
        key="selected_subscription"
    )

    if selected_plan != "No Subscription":

        plan = SUBSCRIPTIONS[selected_plan]

        st.success(
            f"You selected {selected_plan} for "
            f"${plan['price']:.2f} per month."
        )

    render_weekly_plan(
        menu_df,
        preferences,
        selected_plan
    )

    return selected_plan


# ============================================================
# 6. CHECKOUT CALLBACK
# ============================================================


def complete_checkout(menu_df):

    cart = st.session_state["cart"]

    selected_plan = st.session_state[
        "selected_subscription"
    ]

    menu_lookup = menu_df.set_index("Item").to_dict("index")

    order_items = []

    subtotal = 0.00

    for item_name, quantity in cart.items():

        item = menu_lookup[item_name]

        unit_price = float(item["Price"])

        item_total = round(unit_price * quantity, 2)

        subtotal += item_total

        order_items.append({
            "Item": item_name,
            "Quantity": quantity,
            "Unit Price": unit_price,
            "Total": item_total,
            "Target Mood": item["Target Mood"]
        })

    subscription_price = SUBSCRIPTIONS[
        selected_plan
    ]["price"]

    if not order_items and subscription_price == 0:
        return

    order = {
        "Order ID": "FL-" + uuid4().hex[:8].upper(),
        "Date": datetime.now().strftime("%Y-%m-%d %H:%M"),
        "Items": order_items,
        "Item Count": sum(cart.values()),
        "Subtotal": round(subtotal, 2),
        "Subscription": selected_plan,
        "Subscription Price": subscription_price,
        "Total": round(subtotal + subscription_price, 2),
        "Status": "Simulated Checkout"
    }

    # Save the order to SQLite
    try:
        save_order(order)

    except Exception:
        st.error(
            "The order could not be saved. "
            "Please try again."
        )
        return

    # Retrieve saved orders
    st.session_state["order_history"] = load_orders()

    st.session_state["last_order"] = order

    if selected_plan != "No Subscription":

        st.session_state[
            "active_subscription"
        ] = selected_plan

    st.session_state["cart"] = {}

    st.session_state[
        "selected_subscription"
    ] = "No Subscription"


# ============================================================
# 7. DISPLAY SHOPPING CART
# ============================================================

def render_cart(menu_df):

    initialize_ordering()

    st.markdown("## 🛒 Your Shopping Cart")

    cart = st.session_state["cart"]

    menu_lookup = menu_df.set_index("Item").to_dict("index")

    subtotal = 0.00

    if not cart:

        st.info("Your shopping cart is empty.")

    else:

        for item_name, quantity in list(cart.items()):

            item = menu_lookup[item_name]

            unit_price = float(item["Price"])

            item_total = round(
                unit_price * quantity,
                2
            )

            subtotal += item_total

            with st.container(border=True):

                col1, col2, col3, col4, col5 = st.columns(
                    [4, 1, 1, 1, 2]
                )

                with col1:

                    st.markdown(f"**{item_name}**")

                    st.caption(
                        f"${unit_price:.2f} each | "
                        f"Total: ${item_total:.2f}"
                    )

                with col2:

                    st.button(
                        "−",
                        key=f"minus_{item_name}",
                        on_click=remove_from_cart,
                        args=(item_name,)
                    )

                with col3:

                    st.markdown(f"**{quantity}**")

                with col4:

                    st.button(
                        "+",
                        key=f"plus_{item_name}",
                        on_click=add_to_cart,
                        args=(item_name,)
                    )

                with col5:

                    st.button(
                        "Remove",
                        key=f"remove_{item_name}",
                        on_click=delete_from_cart,
                        args=(item_name,)
                    )

        st.button(
            "Clear Cart",
            on_click=clear_cart,
            key="clear_cart"
        )

    selected_plan = st.session_state[
        "selected_subscription"
    ]

    subscription_price = SUBSCRIPTIONS[
        selected_plan
    ]["price"]

    total = round(
        subtotal + subscription_price,
        2
    )

    st.divider()

    st.markdown("### Order Summary")

    col1, col2, col3 = st.columns(3)

    with col1:

        st.metric(
            "Menu Subtotal",
            f"${subtotal:.2f}"
        )

    with col2:

        st.metric(
            "Subscription",
            f"${subscription_price:.2f}"
        )

    with col3:

        st.metric(
            "Total Before Tax",
            f"${total:.2f}"
        )

    if selected_plan != "No Subscription":

        st.caption(
            f"Selected membership: {selected_plan}. "
            "The subscription amount represents the first month."
        )

    st.caption(
        "Individual menu purchases are charged separately "
        "from subscription drink allowances in this prototype."
    )

    st.button(
        "Complete Demo Checkout",
        type="primary",
        use_container_width=True,
        disabled=(total == 0),
        on_click=complete_checkout,
        args=(menu_df,),
        key="complete_checkout"
    )

    st.caption(
        "University capstone simulation. "
        "No real payment or recurring billing is processed."
    )

    if st.session_state["last_order"] is not None:

        order = st.session_state["last_order"]

        st.success(
            f"Thank you for choosing Fairlane! "
            f"Demo order {order['Order ID']} was completed."
        )

        st.markdown("### 🧾 Your Receipt")

        st.write(
            f"**Order ID:** {order['Order ID']}"
        )

        st.write(
            f"**Date:** {order['Date']}"
        )

        if order["Items"]:

            receipt_df = pd.DataFrame(order["Items"])

            st.dataframe(
                receipt_df,
                hide_index=True,
                use_container_width=True,
                column_config={
                    "Unit Price": st.column_config.NumberColumn(
                        format="$%.2f"
                    ),
                    "Total": st.column_config.NumberColumn(
                        format="$%.2f"
                    )
                }
            )

        st.write(
            f"**Subscription:** {order['Subscription']}"
        )

        st.markdown(
            f"### Order Total: ${order['Total']:.2f}"
        )

        st.caption("No payment was collected.")


# ============================================================
# 8. ORDER HISTORY
# ============================================================

def render_order_history():

    initialize_ordering()

    with st.expander("📋 View Your Order History"):

        orders = st.session_state["order_history"]

        if not orders:

            st.write(
                "Your completed demo orders will appear here."
            )

            return

        history_data = []

        for order in orders:

            history_data.append({
                "Order ID": order["Order ID"],
                "Date": order["Date"],
                "Items": order["Item Count"],
                "Subscription": order["Subscription"],
                "Total": order["Total"],
                "Status": order["Status"]
            })

        history_df = pd.DataFrame(history_data)

        st.dataframe(
            history_df,
            hide_index=True,
            use_container_width=True,
            column_config={
                "Total": st.column_config.NumberColumn(
                    format="$%.2f"
                )
            }
        )
