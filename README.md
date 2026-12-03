<div align="center">

# Live Currency Converter

**A lightweight Python command-line utility for currency conversion using the ExchangeRate-API latest-rate endpoint.**

<p>
  <a href="https://github.com/Sufyan-m/Currency-Converter/stargazers">
    <img src="https://img.shields.io/github/stars/Sufyan-m/Currency-Converter?style=flat-square&color=3b82f6&labelColor=1e293b" alt="GitHub Stars" />
  </a>
  <a href="https://github.com/Sufyan-m/Currency-Converter/network/members">
    <img src="https://img.shields.io/github/forks/Sufyan-m/Currency-Converter?style=flat-square&color=3b82f6&labelColor=1e293b" alt="GitHub Forks" />
  </a>
  <a href="https://github.com/Sufyan-m/Currency-Converter/issues">
    <img src="https://img.shields.io/github/issues/Sufyan-m/Currency-Converter?style=flat-square&color=3b82f6&labelColor=1e293b" alt="GitHub Issues" />
  </a>
  <a href="https://github.com/Sufyan-m/Currency-Converter/commits">
    <img src="https://img.shields.io/github/last-commit/Sufyan-m/Currency-Converter?style=flat-square&color=3b82f6&labelColor=1e293b" alt="Last Commit" />
  </a>
  <img src="https://img.shields.io/github/repo-size/Sufyan-m/Currency-Converter?style=flat-square&color=475569&labelColor=1e293b" alt="Repository Size" />
</p>

<p>
  <img src="https://img.shields.io/badge/Python-3.x-3776AB?style=flat-square&logo=python&logoColor=white&labelColor=1e293b" alt="Python 3.x" />
  <img src="https://img.shields.io/badge/API-ExchangeRate--API-3b82f6?style=flat-square&labelColor=1e293b" alt="ExchangeRate-API Integration" />
  <img src="https://img.shields.io/badge/Open_Source-CLI-64748b?style=flat-square&labelColor=1e293b" alt="Open Source CLI" />
</p>

<p>
  <a href="#overview">Overview</a> &middot;
  <a href="#key-features">Features</a> &middot;
  <a href="#application-demo">Demo</a> &middot;
  <a href="#installation-and-quick-start">Quick Start</a> &middot;
  <a href="#supported-currencies">Currencies</a> &middot;
  <a href="#system-architecture">Architecture</a> &middot;
  <a href="#api-documentation">API</a> &middot;
  <a href="#troubleshooting">Troubleshooting</a>
</p>

</div>

---

## Overview

**Live Currency Converter** is a focused Python command-line application that converts an amount from one currency to another by querying the [ExchangeRate-API](https://www.exchangerate-api.com) open-access endpoint.

### Why It Was Built
Checking exchange rates often means opening a browser, navigating search results, and manually multiplying values. This project provides a direct terminal workflow for quick conversions while demonstrating clean HTTP API consumption and JSON parsing in Python.

### Intended Users
- **Developers and learners** looking for a straightforward example of Python `requests` integration with a RESTful JSON API.
- **Terminal users** who want a minimal script to compute currency conversions without configuring API keys or heavy dependencies.

### Current Capabilities
- Prompts for source currency, target currency, and numeric amount via standard input.
- Normalizes currency codes to uppercase automatically.
- Fetches latest exchange-rate data for the requested base currency over HTTP `GET`.
- Extracts the target rate from the JSON payload and outputs the converted value formatted to two decimal places.

---

## Key Features

The table below distinguishes between functionality currently implemented in `main.py` and planned enhancements tracked in the [Roadmap](#roadmap).

| Capability | Status | Details |
| :--- | :--- | :--- |
| **CLI Prompt Workflow** | Implemented | Interactive terminal prompts for source currency, target currency, and amount. |
| **Case Normalization** | Implemented | Converts currency inputs to uppercase via `.upper()` before querying. |
| **Open-Access Rate Lookup** | Implemented | Queries `https://open.er-api.com/v6/latest/{from_currency}` without requiring an API key. |
| **Formatted Output** | Implemented | Multiplies the input amount by the extracted rate and prints the result to 2 decimal places. |
| **Input & Error Handling** | Planned | `try-except` blocks for network failures, invalid codes, and non-numeric inputs. |
| **Multi-Conversion Loop** | Planned | Continuous session mode without restarting the script. |
| **Graphical Interface (GUI)** | Planned | Optional desktop interface using Tkinter. |

---

## Application Demo

The following examples illustrate the interactive terminal session when running `main.py`.

> **Note:** Exchange rates shown below are **illustrative examples only** and do not represent guaranteed current market or trading rates.

### Example 1: PKR to INR

```text
Convert from  : pkr
Convert to   : inr
Enter amount  : 100
Converted amount:  33.76 INR
```

### Example 2: USD to EUR

```text
Convert from  : USD
Convert to   : EUR
Enter amount  : 250
Converted amount:  227.68 EUR
```

---

## Technology Stack

| Technology | Role in Project | Badge |
| :--- | :--- | :--- |
| **Python** | Core programming language and CLI runtime | ![Python](https://img.shields.io/badge/Python-3776AB?style=flat-square&logo=python&logoColor=white) |
| **Requests** | HTTP client library used to perform `GET` requests | ![Requests](https://img.shields.io/badge/Requests-2CA5E0?style=flat-square&logo=python&logoColor=white) |
| **ExchangeRate-API** | External JSON API providing latest exchange rates | ![ExchangeRate-API](https://img.shields.io/badge/ExchangeRate--API-1e293b?style=flat-square) |
| **Git** | Distributed version control | ![Git](https://img.shields.io/badge/Git-F05032?style=flat-square&logo=git&logoColor=white) |
| **GitHub** | Source code hosting and collaboration | ![GitHub](https://img.shields.io/badge/GitHub-181717?style=flat-square&logo=github&logoColor=white) |

---

## Installation and Quick Start

### Prerequisites
- **Python 3.x** installed on your system. Download it from [python.org](https://www.python.org/downloads/) if needed (on Windows, ensure **Add Python to PATH** is checked during installation).
- **pip** (included with standard Python 3 installations).
- **An active internet connection** to reach the ExchangeRate-API endpoint.

### Setup & Execution

1. **Clone the repository:**
   ```bash
   git clone https://github.com/Sufyan-m/Currency-Converter.git
   ```

2. **Navigate into the project directory:**
   ```bash
   cd Currency-Converter
   ```

3. **Install the required dependency:**
   ```bash
   pip install requests
   ```

4. **Run the application:**
   ```bash
   python main.py
   ```

### Basic Usage Flow
1. At `Convert from  :`, enter the 3-letter source currency code (e.g., `USD` or `pkr`).
2. At `Convert to   :`, enter the 3-letter target currency code (e.g., `PKR` or `eur`).
3. At `Enter amount  :`, enter a numeric value (integer or decimal, e.g., `100` or `49.50`).
4. The script fetches the latest rate for your base currency and prints the converted total rounded to two decimal places.

---

## Supported Currencies

The application uses standard **ISO 4217** three-letter currency codes (such as `USD`, `PKR`, and `EUR`). Supported currency codes depend directly on the currencies returned in the ExchangeRate-API response for the selected base currency.

Below is a reference table of commonly used ISO 4217 currency codes:

| Code | Currency Name | Country / Region | Code | Currency Name | Country / Region |
| :---: | :--- | :--- | :---: | :--- | :--- |
| `PKR` | Pakistani Rupee | Pakistan | `CNY` | Chinese Yuan | China |
| `USD` | US Dollar | United States | `BDT` | Bangladeshi Taka | Bangladesh |
| `EUR` | Euro | Eurozone | `LKR` | Sri Lankan Rupee | Sri Lanka |
| `GBP` | British Pound | United Kingdom | `MYR` | Malaysian Ringgit | Malaysia |
| `INR` | Indian Rupee | India | `SGD` | Singapore Dollar | Singapore |
| `AED` | UAE Dirham | United Arab Emirates | `CHF` | Swiss Franc | Switzerland |
| `SAR` | Saudi Riyal | Saudi Arabia | `TRY` | Turkish Lira | Turkey |
| `CAD` | Canadian Dollar | Canada | `KRW` | South Korean Won | South Korea |
| `AUD` | Australian Dollar | Australia | `ZAR` | South African Rand | South Africa |
| `JPY` | Japanese Yen | Japan | | | |

---

## System Architecture

The application executes a linear request-response pipeline from terminal input to formatted output:

```mermaid
flowchart LR
    A["User Input\n(from, to, amount)"] --> B["Python Input Processing\n(.upper() & float())"]
    B --> C["HTTP GET Request\n(requests.get)"]
    C --> D["ExchangeRate-API\n(/v6/latest/{from_currency})"]
    D --> E["JSON Response\n(response.json())"]
    E --> F["Rate Extraction\n(data['rates'][to_currency])"]
    F --> G["Currency Calculation\n(amount * rate)"]
    G --> H["Formatted Terminal Output\n(: .2f {to_currency})"]
```

---

## API Documentation

### Provider & Endpoint
- **Provider:** [ExchangeRate-API](https://www.exchangerate-api.com) (Open Access API)
- **Endpoint Structure:**
  ```text
  GET https://open.er-api.com/v6/latest/{from_currency}
  ```
- **Path Parameter:** `{from_currency}` is the uppercase ISO 4217 base currency code provided by the user.

### Response Fields Used
The script parses the HTTP response using `response.json()` into a Python dictionary (`data`) and accesses only the `rates` mapping:

```json
{
  "rates": {
    "USD": 1,
    "EUR": 0.9107,
    "PKR": 278.50
  }
}
```

- `data["rates"]`: A dictionary mapping target ISO 4217 currency codes to their exchange rate relative to `from_currency`.
- `rate = data["rates"][to_currency]`: Extracts the numeric conversion multiplier for the target currency.

### Conversion Formula

```python
converted_amount = amount * exchange_rate
```

In plain terms, the script multiplies the user's input `amount` (denominated in the base currency) by the `exchange_rate` returned for the target currency relative to 1 unit of the base currency, then formats the product to two decimal places.

---

## Project Structure

```text
Currency-Converter/
├── main.py          # Core CLI script: input prompts, API request, calculation, and output
└── README.md        # Project documentation
```

---

## Troubleshooting

The current version automatically handles **case normalization** (`.upper()` converts lowercase currency codes like `usd` to `USD`). Other input or network errors are not yet caught by exception handlers and will surface as standard Python tracebacks.

<details>
<summary><strong>1. <code>ModuleNotFoundError: No module named 'requests'</code></strong></summary>

- **Cause:** The `requests` package is not installed in the active Python environment.
- **Resolution:** Install the dependency before running the script:
  ```bash
  pip install requests
  ```
  If you have multiple Python versions installed, use `python -m pip install requests`.

</details>

<details>
<summary><strong>2. Internet Connection Issues (<code>ConnectionError</code> / <code>Timeout</code>)</strong></summary>

- **Cause:** The machine is offline, behind a restrictive firewall, or unable to reach `open.er-api.com`.
- **Resolution:** Verify your internet connection and retry. The current implementation does not support offline mode or cached rates.

</details>

<details>
<summary><strong>3. Invalid Currency Code (<code>KeyError</code>)</strong></summary>

- **Cause:** Either `from_currency` or `to_currency` is misspelled, includes extra spaces, or is not present in the API's `rates` dictionary.
- **Resolution:** Re-run `python main.py` and enter valid 3-letter ISO 4217 codes (e.g., `USD`, `PKR`, `EUR`) without leading or trailing spaces.

</details>

<details>
<summary><strong>4. Unexpected API Responses (<code>JSONDecodeError</code> or <code>KeyError: 'rates'</code>)</strong></summary>

- **Cause:** The API returned a non-JSON payload, an error response, or rate-limit message instead of a standard rate dictionary.
- **Resolution:** Wait a moment and retry. Verify that `https://open.er-api.com/v6/latest/USD` is reachable from your network.

</details>

<details>
<summary><strong>5. Incorrect Input Values (<code>ValueError: could not convert string to float</code>)</strong></summary>

- **Cause:** A non-numeric value (such as letters, symbols, or commas like `1,000`) was entered at the `Enter amount  :` prompt.
- **Resolution:** Enter plain numeric values only (e.g., `1000` or `1000.50`).

</details>

---

## Limitations

To accurately reflect the current codebase (`main.py`), note the following constraints:

- **Requires Internet Access:** Every conversion makes a live HTTP request; there is no offline mode or local rate caching.
- **Command-Line Only:** Interaction happens exclusively through terminal `input()` and `print()` statements; there is no graphical user interface.
- **Minimal Error Handling:** Invalid currency codes, non-numeric amounts, or network interruptions will raise unhandled Python exceptions.
- **No Conversion History or Persistence:** Results are printed to the console and are not saved to a file or database.
- **Latest-Rate Endpoint Only:** Historical exchange rates and guaranteed real-time trading prices are not provided.

---

## Roadmap

Planned improvements for future iterations of this project:

- [ ] Add input validation for currency codes and numeric amounts
- [ ] Implement structured exception handling (`try-except`) for network and API errors
- [ ] Validate HTTP status codes and JSON structure before reading `data["rates"]`
- [ ] Support multiple conversions in a single session without restarting the script
- [ ] Improve terminal formatting and output presentation
- [ ] Explore historical exchange-rate lookups
- [ ] Build an optional desktop GUI using Tkinter
- [ ] Add automated unit tests

---

## Contributing

Contributions, bug reports, and learning-focused improvements are welcome. Because this is a lightweight open-source project without a formal contribution policy yet, you can follow the standard GitHub workflow:

1. **Fork** the repository on GitHub.
2. **Clone** your fork locally:
   ```bash
   git clone https://github.com/<your-username>/Currency-Converter.git
   ```
3. **Create a feature branch:**
   ```bash
   git checkout -b feature/your-improvement
   ```
4. **Make your changes** and test them locally with `python main.py`.
5. **Commit and push** your branch, then open a **Pull Request** describing what you changed and why.

---

## Credits

- Exchange-rate data is provided by **[ExchangeRate-API](https://www.exchangerate-api.com)** via its open-access `v6/latest` endpoint.

---

<div align="center">

Developed by **Sufyan** &middot; [github.com/Sufyan-m](https://github.com/Sufyan-m)

*Building practical software and learning through implementation.*

</div>
