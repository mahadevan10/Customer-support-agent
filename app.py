import asyncio
import os
import logging
import json
from datetime import datetime
from google.adk.runners import Runner
from google.adk.sessions import InMemorySessionService, DatabaseSessionService
from google.adk.apps.app import App, EventsCompactionConfig
from google.genai import types

from customer_support_agent.agent import root_agent

#logging.basicConfig(level=logging.INFO)

USER_ID = "default"


async def save_session_to_file(session_service, app_name, user_id, session_id, turn_count):
    """Save current session state to output.txt using InMemorySessionService"""
    try:
        # Get the session object
        session = await session_service.get_session(
            app_name=app_name,
            user_id=user_id,
            session_id=session_id
        )
        
        # Get app_state from the session
        app_state = session.app_state if hasattr(session, 'app_state') else None
        user_state = session.user_state if hasattr(session, 'user_state') else None
        
        # Access the in-memory sessions storage
        # sessions is a dict: {(app_name, user_id, session_id): session}
        sessions_key = (app_name, user_id, session_id)
        
        output = {
            "session_id": session_id,
            "user_id": user_id,
            "app_name": app_name,
            "turn_count": turn_count,
            "timestamp": datetime.now().isoformat(),
            "app_state": str(app_state) if app_state else "No app state",
            "user_state": str(user_state) if user_state else "No user state",
            "conversation": []
        }
        
        # Extract conversation history from session events
        # The session object stores events in its structure
        if hasattr(session, 'events'):
            events = session.events
            output["total_events"] = len(events)
            
            for event in events:
                if event.content and event.content.parts:
                    text = ""
                    for part in event.content.parts:
                        if hasattr(part, 'text') and part.text:
                            text += part.text
                    
                    if text:
                        output["conversation"].append({
                            "author": event.author,
                            "text": text,
                            "timestamp": event.timestamp,
                            "invocation_id": event.invocation_id
                        })
        else:
            output["total_events"] = 0
        
        # Write to file
        with open("output.txt", "w", encoding="utf-8") as f:
            f.write("=" * 80 + "\n")
            f.write(f"SESSION STATE - Turn {turn_count}\n")
            f.write(f"Saved at: {output['timestamp']}\n")
            f.write("=" * 80 + "\n\n")
            
            f.write(f"Session ID: {output['session_id']}\n")
            f.write(f"User ID: {output['user_id']}\n")
            f.write(f"App Name: {output['app_name']}\n")
            f.write(f"Total Turns: {output['turn_count']}\n")
            f.write(f"Total Events: {output['total_events']}\n\n")
            
            f.write("=" * 80 + "\n")
            f.write("SESSION STATES\n")
            f.write("=" * 80 + "\n")
            f.write(f"App State:\n{output['app_state']}\n\n")
            f.write(f"User State:\n{output['user_state']}\n\n")
            
            f.write("=" * 80 + "\n")
            f.write("CONVERSATION HISTORY\n")
            f.write("=" * 80 + "\n\n")
            
            for i, msg in enumerate(output["conversation"], 1):
                author_label = "You" if msg["author"] == "user" else "Agent"
                f.write(f"{i}. [{author_label}] (Invocation: {msg['invocation_id']})\n")
                f.write(f"{msg['text']}\n\n")
            
            # Also save as JSON for easy parsing
            f.write("=" * 80 + "\n")
            f.write("RAW JSON DATA\n")
            f.write("=" * 80 + "\n")
            f.write(json.dumps(output, indent=2, default=str))
        
        print(f"[💾 Session saved to output.txt - {output['total_events']} events]")
        
    except Exception as e:
        print(f"[❌ Error saving session: {e}]")
        import traceback
        traceback.print_exc()


async def main():
    """Runs an interactive chat session with the agent and automatic context compaction."""

    customer_support_app = App(
        name="agents",  
        root_agent=root_agent,
        events_compaction_config=EventsCompactionConfig(
            compaction_interval=3,
            overlap_size=1,
        ),
    )
    
    # Use InMemorySessionService
    session_service = InMemorySessionService()
    memory_service = InMemorySessionService()

    runner = Runner(
        app=customer_support_app,
        session_service=session_service,
        memory_service=memory_service,
    )

    session_id = "maddy-session"
    print(f"[🆔 Session ID: {session_id}]")

    try:
        session = await session_service.create_session(
            app_name=runner.app_name, user_id=USER_ID, session_id=session_id
        )
        print("[✨ New chat session created]")
    except Exception:
        session = await session_service.get_session(
            app_name=runner.app_name, user_id=USER_ID, session_id=session_id
        )
        print("[✅ Chat session restored]")

    print("--- Customer Support Agent (Context Compaction Enabled) ---")
    print("Memory optimization: Auto-compacts every 3 turns")
    print("Type 'exit', 'quit', or 'bye' to end.\n")
    
    turn_count = 0

    while True:
        user_input = input("You: ")

        if user_input.lower() in ['exit', 'quit', 'bye']:
            # Save final session state before exiting
            await save_session_to_file(
                session_service, 
                runner.app_name, 
                USER_ID, 
                session_id, 
                turn_count
            )
            print("\n[✅ Session saved. Goodbye!]")
            break

        if not user_input.strip():
            continue

        turn_count += 1

        query_content = types.Content(role="user", parts=[types.Part(text=user_input)])

        print(f"\nAgent: ", end="", flush=True)

        try:
            async for event in runner.run_async(
                user_id=USER_ID, session_id=session.id, new_message=query_content
            ):
                # Print text responses
                if event.content and event.content.parts:
                    for part in event.content.parts:
                        if hasattr(part, 'text') and part.text:
                            print(part.text, end="", flush=True)

            print("\n")
            
            # Save session after every turn
            await save_session_to_file(
                session_service, 
                runner.app_name, 
                USER_ID, 
                session_id, 
                turn_count
            )

        except Exception as e:
            print(f"\n❌ Error: {e}\n")
            import traceback
            traceback.print_exc()


if __name__ == "__main__":
    asyncio.run(main())