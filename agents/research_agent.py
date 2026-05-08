def get_trends(niche):
    mock_trends = {
        "AI": [
            "AI tools replacing jobs",
            "Best free AI tools",
            "Hidden ChatGPT tricks"
        ],
        "Fitness": [
            "Morning workout mistakes",
            "Fast fat loss tips"
        ]
    }

    return mock_trends.get(niche, ["viral topic"])