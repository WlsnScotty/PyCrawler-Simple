
# External imports
from bs4 import BeautifulSoup
from collections import deque
import time
import sys

# Local imports
from request_session import session

# Searching table + set for determining if links are already visited
reqTable = deque()
reqMap = set()

def formatLink(url, hostDomain):
    if url.startswith("http://") or url.startswith("https://"):
        return url

    if url.startswith("#"):
        return None

    return hostDomain.removesuffix("/") + url

if __name__ == "__main__":

    argv = sys.argv[1]
    # Ensure a valid URL is provided as an argument
    if not argv:
        print("Please provide a valid URL as an argument.")
        sys.exit(1)

    reqTable.append(argv)

    while reqTable:
        url = reqTable.popleft()
        time.sleep(3)

        validLink = formatLink(url, "") # ensuring url validity

        print(f"Seeking at: {validLink}")

        if not validLink:
            continue

        if validLink in reqMap:
            continue

        # Add to set of visited links
        reqMap.add(validLink)
        content = session.get(validLink).content

        # HTML parser
        page = BeautifulSoup(content, "html.parser")

        for link in page.find_all("a"):
            validLink = formatLink(link.get("href"), url)
            if validLink:
                # Add to list of links to visit
                reqTable.append(validLink)