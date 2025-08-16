# Candidate Calling Bot

A Flask-based system that reads candidate details from Google Sheets and makes automated voice calls using Twilio.

## Features

- Integration with **Google Sheets** for candidate data management
- **Automated voice calls** using Twilio
- **Web interface** to view candidates and initiate calls
- **Status tracking** for each candidate in Google Sheets
- **Ngrok integration** for exposing the local server to the internet (Twilio webhook support)
- **Voice recordings** storage and management

## Project Structure

```
candidate-calling-bot/
├── app.py                     # Entry point — python app.py
├── config.py                  # All environment variables, read once
├── requirements.txt
├── .env.example                 # Copy to candidate_calling_bot.env and fill in
├── .gitignore
├── credentials.json             # Your Google service account key (not committed)
├── candidate_calling_bot.env    # Your real secrets (not committed)
│
├── src/
│   ├── app_factory.py           # create_app() — builds and configures Flask
│   ├── constants.py              # QUESTIONS list
│   ├── extensions.py             # Shared service singletons (Sheets, Twilio)
│   ├── services/
│   │   ├── sheets_service.py     # Google Sheets read/write
│   │   └── twilio_service.py     # Outbound call placement
│   └── routes/
│       ├── dashboard.py          # GET  /            — candidate list page
│       ├── calls.py              # POST /start_call   — trigger outbound calls
│       │                         # POST /call_status  — Twilio status webhook
│       └── voice.py              # GET/POST /voice    — start of the IVR call
│                                  # POST /gather        — per-question answer capture
│
├── templates/
│   └── candidates.html           # Dashboard UI
│
```

**Why this layout:**
- `config.py` is the only place reading `os.getenv()` — nothing else touches env vars directly.
- `src/services/` holds all external integrations (Sheets, Twilio) as small, testable classes with no Flask dependency.
- `src/routes/` splits what used to be one flat `app1.py` into three blueprints by responsibility: dashboard, outbound calling, and the live IVR call flow.
- `src/extensions.py` creates each service once and shares it across blueprints, instead of re-authenticating per request.

This is a pure reorganization — the behavior, routes, and features are identical to the original single-file version.

## Prerequisites

1. Python 3.8 or higher
2. Google Cloud Platform account with Sheets API enabled
3. Twilio account with voice capabilities
4. Ngrok account (for public URL tunneling)
5. A Google Sheet with the following columns:
   - Candidate ID
   - Name
   - Phone
   - JD Link
   - Status

## Setup

1. **Clone the repository**
    ```bash
    git clone <repository-url>
    cd candidate-calling-bot
    ```

2. **Create and activate a virtual environment**
    ```bash
    python -m venv venv
    venv\Scripts\activate      # Windows
    source venv/bin/activate   # Mac/Linux
    ```

3. **Install dependencies**
    ```bash
    pip install -r requirements.txt
    ```

4. **Set up environment variables**
    ```bash
    cp .env.example candidate_calling_bot.env
    ```
    Then fill in `candidate_calling_bot.env` with your real Google Sheets and Twilio credentials.

5. **Set up Google Sheets API**
    - Go to Google Cloud Console
    - Enable **Google Sheets API**
    - Create credentials (OAuth 2.0 or Service Account)
    - Download the credentials file as `credentials.json` and place it in the project root
    - Share your Google Sheet with the service account's email

6. **Run Ngrok**
    ```bash
    ngrok http 5000
    ```
    Copy the HTTPS URL from the Ngrok terminal and update `NGROK_URL` in your env file.

## Usage

1. **Run the Flask app**
    ```bash
    python app.py
    ```

2. Open your browser and go to:
    ```
    http://localhost:5000
    ```

3. View the candidates listed from Google Sheets
4. Select candidates and start calling
5. The call status will be updated in Google Sheets

## Troubleshooting

- **Calls not working** → Check Twilio credentials, phone format (E.164), and Ngrok URL in your env file
- **Data not loading** → Verify Google Sheets API credentials and spreadsheet ID
- **Website not opening** → Ensure Flask server is running and accessible

## License

This project is licensed under the MIT License.
