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

create two small tables for the sunglasses store simulation, using TinyDB — a lightweight document-oriented database written in pure Python.
TinyDB stores data as JSON documents and is well-suited for small applications or prototypes, since it requires no server setup and allows you to query and update data easily.

The two tables are:

inventory_tbl: contains product details such as name, item ID, description, quantity in stock, and price.
transactions_tbl: starts with an opening balance and will later track purchases, returns, and adjustments.

generate these tables using helper functions in inv_utils, and then preview the first few rows below.

db, inventory_tbl, transactions_tbl = inv_utils.seed_db()

## SCHEMAS

Inventory Table (inventory_tbl)
item_id (string): Unique product identifier (e.g., SG001).
name (string): Style of sunglasses (e.g., Aviator, Round).
description (string): Text description of the product.
quantity_in_stock (int): Current stock available.
price (float): Price in USD.
Transactions Table (transactions_tbl)
transaction_id (string): Unique identifier (e.g., TXN001).
customer_name (string): Name of the customer, or OPENING_BALANCE for initial entry.
transaction_summary (string): Short description of the transaction.
transaction_amount (float): Amount of money for this transaction.
balance_after_transaction (float): Running balance after applying the transaction.
timestamp (string): ISO-8601 formatted date/time of the transaction.

## THE PLAN

Once the schema is clear, you’ll build the prompt that instructs the model to plan by writing code and then execute that code. As Andrew emphasized, the code is the plan: the model explains each step in comments, then carries it out. Your prompt below also makes the model self-decide whether the request is read-only or a state change, and it enforces safe execution (no I/O, no network, TinyDB Query only, consistent mutations).

## Generate code that is the plan.

Instead of asking the model to output a plan in JSON and running it step-by-step with many tiny tools, let’s have it write Python that encodes the whole plan (e.g., “filter this, then compute that, then update this row”). The function generate_llm_code:

Builds a live schema from inventory_tbl and transactions_tbl so the model sees real fields, types, and examples.
Formats the prompt with that schema plus the user’s question.
Calls the model to produce a plan-with-code response — typically an <execute_python>...</execute_python> block whose body contains the step-by-step logic.
Returns the full response (including the plan and the code).
We don’t execute anything in this step.
Why this pattern? Let’s leverage Python/TinyDB as a rich toolbox the model already “knows,” so it can compose multi-step solutions directly in code instead of relying on a growing set of bespoke tools. We’ll extract and run the code in a later step.

Now, you can inspect the records in each table by printing them as formatted JSON:

utils.print_html(json.dumps(inventory_tbl.all(), indent=2), title="Inventory Table")
utils.print_html(json.dumps(transactions_tbl.all(), indent=2), title="Transactions Table")
