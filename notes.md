# Notes
1. Ran `python -m pytest -q` and found 3 assertion errors.
2. In `normalize_city()`, we were stripping whitespaces but not converting the city name to lowercase, even though all keys in `CITY_ALIASES` are lowercase.
3. In `min_years()`, we were returning `nums[-1]` instead of the minimum experience. Fixed this by converting the extracted numbers to integers and using `min(nums)`.
4. In `dedupe()`, the comparison was case-sensitive. Used `.strip().lower()` on company, title and city while constructing the key.
5. Implemented `search()` with optional city and role filters. Reused `fresher_feed()` when `fresher_only` is True and similar cleaning logic otherwise.
6. Made role matching case-insensitive and used `sorted()` with a lambda function to return the newest jobs first.
7. Exposed the search function through FastAPI using optional query parameters.
8. Decided to retain JSON storage instead of introducing a database since the dataset is small.
9. Used ChatGPT for implementation guidance, debugging and code review.
