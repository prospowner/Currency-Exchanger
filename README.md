# Currency Converter CLI

A lightweight, interactive Command Line Interface (CLI) utility written in Python that allows users to instantly convert United States Dollars (USD) into multiple global currencies based on current exchange rates.

## Features
* **Interactive Control Flow:** Uses clear user prompts and validation logic to manage translation requests.
* **Formatted Outputs:** Leverages Python's string interpolation and floating-point formatting constraints (`:.2f`) to ensure currency readouts look clean and realistic.
* **Modular Function Design:** Built around an isolated conversion routine (`currency_converter`) to keep logic clean and easily scalable for more currencies in the future.

## Supported Conversions
* USD to EUR (Euros)
* USD to PKR (Pakistani Rupees)
* USD to GBP (British Pounds)

## How to Run
1. Ensure you have Python installed on your system.
2. Run the application script using your terminal:
   ```bash
   python converter.py
