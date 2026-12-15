from tools.tavily_tool import tavily_search
from tools.flight_tool import search_flights
from backend import run_travel_agent

#res = tavily_search("Best hotels in India?")
#print(res)

#res1 = search_flights("plan 7 days trip to JAPAN from India in December 2026")
#print(res1)

#res2 = run_travel_agent("plan 2 days trip to USA from India in December 2026")
#print(res2)

user_input = input("Enter your travel request: ")
response = run_travel_agent(user_input=user_input,thread_id="test_user")

print("\n Final Itinerary:\n")
print(response["answer"])