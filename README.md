# MedIntelligence
### Medicine Supply Intelligence and Shortage Prevention Platform

**Hackathon Project | PromptWars x Technical Community University**

---

## 1. About the Project

MedIntelligence is a medicine supply intelligence prototype designed to help healthcare facilities identify potential medicine shortages, reduce expiry-related wastage and improve inventory management.

A medicine shortage at one facility does not always mean that medicine is unavailable everywhere. Another facility may have sufficient or surplus inventory.

MedIntelligence analyses simulated inventory information and generates recommendations to support better resource utilisation and informed decision-making.

## 2. Problem Statement

Healthcare facilities face several challenges in managing essential medicines:

- Unexpected shortages of essential medicines.
- Limited visibility into inventory across facilities.
- Medicine wastage due to expiry.
- Delays in procurement and replenishment.
- Inefficient distribution of available stock.

The challenge is to identify potential shortages early and make better use of available resources.

## 3. Proposed Solution

MedIntelligence brings simulated medicine inventory information from multiple healthcare facilities into one interactive dashboard.

The platform uses inventory levels, daily consumption, expiry dates, incoming stock and replenishment lead times to identify potential risks and generate recommendations.

It focuses on early risk identification and decision support rather than automatic procurement or medicine transfers.

## 4. Key Features

### 4.1 Stockout Intelligence
Calculates estimated stock coverage using current inventory and daily consumption. Compares stock coverage with replenishment lead time to identify records requiring attention.

### 4.2 Medicine Expiry Intelligence
Calculates remaining shelf life and identifies expired medicines and medicines approaching expiry. The demonstration uses a 180-day warning threshold.

### 4.3 Smart Resource Redistribution
Identifies potential surplus inventory and facilities with estimated shortages. Generates possible transfer recommendations while applying a safety buffer and checking donor stock expiry.

### 4.4 Intelligent Procurement Planning
Calculates target inventory using daily consumption, replenishment lead time and a safety buffer. Estimates purchase quantities after accounting for current and incoming stock.

### 4.5 Decision Intelligence
Combines the outputs of the four inventory modules into understandable insights. It also considers proposed transfers when displaying the remaining procurement requirement, subject to transfer approval.

## 5. Example Scenario

Consider three healthcare facilities managing three essential medicines.

### Sample Inventory

| Medicine | Facility A | Facility B | Facility C |
|---|---:|---:|---:|
| Medicine X | 5 units | 100 units | 20 units |
| Medicine Y | 80 units | 10 units | 15 units |
| Medicine Z | 20 units | 15 units | 120 units |

The platform analyses inventory and consumption information.

For example:
- Facility A has 5 units of Medicine X and consumes 2 units daily, giving approximately 2.5 days of stock coverage.
- Facility B has 100 units of Medicine X, indicating potential surplus.
- The system identifies a possible transfer of 19 units of Medicine X from Facility B to Facility A.
- Facility B's Medicine Y is flagged as approaching expiry.

These recommendations demonstrate how inventory visibility and early risk identification can support better resource utilisation.

All values are simulated.

## 6. Technology Stack

- **Python** - Core programming and calculations.
- **Streamlit** - Interactive web dashboard.
- **Pandas** - Inventory data processing and analysis.
- **CSV** - Simulated inventory dataset.
- **Git and GitHub** - Version control and project repository.
- **Google Antigravity** - AI-assisted development environment.

## 7. Project Structure

```text
MedIntelligence/
|
|-- app.py
|-- data/
|   |-- sample_inventory.csv
|
|-- modules/
|   |-- __init__.py
|   |-- stockout_prediction.py
|   |-- expiry_intelligence.py
|   |-- redistribution.py
|   |-- procurement.py
|   |-- decision_intelligence.py
|
|-- tests/
|   |-- __init__.py
|   |-- test_stockout.py
|   |-- test_expiry.py
|   |-- test_redistribution.py
|   |-- test_procurement.py
|
|-- requirements.txt
|-- README.md
|-- .gitignore
```

**Note:** This is a hackathon demonstration prototype. It is not a validated healthcare inventory management system.


## 8. How to Run the Project

### Prerequisites
- Python installed.
- Git installed.
- Internet connection for installing dependencies.

### Step 1: Clone the repository

Run: git clone https://github.com/Srimathi-1414/MedIntelligence.git

Then: cd MedIntelligence

### Step 2: Install dependencies

Run: python -m pip install -r requirements.txt

### Step 3: Launch the dashboard

Run: python -m streamlit run app.py

Open the local URL displayed in the terminal, usually http://localhost:8501.

## 9. Testing

The individual intelligence modules have been tested using simulated inventory data.

Run the following commands from the project root:

- python -m tests.test_stockout
- python -m tests.test_expiry
- python -m tests.test_redistribution
- python -m tests.test_procurement

All four individual module tests passed during development.

## 10. Scope and Limitations

- The prototype uses simulated inventory data, not live healthcare inventory records.
- Stockout analysis uses current stock, daily consumption and replenishment lead time. It does not use a trained forecasting model or historical consumption dataset.
- Expiry analysis uses a configurable warning threshold.
- Redistribution recommendations are preliminary and do not implement actual route optimisation or verified transportation constraints.
- Procurement and redistribution calculations are initially performed independently. Decision Insights estimates remaining procurement needs if proposed transfers are approved.
- The platform does not execute real-world medicine transfers or purchases.
- All recommendations require verification and approval by authorised healthcare personnel.

## 11. Current Development Status

The working prototype has been implemented with:

- Five connected intelligence components.
- An interactive Streamlit dashboard.
- Simulated medicine inventory data.
- Four individually tested intelligence modules.
- Integrated decision-support recommendations.
- GitHub version control and project documentation.

## 12. Future Scope

Potential improvements include:

- Integration with real-time inventory systems.
- Historical consumption data and machine-learning forecasting.
- Transportation distance and delivery-time optimisation.
- More advanced demand prediction.
- User authentication and role-based access.
- Notifications for potential shortages and expiry risks.

## 13. Project Vision

The vision of MedIntelligence is to make essential medicine availability more predictable through better information, timely insights and smarter resource utilisation.

**Prevent shortages before they happen. Make every available resource count.**

---

**Project Repository:** https://github.com/Srimathi-1414/MedIntelligence

**Note:** This is a hackathon demonstration prototype. It is not a validated healthcare inventory management system.
