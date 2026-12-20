
from scholarly import scholarly
import json
from datetime import datetime, timezone
from pathlib import Path

author_id = "s60m-LwAAAAJ"

# ------------------------------------------------------------
# Fetch Google Scholar profile
# ------------------------------------------------------------
print("Fetching Google Scholar profile...")

author = scholarly.search_author_id(author_id)

author = scholarly.fill(
    author,
    sections=["basics", "indices", "counts"]
)

# ------------------------------------------------------------
# Validate retrieved statistics
# ------------------------------------------------------------
required_keys = [
    "citedby",
    "hindex",
    "i10index",
    "cites_per_year",
    "hindex5y",
    "i10index5y"
]

missing_keys = [
    key for key in required_keys
    if author.get(key) is None
]

if missing_keys:
    raise RuntimeError(
        f"Missing Google Scholar statistics: {missing_keys}"
    )

# ------------------------------------------------------------
# Overall statistics
# ------------------------------------------------------------
total_citations = author["citedby"]
h_index = author["hindex"]
i10_index = author["i10index"]
cites_per_year = author["cites_per_year"]

# ------------------------------------------------------------
# Automatic recent window
# 2026 -> 2021, 2027 -> 2022, 2028 -> 2023, ...
# ------------------------------------------------------------
current_year = datetime.now().year
recent_start_year = current_year - 5

# ------------------------------------------------------------
# Recent statistics directly from Google Scholar
# ------------------------------------------------------------
h_index_recent = author["hindex5y"]
i10_index_recent = author["i10index5y"]

# ------------------------------------------------------------
# Build JSON statistics
# ------------------------------------------------------------
stats = {
    "total_citations": total_citations,
    "h_index": h_index,
    "i10_index": i10_index,
    "citations_per_year": cites_per_year,
    "citations_recent": author["citedby5y"],
    "h_index_recent": h_index_recent,
    "i10_index_recent": i10_index_recent,
    "recent_start_year": recent_start_year,
    "current_year": current_year,
    "last_updated": datetime.now(timezone.utc).strftime(
        "%Y-%m-%d %H:%M UTC"
    )
}

# ------------------------------------------------------------
# Save JSON safely
# ------------------------------------------------------------
output_path = Path(__file__).resolve().parent / "scholar_stats.json"
temp_path = output_path.with_suffix(".tmp")

with open(temp_path, "w", encoding="utf-8") as f:
    json.dump(stats, f, indent=4)

# Replace existing JSON only after successful writing
temp_path.replace(output_path)

# ------------------------------------------------------------
# Display updated statistics
# ------------------------------------------------------------
print("\nGoogle Scholar Statistics")
print("=" * 45)

print(f"Total citations:       {total_citations}")
print(f"H-index:               {h_index}")
print(f"i10-index:             {i10_index}")

print(f"\nRecent statistics (since {recent_start_year})")
print("-" * 45)

print(f"Recent citations:      {author.get('citedby5y', 'N/A')}")
print(f"Recent H-index:        {h_index_recent}")
print(f"Recent i10-index:      {i10_index_recent}")

print("\nCitations per year:")
for year, count in sorted(cites_per_year.items()):
    print(f"  {year}: {count}")

print("=" * 45)
print(f"Last updated: {stats['last_updated']}")
print("\nUpdated scholar_stats.json successfully.")
