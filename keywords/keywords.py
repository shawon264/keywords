import random

# ASCII Art
ascii_art = """
░░░░░░░░░░░░░░░░░░░░▒░░░░░░░░░░░░░░░░░░░
░░░░░░░░░░░░░░░░░░▓███░░░░░░░░░░░░░░░░░░
░░░░░░░░░░░░░░░░░░░▓█░░░░░░░░░░░░░░░░░░░
░▓██▒░░░░▒███░░░░░▒██░░░░░▒███░░░░░▓█▓░░
░▓██▓░░░░░▓█▒░░░░░████░░░░░██▓░░░░▒██▓░░
░░░░█▓▒░░░▓██░░░▒██████▒░░▓██▒░░░▒▓█▒░░░
░░░░▓███▓▓████▓▓██████████████▒▓████░░░░
░░░░▒██████████████████████████████▓░░░░
░░░░░██████████████████████████████░░░░░
░░░░░▓████████████████████████████▓░░░░░
░░░░░░████████████████████████████░░░░░░
░░░░░░▓▓▓▓▓▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▓▓▒░░░░░░
      ██╗  ██╗██╗███╗   ██╗ ██████╗ 
      ██║ ██╔╝██║████╗  ██║██╔════╝ 
      █████╔╝ ██║██╔██╗ ██║██║  ███╗
      ██╔═██╗ ██║██║╚██╗██║██║   ██║
      ██║  ██╗██║██║ ╚████║╚██████╔╝
      ╚═╝  ╚═╝╚═╝╚═╝  ╚═══╝ ╚═════╝  
                🚀 KING & CHATGPT 🚀
"""
print(ascii_art)

# List of common words for keyword generation
word_list = [
    "Search", "Success", "Smart", "System", "Software", "Strategy", "Speed", "Solution", "Secure", "Style",
    "Tech", "Trend", "Tool", "Traffic", "Target", "Trust", "Team", "Task", "Top", "Track",
    "Optimization", "Marketing", "Growth", "Engagement", "Ranking", "Content", "Visibility", "Conversion",
    "SEO", "Google", "Algorithm", "Ads", "Backlink", "Business", "Campaign", "Click", "Commerce", "Digital",
    "Domain", "Ecommerce", "Engage", "Hosting", "Index", "Keyword", "Landing", "Link", "Meta", "Mobile",
    "Monetization", "Online", "Organic", "Paid", "Ranking", "Reach", "Revenue", "Search", "Social", "Target",
    "Traffic", "User", "Visibility", "Web", "Website", "WordPress", "YouTube"
]

# User input
selected_key = input("Enter the starting letter for your keywords: ").upper()
num_words = int(input("Enter the number of words per keyword (1-3): "))

# Filtering words based on input
filtered_words = [word for word in word_list if word.upper().startswith(selected_key)]

if not filtered_words:
    print(f"No words found starting with '{selected_key}'. Try a different letter.")
    exit()

# Generate and save keywords
keywords_generated = set()
with open("save.txt", "a") as file:
    for _ in range(100):  # Generate 100 keywords
        random_keyword = " ".join(random.choices(filtered_words, k=min(num_words, len(filtered_words))))
        if random_keyword not in keywords_generated:
            keywords_generated.add(random_keyword)
            print("Generated Keyword:", random_keyword)
            file.write(random_keyword + "\n")
            file.flush()

print(f"\nFinished! The generated keywords starting with '{selected_key}' are saved in save.txt.")
