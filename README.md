# Deductive Dispatcher 🏭🧠

A containerized, AI-powered middleware pipeline that automatically categorizes unstructured industrial fault reports and triggers external alerts.

## 📖 Overview
The Deductive Dispatcher is an automated classification system designed to handle vague, unstructured fault reports from operators or bystanders. It ingests the raw text, uses Google Gemini AI to comprehend and categorize the issue, logs the record into a PostgreSQL database, and uses n8n to dispatch a formatted, automated alert to the appropriate team via Telegram.

## 🛠️ Architecture & Tech Stack
* **API Framework:** FastAPI (Python)
* **AI Model:** Google Gemini 2.5 Flash
* **Database Historian:** PostgreSQL
* **Automation/Routing:** n8n
* **Infrastructure:** Docker & Docker Compose

## 🚀 Getting Started

### Prerequisites
* Docker and Docker Compose installed
* An active n8n instance
* A Google Gemini API key

### Installation

1. **Clone the repository:**
   ```bash
   git clone [https://github.com/](https://github.com/)[YOUR-USERNAME]/deductive_dispatcher.git
   cd deductive_dispatcher
   ```
2. **Configure the Environment Vault:**
    Create a ```.env``` file in the root directory and add your secure credentials:
    ```bash
    POSTGRES_USER=your_db_username
    POSTGRES_PASSWORD=your_db_password
    POSTGRES_DB=your_db_name
    GOOGLE_API_KEY=your_gemini_api_key
    N8N_WEBHOOK_URL=http://n8n:5678/webhook/your-production-id
    ```
3. **Start the Factory:**
    ```bash
    docker compose up -d --build
    ```

## ⚙️ Usage
To test the system locally, open the built-in Swagger UI and send a test payload.

1. Navigate to ```http://localhost:8000/docs``` in your browser.

2. Open the ```POST /dispatch``` endpoint and click Try it out.

3. Insert the following JSON payload:
    ```JSON
    {
    "text": "there is a fire here in sector A near the fuel pipes, someone please come, quick!!"
    }
    ```
4. Click Execute. The system will process the text, log it, and trigger a Telegram alert that looks like this:
    ```
    [SAFETY]
    Urgency Level: 5
    Message: there is a fire here in sector A near the fuel pipes, someone please come, quick!!
    ```


