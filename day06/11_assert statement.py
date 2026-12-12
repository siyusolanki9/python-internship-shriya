import utils

assert utils.ctr(10, 1000) == 1.0

assert utils.cpc(100, 10) == 10.0

assert utils.cpl(500, 50) == 10.0

assert utils.slugify("Python Programming") == "python-programming"

assert utils.word_count("Python is very easy") == 4

print("All 5 tests passed!")