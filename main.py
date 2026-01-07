# Read each line from the file with a generator expression
csv_file = 'techcrunch.csv'
rows = (row for row in open(csv_file))

# Generator expression to split each line into a list
row_list = (row.rstrip().split(',') for row in rows)

# Pull the column names out
cols = next(row_list)

# Filter and perform operations on the data using dictionaries: key=column name values=row_list values
company_dicts = (dict(zip(cols, data)) for data in row_list)

# Filer by company and founding round
series_a = (
    (company_dict['company'], int(company_dict['raisedAmt']))
    for company_dict in company_dicts
    if company_dict['round'] == 'a'
)

# Print each company and their Series A funding amount
for company, fund in series_a:
    print(f"{company}: ${fund:,}")

'''
To dig even deeper, try figuring out the average amount raised per company in a series A round. 
This is a bit trickier, so here are some hints:

    Generators exhaust themselves after being iterated over fully.
    You will still need the sum() function.
'''