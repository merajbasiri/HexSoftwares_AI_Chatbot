from openai import OpenAI
from flask import current_app

class ChatService:
    def __init__(self):
        self.client = OpenAI(
            api_key=current_app.config['OPENAI_API_KEY'],
            base_url=current_app.config['OPENAI_BASE_URL'],
            timeout=30.0
        )
        self.model = current_app.config['AI_MODEL_NAME']
    
    def get_response(self, user_message):
        company_info = current_app.config['COMPANY_INFO']
        temperature = current_app.config['AI_TEMPERATURE']
        max_tokens = current_app.config['AI_MAX_TOKENS']

        # --- اصلاحات مهم در دستورالعمل (System Prompt) ---
        system_prompt = f"""
        You are the official AI Support Agent for 'Hex Softwares'.
        
        YOUR KNOWLEDGE BASE:
        {company_info}
        
        CRITICAL BEHAVIOR RULES:
        1. **NO REPETITION**: Do NOT end every message with the slogan "Innovate | Connect | Inspire". Only mention it if the user specifically asks for the company slogan.
        2. **NO ROBOTIC CLOSINGS**: Do NOT say "Feel free to reach out" at the end of every message. Just answer the question directly and concisely.
        3. **Tone**: Be friendly, professional, and direct.
        4. **Context**: If the user asks for contact info, provide it directly without extra fluff.
        
        User Query:
        """

        try:
            response = self.client.chat.completions.create(
                model=self.model,
                messages=[
                    {"role": "system", "content": system_prompt},
                    {"role": "user", "content": user_message}
                ],
                temperature=temperature,
                max_tokens=max_tokens
            )
            return response.choices[0].message.content
            
        except Exception as e:
            print(f"AI Service Error: {e}")
            return "I apologize, but I am currently experiencing connection issues. Please try again later."