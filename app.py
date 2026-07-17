import streamlit as st
import os
from dotenv import load_dotenv
import json
import httpx
from datetime import datetime

# Load environment variables
load_dotenv()

# Score file
SCORE_FILE = "quiz_scores.json"

def load_scores():
    """Load scores from file"""
    if os.path.exists(SCORE_FILE):
        try:
            with open(SCORE_FILE, 'r', encoding='utf-8') as f:
                return json.load(f)
        except:
            return []
    return []

def save_score(topic, score, total, percentage):
    """Save score to file"""
    scores = load_scores()
    scores.append({
        "topic": topic,
        "score": score,
        "total": total,
        "percentage": percentage,
        "date": datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    })
    with open(SCORE_FILE, 'w', encoding='utf-8') as f:
        json.dump(scores, f, indent=2)

# Streamlit page configuration
st.set_page_config(
    page_title="Quiz Generator",
    page_icon="❓",
    layout="centered"
)

def generate_quiz_with_groq(topic, num_questions, difficulty):
    """Generate MCQs using Groq API"""
    api_key = os.getenv("GROQ_API_KEY")
    
    if not api_key:
        st.error("GROQ_API_KEY not found in .env file!")
        return None
    
    prompt = f"""Generate {num_questions} multiple-choice questions about "{topic}" at {difficulty} difficulty level.

Return ONLY this JSON format (no markdown, no code blocks, no indices):
[
  {{
    "question": "question text",
    "options": ["A", "B", "C", "D"],
    "correct": 0
  }}
]

"correct" must be 0, 1, 2, or 3 (index of correct answer)."""
    
    try:
        client = httpx.Client()
        response = client.post(
            "https://api.groq.com/openai/v1/chat/completions",
            headers={
                "Authorization": f"Bearer {api_key}",
                "Content-Type": "application/json"
            },
            json={
                "model": "llama-3.1-8b-instant",
                "messages": [
                    {"role": "system", "content": "You output only valid JSON arrays. No markdown, no explanations, no numbered indices."},
                    {"role": "user", "content": prompt}
                ],
                "temperature": 0.5
            },
            timeout=30.0
        )
        client.close()
        
        if response.status_code != 200:
            st.error(f"API Error: {response.status_code}")
            return None
        
        content = response.json()["choices"][0]["message"]["content"]
        
        # Clean markdown
        content = content.strip()
        for prefix in ["```json", "```"]:
            if content.startswith(prefix):
                content = content[len(prefix):]
        for suffix in ["```"]:
            if content.endswith(suffix):
                content = content[:-len(suffix)]
        content = content.strip()
        
        quiz_data = json.loads(content)
        
        # Handle nested formats
        if isinstance(quiz_data, dict):
            for key in ["questions", "quiz", "data"]:
                if key in quiz_data:
                    quiz_data = quiz_data[key]
                    break
            else:
                quiz_data = [quiz_data]
        
        if not isinstance(quiz_data, list):
            quiz_data = [quiz_data]
        
        # Validate
        valid_questions = []
        for q in quiz_data[:num_questions]:
            if isinstance(q, dict) and all(k in q for k in ["question", "options", "correct"]):
                valid_questions.append(q)
        
        return valid_questions if valid_questions else None
        
    except Exception as e:
        st.error(f"Error: {str(e)}")
        return None

# Initialize session state
if 'quiz_generated' not in st.session_state:
    st.session_state.quiz_generated = False
if 'questions' not in st.session_state:
    st.session_state.questions = []
if 'user_answers' not in st.session_state:
    st.session_state.user_answers = {}
if 'show_results' not in st.session_state:
    st.session_state.show_results = False

st.title("❓ Interactive MCQ Quiz Generator")
st.markdown("Enter a topic and generate an interactive quiz!")

# User input for topic
topic = st.text_input("Enter a topic:", placeholder="e.g., Python Programming, World History, Machine Learning")

# Number of questions slider
num_questions = st.slider("Number of questions:", min_value=1, max_value=10, value=5)

# Difficulty level
difficulty = st.selectbox("Difficulty level:", ["Easy", "Medium", "Hard"])

# Generate quiz button
if st.button("Generate Quiz"):
    if not topic:
        st.error("Please enter a topic!")
    elif not os.getenv("GROQ_API_KEY"):
        st.error("⚠️ GROQ_API_KEY not found in .env file!")
        st.markdown("""
        **To fix this:**
        1. Copy `.env.example` to `.env`: `copy .env.example .env`
        2. Edit `.env` and add your Groq API key
        3. Get your free API key from [console.groq.com](https://console.groq.com/keys)
        """)
    else:
        with st.spinner("Generating quiz with AI..."):
            questions = generate_quiz_with_groq(topic, num_questions, difficulty)
            
            if questions:
                st.session_state.questions = questions
                st.session_state.quiz_generated = True
                st.session_state.user_answers = {}
                st.session_state.show_results = False
                st.success("Quiz generated successfully!")
                st.rerun()

# Display quiz if generated
if st.session_state.quiz_generated and st.session_state.questions:
    st.markdown("---")
    st.markdown(f"### 📝 Quiz: {topic}")
    st.markdown(f"**Difficulty:** {difficulty} | **Questions:** {len(st.session_state.questions)}")
    st.markdown("---")
    
    # Display each question with interactive options
    for i, q in enumerate(st.session_state.questions):
        st.markdown(f"**Question {i + 1}:** {q['question']}")
        
        # Create radio buttons for options
        options = q['options']
        user_answer = st.radio(
            f"Select your answer for Question {i + 1}:",
            options,
            key=f"q_{i}",
            index=None
        )
        
        # Store user answer
        if user_answer is not None:
            st.session_state.user_answers[i] = user_answer
        
        st.markdown("---")
    
    # Submit button
    col1, col2 = st.columns([1, 1])
    with col1:
        if st.button("Submit Answers", type="primary"):
            st.session_state.show_results = True
            st.rerun()
    
    with col2:
        if st.button("Generate New Quiz"):
            st.session_state.quiz_generated = False
            st.session_state.questions = []
            st.session_state.user_answers = {}
            st.session_state.show_results = False
            st.rerun()
    
    # Show results
    if st.session_state.show_results:
        st.markdown("---")
        st.markdown("## 📊 Quiz Results")
        
        correct_count = 0
        total_questions = len(st.session_state.questions)
        
        for i, q in enumerate(st.session_state.questions):
            user_answer = st.session_state.user_answers.get(i)
            correct_answer = q['options'][q['correct']]
            
            if user_answer == correct_answer:
                correct_count += 1
                st.markdown(f"✅ **Question {i + 1}:** Correct!")
            else:
                st.markdown(f"❌ **Question {i + 1}:** Incorrect")
                st.markdown(f"   Your answer: {user_answer if user_answer else 'Not answered'}")
                st.markdown(f"   Correct answer: {correct_answer}")
        
        # Calculate score
        percentage = (correct_count / total_questions) * 100
        
        st.markdown("---")
        st.markdown(f"### Your Score: {correct_count}/{total_questions} ({percentage:.1f}%)")
        
        # Save score
        save_score(topic, correct_count, total_questions, percentage)
        st.success("Score saved!")
        
        # Performance message
        if percentage == 100:
            st.markdown("🎉 Perfect score! Excellent work!")
        elif percentage >= 80:
            st.markdown("👏 Great job! Keep it up!")
        elif percentage >= 60:
            st.markdown("👍 Good effort! Room for improvement.")
        elif percentage >= 40:
            st.markdown("📚 Keep studying! You'll get better.")
        else:
            st.markdown("💪 Don't give up! Practice makes perfect.")
        
        # Show past scores
        st.markdown("---")
        st.markdown("## 📈 Your Past Scores")
        scores = load_scores()
        if scores:
            for idx, score in enumerate(reversed(scores[-10:]), 1):
                st.markdown(f"{idx}. **{score['topic']}** - {score['score']}/{score['total']} ({score['percentage']:.1f}%) - {score['date']}")
        else:
            st.markdown("No scores saved yet.")

# Instructions section
st.markdown("---")
st.markdown("### 📝 Instructions")
st.markdown("""
1. Enter a topic you want to be quizzed on
2. Select the number of questions (1-10)
3. Choose the difficulty level
4. Click "Generate Quiz" to create your MCQ quiz
5. Answer each question by selecting an option
6. Click "Submit Answers" to see your results
7. Review your score and correct answers

**Features:**
- 🤖 AI-powered quiz generation using Groq
- 🎯 Interactive answer selection
- 📊 Instant scoring and feedback
- 🔄 Generate new quizzes anytime

**Note:** This app uses Groq's free AI API for quiz generation.
""")
