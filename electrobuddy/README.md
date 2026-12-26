# ElectroBuddy: Electronics AI Assistant (Python + Streamlit + Gemini API)



A chatbot that explains electronics and embedded concepts in simple words. It runs in the terminal and as a chat page in the browser. It sends my questions to Google's Gemini API and shows the answers.



## Features

- Terminal chat (`chatbot.py`) and browser chat page (`app.py`)

- Conversation memory: the chat history is sent with every request

- System prompt: gives the bot its personality and rules

- Error handling: empty input, no internet, wrong API key, busy server

- Clickable suggested questions on the welcome screen

- Sidebar with topics and a Clear chat button

- Loading indicator and an accuracy disclaimer



## Built with

- Python

- Streamlit, requests, python-dotenv

- Google Gemini API



## Screenshots

![Welcome screen](screenshots/1-welcome.png)

![Chat](screenshots/2-chat.png)




## How to run

1. Get a free API key from Google AI Studio (aistudio.google.com).

2. Install the libraries: `pip install -r requirements.txt`

3. Create a file named `.env` in the project folder with one line: `GEMINI_API_KEY=your-key-here`

4. Browser version: `python -m streamlit run app.py`

5. Terminal version: `python chatbot.py`



## Tests

See tests.md



## Limitations

- Answers can be wrong, so check important facts.

- It has no live internet knowledge.

- Memory is lost when the chat is cleared or the app is closed.

- It uses the free tier, so the server can sometimes be busy.



## Security

The API key is stored in `.env`, which Git ignores (see `.gitignore`). Never upload your key.



## Author

Hardik Kapratwar, 2nd-year ENTC B.Tech student.

