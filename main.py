import os
from groq import Groq
import webbrowser
from datetime import datetime

# Secure API Connection
client = Groq(api_key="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")

def log_transaction(user_query, ai_response):
    """Saves every interaction for professional record-keeping"""
    try:
        with open("assistant_logs.txt", "a", encoding="utf-8") as file:
            timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
            file.write(f"[{timestamp}]\nUser: {user_query}\nAI: {ai_response}\n{'-'*50}\n")
    except Exception:
        pass

def advanced_financial_assistant():
    print("\n" + "="*50)
    print("   AI FINANCIAL RECOVERY AGENT - ENTERPRISE V2.0    ")
    print("="*50)
    print("Status: System Online | Logs: Active | Mode: Cloud-Fast\n")
    
    system_prompt = (
        "You are a Senior Financial Recovery Specialist. Your goal is to recover "
        "outstanding payments professionally. Provide legal advice, draft emails, "
        "and suggest negotiation strategies. Use a corporate, firm, and brief tone."
    )

    while True:
        try:
            user_input = input("Enter Command or Client Query: ").strip()
            
            if not user_input:
                continue

            if user_input.lower() in ['exit', 'quit', 'stop']:
                print("\nSystem: Security logs saved. Shutting down.")
                break

            # Faster Processing
            completion = client.chat.completions.create(
                model="llama-3.1-8b-instant", # This is the fastest model for demos
                messages=[
                    {"role": "system", "content": system_prompt},
                    {"role": "user", "content": user_input}
                ],
                temperature=0.3
            )

            ai_reply = completion.choices[0].message.content
            print(f"\n[ASSISTANT]: {ai_reply}\n")
            
            # Log the session
            log_transaction(user_input, ai_reply)

            # Professional Automation Shortcuts
            input_lower = user_input.lower()
            if "dashboard" in input_lower:
                print(">> Action: Accessing Financial Dashboard...")
                webbrowser.open("https://www.paypal.com/signin")
            
            elif "invoice" in input_lower:
                print(">> Action: Opening Invoice Management System...")
                webbrowser.open("https://www.zoho.com/invoice/")
            
            elif "sheet" in input_lower:
                print(">> Action: Opening Payment Tracking Sheet...")
                webbrowser.open("https://docs.google.com/spreadsheets")

        except KeyboardInterrupt:
            print("\n\nSystem: Process interrupted by user. Exiting safely...")
            break
        except Exception as e:
            print(f"\nCRITICAL ERROR: {e}")

if __name__ == "__main__":
    advanced_financial_assistant()