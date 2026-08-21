from collections import Counter
from typing import List

def calculate_agreement_rate(pair_labels_list: List[List[str]]) -> float:
    # pair_labels_list is a list of lists of choices. e.g. [["A", "A", "B"], ["A", "A"]]
    # only consider pairs with > 1 label
    valid_pairs = [labels for labels in pair_labels_list if len(labels) > 1]
    
    if not valid_pairs:
        return 0.0
        
    total_agreement = 0
    for labels in valid_pairs:
        # Check if they all agree identically
        if len(set(labels)) == 1:
            total_agreement += 1
            
    return float(total_agreement) / len(valid_pairs)
