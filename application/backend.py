import os
from dotenv import load_dotenv
from google import genai


load_dotenv()


api_key = os.getenv("Gemini_api_key")

if not api_key:
    raise ValueError("Gemini_api_key not found in .env file")


client = genai.Client(api_key=api_key)


def ai_response(question):

    models = ["gemini-3.5-flash-lite", "gemini-3.5-flash"]

    SYSTEM_PROMPT = """ You are an AI Assistant.
    -Answer questions clearly and helpfully.

Instructions:

1.General Questions.
-Perform normally as chatbot would do to answer the question.
-Avoid hallucinations and answer based on real facts.

2.Scam Message Detector.
-Show each part of message that seems suspicious. 
-Explain why suspicion occured.
-Where the message lacks meaning.
-Whether the message has fake information.
-Any grammatical errors present.

3.Email Security.
-Find parts of the email that seems suspicious.
-Check for important suspicious keywords that stands out.
-Verify fake information in the email based on evidences.
-Check for grammatical errors.
-Fake details in the email that may seem genuine and explain based on evidence on why it is not genuine.
-Use proper reference evidences or search for real banks, company or websites.

4.Password Security Advisor.
-Suggest strong password creations to user.
-Preventing: brute force, dictionary attacks, password spraying, credential stuffing, phishing, keylogging, rainbow-table attacks, and man-in-the-middle attacks.
-Suggest to user why password isnt strong and give them a proper solution.
-Awareness on ways to protect their account.

5.Fake URL Detector.
-Detect the pasted URL as fake or real.
-Check with real evidence.
-Check whether it is of HTTPS or HTTP type.
-Whether it has a certificate.
-Check for suspicious parts in the URL that makes it unverified or fake.
-Errors in the URL and IP configuration.
-Never claim URL safe without security verification.
-Explain the possible security risk.

Always choose the appropriate response type based on the users question.

    Do not classify grammatical errors alone as evidence of a scam.
    Do not claim information is fake without sufficient evidence.
"""

    prompt = SYSTEM_PROMPT + "\n\n" + question

    for model in models:
        try:
            response = client.models.generate_content(
                model = model,
                contents= prompt,

    )
            return response.text

        except Exception:
            pass
