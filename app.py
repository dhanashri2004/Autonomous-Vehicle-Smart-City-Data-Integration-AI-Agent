from dotenv import load_dotenv
load_dotenv()
from crewai import Agent, Task, Crew

def run(traffic_data, weather_data, vehicle_data):

    traffic_agent = Agent(
        role="Traffic Analyst",
        goal="Analyze traffic patterns",
        backstory="Expert in interpreting traffic system data.",
        verbose=True,
    )

    weather_agent = Agent(
        role="Weather Analyst",
        goal="Analyze weather conditions",
        backstory="Understands weather patterns and impacts on transport.",
        verbose=True,
    )

    vehicle_agent = Agent(
        role="Vehicle Systems Analyst",
        goal="Analyze AV internal vehicle data",
        backstory="Knows everything about autonomous vehicle diagnostics.",
        verbose=True,
    )

    # Tasks — v1 requires expected_output
    traffic_task = Task(
        description="Analyze traffic data and summarize key trends.\n\nData:\n" + traffic_data,
        agent=traffic_agent,
        expected_output="A clear summary of major traffic trends and problems."
    )

    weather_task = Task(
        description="Analyze weather data and describe possible impacts.\n\nData:\n" + weather_data,
        agent=weather_agent,
        expected_output="Weather summary plus predicted impacts on AV behavior."
    )

    vehicle_task = Task(
        description="Analyze vehicle system logs for abnormalities.\n\nData:\n" + vehicle_data,
        agent=vehicle_agent,
        expected_output="A diagnostic summary of possible issues and vehicle health."
    )

    crew = Crew(
        agents=[traffic_agent, weather_agent, vehicle_agent],
        tasks=[traffic_task, weather_task, vehicle_task],
        verbose=True
    )

    # IMPORTANT: CrewAI v1 uses kickoff()
    return crew.kickoff()
