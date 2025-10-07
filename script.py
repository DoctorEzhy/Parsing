import csv

def read_csv_pipe_delimited(filename):
    with open(filename, newline='', encoding='utf-8') as csvfile:
        reader = csv.reader(csvfile, delimiter='|')
        next(reader)
        data = list(reader)
    return data

def filter_books_by_title_keyword(data, keyword):
    filtered = filter(lambda row: keyword.lower() in row[1].lower(), data)
    return list(filtered)

def list_of_lists_to_tuples(data):
    return list(map(tuple, data))

if __name__ == "__main__":
    filename = 'books.csv'

    data = read_csv_pipe_delimited(filename)

    keyword = 'Python'
    filtered_books = filter_books_by_title_keyword(data, keyword)

    result = list_of_lists_to_tuples(filtered_books)

    for book in result:
        print(book)