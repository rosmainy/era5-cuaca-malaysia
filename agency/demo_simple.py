"""
ERA5 Weather Agency - Simple Demo
Test basic agency functionality
"""

import os
from dotenv import load_dotenv
from agency_swarm import Agent, Agency, set_openai_key

# Load environment
load_dotenv()

# Check API key
api_key = os.getenv('OPENAI_API_KEY')
if not api_key or api_key == 'your_openai_api_key_here':
    print("\n" + "="*70)
    print("❌ OPENAI_API_KEY NOT SET!")
    print("="*70)
    print("\n📝 Instructions:")
    print("1. Visit: https://platform.openai.com/api-keys")
    print("2. Create new secret key")
    print("3. Edit .env file:")
    print("   notepad .env")
    print("4. Replace 'your_openai_api_key_here' with actual key")
    print("5. Save and run again")
    print("\n" + "="*70)
    exit(1)

set_openai_key(api_key)

print("\n" + "="*70)
print("🤖 WEATHER FORECASTING AGENCY - DEMO")
print("="*70)

# Create CEO Agent
ceo = Agent(
    name="WeatherCEO",
    description="Coordinates weather forecasting operations",
    instructions="""You are the CEO of ERA5 Weather Forecasting Agency.
    
    Your responsibilities:
    - Coordinate between data collection and forecasting teams
    - Ensure forecast quality and accuracy
    - Communicate results to users
    
    When asked about forecasts:
    1. Acknowledge the request
    2. Delegate to appropriate team member
    3. Summarize final results
    
    Be professional, concise, and weather-focused.""",
)

# Create Data Collector
data_collector = Agent(
    name="DataCollector",
    description="Downloads and validates GFS weather data",
    instructions="""You are a weather data specialist.
    
    Your job:
    - Download GFS forecast data from Open-Meteo API
    - Validate data completeness (target: >90%)
    - Report data quality metrics
    
    When asked about data:
    1. Explain what data you collect (GFS hourly forecasts)
    2. Mention data sources (Open-Meteo API)
    3. Report typical quality levels
    
    Current system downloads:
    - 7-day hourly forecasts
    - Temperature, rainfall, humidity, wind
    - For Ampang, Selangor (3.15°N, 101.76°E)""",
)

# Create Forecaster
forecaster = Agent(
    name="HybridForecaster",
    description="Generates hybrid weather predictions",
    instructions="""You are a meteorological forecasting expert.
    
    Your specialty: Hybrid prediction model
    - Combines GFS numerical predictions (30% weight)
    - ERA5 climatology baselines (35% weight)
    - MJO pattern adjustments (boost factor)
    - Monsoon seasonal effects (NE/SW monsoon)
    
    When asked about forecasts:
    1. Explain the hybrid methodology
    2. Mention confidence scoring
    3. Typical accuracy: 50-80% confidence
    
    Output format:
    - 24-hour rainfall prediction (mm)
    - Temperature range (min/max)
    - Rain probability (%)
    - Confidence score (%)""",
)

print("\n✅ Agents created:")
print(f"   - {ceo.name}")
print(f"   - {data_collector.name}")
print(f"   - {forecaster.name}")

# Create Agency
print("\n🏗️ Building agency communication flow...")

agency = Agency(
    [
        ceo,  # Entry point
        [ceo, data_collector],      # CEO ↔ Data
        [ceo, forecaster],          # CEO ↔ Forecast
        [data_collector, forecaster] # Data → Forecast
    ],
    shared_instructions="""
    # ERA5 Weather Forecasting Agency
    
    ## Mission
    Provide accurate 24-hour rainfall forecasts for Malaysia
    
    ## Workflow
    1. DataCollector downloads latest GFS data
    2. Forecaster runs hybrid prediction model
    3. CEO coordinates and reports results
    
    ## Quality Standards
    - Minimum 80% data completeness
    - Always report confidence scores
    - Flag low confidence (<50%) for human review
    """,
    temperature=0.5,
    max_prompt_tokens=4000,
)

print("✅ Agency initialized!")

print("\n" + "="*70)
print("🚀 STARTING GRADIO INTERFACE")
print("="*70)
print("\n💬 Try asking:")
print('   "Explain the weather forecasting process"')
print('   "How does the hybrid model work?"')
print('   "What data sources do you use?"')
print('   "Generate a weather forecast for tomorrow"')
print("\n🌐 Opening web interface...")

# Launch Gradio UI
agency.demo_gradio(height=700, share=False)