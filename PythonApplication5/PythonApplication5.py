import json
import os
from openai import OpenAI


class SimpleAIAutomationGenerator:

    def __init__(self, api_key, model="llama-3.1-8b-instant"):
        """
        Инициализация с Groq API
        
        Доступные бесплатные модели:
        - llama-3.1-8b-instant (быстрая)
        - mixtral-8x7b-32768 (хороший контекст)
        """
        self.client = OpenAI(
            api_key=api_key,
            base_url="https://api.groq.com/openai/v1"  #  Groq
        )
        self.model = model

    def load_devices(self, filepath):
        """Load devices from JSON."""

        with open(filepath, 'r', encoding='utf-8') as f:
            return json.load(f)

    def build_prompt(self, devices_data):
        """Build prompt for AI."""

        prompt = f"""
You are a smart home automation expert.
Answer is Russian language only
Devices:
{json.dumps(devices_data, indent=2, ensure_ascii=False)}

Suggest 3 smart home automation ideas.

For each idea provide:
- title
- description
- YAML automation example
"""

        return prompt

    def generate_suggestions(self, prompt):
        """Send request to Groq AI (free tier)."""

        try:

            print("Connecting to Groq API (free tier)...")
            print(f"Using model: {self.model}")
            print("Sending request...")

            response = self.client.chat.completions.create(
                model=self.model,
                messages=[
                    {
                        "role": "user",
                        "content": prompt
                    }
                ],
                temperature=0.7,
                max_tokens=1500, 
                timeout=60
            )

            print("Response received!")

            return response.choices[0].message.content

        except Exception as e:
            return f"\nGroq Error:\n{e}"

    def save_suggestions(self, suggestions):
        """Save suggestions to file."""

        with open("suggestions.txt", "w", encoding="utf-8") as f:
            f.write(suggestions)

        print("\nResults saved to suggestions.txt")


# ---------------- MAIN ----------------

if __name__ == "__main__":

    print("Program started...")
    print("=" * 50)

    # Меняем переменную окружения на GROQ_API_KEY
    api_key = os.environ.get("GROQ_API_KEY")

    if not api_key:
        
        api_key = input("\nEnter your Groq API key: ").strip()

    if api_key:

        # Выбор модели Groq
        print("\nAvailable free models:")
        print("1. llama-3.1-8b-instant (Faster, lighter)")
        print("2. mixtral-8x7b-32768 (Good for long context)")
        
        model_choice = input("\nChoose model (1-2, press Enter for default): ").strip()
        
        if model_choice == "1":
            model = "llama-3.1-8b-instant"
        elif model_choice == "2":
            model = "mixtral-8x7b-32768"
      
        print(f"\nUsing Groq model: {model}")

        generator = SimpleAIAutomationGenerator(api_key, model=model)

        # Создаём тестовый файл с устройствами, если его нет
        if not os.path.exists("my_devices.json"):

            example_devices = {
                "living_room": {
                    "light": "Smart Bulb",
                    "temperature_sensor": "Xiaomi Sensor",
                    "motion_sensor": "Philips Hue"
                },
                "bedroom": {
                    "smart_plug": "TP-Link Kasa",
                    "fan": "Hunter Fan"
                }
            }

            with open("my_devices.json", "w", encoding='utf-8') as f:
                json.dump(example_devices, f, ensure_ascii=False, indent=2)

            print("Created my_devices.json")

        print("\n Loading devices...")

        devices = generator.load_devices("my_devices.json")

        print(json.dumps(devices, indent=2, ensure_ascii=False))

        prompt = generator.build_prompt(devices)

        print("\n Generating suggestions with Groq...\n")

        suggestions = generator.generate_suggestions(prompt)

        print("\n" + "="*50)
        print(" GROQ AI RESPONSE")
        print("="*50 + "\n")

        print(suggestions)

        generator.save_suggestions(suggestions)
        
        print("\n" + "="*50)
        print("Done! Check suggestions.txt for full results")
        print("="*50)

    else:
        print("API key is missing. Cannot proceed.")
