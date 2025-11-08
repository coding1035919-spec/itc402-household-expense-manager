# logic.py
def allocate_equal(total, people):
    share = round(total / len(people), 2)
    return {p.name: share for p in people}

def allocate_weighted(total, people):
    wsum = sum(p.weight for p in people)
    return {p.name: round((p.weight / wsum) * total, 2) for p in people}
