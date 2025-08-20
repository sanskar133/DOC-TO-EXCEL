def flatten_invoice(data, parent_key="", sep="_"):
    items = []
    
    if isinstance(data, dict):
        for k, v in data.items():
            new_key = f"{parent_key}{sep}{k}" if parent_key else k
            items.extend(flatten_invoice(v, new_key, sep=sep).items())
    
    elif isinstance(data, list):
        for i, v in enumerate(data, start=1):
            new_key = f"{parent_key}{sep}{i}"
            items.extend(flatten_invoice(v, new_key, sep=sep).items())
    
    else:  # Base case: scalar value
        items.append((parent_key, data))
    
    return dict(items)


