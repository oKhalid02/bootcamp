
forbiden = ['1','2','3','4','5','6','7','8','9','0']
def slugify(text: str) -> str:
    """Turn 'Report Name' → 'report-name'."""

    str(text)
    new_text = ""
    for t in text:
        if t in forbiden:
         continue
        else:
           new_text = new_text + t
         
    x = new_text.lower().strip()
    x = x.replace(" ", "-")
    return x

print(slugify(" KHALED ALAMRO 123 5 "))