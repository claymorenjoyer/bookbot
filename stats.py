def count_words(file_content):
    file_content= str(file_content)
    words = file_content.split()
    count = 0
    for i in words:
        count +=1
    print(f"Found {count} total words")

def count_chars(file_content):
    file_content = file_content.lower()
    counts = {}
    for char in file_content:
        if char in counts:
            counts[char] = counts[char] + 1
        else:
            counts.update({char:1})
            counts[char] = int(counts[char])
    return counts

def sort_on(items):
    return items["count"]

def sort_char_counts(counts):

    pretty_counts =[] 

    for key in counts:
        pretty_counts.append({"char":key, "count":counts[key]})

    pretty_counts.sort(reverse=True, key=sort_on)

    for i in pretty_counts:
        if i['char'].isalpha() == True:
            print(i['char']+": "+str(i['count']))
        else:
            continue









