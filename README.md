# Medidata PDFGen API POC Script

This script automates the POC for authenticating with the Medidata PDFGen service, establishing a user session with cookies, and then making an authenticated API call.

## How it Works

1.  **MAuth Header Preparation**: Generates the necessary MAuth signature for the initial request.
2.  **Browser Simulation (Playwright)**: Launches a headless browser, injects the MAuth headers, and navigates to the application's main page. This allows the server to run its own authentication flow and set necessary session cookies in the browser.
3.  **Cookie Extraction**: Scrapes the session cookies from the headless browser instance.
4.  **Final API Call (Requests)**: Uses the `requests` library to make the final, direct API call, sending both a fresh MAuth signature and the session cookies captured from the browser.
  
## Overview
The script automates the process of authenticating with the PDFGen service. It uses a two-phase approach to handle complex authentication that requires a browser session.

1. Phase 1 (Browser Simulation): A headless browser is used to navigate to the application's main page with the necessary authentication headers. This allows the server to establish a session and set the required cookies.

2. Phase 2 (Direct API Call): The script extracts the session cookies from the browser and then uses the requests library to make a direct, authenticated API call.

## Prerequisites

1. Python 3.8+
2. Your MAuth application's RSA Private Key file (.pem).
3. A requirements.txt file with the necessary Python packages.

## Setup Instructions

1. Create Your Key and Environment Files

* **`mauth_key.pem`**: Create this file and paste your entire RSA Private Key into it, including the `-----BEGIN...` and `-----END...` lines.
* **`.env`**: This file will hold your configuration variables. Create it and add the following content, filling in your specific values:

    ```env
    # Path to the MAuth private key file
    PRIVATE_KEY_PATH="mauth_key.pem"
    ```

2. Create a Virtual Environment
    It's highly recommended to run this script in an isolated Python environment. Open your terminal in the project directory and run:

    ```bash
    # Create the virtual environment
    python3 -m venv venv

    # Activate it (macOS/Linux)
    source venv/bin/activate

    # Or activate it (Windows)
    .\venv\Scripts\activate
    ```

3. Install Dependencies

    ```bash
    pip install -r requirements.txt
    ```

4. Install Playwright Browsers

    ```bash
    playwright install
    ```

5. Configure the Script

    - Add Your Private Key: Locate the private_key variable. You must replace its placeholder content with your actual, complete PEM-formatted RSA private key.
    - Update UUIDs: Ensure the various UUIDs defined at the top of the script (app_uuid, user_uuid, study_uuid, etc.) are correct for your specific use case.


## Running the Script

    Once the setup is complete, you can run the script from your terminal. Make sure your virtual environment is still active.
    ```bash
    python your_script_name.py
    # In this case api_test.py
    ```
---
