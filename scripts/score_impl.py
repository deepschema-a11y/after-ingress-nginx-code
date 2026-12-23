"""score_impl.py - weighted scoring of candidate implementations."""
WEIGHTS = {"required_features": 5, "conformance": 4, "team_familiarity": 3,
           "support": 3, "footprint": 1}

def score(candidates, weights=WEIGHTS):
    out = {n: sum(weights[k] * v for k, v in s.items()) for n, s in candidates.items()}
    return sorted(out.items(), key=lambda x: -x[1])

if __name__ == "__main__":
    c = {
        "candidate_a": {"required_features": 3, "conformance": 2, "team_familiarity": 1, "support": 2, "footprint": 3},
        "candidate_b": {"required_features": 2, "conformance": 3, "team_familiarity": 3, "support": 2, "footprint": 2},
    }
    print(score(c))
