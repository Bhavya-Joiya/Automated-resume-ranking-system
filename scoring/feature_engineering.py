def count_items(section_text):
    if not section_text:
        return 0
    return len(section_text.split(","))
