# IPL Analysis Project
# Author: Saif
# Purpose: Analyze IPL data (matches.csv & deliveries.csv) with Python, Pandas & Matplotlib
# Includes optional PostgreSQL connection and saves all plots as images

# -------------------------------
# Step 0: Import libraries
# -------------------------------
import pandas as pd
import matplotlib.pyplot as plt
import psycopg2

# -------------------------------
# Step 1: Load datasets
# -------------------------------
matches = pd.read_csv("matches.csv")
deliveries = pd.read_csv("deliveries.csv")

# -------------------------------
# Step 2: Standardize column names
# -------------------------------
matches.columns = matches.columns.str.strip().str.lower()
deliveries.columns = deliveries.columns.str.strip().str.lower()

# -------------------------------
# Step 3: Check column names & shapes
# -------------------------------
print("Matches columns:", matches.columns.tolist())
print("Deliveries columns:", deliveries.columns.tolist())
print("Matches dataset shape:", matches.shape)
print("Deliveries dataset shape:", deliveries.shape)

# -------------------------------
# Step 4: Null values & basic info
# -------------------------------
print("\nNull values in Matches:\n", matches.isnull().sum())
print("\nNull values in Deliveries:\n", deliveries.isnull().sum())

# Number of seasons & total matches
total_seasons = matches['season'].nunique()
total_matches = matches.shape[0]
print(f"\nTotal Seasons: {total_seasons}")
print(f"Total Matches: {total_matches}")

# -------------------------------
# Step 5: Matches per season
# -------------------------------
matches_per_season = matches['season'].value_counts().sort_index()
plt.figure(figsize=(12,6))
bars = plt.bar(matches_per_season.index, matches_per_season.values, color="orange", edgecolor="black")
plt.title("Matches Per Season in IPL", fontsize=16, fontweight="bold")
plt.xlabel("Season", fontsize=12)
plt.ylabel("Number of Matches", fontsize=12)
plt.xticks(rotation=45)
plt.grid(axis="y", linestyle="--", alpha=0.7)
for bar in bars:
    plt.text(bar.get_x() + bar.get_width()/2, bar.get_height(),
             str(bar.get_height()), ha='center', va='bottom', fontsize=10)
plt.savefig("matches_per_season.png", bbox_inches='tight')
plt.show()

# -------------------------------
# Step 6: Top winning teams
# -------------------------------
team_wins = matches['winner'].value_counts().head(5)
plt.figure(figsize=(8,6))
bars = plt.bar(team_wins.index, team_wins.values, color=["blue","yellow","purple","red","pink"], edgecolor="black")
plt.title("Top 5 Winning Teams in IPL", fontsize=16, fontweight="bold")
plt.xlabel("Teams", fontsize=12)
plt.ylabel("Number of Wins", fontsize=12)
plt.xticks(rotation=30)
plt.grid(axis="y", linestyle="--", alpha=0.7)
for bar in bars:
    plt.text(bar.get_x() + bar.get_width()/2, bar.get_height(),
             str(bar.get_height()), ha='center', va='bottom', fontsize=10)
plt.savefig("top_winning_teams.png", bbox_inches='tight')
plt.show()

# -------------------------------
# Step 7: Toss decisions (pie chart)
# -------------------------------
toss_decisions = matches['toss_decision'].value_counts()
plt.figure(figsize=(6,6))
colors = ["lightgreen", "lightcoral"]
plt.pie(toss_decisions, labels=toss_decisions.index, autopct="%1.1f%%", startangle=90, colors=colors, explode=(0.05,0.05))
plt.title("Toss Decision Preference in IPL", fontsize=14, fontweight="bold")
plt.savefig("toss_decisions.png", bbox_inches='tight')
plt.show()

# -------------------------------
# Step 8: Top venues
# -------------------------------
top_venues = matches['venue'].value_counts().head()
plt.figure(figsize=(10,6))
bars = plt.bar(top_venues.index, top_venues.values, color="skyblue", edgecolor="black")
plt.title("Top 5 IPL Venues", fontsize=16, fontweight="bold")
plt.xlabel("Venue", fontsize=12)
plt.ylabel("Number of Matches", fontsize=12)
plt.xticks(rotation=45)
plt.grid(axis="y", linestyle="--", alpha=0.7)
for bar in bars:
    plt.text(bar.get_x() + bar.get_width()/2, bar.get_height(),
             str(bar.get_height()), ha='center', va='bottom', fontsize=10)
plt.savefig("top_venues.png", bbox_inches='tight')
plt.show()

# -------------------------------
# Step 9: Top 10 Players of the Match
# -------------------------------
top_players = matches['player_of_match'].value_counts().head(10)
plt.figure(figsize=(10,6))
bars = plt.bar(top_players.index, top_players.values, color="gold", edgecolor="black")
plt.title("Top 10 Players with Most 'Player of the Match' Awards", fontsize=16, fontweight="bold")
plt.xlabel("Players", fontsize=12)
plt.ylabel("Awards", fontsize=12)
plt.xticks(rotation=45)
for bar in bars:
    plt.text(bar.get_x() + bar.get_width()/2, bar.get_height(),
             str(bar.get_height()), ha='center', va='bottom', fontsize=10)
plt.savefig("top_players_of_match.png", bbox_inches='tight')
plt.show()

# -------------------------------
# Step 10: Teams performance: Batting vs Fielding first
# -------------------------------
bat_first = matches[matches['toss_decision']=='bat']['winner'].value_counts()
field_first = matches[matches['toss_decision']=='field']['winner'].value_counts()
compare_df = pd.DataFrame({'Bat First Wins': bat_first, 'Field First Wins': field_first}).fillna(0).astype(int)
compare_df.head(5).plot(kind="bar", figsize=(10,6), edgecolor="black")
plt.title("Top Teams: Batting First vs Fielding First Wins", fontsize=16, fontweight="bold")
plt.ylabel("Wins")
plt.xticks(rotation=45)
plt.savefig("bat_field_wins.png", bbox_inches='tight')
plt.show()

# -------------------------------
# Step 11: Top 10 Batsmen (Most Runs)
# -------------------------------
top_batsmen = deliveries.groupby('batter')['batsman_runs'].sum().sort_values(ascending=False).head(10)
plt.figure(figsize=(10,6))
top_batsmen.plot(kind="bar", color="green", edgecolor="black")
plt.title("Top 10 Batsmen by Runs", fontsize=16, fontweight="bold")
plt.xlabel("Batsmen")
plt.ylabel("Total Runs")
plt.xticks(rotation=45)
plt.savefig("top_batsmen.png", bbox_inches='tight')
plt.show()

# -------------------------------
# Step 12: Top 10 Bowlers (Most Wickets)
# -------------------------------
top_bowlers = deliveries[deliveries['player_dismissed'].notnull()]['bowler'].value_counts().head(10)
plt.figure(figsize=(10,6))
top_bowlers.plot(kind="bar", color="red", edgecolor="black")
plt.title("Top 10 Bowlers by Wickets", fontsize=16, fontweight="bold")
plt.xlabel("Bowlers")
plt.ylabel("Wickets")
plt.xticks(rotation=45)
plt.savefig("top_bowlers.png", bbox_inches='tight')
plt.show()

# -------------------------------
# Step 13: Runs trend across seasons
# -------------------------------
deliveries_matches = deliveries.merge(matches[['id','season']], left_on='match_id', right_on='id', how='left')
runs_per_season = deliveries_matches.groupby('season')['total_runs'].sum()
plt.figure(figsize=(10,6))
plt.plot(runs_per_season.index, runs_per_season.values, marker='o', color="blue")
plt.title("Runs Scored Per Season", fontsize=16, fontweight="bold")
plt.xlabel("Season")
plt.ylabel("Total Runs")
plt.grid(True, linestyle="--", alpha=0.7)
plt.savefig("runs_per_season.png", bbox_inches='tight')
plt.show()

import pandas as pd
import psycopg2
# -------------------------------
# Step 0: Connect to PostgreSQL
# -------------------------------
try:
    conn = psycopg2.connect(
        host="localhost",
        database="IPL PROJECT",
        user="postgres",
        password="vmak@1100"
    )
    print("PostgreSQL connection successful")
except Exception as e:
    print("Connection error:", e)

# -------------------------------
# Step 1: Top 10 Batsmen by Total Runs
# -------------------------------
query1 = """
SELECT batter AS player, SUM(batsman_runs) AS total_runs
FROM deliveries
GROUP BY batter
ORDER BY total_runs DESC
LIMIT 10;
"""
top_batsmen = pd.read_sql_query(query1, conn)
print("\nTop 10 Batsmen by Total Runs:")
print(top_batsmen)

# -------------------------------
# Step 2: Top 10 Bowlers by Wickets
# -------------------------------
query2 = """
SELECT bowler AS player, COUNT(player_dismissed) AS wickets
FROM deliveries
WHERE player_dismissed IS NOT NULL
GROUP BY bowler
ORDER BY wickets DESC
LIMIT 10;
"""
top_bowlers = pd.read_sql_query(query2, conn)
print("\nTop 10 Bowlers by Wickets:")
print(top_bowlers)

# -------------------------------
# Step 3: Total Matches Won by Each Team
# -------------------------------
query3 = """
SELECT winner AS team, COUNT(*) AS total_wins
FROM matches
GROUP BY winner
ORDER BY total_wins DESC;
"""
team_wins = pd.read_sql_query(query3, conn)
print("\nTotal Matches Won by Each Team:")
print(team_wins)

# -------------------------------
# Step 4: Toss Decision Counts
# -------------------------------
query4 = """
SELECT toss_decision, COUNT(*) AS count
FROM matches
GROUP BY toss_decision
ORDER BY count DESC;
"""
toss_decisions = pd.read_sql_query(query4, conn)
print("\nToss Decision Counts:")
print(toss_decisions)

# -------------------------------
# Step 5: Runs Scored per Season
# -------------------------------
query5 = """
SELECT m.season, SUM(d.total_runs) AS season_runs
FROM deliveries d
JOIN matches m ON d.match_id = m.id
GROUP BY m.season
ORDER BY m.season;
"""
runs_per_season = pd.read_sql_query(query5, conn)
print("\nRuns Scored Per Season:")
print(runs_per_season)

# -------------------------------
# Step 6: Top 5 Players of the Match
# -------------------------------
query6 = """
SELECT player_of_match AS player, COUNT(*) AS awards
FROM matches
GROUP BY player_of_match
ORDER BY awards DESC
LIMIT 5;
"""
top_players = pd.read_sql_query(query6, conn)
print("\nTop 5 Players of the Match:")
print(top_players)

# -------------------------------
# Step 7: Matches Won Batting First vs Chasing
# -------------------------------
query7 = """
SELECT winner,
       SUM(CASE WHEN toss_decision='bat' THEN 1 ELSE 0 END) AS bat_first_wins,
       SUM(CASE WHEN toss_decision='field' THEN 1 ELSE 0 END) AS field_first_wins
FROM matches
GROUP BY winner
ORDER BY SUM(CASE WHEN toss_decision='bat' THEN 1 ELSE 0 END) + 
         SUM(CASE WHEN toss_decision='field' THEN 1 ELSE 0 END) DESC
LIMIT 10;

"""
bat_field_wins = pd.read_sql_query(query7, conn)
print("\nTop Teams: Batting First vs Fielding First Wins:")
print(bat_field_wins)

# -------------------------------
# Step 8: Most Frequent Venues
# -------------------------------
query8 = """
SELECT venue, COUNT(*) AS matches_played
FROM matches
GROUP BY venue
ORDER BY matches_played DESC
LIMIT 10;
"""
top_venues = pd.read_sql_query(query8, conn)
print("\nMost Frequent IPL Venues:")
print(top_venues)

# -------------------------------
# Step 9: Highest Scoring Matches (Total Runs)
# -------------------------------
query9 = """
SELECT d.match_id, SUM(d.total_runs) AS total_runs
FROM deliveries d
GROUP BY d.match_id
ORDER BY total_runs DESC
LIMIT 5;
"""
high_scoring_matches = pd.read_sql_query(query9, conn)
print("\nHighest Scoring Matches:")
print(high_scoring_matches)

# -------------------------------
# Step 10: Top Batsman per Season
# -------------------------------
query10 = """
SELECT m.season, d.batter AS player, SUM(d.batsman_runs) AS total_runs
FROM deliveries d
JOIN matches m ON d.match_id = m.id
GROUP BY m.season, d.batter
ORDER BY m.season, total_runs DESC;
"""
top_batsman_per_season = pd.read_sql_query(query10, conn)
print("\nTop Batsman per Season:")
print(top_batsman_per_season.head(20))  # showing top 20 rows for brevity

top_batsmen.to_csv("top_batsmen.csv", index=False)
top_bowlers.to_csv("top_bowlers.csv", index=False)
team_wins.to_csv("team_wins.csv", index=False)