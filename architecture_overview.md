# Nova Sync-Master Architecture Overview

Nova Sync-Master is an agentic workflow designed to bridge the "API Gap" by automating data extraction from local files and processing them through complex web portals using Amazon Nova Act.

## System Workflow

```mermaid
graph TD
    subgraph "Data Source"
        A["pending_orders.xlsx"]
    end

    subgraph "Agentic Core (main.py)"
        B["Nova Act Agent"]
        C["Browser Subagent"]
    end

    subgraph "External Systems"
        D["Amazon Nova Act Gym / NextDot Portal"]
    end

    subgraph "Human-in-the-Loop (tools/db_tool.py)"
        E["[HITL REQUIRED] Prompt"]
    end

    subgraph "Persistence"
        F["travel.db (SQLite)"]
    end

    A --> B
    B --> C
    C --> D
    D -- "Extracted Price" --> B
    B -- "Confirmation Data" --> E
    E -- "Approved" --> F
```

## Component Breakdown

### 1. Excel Layer (`data/pending_orders.xlsx`)
- **File**: `data/pending_orders.xlsx`
- **Tool**: `tools/excel_tool.py`
- **Purpose**: Acts as the primary source of truth for legacy data. The agent reads pending orders to determine the next actions.

### 2. Agent Layer (`main.py`)
- **Orchestrator**: `main.py`
- **Engine**: Amazon Nova Act
- **Purpose**: The agent interprets the task, navigates the web portal, and uses reasoning to bypass UI traps (like React calendars) that traditional RPA often fails on.

### 3. HITL Layer (`tools/db_tool.py`)
- **Mechanism**: Terminal interrupt `input()` prompt.
- **Purpose**: Ensures that no data is committed to the database without explicit human approval. This is a critical security and precision step for enterprise workflows.

### 4. Storage Layer (`data/travel.db`)
- **Technology**: SQLite
- **Purpose**: Stores the final, validated results of the automated process, providing a structured record of all processed requests.
