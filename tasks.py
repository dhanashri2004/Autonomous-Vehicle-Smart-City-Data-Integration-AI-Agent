from crewai import Task
from .agents import traffic_agent, weather_agent, vehicle_agent

traffic_analysis_task = Task(
    description="Analyze traffic data and summarize trends.",
    expected_output="Traffic summary",
    agent=traffic_agent
)

weather_impact_task = Task(
    description="Analyze how weather impacts traffic and safety.",
    expected_output="Weather impact summary",
    agent=weather_agent
)

vehicle_safety_task = Task(
    description="Evaluate vehicle safety and produce recommendations.",
    expected_output="Vehicle safety summary",
    agent=vehicle_agent
)
