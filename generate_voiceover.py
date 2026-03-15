import pyttsx3

script_lines = [
    "In the modern enterprise, thousands of hours are lost in the API Gap. This is where high-value data lives in legacy Excel files, but the actions needed to process them are trapped behind complex, uncooperative web portals.",
    "Traditional automation is brittle. It breaks on UI widgets like React Calendars. Our solution, Nova Sync-Master, bridges this gap using the agentic reasoning of Amazon Nova Act.",
    "Built with the Nova Act SDK, our project moves beyond simple scripting. We deployed a custom Browser Subagent to map the NextDot Gym's hidden Sci-Fi validation logic.",
    "Then, to make the AI run at lightning speed for this demo, we patched the SDK's internal wait.py polling logic and explicitly bypassed the buggy React Date-of-Birth calendar using explicit language model keyboard commands and a Stop Early extraction loop.",
    "Watch our 10x speed playback of the agent in action. It reads the messy Excel file, navigates the NextDot portal, inputs the exact text commands needed to bypass the calendar traps, and extracts the final flight price the millisecond it hits the checkout page.",
    "This is Tool Use Beyond the Browser, seamlessly integrating local filesystem data with complex web execution.",
    "But enterprise automation requires oversight. We have implemented a strict Human in the Loop pattern.",
    "The agent completes the UI workflow, but escalates to a human supervisor for final validation before any financial data is committed to our local SQLite database.",
    "This ensures complete safety and precision.",
    "Nova Sync-Master is ready for production-scale deployment on Amazon Bedrock AgentCore.",
    "We are not just automating a task; we are building the future of reliable, human-supervisable enterprise workflows. Thank you."
]

def generate_audio():
    print("Generating pristine text-to-speech audio...")
    engine = pyttsx3.init()
    
    # Set properties (optional)
    engine.setProperty('rate', 160)     # Speed of speech
    engine.setProperty('volume', 1.0)   # Volume 0-1
    
    # Try to pick a better voice (e.g., female US voice if available)
    voices = engine.getProperty('voices')
    for voice in voices:
        if "Zira" in voice.name or "Female" in voice.name:
            engine.setProperty('voice', voice.id)
            break

    full_text = " ".join(script_lines)
    
    # Save to file
    output_file = "Hackathon_Voiceover.mp3"
    engine.save_to_file(full_text, output_file)
    engine.runAndWait()
    print(f"Success! Saved audio to {output_file}")

if __name__ == "__main__":
    generate_audio()
