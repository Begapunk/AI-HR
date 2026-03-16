from typing import List, Dict, Any

def rank_candidates(candidate_scores: List[Dict[str, Any]]) -> List[Dict[str, Any]]:
    """
    Ranks candidates based on their match scores in descending order.
    """
    return sorted(candidate_scores, key=lambda x: x["match_score"], reverse=True)
