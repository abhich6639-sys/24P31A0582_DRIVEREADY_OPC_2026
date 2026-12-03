# Day 4 – AI Agents, Tools and Order Management

## Objective
Give an LLM access to Python functions so it can retrieve business information and perform order-related actions.

## Concepts

### 1. AI agent
An AI agent application uses a model to decide what action to take and can call tools that are made available to it.

### 2. Tool
A tool is a function exposed to an agent. In this exercise, tools calculate prices, check opening hours and save orders.

### 3. Tool calling
The model selects a tool and supplies arguments. The application executes the function and returns the result to the model. The model can then use that result in its response.

### 4. Pydantic
Pydantic defines and validates structured data. The `Order` model specifies the expected fields for a bakery order, including a valid menu item and a quantity of at least one.

### 5. Google Sheets integration
The `gspread` library connects Python to Google Sheets. The notebook creates a spreadsheet and appends customer order rows.

## Tools developed

| Tool | Purpose |
|---|---|
| `get_price` | Calculates the total price for a menu item and quantity |
| `is_open` | Checks opening hours for a day |
| `log_order` | Validates order details and appends an order to Google Sheets |

## Order fields
- Customer name
- Menu item
- Quantity
- Pickup date
- Eggless preference

## Practical work
- Install LangChain, its Groq integration and `gspread`.
- Authenticate Google account access in Colab.
- Create a Google Sheet for orders.
- Define the menu and opening hours.
- Create a Pydantic order model.
- Implement three tools.
- Create an agent with the tools.
- Test opening-hour questions, price questions and an order request.

## Expected learning outcome
Understand how an LLM agent can use functions and external services rather than only generating text.

## Important
The notebook's Google authentication and sheet creation are Colab-specific. It creates a new spreadsheet on the first run; on later runs, open the existing spreadsheet instead of creating duplicates. Only save an order after collecting the required fields and confirming the customer's intent.
