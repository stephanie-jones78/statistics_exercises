# Claude CLI Assistant 🤖

A simple command-line assistant that uses the Claude API to provide weather info, headlines, and Claude feature lessons.

## Features

- **Time-aware greetings**: Automatically greets you with "Good morning/afternoon/evening" based on the time of day
- **Interactive menu**: Choose from multiple options or get all three at once
- **Token usage tracking**: Automatically tracks and logs all API token usage
- **Prompt history**: Maintains a log of all prompts for analysis
- **Minimal dependencies**: Uses only Python standard library plus the Anthropic SDK

## Prerequisites

- Python 3.6 or higher
- An Anthropic API key ([Get one here](https://console.anthropic.com/))
- The `anthropic` Python library

## Installation

### Step 1: Get Your API Key

1. Go to [https://console.anthropic.com/](https://console.anthropic.com/)
2. Sign up or log in
3. Navigate to API Keys section
4. Create a new API key and copy it

### Step 2: Install the Anthropic Library

**If you have admin privileges:**
```bash
pip install anthropic
```

**If you DON'T have admin privileges:**
```bash
pip install --user anthropic
```

### Step 3: Set Your API Key

**Option A: Set as environment variable (recommended)**

On Linux/Mac:
```bash
export ANTHROPIC_API_KEY='your-api-key-here'
```

On Windows (Command Prompt):
```cmd
set ANTHROPIC_API_KEY=your-api-key-here
```

On Windows (PowerShell):
```powershell
$env:ANTHROPIC_API_KEY='your-api-key-here'
```

**Option B: Enter when prompted**
The script will ask for your API key if it's not found in environment variables.

## Usage

### Running the Script

```bash
python claude_assistant.py
```

Or make it executable (Linux/Mac):
```bash
chmod +x claude_assistant.py
./claude_assistant.py
```

### What to Expect

1. **Enter your name**: The assistant will ask for your name
2. **Receive a greeting**: Get a personalized time-appropriate greeting
3. **Choose an option**:
   - (1) Show me the weather
   - (2) Show me today's top headlines
   - (3) Give me a Claude feature of the day and quick 5 minute lesson on it
   - (4) Let's go for all three!
   - (5) Exit

4. **View results**: See the AI-generated responses
5. **Track usage**: Token usage is displayed after each interaction

### Example Session

```
🤖 ================================================
       Welcome to Claude CLI Assistant!
==================================================

What's your name? Sarah

Good morning, Sarah! 👋

==================================================
How can I help you today?
==================================================
1. Show me the weather
2. Show me today's top headlines
3. Give me a Claude feature of the day and quick 5 minute lesson on it
4. Let's go for all three!
5. Exit
==================================================

Enter your choice (1-5): 4

[Results displayed here...]

📊 Tokens used this interaction: 245 input, 512 output

Would you like to do something else? (y/n): n

Goodbye, Sarah! Have a great day! 👋

📊 Session Summary:
   Input tokens: 245
   Output tokens: 512
   Total tokens all-time: 757

💾 Token usage saved to token_usage.json
💾 Prompt history saved to prompt_history.json
```

## Token Tracking

The script automatically tracks token usage in two files:

### `token_usage.json`
Contains cumulative token usage across all sessions:
```json
{
  "total_input_tokens": 1250,
  "total_output_tokens": 2840,
  "sessions": [
    {
      "timestamp": "2026-01-15T10:30:00",
      "user": "Sarah",
      "input_tokens": 245,
      "output_tokens": 512
    }
  ]
}
```

### `prompt_history.json`
Logs all prompts sent to the API:
```json
[
  {
    "timestamp": "2026-01-15T10:30:00",
    "prompt": "Option: weather",
    "response_summary": "Here's today's weather info...",
    "tokens": {
      "input": 82,
      "output": 156
    }
  }
]
```

## Troubleshooting

### "ModuleNotFoundError: No module named 'anthropic'"

**Solution**: Install the anthropic library
```bash
pip install --user anthropic
```

### "No ANTHROPIC_API_KEY found"

**Solution**: Either set the environment variable or enter your key when prompted

### "Permission denied" when running the script

**Solution**: Make the script executable
```bash
chmod +x claude_assistant.py
```

Or run it with Python:
```bash
python claude_assistant.py
```

### Import errors on restricted systems

**Solution**: Use `--user` flag for pip install, which installs to your user directory:
```bash
pip install --user anthropic
```

## Cost Considerations

- Claude Sonnet 4.5 pricing (as of Jan 2026):
  - Input: $3 per million tokens
  - Output: $15 per million tokens

- Typical session usage: 200-600 tokens total
- Estimated cost per session: $0.01-$0.03

Check `token_usage.json` regularly to monitor your usage.

## Files Generated

- `token_usage.json` - Cumulative token usage tracking
- `prompt_history.json` - Log of all prompts and responses
- `prompt_feedback.md` - Analysis and tips for better prompts (generated separately)

## Next Steps

See `automation_suggestions.md` for ideas on how to automate and enhance this assistant for non-technical users.

## Support

For issues or questions:
- Check the Anthropic documentation: [https://docs.anthropic.com/](https://docs.anthropic.com/)
- Review the troubleshooting section above
- Check that your API key is valid and has available credits

## License

Free to use and modify for personal or commercial purposes.
