from agents.research_agent import get_trends
from agents.script_agent import generate_script
from agents.caption_agent import generate_caption
from database import save_script


def run_pipeline():
    niche = "AI"

    print("Fetching trends...")

    trends = get_trends(niche)

    for topic in trends:
        print(f"\nGenerating script for: {topic}")

        script = generate_script(topic, niche)

        caption = generate_caption(script)

        hook = script.split("\n")[0]

        save_script(
            niche=niche,
            topic=topic,
            hook=hook,
            script=script,
            caption=caption
        )

        print("\n========================")
        print("HOOK:")
        print(hook)
        print("\nSCRIPT:")
        print(script)
        print("\nCAPTION:")
        print(caption)
        print("========================")


if __name__ == "__main__":
    run_pipeline()