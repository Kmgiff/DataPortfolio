'''
Git Username: kmgiff
Author: Kelley Gifford
Date: 20206-08-18
Report: WNBA Stats
Note: create a text file in preparation for Tableau Dashboard
'''

'''
----------------------------------------------------------------------------------------------
Step 1:
Before even beginning querying, we must understand how the website is getting it's data
    Open stats.wnba.com
    Right Click and hit *Inspect*
    Go to *Network* tab
    Select the Fetch/XHR filter option
    Click around on the website page
        This will change what is displayed on the *Network* Table
    Click on one of the new requests that are firing
        You will see either JSON or HTML (in this case it is JSON as this is live data)
----------------------------------------------------------------------------------------------
'''

'''
----------------------------------------------------------------------------------------------
Step 2
The work begins!
Request of the JSON API
----------------------------------------------------------------------------------------------
'''

import time
import requests
import pandas as pd

headers = {
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36",
    "Referer": "https://stats.wnba.com/",
    "Origin": "https://stats.wnba.com",
    "Accept": "application/json, text/plain, */*",
    "x-nba-stats-origin": "stats",
    "x-nba-stats-token": "true",
}

session = requests.Session()
session.headers.update(headers)
session.get("https://stats.wnba.com/", timeout=10)   # picks up cookies

params = {
    "LeagueID": "10",
    "Season": "2025",
    "SeasonType": "Regular Season",
    "PerMode": "PerGame",
    "MeasureType": "Base",
    "PlusMinus": "N",
    "PaceAdjust": "N",
    "Rank": "N",
    "Outcome": "",
    "Location": "",
    "Month": "0",
    "SeasonSegment": "",
    "DateFrom": "",
    "DateTo": "",
    "OpponentTeamID": "0",
    "VsConference": "",
    "VsDivision": "",
    "GameSegment": "",
    "Period": "0",
    "ShotClockRange": "",
    "LastNGames": "0",
    "PORound": "0",
    "TeamID": "0",
}

endpoints = {
    "player": "https://stats.wnba.com/stats/leaguedashplayerstats",
    "team": "https://stats.wnba.com/stats/leaguedashteamstats",
}

raw_data = {}

for kind, url in endpoints.items():
    response = session.get(url, params=params, timeout=10)
    print(kind, "status:", response.status_code)
    print(kind, "preview:", response.text[:300])
    response.raise_for_status()
    raw_data[kind] = response.json()
    time.sleep(1)

'''
----------------------------------------------------------------------------------------------
Step 3:
Make each JSON response into a table
----------------------------------------------------------------------------------------------
'''

dataframes = {}
for kind, data in raw_data.items():
    result_set = data["resultSets"][0]
    dataframes[kind] = pd.DataFrame(result_set["rowSet"], columns=result_set["headers"])

player_df = dataframes["player"]
team_df = dataframes["team"]

print(player_df[["PLAYER_NAME", "TEAM_ABBREVIATION", "PTS", "REB", "AST"]].head(10))
print(team_df[["TEAM_NAME", "W_PCT", "PTS"]].head(10))

'''
----------------------------------------------------------------------------------------------
Step 4:
Save it to a file
----------------------------------------------------------------------------------------------
'''
player_df.to_csv("wnba_player_stats.csv", index=False)
team_df.to_csv("wnba_team_stats.csv", index=False)
