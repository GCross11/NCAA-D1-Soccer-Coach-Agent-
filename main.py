"""Main entry point for the research assistant."""
import sys
import os # Add this
from dotenv import load_dotenv # Add this
from workflow import ResearchWorkflow

load_dotenv()
# DEBUG LINES - Add these:
print(f"--- Debugging Env ---")
print(f"Current Directory: {os.getcwd()}")
print(f"Key Found: {os.getenv('GOOGLE_API_KEY')[:5] if os.getenv('GOOGLE_API_KEY') else 'NOT FOUND'}")
print(f"CSE ID Found: {os.getenv('GOOGLE_CSE_ID') if os.getenv('GOOGLE_CSE_ID') else 'NOT FOUND'}")
print(f"---------------------")

def main():
    """Run the research assistant."""
    if len(sys.argv) > 1:
        # Command line mode
        query = " ".join(sys.argv[1:])
    else:
        # Interactive mode
        print("⚽ NCAA D1 Soccer Coaching Assistant")
        print("=" * 50)
        query = input("\nWhat is today's practice focusing on?: ").strip()
        num_facts = 4  # Fixed number of phases for the practice plan
    
    if not query:
        print("❌ Error: Please provide your ideas for today's soccer practice.")
        return
    
    try:
        print(f"\n🚀 Processing: {query}\n")
        workflow = ResearchWorkflow()
        result = workflow.run(query)
        
        print("\n" + "=" * 50)
        print("📊 RESULTS")
        print("=" * 50 + "\n")
        print(result)
        print("\n" + "=" * 50)
        
    except ValueError as e:
        print(f"❌ Configuration Error: {e}")
        print("\nPlease ensure you have set up your .env file with:")
        print("- GOOGLE_API_KEY")
        print("- GOOGLE_CSE_ID")
    except Exception as e:
        print(f"❌ Error: {e}")
        import traceback
        traceback.print_exc()


if __name__ == "__main__":
    main()

