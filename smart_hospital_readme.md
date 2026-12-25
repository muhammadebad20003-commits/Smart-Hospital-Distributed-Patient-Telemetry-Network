# Smart Hospital Distributed Patient & Telemetry Network

This project demonstrates **Distributed Systems** concepts in Python—using **Celery** (task queues), **Pyro4** (remote objects / RMI), and **TCP Sockets**—organized under a single real-world scenario: a **Smart Hospital Distributed Patient & Telemetry Network**.

## Prerequisites

Install the required Python packages:
```bash
pip install celery Pyro4
```
*(Note: Running the Celery tasks also requires a running message broker such as RabbitMQ on `localhost`.)*

## Project Files Overview

| Module | Files | Role in Scenario |
| :--- | :--- | :--- |
| **Celery (Task Queue)** | `addTask.py`, `addTask_main.py`, `addTask_2.py`, `addTask_main_2.py` | Asynchronous background billing/dosage calculations. |
| **Pyro4 (Welcome Service)** | `pyro_server.py`, `pyro_client.py` | Central hospital reception server and patient check-in kiosk. |
| **Pyro4 (Approval Chain)** | `chainTopology.py`, `server_chain_1.py`, `server_chain_2.py`, `server_chain_3.py`, `client_chain.py` | Circular department approval chain (`Triage` -> `Lab` -> `Pharmacy` -> `Triage`). |
| **TCP Socket (Time-Sync)** | `server.py`, `client.py` | Central time-sync server for ward devices (Port `9999`). |
| **TCP Socket (File Transfer)** | `server2.py`, `client2.py`, `mytext.txt`, `received.txt` | Medical record file transfer server and ward terminal (Port `60000`). |

## How to Run Each Module

### 1. Asynchronous Tasks (Celery)
- Start the worker:
  ```bash
  celery -A addTask worker --loglevel=info
  ```
- In another terminal, dispatch a task:
  ```bash
  python addTask_main.py
  ```
*(Or use `addTask_2` / `addTask_main_2.py` for the `pyamqp` broker variant.)*

### 2. Remote Object Welcome Service (Pyro4)
1. Start the Pyro4 Name Server:
   ```bash
   pyro4-ns
   ```
2. Start the Reception Server:
   ```bash
   python pyro_server.py
   ```
3. Run the Patient Check-in Client:
   ```bash
   python pyro_client.py
   ```

### 3. Circular Department Approval Chain (Pyro4)
With `pyro4-ns` running, open separate terminals for each department server:
```bash
python server_chain_1.py
python server_chain_2.py
python server_chain_3.py
```
Then trigger the chain from the client:
```bash
python client_chain.py
```

### 4. Central Time-Sync Service (TCP Socket)
1. Start the server:
   ```bash
   python server.py
   ```
2. Run the client:
   ```bash
   python client.py
   ```

### 5. Medical Record File Transfer (TCP Socket)
Ensure `mytext.txt` is in the same folder:
1. Start the server:
   ```bash
   python server2.py
   ```
2. Run the client:
   ```bash
   python client2.py
   ```
   *(The received file is saved as `received.txt`.)*