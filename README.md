# TECHVANZA'20 Chatbot - RASA Framework

A conversational AI chatbot built using the RASA framework for the TECHVANZA'20 IT fest at Usha Pravin Gandhi College. This chatbot provides information about events, schedules, and handles user registration with email verification.

## 🎯 Project Overview

**TECHVANZA** is an IT fest that showcases the power of information technology. This chatbot serves as an interactive assistant that helps users:

- Get information about various events
- View event schedules
- Register for events with email verification
- Learn about the TECHVANZA fest

## 🚀 Features

### Core Functionality
- **Event Information**: Detailed descriptions of 10 different events
- **Schedule Management**: View timing and dates for each event
- **User Registration**: Complete registration flow with OTP verification
- **Email Integration**: Automated email notifications and OTP delivery
- **Database Integration**: SQLite database for storing events and user data
- **Web Interface**: Modern chatroom UI with custom styling


## 📁 Project Structure

```
RASA_Chatbot/
├── config.yml              # RASA NLU and Core configuration
├── domain.yml              # Domain file with intents, entities, responses
├── credentials.yml         # Channel credentials configuration
├── endpoints.yml           # Custom action server endpoints
├── actions.py              # Custom action implementations
├── conn.py                 # Database connection and setup
├── home.html               # Web interface for the chatbot
├── Chatroom.js             # Frontend JavaScript functionality
├── Chatroom.css            # Styling for the chat interface
├── pass.txt                # Email password (keep secure)
├── techvanza.xlsx          # Excel file with event data
├── data/
│   ├── nlu.md              # Natural Language Understanding training data
│   └── stories.md          # Conversation flow training stories
├── models/                 # Trained RASA models
├── tests/                  # Test conversations
└── __pycache__/            # Python cache files
```

## 🛠️ Technology Stack

- **Framework**: RASA Open Source
- **Language**: Python 3.6+
- **Database**: SQLite
- **Frontend**: HTML, CSS, JavaScript
- **Email Service**: SMTP (Gmail)
- **Dependencies**:
  - rasa-sdk
  - sqlite3
  - nltk
  - smtplib
  - openpyxl

## ⚙️ Installation & Setup

### Prerequisites
- Python 3.6 or higher
- RASA framework installed
- Gmail account for email services

### Step 1: Clone the Repository
```bash
git clone <repository-url>
cd RASA_Chatbot
```

### Step 2: Install Dependencies
```bash
pip install rasa
pip install rasa-sdk
pip install openpyxl
pip install nltk
```

### Step 3: Database Setup
```bash
python conn.py
```

### Step 4: Configure Email Settings
1. Create a `pass.txt` file with your Gmail app password
2. Update email credentials in `actions.py` if needed

### Step 5: Train the Model
```bash
rasa train
```

### Step 6: Run the Action Server
```bash
rasa run actions
```

### Step 7: Start the RASA Server
```bash
rasa run --cors "*" --port 5021
```

### Step 8: Open Web Interface
Open `home.html` in your web browser to interact with the chatbot.

## 🤖 Chatbot Capabilities

### Intent Recognition
- **start**: Greeting and welcome messages
- **about_us**: Information about TECHVANZA fest
- **events**: Event descriptions and details
- **schedule**: Event timing and schedules
- **register**: User registration process
- **bot_challenge**: Bot identification
- **goodbye**: Farewell messages

### Custom Actions
1. **UserSelectSchedule**: Retrieves event schedules from database
2. **UserSelectEvent**: Provides event information
3. **Register**: Handles user registration with OTP generation
4. **Otp**: Verifies OTP and completes registration

### Database Schema
```sql
-- Events table
CREATE TABLE events (
    id INTEGER PRIMARY KEY,
    name TEXT,
    description TEXT,
    schedule TEXT
);

-- Contact table
CREATE TABLE contact (
    id INTEGER PRIMARY KEY,
    name TEXT,
    event TEXT,
    email TEXT
);
```

## 🎨 User Interface

The chatbot features a modern web interface with:
- Responsive design
- Custom TECHVANZA branding
- Interactive buttons for easy navigation
- Professional chat styling
- Background imagery

## 📧 Email Integration

The system includes automated email functionality:
- **OTP Delivery**: 4-digit verification codes
- **Registration Confirmation**: Success notifications
- **SMTP Configuration**: Gmail integration

## 🔧 Configuration Files

### config.yml
- **Pipeline**: WhitespaceTokenizer, RegexFeaturizer, DIETClassifier
- **Policies**: MemoizationPolicy, TEDPolicy, MappingPolicy, FormPolicy
- **Language**: English (en)

### domain.yml
- **Intents**: 16 different user intentions
- **Responses**: Pre-defined bot responses with buttons
- **Actions**: Custom and built-in actions

## 🧪 Testing

Run conversation tests:
```bash
rasa test
```

Test files are located in the `tests/` directory.

## 📱 Usage Examples

### Starting a Conversation
User: "Hello"
Bot: Displays welcome message with options for:
- About Us
- Event Descriptions
- Event Schedules

### Event Registration Flow
1. User selects an event
2. Bot asks for name and email
3. System sends OTP via email
4. User enters OTP for verification
5. Registration confirmation sent

### Getting Event Information
User: "Tell me about CODE RACE"
Bot: Provides detailed description of the coding competition

## 🚨 Security Notes

- Store email passwords securely
- Use environment variables for sensitive data
- Implement proper error handling for email services
- Validate user inputs

## 👨‍💻 Developer Information

**Created by**: Asthir Kushwaha  
**Email**: asthir.kushwaha2001@gmail.com  
**Institution**: Usha Pravin Gandhi College  
**Event**: TECHVANZA'20 IT Fest  

## 🤝 Contributing

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Test thoroughly
5. Submit a pull request

## 📄 License

This project is created for educational purposes for the TECHVANZA'20 IT fest.

## 🆘 Troubleshooting

### Common Issues
1. **Email not sending**: Check Gmail app password and SMTP settings
2. **Database errors**: Ensure SQLite database is properly initialized
3. **Model not loading**: Retrain the model with `rasa train`
4. **Action server issues**: Verify action server is running on port 5055

### Support
For technical support or questions, contact the developer at asthir.kushwaha2001@gmail.com

---

*"Technology is best when it brings people together" - Matt Mullenweg*

