# Nebula Agent (CLI Chatbot)

This repository contains my first iteration of a terminal-based AI agent. It is a foundational step in my journey toward building autonomous AI systems. 

## Tech Stack
*   **Language:** Python
*   **Libraries:** OpenAI Python SDK (using OpenRouter for free model access)
*   **Concepts:** API integration, while loops, lists, dictionaries, state management.

## Current Features
*   **Conversation Memory:** Unlike a basic chatbot, this agent stores the history of the conversation in a list of dictionaries (`{"role": "user", "content": ...}`).
*   **Context Awareness:** If you tell the agent your name, it will remember it for the rest of the session.
*   **Graceful Exit:** Typing "exit" or "quit" breaks the loop cleanly.

## What I Learned
This project taught me how to interact with LLM APIs. I learned how to format prompts using the `system`, `user`, and `assistant` roles. I also learned how to manage state by appending the agent's responses back into the message history before sending the next prompt.

## Future Roadmap (V2)
*   [ ] Implement tools (e.g., web search, calculator).
*   [ ] Add a system prompt to give the agent a specific personality.
*   [ ] Upgrade to a more powerful model (when I have API credits).

*Note: For obvious reasons I chose not to share my API_KEY here.
