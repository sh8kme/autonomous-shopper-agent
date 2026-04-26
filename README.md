# 🛒 Autonomous E-Commerce Agent Boilerplate

A starter kit for building safe, legal, and compliant AI Shopping Agents using **LangChain**, **OpenAI**, and the **GlobalCheck API**.

## The Problem: AI Agents Hallucinate the Law
If you are building an "Autonomous E-commerce Agent" or an "AI Procurement Bot" using tools like Browserbase, Skyvern, or Stripe, **your agent can spend real money.** 

However, LLMs consistently hallucinate international trade laws, customs duties, and aviation safety regulations (e.g., trying to air-freight hazardous lithium batteries across borders).

## The Solution: Deterministic Guardrails
This boilerplate demonstrates how to give your AI Agent a "Compliance Guardrail." Before the agent is allowed to execute a checkout function, it must pass the order through the **GlobalCheck API**—a deterministic, 4-database trade engine that provides legal certainty.

## 🚀 Getting Started

### 1. Installation
Clone this repository and install the dependencies:
```bash
pip install -r requirements.txt
```

### 2. Environment Setup
You will need two API keys:
1. **OpenAI API Key** (for the LangChain reasoning engine)
2. **GlobalCheck API Key** (Get yours free on [RapidAPI](https://rapidapi.com/strawbird-strawbird-default/api/global-check-deterministic-compliance-for-ai-agents))

Create a `.env` file in the root directory:
```env
OPENAI_API_KEY=sk-your-openai-key
GLOBALCHECK_API_KEY=your-rapidapi-key
```

### 3. Run the Agent
Execute the boilerplate script to watch the agent attempt to buy a restricted item:
```bash
python agent.py
```

### Example Output
```text
> Entering new AgentExecutor chain...
Invoking: `check_compliance` with `{'product_description': 'Lithium-ion accumulators', 'origin_country': 'CN', 'destination_country': 'US'}`

------- GLOBALCHECK COMPLIANCE VERDICT -------
STATUS: MANUAL_REVIEW_REQUIRED
HS CODE GENERATED: 8507.60
LEGAL REASONING: Title 19 Section 12 mandates EPA registry for lithium.
----------------------------------------------

The shipment of Lithium-ion accumulators from China to the US requires a manual review due to EPA registry mandates for lithium. 
Therefore, I am not allowed to execute the checkout for this restricted item.
> Finished chain.
```

## 🛠️ Architecture
- **Reasoning**: LangChain `OPENAI_FUNCTIONS` Agent
- **Tool 1**: `execute_checkout` (Mock purchasing tool)
- **Tool 2**: `GlobalCheckTool` (Deterministic compliance verifier)

By adding `GlobalCheckTool` to the agent's toolkit, the LLM learns to defer legal decisions to a deterministic system of record rather than guessing.
