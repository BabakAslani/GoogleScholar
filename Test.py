from scholarly import scholarly

author_id = "s60m-LwAAAAJ"

author = scholarly.search_author_id(author_id)

author = scholarly.fill(
    author,
    sections=["basics", "indices", "counts"]
)

print("Total citations:", author.get("citedby"))
print("H-index:", author.get("hindex"))
print("i10-index:", author.get("i10index"))

print("Recent citations:", author.get("citedby5y"))
print("Recent H-index:", author.get("hindex5y"))
print("Recent i10-index:", author.get("i10index5y"))

print("Citations per year:", author.get("cites_per_year"))

print("\nAvailable keys:")
print(author.keys())