
import streamlit as st
import pandas as pd
from datetime import date

from barista import render_ai_barista

from ordering import (
    initialize_ordering,
    render_ordering_menu,
    render_subscriptions,
    render_cart,
    render_order_history
)

from analytics import render_manager_dashboard
from strategy import render_strategy_dashboard

from database import (
    initialize_database,
    seed_reviews,
    load_reviews,
    save_review
)

from executive import (
    render_executive_dashboard,
    render_startup_analysis,
    render_demo_controls,
    render_ai_governance
)

from branding import (
    apply_branding,
    render_sidebar_brand,
    render_hero
)

# ============================================================
# 1. PAGE CONFIGURATION
# ============================================================

st.set_page_config(
    page_title="Fairlane Coffee House",
    page_icon="☕",
    layout="wide",
    initial_sidebar_state="expanded"
)

apply_branding()



# ============================================================
# 3. MOCK MENU DATA
# ============================================================

menu_data = [
    {
        "Item": "The Deep Focus Latte",
        "Category": "Coffee",
        "Target Mood": "Focus",
        "Price": 6.50,
        "Calories": 140,
        "Key Wellness Ingredient": "Lion's Mane",
        "Description": "Espresso, oat milk, cinnamon, and Lion's Mane mushroom."
    },
    {
        "Item": "Golden Hour Matcha",
        "Category": "Tea",
        "Target Mood": "Energy",
        "Price": 6.75,
        "Calories": 120,
        "Key Wellness Ingredient": "Matcha + L-Theanine",
        "Description": "Ceremonial matcha designed for a smooth, steady energy experience."
    },
    {
        "Item": "The Unwind Mocha",
        "Category": "Coffee",
        "Target Mood": "Calm",
        "Price": 6.95,
        "Calories": 190,
        "Key Wellness Ingredient": "Ashwagandha",
        "Description": "Chocolate mocha with an optional Ashwagandha wellness boost."
    },
    {
        "Item": "Sunrise Ginger Brew",
        "Category": "Tea",
        "Target Mood": "Recovery",
        "Price": 5.75,
        "Calories": 80,
        "Key Wellness Ingredient": "Ginger + Turmeric",
        "Description": "A warming ginger and turmeric infusion with lemon."
    },
    {
        "Item": "Brainpower Cold Brew",
        "Category": "Coffee",
        "Target Mood": "Focus",
        "Price": 6.25,
        "Calories": 90,
        "Key Wellness Ingredient": "Lion's Mane",
        "Description": "Smooth cold brew with an optional Lion's Mane addition."
    },
    {
        "Item": "Lavender Cloud Latte",
        "Category": "Coffee",
        "Target Mood": "Calm",
        "Price": 6.50,
        "Calories": 160,
        "Key Wellness Ingredient": "Lavender",
        "Description": "Espresso with steamed milk and a delicate lavender infusion."
    },
    {
        "Item": "Electric Green Smoothie",
        "Category": "Smoothie",
        "Target Mood": "Energy",
        "Price": 7.50,
        "Calories": 220,
        "Key Wellness Ingredient": "Matcha + Spinach",
        "Description": "A refreshing blend of matcha, spinach, banana, and almond milk."
    },
    {
        "Item": "Golden Reset Tea",
        "Category": "Tea",
        "Target Mood": "Recovery",
        "Price": 5.50,
        "Calories": 60,
        "Key Wellness Ingredient": "Ginger + Turmeric",
        "Description": "A caffeine-free herbal tea with ginger, turmeric, and honey."
    },
    {
        "Item": "Focus Fuel Energy Bites",
        "Category": "Pastry",
        "Target Mood": "Focus",
        "Price": 4.25,
        "Calories": 180,
        "Key Wellness Ingredient": "Almonds + Cacao",
        "Description": "Small-batch energy bites made with almonds, oats, and cacao."
    },
    {
        "Item": "Calm Morning Oat Muffin",
        "Category": "Pastry",
        "Target Mood": "Calm",
        "Price": 4.75,
        "Calories": 240,
        "Key Wellness Ingredient": "Oats + Blueberries",
        "Description": "A house-baked oat muffin with blueberries and cinnamon."
    }
]

menu_df = pd.DataFrame(menu_data)


# ============================================================
# 4. MOCK CUSTOMER REVIEW DATA
# ============================================================

reviews_data = [
    {
        "Customer ID": "C001",
        "Date": "2026-11-15",
        "Rating": 5,
        "Review": "The Deep Focus Latte is becoming part of my morning routine. I love the taste and the Lion's Mane option."
    },
    {
        "Customer ID": "C002",
        "Date": "2026-11-16",
        "Rating": 4,
        "Review": "The weekly subscription is convenient and saves me money. I wish there were more drink combinations."
    },
    {
        "Customer ID": "C003",
        "Date": "2026-11-16",
        "Rating": 2,
        "Review": "I waited almost twenty minutes for my morning coffee. The drinks are good, but the morning wait times need improvement."
    },
    {
        "Customer ID": "C004",
        "Date": "2026-11-17",
        "Rating": 5,
        "Review": "The Golden Hour Matcha is delicious. It gives me a smoother energy experience than my usual coffee."
    },
    {
        "Customer ID": "C005",
        "Date": "2026-11-17",
        "Rating": 3,
        "Review": "I like the wellness concept, but the subscription price is a little high for a college student."
    },
    {
        "Customer ID": "C006",
        "Date": "2026-11-18",
        "Rating": 5,
        "Review": "The AI drink recommendations are surprisingly useful. I selected focus and received a recommendation I really enjoyed."
    },
    {
        "Customer ID": "C007",
        "Date": "2026-11-18",
        "Rating": 2,
        "Review": "They ran out of oat milk before noon. I had to change my usual order, which was disappointing."
    },
    {
        "Customer ID": "C008",
        "Date": "2026-11-19",
        "Rating": 4,
        "Review": "The ginger and turmeric tea is comforting. I appreciate having caffeine-free options."
    },
    {
        "Customer ID": "C009",
        "Date": "2026-11-20",
        "Rating": 5,
        "Review": "I subscribed to the daily wellness plan and love how easy it is to customize my drinks."
    },
    {
        "Customer ID": "C010",
        "Date": "2026-11-20",
        "Rating": 3,
        "Review": "The coffee tastes great, but I would like more affordable add-ons and clearer ingredient information."
    },
    {
        "Customer ID": "C011",
        "Date": "2026-11-21",
        "Rating": 5,
        "Review": "The Lavender Cloud Latte is fantastic. Fairlane has created something different from ordinary coffee shops."
    },
    {
        "Customer ID": "C012",
        "Date": "2026-11-22",
        "Rating": 4,
        "Review": "I enjoy the weekly subscription. It helps me plan my coffee spending and try new wellness drinks."
    },
    {
        "Customer ID": "C013",
        "Date": "2026-11-23",
        "Rating": 1,
        "Review": "My order was incorrect twice this week. The staff should improve order accuracy during busy periods."
    },
    {
        "Customer ID": "C014",
        "Date": "2026-11-24",
        "Rating": 5,
        "Review": "The Focus Fuel Energy Bites are excellent with my cold brew. I love the combination of drinks and snacks."
    },
    {
        "Customer ID": "C015",
        "Date": "2026-11-25",
        "Rating": 4,
        "Review": "The concept is creative and the AI suggestions make ordering fun. I would love a loyalty rewards program."
    }
]

reviews_df = pd.DataFrame(reviews_data)
reviews_df["Date"] = pd.to_datetime(reviews_df["Date"])
initialize_database()

seed_reviews(reviews_df)

reviews_df = load_reviews()


# ============================================================
# 5. HEADER
# ============================================================

st.markdown("""
<div class="hero">
    <p class="section-label">COFFEE • WELLNESS • PERSONALIZATION</p>
    <h1>☕ Fairlane Coffee House</h1>
    <p>
        More than coffee. A personalized daily ritual designed
        around how you want to feel.
    </p>
</div>
""", unsafe_allow_html=True)



# ============================================================
# PRESERVE WIDGET STATE BETWEEN PAGES
# ============================================================

persistent_keys = [

    "barista_mood",

    "barista_caffeine",

    "barista_flavor",

    "barista_milk",

    "barista_budget",

    "barista_frequency",

    "selected_subscription",

    "customer_navigation",

    "manager_navigation"

]

persistent_prefixes = (

    "fin_",

    "startup_",

    "forecast_",

    "inventory_",

    "scenario_",

    "subscription_benefit_"

)

for key in list(st.session_state.keys()):

    if (

        key in persistent_keys

        or key.startswith(persistent_prefixes)

    ):

        st.session_state[key] = st.session_state[key]



# ============================================================
# FAIRLANE APPLICATION NAVIGATION
# ============================================================

initialize_ordering()


with st.sidebar:

    render_sidebar_brand()

    st.divider()

    application_mode = st.radio(

        "WORKSPACE",

        [
            "Customer Experience",
            "Management Studio"
        ],

        key="application_mode"

    )

    st.divider()

    if application_mode == "Customer Experience":

        customer_icons = {

            "Home": "⌂",
            "AI Barista": "✦",
            "Shop Menu": "☕",
            "Memberships": "♧",
            "Shopping Cart": "🛒"

        }

        page = st.radio(

            "EXPLORE FAIRLANE",

            list(customer_icons.keys()),

            format_func=lambda name: (
                f"{customer_icons[name]}   {name}"
            ),

            key="customer_navigation"

        )

        st.divider()

        cart_count = sum(
            st.session_state.get(
                "cart", {}
            ).values()
        )

        st.caption(
            f"🛒 Shopping bag: {cart_count} items"
        )

    else:

        manager_icons = {

            "Executive Command Center": "▦",
            "Customer Intelligence": "◉",
            "Business Strategy": "↗",
            "Startup Investment": "$",
            "Demo Controls": "▤",
            "AI Governance": "◇"

        }

        page = st.radio(

            "MANAGEMENT STUDIO",

            list(manager_icons.keys()),

            format_func=lambda name: (
                f"{manager_icons[name]}   {name}"
            ),

            key="manager_navigation"

        )

    st.divider()

    st.caption("FAIRLANE | VERSION 1.0")

    st.caption("University Business Capstone")



# ============================================================
# CUSTOMER EXPERIENCE
# ============================================================

if application_mode == "Customer Experience":

    # --------------------------------------------------------
    # CUSTOMER HOME PAGE
    # --------------------------------------------------------

    if page == "Home":

        render_hero(
            eyebrow="The Fairlane Experience",
            title="Find your daily ritual.",
            description=(
                "Coffee with purpose. Wellness by design. "
                "Discover a more personalized approach "
                "to your everyday coffee experience."
            )
        )


        st.markdown("## Coffee designed around you")

        st.write(
            "Fairlane Coffee House combines specialty "
            "coffee, mood-based personalization and "
            "flexible wellness memberships to create "
            "a more intentional café experience."
        )

        st.markdown("### How do you want to feel today?")

        mood_options = [

            (
                "🧠 Focus",
                "Focus",
                "Discover drinks for your work or study ritual."
            ),

            (
                "🌙 Calm",
                "Calm",
                "Explore a more relaxed café experience."
            ),

            (
                "⚡ Energy",
                "Energy",
                "Find a refreshing addition to your day."
            ),

            (
                "🌿 Recovery",
                "Recovery",
                "Explore comforting and refreshing blends."
            )

        ]

        def open_barista(mood):

            st.session_state[
                "barista_mood"
            ] = mood

            st.session_state[
                "customer_navigation"
            ] = "AI Barista"

        columns = st.columns(4)

        for col, (title, mood, description) in zip(

            columns,

            mood_options

        ):

            with col:

                with st.container(border=True):

                    st.markdown(
                        f"### {title}"
                    )

                    st.write(description)

                    st.button(

                        f"Explore {mood}",

                        key=f"home_mood_{mood}",

                        on_click=open_barista,

                        args=(mood,),

                        use_container_width=True

                    )

        st.divider()

        st.markdown("## Your membership. Your ritual.")

        plans = [

            (

                "Daily Ritual",

                "$29.99",

                "4 drinks per month",

                "An introduction to personalized coffee."

            ),

            (

                "Balanced Living",

                "$59.99",

                "10 drinks per month",

                "Build a more consistent café routine."

            ),

            (

                "Whole Wellness",

                "$99.99",

                "20 drinks per month",

                "Designed for frequent café visitors."

            )

        ]

        def open_memberships():

            st.session_state[
                "customer_navigation"
            ] = "Memberships"

        columns = st.columns(3)

        for col, plan in zip(
            columns, plans
        ):

            name, price, allowance, description = plan

            with col:

                with st.container(border=True):

                    st.markdown(
                        f"### {name}"
                    )

                    st.markdown(
                        f"## {price}"
                    )

                    st.caption("Per month")

                    st.write(allowance)

                    st.write(description)

                    st.button(

                        "Explore Membership",

                        key=f"home_plan_{name}",

                        on_click=open_memberships,

                        use_container_width=True

                    )

        st.divider()

        st.markdown("## What makes Fairlane different?")

        c1, c2, c3 = st.columns(3)

        with c1:

            st.markdown("### Personalized")

            st.write(
                "AI-assisted recommendations based "
                "on your preferences, budget and "
                "desired café experience."
            )

        with c2:

            st.markdown("### Intentional")

            st.write(
                "A thoughtfully designed menu "
                "organized around customer moods "
                "and lifestyle preferences."
            )

        with c3:

            st.markdown("### Connected")

            st.write(
                "A subscription experience supported "
                "by customer feedback and intelligent "
                "business analytics."
            )

        with st.expander(
            "Explore the Fairlane Business Model"
        ):

            st.markdown("""

            **Value Proposition**

            Personalized specialty coffee and flexible
            memberships supported by AI.

            **Target Customers**

            Students, professionals, frequent coffee
            drinkers and wellness-oriented consumers.

            **Revenue Streams**

            Retail beverages, pastries and monthly
            subscription memberships.

            **Competitive Differentiation**

            Mood-based personalization, membership
            convenience and data-driven operations.

            **Key Resources**

            Café equipment, employees, ingredient
            suppliers, digital infrastructure and
            customer feedback.

            """)

    # --------------------------------------------------------
    # AI BARISTA
    # --------------------------------------------------------

    elif page == "AI Barista":

        st.markdown("## Your Personal AI Barista")

        render_ai_barista(menu_df)

    # --------------------------------------------------------
    # SHOP MENU
    # --------------------------------------------------------

    elif page == "Shop Menu":

        st.markdown("## The Fairlane Menu")

        render_ordering_menu(menu_df)

    # --------------------------------------------------------
    # MEMBERSHIPS
    # --------------------------------------------------------

    elif page == "Memberships":

        st.markdown("## Fairlane Memberships")

        preferences = st.session_state.get(

            "customer_preferences",

            {

                "Desired Mood": "Focus",

                "Caffeine Preference":
                    "No preference",

                "Flavor Preference":
                    "No preference",

                "Milk Preference":
                    "No preference",

                "Maximum Order Budget": 10,

                "Visit Frequency":
                    "2-3 times a week"

            }

        )

        render_subscriptions(

            menu_df,

            preferences

        )

    # --------------------------------------------------------
    # SHOPPING CART AND CUSTOMER FEEDBACK
    # --------------------------------------------------------

    elif page == "Shopping Cart":

        st.markdown("## Your Shopping Cart")

        render_cart(menu_df)

        st.divider()

        render_order_history()

        st.divider()

        st.markdown(
            "## Share Your Fairlane Experience"
        )

        st.caption(
            "Demo feedback is saved locally and "
            "may be sent to OpenAI during management "
            "analysis. Do not include personal or "
            "sensitive information."
        )

        with st.form(

            "customer_review_form",

            clear_on_submit=True

        ):

            rating = st.slider(

                "Rate your experience",

                1, 5, 5

            )

            review_text = st.text_area(

                "Tell us about your experience",

                max_chars=1500

            )

            submitted = st.form_submit_button(

                "Submit Review",

                use_container_width=True

            )

        if submitted:

            if not review_text.strip():

                st.warning(
                    "Please enter a review."
                )

            else:

                try:

                    save_review(

                        rating,

                        review_text

                    )

                    st.session_state[
                        "review_submitted"
                    ] = True

                    st.rerun()

                except Exception:

                    st.error(
                        "Your review could not be saved."
                    )

        if st.session_state.pop(

            "review_submitted",

            False

        ):

            st.success(
                "Thank you! Your feedback has been saved."
            )

    st.divider()

    st.caption(
        "Fairlane recommendations are for general "
        "product personalization, not medical advice. "
        "All purchases are simulated."
    )


# ============================================================
# MANAGEMENT STUDIO
# ============================================================

elif application_mode == "Management Studio":
    
    render_hero(
        eyebrow="Fairlane Management Studio",
        title="Intelligence behind every cup.",
        description=(
            "Customer insights. Operational performance. "
            "Strategic growth."
        )
    )

    st.caption(
        "Local demonstration mode. "
        "Management navigation is not authentication."
    )

    if page == "Executive Command Center":

        render_executive_dashboard()

    elif page == "Customer Intelligence":

        render_manager_dashboard(

            load_reviews(),

            menu_df

        )

    elif page == "Business Strategy":

        render_strategy_dashboard(menu_df)

    elif page == "Startup Investment":

        render_startup_analysis()

    elif page == "Demo Controls":

        render_demo_controls(menu_df)

    elif page == "AI Governance":

        render_ai_governance()



# ============================================================
# 7. FOOTER
# ============================================================

st.divider()

st.markdown(
    """
    <div style="text-align:center; padding:15px;">
        <h3>☕ Fairlane Coffee House</h3>
        <p style="color:#777;">
            Personalized Coffee. Intentional Living. Smarter Wellness.
        </p>
        <p style="color:#999; font-size:12px;">
            University Business Capstone Project | Prototype Application
        </p>
    </div>
    """,
    unsafe_allow_html=True
)
