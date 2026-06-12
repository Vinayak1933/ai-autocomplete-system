# class TrieNode:
#     def __init__(self):
#         self.children = {}
#         self.is_end_of_word = False
#         self.word = None  # Stores the full word for quick retrieval

# class AutocompleteTrie:
#     def __init__(self):
#         self.root = TrieNode()

#     def insert(self, word: str):
#         """Inserts a word into the Trie."""
#         node = self.root
#         # Standardize to lowercase for case-insensitive matching
#         for char in word.lower().strip():
#             if char not in node.children:
#                 node.children[char] = TrieNode()
#             node = node.children[char]
#         node.is_end_of_word = True
#         node.word = word  # Save original casing

#     def search_prefix(self, prefix: str):
#         """Navigates to the end of the prefix and returns the node."""
#         node = self.root
#         for char in prefix.lower():
#             if char not in node.children:
#                 return None
#             node = node.children[char]
#         return node

#     def _dfs(self, node: TrieNode, results: list, limit: int):
#         """Depth-first search to collect words from a given node."""
#         if len(results) >= limit:
#             return
        
#         if node.is_end_of_word:
#             results.append(node.word)
            
#         # Traverse children alphabetically or in insertion order
#         for char in sorted(node.children.keys()):
#             self._dfs(node.children[char], results, limit)

#     def get_suggestions(self, prefix: str, limit: int = 5) -> list:
#         """Returns a list of matching words for a given prefix."""
#         if not prefix:
#             return []
            
#         prefix_node = self.search_prefix(prefix)
#         if not prefix_node:
#             return []  # No matches found
            
#         results = []
#         self._dfs(prefix_node, results, limit)
#         return results
#     import time

# # A snippet of Indian cities (In production, load this from a .txt or .csv file)
# base_cities = [
#     "Mumbai", "Delhi", "Bengaluru", "Hyderabad", "Ahmedabad", "Chennai", 
#     "Kolkata", "Surat", "Pune", "Jaipur", "Lucknow", "Kanpur", "Nagpur", 
#     "Indore", "Thane", "Bhopal", "Visakhapatnam", "Patna", "Vadodara", 
#     "Ghaziabad", "Ludhiana", "Agra", "Nashik", "Ranchi", "Faridabad", 
#     "Meerut", "Rajkot", "Kalyan-Dombivli", "Vasai-Virar", "Varanasi", 
#     "Srinagar", "Aurangabad", "Dhanbad", "Amritsar", "Navi Mumbai", 
#     "Allahabad", "Rourkela", "Mandi", "Shimla", "Manali"
# ]

# # Scaling up to 10,000+ items for stress testing the constraint
# # We append suffixes to simulate a massive dataset of zones/wards
# large_city_dataset = []
# for city in base_cities:
#     for i in range(300):  # 40 * 300 = 12,000 entries
#         large_city_dataset.append(f"{city} Sector {i+1}")

# # Initialize and populate the Trie
# trie = AutocompleteTrie()

# print(f"Loading {len(large_city_dataset)} entries into the Trie...")
# start_time = time.perf_counter()
# for city in large_city_dataset:
#     trie.insert(city)
# end_time = time.perf_counter()
# print(f"Trie built successfully in {end_time - start_time:.4f} seconds.\n")
# def run_interactive_demo():
#     print("=== IIT Mandi Instant Autocomplete Demo ===")
#     print("Type a prefix to get suggestions instantly. Type 'exit' to quit.\n")
    
#     while True:
#         user_input = input("Start typing a city name: ").strip()
        
#         if user_input.lower() == 'exit':
#             print("Exiting project...")
#             break
            
#         if not user_input:
#             continue
            
#         # Benchmark the search operation
#         start_search = time.perf_counter()
#         suggestions = trie.get_suggestions(user_input, limit=5)
#         end_search = time.perf_counter()
        
#         execution_time_us = (end_search - start_search) * 1_000_000
        
#         # Display Results
#         print(f"\n⏱️  Search Time: {execution_time_us:.2f} microseconds (μs)")
#         print(f"🔍 Suggestions for '{user_input}':")
#         if suggestions:
#             for idx, res in enumerate(suggestions, 1):
#                 print(f"  {idx}. {res}")
#         else:
#             print("  No matches found.")
#         print("-" * 40)

# if __name__ == "__main__":
#     run_interactive_demo()




import time


class TrieNode:
    def __init__(self):
        self.children = {}
        self.is_end_of_word = False
        self.word = None


class AutocompleteTrie:
    def __init__(self):
        self.root = TrieNode()
        self.word_count = 0

    def insert(self, word):
        word = word.strip()

        if not word:
            return

        node = self.root

        for char in word.lower():
            if char not in node.children:
                node.children[char] = TrieNode()

            node = node.children[char]

        if not node.is_end_of_word:
            self.word_count += 1

        node.is_end_of_word = True
        node.word = word

    def search_prefix(self, prefix):
        node = self.root

        for char in prefix.lower():
            if char not in node.children:
                return None

            node = node.children[char]

        return node

    def _dfs(self, node, results, limit):
        if len(results) >= limit:
            return

        if node.is_end_of_word:
            results.append(node.word)

        for char in sorted(node.children.keys()):
            if len(results) >= limit:
                return

            self._dfs(node.children[char], results, limit)

    def get_suggestions(self, prefix, limit=5):
        prefix = prefix.strip().lower()

        if not prefix:
            return []

        prefix_node = self.search_prefix(prefix)

        if not prefix_node:
            return []

        results = []
        self._dfs(prefix_node, results, limit)

        return results


# ==========================================================
# Sample Indian Cities Dataset
# ==========================================================

base_cities = [
    "Mumbai",
    "Delhi",
    "Bengaluru",
    "Hyderabad",
    "Ahmedabad",
    "Chennai",
    "Kolkata",
    "Surat",
    "Pune",
    "Jaipur",
    "Lucknow",
    "Kanpur",
    "Nagpur",
    "Indore",
    "Thane",
    "Bhopal",
    "Visakhapatnam",
    "Patna",
    "Vadodara",
    "Ghaziabad",
    "Ludhiana",
    "Agra",
    "Nashik",
    "Ranchi",
    "Faridabad",
    "Meerut",
    "Rajkot",
    "Kalyan-Dombivli",
    "Vasai-Virar",
    "Varanasi",
    "Srinagar",
    "Aurangabad",
    "Dhanbad",
    "Amritsar",
    "Navi Mumbai",
    "Allahabad",
    "Rourkela",
    "Mandi",
    "Shimla",
    "Manali"
]

# Create 12,000+ records

large_city_dataset = []

for city in base_cities:
    for i in range(300):
        large_city_dataset.append(f"{city} Sector {i + 1}")


# ==========================================================
# Build Trie
# ==========================================================

trie = AutocompleteTrie()

print(f"\nLoading {len(large_city_dataset)} entries into the Trie...")

start_time = time.perf_counter()

for city in large_city_dataset:
    trie.insert(city)

end_time = time.perf_counter()

print(
    f"Trie built successfully in "
    f"{end_time - start_time:.4f} seconds."
)

print(f"Total words stored: {trie.word_count}\n")


# ==========================================================
# Interactive Demo
# ==========================================================

def run_interactive_demo():
    print("=" * 55)
    print("      IIT Mandi - Instant Autocomplete System")
    print("=" * 55)
    print("Type a city prefix and get suggestions instantly.")
    print("Type 'exit' to quit.\n")

    while True:
        try:
            user_input = input(
                "Start typing a city name: "
            ).strip()

        except KeyboardInterrupt:
            print("\n\nExiting project...")
            break

        except EOFError:
            print("\nExiting project...")
            break

        if user_input.lower() == "exit":
            print("Exiting project...")
            break

        if not user_input:
            continue

        start_search = time.perf_counter()

        suggestions = trie.get_suggestions(
            user_input,
            limit=5
        )

        end_search = time.perf_counter()

        execution_time_us = (
            end_search - start_search
        ) * 1_000_000

        print(
            f"\n⏱ Search Time: "
            f"{execution_time_us:.2f} microseconds"
        )

        print(
            f"🔍 Suggestions for '{user_input}':"
        )

        if suggestions:
            for idx, suggestion in enumerate(
                suggestions,
                start=1
            ):
                print(f"   {idx}. {suggestion}")
        else:
            print("   No matches found.")

        print("-" * 55)


# ==========================================================
# Main
# ==========================================================

if __name__ == "__main__":
    run_interactive_demo()