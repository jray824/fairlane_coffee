
import streamlit as st
import json
from openai import OpenAI

# ============================================================
# 1. OPENAI CONFIGURATION
# ============================================================

MODEL = "gpt-4.1-mini"


def get_openai_client():
    return OpenAI(
        api_key=st.secrets["OPENAI_API_KEY"],
        timeout=30.0,
        max_retries=1
    )


# ============================================================
# 2. AI BARISTA INSTRUCTIONS
# ============================================================

def build_system_prompt(menu_df, preferences):

    menu_json = menu_df.to_json(orient="records")
    preferences_json = json.dumps(preferences)

    return f"""
    You are the friendly AI Barista at Fairlane Coffee House,
    a personalized mood and wellness subscription cafe.

    YOUR RESPONSIBILITIES:

    1. Recommend drinks and pastries from the Fairlane menu.
    2. Personalize recommendations using customer preferences.
    3. Explain why a product matches the customer's desired mood.
    4. Recommend suitable subscription plans.
    5. Create personalized weekly coffee schedules.
    6. Suggest complementary drinks and pastries when appropriate.

    IMPORTANT RULES:

    - Only recommend products listed in the provided menu.
    - Never invent products, prices, calories, or ingredients.
    - Respect the customer's budget and caffeine preferences.
    - Keep responses friendly, concise, and conversational.
    - Do not diagnose medical conditions.
    - Do not claim that wellness ingredients treat diseases,
      anxiety, digestive disorders, or cognitive problems.
    - Describe mood categories as intended experiences,
      not guaranteed health outcomes.
    - Never guarantee that an item is allergen-free.
    - Do not assume milk substitutions are available.
    - If caffeine content or ingredients are uncertain,
      advise the customer to confirm with cafe staff.
    - Wellness ingredients are optional where available.
    - Do not recommend supplements to address medical symptoms.
    - Never claim that an order has been placed or paid for.
    - Stay focused on Fairlane Coffee House.

    SUBSCRIPTION OPTIONS:

    Daily Ritual:
    $29.99 per month.
    4 drinks per month.
    Basic mood-based recommendations.
    Member-only drink offers.

    Balanced Living:
    $59.99 per month.
    10 drinks per month.
    Personalized AI recommendations.
    One complimentary wellness add-on monthly.
    Priority ordering.

    Whole Wellness:
    $99.99 per month.
    20 drinks per month.
    Advanced AI personalization.
    Weekly wellness drink plan.
    Two complimentary wellness add-ons monthly.
    Exclusive seasonal drinks.

    FAIRLANE MENU:

    {menu_json}

    CUSTOMER PREFERENCES:

    {preferences_json}
    """


# ============================================================
# 3. SEND REQUEST TO OPENAI
# ============================================================

def get_ai_response(menu_df, preferences, messages):

    client = get_openai_client()

    response = client.responses.create(
        model=MODEL,
        instructions=build_system_prompt(
            menu_df,
            preferences
        ),
        input=messages,
        max_output_tokens=700,
        store=False
    )

    return response.output_text or "No response was generated."


# ============================================================
# 4. CUSTOMER PREFERENCE QUESTIONNAIRE
# ============================================================

def render_preferences():

    st.markdown("### 🌿 Personalize Your Experience")

    st.write(
        "Tell us a little about your preferences so our "
        "AI Barista can recommend your ideal Fairlane order."
    )

    col1, col2 = st.columns(2)

    with col1:

        mood = st.selectbox(
            "How do you want to feel today?",
            ["Focus", "Calm", "Energy", "Recovery"],
            key="barista_mood"
        )

        caffeine = st.selectbox(
            "Caffeine preference",
            [
                "No preference",
                "Regular caffeine",
                "Low caffeine",
                "Caffeine-free"
            ],
            key="barista_caffeine"
        )

        flavor = st.selectbox(
            "Preferred flavor",
            [
                "No preference",
                "Sweet and creamy",
                "Rich and bold",
                "Earthy and herbal",
                "Light and refreshing"
            ],
            key="barista_flavor"
        )

    with col2:

        milk = st.selectbox(
            "Milk preference",
            [
                "No preference",
                "Whole milk",
                "Oat milk",
                "Almond milk",
                "No milk"
            ],
            key="barista_milk"
        )

        budget = st.slider(
            "Maximum budget per order ($)",
            min_value=5,
            max_value=25,
            value=10,
            step=1,
            key="barista_budget"
        )

        frequency = st.selectbox(
            "How often do you visit coffee shops?",
            [
                "Occasionally",
                "Once a week",
                "2-3 times a week",
                "4-5 times a week",
                "Every day"
            ],
            key="barista_frequency"
        )

    preferences = {
        "Desired Mood": mood,
        "Caffeine Preference": caffeine,
        "Flavor Preference": flavor,
        "Milk Preference": milk,
        "Maximum Order Budget": budget,
        "Visit Frequency": frequency
    }

    st.session_state["customer_preferences"] = preferences

    return preferences


# ============================================================
# 5. AI BARISTA CHATBOT
# ============================================================

def render_ai_barista(menu_df):

    st.markdown("## 🤖 Meet Your AI Barista")

    st.caption(
        "Powered by OpenAI | Personalized menu recommendations"
    )

    st.caption(
        "Your preferences and chat messages are sent to OpenAI "
        "when you request a recommendation. "
        "Please do not enter sensitive personal information."
    )

    preferences = render_preferences()

    st.divider()

    if "barista_messages" not in st.session_state:
        st.session_state["barista_messages"] = []

    messages = st.session_state["barista_messages"]

    st.markdown("### ☕ Chat with Fairlane")

    col1, col2 = st.columns(2)

    with col1:
        recommend_clicked = st.button(
            "✨ Recommend My Perfect Drink",
            use_container_width=True,
            key="recommend_drink"
        )

    with col2:
        clear_clicked = st.button(
            "Clear Conversation",
            use_container_width=True,
            key="clear_barista_chat"
        )

    if clear_clicked:
        st.session_state["barista_messages"] = []
        st.rerun()

    with st.chat_message("assistant"):
        st.markdown(
            "Welcome to Fairlane! ☕ I'm your personal AI Barista. "
            "Tell me what you're in the mood for, and I'll help "
            "you find something from our menu."
        )

    for message in messages:
        with st.chat_message(message["role"]):
            st.markdown(message["content"])

    user_input = st.chat_input(
        "Ask about drinks, wellness ingredients, or subscriptions...",
        key="barista_chat_input"
    )

    if recommend_clicked:
        user_input = (
            "Based on my current preferences, recommend my "
            "ideal drink from the Fairlane menu. Explain why "
            "it matches my preferences, include its price, "
            "and suggest a pastry only if it fits my budget."
        )

    if user_input:

        messages.append({
            "role": "user",
            "content": user_input
        })

        with st.chat_message("user"):
            st.markdown(user_input)

        with st.chat_message("assistant"):

            with st.spinner(
                "Your AI Barista is preparing a recommendation..."
            ):

                try:

                    ai_reply = get_ai_response(
                        menu_df,
                        preferences,
                        messages[-12:]
                    )

                    st.markdown(ai_reply)

                    messages.append({
                        "role": "assistant",
                        "content": ai_reply
                    })

                except Exception as error:

                    messages.pop()

                    st.error(
                        "The AI Barista could not connect. "
                        "Check your API key, billing, "
                        "model access, and internet connection."
                    )

                    st.caption(
                        f"Error type: {type(error).__name__}"
                    )

    return preferences


# ============================================================
# 6. PERSONALIZED WEEKLY SUBSCRIPTION PLAN
# ============================================================

def render_weekly_plan(menu_df, preferences, selected_plan):

    st.markdown("### 📅 Your Personalized Weekly Plan")

    if selected_plan == "No Subscription":

        st.info(
            "Select a subscription to generate your "
            "personalized weekly coffee schedule."
        )

        return

    plan_limits = {
        "Daily Ritual": 1,
        "Balanced Living": 2,
        "Whole Wellness": 5
    }

    weekly_limit = plan_limits[selected_plan]

    st.write(
        f"Generate a sample weekly schedule for your "
        f"**{selected_plan}** subscription."
    )

    st.caption(
        f"Suggested weekly allowance: {weekly_limit} drinks. "
        "Actual usage is subject to the monthly plan limit."
    )

    signature = json.dumps(
        {
            "plan": selected_plan,
            "preferences": preferences
        },
        sort_keys=True
    )

    if st.button(
        "Generate My Weekly Coffee Plan",
        key="generate_weekly_plan",
        use_container_width=True
    ):

        prompt = f"""
        Create a personalized seven-day coffee schedule.

        Subscription: {selected_plan}
        Maximum drinks this sample week: {weekly_limit}

        Requirements:
        - Use only beverages from the Fairlane menu.
        - Do not exceed the weekly drink allowance.
        - Include Monday through Sunday.
        - Mark days without a drink as rest days.
        - Include the drink name and a short explanation.
        - Respect the customer's preferences.
        - Do not make medical or guaranteed wellness claims.
        - Present the schedule as a Markdown table.
        - Do not imply that the schedule has been ordered.
        """

        with st.spinner("Creating your personalized schedule..."):

            try:

                weekly_plan = get_ai_response(
                    menu_df,
                    preferences,
                    [
                        {
                            "role": "user",
                            "content": prompt
                        }
                    ]
                )

                st.session_state["weekly_plan"] = weekly_plan
                st.session_state["weekly_plan_signature"] = signature

            except Exception as error:

                st.error(
                    "Unable to generate your weekly plan. "
                    "Please check your OpenAI configuration."
                )

                st.caption(
                    f"Error type: {type(error).__name__}"
                )

    if (
        st.session_state.get("weekly_plan_signature")
        == signature
    ):

        st.markdown(
            st.session_state.get("weekly_plan", "")
        )

        st.caption(
            "AI-generated sample schedule. "
            "Confirm ingredients and subscription allowances "
            "before ordering."
        )
