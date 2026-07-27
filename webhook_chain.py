import json
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.messages import AIMessage

# Mock LLM response (replace with real ChatAnthropic when you have credits)
def mock_llm(prompt_text):
    return AIMessage(content=f"[MOCK RESPONSE] Analyzed webhook payload: {prompt_text[:100]}...")

# Prompt template
prompt = ChatPromptTemplate.from_messages([
    ("system", "You are an ERP integration assistant. Analyze incoming webhook events and recommend actions."),
    ("human", "{payload}")
])

# Simulated webhook payload (what would come from your Node.js server)
sample_payload = {
    "event_type": "order.created",
    "order_id": "ORD-9921",
    "customer": "Acme Corp",
    "amount": 15750.00,
    "currency": "EUR",
    "priority": "high"
}

def process_webhook(payload: dict):
    payload_str = json.dumps(payload)
    formatted = prompt.format_messages(payload=payload_str)
    response = mock_llm(payload_str)
    print("\n--- Webhook Received ---")
    print(f"Event: {payload['event_type']}")
    print(f"Order: {payload['order_id']} | Customer: {payload['customer']}")
    print(f"\n--- AI Analysis ---")
    print(response.content)

if __name__ == "__main__":
    process_webhook(sample_payload)