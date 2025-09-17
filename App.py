import os
import csv
import streamlit as st
from dotenv import load_dotenv
from groq import Groq, APIError

load_dotenv()
client = Groq(api_key=os.getenv("GROQ_API_KEY"))

st.title("Call Analysis")

transcript = st.text_area("Enter transcript", height=200)

if st.button("Analyze"):
    if not transcript.strip():
        st.warning("Please enter a transcript.")
    else:
        try:
            response = client.chat.completions.create(
                model="openai/gpt-oss-20b",
                messages=[
                    {"role": "system", "content": "Summarize this call."},
                    {"role": "user", "content": transcript}
                ],
                temperature=0.5
            )
            summary = response.choices[0].message.content.strip()

            response = client.chat.completions.create(
                model="openai/gpt-oss-20b",
                messages=[
                    {"role": "system", "content": "Classify sentiment."},
                    {"role": "user", "content": transcript}
                ],
                temperature=0.0
            )
            sentiment = response.choices[0].message.content.strip().lower()

            if "positive" in sentiment:
                sentiment = "positive"
            elif "negative" in sentiment:
                sentiment = "negative"
            elif "neutral" in sentiment:
                sentiment = "neutral"

            st.subheader("Transcript")
            st.write(transcript)
            st.subheader("Summary")
            st.write(summary)
            st.subheader("Sentiment")
            st.write(sentiment.capitalize())

            file_exists = os.path.isfile("call_analysis.csv")
            with open("call_analysis.csv", mode="a", newline="", encoding="utf-8") as file:
                writer = csv.writer(file)
                if not file_exists:
                    writer.writerow(["Transcript", "Summary", "Sentiment"])
                writer.writerow([transcript, summary, sentiment])

            st.success("Analysis saved!")

        except APIError as e:
            st.error(f"API error: {e}")
        except Exception as e:
            st.error(f"Error: {e}")
