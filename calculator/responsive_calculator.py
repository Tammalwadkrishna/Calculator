import streamlit as st
import math
from typing import Union, Tuple


def initialize_session_state() -> None:
    """Initialize session state variables for the calculator."""
    if 'theme' not in st.session_state:
        st.session_state.theme = 'light'
    if 'calculation_history' not in st.session_state:
        st.session_state.calculation_history = []


def set_page_config() -> None:
    """Configure the page settings."""
    st.set_page_config(
        page_title="Responsive Calculator",
        page_icon="🧮",
        layout="wide",
        initial_sidebar_state="expanded"
    )


def apply_theme() -> None:
    """Apply the selected theme (light/dark mode)."""
    if st.session_state.theme == 'dark':
        st.markdown("""
        <style>
        .stApp {
            background-color: #1e1e1e;
            color: #ffffff;
        }
        .stTextInput > div > div > input {
            background-color: #2d2d2d;
            color: #ffffff;
            border-color: #404040;
        }
        .stSelectbox > div > div > select {
            background-color: #2d2d2d;
            color: #ffffff;
        }
        .stButton > button {
            background-color: #4CAF50;
            color: white;
            border: none;
            padding: 10px 20px;
            border-radius: 5px;
        }
        .stButton > button:hover {
            background-color: #45a049;
        }
        .result-box {
            background-color: #2d2d2d;
            padding: 20px;
            border-radius: 10px;
            border: 2px solid #404040;
            margin: 10px 0;
        }
        .history-item {
            background-color: #2d2d2d;
            padding: 10px;
            border-radius: 5px;
            margin: 5px 0;
            border-left: 3px solid #4CAF50;
        }
        </style>
        """, unsafe_allow_html=True)
    else:
        st.markdown("""
        <style>
        .stApp {
            background-color: #f0f2f6;
        }
        .stTextInput > div > div > input {
            background-color: #ffffff;
            border-color: #e0e0e0;
        }
        .stSelectbox > div > div > select {
            background-color: #ffffff;
        }
        .stButton > button {
            background-color: #4CAF50;
            color: white;
            border: none;
            padding: 10px 20px;
            border-radius: 5px;
        }
        .stButton > button:hover {
            background-color: #45a049;
        }
        .result-box {
            background-color: #ffffff;
            padding: 20px;
            border-radius: 10px;
            border: 2px solid #e0e0e0;
            margin: 10px 0;
            box-shadow: 0 2px 4px rgba(0,0,0,0.1);
        }
        .history-item {
            background-color: #ffffff;
            padding: 10px;
            border-radius: 5px;
            margin: 5px 0;
            border-left: 3px solid #4CAF50;
            box-shadow: 0 1px 3px rgba(0,0,0,0.1);
        }
        </style>
        """, unsafe_allow_html=True)


def validate_input(value: str) -> Tuple[bool, Union[float, str]]:
    """
    Validate if the input is a valid number.
    
    Args:
        value (str): The input string to validate
        
    Returns:
        Tuple[bool, Union[float, str]]: (is_valid, parsed_value_or_error_message)
    """
    if not value.strip():
        return False, "Input cannot be empty"
    
    try:
        parsed_value = float(value)
        return True, parsed_value
    except ValueError:
        return False, "Please enter a valid number"


def perform_calculation(num1: float, num2: float, operation: str) -> Tuple[bool, Union[float, str]]:
    """
    Perform the specified arithmetic operation.
    
    Args:
        num1 (float): First number
        num2 (float): Second number
        operation (str): The operation to perform
        
    Returns:
        Tuple[bool, Union[float, str]]: (success, result_or_error_message)
    """
    try:
        if operation == "Addition (+)":
            result = num1 + num2
        elif operation == "Subtraction (-)":
            result = num1 - num2
        elif operation == "Multiplication (×)":
            result = num1 * num2
        elif operation == "Division (÷)":
            if num2 == 0:
                return False, "Error: Division by zero is not allowed"
            result = num1 / num2
        else:
            return False, "Error: Invalid operation selected"
        
        return True, result
    except Exception as e:
        return False, f"Error: {str(e)}"


def format_result(result: float) -> str:
    """
    Format the result for display.
    
    Args:
        result (float): The calculation result
        
    Returns:
        str: Formatted result string
    """
    if result == int(result):
        return str(int(result))
    else:
        return f"{result:.6f}".rstrip('0').rstrip('.')


def add_to_history(num1: float, num2: float, operation: str, result: float) -> None:
    """
    Add calculation to history.
    
    Args:
        num1 (float): First number
        num2 (float): Second number
        operation (str): Operation performed
        result (float): Calculation result
    """
    operation_symbol = {
        "Addition (+)": "+",
        "Subtraction (-)": "-",
        "Multiplication (×)": "×",
        "Division (÷)": "÷"
    }.get(operation, "?")
    
    history_entry = f"{num1} {operation_symbol} {num2} = {format_result(result)}"
    st.session_state.calculation_history.append(history_entry)
    
    # Keep only last 10 entries
    if len(st.session_state.calculation_history) > 10:
        st.session_state.calculation_history.pop(0)


def render_sidebar() -> None:
    """Render the sidebar with app information and theme toggle."""
    with st.sidebar:
        st.title("🧮 Calculator App")
        st.markdown("---")
        
        st.subheader("About")
        st.write("""
        A responsive calculator built with Python and Streamlit.
        
        **Features:**
        - Basic arithmetic operations
        - Input validation
        - Theme toggle
        - Calculation history
        - Clean, minimal UI
        """)
        
        st.markdown("---")
        
        st.subheader("Theme Settings")
        theme = st.radio(
            "Choose Theme:",
            ["light", "dark"],
            index=0 if st.session_state.theme == 'light' else 1,
            key="theme_radio"
        )
        
        if theme != st.session_state.theme:
            st.session_state.theme = theme
            st.rerun()
        
        st.markdown("---")
        
        st.subheader("Instructions")
        st.write("""
        1. Enter two numbers in the input fields
        2. Select an operation from the dropdown
        3. Click 'Calculate' to see the result
        4. View your calculation history below
        """)
        
        st.markdown("---")
        
        if st.button("Clear History", type="secondary"):
            st.session_state.calculation_history = []
            st.rerun()


def render_main_calculator() -> None:
    """Render the main calculator interface."""
    st.title("🧮 Responsive Calculator")
    st.markdown("---")
    
    # Create three columns for the calculator layout
    col1, col2, col3 = st.columns([1, 1, 1])
    
    with col1:
        st.subheader("First Number")
        num1_input = st.text_input(
            "Enter first number:",
            key="num1",
            placeholder="e.g., 10.5",
            help="Enter any valid number (integer or decimal)"
        )
    
    with col2:
        st.subheader("Operation")
        operation = st.selectbox(
            "Select operation:",
            ["Addition (+)", "Subtraction (-)", "Multiplication (×)", "Division (÷)"],
            key="operation",
            help="Choose the arithmetic operation to perform"
        )
    
    with col3:
        st.subheader("Second Number")
        num2_input = st.text_input(
            "Enter second number:",
            key="num2",
            placeholder="e.g., 5.2",
            help="Enter any valid number (integer or decimal)"
        )
    
    # Calculate button in a centered container
    st.markdown("<br>", unsafe_allow_html=True)
    col1, col2, col3 = st.columns([1, 2, 1])
    
    with col2:
        calculate_button = st.button(
            "🚀 Calculate",
            type="primary",
            use_container_width=True,
            help="Click to perform the calculation"
        )
    
    # Handle calculation
    if calculate_button:
        # Validate inputs
        num1_valid, num1_value = validate_input(num1_input)
        num2_valid, num2_value = validate_input(num2_input)
        
        if not num1_valid:
            st.error(f"First number: {num1_value}")
            return
        
        if not num2_valid:
            st.error(f"Second number: {num2_value}")
            return
        
        # Perform calculation
        success, result = perform_calculation(num1_value, num2_value, operation)
        
        if success:
            # Display result
            st.markdown("<br>", unsafe_allow_html=True)
            st.markdown(
                f"""
                <div class="result-box">
                    <h3>📊 Result</h3>
                    <h2>{format_result(result)}</h2>
                    <p><strong>Calculation:</strong> {num1_value} {operation} {num2_value}</p>
                </div>
                """,
                unsafe_allow_html=True
            )
            
            # Add to history
            add_to_history(num1_value, num2_value, operation, result)
            
            st.success("✅ Calculation completed successfully!")
        else:
            st.error(f"❌ {result}")


def render_calculation_history() -> None:
    """Render the calculation history section."""
    st.markdown("---")
    st.subheader("📜 Calculation History")
    
    if not st.session_state.calculation_history:
        st.info("No calculations yet. Perform a calculation to see history here.")
    else:
        for i, entry in enumerate(reversed(st.session_state.calculation_history), 1):
            st.markdown(
                f'<div class="history-item">📝 {entry}</div>',
                unsafe_allow_html=True
            )


def render_footer() -> None:
    """Render the footer with additional information."""
    st.markdown("---")
    col1, col2, col3 = st.columns([1, 2, 1])
    
    with col2:
        st.markdown(
            """
            <div style="text-align: center; padding: 20px; color: #666;">
                <p>Built with ❤️ using Python and Streamlit</p>
                <p>Features: Input validation, theme toggle, calculation history</p>
            </div>
            """,
            unsafe_allow_html=True
        )


def main() -> None:
    """Main function to run the calculator application."""
    # Initialize the app
    set_page_config()
    initialize_session_state()
    apply_theme()
    
    # Render the application
    render_sidebar()
    render_main_calculator()
    render_calculation_history()
    render_footer()


if __name__ == "__main__":
    main() 