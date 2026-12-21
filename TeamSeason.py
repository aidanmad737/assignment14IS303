# Holds one team's stats for one season
class TeamSeason:
    # Saves the scraped stats on the object and turns the numbers from text into numbers
    def __init__(self, name, year, wins, losses, ot_losses, win_pct, goals_for, goals_against):
        self.name = name
        self.year = int(year)
        self.wins = int(wins)
        self.losses = int(losses)
        # Some seasons have no overtime losses listed, so use 0 for those
        if ot_losses == "":
            self.ot_losses = 0
        else:
            self.ot_losses = int(ot_losses)
        self.win_pct = float(win_pct)
        self.goals_for = int(goals_for)
        self.goals_against = int(goals_against)

    # Goals scored minus goals allowed
    def goal_differential(self):
        return self.goals_for - self.goals_against

    # True if the team won more games than it lost
    def has_winning_record(self):
        return self.wins > self.losses

    # Returns the stats as a dictionary so pandas can build a table
    def to_dict(self):
        return {
            "Team Name": self.name,
            "Season Year": self.year,
            "Wins": self.wins,
            "Losses": self.losses,
            "Overtime Losses": self.ot_losses,
            "Win Percentage": self.win_pct,
            "Goals For": self.goals_for,
            "Goals Against": self.goals_against
        }

    # Text shown when the object is printed
    def __str__(self):
        return f"{self.name} ({self.year}): {self.wins}-{self.losses}, Win Percentage: {self.win_pct}"
