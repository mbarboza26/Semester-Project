# Semester Project - Broken Link Checker

import requests

# class that checks list of links from file and will print if the links work, what the status code is
# and what the reason is for the link being broken
class brokenLinkChecker:
    def linkCheck(self, url):
        try:
            response = requests.get(url, timeout = 5)
            if response.status_code == 200:
                print(url, ": link works:", "status code:", response.status_code)
            else:
                print(url, ": link is broken:", "status code:", response.status_code, response.reason)
        except requests.exceptions.RequestException:
            print(url, ": link is broken:", "no status code because link cannot connect to server")

# List of Links to check - mix of working and broken ones
if __name__ == "__main__":
    with open("links.txt") as file:
        links = [line.strip() for line in file if line.strip()]

    # checking each link with a loop
    linkChecker = brokenLinkChecker()
    for link in links:
        linkChecker.linkCheck(link)