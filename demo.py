"""Synthetic portfolio demonstration; not a production integration."""
def gaps(records):
    return [r["question"] for r in records if not r.get("sources") or not r.get("canonical")]
if __name__ == "__main__":
    rows=[{"question":"How to prepare?","sources":["example source"],"canonical":"/prepare"},{"question":"What next?"}]
    assert gaps(rows)==["What next?"]
    print(gaps(rows))
