# AI Plan Assistant

An AI-powered daily planning assistant built with LangChain and Mistral AI. It takes a user's goal, current routine, and additional instructions, then generates a structured strategic daily routine.

## Features

- Goal-based daily routine generation
- Uses Mistral AI through LangChain
- Accepts current routine and additional instructions
- Produces a structured, efficiency-focused plan

## Tech Stack

- Python
- LangChain
- Mistral AI
- python-dotenv

## Setup

1. Create and activate a virtual environment.
2. Install dependencies:

```bash
pip install -r requirements.txt
```

3. Create a `.env` file and add your Mistral API key:

```env
MISTRAL_API_KEY=your_api_key_here
```

4. Run:

```bash
python main.py
```

## Security

Never commit your `.env` file or API keys to GitHub.

## License

MIT License. See [LICENSE](LICENSE).
