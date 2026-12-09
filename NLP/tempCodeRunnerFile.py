
        "category" : cat_map[item['pid']],
        "text" : BeautifulSoup(item['body'], 'html.parser').get_text('', stripe=True)
    