from crewai import Agent

traffic_agent = Agent(
    role="Traffic Analyst",
    goal="Analyze traffic data and find trends",
    backstory="Expert in smart city traffic monitoring."
)

weather_agent = Agent(
    role="Weather Specialist",
    goal="Analyze weather data impact",
    backstory="Knows how weather affects city systems."
)

vehicle_agent = Agent(
    role="Vehicle Safety Analyst",
    goal="Assess vehicle performance",
    backstory="Ensures autonomous vehicle safety."
)
