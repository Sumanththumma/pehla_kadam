1.ran python -m pytest -q to find 3 assertion errors fixed first one in the normalize_city() method the issue was we were stripping the whitespaces but not converting the city's title into lowercase since, all our keys in the CITY_ALIASES dict are in lowercase.

2.the min_years() method converts the string into lowercase and splits the string to obtain the numbers through regex but we were returning nums[-1] which is the last element of the list instead we could do nums[0] or min(nums) i made it to min(nums)

3.the set in a python takes unique elements but it will read the data case sensitively, so while we were constructing the k in dedupe() method, insted of k = (j["company"], j["title"], j["city"]) -----> k = (j["company"].strip().lower(), j["title"].strip().lower(), j["city"].strip().lower())

4.creating the search() method with parameters jobs, optional city filter, optional role contains(keywords), and for freshers only hence,
search(jobs, city=None, role_contains=None, fresher_only = True)
