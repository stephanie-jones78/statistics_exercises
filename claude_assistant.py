#!/usr/bin/env python3
"""
Claude CLI Assistant - A simple command-line interface for interacting with Claude AI
"""

import json
import os
import sys
from datetime import datetime

# Token tracking file
TOKEN_LOG_FILE = "token_usage.json"
PROMPT_LOG_FILE = "prompt_history.json"


def load_token_log():
    """Load existing token usage log"""
    if os.path.exists(TOKEN_LOG_FILE):
        with open(TOKEN_LOG_FILE, 'r') as f:
            return json.load(f)
    return {"total_input_tokens": 0, "total_output_tokens": 0, "sessions": []}


def save_token_log(log_data):
    """Save token usage to log file"""
    with open(TOKEN_LOG_FILE, 'w') as f:
        json.dump(log_data, f, indent=2)


def log_prompt(prompt, response_summary, tokens_used):
    """Log prompts for analysis"""
    if os.path.exists(PROMPT_LOG_FILE):
        with open(PROMPT_LOG_FILE, 'r') as f:
            logs = json.load(f)
    else:
        logs = []

    logs.append({
        "timestamp": datetime.now().isoformat(),
        "prompt": prompt,
        "response_summary": response_summary,
        "tokens": tokens_used
    })

    with open(PROMPT_LOG_FILE, 'w') as f:
        json.dump(logs, f, indent=2)


def get_greeting():
    """Return appropriate greeting based on time of day"""
    hour = datetime.now().hour
    if 5 <= hour < 12:
        return "Good morning"
    elif 12 <= hour < 17:
        return "Good afternoon"
    else:
        return "Good evening"


def check_anthropic_available():
    """Check if anthropic library is available"""
    try:
        import anthropic
        return True, anthropic
    except ImportError:
        return False, None


def call_claude_api(prompt, api_key):
    """Make API call to Claude and return response with token usage"""
    available, anthropic = check_anthropic_available()

    if not available:
        print("\n⚠️  Error: The 'anthropic' library is not installed.")
        print("Install it with: pip install anthropic")
        print("(If you don't have admin privileges, try: pip install --user anthropic)")
        sys.exit(1)

    client = anthropic.Anthropic(api_key=api_key)

    try:
        message = client.messages.create(
            model="claude-sonnet-4-5-20250929",
            max_tokens=1024,
            messages=[
                {"role": "user", "content": prompt}
            ]
        )

        return {
            "content": message.content[0].text,
            "input_tokens": message.usage.input_tokens,
            "output_tokens": message.usage.output_tokens
        }
    except Exception as e:
        print(f"\n❌ Error calling Claude API: {e}")
        sys.exit(1)


def get_weather_info(api_key):
    """Get weather information"""
    prompt = "Give me a brief, friendly weather summary for today. Since you don't have real-time data, provide general advice about checking weather and mention a fun weather fact."
    return call_claude_api(prompt, api_key)


def get_headlines(api_key):
    """Get today's headlines"""
    prompt = "Give me 3 interesting conversation starters about recent technology or science topics. Format them as brief, engaging headlines. Since you may not have today's data, focus on evergreen tech topics that are currently relevant."
    return call_claude_api(prompt, api_key)


def get_claude_feature(api_key):
    """Get Claude feature of the day with lesson"""
    prompt = "Teach me about one useful Claude API feature in a 5-minute lesson format. Include: (1) what the feature is, (2) why it's useful, (3) a simple example of how to use it. Make it practical and beginner-friendly."
    return call_claude_api(prompt, api_key)


def display_menu():
    """Display the main menu"""
    print("\n" + "="*50)
    print("How can I help you today?")
    print("="*50)
    print("1. Show me the weather")
    print("2. Show me today's top headlines")
    print("3. Give me a Claude feature of the day and quick 5 minute lesson on it")
    print("4. Let's go for all three!")
    print("5. Exit")
    print("="*50)


def main():
    """Main function to run the CLI assistant"""
    print("\n" + "🤖 " + "="*48)
    print("       Welcome to Claude CLI Assistant!")
    print("="*50 + "\n")

    # Get user's name
    name = input("What's your name? ").strip()
    if not name:
        name = "friend"

    # Greet user
    greeting = get_greeting()
    print(f"\n{greeting}, {name}! 👋\n")

    # Check for API key
    api_key = os.environ.get("ANTHROPIC_API_KEY")
    if not api_key:
        print("⚠️  No ANTHROPIC_API_KEY found in environment variables.")
        api_key = input("Please enter your Anthropic API key: ").strip()
        if not api_key:
            print("❌ API key is required to use this assistant.")
            sys.exit(1)

    # Load token log
    token_log = load_token_log()
    session_tokens = {"input": 0, "output": 0}

    while True:
        display_menu()
        choice = input("\nEnter your choice (1-5): ").strip()

        if choice == "5":
            print(f"\nGoodbye, {name}! Have a great day! 👋")
            break

        options_to_run = []
        if choice == "1":
            options_to_run = ["weather"]
        elif choice == "2":
            options_to_run = ["headlines"]
        elif choice == "3":
            options_to_run = ["feature"]
        elif choice == "4":
            options_to_run = ["weather", "headlines", "feature"]
        else:
            print("❌ Invalid choice. Please select 1-5.")
            continue

        # Execute selected options
        for option in options_to_run:
            print("\n" + "-"*50)
            if option == "weather":
                print("☀️  WEATHER INFO")
                print("-"*50)
                result = get_weather_info(api_key)
                print(result["content"])
            elif option == "headlines":
                print("📰 TODAY'S HEADLINES")
                print("-"*50)
                result = get_headlines(api_key)
                print(result["content"])
            elif option == "feature":
                print("🎓 CLAUDE FEATURE OF THE DAY")
                print("-"*50)
                result = get_claude_feature(api_key)
                print(result["content"])

            # Track tokens
            session_tokens["input"] += result["input_tokens"]
            session_tokens["output"] += result["output_tokens"]

            # Log the prompt
            log_prompt(
                prompt=f"Option: {option}",
                response_summary=result["content"][:100] + "...",
                tokens_used={"input": result["input_tokens"], "output": result["output_tokens"]}
            )

        print("\n" + "-"*50)
        print(f"📊 Tokens used this interaction: {session_tokens['input']} input, {session_tokens['output']} output")

        # Ask if they want to continue
        continue_choice = input("\nWould you like to do something else? (y/n): ").strip().lower()
        if continue_choice != 'y':
            print(f"\nGoodbye, {name}! Have a great day! 👋")
            break

    # Save session data
    token_log["total_input_tokens"] += session_tokens["input"]
    token_log["total_output_tokens"] += session_tokens["output"]
    token_log["sessions"].append({
        "timestamp": datetime.now().isoformat(),
        "user": name,
        "input_tokens": session_tokens["input"],
        "output_tokens": session_tokens["output"]
    })
    save_token_log(token_log)

    print(f"\n📊 Session Summary:")
    print(f"   Input tokens: {session_tokens['input']}")
    print(f"   Output tokens: {session_tokens['output']}")
    print(f"   Total tokens all-time: {token_log['total_input_tokens'] + token_log['total_output_tokens']}")
    print(f"\n💾 Token usage saved to {TOKEN_LOG_FILE}")
    print(f"💾 Prompt history saved to {PROMPT_LOG_FILE}\n")


if __name__ == "__main__":
    main()
