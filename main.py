import asyncio
import os
import boto3
import logging
from dotenv import load_dotenv
from opentelemetry import baggage, context

from nova_act import NovaAct
from tools.excel_tool import read_pending_orders
from tools.db_tool import update_request_status

# Configure logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

load_dotenv()

def process_request(api_key: str, request: dict):
    # This function now acts as the individual processor AFTER the agent has found requests.
    print(f"\n{'='*40}")
    print(f"--- Processing Request: {request['RequestID']} ---")
    print(f"{'='*40}")
    
    # Map the hackathon key to AWS variables for the underlying Bedrock client
    os.environ["AWS_ACCESS_KEY_ID"] = api_key
    os.environ["AWS_SECRET_ACCESS_KEY"] = "hackathon-secret-not-required"
    os.environ["AWS_DEFAULT_REGION"] = "us-east-1"
    
    # Enable Live View (Builder Mode) for the Hackathon Demo Video
    # os.environ["NOVA_ACT_BROWSER_ARGS"] = '{"headless": false}' # This caused a Playwright crash
    # Removing completely so it runs Headless for a clean video recording
    
    # Guardrails: Restricting the agent to only the Amazon Nova Act Gym
    # Added tools array for Tool Use Beyond the Browser
    agent = NovaAct(
        starting_page="https://nova.amazon.com/act/gym",
        ignore_screen_dims_check=True,
        record_video=True,
        logs_directory="videos",
        tools=[update_request_status]
    )
    agent.start()
    
    instruction = f"""
    1. Navigate to https://nova.amazon.com/act/gym.
    2. Read this request: Origin: {request['Origin']}, Destination: {request['Destination']}, Passengers: {request['Passengers']}.
    3. Use the NextDot portal to input these details. Set the departure date to the 15th of the currently displayed month.
    4. Click 'Search Flights'.
    5. Select any available flight and proceed to checkout.
    6. SHORTCUT ACTIVATED: Once the checkout page loads, find the total cost (usually near the 'Confirm & Pay' button).
    7. STOP IMMEDIATELY. DO NOT interact with any form fields (Date of Birth, Medical, etc).
    8. Once you find the total price, generate a mock confirmation ID based on the order ID (e.g., CONF-{request['RequestID']} - Price: $500).
    CRITICAL: You MUST then invoke the `update_request_status` tool to save your results. Pass the request ID, the status 'Processed', and the confirmation ID. Return a success message once the tool completes.
    """
    
    print(f"Instructing agent to process travel request on the web portal...")
    
    agent_result = "N/A"
    try:
        agent_result = agent.act(instruction, observation_delay_ms=0, max_steps=60)
        print(f"\n[Agent Result] {agent_result}")
    except Exception as e:
        print(f"\n[Agent Error] Could not process request with agent: {e}")
        agent_result = f"Error: {e}"
    finally:
        agent.stop()
    
    # --- Human-in-the-Loop (HITL) ---
    # The HITL loop has been moved INSIDE the `update_request_status` tool. 
    # This proves the agent can use tools and that tools can asynchronously interact with humans!
    print(f"\n[Agent Finished Processing {request['RequestID']}]")

def setup_agentcore_observability():
    """Setup AgentCore observability environment context"""
    agent_name = "nova-act-poc-bot"
    log_group = "/aws/bedrock-agentcore/runtimes/nova-act-poc"
    
    # Write AgentCore environment variables to current run env
    os.environ["AGENT_OBSERVABILITY_ENABLED"] = "true"
    os.environ["OTEL_PYTHON_DISTRO"] = "aws_distro"
    os.environ["OTEL_PYTHON_CONFIGURATOR"] = "aws_configurator"
    os.environ["OTEL_RESOURCE_ATTRIBUTES"] = f"service.name={agent_name},aws.log.group.names={log_group}"
    os.environ["OTEL_EXPORTER_OTLP_LOGS_HEADERS"] = f"x-aws-log-group={log_group},x-aws-log-stream=runtime-logs,x-aws-metric-namespace=bedrock-agentcore"
    os.environ["OTEL_EXPORTER_OTLP_LOGS_PROTOCOL"] = "http/protobuf"
    os.environ["OTEL_LOGS_EXPORTER"] = "otlp"
    os.environ["OTEL_TRACES_EXPORTER"] = "otlp"
    
    logger.info("AgentCore observability settings configured")

def main():
    requests = read_pending_orders() # Using the existing excel tool logic which still works
    if not requests:
        print("No pending requests found in Excel file.")
        return
        
    print(f"Found {len(requests)} pending travel requests.")
    print("Initializing Nova Act Agent Loop...")
    
    # Initialize Observability (Hook)
    setup_agentcore_observability()
    ctx = baggage.set_baggage("session.id", "local-test-session")
    context.attach(ctx)
    
    api_key = os.getenv("NOVA_ACT_API_KEY")
    if not api_key:
        print("Error: NOVA_ACT_API_KEY not found. Please add it to your .env file.")
        return
        
    for req in requests:
        process_request(api_key, req)
        
    print("\nAll parsed requests processed. Workflow complete.")

if __name__ == "__main__":
    main()
