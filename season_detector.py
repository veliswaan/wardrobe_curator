from strands.tools import tool
from datetime import datetime

SEASON_MAP = {
    "southern": {(12, 1, 2): "Summer", (3, 4, 5): "Autumn", (6, 7, 8): "Winter", (9, 10, 11): "Spring"},
    "northern": {(12, 1, 2): "Winter", (3, 4, 5): "Spring", (6, 7, 8): "Summer", (9, 10, 11): "Autumn"},
}

SOUTHERN_LOCATIONS = {"South Africa", "Southern Hemisphere", "Australia", "New Zealand"}


def _get_season(month: int, hemisphere: str) -> str:
    for months, season in SEASON_MAP[hemisphere].items():
        if month in months:
            return season
    return "Unknown"


@tool
def get_current_season(location: str = "South Africa") -> str:
    """
    Determines the current season based on the date and location.

    Args:
        location: Geographic location (default: South Africa for Southern Hemisphere)

    Returns:
        The current season name and additional context
    """
    now = datetime.now()
    hemisphere = "southern" if location in SOUTHERN_LOCATIONS else "northern"
    season = _get_season(now.month, hemisphere)
    label = "Southern Hemisphere" if hemisphere == "southern" else "Northern Hemisphere"
    return f"Current season: {season} ({label}) - {now.strftime('%B %Y')}"
