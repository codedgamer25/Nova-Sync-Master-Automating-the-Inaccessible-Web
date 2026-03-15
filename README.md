# Nova Act Data-to-Action Hackathon Agent

## Project Resources
- **Source Code**: [GitHub Repository](https://github.com/your-username/nova-act-hackathon) <!-- TODO: Replace with actual URL -->
- **Video Demo**: [YouTube / Demo Link](https://youtube.com/link-to-video) <!-- TODO: Replace with actual URL -->
- **Live Site**: [Amazon Nova Act Gym](https://nova.amazon.com/act/gym)

This project demonstrates a robust "Data-to-Action" agent created for the Amazon Nova Act Hackathon. It leverages the multi-step reasoning capabilities of Nova Act to completely automate a common but challenging enterprise workflow:
Extracting data from offline files (Excel), manipulating third-party portals without APIs, and synchronizing the results to a local database, all while keeping a human in the loop for critical approvals.

## The Strategy
1. **Tool Use Beyond Browser**: Combines local filesystem access with web automation.
2. **Agentic Reasoning**: Determines how to interact with the target site without hardcoded "brittle" UI selectors.
3. **Human In The Loop (HITL)**: Requests explicit consent from the user before finalizing transactions and updating databases.

## Setup

1. **Prerequisites**
   - Python 3.12+
   - Your Nova Act API Key for the hackathon.
   
2. **Environment Setup**
   Ensure you have configured your environment variables. You can copy the example:
   ```bash
   cp .env.example .env
   ```
   Add your `NOVA_ACT_API_KEY` to the `.env` file.

3. **Install Dependencies**
   It's recommended to run this within a virtual environment.
   ```bash
   pip install nova-act pandas openpyxl python-dotenv
   ```

4. **Generate Demo Data**
   Run the mock data generation script to create `data/pending_orders.xlsx`:
   ```bash
   python generate_mock_data.py
   ```

## Running the Agent

Start the main orchestrator script:
```bash
python main.py
```

### Observation and Traces
While running (if running locally natively), the Nova Act agent execution uses playwright to launch a browser in Builder Mode, allowing you to visually see its thought process and interaction with the web form. Trace logs can be reviewed directly in your AWS console (when deployed) or locally in standard output.

## Project Structure
- `main.py` - Core agent logic and loop. 
- `tools/excel_tool.py` - Handles extraction of pending orders from tabular documents.
- `tools/db_tool.py` - Manages local SQLite connection and state synchronization.
- `data/` - Holds input `.xlsx` and output `.db` database.
