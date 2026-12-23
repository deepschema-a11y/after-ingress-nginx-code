"""choose_path.py - a first cut at the right option for one cluster."""
def choose(weeks_available, custom_snippets, ingresses, team_knows_gateway):
    if weeks_available < 4:
        return "interim: contain risk, consider vendor support or another controller"
    if custom_snippets > 10 and weeks_available < 12:
        return "stage it: simple routes to Gateway API first, snippets after"
    return "move to Gateway API"

if __name__ == "__main__":
    print(choose(3, 0, 20, False))
    print(choose(8, 25, 200, False))
    print(choose(26, 2, 60, True))
