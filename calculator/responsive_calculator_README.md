# 🧮 Responsive Calculator

A clean, modular, and responsive calculator application built with Python and Streamlit. Features a modern UI with theme toggle, input validation, and calculation history.

## ✨ Features

### 🔢 Core Functionality
- **Basic Arithmetic Operations**: Addition, subtraction, multiplication, division
- **Input Validation**: Robust validation for numeric inputs
- **Error Handling**: Graceful handling of invalid inputs and division by zero
- **Result Formatting**: Clean display of calculation results

### 🎨 User Interface
- **Responsive Design**: Works perfectly on desktop and mobile devices
- **Theme Toggle**: Switch between light and dark modes
- **Clean Layout**: Three-column layout for inputs and operations
- **Visual Feedback**: Success/error messages and styled result display

### 📊 Additional Features
- **Calculation History**: Track last 10 calculations
- **Session State**: Maintains app state across interactions
- **Modular Code**: Well-organized, commented functions
- **Type Hints**: Full type annotations for better code quality

## 🚀 Installation

1. **Clone or download the files**:
   ```
   responsive_calculator.py
   responsive_calculator_requirements.txt
   ```

2. **Install dependencies**:
   ```bash
   pip install -r responsive_calculator_requirements.txt
   ```

3. **Run the application**:
   ```bash
   streamlit run responsive_calculator.py
   ```

4. **Open your browser** and navigate to the URL shown in the terminal (usually `http://localhost:8501`)

## 🎯 How to Use

### Basic Calculation
1. **Enter First Number**: Type a number in the first input field
2. **Select Operation**: Choose from the dropdown menu (+, -, ×, ÷)
3. **Enter Second Number**: Type a number in the second input field
4. **Calculate**: Click the "🚀 Calculate" button
5. **View Result**: See the formatted result displayed below

### Theme Switching
- **Access Sidebar**: Click the sidebar arrow or use the sidebar
- **Choose Theme**: Select "light" or "dark" mode
- **Apply Changes**: Theme changes are applied immediately

### History Management
- **View History**: Scroll down to see calculation history
- **Clear History**: Click "Clear History" in the sidebar
- **Automatic Storage**: Last 10 calculations are automatically saved

## 🏗️ Code Architecture

### Modular Design
The application is built with a modular architecture:

```
responsive_calculator.py
├── initialize_session_state()     # Session state management
├── set_page_config()              # Page configuration
├── apply_theme()                  # Theme application
├── validate_input()               # Input validation
├── perform_calculation()          # Arithmetic operations
├── format_result()                # Result formatting
├── add_to_history()               # History management
├── render_sidebar()               # Sidebar UI
├── render_main_calculator()       # Main calculator UI
├── render_calculation_history()   # History display
├── render_footer()                # Footer UI
└── main()                         # Application entry point
```

### Key Functions

#### `validate_input(value: str) -> Tuple[bool, Union[float, str]]`
- Validates if input is a valid number
- Returns tuple of (is_valid, parsed_value_or_error_message)
- Handles empty inputs and non-numeric values

#### `perform_calculation(num1: float, num2: float, operation: str) -> Tuple[bool, Union[float, str]]`
- Performs arithmetic operations
- Handles division by zero
- Returns tuple of (success, result_or_error_message)

#### `apply_theme()`
- Applies light or dark theme using custom CSS
- Updates colors for all UI components
- Maintains consistent styling across themes

## 🎨 UI Components

### Layout Structure
- **Sidebar**: App information, theme toggle, instructions, clear history
- **Main Area**: Three-column calculator interface
- **History Section**: Scrollable calculation history
- **Footer**: App credits and information

### Color Schemes

#### Light Theme
- **Background**: Light gray (#f0f2f6)
- **Input Fields**: White with light borders
- **Buttons**: Green (#4CAF50) with hover effects
- **Result Box**: White with subtle shadows
- **History Items**: White with green accent border

#### Dark Theme
- **Background**: Dark gray (#1e1e1e)
- **Input Fields**: Dark gray (#2d2d2d) with dark borders
- **Buttons**: Green (#4CAF50) with hover effects
- **Result Box**: Dark gray with borders
- **History Items**: Dark gray with green accent border

## 🔧 Technical Details

### Dependencies
- **Streamlit**: Web framework for the UI
- **Typing**: Type hints for better code quality
- **Custom CSS**: Theme-specific styling

### Session State Management
- `theme`: Current theme selection (light/dark)
- `calculation_history`: List of recent calculations
- Automatic state persistence across interactions

### Error Handling
- **Input Validation**: Checks for valid numeric inputs
- **Division by Zero**: Prevents mathematical errors
- **Empty Inputs**: Handles missing or empty values
- **User Feedback**: Clear error messages with context

## 🎮 User Experience Features

### Input Validation
- **Real-time Validation**: Immediate feedback on invalid inputs
- **Helpful Messages**: Clear error descriptions
- **Placeholder Text**: Example inputs for guidance
- **Tooltips**: Hover help for all interactive elements

### Responsive Design
- **Column Layout**: Adapts to different screen sizes
- **Mobile Friendly**: Touch-friendly button sizes
- **Readable Text**: Appropriate font sizes for all devices
- **Consistent Spacing**: Proper margins and padding

### Visual Feedback
- **Success Messages**: Green checkmarks for successful calculations
- **Error Messages**: Red error indicators with descriptions
- **Loading States**: Immediate response to user actions
- **Styled Results**: Highlighted result display with calculation details

## 🐛 Troubleshooting

### Common Issues
1. **"Module not found" errors**: Install requirements with `pip install -r responsive_calculator_requirements.txt`
2. **Theme not changing**: Click the sidebar arrow to access theme settings
3. **Input validation errors**: Ensure you're entering valid numbers (integers or decimals)
4. **Division by zero**: The app prevents this automatically with clear error messages

### Performance
- **Efficient State Management**: Uses Streamlit session state for optimal performance
- **Limited History**: Keeps only last 10 calculations to prevent memory issues
- **Fast Calculations**: Real-time arithmetic operations
- **Responsive UI**: Immediate feedback for all user interactions

## 🎯 Use Cases

### For Students
- **Mathematics Practice**: Basic arithmetic operations
- **Homework Helper**: Quick calculations with history tracking
- **Learning Tool**: Clear display of calculations and results

### For Professionals
- **Quick Calculations**: Fast arithmetic operations
- **Record Keeping**: Automatic calculation history
- **Professional Appearance**: Clean, modern interface

### For Developers
- **Streamlit Learning**: Example of modular Streamlit application
- **UI Design**: Reference for responsive calculator design
- **Code Quality**: Example of well-commented, typed Python code

## 🔮 Future Enhancements

Potential improvements for future versions:
- **Scientific Functions**: Trigonometry, logarithms, powers
- **Unit Conversion**: Length, weight, temperature conversions
- **Keyboard Shortcuts**: Direct keyboard input support
- **Export Features**: Save calculation history to file
- **Multiple Themes**: Additional color schemes
- **Advanced Operations**: Percentage, square root, factorial
- **Graphing**: Simple function plotting capabilities

## 📝 Code Quality

### Best Practices Implemented
- **Type Hints**: Full type annotations for all functions
- **Docstrings**: Comprehensive documentation for all functions
- **Modular Design**: Separated concerns into focused functions
- **Error Handling**: Robust error handling throughout
- **Clean Code**: Consistent naming and formatting
- **Comments**: Clear explanations for complex logic

### Testing Considerations
- **Input Validation**: Comprehensive validation testing
- **Edge Cases**: Division by zero, empty inputs, invalid numbers
- **Theme Switching**: Theme persistence and application
- **History Management**: History storage and display

## 📄 License

This project is open source and available under the MIT License.

## 🤝 Contributing

Feel free to contribute by:
- Reporting bugs or issues
- Suggesting new features
- Improving the UI/UX design
- Adding more mathematical functions
- Enhancing code documentation

---

**Enjoy your responsive calculator experience! 🧮✨** 