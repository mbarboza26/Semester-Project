# Semester Project - Broken Link Checker

import requests

class brokenLinkChecker:
    def linkCheck(self, url):
        try:
            response = requests.get(url, timeout = 5)
            if response.status_code == 200:
                print(url, ": Working Link:", "Status Code:", response.status_code)
            else:
                print(url, ": Broken Link:", "Status Code:", response.status_code, response.reason)
        except requests.exceptions.RequestException:
            print(url, ": Broken Link:", "No status code: link cannot connect to server")

# List of Links to check - mix of working and broken ones
if __name__ == "__main__":
    with open("links.txt") as file:
        links = [line.strip() for line in file if line.strip()]

    # checking each link
    linkChecker = brokenLinkChecker()
    for link in links:
        linkChecker.linkCheck(link)