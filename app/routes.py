from flask import Blueprint, render_template, request, jsonify
from app.services import ChatService

# تعریف بلوپرینت (به جای app)
main = Blueprint('main', __name__)

@main.route('/')
def home():
    return render_template('index.html')

@main.route('/favicon.ico')
def favicon():
    return "", 204

@main.route('/chat', methods=['POST'])
def chat():
    user_input = request.json.get('message')
    
    if not user_input:
        return jsonify({'error': 'No message provided'}), 400

    try:
        # ایجاد نمونه از سرویس و دریافت پاسخ
        chat_service = ChatService()
        bot_reply = chat_service.get_response(user_input)
        
        return jsonify({'response': bot_reply})

    except Exception as e:
        return jsonify({'response': "System Error: Unable to connect to Hex Softwares server."}), 500