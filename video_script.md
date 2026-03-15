# Nova-Sync Master: Hackathon Video Script

**Total Run Time:** 2:30 – 3:00 Minutes

## 1. The Hook: The "API Gap" (0:00 - 0:40)
**Visual:** Screen recording of the messy Excel file (`pending_orders.xlsx`) showing Sci-Fi Origin/Destination requests, next to the Amazon NextDot Gym travel portal.

**Audio:** "In the modern enterprise, thousands of hours are lost in the 'API Gap.' This is where high-value data lives in legacy Excel files, but the actions needed to process them are trapped behind complex, uncooperative web portals. Traditional automation is brittle—it breaks on UI widgets like React Calendars. Our solution, Nova Sync-Master, bridges this gap using the agentic reasoning of Amazon Nova Act."

## 2. Technical Deep-Dive: Under-the-Hood Optimizations (0:40 - 1:20)
**Visual:** Quick montage of `main.py` and the patched SDK `wait.py` showing the speed-ups.

**Audio:** "Built with the Nova Act SDK, our project moves beyond simple scripting. We deployed a custom Browser Subagent to map the NextDot Gym's hidden Sci-Fi validation logic. Then, to make the AI run at lightning speed for this demo, we patched the SDK's internal `wait.py` polling logic and explicitly bypassed the buggy React Date-of-Birth calendar using explicit LLM keyboard commands and a 'Stop Early' extraction loop."

## 3. The Live Demo: Data-to-Action in Real-Time (1:20 - 2:10)
**Visual:** Play the 10x sped-up `.webm` video recording from your `videos/` folder. Show the agent flying from the San Francisco AGI Lab to Proxima Centauri b.

**Audio:** "Watch our 10x-speed playback of the agent in action. It reads the messy Excel file, navigates the NextDot portal, inputs the exact text commands needed to bypass the calendar traps, and extracts the final flight price the millisecond it hits the checkout page. This is Tool Use Beyond the Browser—seamlessly integrating local filesystem data with complex web execution."

## 4. The "Winning" Feature: Human-in-the-Loop (2:10 - 2:40)
**Visual:** Show your terminal pausing at the `[HITL REQUIRED]` prompt. Type 'y', and then show the final update in your `travel.db` SQLite database.

**Audio:** "But enterprise automation requires oversight. We’ve implemented a strict Human-in-the-Loop (HITL) pattern. The agent completes the UI workflow, but escalates to a human supervisor for final validation before any financial data is committed to our local SQLite database. This ensures complete safety and precision."

## 5. Closing: Scale and Impact (2:40 - End)
**Visual:** A final graphic showing the project architecture (Excel → Nova Act → Human-in-the-Loop → SQLite).

**Audio:** "Nova Sync-Master is ready for production-scale deployment on Amazon Bedrock AgentCore. We’re not just automating a task; we’re building the future of reliable, human-supervisable enterprise workflows. Thank you."

---

## Technical Tips for the Judges:

1. **The SDK Hack:** Make sure to mention that you went *into the Nova Act source code* to change the polling intervals for a flawless video output. Judges love developers who aren't afraid to open up the hood!
2. **The "Stop Early" Loop:** Mention that your prompt engineering specifically told the AI to stop executing the second it saw the price, bypassing 10 unnecessary steps.
3. **Enterprise Safety:** Remind them that your script never commits a database write without passing the HITL terminal prompt first.
