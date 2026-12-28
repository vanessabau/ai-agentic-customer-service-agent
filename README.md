# ai-agentic-customer-service-agent
AI customer service agent with planning design pattern

Create simple inventory and transaction datasets.
Build a schema block describing the data.
Prompt the LLM to write a plan as Python code (with comments explaining each step).
Execute the code in a sandbox to obtain the answer.

This illustrates how Code as Action can outperform brittle tool chains and JSON-based planning approaches.

In the inv_utils module, we have functions like:

- create_inventory() – builds the sunglasses inventory.
- create_transactions() – builds the initial transaction log.
- seed_db() – loads both inventory and transactions into a JSON-backed store.
- build_schema_block() – generates a schema description used in the prompt.
- Helpers like get_current_balance() and next_transaction_id() – let the LLM handle consistent updates across inventory and transactions.
