"""
ERA5 Weather Agency - Terminal Chat Mode
Direct terminal interaction, no Gradio needed
"""

import os
from dotenv import load_dotenv
from agency_swarm import Agency, Agent, set_openai_key

# Load API key
load_dotenv()
api_key = os.getenv('OPENAI_API_KEY')

if not api_key:
    print("❌ API key not found!")
    exit(1)

set_openai_key(api_key)

print("\n" + "="*70)
print("🤖 WEATHER FORECASTING AGENCY - TERMINAL MODE")
print("="*70)

# Create agents
print("\n📊 Initializing agents...")

ceo = Agent(
    name="WeatherCEO",
    description="Coordinates weather forecasting operations",
    instructions="""You are the CEO coordinating weather forecasts.
    Be concise and professional. Delegate to specialists when needed.""",
)

data_collector = Agent(
    name="DataCollector",
    description="Weather data collection specialist",
    instructions="""You download GFS forecast data from Open-Meteo API.
    Explain data sources, quality metrics, and collection process.""",
)

forecaster = Agent(
    name="HybridForecaster",
    description="Hybrid weather prediction specialist",
    instructions="""You create forecasts using:
    - GFS numerical predictions (30% weight)
    - ERA5 climatology (35% weight)
    - MJO patterns & monsoon factors
    Report confidence scores and explain methodology.""",
)

print("✅ Agents ready:")
print(f"   - {ceo.name}")
print(f"   - {data_collector.name}")
print(f"   - {forecaster.name}")

# Create agency
print("\n🏗️ Building agency structure...")

agency = Agency(
    [
        ceo,
        [ceo, data_collector],
        [ceo, forecaster],
        [data_collector, forecaster]
    ],
    shared_instructions="""
    ERA5 Weather Forecasting Agency for Malaysia
    Mission: Accurate 24-hour rainfall predictions
    Focus: Hybrid model combining GFS + climatology
    """,
)

print("✅ Agency initialized!")

print("\n" + "="*70)
print("💬 CHAT WITH WEATHER AGENCY")
print("="*70)
print("\n📝 Example questions:")
print('   "Explain the forecasting process"')
print('   "How does the hybrid model work?"')
print('   "What data sources do you use?"')
print('   "Tell me about forecast confidence calculation"')
print("\n💡 Type 'exit' to quit\n")
print("="*70)

# Chat loop
conversation_count = 0

while True:
    try:
        user_input = input("\n👤 You: ").strip()
        
        if user_input.lower() in ['exit', 'quit', 'q', 'bye']:
            print("\n" + "="*70)
            print("👋 Thank you for using Weather Agency!")
            print(f"📊 Total conversations: {conversation_count}")
            print("="*70)
            break
        
        if not user_input:
            print("⚠️  Please enter a question")
            continue
        
        print("\n🤖 Processing your request...")
        print("-"*70)
        
        # Get response from agency CEO
        response = agency.get_completion(
            message=user_input,
            recipient_agent=ceo
        )
        
        conversation_count += 1
        
        print(f"\n💬 Agency Response:\n")
        print(response)
        print("\n" + "-"*70)
        
    except KeyboardInterrupt:
        print("\n\n👋 Interrupted. Goodbye!")
        break
    except Exception as e:
        print(f"\n❌ Error: {str(e)}")
        print("💡 Try rephrasing your question or type 'exit' to quit")

print("\n✅ Session ended\n")