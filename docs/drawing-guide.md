# AI-Readable System Dynamics Diagram Specification

**Version:** 1.0  
**Target:** draw.io → AI interpretation → PySD-compatible simulation

## 1. Diagram Structure

Every diagram represents a dynamic system that changes over time.

The diagram must contain:

- **Elements:** The quantities, rates, and parameters in the system.
- **Connections:** How elements influence one another.
- **Behaviour definitions:** How quantities are calculated.
- **Simulation settings:** The time period and initial conditions.

Every element must have a unique identifier and a descriptive name.

The diagram should use a predefined set of shapes and connection types.

---

## 2. Element Types

### 2.1 Stock

**Shape:** Rectangle  
**Colour:** Blue

A stock represents something that accumulates over time.

Examples:

- Population
- Employees
- Inventory
- Available budget
- Accumulated emissions

**Required properties:**

| Property      | Description                  | Example          |
| ------------- | ---------------------------- | ---------------- |
| Name          | Unique descriptive name      | Employees        |
| Initial value | Quantity at simulation start | 100              |
| Unit          | Measurement unit             | people           |
| Description   | What the stock represents    | Active employees |

**Behaviour:**

Stocks increase through inflows and decrease through outflows.

Their values are calculated automatically from connected flows.

Users should not need to write integration equations.

### 2.2 Flow

**Shape:** Thick arrow with a valve symbol  
**Colour:** Green

A flow represents the rate at which a stock increases or decreases.

Examples:

- Hiring
- Attrition
- Production
- Consumption
- Births

**Required properties:**

| Property    | Description                   | Example                 |
| ----------- | ----------------------------- | ----------------------- |
| Name        | Unique flow name              | Attrition               |
| Source      | Stock being depleted, if any  | Employees               |
| Destination | Stock being increased, if any | None                    |
| Unit        | Quantity per time             | people/month            |
| Behaviour   | How the rate is determined    | Percentage of employees |

A flow must have at least one connected stock.

Flows may originate from or terminate outside the model boundary.

A flow may connect two stocks, transferring quantities between them.

### 2.3 Auxiliary Variable

**Shape:** Circle  
**Colour:** Yellow

An auxiliary variable represents a calculated quantity that influences the system but does not accumulate.

Examples:

- Workload
- Employee satisfaction
- Market demand
- Productivity
- Average processing time

**Required properties:**

| Property    | Description                 | Example                 |
| ----------- | --------------------------- | ----------------------- |
| Name        | Unique variable name        | Workload                |
| Unit        | Measurement unit            | tasks/person            |
| Description | What it represents          | Average assigned tasks  |
| Behaviour   | Calculation or relationship | Total tasks / Employees |

Auxiliary variables can depend on stocks, parameters, or other auxiliary variables.

### 2.4 Parameter

**Shape:** Hexagon  
**Colour:** Grey

A parameter represents a configurable assumption or constant.

Examples:

- Base attrition rate
- Hiring capacity
- Maximum productivity
- Average processing time

**Required properties:**

| Property    | Description      | Example                             |
| ----------- | ---------------- | ----------------------------------- |
| Name        | Parameter name   | Base Attrition Rate                 |
| Value       | Default value    | 0.02                                |
| Unit        | Measurement unit | 1/month                             |
| Description | Meaning          | Monthly employee attrition fraction |

Parameters should be editable when running scenarios.

Parameters may also be time-varying, but this must be explicitly specified.

---

## 3. Connection Types

The diagram supports two connection types.

### 3.1 Material Flow Connection

**Appearance:** Thick solid arrow

Represents movement into or out of a stock.

Rules:

- Must involve a stock.
- Must be associated with a flow.
- Direction determines whether the stock increases or decreases.
- Flow rates must have units compatible with the connected stocks.

Examples:

- Hiring → Employees
- Employees → Attrition
- Warehouse A → Transfer → Warehouse B

The system automatically generates the stock accumulation equations.

### 3.2 Influence Connection

**Appearance:** Thin arrow  
**Colour:** Black

Represents a dependency between two elements.

An influence connection does not directly transfer quantities.

Example:

Workload → Attrition

**Required properties:**

| Property    | Description                    | Example                             |
| ----------- | ------------------------------ | ----------------------------------- |
| Source      | Influencing element            | Workload                            |
| Target      | Influenced element             | Attrition                           |
| Polarity    | Positive, negative, or unknown | Positive                            |
| Description | Explanation of influence       | Higher workload increases attrition |

**Optional properties:**

| Property          | Description                        | Example         |
| ----------------- | ---------------------------------- | --------------- |
| Delay             | Time before influence takes effect | 2 months        |
| Relationship type | Mathematical behaviour             | Linear          |
| Strength          | Coefficient or sensitivity         | 0.5             |
| Threshold         | Point where behaviour changes      | 40 tasks/person |

### Polarity

**Positive (+):** Increasing the source increases the target, all other inputs held constant.

**Negative (-):** Increasing the source decreases the target, all other inputs held constant.

**Unknown (?):** The direction has not yet been established.

Polarity does not specify the strength or exact mathematical relationship.

---

## 4. Relationship Definitions

Every calculated variable and flow must have a behaviour definition before simulation.

Users should be able to choose from predefined relationship types rather than writing equations.

### 4.1 Constant

The variable remains fixed.

Example:

Hiring = 10 people/month

### 4.2 Proportional

The target changes proportionally with its input.

Example:

Attrition = Employees × Attrition Rate

Required:

- Input variable
- Multiplier

### 4.3 Linear

The relationship follows:

Output = Base Value + Coefficient × Input

Required:

- Base value
- Coefficient
- Input variable

### 4.4 Threshold

Behaviour changes when an input crosses a specified value.

Example:

Attrition increases when workload exceeds 40 tasks per employee.

Required:

- Threshold value
- Behaviour below threshold
- Behaviour above threshold

### 4.5 Lookup Relationship

The user defines several input-output pairs.

Example:

| Workload | Satisfaction |
| -------- | ------------ |
| 10       | 0.9          |
| 20       | 0.8          |
| 30       | 0.6          |
| 40       | 0.3          |
| 50       | 0.1          |

The system interpolates between values using a declared interpolation method.

### 4.6 Delayed Relationship

The target responds after a delay.

Required:

- Input
- Delay duration
- Delay type
- Initial delayed value or history

The system should distinguish fixed delays from gradual adjustment delays.

### 4.7 Custom Relationship

Advanced users may provide an explicit mathematical expression.

AI may also suggest an expression based on a natural-language description.

Any AI-generated expression must be reviewed before being accepted as a model assumption.

---

## 5. Multiple Incoming Connections

An element may depend on multiple variables.

For example:

Attrition depends on:

- Employees
- Workload
- Employee satisfaction

The diagram must specify how these influences combine.

Supported approaches:

1. **Addition:** Effects are added together.
2. **Multiplication:** Effects multiply.
3. **Weighted combination:** Effects have different weights.
4. **Conditional logic:** Behaviour depends on conditions.
5. **Custom equation:** An explicit formula combines the inputs.

**Important:** Connection arrows alone do not define how multiple inputs combine.

The target element must contain one complete behaviour definition referencing its inputs.

AI may suggest a combination rule, but it must not silently choose one.

---

## 6. Simulation Settings

Every executable diagram must specify:

| Property           | Description                | Example            |
| ------------------ | -------------------------- | ------------------ |
| Start time         | Beginning of simulation    | 0                  |
| End time           | End of simulation          | 24                 |
| Time unit          | Simulation time unit       | months             |
| Time step          | Numerical integration step | 0.125              |
| Integration method | Numerical solver           | Euler              |
| Model description  | Purpose of simulation      | Workforce planning |

The time step must be suitable for the dynamics being modelled.

All stocks must have initial values.

Every variable must have a consistent unit.

---

## 7. Example: Workforce Model

### Elements

**Stocks**

- Employees: initial value 100 people

**Flows**

- Hiring: people/month
- Attrition: people/month

**Parameters**

- Hiring Rate: 10 people/month
- Base Attrition Rate: 0.02/month
- Workload Sensitivity: 0.5, dimensionless

**Auxiliary Variables**

- Workload: dimensionless workload index
- Attrition Multiplier: dimensionless

### Connections

| Source               | Target               | Type                | Polarity |
| -------------------- | -------------------- | ------------------- | -------- |
| Hiring               | Employees            | Inflow              | N/A      |
| Employees            | Attrition            | Influence           | Positive |
| Employees            | Attrition            | Outflow association | N/A      |
| Hiring Rate          | Hiring               | Influence           | Positive |
| Base Attrition Rate  | Attrition            | Influence           | Positive |
| Workload             | Attrition Multiplier | Influence           | Positive |
| Workload Sensitivity | Attrition Multiplier | Influence           | Positive |
| Attrition Multiplier | Attrition            | Influence           | Positive |

### Behaviour Definitions

Hiring:

Hiring = Hiring Rate

Attrition Multiplier:

Attrition Multiplier = 1 + Workload Sensitivity × Workload

Attrition:

Attrition = Employees × Base Attrition Rate × Attrition Multiplier

Employees:

Change in Employees = Hiring − Attrition

The stock equation is generated automatically.

For this example, Workload is treated as an externally specified input. It must have a value or time series before simulation.

### Simulation

- Start: 0 months
- End: 24 months
- Time step: 0.125 months
- Integration: Euler

---

## 8. Diagram Validation

Before generating executable code, the system must validate the model.

### Structural Validation

Check that:

- Every element has a unique ID.
- Every connection references valid elements.
- Every flow is connected to at least one stock.
- Every stock has an initial value.
- Every calculated variable has a behaviour definition.
- Every referenced parameter exists.
- All required simulation settings are present.

### Mathematical Validation

Check that:

- Equations reference defined variables.
- Units are dimensionally consistent.
- Equations contain no unsupported functions.
- Division by zero is handled.
- Circular dependencies without a valid dynamic resolution are detected.
- Delay definitions are complete.
- Stock-flow equations are generated correctly.

### Semantic Validation

Use AI to identify:

- Ambiguous relationships.
- Missing assumptions.
- Potentially incorrect causal directions.
- Inconsistent descriptions.
- Unreasonable parameter values.
- Possible missing feedback mechanisms.

Semantic validation should produce warnings and questions, not silently modify the model.

---

## 9. AI Interpretation Rules

The AI system must distinguish three categories of information.

### Explicit Information

Information directly specified in the diagram.

Examples:

- Initial stock values
- Connection directions
- Parameter values
- Equations

These must be preserved.

### Derived Information

Information that can be calculated unambiguously.

Example:

If Hiring is an inflow and Attrition is an outflow, the stock equation can be generated automatically.

### Missing Information

Information required for simulation but not provided.

Examples:

- Missing coefficients
- Undefined initial values
- Unknown relationship functions
- Missing units
- Unspecified delays

The AI must not treat missing information as established fact.

Instead, it should:

1. Identify the missing information.
2. Suggest reasonable alternatives.
3. Explain the implications.
4. Request user confirmation.
5. Record the accepted assumption.

---

## 10. Export Requirements

The diagram should be exported as draw.io XML.

The conversion pipeline should:

1. Parse the XML.
2. Identify elements by their explicit types and IDs.
3. Extract connections and metadata.
4. Construct a structured model representation.
5. Validate the model.
6. Use AI to resolve semantic gaps.
7. Generate executable equations.
8. Export to a PySD-compatible format.
9. Execute a test simulation.
10. Report errors and warnings.

The system should generate either:

- A Vensim `.mdl` model, or
- An XMILE model supported by PySD.

The intermediate structured representation should remain independent of the target simulation engine.

All accepted assumptions and generated equations should be retained for inspection.

---

## 11. Diagramming Conventions

To make diagrams easy to understand and interpret:

- Use consistent shapes for each element type.
- Use consistent colours.
- Give every element a meaningful name.
- Label influence arrows with polarity.
- Label delayed relationships with their delay.
- Avoid using colours alone to communicate meaning.
- Avoid crossing connections where possible.
- Group related elements visually.
- Keep mathematical details in element properties rather than cluttering the diagram.
- Do not rely on visual proximity to imply connections.

Every connection must have an explicit source and target.

Every element must have a stable identifier independent of its visible label.

**The diagram's machine-readable metadata, not its visual appearance, should be the authoritative source for model structure.**

---

## 12. Minimum Requirements for an Executable Model

A diagram is ready for simulation when:

1. All stocks have initial values and units.
2. All flows have defined equations and valid stock connections.
3. All auxiliary variables have equations or defined external inputs.
4. All parameters have values and units.
5. Every equation's dependencies are represented.
6. All delays are fully specified.
7. All units are consistent.
8. Simulation settings are complete.
9. The model passes structural and mathematical validation.
10. Any AI-generated assumptions have been explicitly accepted.

If these conditions are not satisfied, the diagram remains a conceptual model rather than an executable simulation.
