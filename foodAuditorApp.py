import gradio as gr
from google import genai

def find_savings(api_key, menu, cards):
    client = genai.Client(api_key=api_key)
    prompt = f"Analyze this food order: {menu}. User has {cards}. Compare Swiggy vs Zomato prices including GST, Packing, and Delivery fees. Find the best 2026 coupons and pick a winner."
    response = client.models.generate_content(model="gemini-3-flash-preview", contents=prompt)
    return response.text

demo = gr.Interface(
    fn=find_savings,
    inputs=[gr.Textbox(label="Gemini Key", type="password"), gr.Textbox(label="Paste Menu Text"), gr.CheckboxGroup(["HDFC", "ICICI", "SBI", "Axis"], label="Your Cards")],
    outputs="markdown",
    title="🥘 RayCodes Food Auditor"
)
