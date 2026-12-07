import streamlit as st
import random
from datetime import datetime


class DRChatbot:
    """Diabetic Retinopathy Chatbot"""

    def __init__(self):
        self.responses = {
            'greeting': [
                "Hello! I'm your DR AI Assistant. How can I help you today?",
                "Welcome! I'm here to answer your questions about diabetic retinopathy.",
                "Hi there! Ask me anything about diabetic retinopathy, treatment options, or prevention."
            ],
            'symptoms': [
                "Common symptoms of diabetic retinopathy include:\n- Blurred or fluctuating vision\n- Floaters or dark spots\n- Difficulty seeing at night\n- Impaired color vision\n- Vision loss in advanced stages\n\nEarly stages may have no symptoms, which is why regular screening is crucial!",
                "Diabetic retinopathy symptoms vary by stage. Early stages often have no symptoms. As it progresses, you might notice blurred vision, floaters, or dark spots in your vision."
            ],
            'prevention': [
                "To prevent diabetic retinopathy:\n1. Maintain good blood sugar control (HbA1c < 7%)\n2. Keep blood pressure under 130/80 mmHg\n3. Control cholesterol levels\n4. Get annual comprehensive eye exams\n5. Don't smoke\n6. Exercise regularly\n7. Maintain a healthy diet",
                "Prevention is key! Focus on controlling your diabetes, managing blood pressure, and getting regular eye screenings. Early detection can prevent vision loss."
            ],
            'treatment': [
                "Treatment options depend on the stage:\n- Early stage: Strict glucose and blood pressure control\n- Moderate stage: Laser treatment (focal/grid photocoagulation)\n- Advanced stage: Panretinal photocoagulation, Anti-VEGF injections\n- Proliferative stage: Vitrectomy surgery if needed\n\nAlways consult with an ophthalmologist for personalized treatment plans."
            ],
            'screening': [
                "Screening recommendations:\n- Type 1 diabetes: Annual screening starting 5 years after diagnosis\n- Type 2 diabetes: Annual screening from time of diagnosis\n- Pregnant women: First trimester and close monitoring\n- If DR detected: Every 3-12 months depending on severity\n\nOur AI screening tool can provide rapid assessment of retinal images!"
            ],
            'risk_factors': [
                "Major risk factors for diabetic retinopathy:\n- Duration of diabetes (longer duration = higher risk)\n- Poor blood glucose control\n- High blood pressure\n- High cholesterol\n- Pregnancy\n- Smoking\n- Ethnicity (higher risk in Hispanic and African American populations)"
            ],
            'ai_accuracy': [
                "Our AI model achieves 94% accuracy in detecting and classifying diabetic retinopathy. It's been trained on thousands of retinal images and validated against expert ophthalmologist diagnoses. The system can detect early signs that might be missed in manual screening."
            ]
        }

        self.default_responses = [
            "That's an excellent question. Based on current medical guidelines...",
            "I understand your concern. Let me provide some information about that.",
            "This is an important topic in diabetic retinopathy management.",
            "I'd recommend consulting with an ophthalmologist for personalized advice, but generally..."
        ]

    def get_response(self, user_input):
        """Get chatbot response based on user input"""
        user_input = user_input.lower()

        # Check for keywords
        if any(word in user_input for word in ['hello', 'hi', 'hey', 'greetings']):
            return random.choice(self.responses['greeting'])
        elif any(word in user_input for word in ['symptom', 'sign', 'vision', 'see', 'blurr']):
            return random.choice(self.responses['symptoms'])
        elif any(word in user_input for word in ['prevent', 'avoid', 'stop', 'reduce risk']):
            return random.choice(self.responses['prevention'])
        elif any(word in user_input for word in ['treatment', 'therapy', 'laser', 'injection', 'medication']):
            return random.choice(self.responses['treatment'])
        elif any(word in user_input for word in ['screen', 'check', 'exam', 'test', 'detect']):
            return random.choice(self.responses['screening'])
        elif any(word in user_input for word in ['risk', 'factor', 'cause', 'why']):
            return random.choice(self.responses['risk_factors'])
        elif any(word in user_input for word in ['accuracy', 'reliable', 'trust', 'confidence', 'ai']):
            return random.choice(self.responses['ai_accuracy'])
        else:
            return f"{random.choice(self.default_responses)}\n\nCould you please provide more details about your question? I'm here to help with specific questions about diabetic retinopathy, its symptoms, treatment, prevention, and screening."

    def get_quick_replies(self):
        """Get quick reply suggestions"""
        return [
            "What are the symptoms?",
            "How can I prevent DR?",
            "Treatment options?",
            "How often to screen?",
            "Risk factors",
            "AI accuracy?"
        ]


def initialize_chat_session():
    """Initialize chat session state"""
    if 'chat_messages' not in st.session_state:
        st.session_state.chat_messages = []

    if 'chatbot' not in st.session_state:
        st.session_state.chatbot = DRChatbot()

    # Add welcome message if chat is empty
    if not st.session_state.chat_messages:
        welcome_msg = "👋 Hello! I'm your AI assistant specialized in Diabetic Retinopathy. Ask me anything about DR symptoms, treatment, prevention, or screening guidelines!"
        st.session_state.chat_messages.append({"role": "assistant", "content": welcome_msg})


def display_chat_interface():
    """Display the chat interface"""

    # Chat container
    chat_container = st.container()

    with chat_container:
        # Display chat history
        for message in st.session_state.chat_messages:
            if message["role"] == "user":
                st.markdown(f"""
                <div style='display: flex; justify-content: flex-end; margin: 10px 0;'>
                    <div style='background-color: #0078d4; color: white; padding: 10px 15px; border-radius: 15px; max-width: 70%;'>
                        {message["content"]}
                    </div>
                </div>
                """, unsafe_allow_html=True)
            else:
                st.markdown(f"""
                <div style='display: flex; justify-content: flex-start; margin: 10px 0;'>
                    <div style='background-color: #e8e8e8; color: black; padding: 10px 15px; border-radius: 15px; max-width: 70%;'>
                        🤖 {message["content"]}
                    </div>
                </div>
                """, unsafe_allow_html=True)

    # Quick reply buttons
    st.markdown("### Quick Questions")
    quick_replies = st.session_state.chatbot.get_quick_replies()
    cols = st.columns(len(quick_replies))
    for idx, reply in enumerate(quick_replies):
        with cols[idx]:
            if st.button(reply, key=f"qr_{idx}"):
                # Add user message
                st.session_state.chat_messages.append({"role": "user", "content": reply})
                # Get and add bot response
                response = st.session_state.chatbot.get_response(reply)
                st.session_state.chat_messages.append({"role": "assistant", "content": response})
                st.rerun()

    # Chat input
    st.markdown("---")
    user_input = st.text_input("Type your question here...", key="chat_input",
                               placeholder="Ask me about diabetic retinopathy...")

    col1, col2, col3 = st.columns([1, 1, 4])
    with col1:
        if st.button("📤 Send", type="primary"):
            if user_input and user_input.strip():
                # Add user message
                st.session_state.chat_messages.append({"role": "user", "content": user_input})
                # Get bot response
                response = st.session_state.chatbot.get_response(user_input)
                st.session_state.chat_messages.append({"role": "assistant", "content": response})
                st.rerun()

    with col2:
        if st.button("🗑️ Clear Chat"):
            st.session_state.chat_messages = []
            initialize_chat_session()
            st.rerun()

    # Chat statistics
    st.markdown("---")
    st.markdown("### 📊 Chat Statistics")
    col1, col2 = st.columns(2)
    with col1:
        st.metric("Total Messages", len(st.session_state.chat_messages))
    with col2:
        user_msgs = sum(1 for m in st.session_state.chat_messages if m["role"] == "user")
        st.metric("Questions Asked", user_msgs)