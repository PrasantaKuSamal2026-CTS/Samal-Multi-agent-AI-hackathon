# Provider Search & Claims Recommendation Assistant

An AI-powered multi-agent assistant that helps healthcare claims professionals search provider information, retrieve Non-PAR pricing guidance, generate claim recommendations, and produce standardized claim notes. Built with Cognizant's Neuro-SAN multi-agent framework.

---

## Business Problem

Healthcare claims' associates often spend significant time:

- Searching provider information
- Verifying provider participation status
- Identifying PAR and NON-PAR providers
- Looking up pricing guidance
- Determining the next claim processing action
- Preparing claim review notes

The manual process can be time-consuming and may lead to inconsistent decision making.

---

## Solution

Provider Search & Claims Recommendation Assistant automates provider verification and claims recommendation through a multi-agent workflow.

The solution enables:

✅ Provider Search

✅ Provider Directory Maintenance

✅ PAR/NON-PAR Identification

✅ Pricing Guidance Retrieval

✅ Claims Recommendation Generation

✅ Standardized Claim Notes Generation

✅ Role-Based Access Control

---

## Key Features

### Standard User

Users can:

- Search Provider Directory
- View Provider Details
- Verify PAR/NON-PAR Status
- Retrieve Pricing Guidance
- Get Recommended Next Action
- Generate Claim Notes

### Admin User

Administrators can:

- Add New Providers
- Update Existing Providers
- Modify Provider Information
- Maintain Pricing Directory
- Update Reference Data
- Manage Provider Records

---

## Prerequisites

- Python 3.13
- OpenAI API Key
- Neuro-SAN Framework

---

## Setup

### 1. Clone the repository

```sh
git clone <repo-url>
cd provider-search-assistant
```

### 2. Create and activate a virtual environment

```sh
python -m venv .venv

source .venv/bin/activate        # macOS / Linux

# .venv\Scripts\activate         # Windows
```

### 3. Install dependencies

```sh
pip install -r requirements.txt
```

### 4. Configure OpenAI API Key

Create a `.env` file in the project root:

```sh
echo "OPENAI_API_KEY=sk-..." > .env
```

Or export it directly:

```sh
export OPENAI_API_KEY=sk-...
```

---

## Running the Application

### Validate Agent Configuration

```sh
python -m neuro_san.client.hocon_validator_cli backend/registries/provider_assistant.hocon
```

### Launch Streamlit Interface

```sh
streamlit run frontend/run.py
```

Open:

```text
http://localhost:8501
```

in your browser.

---

### Run Backend Directly

```sh
python backend/run.py
```

This executes a test request and returns agent responses in the terminal.

---

## Login Options

### Standard User

```text
Role : user
```

Permissions:

- Provider Search
- Provider Validation
- Pricing Lookup
- Recommendation Generation
- Notes Generation

---

### Admin User

```text
Username : admin_usr

Password : admin_usr$123
```

Permissions:

- Add Provider
- Update Provider
- Modify Provider Status
- Update Pricing Data
- Maintain Provider Directory

---

## Example Prompts

### Search Provider

```text
Search Provider John Smith
```

### Verify Provider

```text
Verify Provider Status for John Smith
```

### Retrieve Pricing Guidance

```text
Get Pricing Guidance for ZIP Code 10001
```

### Generate Recommendation

```text
What is the recommended action for NON-PAR provider John Smith?
```

### Generate Claim Notes

```text
Generate claim review notes for John Smith
```

---

## Project Structure

```text
provider-search-assistant/

├── backend/
│   ├── run.py
│   ├── registries/
│   │   ├── manifest.hocon
│   │   ├── provider_assistant.hocon
│   │   └── llm_config.hocon
│   │
│   └── coded_tools/
│       └── provider_assistant/
│           ├── provider_search.py
│           ├── provider_maintenance.py
│           ├── pricing_lookup.py
│           ├── recommendation_engine.py
│           └── notes_generator.py
│
├── frontend/
│   └── run.py
│
├── requirements.txt
├── architecture.md
├── summary.md
└── README.md
```

---

## How It Works

The backend uses a Neuro-SAN multi-agent architecture.

| Agent | Role |
|---------|---------|
| Authentication Agent | Validates user role and permissions |
| Provider Search Agent | Searches provider directory |
| Provider Maintenance Agent | Allows admin users to add or update providers |
| Pricing Lookup Agent | Retrieves pricing guidance for NON-PAR providers |
| Recommendation Agent | Determines the appropriate claim action |
| Notes Generator Agent | Generates standardized claim notes |

---

## Agent Workflow

```text
User Request
      │
      ▼
Authentication Agent
      │
      ▼
Provider Search Agent
      │
      ▼
Pricing Lookup Agent
      │
      ▼
Recommendation Agent
      │
      ▼
Notes Generator Agent
      │
      ▼
Final Response
```

---

## Sample Provider Database

| Provider | Type | Network | ZIP Code | Status |
|-----------|--------|-----------|-----------|---------|
| John Smith | Individual | NON-PAR | 10001 | Active |
| ABC Dental Group | Group | PAR | 10002 | Active |
| XYZ Medical Group | Group | NON-PAR | 10003 | Inactive |

---

## Sample Decision Rules

| Scenario | Recommendation |
|-----------|----------------|
| PAR Provider | Proceed with Standard Processing |
| NON-PAR Provider with Pricing Found | Use Retrieved Allowed Amount |
| NON-PAR Provider with Pricing Not Found | Escalate for Review |
| Inactive Provider | Hold Claim |
| Provider Not Found | Escalate to Provider Maintenance Team |

---

## Sample Claim Notes

```text
Provider verified successfully.

Provider Name:
John Smith

Provider Type:
Individual

Network Status:
NON-PAR

ZIP Code:
10001

Allowed Amount:
$150

Recommended Action:
Proceed using NON-PAR pricing guidance.
```

---

## Dependencies

| Package | Purpose |
|---------|---------|
| neuro-san | Multi-Agent Orchestration Framework |
| streamlit | Web Interface |
| python-dotenv | Environment Variable Management |
| pandas | Provider Directory Data Handling |
| openai | LLM Integration |
| aiofiles | Async File Operations |

---

## Security Notice

This project uses synthetic provider information and sample pricing data for demonstration purposes only.

No Protected Health Information (PHI), Personally Identifiable Information (PII), or client-specific pricing information is used.

---

## Business Value

This solution helps healthcare claims professionals:

- Reduce provider search time
- Improve consistency in claim review decisions
- Validate provider participation status
- Retrieve pricing guidance for NON-PAR providers
- Generate standardized claim review notes
- Improve operational efficiency and productivity

## Future Enhancements

- NPI Search
- Provider Credential Validation
- Claim Status Integration
- Benefit Verification
- Automated Escalation Workflow
- Audit Logging
- Dashboard and Reporting

---
