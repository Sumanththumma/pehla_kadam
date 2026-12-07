from jobfeed.feed import load,search

jobs = load()

results = search(jobs, city = "PUNE", role_contains="ANALYST", fresher_only=False)

for result in results:
    print(result['title'], result['city'], result['experience'], result['posted_on'])