# Libraries for downloading pages, reading HTML, and saving the CSV
import requests
import bs4
import pandas
from urllib.parse import urljoin
#not sure what this is but it wasn't working without it ^^
from TeamSeason import TeamSeason

# Address of the hockey stats pages
BASE_URL = "https://www.scrapethissite.com/pages/forms/"

# Downloads one page and returns it as a Beautiful Soup object
def get_soup(url):
    response = requests.get(url, timeout=10)
    response.raise_for_status()
    return bs4.BeautifulSoup(response.text, "html.parser")

# Turns every team row on one page into a TeamSeason object
def scrape_page(soup):
    teams = []
    for row in soup.select("tr.team"):
        name = row.select_one("td.name").get_text(strip=True)
        year = row.select_one("td.year").get_text(strip=True)
        wins = row.select_one("td.wins").get_text(strip=True)
        losses = row.select_one("td.losses").get_text(strip=True)
        ot_losses = row.select_one("td.ot-losses").get_text(strip=True)
        pct = row.select_one("td.pct").get_text(strip=True)
        goals_for = row.select_one("td.gf").get_text(strip=True)
        goals_against = row.select_one("td.ga").get_text(strip=True)
        team = TeamSeason(name, year, wins, losses, ot_losses, pct, goals_for, goals_against)
        teams.append(team)
    return teams

# Follows the Next link through every page and collects all teams
def scrape_all():
    all_teams = []
    url = BASE_URL + "?page_num=1&per_page=100"
    while url:
        print("Scraping", url)
        soup = get_soup(url)
        all_teams.extend(scrape_page(soup))
        next_link = soup.select_one('a[aria-label="Next"]')
        url = urljoin(BASE_URL, next_link["href"]) if next_link else None
    return all_teams

# Scrapes the data, prints the summary, and saves the CSV
def main():
    teams = scrape_all()

    # Find the teams for each summary stat
    winning = [t for t in teams if t.has_winning_record()]
    most_wins = max(teams, key=lambda t: t.wins)
    best_pct = max(teams, key=lambda t: t.win_pct)
    best_diff = max(teams, key=lambda t: t.goal_differential())
    most_goals = max(teams, key=lambda t: t.goals_for)

    # Print the summary
    print(f"\nRecords collected: {len(teams)}")
    print(f"Winning records: {len(winning)}")
    print(f"Most wins: {most_wins.name} ({most_wins.year}) - {most_wins.wins}")
    print(f"Highest win %: {best_pct.name} ({best_pct.year}) - {best_pct.win_pct}")
    print(f"Best goal differential: {best_diff.name} ({best_diff.year}) - {best_diff.goal_differential()}")
    print(f"Most goals for: {most_goals.name} ({most_goals.year}) - {most_goals.goals_for}")
    # Save every team to a CSV file
    df = pandas.DataFrame([t.to_dict() for t in teams])
    df.to_csv("hockey_team_statistics.csv", index=False)
    print("Saved hockey_team_statistics.csv")

# Run the program
main()
