# ❓ Interactive MCQ Quiz Generator

A Streamlit-based application that generates interactive multiple-choice questions (MCQs) on any topic using Groq's free AI API.

## Features

- 🎯 Generate MCQs on any topic using AI
- 📊 Adjustable number of questions (1-10)
- 🎚️ Three difficulty levels (Easy, Medium, Hard)
- 🤖 Powered by Groq's free AI API (Llama 3.1)
- � Interactive answer selection with radio buttons
- 📊 Instant scoring and performance feedback
- 💻 Clean and intuitive web interface
- 🆔 **Free to use with Groq API**

## Prerequisites

- Python 3.8 or higher
- Groq API key ([Get one here for free](https://console.groq.com/keys))

## Installation

1. Clone or navigate to the project directory:
```bash
cd quiz_generator
```

2. Create a virtual environment (recommended):
```bash
python -m venv venv
```

3. Activate the virtual environment:

**Windows:**
```bash
venv\Scripts\activate
```

**Mac/Linux:**
```bash
source venv/bin/activate
```

4. Install dependencies:
```bash
pip install -r requirements.txt
```

5. Set up your Groq API key:
- Copy `.env.example` to `.env`:
```bash
copy .env.example .env
```
- Edit the `.env` file and replace `your_groq_api_key_here` with your actual Groq API key
- Get your free API key from [console.groq.com](https://console.groq.com/keys)

## Usage

Run the Streamlit application:
```bash
streamlit run app.py
```

The application will open in your browser at `http://localhost:8501`

## How to Use

1. Enter a topic you want to be quizzed on (e.g., "Python Programming", "Machine Learning", "World History")
2. Select the number of questions you want (1-10)
3. Choose the difficulty level (Easy, Medium, or Hard)
4. Click the "Generate Quiz" button
5. Answer each question by selecting an option
6. Click "Submit Answers" to see your results
7. Review your score and correct answers
8. Generate new quizzes anytime!

## Project Structure

```
quiz_generator/
├── app.py              # Main Streamlit application
├── requirements.txt    # Python dependencies
├── .env                # Groq API key (not in git)
├── .gitignore         # Git ignore file
└── README.md          # This file
```

## Dependencies

- streamlit==1.28.1 - Web framework for the UI
- groq==0.4.1 - Groq AI API client
- python-dotenv==1.0.0 - Environment variable management

## Features Details

### AI-Powered Quiz Generation
- Uses Groq's Llama 3.1 model for intelligent question generation
- Generates contextually relevant questions for any topic
- Adapts to difficulty levels automatically

### Interactive Quiz Interface
- Radio button selection for each question
- Real-time answer tracking
- Clean, modern UI design
- Responsive layout for all devices

### Scoring System
- Instant score calculation after submission
- Percentage-based scoring
- Performance feedback messages
- Detailed breakdown of correct/incorrect answers

### Session Management
- Maintains quiz state during session
- Easy quiz regeneration
- Clean reset functionality

## Notes

- Groq API is free and fast, perfect for this application
- Questions are generated in real-time based on your topic
- Each quiz is unique - no repetition
- Perfect for educational purposes, self-study, and learning

## Troubleshooting

**API Key Error:** Ensure your `.env` file contains a valid Groq API key.

**Import Errors:** Make sure all dependencies are installed correctly using `pip install -r requirements.txt`.

**Generation Errors:** Check your internet connection and Groq API status.

**Port Already in Use:** If port 8501 is busy, Streamlit will automatically try the next available port.

**Virtual Environment Issues:** Make sure your virtual environment is activated before running the app.

## Getting a Free Groq API Key

1. Go to [console.groq.com](https://console.groq.com/)
2. Sign up for a free account
3. Navigate to the API Keys section
4. Create a new API key
5. Copy the key and add it to your `.env` file

## License

This project is open source and available for educational purposes.
