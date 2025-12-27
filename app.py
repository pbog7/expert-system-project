import streamlit as st
from rules.diesel import DieselRules
from rules.petrol import PetrolRules
from rules.drivetrain import DrivetrainRules
from input_parser import parse_input_to_facts

# --- 1. THE CONSOLIDATED EXPERT BRAIN ---
# We inherit from all rule modules to create a single Master Expert
class BMWF10MasterExpert(DieselRules, PetrolRules, DrivetrainRules):
    def reset(self, **kwargs):
        # 1. Clear the engine memory
        super().reset(**kwargs)
        # 2. Initialize the empty string so rules can append to it
        self.response = ""

# --- 2. PAGE CONFIGURATION ---
st.set_page_config(
    page_title="BMW F10 Master Tech",
    page_icon="🏎️",
    layout="wide"
)

# Custom CSS for a professional look
st.markdown("""
    <style>
    .main { background-color: #f5f7f9; }
    .stChatMessage { border-radius: 10px; }
    </style>
    """, unsafe_allow_html=True)

st.title("BMW 5-Series (F10) Expert Diagnostic System")
st.markdown("---")

# --- 3. SIDEBAR: VEHICLE CONTEXT ---
# These act as fallbacks if the user doesn't specify them in the chat.
st.sidebar.header("🛠️ Vehicle Context")
st.sidebar.info("The system prioritizes your chat text. Use these as defaults.")

selected_model = st.sidebar.selectbox(
    "Select Model", 
    ["518d", "520d", "525d", "530d", "535d", "M550d", 
     "520i", "523i", "528i", "530i", "535i", "550i", "M5"]
)

# Year selection helps distinguish between N47 and B47
selected_year = st.sidebar.slider("Model Year", 2010, 2017, 2012)
selected_mileage = st.sidebar.number_input("Mileage (km)", value=120000, step=5000)
selected_drive = st.sidebar.radio("Drivetrain", ["RWD", "xDrive"])
selected_trans = st.sidebar.radio("Transmission", ["Automatic", "Manual"])

# Map models to default Engine Codes (to be refined by utils.py logic)
model_to_engine = {
    "518d": "N47", "520d": "N47", "525d": "N47", 
    "530d": "N57", "535d": "N57", "M550d": "N57",
    "520i": "N20", "523i": "N52", "528i": "N20", 
    "530i": "N53", "535i": "N55", "550i": "N63", "M5": "S63"
}

# --- 4. CHAT INTERFACE ---
if "messages" not in st.session_state:
    st.session_state.messages = [
        {"role": "assistant", "content": "Hello! I am your F10 Master Technician. Describe your symptom, or ask me to compare engines."}
    ]

# Display chat history
for msg in st.session_state.messages:
    with st.chat_message(msg["role"]):
        st.markdown(msg["content"])

# User Input
if prompt := st.chat_input("Ex: 'I have a 2015 520d with a rattle' or 'Compare N47 vs B47'"):
    # Display user message
    st.session_state.messages.append({"role": "user", "content": prompt})
    with st.chat_message("user"):
        st.markdown(prompt)

    # --- 5. INFERENCE ENGINE EXECUTION ---
    expert = BMWF10MasterExpert()
    expert.reset()
    
    # Prepare sidebar data to pass to the parser
    sidebar_data = {
        'model': selected_model,
        'engine_code': model_to_engine[selected_model],
        'year': selected_year,
        'mileage': selected_mileage,
        'drivetrain': selected_drive,
        'transmission': selected_trans
    }
    
    # Step 1: Use utils to 'Read' the user prompt and declare facts
    try:
        parse_input_to_facts(expert, prompt, sidebar_data)
    except ValueError as e:
        # If the error happens (ambiguous model), show the message and stop
        st.error(str(e))
        st.stop()

    # Step 2: Run the reasoning engine
    expert.run()
    
    # Step 3: Extract the expert's response
    # If multiple rules fire, you could append responses; here we take the result
    response = getattr(expert, 'response', "Expert: I've analyzed your input, but I need more specific symptoms (e.g., location of a noise, color of smoke) to give you a definitive F10 diagnosis.")

    # Display assistant response
    with st.chat_message("assistant"):
        st.markdown(response)
    st.session_state.messages.append({"role": "assistant", "content": response})

# --- 6. FOOTER INFO ---
st.sidebar.markdown("---")
st.sidebar.caption("F10 Master Tech - 2025 Knowledge Base")