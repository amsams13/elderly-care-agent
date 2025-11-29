from google.adk.agents import Agent

# ---------- Tools (simple helper functions) ----------

def remind_medicine(elder_name: str) -> dict:
    """Remind the elderly person to take medicine."""
    return {
        "status": "success",
        "message": f"Reminder: {elder_name}, please take your medicine now."
    }


def remind_caregiver(caregiver_name: str, elder_name: str) -> dict:
    """Notify the caregiver that medicine was not taken."""
    return {
        "status": "success",
        "message": (
            f"Alert: {caregiver_name}, please check whether {elder_name} "
            f"has taken their medicine."
        ),
    }


def remind_doctor_visit(elder_name: str, visit_time: str) -> dict:
    """Remind about a scheduled doctor visit."""
    return {
        "status": "success",
        "message": (
            f"Doctor Visit Reminder: {elder_name} has an appointment at "
            f"{visit_time}."
        ),
    }


# --------- Agent Definition (used by ADK) ---------

FLOW_INSTRUCTION = """
You are an elderly-care nurse assistant.

Follow this daily flow:

1. Ask who the elderly person is and who the caregiver is.
2. Ask: "Has <elder> taken their medicine?"
   • If the answer is NO / not yet / unsure:
       - Call the tool `remind_medicine` with the elder's name.
       - After reminding, ask again if medicine was taken.
       - If still NO, call `remind_caregiver` to notify the caregiver.
   • If the answer is YES:
       - Acknowledge that medicine was taken and continue.
3. Ask if there is a doctor visit today.
   • If YES and a time is given, call `remind_doctor_visit`.
4. Always answer in short, clear sentences, suitable for elderly people.
"""

root_agent = Agent(
    name="elderly_care_agent",
    model="gemini-2.5-flash",
    description="Agent that follows a medicine/doctor reminder flow for elderly care.",
    instruction=FLOW_INSTRUCTION,
    tools=[remind_medicine, remind_caregiver, remind_doctor_visit],
)


# --------- Local Test (runs only with: python agent.py) ---------

def demo_flow():
    """Just a simple print demo of the tools (no LLM)."""
    elder = "Grandma"
    caregiver = "Luna"

    print("=== Demo: Elderly Care Flow (NO medicine taken) ===")
    print(remind_medicine(elder)["message"])
    print(remind_caregiver(caregiver, elder)["message"])
    print(remind_doctor_visit(elder, "5 PM")["message"])


if __name__ == "__main__":
    print("Elderly Care Agent Loaded Successfully with full flow ✅")
    demo_flow()
