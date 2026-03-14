# Factory Management System - SCADA/HMI Interface

This repository contains a Supervisory Control and Data Acquisition (SCADA) system integrated with a flexible factory production line simulator. It includes automation control logic programmed using CoDeSys/PLC and provides a clear supervisory Human-Machine Interface (HMI) to manage and monitor the status of conveyors, machines, warehouses, and robots on the factory floor.

## Project Requisites

- **Control System Implementation (PLC Level)**:
  - Implement control logic using CoDeSys environment.
  - Use Modbus/TCP to communicate with the simulator.
  - Address mapping available through an auto-generated CSV file (`io.csv`).

- **SCADA/HMI:**
  - Develop an intuitive graphical user interface to visualize the factory layout.
  - Real-time monitoring of conveyor status (operational, stopped).
  - Machine status monitoring (operational, tool in use, tool changes).
  - Allow operators to switch machine operation modes (Automatic, Manual, Maintenance).
  - Historical logging and display of events and alarms.

- **Manufacturing Execution System (MES):**
  - Real-time monitoring of the production orders and their current statuses.
  - Display detailed statistics (processed workpieces, time used, warehouse capacity).
  - Use OPC-UA protocol to communicate between MES and PLC layers.

- **ERP (Enterprise Resource Planning):**
  - Receive client orders via JSON files through UDP/IP (port 5666).
  - Generate Master Production Schedule (MPS) to minimize penalties and costs.
  - Plan and manage raw material purchasing and production orders.
  - Calculate total costs including raw materials, production, and depreciation.
  - Persist all ERP data using a database (PostgreSQL, MariaDB, etc.).

## Prerequisites

- **Software:**
  - Java Runtime Environment (for running the simulator).
  - CoDeSys (or compatible PLC programming environment).
  - OPC-UA server and client libraries.
  - SCADA development environment (Ignition, FactoryTalk, WinCC, etc.).
  - Database Management System (PostgreSQL or MariaDB).

- **Simulator Setup:**
  - Download and run the simulator using the provided Java program (`sfs.jar`).
  - Generate addresses for actuators and sensors by executing:
    ```bash
    java -jar sfs.jar --csv io.csv
    java -jar sfs.jar --map enderecos.txt
  ```

## Task Breakdown and Methodology

### Requirement 1: Automation Logic (PLC/CoDeSys)
- Identify actuators/sensors from `io.csv`.
- Define machine, conveyor, robot control logic.
- Handle transformations accurately based on provided specifications.

### Requirement 2: SCADA Interface
- Clearly visualize real-time factory operations.
- Allow direct manual control of machines and conveyors in manual mode.
- Record historical events and alarm management.

### Requirement 2: Supervisory and Control Interface (SCADA)
- Create visual status indicators (Operational = Green, Warning = Yellow, Error = Red).
- Historical logging of events and alarms.
- Manual override buttons for testing and emergency control.

### Requirement 3: Cloud-Based Dashboard
- Implement gateway to publish PLC data.
- Web-based monitoring dashboard (cloud hosted, e.g., Azure, AWS IoT, or similar).

### Requirement 4: MES (Manufacturing Execution System)
- Develop communication interface with ERP and PLC via OPC-UA.
- Prioritize and manage production orders to minimize costs.
- Track production statistics (operational times, tool usage, throughput).

### Requirement 5: ERP Module
- Develop UDP/IP server to accept JSON-encoded client orders.
- Generate production and purchasing plans.
- Calculate total cost per order including material, production, and depreciation.
- Provide user interface to visualize production schedules and associated costs.

### Technologies
- **PLC Programming:** Structured Text (ST) and Sequential Function Charts (SFC).
- **Communication Protocol:** Modbus/TCP for PLC-Simulator, OPC-UA between MES and PLC.
- Higher-level modules (ERP, MES) implemented using Java or Python.

### Persistence and Data Management
- Database-driven persistence (PostgreSQL/MariaDB).
- MES and ERP data recovery after shutdown.
- Continuous status tracking for accurate statistics and costing.

### Recommended Tools and Frameworks
- PLC programming: CoDeSys
- SCADA/HMI: Ignition or equivalent
- MES/ERP: Python/C#/Java
- Database: PostgreSQL
- OPC-UA Communication

## Additional Notes
- Simulation timing: 1 day simulated = 60 seconds real-time.
- Adherence to safety measures (no simultaneous conflicting actuator commands).
- Realistic scenario simulations to validate logic accuracy.

