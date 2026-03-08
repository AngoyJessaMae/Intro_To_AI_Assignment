from typing import List, Set, Dict, Tuple, FrozenSet
from collections import defaultdict
import itertools

class AprioriAlgorithm:
    def __init__(self, min_support: float = 0.5, min_confidence: float = 0.7):
        """
        Initialize Apriori Algorithm with minimum support and confidence thresholds.
        
        Args:
            min_support: Minimum support threshold (0-1)
            min_confidence: Minimum confidence threshold (0-1)
        """
        self.min_support = min_support
        self.min_confidence = min_confidence
        self.transactions = []
        self.frequent_itemsets = {}
        self.support_counts = {}
        
    def fit(self, transactions: List[List[str]]):
        """
        Fit the Apriori algorithm to the transaction data.
        
        Args:
            transactions: List of transactions, where each transaction is a list of items
        """
        self.transactions = transactions
        self.total_transactions = len(transactions)
        self._generate_frequent_itemsets()
        
    def _get_support(self, itemset: FrozenSet) -> float:
        """Calculate support for an itemset."""
        count = 0
        for transaction in self.transactions:
            if itemset.issubset(set(transaction)):
                count += 1
        return count / self.total_transactions
    
    def _get_itemset_support_count(self, itemset: FrozenSet) -> int:
        """Get the support count (number of transactions containing the itemset)."""
        count = 0
        for transaction in self.transactions:
            if itemset.issubset(set(transaction)):
                count += 1
        return count
    
    def _generate_candidates(self, frequent_itemsets: List[FrozenSet], k: int) -> List[FrozenSet]:
        """Generate candidate itemsets of size k from frequent itemsets of size k-1."""
        candidates = []
        n = len(frequent_itemsets)
        
        for i in range(n):
            for j in range(i + 1, n):
                # Join step: combine two itemsets that differ by only one item
                union_set = frequent_itemsets[i] | frequent_itemsets[j]
                if len(union_set) == k:
                    candidates.append(union_set)
        
        # Remove duplicates
        return list(set(candidates))
    
    def _prune_candidates(self, candidates: List[FrozenSet]) -> List[FrozenSet]:
        """Prune candidates that don't meet minimum support threshold."""
        frequent_candidates = []
        
        for candidate in candidates:
            support = self._get_support(candidate)
            if support >= self.min_support:
                frequent_candidates.append(candidate)
                self.support_counts[candidate] = self._get_itemset_support_count(candidate)
        
        return frequent_candidates
    
    def _generate_frequent_itemsets(self):
        """Generate all frequent itemsets using Apriori algorithm."""
        # Generate frequent 1-itemsets
        item_counts = defaultdict(int)
        for transaction in self.transactions:
            for item in transaction:
                item_counts[frozenset([item])] += 1
        
        # Filter by minimum support
        frequent_1_itemsets = []
        for itemset, count in item_counts.items():
            support = count / self.total_transactions
            if support >= self.min_support:
                frequent_1_itemsets.append(itemset)
                self.support_counts[itemset] = count
        
        self.frequent_itemsets[1] = frequent_1_itemsets
        
        # Generate frequent k-itemsets for k > 1
        k = 2
        while True:
            # Generate candidates
            candidates = self._generate_candidates(self.frequent_itemsets[k-1], k)
            
            if not candidates:
                break
            
            # Prune candidates
            frequent_itemsets = self._prune_candidates(candidates)
            
            if not frequent_itemsets:
                break
            
            self.frequent_itemsets[k] = frequent_itemsets
            k += 1
    
    def generate_association_rules(self) -> List[Dict]:
        """Generate association rules from frequent itemsets."""
        rules = []
        
        for k in range(2, max(self.frequent_itemsets.keys()) + 1):
            for itemset in self.frequent_itemsets[k]:
                # Generate all possible antecedents (subsets of size k-1)
                items = list(itemset)
                for i in range(1, len(items)):
                    for antecedent_items in itertools.combinations(items, i):
                        antecedent = frozenset(antecedent_items)
                        consequent = itemset - antecedent
                        
                        if antecedent in self.support_counts and consequent:
                            # Calculate confidence
                            itemset_support = self.support_counts[itemset]
                            antecedent_support = self.support_counts[antecedent]
                            confidence = itemset_support / antecedent_support
                            
                            if confidence >= self.min_confidence:
                                support = itemset_support / self.total_transactions
                                
                                rules.append({
                                    'antecedent': list(antecedent),
                                    'consequent': list(consequent),
                                    'support': support,
                                    'confidence': confidence,
                                    'lift': confidence / (self.support_counts[consequent] / self.total_transactions) if consequent in self.support_counts else 0
                                })
        
        return rules
    
    def display_results(self):
        """Display frequent itemsets and association rules."""
        print("=" * 60)
        print("APRIORI ALGORITHM RESULTS")
        print("=" * 60)
        
        # Display frequent itemsets
        print(f"\nMinimum Support: {self.min_support}")
        print(f"Minimum Confidence: {self.min_confidence}")
        print(f"Total Transactions: {self.total_transactions}")
        
        print("\n" + "=" * 40)
        print("FREQUENT ITEMSETS")
        print("=" * 40)
        
        for k in sorted(self.frequent_itemsets.keys()):
            print(f"\nFrequent {k}-itemsets:")
            for itemset in self.frequent_itemsets[k]:
                support = self.support_counts[itemset] / self.total_transactions
                items = list(itemset)
                print(f"  {items} - Support: {support:.3f} ({self.support_counts[itemset]} transactions)")
        
        # Generate and display association rules
        rules = self.generate_association_rules()
        
        print("\n" + "=" * 80)
        print("ASSOCIATION RULES")
        print("=" * 80)
        
        if rules:
            # Table header
            print(f"{'No.':<5} {'Rule':<40} {'Support':<10} {'Confidence':<12} {'Lift':<10}")
            print("-" * 80)
            for i, rule in enumerate(rules, 1):
                rule_str = f"{rule['antecedent']} -> {rule['consequent']}"
                print(f"{i:<5} {rule_str:<40} {rule['support']:<10.3f} {rule['confidence']:<12.3f} {rule['lift']:<10.3f}")
            print("-" * 80)
        else:
            print("\nNo association rules meet the minimum confidence threshold.")

def run_supermarket_example():
    """Run Apriori algorithm on supermarket meat & ingredients data."""
    print("SUPERMARKET MEAT & INGREDIENTS DATASET")
    print("-" * 50)
    
    # Supermarket meat & ingredients transaction data
    transactions = [
        ['chicken', 'garlic', 'onion', 'soy_sauce'],
        ['beef', 'garlic', 'pepper', 'salt'],
        ['chicken', 'garlic', 'ginger', 'soy_sauce'],
        ['beef', 'onion', 'pepper', 'garlic'],
        ['chicken', 'onion', 'soy_sauce', 'garlic']
    ]
    
    # Create Apriori algorithm instance
    apriori = AprioriAlgorithm(min_support=0.3, min_confidence=0.7)
    
    # Fit the algorithm
    apriori.fit(transactions)
    
    # Display results
    apriori.display_results()

def run_online_shopping_example():
    """Run Apriori algorithm on online skincare & makeup shopping data."""
    print("\n\nONLINE SKINCARE & MAKEUP SHOPPING DATASET")
    print("-" * 50)
    
    # Online skincare & makeup transaction data
    transactions = [
        ['moisturizer', 'sunscreen', 'cleanser', 'toner'],
        ['foundation', 'concealer', 'setting_powder', 'primer'],
        ['moisturizer', 'sunscreen', 'serum', 'cleanser'],
        ['foundation', 'concealer', 'primer', 'blush'],
        ['moisturizer', 'sunscreen', 'toner', 'serum']
    ]
    
    # Create Apriori algorithm instance
    apriori = AprioriAlgorithm(min_support=0.2, min_confidence=0.6)
    
    # Fit the algorithm
    apriori.fit(transactions)
    
    # Display results
    apriori.display_results()

def main():
    """Main function with menu to choose which example to run."""
    while True:
        print("\nAPRIORI ALGORITHM FOR ASSOCIATION RULE MINING")
        print("=" * 60)
        print("Choose an option:")
        print("  [1] Supermarket - Meat & Ingredients")
        print("  [2] Online Shopping - Skincare & Makeup")
        print("  [3] Run Both Examples")
        print("  [4] Exit")
        print("=" * 60)
        
        choice = input("Enter your choice (1-4): ").strip()
        
        if choice == '1':
            run_supermarket_example()
        elif choice == '2':
            run_online_shopping_example()
        elif choice == '3':
            run_supermarket_example()
            run_online_shopping_example()
        elif choice == '4':
            print("Goodbye!")
            break
        else:
            print("Invalid choice. Please enter 1, 2, 3, or 4.")

if __name__ == "__main__":
    main()