# Call Analysis App

A Streamlit app that summarizes customer call transcripts and analyzes sentiment using the Groq API.

## Features

- Input customer call transcripts via a simple UI.
- Generate a 2–3 sentence summary of the call.
- Detect sentiment (positive, neutral, negative).
- Uses environment variables to secure API keys.

## Setup Instructions

1. Clone this repository:
   ```bash
   git clone https://github.com/yourusername/call-analysis-app.git

2. Navigate to the folder:

   cd call-analysis-app  

3. Create a .env file with your Groq API key:

   GROQ_API_KEY=your_actual_api_key_here  

4. Install dependencies:

   pip install streamlit groq python-dotenv 

5. Run the app:

   streamlit run app.py   

Notes**
 The .env file is excluded from version control for security reasons.

 The CSV file call_analysis.csv is created automatically when you run the app.
