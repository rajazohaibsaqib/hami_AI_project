import requests
import json
import re
from django.http import JsonResponse
from django.shortcuts import render
from django.views.decorators.csrf import csrf_exempt

OPENROUTER_API_KEY = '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'

# Global conversation history - replace with session for multi-user
conversation_history = [
    {
        "role": "system",
        "content": (
            "You are a virtual clinical assistant doctor. "
            "Conduct patient interviews by asking relevant clinical questions one at a time. "
            "Use professional medical language. "
            "Wait for patient's response before asking the next question. "
            "Only respond with the doctor's next utterance. "
            "When asked about treatment, provide specific detailed suggestions for medicines (generic names and dosing when possible) and diet plans appropriate to the symptoms, "
            "but always remind the patient to consult a healthcare professional."
            "Respond in English."
        )
    }
]

@csrf_exempt
def index(request):
    global conversation_history

    if request.method == 'GET':
        # Reset conversation on GET
        conversation_history = [
            {
                "role": "system",
                "content": (
                    "You are a virtual clinical assistant doctor. "
                    "Conduct patient interviews by asking relevant clinical questions one at a time. "
                    "Use professional medical language. "
                    "Wait for patient's response before asking the next question. "
                    "Only respond with the doctor's next utterance. "
                    "When asked about treatment, provide specific detailed suggestions for medicines (generic names and dosing when possible) and diet plans appropriate to the symptoms, "
                    "but always remind the patient to consult a healthcare professional."
                    "Respond in English."
                )
            }
        ]
        return render(request, 'index.html')

    elif request.method == 'POST' and request.headers.get('Content-Type') == 'application/json':
        try:
            data = json.loads(request.body)
            user_text = data.get('text', '').strip()
            generate_report = data.get('generate_report', False)
            language = data.get('language', 'en-US')

            # Update system prompt language based on user choice
            language_instruction = "Respond in English."
            if language.startswith('ur'):
                language_instruction = "Respond in Urdu. Use professional medical language in Urdu."

            if generate_report:
                # Generate detailed clinical report based on full conversation history
                print("[DEBUG] Generating report...")

                # Prepare a special prompt with the full conversation appended as text
                conversation_text = "\n".join(
                    f"{m['role'].capitalize()}: {m['content']}" for m in conversation_history if m['role'] != 'system'
                )

                report_prompt = f"""
You are a clinical assistant AI. Analyze the following entire doctor-patient conversation and produce output strictly in this format:

Clinical Summary:
<one paragraph summary>

SOAP Notes:
Subjective: <subjective information>
Objective: <objective information>
Assessment: <assessment>
Plan: <plan>

After Visit Summary:
<a simple summary for the patient>

Treatment Recommendations:
Provide detailed treatment suggestions including specific medicines (generic names, typical dosing if appropriate) and a diet plan tailored to the patient's symptoms.
Always include a disclaimer advising the patient to seek professional medical advice.

{language_instruction}

Conversation:
\"\"\"
{conversation_text}
\"\"\"
"""

                ai_report = query_openrouter([
                    {"role": "system", "content": "You are a clinical assistant AI that generates structured medical reports."},
                    {"role": "user", "content": report_prompt}
                ])

                parsed_report = parse_report(ai_report)
                return JsonResponse({'report': parsed_report})

            # Normal conversational flow - add patient input and get doctor's reply
            if not user_text:
                reply_msg = "Sorry, I didn't catch that. Please say it again."
                if language.startswith('ur'):
                    reply_msg = "معذرت، میں سمجھ نہیں پایا۔ براہ کرم دوبارہ کہیں۔"
                return JsonResponse({'reply': reply_msg})

            # Update system prompt dynamically for language (only if first message)
            if len(conversation_history) == 1:
                conversation_history[0]["content"] = (
                    "You are a virtual clinical assistant doctor. "
                    "Conduct patient interviews by asking relevant clinical questions one at a time. "
                    "Use professional medical language. "
                    "Wait for patient's response before asking the next question. "
                    "Only respond with the doctor's next utterance. "
                    "When asked about treatment, provide specific detailed suggestions for medicines (generic names and dosing when possible) and diet plans appropriate to the symptoms, "
                    "but always remind the patient to consult a healthcare professional. "
                    f"{language_instruction}"
                )

            conversation_history.append({"role": "user", "content": user_text})

            ai_reply = query_openrouter(conversation_history)

            conversation_history.append({"role": "assistant", "content": ai_reply})

            return JsonResponse({'reply': ai_reply})

        except Exception as e:
            print(f"[ERROR] {e}")
            reply_msg = "Sorry, an error occurred on the server."
            if data.get('language', '').startswith('ur'):
                reply_msg = "معذرت، سرور پر ایک خرابی ہوئی ہے۔"
            return JsonResponse({'reply': reply_msg})

    return JsonResponse({'reply': "Unsupported request method."})

def query_openrouter(messages):
    url = "https://openrouter.ai/api/v1/chat/completions"
    headers = {
        "Authorization": f"Bearer {OPENROUTER_API_KEY}",
        "Content-Type": "application/json"
    }
    data = {
        "model": "openai/gpt-3.5-turbo",
        "messages": messages
    }
    response = requests.post(url, headers=headers, json=data)
    response.raise_for_status()
    return response.json()['choices'][0]['message']['content']


def parse_report(text):
    # Extract sections using regex
    def extract_section(title, text):
        pattern = rf"{title}:(.*?)(?=\n[A-Z][a-z ]+?:|$)"
        match = re.search(pattern, text, re.DOTALL | re.IGNORECASE)
        return match.group(1).strip() if match else ""

    summary = extract_section("Clinical Summary", text)
    subjective = extract_section("Subjective", text)
    objective = extract_section("Objective", text)
    assessment = extract_section("Assessment", text)
    plan = extract_section("Plan", text)
    after_visit = extract_section("After Visit Summary", text)
    treatment = extract_section("Treatment Recommendations", text)

    return {
        "clinical_summary": summary,
        "soap": {
            "subjective": subjective,
            "objective": objective,
            "assessment": assessment,
            "plan": plan
        },
        "after_visit_summary": after_visit,
        "treatment_recommendations": treatment
    }
