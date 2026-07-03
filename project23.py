###   2.IPL / Sales Dataset Analyzer —
# Load a real CSV dataset, clean missing values, 
# group by team/region, compute averages using Pandas; answer 5–10 business questions with code.
import pandas as pd

class IPLAnalyzer:

    def __init__(self, matches_file):
        self.df = pd.read_csv(matches_file)

    def clean_data(self):

        print("Missing Values:")
        print(self.df.isnull().sum())

        self.df.fillna("Unknown", inplace=True)

        print("\nData Cleaned Successfully!")

    def total_matches(self):

        print("\nTotal Matches Played:")
        print(len(self.df))

    def matches_per_season(self):

        print("\nMatches Per Season:")
        print(self.df.groupby("season")["id"].count())

    def most_successful_team(self):

        print("\nMost Successful Team:")
        print(self.df["winner"].value_counts().head(1))

    def toss_winner_analysis(self):

        wins = self.df[
            self.df["toss_winner"] == self.df["winner"]
        ]

        percentage = (len(wins) / len(self.df)) * 100

        print(f"\nToss Winner Win Percentage: {percentage:.2f}%")

    def venue_with_most_matches(self):

        print("\nTop Venue:")
        print(self.df["venue"].value_counts().head(1))

    def top_5_teams(self):

        print("\nTop 5 Winning Teams:")
        print(self.df["winner"].value_counts().head())

    def average_win_margin(self):

        print("\nAverage Win Margin:")
        print(self.df["win_by_runs"].mean())

    def season_winner(self):

        print("\nSeason Winners:")
        finals = self.df.groupby("season").last()
        print(finals["winner"])


analyzer = IPLAnalyzer("matches.csv")

analyzer.clean_data()

analyzer.total_matches()

analyzer.matches_per_season()

analyzer.most_successful_team()

analyzer.toss_winner_analysis()

analyzer.venue_with_most_matches()

analyzer.top_5_teams()

analyzer.average_win_margin()

analyzer.season_winner()