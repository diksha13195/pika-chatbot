from flask import Flask, render_template, request, jsonify, send_from_directory
import os
import logging
from chatbot import get_response

# Initialize Flask app
app = Flask(__name__, static_folder='static', template_folder='templates')

# Configure logging
logging.basicConfig(level=logging.DEBUG)

# Predefined main questions
main_questions = [
    "Admission Process",
    "Available Courses",
    "Cutoff",
    "Intake"
]

# Subquestions
subquestions = [
    "Eligibility Criteria",
    "Registration Process",
    "Computer Science",
    "Information Technology",
    "Electronics and Telecommunication",
    "Mechanical",
    "Civil",
    "BCA"
]

@app.route('/')
def home():
    return render_template('index.html')

@app.route('/chat', methods=['GET'])  # 👈 This loads chatbot.html
def chatbot_page():
    return render_template('chatbot.html')

@app.route('/chat', methods=['POST'])
def chat():
    """Handle chat messages and return chatbot responses."""
    
    data = request.get_json()
    user_message = data.get('message', '').strip()

    if not user_message:
        return jsonify({'reply': "Please enter a valid question!"})

    # Get chatbot response
    response = get_response(user_message)

    # Generate button HTML for main questions
    button_html = "<div class='btn-container'>"
    for question in main_questions:
        button_html += f"<button onclick='sendQuestion(\"{question}\")'>{question}</button>"
    button_html += "</div>"

    # Check if the message is a subquestion
    if user_message in subquestions:
        final_response = response

    # Check if the message is for cutoff branches
    elif user_message in main_questions or user_message == "cutoff":
        final_response = response + f"<br><br>{button_html}"

    else:
        # Invalid message - respond without showing buttons
        final_response = "Please choose a valid question."

    return jsonify({'reply': final_response})

# Explicit route to serve static files
@app.route('/static/<path:filename>')
def static_files(filename):
    return send_from_directory('static', filename)

if __name__ == '__main__':
    app.run(debug=True)
