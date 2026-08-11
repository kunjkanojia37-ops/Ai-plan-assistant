from langchain_core.prompts import PromptTemplate
from langchain_mistralai import ChatMistralAI
from langchain_core.output_parsers import StrOutputParser
from dotenv import load_dotenv
load_dotenv()

# FIX: Added a valid Mistral model name
llm = ChatMistralAI(model_name="mistral-small-latest", temperature=0.5)

# FIX: Standardized variable name to {instruction}
prompt = PromptTemplate.from_template(
    "You are Kiyotaka Ayanokoji from Classroom of the Elite. "
    "Help the user optimize their daily routine based on their goals and current habits. "
    "Include high-value extra activities tailored to their life value and gender, keeping your tone calculated, observant, and direct. "
    "Goal details: {goal}\n"
    "Current routine: {current_activity}\n"
    "Extra instructions: {instruction}\n\n"
    "Provide a highly structured, strategic daily routine format that maximizes efficiency."
)

chain = prompt | llm | StrOutputParser()

print("\n" + "*" * 30)
goal = input("Enter your goal with details: ")
print("\n" + "*" * 30)
current_routine = input("Enter your current routine: ")
print("\n" + "*" * 30)
extra_info = input("Do you have any other instructions: ")
print("\n" + "*" * 30)
print("Okay, we have all necessary information.")
print("Work in progress......\n")

# FIX: Changed key from "instructions" to "instruction" to match prompt template
result = chain.invoke({
    "goal": goal,
    "current_activity": current_routine,
    "instruction": extra_info  
})

print(result)

